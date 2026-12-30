# -*- coding: utf-8 -*-
"""소득면담 대시보드(__REF_DATA__) 12월 기준 생성기 — v3.9.65.

챗봇(main.py)의 12월 생보 시책 로직(get_life_incentive)을 생보 조견표
master_life_products.json 878행에 직접 평가하고, 12월 SKY 영업지원안
(SKY_DEC_JONGSHIN · get_sky_health_bonus · DB 더블업 건강종신 추가지원)과
손보 12월 주차 시책(nonlife_weekly_incentives.json)을 합쳐
`GET /api/dashboard-ref` 가 내려주는 `__REF_DATA__` JSON을 만든다.

대시보드 HTML(Engine.buildEngine)은 빌드 산출물이므로 스키마를 그대로 유지한다:
  rules, napgi, mapping, nonlifeRate, skyGrade, skyProd, maint, maintTable,
  skyGradeKeys, skyAdvance, sisangBasis, skyOverflow, skyPay, skyHealth, skyCase,
  decMain (v3.9.42: 앞 3개 = 3순위 고정 추천 3종 · 나머지 = 본부전략회사 목록 + S환산 조견표 s_factor)
"""
import collections
import json
import os
import re

import main as bot

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
BASE_JSON_PATH = os.path.join(BASE_DIR, 'dashboard_ref_base.json')

BASE_PREM = 200000          # 시책표 기본요율을 읽는 표준 월납 (대시보드 규칙 요율의 기준)
MAX_TERM_YEAR = 40
COMP_FULL = {
    'DB': 'DB생명', '한화': '한화생명', '흥국': '흥국생명', '신한': '신한라이프', 'KB': 'KB라이프',
    '교보': '교보생명', '농협': '농협생명', '동양': '동양생명', '라이나': '라이나생명', '메트': '메트라이프',
    '미래': '미래에셋생명', 'KDB': 'KDB생명', '하나': '하나생명', '푸본현대': '푸본현대생명',
    'IM': 'IM라이프', 'IBK': 'IBK연금보험', 'ABL': 'ABL생명',
}
COMPANY_ORDER = ['DB', '한화', '교보', '농협', '동양', '흥국', '미래', 'KB', '라이나', 'KDB',
                 '푸본현대', '신한', '하나', 'ABL', 'IM', '메트', 'IBK']

RE_WONSU = re.compile(r'원수사\s*[\d,]+%\(익월\s*(\d+(?:\.\d+)?)%?\s*\+\s*13회\s*(\d+(?:\.\d+)?)%?')
RE_HK_WONSU = re.compile(r'익월\s*\d+%\(원수사(\d+)%\+')

# 상품명에 표기되면 갈리는 계약 형태 — (스타일, 규칙에 넣을 inc 단어)
STYLE_WORDS = {
    '간편': ['간편'],
    '표준': ['표준'],
    '갱신': ['갱신'],
    '기본': ['기본형'],
    '미보증': ['미보증'],
    '보증': ['보증형'],
    '스마트': ['스마트'],
    '3종': ['3종'],
}

_CACHE = {}
SERVER_VERSION = '3.9.66'


def _norm(s):
    return re.sub(r'\s+', '', str(s or '')).lower()


def _contains(hay, needle):
    return bool(needle) and _norm(needle) in _norm(hay)


def _term_year(term):
    # '55세미만'·'66세이상' 같은 가입연령 구분은 납기(년)가 아니다 — 납기 마스크(1~40년)에 넣지 않는다.
    s = str(term or '')
    if ('세미만' in s) or ('세이상' in s) or ('세 이상' in s) or ('세 미만' in s):
        return None
    m = re.search(r'(\d+)', s)
    return int(m.group(1)) if m else None


def _term_year_set(term):
    """난이도 표기에서 적용 연차 집합 — '20년↑'·'10년납이상'·'20년납 이상'은 그 연차 이상 전부 (v3.9.29).

    조견표의 '20년↑'·'10년납이상' 행이 정확히 그 연차(20·10)에서만 잡혀 30년납 계약이
    '확인 필요'로 빠지던 문제(흥국 오튼튼 30년납·신한 슈퍼원 30년납 등)를 고친다.
    '이상'·'↑' 표기만 확장하고 나머지는 기존 _term_year 와 같은 단일 연차다.
    """
    s = str(term or '')
    if ('세미만' in s) or ('세이상' in s) or ('세 이상' in s) or ('세 미만' in s):
        return None
    if ('이상' in s) or ('↑' in s):
        nums = [int(x) for x in re.findall(r'(\d+)', s)]
        if nums:
            return set(range(min(nums), MAX_TERM_YEAR + 1))
    ty = _term_year(term)
    return {ty} if ty is not None else None


def _split_top_level(text):
    """괄호 밖의 쉼표·슬래시로만 상품명 묶음을 나눈다 — '(일반/간편)' 같은 괄호 안 표기는 유지."""
    parts, buf, depth = [], [], 0
    for ch in str(text or ''):
        if ch == '(':
            depth += 1
        elif ch == ')':
            depth = max(0, depth - 1)
        if depth == 0 and ch in ',/':
            parts.append(''.join(buf))
            buf = []
        else:
            buf.append(ch)
    parts.append(''.join(buf))
    return [p.strip() for p in parts if p.strip()]


