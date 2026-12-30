# skyblue-kakao-bot — Claude Code 작업 지침 (CLAUDE.md)

> 이 파일을 저장소 루트(`skyblue-kakao-bot/`)에 그대로 넣고 Claude Code가 읽게 하세요.
> 상세 배경·아키텍처·API·데이터 스펙은 같은 패키지의 `HANDOFF_DASHBOARD_AND_CHATBOT.md`,
> 챗봇 콘솔 미니앱은 `HANDOFF_CHATBOT_CONSOLE.md`에 있습니다.
> 최종 갱신: 2026-12-30 · **v3.9.61** (커밋 `3c15989`)

---

## 공동 관리 규칙 (최총무 ↔ Claude Code)

- 작업 시작 전 반드시 `git pull --rebase origin main` 후 라이브 `GET /` 버전을 확인한다.
- 수정 후 버전 번호를 패치 증가시키고 `DECEMBER_TRANSITION_NOTES.md`에 1~2줄 변경 기록을 남긴다.
- 역할 분담: 최총무 = 드라이브 전단지·계약 엑셀 자동 감지/동기화, 시책 반영, 배포 후 유지율·서버 상태 감시 / Claude Code = 화면 디자인·기능 개편·코드 정리.
- 배포 후 Render `/tmp` 초기화 주의 — 계약 엑셀(`hasFile: true`)과 유지율 스냅숏(`2026-11` 44팀·`2026-12` 33팀) 복구를 확인한다.

## 1. 프로젝트 개요

- **저장소**: `jwchoi2313-alt/skyblue-kakao-bot` (main 브랜치)
- **라이브**: https://skyblue-kakao-bot.onrender.com — **Render 자동 배포** (main에 push → 재배포)
- **현재 버전**: `v3.9.61` — `main.py`의 `FastAPI(title=..., version="3.9.61")`, `dashboard_ref.py`의 `SERVER_VERSION = '3.9.61'`
- **한 서버에서 두 제품이 돈다**
  1. **카카오톡 정산 챗봇** — 카카오 i 오픈빌더 스킬 `POST /skill/calculate` (본부 설계사용 수수료·시책 계산)
  2. **본부장 전용 소득면담 대시보드** — `GET /dashboard` (`ADMIN_KEY` 로그인 잠금, 35팀 소득면담 리포트·2차년도 시상 예정·카톡보내기·게시판 3종)
- **기준 월**: 2026년 12월
  - 생보: 조견표 26.12.02 · **878행 · 17개 사** (`master_life_products.json`), 12월 시책지 반영 17개 사(삼성생명·처브라이프는 시책지 대기 → 시상 0원)
  - 손보: 12월 **5주차(12.28~31) 7개 사** 반영 — KB손보·한화손보·DB손보·롯데손보·현대해상·흥국화재·메리츠화재 / **대기 2개 사 = 농협손보·하나손보 (0원)**
- **라이브 계약 엑셀(참고)**: `생.손보계약사항_관리자_261230_전체계약.xlsx` — **1,435건 · 35팀**, 계약일자 `2025-09-24 ~ 2026-12-29`
  - 이 엑셀은 **서버 메모리 · `/tmp`에만** 존재한다. GitHub에 절대 커밋하지 않는다.
- **상시 가동**: Render 무료 플랜은 15분 무요청 시 슬립 → 외부 10분 간격 핑으로 깨워 둔다(서버 코드 아님, 정상 응답 0.1~0.3초).

---

## 2. 최정우 님 작업 원칙 (매우 중요 — 이 순서대로 판단)