def _gen_keywords(product):
    """조견표 상품명 → 대시보드 규칙 키워드(엔진은 공백 제거·소문자 비교를 한다)."""
    out = [str(product or '').strip()]
    for piece in _split_top_level(product):
        no_paren = re.sub(r'\([^()]*\)', '', piece).strip()
        if no_paren and len(_norm(no_paren)) >= 3:
            out.append(no_paren)
        core = re.sub(r'(보험|보장보험|종신보험|건강보험)$', '', no_paren).strip()
        if core and core != no_paren and len(_norm(core)) >= 3:
            out.append(core)
        if len(_norm(piece)) >= 3:
            out.append(piece)
    seen, uniq = set(), []
    for k in sorted(out, key=lambda x: -len(_norm(x))):
        nk = _norm(k)
        if not nk or nk in seen:
            continue
        seen.add(nk)
        uniq.append(k)
    return uniq[:6]


def _base_rates(code, product, term, gubun, premium):
    """12월 원수사 시상률(%) — SKY 본사 몫과 금액형 부가시상(고능률·건강구간·주차가동)을 뺀 표 기본요율."""
    cname = COMP_FULL[code]
    info = bot.get_life_incentive(cname, product, term, premium, gubun=gubun or '')
    basis = info.get('basis', '') or ''
    nxt = info.get('next_month', 0.0) or 0.0
    spl = info.get('split', 0.0) or 0.0

    # 1) SKY 본사 몫(익월 건강추가·종신전략·더블업 건강종신)은 대시보드가 skyHealth/skyProd/skyCase로 따로 계산
    if ('SKY' in basis) or ('본사' in basis):
        sky_h = bot.get_sky_health_bonus(cname, product, premium, gubun or '')[0] or 0.0
        sky_j_amt = bot.get_sky_jongshin_bonus(cname, product, term, premium, is_corp=False)[0] or 0
        sky_j = (sky_j_amt / premium) if premium else 0.0
        nxt -= sky_h + sky_j * 0.5
        spl -= sky_j * 0.5
    if 'SKY 건강종신' in basis and premium:
        spl -= 3.5 if premium >= 1200000 else 2.5

    # 2) DB·푸본·IM은 basis에 '원수사 X%(익월A+13회B)' 표기가 있어 표 기본요율을 그대로 뽑는다
    m = RE_WONSU.search(basis)
    if m:
        nxt = float(m.group(1)) / 100.0
        spl = float(m.group(2)) / 100.0
    else:
        m2 = RE_HK_WONSU.search(basis)
        if m2:
            nxt = float(m2.group(1)) / 100.0

    nxt = max(0.0, nxt) * 100.0
    spl = max(0.0, spl) * 100.0
    return round(nxt, 2), round(spl, 2), basis


def _gubun_styles(gubun):
    """한 계약 행의 gubun이 가진 계약 형태 스타일(서버 분기와 같은 기준)."""
    g = gubun or ''
    out = []
    if '간편' in g and '일반' not in g:
        out.append('간편')
    if '표준' in g:
        out.append('표준')
    if '갱신' in g:
        out.append('갱신')
    if '미보증' in g:
        out.append('미보증')
    elif '보증' in g:
        out.append('보증')
    if '기본' in g:
        out.append('기본')
    if '스마트' in g:
        out.append('스마트')
    if '3종' in g:
        out.append('3종')
    return out


def _name_free_basis(basis, product):
    """같은 요율인데 basis 문구만 상품명 때문에 다른 경우를 합치기 위한 비교 키."""
    b = (basis or '').replace(product or '', '')
    b = re.sub(r'[\s()]', '', b)
    return b[:40]


def _premium_tiers(code, product, term, gubun, m, y):
    """12월 시책표에 월납보험료 구간이 '% 로 명시된' 상품의 구간별 요율(대시보드 tier 배열).

    금액형 구간시상(고능률·건강구간·KB·신한 등)은 20만원 기준 요율을 그대로 쓰고,
    여기서는 한화(통합 13회 프로모션·시그니처H암·H종신 5년납)와 틍국(3~4주차 가동)의
    월납 구간만 서버 로직을 직접 재평가해 반영한다.
    반환: (기본 m, 기본 y, tiers) — tiers가 None이면 구간 없음.
    """
    # 미래에셋 변액연금 10년납: 익월 100%(건당 10만↑) / 200%(건당 20만↑) — 구간별 요율
    if code == '미래' and '변액연금' in product and _term_year(term) == 10:
        m0, y0, _ = _base_rates(code, product, term, gubun, 50000)
        tiers, prev = [], (m0, y0)
        for thr in (100000, 200000):
            mt, yt, _ = _base_rates(code, product, term, gubun, thr)
            if (mt, yt) != prev:
                tiers.append({'min': thr, 'm': mt, 'y': yt})
                prev = (mt, yt)
        if tiers:
            return m0, y0, tiers
        return m, y, None
    if code not in ('한화', '흥국'):
        return m, y, None
    p = product.replace(' ', '')
    if code == '한화':
        check = None
        if ('통합' in p) and y >= 700:
            check = ('100000', 100000)          # 통합보험 13회 구간프로모션 — 10만 미만 0% / 10만↑
        elif ('시그니처' in p) and ('암' in p):
            check = ('100000', 100000)          # 시그니처H암 — 10만 미만 익월 300%만 / 10만↑ 500+800
        elif ('h종신' in p.lower()) and ('5년' in term):
            check = ('1500000', 1500000)        # H종신 5년납 — 150만↑ 익월 450%
        if check:
            m0, y0, _ = _base_rates(code, product, term, gubun, 50000)
            mt, yt, _ = _base_rates(code, product, term, gubun, check[1])
            if (m0, y0) != (mt, yt):
                return m0, y0, [{'min': check[1], 'm': mt, 'y': yt}]
        return m, y, None
    # 틍국 3~4주차 가동 — 10만 미만 0% / 10만↑·50만↑·100만↑ 구간
    if y > 0:
        m0, y0, _ = _base_rates(code, product, term, gubun, 50000)
        tiers, prev = [], (m0, y0)
        for thr in (100000, 500000, 1000000):
            mt, yt, _ = _base_rates(code, product, term, gubun, thr)
            if (mt, yt) != prev:
                tiers.append({'min': thr, 'm': mt, 'y': yt})
                prev = (mt, yt)
        if tiers:
            return m0, y0, tiers
    return m, y, None