1. **이미 검증된 계산식·수식은 재검증하지 말 것.** 요청된 부분/사람별 배치만 최소 수정한다.
2. **단순 장표·추천 수정은 기본 숫자·수식만 1회 확인하고 바로 푸시·배포.** 초안을 빨리 보여 준다.
3. **전수 검증은 변경이 클 때만** 수행한다(규칙·엔진·대량 데이터 변경 시). 소규모 수정에 전체 테스트를 돌려 속도를 떨어뜨리지 않는다.
4. **배포 후 Render 재기동으로 `/tmp`가 초기화된다 → 반드시 확인·복구**
   - 계약 엑셀: `GET /api/dashboard-excel/status`의 `hasFile` 확인. 비어 있으면 첫 `/api/dashboard-excel` 접속 시 브릿지 자동복구 또는 `POST /api/dashboard-excel/sync-drive`로 복구되는지 확인.
   - 유지율 스냅숏: **`2026-11`(44팀) · `2026-12`(33팀)** — `POST /api/dashboard-prev-retention`으로 저장된 상태인지 확인·복구.
5. **임의 계산·추정 금지.** 매칭이 갈리면 퀵버튼으로 되묻는다(아무 행이나 집어 계산하지 않음).
   - 시책지에 이름이 없는 상품은 시상 **`0원`**(수수료는 정상 계산).
   - `20년납 이상/↑` 표기는 대표 납기 **`20년납`**으로 분류(5·7·10·15년납은 정확 일치).
   - 조견표·시책지 **모두**에서 빠진 상품은 단종.
   - **본인계약**(계약자·피보험자·수익자 중 설계사 본인)은 시상 제외 — 단, 시책지에 본인계약 인정 문구가 있으면 `__SY_RULES__.OWN` 예외로 인정(최초 1건 등).
   - **미입고 회사·주차는 이전 달/이전 주차 폴백 없이** `시책지 대기중 · 0원`.
6. **배포는 라이브 실반영 확인까지**: `GET /`의 `version`, `/api/dashboard-ref`의 `meta.version`, 라이브 `/dashboard` 코드 마커 확인. Render 반영은 push 후 수십 초~수 분 시차가 있다.
7. **작업 중 진행 상황을 즉시 공유**(접수 → 원인 → 반영 → 라이브 확인). 침묵을 가장 싫어한다.

---

## 3. 핵심 파일 구조 (저장소 루트)

| 파일 | 역할 |
|---|---|
| `main.py` | FastAPI 단일 서버(~9,200줄). 카카오 스킬 라우터, 생보/손보 계산·시책 엔진(`get_life_incentive`·`calculate_life`·`calculate_nonlife`), 대시보드 인증·엑셀 API, 계산기 API. 파일 머리 docstring에 버전별 변경이력이 누적되어 있음 → **버전 올릴 때 한 줄 추가** |
| `dashboard.html` | 대시보드 단일 HTML(~2.1MB, 8,600줄). CSS·JS 엔진(`Engine.buildEngine`, `SYEngine`, `exCalcC`, 카톡 Canvas, 게시판 3종) + **내장 `window.__REF_DATA__`** + **`window.__SY_RULES__`** + 인쇄용 `#v2Print`·`#bulkPrint`. 직접 수정하고, REF는 `dashboard_ref.build_dashboard_ref()`로 **재생성**한다 |
| `dashboard_ref.py` | `GET /api/dashboard-ref` 및 내장 REF 생성기. `SERVER_VERSION`. `DEC_MAIN_SPECS`(10종 — 앞 2종은 3순위 후보였음, 나머지 8종은 본부전략회사) / `DEC_LAST_DAY_3_SPECS`(3종) |
| `dashboard_ref_base.json` | REF 생성 기반 JSON |
| `master_life_products.json` | 생보 17개 사 S환산 조견표 **878행** (`sheet, company, product, gubun, term, s_factor, raw_factor, ...`) |
| `nonlife_weekly_incentives.json` | 손보 월·주차 시책 DB. `current_month: "2026-12"`, `months.2026-12.weeks["1주차"~"5주차"]` — 각 주차 `period`·`companies`(회사별 `주력`·`일반`·`below_100k`, `flyer`, `note`) |
| `flyers/` | 시책지 원본 이미지 115개(11월·12월). 12월 54개(5주차 7개 사 포함). `/flyer-img/{filename}`·`/flyer/{company}`로 서빙 |
| `family_overrides_seed.json` | 본인·가족 체크 시드 257건(**본인 89 · 가족 168**). 분류값만 저장(키는 `보험사|증권번호`) |
| `auth_db.json` | 참여자·관리자·차단 명단(런타임). GitHub 커밋은 기본 차단(`AUTH_PUSH_TO_GITHUB=0`) |
| `requirements.txt` | fastapi, uvicorn, pydantic, openpyxl |
| `DECEMBER_TRANSITION_NOTES.md` | v3.9.x 상세 변경 메모(최신 v3.9.61이 맨 위) |

**저장소 밖 작업용 보조물(이 패키지에는 미포함)**: `apply_v39xx_*.py` 패치 스크립트, 테스트 스크립트(`test_v39xx_*.py`·`verify_live_*.py`), `downloads/소득면담_대시보드_12월_실시간연동.html`(대시보드 배포용 사본 — `dashboard.html`과 동일하게 유지).
`kakao-chatbot/` 폴더의 11월 프로토타입(Flask)은 배포 대상이 아니다.

---

## 4. 배포 루틴 (짧게)

1. **수정** — `main.py` / `dashboard.html` / `dashboard_ref.py` / `nonlife_weekly_incentives.json` 중 필요한 곳만.
2. **버전 3곳 통일**
   - `main.py`: `version="3.9.xx"` + docstring에 `- v3.9.xx: ...` 한 줄
   - `dashboard_ref.py`: `SERVER_VERSION = '3.9.xx'`
   - `dashboard.html`: 버전 폴백(`meta.version || '3.9.xx'`) + **내장 `__REF_DATA__` 재생성**
     ```python
     import os, sys, json
     sys.path.insert(0, '.')
     os.environ.setdefault('ADMIN_KEY', 'test-secret')   # 로컬 생성용 더미 — 실제 키 아님
     import dashboard_ref as DR
     ref = DR.build_dashboard_ref('3.9.xx')
     # dashboard.html의 '<script>window.__REF_DATA__ = ' ~ '</script>' 블록을
     # json.dumps(ref, ensure_ascii=False, separators=(',', ':'))로 교체
     ```
3. `dashboard.html` → `downloads/소득면담_대시보드_12월_실시간연동.html` 복사, `DECEMBER_TRANSITION_NOTES.md`에 항목 추가.
4. **로컬 최소 검증**: `python -c "import main; print(main.app.version)"`, 변경 부분 1~2건(숫자·표시)만 확인.
5. **커밋·푸시(main)** → Render 자동 배포 → 라이브 확인:
   - `curl https://skyblue-kakao-bot.onrender.com/` → `version` = 새 버전
   - `curl https://skyblue-kakao-bot.onrender.com/api/dashboard-ref` → `meta.version`
   - `/api/dashboard-excel/status`(인증) → 파일·유지율 스냅숏 확인·복구
6. **비밀값 금지**: `ADMIN_KEY` 실제 값·GitHub 토큰·Apps Script URL은 코드·문서·커밋에 절대 쓰지 않는다. 문서 예시는 `<ADMIN_KEY>` 같은 플레이스홀더만.

---

## 5. 절대 되돌리면 안 되는 결정 (회귀 금지)

- **승인제 폐지**(v2.9.0) · **초대코드 인증 폐지**(v3.8.4) — 누구나 바로 이용. 초대코드 문자열을 입력하면 "초대코드 없이 이용 가능" 안내만 반환.
- **`°과거모음` 폴더 시책 반영 제외** — 드라이브 시책 동기화는 파일명에 해당 월이 든 것만 반영.
- **12월 미입고 주차에 11월 폴백 금지** → `대기중 · 0원`.
- **한화생명 밸류플러스보장보험 2.0(12.28 판매중지) 추천 제외** — `decMain`/`DEC_MAIN_SPECS`에서 제거됨(11종→10종). 재추가 금지.
- **3순위 소득관리 추천 = 전 35명 공통 `decLastDay3` 3종**(v3.9.61, 순서 고정):
  ① DB생명 더블업 암보장 10년납 30만(종신) → ② 라이나생명 어무디플랜(새로담는건강) 20년납 10만(건강) → ③ DB생명 당신곁에 치매간병 20년납 10만(건강).
  KB라이프·미래에셋은 3순위에서 제거됨. `showEx = showAll || (!P1.length && !P2.length)`(1·2순위 없는 팀은 체크 없이 바로 노출).