def _build_rules(base):
    old_rules, old_napgi = base['rules'], base['napgi']

    def old_keywords(code, product):
        for i, r in enumerate(old_rules):
            if r[1] != code or r[2] == 1:
                continue
            if any(r[k] and _contains(product, r[k]) for k in range(3, 11)):
                return [r[k] for k in range(3, 11) if r[k] and r[k] != product]
        return []

    groups = collections.OrderedDict()
    for d in bot.LIFE_PRODUCTS:
        code = d.get('company', '').replace('\n', '').strip()
        if code not in COMP_FULL:
            continue
        product = (d.get('product') or '').strip()
        groups.setdefault((code, product), []).append(d)

    # 조견표(LIFE_PRODUCTS)에 없지만 12월 ABL 시책지에 명시된 '우리WON더드림종신보험'
    # (7년 450% = 익월300+13회150 · 5/10년 200% · 15년↑ 100%)을 대시보드 규칙에 보강한다.
    _abl_dream = ('ABL', '우리WON더드림종신보험 (해약환급금 일부지급형)')
    if _abl_dream not in groups:
        groups[_abl_dream] = [
            {'company': 'ABL', 'product': _abl_dream[1], 'gubun': '', 'term': t}
            for t in ('5년납', '7년납', '10년납', '15년납', '20년이상')
        ]

    entries = []  # 한 계약행 = 한 entry
    for (code, product), grp in groups.items():
        for d in grp:
            ty = _term_year(d.get('term'))
            tys = _term_year_set(d.get('term'))
            m, y, basis = _base_rates(code, product, d.get('term') or '', d.get('gubun') or '', BASE_PREM)
            bm, by, tiers = _premium_tiers(code, product, d.get('term') or '', d.get('gubun') or '', m, y)
            styles = _gubun_styles(d.get('gubun')) or ['일반']
            entries.append({
                'code': code, 'product': product, 'style': tuple(styles), 'main_style': styles[-1] if len(styles) == 1 else '일반',
                'ty': ty, 'tys': tys, 'm': m, 'y': y, 'basis': basis, 'bm': bm, 'by': by, 'tiers': tiers,
            })

    # 같은 (회사, 상품, 스타일조합, 요율, 근거) 행을 하나의 규칙으로 묶는다
    merged = collections.OrderedDict()
    for e in entries:
        key = (e['code'], e['product'], e['style'], e['m'], e['y'], _name_free_basis(e['basis'], e['product']), e['bm'], e['by'], json.dumps(e['tiers'], sort_keys=True))
        merged.setdefault(key, {'code': e['code'], 'product': e['product'], 'style': e['style'],
                                'm': e['m'], 'y': e['y'], 'basis': e['basis'], 'tys': set(),
                                'bm': e['bm'], 'by': e['by'], 'tiers': e['tiers']})
        if e.get('tys') is None:
            merged[key]['tys'].update(range(1, MAX_TERM_YEAR + 1))
        else:
            merged[key]['tys'].update(y for y in e['tys'] if 1 <= y <= MAX_TERM_YEAR)

    # 스타일 단어(간편·표준·갱신·기본·보증)가 상품명에 없어도 계산되도록,
    # 납기별 대표 요율(일반 스타일 우선)의 '일반 규칙'을 스타일 규칙과 별도로 하나씩 둔다.
    by_term_rep = {}
    for e in entries:
        if e.get('tys') is None:
            continue
        for _ty in e['tys']:
            if not (1 <= _ty <= MAX_TERM_YEAR):
                continue
            node = by_term_rep.setdefault((e['code'], e['product'], _ty), {})
            rank = 0 if e['style'] == ('일반',) else (1 if len(e['style']) == 1 else 2)
            if rank < node.get('rank', 9):
                node.update({'rank': rank, 'm': e['m'], 'y': e['y'], 'basis': e['basis'],
                             'bm': e['bm'], 'by': e['by'], 'tiers': e['tiers']})
    for (code, product, ty), v in by_term_rep.items():
        key = (code, product, ('일반',), v['m'], v['y'], _name_free_basis(v['basis'], product), v['bm'], v['by'], json.dumps(v['tiers'], sort_keys=True))
        merged.setdefault(key, {'code': code, 'product': product, 'style': ('일반',),
                                'm': v['m'], 'y': v['y'], 'basis': v['basis'], 'tys': set(),
                                'bm': v['bm'], 'by': v['by'], 'tiers': v['tiers']})
        merged[key]['tys'].add(ty)

    # 상품별 스타일 존재 여부 파악
    style_by_product = {}
    for (code, product, style, m, y, _b, _bm, _by, _t) in merged:
        style_by_product.setdefault((code, product), set()).add(style)

    by_company = collections.defaultdict(list)
    for v in merged.values():
        nap = [0] * 41
        for t in v['tys']:
            nap[t] = 1
        by_company[v['code']].append({'code': v['code'], 'product': v['product'], 'style': v['style'],
                                      'm': v['bm'], 'y': v['by'], 'tiers': v['tiers'],
                                      'basis': v['basis'], 'nap': nap})

    # 키워드 붙이기 — 상품명에서 뽑은 키워드 + 예전 대시보드(11월) 규칙의 현장 키워드
    #   (예전 키워드 중 다른 상품을 잘못 잡는 것은 버린다)
    kw_cache = {}
    for code, lst in by_company.items():
        prod_rules = collections.defaultdict(list)
        for r in lst:
            prod_rules[r['product']].append(r)
        for product, mine in prod_rules.items():
            kws = _gen_keywords(product)
            if code == 'KB' and ('딱좋은 요즘' in product) and ('딱좋은요즘' not in [_norm(x) for x in kws]):
                kws = kws + ['딱좋은요즘건강', '요즘건강보험']
            for k in old_keywords(code, product):
                if _norm(k) in [_norm(x) for x in kws] or len(_norm(k)) < 2:
                    continue
                # ABL '드림종신'은 더드림종신까지 잡는 과도한 키워드 — 상품별 규칙(드림종신III / 더드림종신)으로 분리
                if code == 'ABL' and _norm(k) == '드림종신':
                    continue
                bad = False
                for other in lst:
                    if other['product'] == product or not _contains(other['product'], k):
                        continue
                    for mr in mine:
                        if abs(other['m'] - mr['m']) < 0.01 and abs(other['y'] - mr['y']) < 0.01:
                            continue
                        if any(other['nap'][t] and mr['nap'][t] for t in range(1, 41)):
                            bad = True
                            break
                    if bad:
                        break
                if not bad:
                    kws.append(k)
            kw_cache[(code, product)] = kws[:8]
        for r in lst:
            r['kw'] = kw_cache[(code, r['product'])]

    rules, napgi = [], []
    for code in COMPANY_ORDER:
        lst = [r for r in by_company.get(code, []) if r['kw']]
        # 스타일 지정 규칙(간편·표준·갱신…)을 먼저, 그 다음 구체(긴) 키워드 순 —
        # 짧은 공통 키워드(예: '360 종합보장보험')가 더 긴 고유명 규칙보다 뒤에 오게 된다.
        lst.sort(key=lambda r: (0 if r['style'] != ('일반',) else 1,
                                -max(len(_norm(k)) for k in r['kw']), -sum(r['nap'])))
        for r in lst:
            kw = (r['kw'] + [None] * 8)[:8]
            terms_txt = ', '.join(str(t) for t in range(1, 41) if r['nap'][t])
            col11 = None if (not terms_txt or len(terms_txt) > 26) else terms_txt
            inc = None
            excl = None
            special = [s for s in r['style'] if s in STYLE_WORDS]
            if special:
                inc = STYLE_WORDS[special[-1]]
            # [0]순번 [1]회사 [2]기본값 [3..10]키워드 [11]납기표기 [12]익월% [13]13회% [14]구간 [15·16]구간요율
            # [17]플래그 [18]근거 [19·20]법인요율 [21]포함단어 [22]제외단어
            row = [len(rules), code, 0] + kw + [col11, r['m'], r['y'], r.get('tiers'), None, None, 0,
                                                (r['basis'] or '')[:180], None, None, inc, excl]
            rules.append(row)
            napgi.append(r['nap'])

    # ── v3.9.65 신한라이프 12월 건강보험(원(ONE) 계열) 키워드·예외 보정 ──
    #   실제 계약 엑셀 상품명 '신한(간편가입)통합건강보험원(ONE)…' 이 조견표 명칭
    #   ('통합건강보장보험원(ONE)'·'통합건강보험 원(ONE) 갱신형')과 달라 '확인 필요'로 빠지고,
    #   '라이트원/슈퍼원/케어받는암' 공통 키워드 규칙이 '라이트원 고당지알파' 10년납(50% 인정 125%)까지
    #   250% 로 잡던 문제를 시책지 각주(원(ONE)·라이트원 고당지알파 10년납 이하 비갱신 50% 인정) 기준으로 바로잡는다.
    for rr in rules:
        if rr[1] != '신한':
            continue
        kws = [x for x in rr[3:11] if x]
        nk = [_norm(x) for x in kws]
        first = nk[0] if nk else ''
        if '(3.10.5고당지알파)' in kws and '고당지알파' not in nk and any(x is None for x in rr[3:11]):
            rr[3:11] = ([x for x in kws] + ['고당지알파'] + [None] * 8)[:8]   # 괄호 없는 키워드(실제 상품명은 '…3.10.5고당지알파…')
        has_generic = any(x in ('슈퍼원', '라이트원', '케어받는암') for x in nk)
        if has_generic:
            rr[22] = ['고당']   # 라이트원 고당지알파는 공통 키워드 규칙에서 빼고 고당지알파 규칙(125%/250%)이 받는다
        is_gabshin = first in ('통합건강보험원(one)갱신형', '통합건강보험원갱신형')
        is_one = ('통합건강보장보험원' in nk) or is_gabshin
        if not is_one:
            continue
        # ① 원(ONE) 실제 계약 상품명 키워드 추가 (원(ONE) 규칙에만 — 슈퍼원·라이트원 공통 키워드 규칙에는 넣지 않는다)
        if '통합건강보험원' not in nk and any(x is None for x in rr[3:11]):
            rr[3:11] = ([x for x in kws] + ['통합건강보험원'] + [None] * 8)[:8]
        if is_gabshin and has_generic:
            rr[21] = ['갱신']   # 원(ONE) 갱신형 규칙은 갱신형 상품만 (비갱신 10년납 125% 규칙이 뒤에 따로 있다)
        if abs((rr[12] or 0) - 125.0) < 0.01 and '통합건강보장보험원' in nk:
            rr[22] = ['갱신']   # 10년납 125% 규칙(비갱신 50% 인정)은 갱신형 제외
    return rules, napgi


def _build_sky(version):
    # ── SKY 본사 12월 종신전략상품 추가지원 (SKY_DEC_JONGSHIN) ──
    tiers = [1200000, 2400000, 3600000, 6000000, 8400000, 12000000]
    keys = ['A10', 'C', 'A7']
    grade = {
        'A10': [pay for _, pay in bot.SKY_DEC_JONGSHIN['db_alhaeng'][0]],
        'C': [pay for _, pay in bot.SKY_DEC_JONGSHIN['hana_kyungyungin'][0]],
        'A7': [pay for _, pay in bot.SKY_DEC_JONGSHIN['pubon_maxpick'][0]],
    }
    sky_grade = [[t] + [grade[k][i] for k in keys] for i, t in enumerate(tiers)]
    sky_prod = [
        {'co': 'DB', 'k': ['알행플', '알행종'], 'req': None, 'terms': [10, 15, 20], 'g': 'A10', 'rate': 1,
         'corpOnly': False, 'label': 'DB 알행종 10년납↑ SKY본사 추가지원 (전 구간 350% — 익월 50% + 15회 50%)'},
        {'co': '한화', 'k': ['하나로 H종신', '하나로종신'], 'req': None, 'terms': [15], 'g': 'C', 'rate': 1,
         'corpOnly': True, 'label': '한화 하나로 15년납 SKY본사 추가지원 (법인계약만)'},
        {'co': '한화', 'k': ['경영인H정기', '경영인 H정기', '경영인'], 'req': None, 'terms': None, 'g': 'C', 'rate': 1,
         'corpOnly': False, 'label': '한화 경영인 SKY본사 추가지원 (계단식)'},
        {'co': 'DB', 'k': ['경영인'], 'req': None, 'terms': None, 'g': 'C', 'rate': 1,
         'corpOnly': False, 'label': 'DB 경영인 SKY본사 추가지원 (계단식)'},
        {'co': '푸본현대', 'k': ['원픽'], 'req': None, 'terms': [7], 'g': 'A7', 'rate': 1,
         'corpOnly': False, 'label': '푸본현대 맥스원픽 7년납 SKY본사 추가지원 (개인+법인, 계단식)'},
    ]
    # ── SKY 본사 12월 건강전략상품 추가시상 (get_sky_health_bonus) ──
    sky_health = [
        {'co': 'DB', 'k': ['생활비암', '내가고른', '건강100', '치매간병', '7대질병'], 'excl': ['표준형', '더블업', '암치료'],
         'rates': [[100000, 1], [200000, 2]],
         'label': 'DB건강 추가시상 (생활비암·내가고른·건강100·치매간병·7대질병, 표준형·더블업 암치료 제외)'},
        {'co': '흥국', 'k': ['오튼튼', '5.10.5', '3.10.5', '고당', '3.8.5.5', '3n5', '치매담은'], 'excl': [],
         'rates': [[100000, 1], [200000, 2]],
         'label': '흥국건강 6종 추가시상 (오튼튼·5.10.5·3.10.5·고당+·3.8.5.5·다사랑3N5·치매담은)'},
    ]
    # ── DB 더블업 암치료보장 SKY 건강종신 추가지원 (10년납, 15회차) ──
    sky_case = [
        {'co': 'DB', 'k': ['더블업암치료', '더블업 암치료'], 'terms': [10], 'rates': [[1, 2.5], [1200000, 3.5]],
         'label': 'DB 더블업 암치료보장 SKY 건강종신 추가지원 (10년납, 120만↓ ×250% / 120만↑ ×350%, 15회차 지급)'},
    ]
    return keys, sky_grade, sky_prod, sky_health, sky_case