- **카톡보내기**: 모바일 세로형 **1080×1790** Canvas PNG. 상단 우측 칸 **`익월·2차년 총확보` = 앞으로 1년(향후 12개월) 받을 총 금액** = 익월 예상 `e20` + 향후 12개월 2차년 시상 `sy12m`(pm ∈ [ym+1, ym+12]) + 당월 계약 분급 `maint`. 왼쪽 칸 `이번달 적립 (분급+시책)`은 당월 기준.
- **인쇄**: A4 세로 210×297mm **요약 2쪽 / 전체 4쪽**, 전체발행 1인 1장(양면 = 2쪽). PC 화면은 가로 와이드(`#v2Board`).
- **당월 신계약 현황**: 같은 주차·보험사·상품·보종·납기·본인/인정 여부 묶음 표시 + **최초 계약일자 오름차순 정렬**(v3.9.60).
- **본인·가족계약 파일**(파일명에 `본인가족`·`가족계약`·`본인·가족` 등)은 **전체 계약 엑셀을 절대 덮어쓰지 않는다** — 브릿지 `exclude=family`, `family_file_ignored`, 업로드 400 `family_file_rejected`.
- **우측 고정 게시판 3종**(`window.BOARDS`): `소득면담리포트` | `본부계약관리` | `수수료·시책 계산기` — 레지스트리에 항목을 추가해 확장하는 구조 유지.
- **호칭 규칙**(`window.getTeamTitle`): 총괄이사 2명 · 지점장 3명 · 그 외 팀장 (명단은 `dashboard.html`의 `TEAM_TITLE_MAP`).
- **고객 계약 엑셀·`auth_db` 실데이터는 Git 커밋 금지.** 서버 메모리·`/tmp`에만.

---

## 6. 자주 쓰는 확인 명령

```bash
curl -s https://skyblue-kakao-bot.onrender.com/                 # {"status":"healthy","version":"3.9.61","total_life_products":878}
curl -s https://skyblue-kakao-bot.onrender.com/api/dashboard-ref | head -c 300   # meta.version 확인 (인증 없음 · CORS *)
# 카카오 스킬 테스트
curl -s -X POST https://skyblue-kakao-bot.onrender.com/skill/calculate \
  -H 'Content-Type: application/json' \
  -d '{"userRequest":{"utterance":"흥국생명 20만원","user":{"id":"claude-test"}}}'
```
- 대시보드 로그인: `GET /dashboard?key=<ADMIN_KEY>` → 303 리다이렉트 + `skyblue_dashboard_session` 쿠키(12시간, HttpOnly)
- 관리 API 인증: 세션 쿠키 또는 `X-Admin-Key: <ADMIN_KEY>` / `Authorization: Bearer <ADMIN_KEY>`
- 전체 엔드포인트 표·스키마·열린 과제는 `HANDOFF_DASHBOARD_AND_CHATBOT.md`.

---

## 7. 작업 전 체크리스트

- [ ] 이번 요청이 **계산 엔진 변경**인가, **표시·배치 변경**인가? (표시·배치면 엔진·`__SY_RULES__`를 건드리지 않는다)
- [ ] 새 파일·커밋·문서에 비밀값·고객 데이터가 없는가?
- [ ] 버전 3곳 + 내장 `__REF_DATA__` + `downloads` 사본 + 노트 갱신
- [ ] push 후 라이브 버전 · 계약 엑셀 · 유지율 스냅숏 확인