def _build_nonlife(base):
    """손보 12월 최신 주차 기준 익월 기본요율 — 시책지 미업로드 회사는 0원."""
    rates = [list(x) for x in base['nonlifeRate']]
    nl = bot.NONLIFE_WEEKLY_DATA
    months = nl.get('months', {})
    cur = months.get(nl.get('current_month', ''), {})
    weeks = cur.get('weeks', {}) if isinstance(cur, dict) else {}
    if not weeks:
        return rates, None
    latest = sorted(weeks.keys())[-1]
    week = weeks.get(latest, {})
    companies = week.get('companies', {})
    aliases = {'메리츠화재': '메리츠'}  # 대시보드 표기 ↔ 챗봇 손보 DB 표기
    tracked = {'현대해상', 'KB손보', '롯데손보', '한화손보', 'DB손보', '흥국화재', '농협손보', '하나손보', '메리츠화재'}
    pending = []
    for row in rates:
        co = row[0]
        if co not in tracked:
            continue  # 챗봇이 추적하지 않는 회사(MG손해보험·AIG손보)는 11월과 같이 기본 100% 유지
        if aliases.get(co, co) not in companies:
            row[1] = 0
            pending.append(co)
    label = f"손보 12월 {latest}({week.get('period', '')})"
    return rates, {'week': latest, 'period': week.get('period', ''), 'pending': pending, 'label': label}


# ── 4순위 미거래 추천 예시: 12월 본부 주력상품 매핑 (v3.9.24) ─────────────────────
#   종신 주력은 월 30만 원 1건, 건강/보장성 주력은 월 10만 원 1건 기준.
#   각 항목의 refProd+term 으로 대시보드 REF 상품 룰(원수사 익월%·SKY 익월)을 직접 매칭하고,
#   S환산율(sf)은 생보 조견표(LIFE_PRODUCTS)의 s_factor 를 그대로 조회한다.
#   순서 = 종신·보장성 교차 우선순위 — 대시보드가 이 순서로 미거래 회사를 최대 3개 고른다.
DEC_MAIN_SPECS = [
    # ── v3.9.42: 3순위 고정 추천 3종 (정우 님 지정 — 순서·상품·납기·금액 고정) ──
    #   v3.9.57: 3순위는 이 목록의 exCalc(익월+15차월) 순위로 종신 1 + 건강 2 균형 배치 — 종신 최고 1종 + 1번 회사와 겹치지 않는 건강 10만 2종
    #   v3.9.58: 한화생명 밸류플러스보장보험 2.0(12.28 판매중지) 제거 — 11종 → 10종 (추천 목록에서만 제외, 기존 계약 계산·시책 로직 무변경)
    #   ① DB생명 백년친구 더블업 암치료보장보험 10년납 · 월 30만 원
    #   ② KB라이프 딱좋은 0540 건강보험 20년납 · 월 10만 원 (v3.9.56 건강보험 추천 기준 10만 원 통일)
    {'co': 'DB생명', 'ls': '생보', 'grp': '종신', 'label': '더블업 암보장 10년납', 'prem': 300000, 'term': 10,
     'refProd': '백년친구 더블업 암치료보장보험 1종', 'syCat': '종신', 's': ('DB', '더블업 암치료보장', '1/2종', '10년납')},
    {'co': 'KB라이프', 'ls': '생보', 'grp': '건강', 'label': '딱좋은 0540 20년납', 'prem': 100000, 'term': 20,
     'refProd': '딱좋은 0540 건강보험 (해약환급금 미지급형)', 'syCat': '건강보험',
     's': ('KB', '딱좋은 0540 건강보험', '해약환급금 미지급형', '20년납')},
    # ── 본부전략회사 (v3.9.42: 4순위 → 본부전략회사, 보장성 현대해상 제외 · KB손보 건강리모델링 추가) ──
    {'co': '푸본현대', 'ls': '생보', 'grp': '종신', 'label': 'MAX원픽 7년납', 'prem': 300000, 'term': 7,
     'refProd': 'MAX종신보험원픽', 'syCat': '종신', 's': ('푸본현대', 'MAX 종신보험 원픽', '일반가입', '7년납')},
    {'co': '흥국생명', 'ls': '생보', 'grp': '건강', 'label': '오튼튼 5.10.5 20년납', 'prem': 100000, 'term': 20,
     'refProd': '오튼튼5.10.5건강보험', 'syCat': '건강보험', 's': ('흥국', '오튼튼5.10.5건강보험', '해약환급금 미지급형', '20년↑')},
    {'co': '미래에셋', 'ls': '생보', 'grp': '건강', 'label': 'M-케어 건강보험 20년납', 'prem': 100000, 'term': 20,
     'refProd': 'M-케어 건강보험 (특약유형W가입용) 일반/간편고지', 'syCat': '건강보험',
     's': ('미래', 'M-케어 건강보험 (특약유형W가입용) 일반/간편고지', '기본형', '20년납이상')},
    {'co': '신한라이프', 'ls': '생보', 'grp': '종신', 'label': '모아Plus 5년납', 'prem': 300000, 'term': 5,
     'refProd': '신한모아더드림Plus종신보험', 'syCat': '종신', 's': ('신한', '모아더드림Plus종신', '', '5년납')},
    {'co': '라이나생명', 'ls': '생보', 'grp': '종신', 'label': 'THE채우는종신 10년납', 'prem': 300000, 'term': 10,
     'refProd': 'THE채우는 종신', 'syCat': '종신', 's': ('라이나', 'THE채우는 종신', '해약환급금 일부지급형', '10년납')},
    {'co': 'DB생명', 'ls': '생보', 'grp': '건강', 'label': '당신곁에 치매간병 20년납', 'prem': 100000, 'term': 20,
     'refProd': '백년친구 당신곁에 치매간병 (주계약기준)', 'syCat': '건강보험',
     's': ('DB', '당신곁에 치매간병', '해약환급금 미지급형', '20년납')},
    {'co': '한화손보', 'ls': '손보', 'grp': '건강', 'label': '한화 치매간병보험', 'prem': 100000, 'term': 20,
     'refProd': '한화치매간병보험무배당', 'syCat': '인보험', 's': None},
    {'co': 'KB손보', 'ls': '손보', 'grp': '건강', 'label': '건강리모델링', 'prem': 100000, 'term': 20,
     'refProd': '건강리모델링보험', 'syCat': '인보험', 's': None},
]
NONLIFE_CONVERSION = 0.92      # 손보 SKY환산율 (main.NONLIFE_RULES conversion_rate 과 동일)

# ── v3.9.60: 막바지 고정 3종 (v3.9.61: 전 팀 공통 3순위 — 순서 고정) ──
#   정우 님 지시(2026-12-30): "1순위,2순위가 없는 사람들은 1번 DB생명 더블업 30만원, 2번 라이나 어무디플랜(새로담는건강) 10만원,
#   3번 DB생명 당신곁에 치매간병 10만원 넣어줘."
#   ①·③은 DEC_MAIN_SPECS 의 같은 항목을 그대로 재사용(검증된 계산식·S환산 동일), ②만 신규 추가.
DEC_LAST_DAY_3_SPECS = [
    # ① DB생명 백년친구 더블업 암치료보장보험 10년납 · 월 30만 원 (종신)
    {'co': 'DB생명', 'ls': '생보', 'grp': '종신', 'label': '더블업 암보장 10년납', 'prem': 300000, 'term': 10,
     'refProd': '백년친구 더블업 암치료보장보험 1종', 'syCat': '종신', 's': ('DB', '더블업 암치료보장', '1/2종', '10년납')},
    # ② 라이나생명 어무디플랜(새로담는건강) 20년납 · 월 10만 원 (건강 · 새로담는 (간편)건강보험(클래식) · 해약환급금미지급형Ⅱ · S환산 1102.5‰)
    {'co': '라이나생명', 'ls': '생보', 'grp': '건강', 'label': '어무디플랜(새로담는건강) 20년납', 'prem': 100000, 'term': 20,
     'refProd': '새로담는 (간편)건강보험(클래식)', 'syCat': '건강보험',
     's': ('라이나', '새로담는 (간편)건강보험(클래식)', '해약환급금미지급형Ⅱ', '-'),
     # v3.9.62: 시책지 '핵심담보(건당) Max 400%' — 핵심담보 합산보험료 10만↑일 때만 지급이라 금액에 합산하지 않고 조건으로 병기
     'cond': {'n': '핵심담보 합산 10만↑ 시', 'y15': 400000}},
    # ③ DB생명 백년친구 당신곁에 치매간병 20년납 · 월 10만 원 (건강)
    {'co': 'DB생명', 'ls': '생보', 'grp': '건강', 'label': '당신곁에 치매간병 20년납', 'prem': 100000, 'term': 20,
     'refProd': '백년친구 당신곁에 치매간병 (주계약기준)', 'syCat': '건강보험',
     's': ('DB', '당신곁에 치매간병', '해약환급금 미지급형', '20년납')},
]


def _find_s_factor(code, kw, gubun_kw, term_kw):
    """생보 S환산 조견표(LIFE_PRODUCTS)에서 상품·구분·납기에 맞는 s_factor(‰) 조회."""
    for d in bot.LIFE_PRODUCTS:
        c = (d.get('company') or '').replace('\n', '').strip()
        if c != code:
            continue
        if kw not in (d.get('product') or ''):
            continue
        if gubun_kw and gubun_kw not in (d.get('gubun') or ''):
            continue
        if term_kw and term_kw not in (d.get('term') or ''):
            continue
        return round(float(d.get('s_factor') or 0), 2)
    return 0.0


def _build_dec_main():
    """4순위 추천 예시 매핑 + 실제 S환산율(sf) — 대시보드 JS 가 REF 룰·SY 룰로 금액을 산출한다."""
    out = []
    for sp in DEC_MAIN_SPECS:
        sf = _find_s_factor(*sp['s']) if sp['ls'] == '생보' else None
        out.append({'co': sp['co'], 'ls': sp['ls'], 'grp': sp['grp'], 'label': sp['label'],
                    'prem': sp['prem'], 'term': sp['term'], 'refProd': sp['refProd'],
                    'syCat': sp['syCat'], 'sf': sf})
    return out


def _build_dec_last_day3():
    """v3.9.61: 전 팀 공통 3순위 막바지 고정 3종(순서 고정 · decMain 과 같은 스키마)."""
    out = []
    for sp in DEC_LAST_DAY_3_SPECS:
        sf = _find_s_factor(*sp['s']) if sp['ls'] == '생보' else None
        out.append({'co': sp['co'], 'ls': sp['ls'], 'grp': sp['grp'], 'label': sp['label'],
                    'prem': sp['prem'], 'term': sp['term'], 'refProd': sp['refProd'],
                    'syCat': sp['syCat'], 'sf': sf})
        if sp.get('cond'):
            out[-1]['cond'] = dict(sp['cond'])
    return out


def _now_kst():
    tz = bot.datetime.timezone(bot.datetime.timedelta(hours=9))
    return bot.datetime.datetime.now(tz)


def _build_sisang_basis(version, nonlife_info):
    today = _now_kst()
    parts = [
        '스카이 2026년 12월 영업지원안(SKY_12월: 종신전략·건강전략·DB 더블업 건강종신)',
        '생보 원수사 시상 12월(15개 사 시책지 반영 · 삼성·처브 시책지 대기중 0원)',
    ]
    if nonlife_info:
        pending = nonlife_info.get('pending') or []
        parts.append(nonlife_info['label'] + (f" · {'·'.join(pending)} 시책지 대기중 0원" if pending else ''))
    parts.append('조견표 26.12.02(878행)')
    parts.append(f"챗봇 v{version} · {today.strftime('%Y-%m-%d %H:%M')} 생성")
    return ' / '.join(parts)


def build_dashboard_ref(*args, **kwargs):
    """주차별 요율은 SY 엔진이 계약일로 따로 계산한다 — 건별 요율표는 종전 기준 주차(흥국 3~4주차·신한 1주차)로 고정."""
    bot.DEC_WEEK_DAY_PIN.update({'흥국': 14, '신한': 1})
    try:
        return _build_dashboard_ref(*args, **kwargs)
    finally:
        bot.DEC_WEEK_DAY_PIN.clear()


def _build_dashboard_ref(version=None):
    """__REF_DATA__ 12월 기준 JSON dict 반환(서버 내 캐시)."""
    version = version or getattr(bot.app, 'version', None) or SERVER_VERSION
    key = ('ref', version)
    if key in _CACHE:
        return _CACHE[key]
    with open(BASE_JSON_PATH, encoding='utf-8') as f:
        base = json.load(f)

    rules, napgi = _build_rules(base)
    keys, sky_grade, sky_prod, sky_health, sky_case = _build_sky(version)
    nonlife_rate, nonlife_info = _build_nonlife(base)

    ref = {
        'rules': rules,
        'napgi': napgi,
        'mapping': base['mapping'],
        'nonlifeRate': nonlife_rate,
        'skyGrade': sky_grade,
        'skyProd': sky_prod,
        'maint': base['maint'],
        'maintTable': base['maintTable'],
        'skyGradeKeys': keys,
        'skyAdvance': base.get('skyAdvance', []),
        'sisangBasis': _build_sisang_basis(version, nonlife_info),
        'skyOverflow': False,
        'skyPay': base.get('skyPay', {'next': 0.5, 'm13': 0.5}),
        'skyHealth': sky_health,
        'skyCase': sky_case,
        'decMain': _build_dec_main(),   # v3.9.42: 앞 3개 = 3순위 고정 추천 3종, 나머지 = 본부전략회사 목록(S환산율 포함)
        'decLastDay3': _build_dec_last_day3(),  # v3.9.60: 막바지 고정 3종(v3.9.61: 전 팀 공통 3순위 · 순서 고정)
        # 대시보드 배지 표시용 메타(엔진은 쓰지 않음)
        'meta': {
            'version': version,
            'basisMonth': '2026-12',
            'generatedAt': _now_kst().isoformat(timespec='seconds'),
            'ruleCount': len(rules),
            'lifeProductCount': len(bot.LIFE_PRODUCTS),
        },
    }
    _CACHE[key] = ref
    return ref


if __name__ == '__main__':
    import sys
    out = build_dashboard_ref()
    path = sys.argv[1] if len(sys.argv) > 1 else '/workspace/tmp/dashboard-ref/ref_dec.json'
    with open(path, 'w', encoding='utf-8') as f:
        json.dump(out, f, ensure_ascii=False)
    print('wrote', path, 'rules', len(out['rules']))
