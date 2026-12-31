import urllib.parse
import urllib.request
import urllib.error
# -*- coding: utf-8 -*-
"""
스카이블루에셋 카카오톡 챗봇 스킬 서버 (단일 파일 독립 실행형)
- 생보사 17개 사 638개 상품 S환산 조견표 완벽 탑재
- 생보사/손보사 12월 공식 수수료 및 시책 엔진 (v3.9.25: 26.12.21 드라이브 ☆시책/손해보험/4주차 KB손보 12월 4주차 전단지(12.21~27) 반영 — 인보험 기본 100%·펫보험 300%(1~31일, 익월), SKY 월간평가 260%·자체운영 2차년도 170%(익월, 월납P 10만↑), 13회차 유지 인보험 가동 100%·주력보종(간편+종합+자녀+운전자) 100%(21~27일) → 주력 730%(익월360+13회차370)·일반 630%(익월360+13회차270), 10만원 미만은 기본 100%만, KB 멤버스(10~12월 연속, 20만↑60만~150만↑450만) 100%는 연속 조건 별도(단건 제외). 12월 4주차는 KB손보 1개 사 반영, 나머지 8개 사(메리츠·DB손보·한화손보·현대해상·롯데손보·흥국화재·농협손보·하나손보)는 4주차 시책지 대기중 · 시상 0원. /dashboard __SY_RULES__ KB손보 12/21~27 인보험 가동·주력보종 규칙 추가, 내장 __REF_DATA__ v3.9.25 재생성(nonlifeRate 4주차 기준 · 나머지 8개 사 0원). 버전 3.9.25. v3.9.24: 26.12.21 /dashboard '이번 달 소득관리 포인트' ④ 미거래 원수사 추천 예시 — 12월 본부 주력상품(종신 30만 원 / 건강·보장성 10만 원 1건 기준)을 각 회사 실제 REF 상품 룰(정확한 S환산율·익월 수수료%[선지급/분급]·원수사 익월시상·SKY 익월시상)과 15차월 SY 시책(2차년도 시책 엔진)에 직접 연결 · 종신주력·건강주력 교차 우선순위 상위 3개 · REF.decMain 신설(dashboard_ref.py) · 선지급/분급 전환 시 익월 재계산
- v3.9.67: 본부장 전체 요약 순위를 SKY환산 기준으로 고정·표기.
- v3.9.66: 본부장 전체 요약 2차년도 예정액 정렬 수정.
- v3.9.65: 26.12.30 신한라이프 건강보험 12월 프로모션 원본(신한라이프 건강 12월.jpg) 반영 — 위너(대상: 원(ONE)(갱신형 포함)·슈퍼원·라이트원·라이트원 고당지알파·케어받는암보험, 10년납 이하 비갱신 원(ONE)·라이트원 고당지알파는 보험료 50% 인정/특약별) · 익월 250% · 13회차 유지 업적 1~4주차(1주차 70/150/250/480/720만, 2·3주차 56/120/200/400/600만 + 추가 14/30/50/80/120만(2주차=1주차 7만↑·3주차=1·2주차 중 7만↑), 4주차 42/90/150/320/480만) · 11~12월 연속가동 42/66/96만 · 집중연속가동 24/40/60만 · 12월 연말 프로모션 42/88/128/235/335만(12/1~13 7만↑) · 신한 멤버십(10~12월 3개월 연속 또는 11~12월 2개월 달성 1회, 30/60/90/120/150만 모두투어 여행POINT). /dashboard __SY_RULES__ 신한 건강 12월 규칙 11~12월 연속·집중연속을 2026-12로 이동(12월 확보 15차월 반영), 멤버십 조건 11·12월 2개월(3개월 연속 포함)로 수정, 원본 대상 외 one더우먼·one더케어 키워드 제거, REF 신한 원(ONE) 실제 상품명(통합건강보험원) 키워드·고당·갱신 예외 보정. 버전 3.9.65.
- v3.9.64: DB손보 플래티넘FC 대상 조건·하나손보 더블시상(전월·당월) 조건 지점 확인 반영.
- v3.9.63: 12월 생보 시책지·손보 1~5주차 시책지 전수 대조 후 오류 수정(상세 DECEMBER_TRANSITION_NOTES.md).
- v3.9.62: 26.12.30 라이나생명 핵심담보 400% 조건 표시 — 시책지상 새로담는은 '건당 핵심담보 합산보험료 10만↑'일 때만 지급되므로 챗봇 산출근거에 조건 문구 추가(금액 계산은 그대로), /dashboard 3순위 어무디플랜은 15차월 170만 원을 유지하고 '핵심담보 합산 10만↑ 시 +40만' 병기(화면·인쇄·카톡), 브레인케어(건당보험료 10만↑)는 12월 2차년도 규칙에 400% 추가. 버전 3.9.62
- v3.9.61: 26.12.30 /dashboard 소득관리 포인트 3순위 막바지 고정 3종(REF decLastDay3) 전 35명 공통 적용 — 정우 님 지시('강숙경, 강태숙 3순위에 KB라이프와 미래에셋이 있는데 라이나랑 DB생명으로 바꾸라니까')에 따라 lastDay3 = (DEC_LAST_DAY3.length >= 3) 로 1·2순위 유무와 무관하게 전원 3순위 = ① DB생명 더블업 암보장 10년납 30만(종신) ② 라이나생명 어무디플랜(새로담는건강) 20년납 10만(건강) ③ DB생명 당신곁에 치매간병 20년납 10만(건강) · 라벨 '남은 기간 막바지 추천' · '고정 3종 · 계약 1건 기준'(1·2순위 없음 문구 제거) · 카톡 TOP3 pickTop3 는 DOM 3순위 ex 줄을 sy-off 여부와 무관하게 읽어 빈자리를 이 3종으로 채움. showEx = showAll || (!P1.length && !P2.length)(1·2순위 없는 팀은 체크 없이 바로 노출 유지, 1·2순위 있는 28명은 체크·인쇄 여백 시 노출 유지). + 카톡보내기 상단 우측 칸 '익월·2차년 총확보' = 앞으로 1년 동안 받을 총 금액(익월 예상 m.e20 + 향후 1년 2차년도 시상예정 sy12m[pm ∈ ymAdd(meta.ym,1)~ymAdd(meta.ym,12)] + 당월 계약 분급수수료 mp.maint), 보조줄 '익월 … · 1년시상 … · 분급 …' (왼쪽 칸 '이번달 적립 (분급+시책)' 그대로). 계산 엔진·__SY_RULES__·유지율·본인계약·게시판·stats 무변경. 버전 3.9.61.\n- v3.9.60: 26.12.30 /dashboard 소득관리 포인트 — 1·2순위가 둘 다 없는 팀장 전용 막바지 고정 3종(REF decLastDay3 · 순서 고정): ① DB생명 더블업 암보장 10년납 30만(종신) ② 라이나생명 어무디플랜(새로담는건강) 20년납 10만(새로담는 (간편)건강보험(클래식) · S환산 1102.5‰) ③ DB생명 당신곁에 치매간병 20년납 10만(건강). !P1.length && !P2.length 이면 syCoachAll 체크와 무관하게 3순위에 고정 3종 바로 표시(라벨 '남은 기간 막바지 추천' · '1·2순위 없음 · 고정 3종'), 1·2순위가 하나라도 있으면 기존 decMainBalanced3() 유지. + 당월 신계약 현황 표(contractsHtml)를 묶음 대표(최초) 계약일자 오름차순으로 정렬(같은 날짜 기존 순서 유지 · 합계·금액·그룹핑 로직 무변경). 계산 엔진·__SY_RULES__·유지율·본인계약·게시판 무변경. 버전 3.9.60.\n- v3.9.59: 26.12.29 드라이브 ☆시책/손해보험/5주차 현대해상·흥국화재·메리츠화재 12월 5주차 전단지(12.28~31) 반영 — 현대해상: 인보험 100%·펫보험 300%(1~31일, 익월), SKY 월간평가 260%·2차년도 170%(월납P 10만↑), 13회차 유지 인보험 가동 100%(28~31일, 10만↑10만·20만↑20만·30만↑30만·50만↑50만) → 주력·일반 동일 630%(익월360+13회차270), 10만원 미만 100%. 4주차 주력보종 200%는 종료. 하이클래스(10~12월 연속 최대 100%/누계 100만↑ 70만)는 연속 조건 별도. 흥국화재: 기본 인보험 100%(익월), 13회차 유지 인보험 시상 100%(28~31일) → 주력·일반 동일 200%(익월100+13회차100), 10만원 미만 100%. 4분기 윈터 Festival(10~12월 연속 최대 300%)은 연속 조건 별도 · 3주차 전략담보 추가 100%는 5주차 시상안에 없음(종료). 메리츠화재: 12월 정규 인보험 100%·재물&단체 100%·펫퍼민트 300%(익월), SKY 자체시상 260%·2차년도 170%(12.1~31, 월납P 10만↑), 13회차 인보험 100%(28~31일, 10만↑10만~50만↑50만) → 주력·일반 동일 630%(익월360+13회차270), 10만원 미만 100%. 4주차 주요상품(통합·간편·어린이·운전자) 100%는 5주차 시상안에 없음(종료). 메리츠클럽 플러스(MC PLUS+, 10~12월 연속 최대 300%)는 연속 조건 별도. 12월 5주차는 7개 사(KB손보·한화손보·DB손보·롯데손보·현대해상·흥국화재·메리츠화재) 반영, 나머지 2개 사(농협손보·하나손보)는 5주차 시책지 대기중 · 시상 0원. /dashboard __SY_RULES__ 현대해상·흥국화재·메리츠화재 12/28~31 인보험 가동(시상) 100% 규칙 3개 추가, 내장 __REF_DATA__ v3.9.59 재생성(nonlifeRate 5주차 기준 · 7개 사 100, 농협손보·하나손보 0원). 버전 3.9.59.\n- v3.9.58: 26.12.29 한화생명 밸류플러스보장보험 2.0 판매중지(12.28) 반영 — /dashboard REF decMain(DEC_MAIN_SPECS)에서 '한화생명 밸류플러스 2.0 5년납'(월 50만) 제거(11종 → 10종). 3순위 추천(종신 1 + 건강 2)은 decMainBalanced3()로 그대로 [DB생명 더블업 암보장 10년납 30만 → KB라이프 딱좋은 0540 20년납 10만 → 미래에셋 M-케어 건강보험 20년납 10만]. 한화생명 종신 실적 회사 카드의 '종신 추가 추천'은 같은 회사 종신 후보가 없어져 decMain 종신 1순위(DB생명 더블업 암보장 10년납)로 자동 대체. 기존 체결 계약 계산(엔진·__SY_RULES__·조견표·시책·유지율·본인계약·게시판) 무변경. 버전 3.9.58.
- v3.9.57: 26.12.29 /dashboard 소득관리 포인트 3순위 추천·카톡카드 TOP 3 균형 배치 — 정우 님 지시('기민정 팀장의 경우 종신만 3개가 추천되는데 종신은 가장 큰거 더블업 30만원 하나만 넣어줘. 더할게없다고 종신만 추천할순 없고 난이도가 쉬운 건강도 도전해야지. 골고루 해줘.')에 따라 3순위 exList를 decMainBalanced3()로 교체 — ① 종신(grp==='종신') exCalc 최고 1종 DB생명 더블업 암보장 10년납 30만(익월 2,208,744+15차월 2,450,000=4,658,744) ②③ 건강(grp!=='종신', prem 100000) 중 1번 회사(DB생명)와 겹치지 않는 exCalc 상위 2종 KB라이프 딱좋은 0540 20년납 10만(2,440,300)·미래에셋 M-케어 건강보험 20년납 10만(2,023,900) → 종신 1 + 건강 2 라벨 '종신 1 · 건강 2 추천' (종신 추가 추천 3종·본부 전략상품 추천 3종·고정 3종의 종신 2~3개 편중 제거, 1·2순위 회사라도 3순위 카드에서 빼지 않는 기존 원칙 유지). 카톡카드 TOP 3 pickTop3: ex 빈자리 보충 시 이미 picks에 종신 ex가 있으면 건강(grp!=='종신') 우선 선택 — data-grp 속성을 3순위 카드 줄·회사 카드 '종신 추가 추천/다음 추천' 줄에 부여하고 collectCoach·candidateOf로 전달. 1순위 회사 카드 안의 종신 추가 추천(한화생명 밸류플러스 등)·다음 추천은 그대로 유지. 손보 3주차↑ 정책·상품명 접두어 정리·건강 10만 원 기준·계산 엔진·SYEngine·__SY_RULES__·유지율·본인계약·게시판 무변경. 버전 3.9.57.\n- v3.9.56: 26.12.29 /dashboard 소득관리 포인트 건강보험 추천 기준 금액 10만 원 통일 — 정우 님 지시('건강보험을 추천하면 10만원 기준으로 해줘. 20~30만원씩은 힘들고 10만원 구간이 좋아')에 따라 REF decMain의 KB라이프 딱좋은 0540 20년납 prem 200000(20만) → 100000(10만). 건강 grp 추천 6종 중 20만 원 항목은 이 1건뿐(나머지 흥국생명 오튼튼·미래에셋 M-케어·DB생명 치매간병·한화손보 치매간병·KB손보 건강리모델링은 이미 10만, 종신 3종 DB생명 더블업 30만·한화생명 밸류플러스 2.0 50만·푸본현대·신한·라이나 30만은 그대로). 3순위 고정 추천 ③·건강 구간 완료 팀의 '다음 추천'·exCalc 익월/15차월이 10만 기준으로 자동 재계산(딱좋은 건강 구간 10만↑ 180만·익월 원수사 300%+수수료). 계산 엔진·SYEngine.compute·__SY_RULES__·유지율·본인계약·게시판 무변경. 버전 3.9.56.\n- v3.9.55: 26.12.29 드라이브 ☆시책/손해보험/5주차 DB손보·롯데손보 12월 5주차 전단지(12.28~31) 반영 — DB손보: 인보험 100%·반려견/반려묘 200%(12.1~31, 익월), SKY 월간평가 260%·2차년도 170%(익월, 월납P 10만↑), 13회차 유지 — 주간가동시상 100%(12.28~31, 5만↑5만·10만↑10만·20만↑20만·30만↑30만·50만↑50만) + 플래티넘FC 특별시상 100%[26.3Q 그린 플래티넘 포함](12.1~31, 10만↑10만~150만↑150만) → 주력·일반 동일 730%(익월360+13회차370), 10만원 미만 100%. 4주차의 주력상품시상 100%(12.21~27)는 5주차 전단지에 없음(종료). 롯데손보: 익월기본 100%·SKY 월간평가 260%·2차년도 170%(12.1~31, 월납P 10만↑), 월브릿지시상[10~12월 연속가동] 최대 400%(각 월 15만↑ 180만·30만↑ 360만·45만↑ 540만·90만↑ 1,080만) → 주력·일반 동일 530%(익월360+13회차170), 10만원 미만 100%. 5주차 주간가동시상 없음 · 4주차의 12월 3~4주 연속가동 현금시상 400%는 12.27 종료. 12월 5주차는 KB손보·한화손보·DB손보·롯데손보 4개 사 반영, 나머지 5개 사(메리츠·현대해상·흥국화재·농협손보·하나손보)는 5주차 시책지 대기중 · 시상 0원. /dashboard __SY_RULES__ DB손보 12/28~31 주간가동 규칙 추가, 내장 __REF_DATA__ v3.9.55 재생성(nonlifeRate 5주차 기준 · KB·한화·DB·롯데 100, 나머지 5개 사 0원). 버전 3.9.55.\n- v3.9.54: 26.12.29 /dashboard 소득관리 포인트 개편 — ① 생보 종신·건강 보종군 분리: 종신(단기납·정기·경영인 포함)만 판 회사에는 건강 전용 규칙(예: 한화생명 통합보험 13회 구간·연속가동·이글스 멤버십)을 제외하고 종신 규칙 또는 종신 추가 추천(같은 회사 decMain 종신 주력상품, 없으면 종신 1순위 — exCalc 익월+15차월 실측)을, 건강을 판 회사는 건강 부족분 먼저 보이고 구간을 넘겼거나 남은 건강 구간이 없으면 종신 30만·본부 전략상품 중 exCalc 최고 수당을 다음 추천으로, 둘 다 있으면 [종신]/[건강] 라벨·종신 먼저 정렬, 전월만 있는 2순위도 전월 보종군으로 동일 방어. 3순위 추천은 종신 실적 팀이면 종신 전략상품 상위(DB생명 더블업 → 라이나생명 THE채우는종신 → 한화생명 밸류플러스), 건강 구간 완료 팀이면 전체 전략상품 상위(KB라이프 딱좋은 0540 → DB생명 → 라이나생명), 그 외는 기존 고정 3종. ② 손보 3주차↑(today 주차 ≥3) 추천 정책: SKY 월간평가 5개 사(DB손보·KB손보·메리츠화재·현대해상·롯데손보)는 월간 인보험 10만 미달 시 월간 SKY 10만 부족분 우선 + 이번 주 10만 미달분 유지, 그 외 손보사는 이번 주 10만 미달분만 유지 — 달성 완료(done) 줄만 남기고 추가 '더 하면' 추천줄·카톡 TOP3 후보·2순위 손보는 제외(생보 추천이 올라오게). ③ 상품명 표시 정리 헬퍼 window.cleanProductDisplayName(co, name) — 선두의 무배당·(무)와 회사 브랜드 접두어(동양생명 우리WON하는, DB생명 백년친구, 한화손보 한화, 메리츠화재 메리츠, 교보생명 교보, 신한라이프 신한, KB라이프·KB손보 KB, 라이나생명 라이나, 현대해상, 미래에셋) 제거 — 적용: #syCoach·A4 1·2쪽(전월 실적·당월 신계약·3순위 보조줄)·카톡 모바일 카드(이번 달 신계약 요약·TOP3 보조줄). 원본 데이터·매칭 키·계산 엔진(Engine·SYEngine.compute items)·__SY_RULES__·유지율·본인계약·게시판 무변경. + A4 인쇄 fitSplitPage 축소 루프가 경계값에서 z 동일 계산으로 무한 반복(브라우저 정지)하던 버그 방지(최소 0.002 감소·30회 가드). 버전 3.9.54.\n- v3.9.53: 26.12.29 드라이브 ☆시책/손해보험/5주차 한화손보 12월 5주차 시상안(12/28~31) 반영 — 익월 150%(기본 100%+전략상품 추가 50%, 전략상품: 무해지 여성보험·한아름종합·자녀보험·0540종합·고당지플러스 / 기본형·무해지 한화 3N5·더경증간편·311), 13회차 유지 (2차년도) 인보험 주차시상 100%(12/28~31, 10만↑10만·20만↑20만·30만↑30만·50만↑50만) → 주력(전략상품) 250%(익월150+13회차100)·일반 200%(익월100+13회차100), 10만원 미만 150%. 4주차의 주력상품 합산 시상 100%는 5주차 시상안에 없음(종료). 한화 멤버십(10~12월 연속, 20만↑60만~100만↑300만) 100%는 연속 조건 별도(단건 제외). 12월 5주차는 KB손보·한화손보 2개 사 반영, 나머지 7개 사(메리츠·DB손보·현대해상·롯데손보·흥국화재·농협손보·하나손보)는 5주차 시책지 대기중 · 시상 0원. /dashboard __SY_RULES__ 한화손보 12/28~31 인보험 주차시상 규칙 추가, 내장 __REF_DATA__ v3.9.53 재생성(nonlifeRate 5주차 기준 · KB·한화 100, 나머지 7개 사 0원). 버전 3.9.53.\n- v3.9.52: 26.12.28 드라이브 ☆시책/손해보험/5주차 KB손보 12월 5주차 전단지(12.28~31) 반영 — 인보험 기본 100%+인보험 추가 20%·펫보험 300%(1~31일, 익월), SKY 월간평가 260%·자체운영 2차년도 170%(익월, 월납P 10만↑), 13회차 유지 인보험 가동 100%(28~31일, 10만↑10만·20만↑20만·30만↑30만·50만↑50만) → 10만↑ 650%(익월380+13회차270), 10만원 미만 120%. 5주차는 주력보종 시상 없음(주력·일반 동일 650%). KB 멤버스(10~12월 연속, 20만↑60만~150만↑450만) 100%는 연속 조건 별도(단건 제외). 12월 5주차는 KB손보 1개 사 반영, 나머지 8개 사(메리츠·DB손보·한화손보·현대해상·롯데손보·흥국화재·농협손보·하나손보)는 5주차 시책지 대기중 · 시상 0원. /dashboard __SY_RULES__ KB손보 12/28~31 인보험 가동 규칙 추가, 내장 __REF_DATA__ v3.9.52 재생성(nonlifeRate 5주차 기준 · 나머지 8개 사 0원). 버전 3.9.52.\n- v3.9.51: 26.12.28 /dashboard — ① 호칭 규칙(총괄이사=김진미·박지연, 지점장=안의경·이혜정·박현주, 그 외 팀장)을 공통 헬퍼 `window.getTeamTitle(name)`로 통일해 소득면담리포트 헤더·팀장 선택·자료발행·인쇄 1~4쪽·전체발행·전체 요약·카톡 모바일 카드·본부계약관리(FP별·일일 보고 캔버스)에 일괄 적용 ② 우측 상단 게시판 스위처를 화면 고정(position:fixed top-right)·다크 네이비 배경·큰 글씨(15px·패딩 확대)로 강조, 활성 탭 스카이블루, 인쇄 시 숨김 유지, 상단 겹침 방지 여백 ③ 본부계약관리 — 본인가족계약 261228.xlsx 257건(본인 89·가족 168)을 `standalone_chatbot/family_overrides_seed.json`(git tracked) 시드 + `GET/POST /api/family-overrides`(ADMIN_KEY/세션 보호, 런타임 /tmp 저장)로 초기 반영, 이름 추론보다 명시 체크 우선 ④ 3단계 업로드→체크→일일 보고 플로우(① 일일 계약 엑셀 업로드 ② 신규 계약 일반/본인/가족 3단 세그먼트 체크 모달 자동 표시 ③ 체크 저장 → 일일 보고 A4 캔버스 즉시 생성) + FP별·계약 변동·본인·가족 체크 탭 언제든 수정 ⑤ Work AI 드라이브 자동복구 방어 — fileName에 본인가족·가족계약·본인·가족이 들어간 파일은 전체 계약 엑셀을 절대 덮어쓰지 않고 무시+경고(`family_file_ignored`), 브릿지 호출에 `exclude=family` 추가, 전체 업로드 API도 본인가족 파일명 차단 ⑥ 카톡 모바일 카드 — TOP3 섹션 헤더 우측 'N개 다 하면 +…만 원' 합산 배지(카드 금액과 같은 0.1만 단위로 합산, 2개 이하면 'N개', 0개면 생략) · 푸터 '상세 내역과 궁금하신 내용은 본부장에게 문의해 주세요 · {날짜} 기준 예상치' · KPI 2칸 계산 로직 유지. 버전 3.9.51.\n- v3.9.50: 26.12.28 /dashboard 카톡보내기 모바일 카드(1080×1790) 상단 KPI 카드 우측 빈칸에 '이번 달 신계약 요약' 추가 — 좌 '이번달 확보소득 (익월 예상)' 옆에 세로 연회색 구분선과 함께 보험사+대표 상품명으로 비슷한 계약끼리 묶어 'N건 · XX.X만' 표시(계약일자 제외) · 본인계약은 작은 '본인' 배지 · 최대 4줄(넘치면 월납 큰 순 상위 3개 + '그 외 M건 (XX만)') · 0건이면 '이번 달 신계약 없음' · KPI 2칸·TOP3·한 줄 코멘트·미리보기 모달·v3.9.49 게시판 3종·계산 엔진·__SY_RULES__·인쇄 레이아웃 무변경. 추가(비서 의견): TOP 3 각 카드 우측에 (익월+15차월) 합산 총 추가금액을 크게(48px) + 아래 작은 줄 '익월 XX만 · 15차월 YY만'(15차월 0원이면 익월 금액 그대로) · 배지 알약은 보험사명 옆으로 이동 · 설명줄은 필요한 행동만 · 하단 한 줄 코멘트 배너 검정 → 스카이블루 그라데이션(#0369A1→#0284C7) + 흰 글씨 + #FEF08A 타이틀 배지. 버전 3.9.50.\n- v3.9.49: 26.12.28 /dashboard 우측 게시판 스위처(소득면담리포트 | 본부계약관리 | 수수료·시책 계산기) + 본인가족계약 관리판 ver2 통합(공유 엑셀 자동 반영) + 당일 계약 엑셀 업로드 시 기존 전체 계약 엑셀에 증권번호 기준 중복 제거 병합 → 소득면담리포트·본부계약관리 동시 갱신 + Work AI 드라이브 폴더 자동 저장(브릿지 doPost) · `POST /api/dashboard-excel/upload-daily`·`POST /api/dashboard-excel/upload-full` 신설(ADMIN_KEY/세션 인증) · `GET /api/calc/catalog`·`POST /api/calc/run` 신설 — 챗봇과 같은 `calculate_life`/`calculate_nonlife`/`get_life_incentive` 함수를 그대로 호출해 생보·손보 선택 → 회사 → 상품 → 구분 → 납기 → 월납 보험료 입력 즉시 수수료·시책 산출(익월/분급 수수료, 익월·13회차·15회차 시책, 총 수령 예상, basis, cont_desc, 환산액). 계산 엔진·시책 데이터·기존 소득면담리포트 계산 로직 무변경. 버전 3.9.49.
- v3.9.48: 26.12.28 /dashboard 카톡보내기 TOP 3 카드 보조줄(p.sub) 근거 한 줄 상세화 — rep.coach 줄 이름을 축약하지 않고 그대로 표시('고능률 구간 진입' → '고능률 구간 (리턴종신·올케어·더블업 · 올케어·더블업3종 150% 인정)', '월간 10만 원 돌파' → 'SKY 월간평가 2차년도 정률 170% (월납 10만↑)', t2 '전월 실적 보유 · 하이클래스 (10~12월 연속)') · 이름에 조건이 없는 규칙(전략상품 특별시상·M-케어 구간·통합건강 구간가동 등)은 __SY_RULES__ 의 같은 규칙 kw/ex 키워드를 읽어 괄호로 덧붙임(예: '전략상품 특별시상 (오튼튼·치매담은 등)', '통합건강 구간가동 (새로담는·브레인케어 · 기본형 제외)') · 보조줄 최소 폰트 18px(한 줄 고정 · 24px 시작 · 넘치면 말줄임) · 계산 엔진·__SY_RULES__·REF 데이터·카톡 박스/모달·인쇄 레이아웃 무변경. 버전 3.9.48.\n- v3.9.47: 26.12.28 /dashboard 카톡보내기 — 모바일 카톡카드(1080×1790) KPI 하단 2칸을 '이번달 적립 (분급+시책)' / '익월·2차년 총확보'로 변경(당월 계약만: 분급수수료 rep.maint.grandTotal + 2차년 시책 rep.sy.items[it.ym=당월] · 이전 달 누적분 제외 · 익월 예상 m.e20 + 이번달 적립 = 익월·2차년 총확보 항등식 · 보조줄 '분급 X만 · 시책 X만' / '익월 X만 · 2차년 X만'). 노란 카톡보내기 박스 확장(#publishKakaoBox: 💬 카톡보내기 + 미리보기 + 바로복사) · 미리보기 모달(비율 유지 축소 표시 · 하단 복사하기 → 복사 후 자동 닫힘 · 닫기/배경/ESC 닫기) · 바로복사는 기존과 동일(ClipboardItem 1클릭 복사 · 미지원/거부 시 PNG 자동 저장). 계산 엔진·__SY_RULES__·REF 데이터·인쇄 레이아웃 무변경. 버전 3.9.47.\n- v3.9.46: 26.12.28 라이나생명 12월 단독구간 자동합산 — 새로담는·브레인케어(기본형 제외)의 12월 단독 구간(10만↑10만 / 15만↑20만 / 30만↑60만 / 45만↑90만)을 11월 실적(continuous_mode)과 무관하게 기본 합계에 항상 포함(5만 65만 · 10만 240만 · 15만 285만 · 20만 500만 · 30만 810만 · 45만 945만 · 브레인케어는 +13회차 100% 유지). cont_bonus 0.0으로 중복 합산 제거, basis에 12월 단독 +N만 표기, cont_desc에 11월 5만↑ 시 연속가동(+10만 등) or 조건 안내. 다른 보험사·대시보드 구조 무변경. 버전 3.9.46.\n- v3.9.45: 26.12.28 /dashboard '카톡보내기' 모바일 세로형(1080×1790)으로 교체 — 승인 초안(kakao_mobile_draft) 그대로: 헤더(팀장명·기준월·노란 D-N일 배지) + 초대형 익월 예상 확보소득 KPI(15차월 예정·총 확보 2칸) + '남은 N일, 여기만 챙기면 돼요' TOP 3 카드(1위 노랑 강조 · 0~2개면 2순위 연계/본부 추천으로 채움) + 다크 '한 줄 코멘트' 배너 + 풋터. Canvas 2D · ClipboardItem 1클릭 복사 · 미지원 시 PNG 자동 저장 유지. 계산 엔진·인쇄 레이아웃 무변경. 버전 3.9.45.\n- v3.9.44: 26.12.28 /dashboard '카톡보내기' 버튼(일괄발행 옆 · 카카오 옐로우 #FEE500) + A4 가로 비율(1684×1190) 1장 카톡용 PNG — 좌 50% 이번달 현황(익월 예상 합계·15차월 예정·총 확보소득·당월 실적·신계약 묶음), 우 50% 소득관리 포인트(1·2·3순위, 여유 시 본부전략회사), 하단 전폭 남은 기간 핵심 코멘트(D-N일). Canvas 2D 직접 렌더 · ClipboardItem 1클릭 복사 · 미지원/거부 시 {팀장명}_{N}월_소득요약.png 자동 저장 · 고객 개인정보 미포함. 계산 엔진·__SY_RULES__·OWN·cKeys()·v3.9.40~43 레이아웃 무변경. 버전 3.9.44.\n- v3.9.43: 26.12.24 /dashboard 본인계약 '본인' 배지 — 당월 신계약 현황·전월 실적 참고 표에서 본인계약(own)이면 상품명 옆에 작은 본인 배지(.own-badge, 연한 주황 테두리 7.2pt) 표시. 시상 인정 토글(recognized) 상태와 무관하게 계속 표시. 전월 표의 보험사 열 '본인' 표기는 상품명 옆으로 이동. 계산 엔진·합계·__SY_RULES__·OWN·cKeys()·월필터·2쪽 고정 로직 무변경. 버전 3.9.43.\n- v3.9.42: 26.12.24 /dashboard 2쪽 소득관리 포인트 — 3순위를 정우 님 지정 고정 3종으로 변경(① DB생명 백년친구 더블업 암치료보장 10년납 월 30만 · ② 한화생명 밸류플러스 2.0 5년납 월 50만 · ③ KB라이프 딱좋은 0540 건강보험 20년납 월 20만, 당월·전월 실적 있어도 그대로 고정 표시). 4순위 → 본부전략회사(뱃지·문구), 보장성 목록 현대해상 제외 → KB손보 건강리모델링 추가. fitSplitPage 2쪽: 밀집으로도 넘쳐 축소(scale<1)가 필요하면 .strat(본부전략회사) 먼저 display:none 후 재측정 — 들어가면 1·2·3순위만 출력(여유 있는 팀장은 그대로 표시). REF decMain 재생성(고정 3종 + 본부전략회사). __SY_RULES__·OWN·cKeys()·월필터·1쪽 그룹핑·하단 고정 로직 무변경. 버전 3.9.42.\n- v3.9.41: 26.12.24 /dashboard 1페이지 당월 신계약 현황 표 — 같은 주차(1주 1~6·2주 7~13·3주 14~20·4주 21~27·5주 28~31)·보험사·상품명·보종·납기·본인계약/시상인정 여부가 같은 신계약을 1줄로 묶음 표시. 계약일자(같은 날 12.17 / 다른 날 12.17 외)+작게 3주차, 상품명 옆 건수 뱃지, 부제 SKY환산 합계, 금액 열 그룹 합산(합계 행 총 건수·금액 불변). 표시용 묶음만 적용 — 계산 엔진·__SY_RULES__·OWN·cKeys()·API·ADMIN_KEY 무변경. 추가 레이아웃: 2쪽 2차년도 시상 예상 합계(KPI 3칸+월별 시상예정 그래프)를 쪽 맨 아래 고정(margin-top:auto+점선 구분) · PC 보드 오른쪽 열 하단 고정. 전월 실적 참고 그룹핑 · 1쪽 12개월 추이 하단 고정 · 2쪽 하단 .bot 보호(가용 높이 넘치면 상단 .pg-top만 밀집/축소) · 포인트 박스 LPT 균형 배치. 버전 3.9.41.\n- v3.9.40: 26.12.24 /dashboard 에 승인된 A4 세로형 v2 디자인(SKY Blue ASSET) 반영 — 화면은 가로 와이드 2단(1쪽 실적 | 2쪽 소득관리 포인트·2차년도 KPI·월별 시상예정 그래프) + 하단 상세(예상 수수료·시상, 손보 전략사, 유지수수료, 지급월별 시상 합계·3단 상세). 1쪽은 히어로 + 유지율 3종 + 당월 신계약 현황 + 전월 실적 참고 + 최근 12개월 업적 추이(26.01~26.12 · SKY환산 월간 합계 · 청록(틸) 막대, 이달 강조 — 생·손보 실적 분해 제거). 인쇄·PDF 는 A4 세로형 v2 그대로 2장(요약: 1쪽 실적 / 2쪽 포인트·그래프)·전체 4장(요약 2 + 상세 2), 전체발행 1인 2장(34명 68쪽). 로고·하늘색(#0ea5e9/#0284c7)·큰 숫자·노랑 형광펜(mark #fef08a) 디자인 통일, 기존 엔진·__SY_RULES__(2,256)·OWN·cKeys()·v3.9.39 월필터·API·ADMIN_KEY 잠금 무변경. 버전 3.9.40.
- v3.9.39: 26.12.24 /dashboard 2차년도 시상예정 월 필터 — 기준일(발행일)의 다음 달부터만 표시·합산 (발행 당월·지난 월 지급분 제외). 2026-12-24 기준 27.01~28.02, 34명 합계 404,423,164 → 398,005,864원 (26.11 350,000 + 26.12 6,067,300 = 6,417,300원 제외). 버전 3.9.39.\n- v3.9.38: 26.12.23 /dashboard ③ 누적 중복 제거를 증권번호 기준으로 수정(증권번호가 다르면 복합키가 같아도 중복 제거 안 함 — 이혜정 KB손보 2026-10-28 운전자상해 2건 중 1건 삭제, -646,303원) + 25.09·25.10 성숙분 실지급 불일치를 전단지 원본·실지급 내역으로 교정(메리츠 25.09/25.10 인보험·통합간편·주요담보, KB 25.10 주력보종·담보, 현대해상 25.10 SKY 정률 200%). 버전 3.9.38.\n- v3.9.37: 26.12.22 /dashboard 인쇄 3쪽 하단 잘림 수정 — 요약(1·3쪽)·전체발행(뒷면 3쪽) 인쇄에서 2차년도 시상 예정 그래프 하단 월 표시·범례가 잘리던 문제. 원인: v3.9.34에서 @page 여백 3mm 5mm·PAGE_H 760px로 넓힌 뒤에도 요약 패널 max-height 182mm·전체발행 시트 height 187mm(구 값)이 남아 688px/707px에서 overflow:hidden으로 컷. 두 제한을 203mm로 조정. 버전 3.9.37.
- v3.9.36: 26.12.22 시책지 본인계약 인정 반영 — 농협생명 26.03 NH올원더플기억안심치매보험 · 26.04 기억안심·핑크케어NH건강보험 · 26.06 NH올원더풀간병안심요양보험·건강플러스NH통합보험 설계사 본인계약 최초 1건 인정(__SY_RULES__.OWN 5항목 추가, 전단지 원본 문구 확인). 34명 2차년도 예정 399,799,347→400,054,971원(김영숙 2026-03-19 본인계약 13회 800% +255,624원). 버전 3.9.36.
- v3.9.35: 26.12.22 B 불일치 항목 전단지 원본 재판독 교정 — 26.03·26.04 농협생명 요양을안심해NH간병보험(키워드 간병안심요양→요양을안심해, 15년납↑ 13회 200%·10년납 없음) · 26.03·26.04 NH올원더플기억안심치매보험 13회 450/600→10년납 900%·15년납↑ 800% · 26.06 스텝업700NH종신보험 13회 250→300%(26.05 250% 유지) · 26.10 한화생명 밸류플러스2.0 10년납 간편 13회 50→0%(7,10년납 간편 13회 50% 제외 주석). 규칙 수 2,248 유지. 버전 3.9.35.
- v3.9.34: 26.12.22 MYBOX 과거 시책 보강 A-1(25.09~25.11, 25.9월 요약 포함)·A-2(누락 20쌍) + 26.11 흥국화재 1~3주차 규칙 추가(총 2,013→2,248개) · 본인계약 판정에 수익자 포함(계약자·피보험자·수익자 중 팀장 본인이면 시책 제외, 단일 엑셀 자동분류·SKY익월·2차년도 모두) · 상단 유지·수금율 카드 글자 확대(화면 19px·인쇄 17px, 굵기 900) · 인쇄 @page 상하 여백 3mm·좌우 5mm로 최소화(1p fit 높이 675→760). 버전 3.9.34.
- v3.9.33: 26.12.22 /dashboard 1페이지 '이번 달 익월 예상 소득' 상·하단 강조색 통일 — 우측 상단 KPI 카드(.stat.income-hl)와 좌측 하단 예상 소득 요약 합계 카드(#pg1Sum .ps-c.income-hl)에 동일 테마 적용: 배경 #dbeafe · 테두리 #3b82f6(2px) · 라벨·숫자·단위 글자 #1d4ed8(대비 5.49:1), 인쇄 @media print·html.sy-print에서 print-color-adjust:exact. 버전 3.9.33.
- v3.9.32: 26.12.22 /dashboard '이번 달 소득관리 포인트' 노랑 형광펜 하이라이트 — 달성까지 필요한 실적 문구('… 더 하면')에 노란 형광펜(#fde047 배경·#713f12 굵은 글씨·padding 0 3px·border-radius 3px, 인쇄 print-color-adjust:exact) 강조. 1·2순위 'N만 더 하면'(2순위 '이상 시' → '더 하면' 통일), SKY 종신전략 '건당 N만↑ 신규 체결 시', 3순위 추천 예시 '월 N만 원 체결 시'에 일관 적용. 버전 3.9.32.
- v3.9.31: 26.12.22 드라이브 ☆시책/손해보험/4주차 현대해상 12월 4주차 전단지(12.21~27) 반영 — 인보험 100%·펫보험 300%(1~31일, 익월), SKY 월간평가 익월 260%·자체운영 2차년도 170%(월납P 10만↑), 13회차 유지 인보험 가동 100%(21~27일, 10만↑10만·20만↑20만·30만↑30만·50만↑50만)+주력보종(퍼펙트·간편·굿앤굿스타·굿앤굿1540·운전자) 200%(21~27일, 10만↑20만·20만↑40만·30만↑60만·50만↑100만) → 주력 830%(익월360+13회차470)·일반 630%(익월360+13회차270), 10만원 미만 100%. 하이클래스(10~12월 연속, 최대 100%)는 연속·선택 조건 별도(cont_desc). 3주차(12.14~20) 전단지와 항목·요율 동일(적용기간만 21~27일). 12월 4주차는 6개 사(KB손보·DB손보·한화손보·메리츠화재·롯데손보·현대해상) 반영, 나머지 3개 사(흥국화재·농협손보·하나손보)는 4주차 시책지 대기중 · 시상 0원. /dashboard __SY_RULES__ 현대해상 12/21~27 규칙(인보험 가동 100%·주력보종 200%) 추가, 내장 __REF_DATA__ v3.9.31 재생성(nonlifeRate 4주차 기준 — 현대해상 100 포함 6개 사 100, 나머지 3개 사 0원)
- v3.9.30: 26.12.22 /dashboard 유지·수금율 자동로드 누락 수정 — 구글 드라이브 Work AI 엑셀 자동 로드(driveApplyWorkbook)에서 팀장 유지·수금 지표(생보유지율 2~25회·생보수금율 2~13회·손보수금율 2~13회) 스냅숏 저장(saveRetentionSnapshot)이 빠져 있어 첫 방문(빈 localStorage)에서 세 지표가 모두 —로 표시되던 문제 수정. driveApplyWorkbook에서 rows.retention 저장 + tryActivate() 직후 renderRetention() 재호출, renderRetention()은 localStorage 스냅숏이 없어도 현재 메모리(state.allRows.retention)를 폴백으로 직접 읽는다(기준월 기준 state.retentionYm). 🔄 최신내용으로 새로고침(sync-drive) 직후에도 즉시 갱신. 버전 3.9.30.
- v3.9.29: 26.12.22 12월 시책 7건 시책지 원본 재검증 반영 + /dashboard 보완 — ①흥국생명 익월 건강보험 400%·②신한라이프 건강보험 익월 250% + 7만↑ 구간시상·③라이나 익월 건강 300%(종신 7년 350%·10년 300%), 3종 5만↑ 구간가동·연속가동(11~12월 연속 또는 12월 단독 10만↑ 10만/15만↑20만/30만↑60만/45만↑90만)·브레인케어만 13회 100% 추가·④동일 운전자보험 다건 ×N건 합산 표기 + 메리츠 인보험 익월 기본 100%(4주차 전단지)·⑤KB라이프 익월 300% + 5만↑ 구간시상·⑥손보 소득관리 포인트 재편(주간 미달·이번 주 계약 없음 → 추가계약 안내 제외, SKY 월간 5개사 10만↑ 안내)·⑦SKY 생보지원 지급차월 분리(DB 더블업 250/350% = 15회차 sy_split, DB건강·흥국건강 = 익월 SKY) + 메리츠·롯데손보 12월 4주차 전단지(12.21~27) 반영. /dashboard: 1p 좌하단 예상 소득 요약 박스 전원 노출(레이아웃 재배치), 전월 실적 상품명 괄호 제거 축약, 1p 우측 상단 생보유지율(2~25회)·생보수금율(2~13회)·손보수금율(2~13회) 박스 + 전월 대비(%p) 스냅숏(localStorage + /api/dashboard-prev-retention). 버전 3.9.29.
- v3.9.28: 26.12.22 /dashboard 전체발행 인쇄 오류 수정 — [전체발행] 미리보기가 빈 페이지로 나와 인쇄가 되지 않던 문제. 원인: 인쇄 전용 #bulkPrint 가 v3.9.19 때 #teamWorkspace 안으로 들어가 html.pm-bulk .shell > :not(#bulkPrint){display:none} 규칙에 함께 숨겨짐 → #bulkPrint 를 .shell 직계 자식으로 이동. setTimeout(window.print,100) 자동 호출을 없애고 같은 페이지 안 전체발행 미리보기(A4 페이지 모양 · 1인 1장 양면: 앞면 1쪽·뒷면 3쪽) + [🖨️ 인쇄하기] 버튼을 띄워 클릭(사용자 제스처) 안에서 window.print() 를 동기 호출하도록 변경(인쇄 창이 닫히면 미리보기 자동 정리). 본부장 전체요약·관리 탭에서 눌러도 팀장별 소득면담 탭으로 자동 전환. 내장 __REF_DATA__ v3.9.28 재생성. 버전 3.9.28.
- v3.9.27: 26.12.22 드라이브 ☆시책/손해보험/4주차 DB손보 12월 4주차 전단지(12.21~27)·한화손보 12월 4주차 시상안(12/21~27) 반영 — DB손보: 인보험 100%·반려견/반려묘 200%(익월), SKY 월간평가 익월260%·2차년도170%(월납P 10만↑), 13회차 유지 주간가동 100%+주력상품 100%(21~27일, 5만↑~50만↑)+플래티넘FC 특별 100%(12.1~31, 10만↑~150만↑) → 주력 830%(익월360+13회차470)·일반 730%(익월360+13회차370), 10만원 미만 100%. 한화손보: 익월 150%(기본100+전략상품50), 13회차 유지 (2차년도) 인보험 주차시상 100%(3주차 200%에서 하향)+주력상품 합산 100% → 주력 350%(익월150+13회차200)·일반 200%(익월100+13회차100), 10만원 미만 익월 150%. 한화 멤버십(10~12월 연속)은 cont_desc로 병기. 12월 4주차는 KB손보·DB손보·한화손보 3개 사 반영, 나머지 6개 사(메리츠·현대해상·롯데손보·흥국화재·농협손보·하나손보)는 4주차 시책지 대기중 · 시상 0원. /dashboard __SY_RULES__ DB손보·한화손보 12/21~27 규칙 추가, 내장 __REF_DATA__ v3.9.27 재생성(nonlifeRate 4주차 기준 — KB·DB·한화 100, 나머지 6개 사 0원). 버전 3.9.27.
- v3.9.26: 26.12.21 /dashboard 비서 피드백 1P·2P 요약본 레이아웃 개편 — 1P: 제목 아래 3줄 인쇄 숨김 · 생보·손보 실적 분해 건수 옆 (비중 X% · 월납보험료 기준) 추가 · 전월 실적 상품명 추가·글자 확대(최대 13px) / 2P: 상단 카드 마감·진행중·13회 입금 삭제 → 2차년도 시상 예상 합계(15차월 지급분만) + 익월 분급(이번 달 계약 익월 수수료, 선지급/분급 반영) + 향후 12개월 + <12월 본부 주력전략 회사> 우측 박스 · 이번 달 소득관리 포인트 1·2·3순위 박스 재편(1순위=당월 실적 有(확보 +α), 2순위=전월 실적 有·당월 無(연속 관리), 3순위=당월 실적 無·추가 가입시 유리한 곳=미거래 주력전략 회사 추천 예시) · 4순위 문구 제거 · 인쇄 summary 2쪽/all 4쪽 넘침 0
- v3.9.23: 26.12.21 /dashboard '이번 달 소득관리 포인트' 개편 — 1~4순위 우선순위 · 항목별 익월/15차월 확보액 분리 · SKY 종신전략 추가지원 건당(120만↑) 기준 · 12월 본부 주력전략 회사 추천 예시 · '모두 달성 시' 합계 제거
- v3.9.22: 26.12.21 `POST /api/dashboard-excel/sync-drive` 신설 — Render 환경변수 `WORK_AI_DRIVE_BRIDGE_URL`(구글 드라이브 Work AI 실시간 브릿지)에서 최신 계약 엑셀을 즉시 내려받아 재계산(`ADMIN_KEY` 인증 필수, 미인증 401, 실패 시 원인 코드와 함께 502), 서버 재시작 후 `GET /api/dashboard-excel/status`·`GET /api/dashboard-excel` 첫 접속 시 빈 저장소를 브릿지로 1회 자동 복구, `/dashboard` 상단 우측 `🔄 최신내용으로 새로고침` 버튼. v3.9.21: 26.12.21 구글 드라이브 Work AI 엑셀 자동 연동 — `POST /api/dashboard-excel`(관리자 세션/X-Admin-Key/Bearer 인증 필수)로 받은 최신 계약 엑셀을 메모리+/tmp에만 보관(GitHub 커밋 금지)하고, `GET /api/dashboard-excel/status`·`GET /api/dashboard-excel`로 `/dashboard`가 로그인 상태에서 파일 업로드 없이 자동으로 불러와 1·2p/3·4p/전체 요약을 즉시 계산. v3.9.20: 26.12.21 소득면담 대시보드 — 전체 계약 엑셀 한 장(2025년~현재)만 올려도 계약일자로 1·2페이지(상단)는 기준월(당월)·3·4페이지(하단 2차년도)는 전체 기간 누적 계약을 자동 분류. ①·③ 두 형식의 열 별칭(팀장명/설계사명·계약일자/계약일/청약일자·월보험료/보험료·SKY환산/환산·납입기간/납기·보험상태/계약상태·납입개월/납입회차·증권번호/계약번호 등) 유연 인식, 상단 기준월 입력(기본 오늘 날짜의 달) 추가, ③만 올려도 상단 자동 연동, ① 전체 계약 엑셀은 3·4p에 전체 기간 전달. 1페이지 계약현황 익월시상 열을 원수사익월·SKY익월(SKY 종신전략 익월분 건별 배분 포함)로 분리하고 월보험료 열 폭을 줄여 인쇄 12열 1줄 유지. 챗봇 계산 로직·시책 데이터 변경 없음. 버전 3.9.20. v3.9.19: 26.12.21 본부장 전용 /dashboard(로그인 잠금·전체 팀장 요약·자료발행·관리 패널) 구축 및 12월 생보 시책지 재판독 반영 — 한화 케어백 간병플러스 익월 450/300/400%, IM 마이솔루션AI변액연금S 12년↑150%. 1217i 대비 시책지 원본으로 ABL 드림종신III(0)·흥국 종신(제외)·KDB 10년납 미만 50%·신한 10년 이하 50%·농협 구분별 요율 유지 확인. 버전 3.9.19. v3.9.18: 26.12.21 소득면담 대시보드 12월 실시간 연동 — `GET /api/dashboard-ref` 신설. 생보 조견표 878행에 12월 시책 로직(get_life_incentive)을 직접 평가한 원수사 시상 규칙 373개 + 12월 SKY 영업지원안(종신전략 SKY_DEC_JONGSHIN·건강전략·DB 더블업 건강종신) + 손보 12월 최신 주차(3주차 12.14~20, 시책지 미업로드사 0원)를 대시보드 __REF_DATA__ 스키마로 반환(CORS 허용, sisangBasis에 서버 버전 포함). 기존 카카오 스킬(/skill/calculate)·계산 로직은 변경 없음. 버전 3.9.18. v3.9.17: 26.12.18 답변 직후 '이어서 보기' 동적 힌트 — 방금 계산한 상품·금액·납기·형·주차 맥락에서 같은 회사 같은 납기 TOP3·납기별 비교(20년납↑=20년납 기준)·타사 같은 종/형 TOP3·시상 구간 경계·계산 근거 보기(산출근거 보기 핸들러 신설)를 매번 새로 생성. 퀵버튼은 힌트를 눌러 기존 계산 경로로 이어지고(생보·손보), 보험 계산식·시책 데이터는 변경 없음. 손보 '일반' 인보험 계산 분기 추가. 버전 3.9.17. v3.9.16: 26.12.16 17:40 드라이브 ☆시책/손해보험/3주차 현대해상 12월 3주차 전단지(12.14~20)·롯데손보 12월 3주차 전단지(12.14~20)·흥국화재 12월 3주차 전단지(12.14~20) 반영 — 현대해상: 인보험 100%·펫보험 300%(1~31일, 익월), SKY 월간평가 익월260%·자체운영 2차년도170%(월납P 10만↑), 13회차 유지 인보험 가동 100%+주력보종(퍼펙트·간편·굿앤굿스타·굿앤굿1540·운전자) 200%(14~20일) → 주력 830%(익월360+13회차470)·일반 630%(익월360+13회차270), 10만원 미만 100%. 하이클래스(10~12월 연속, 최대 100%)는 연속·선택 조건 별도(cont_desc). 1주차의 11~12월 브릿지 연속가동은 3주차 전단지에서 종료. 롯데손보: 익월기본 100%·SKY 정률 익월260%·2차년도170%(12월 1~31일, 월납P 10만↑), 13회차 유지 전략상품 기본 최대400%(10만↑10만~50만↑200만)+운전자 시상 최대200%(5만↑5만~20만↑40만)(14~20일) → 주력 1,130%(익월360+13회차770)·일반 530%, 10만원 미만 100%. 12월 3~4주 연속가동(현금 120만)·월브릿지(10~12월 연속 최대 1,080만)는 연속 조건 별도(cont_desc). 2주차의 얼리버드·연속가동 바우처·월빗트지는 종료. 흥국화재: 기본 인보험 100%(익월), 13회차 유지 인보험 시상 100%+전략담보 추가 100%(14~20일, 10만↑~50만↑) → 주력 300%·일반 200%, 10만원 미만 100%. 4분기 윈터 Festival(10~12월 연속, 최대 300%)은 연속 조건 별도(cont_desc). 2주차의 11~12월 브릿지 연속가동은 종료. 3주차는 7개 사(메리츠·KB손보·DB손보·한화손보·현대해상·롯데손보·흥국화재) 반영, 나머지 2개 사(농협손보·하나손보)는 3주차 시책지 대기중 · 시상 0원. 버전 3.9.16. v3.9.15: 26.12.15 10:32 드라이브 ☆시책/손해보험/3주차 DB손보 12월 3주차 전단지(12.14~20)·한화손보 12월 3주차 시상안(12.14~20) 반영 — DB손보: 인보험 100%·반려견/반려묘 200%(익월), SKY 월간평가 익월260%·2차년도170%(월납P 10만↑), 13회차 유지 주간가동 100%+주력상품 100%(14~20일, 5만↑~50만↑)+플래티넘FC 특별 100%(12.1~31, 10만↑~150만↑) → 주력 830%(익월360+13회차470)·일반 730%(익월360+13회차370), 10만원 미만 100%. 한화손보: 익월 150%(기본100+전략상품50), 13회차 유지 (2차년도) 인보험 주차시상 200%(2주차 400%에서 하향)+주력상품 합산 100% → 주력 450%(익월150+13회차300)·일반 300%(익월100+13회차200), 10만원 미만 익월 150%. 2주차의 11~12월 연속가동·메리츠 인보험 연속가동·DB 주력상품 연속가동·한화 연계시상은 3주차 자료에서 종료. 한화 멤버십(10~12월 연속)만 cont_desc로 병기. 3주차는 메리츠·KB손보·DB손보·한화손보 4개 사 반영, 나머지 5개 사(현대해상·하나·농협·흥국화재·롯데)는 3주차 시책지 대기중 · 시상 0원. 버전 3.9.15. v3.9.14: 26.12.15 09:23 드라이브 ☆시책/손해보험/3주차 KB손보 12월 3주차 전단지(12.14~20) 반영 — 인보험 기본 100%·펫보험 300%(1~31일, 익월), SKY 월간평가 260%·자체운영 2차년도 170%(익월, 월납P 10만↑), 13회차 유지 인보험 가동 100%·주력보종(간편+종합+자녀+운전자) 100%(14~20일) → 주력 730%(익월360+13회차370)·일반 630%(익월360+13회차270), 10만원 미만은 기본 100%만, KB 멤버스(10~12월 연속, 20만↑60만~150만↑450만) 100%는 연속 조건 별도(단건 제외). 2주차의 11~12월 연속가동(최대 300%)·주력보종 연속가동(200%)은 3주차 전단지에서 종료. 3주차는 메리츠·KB손보 2개 사 반영, 나머지 7개 사(한화·현대해상·하나·DB·농협·흥국화재·롯데)는 3주차 시책지 대기중 · 시상 0원. 버전 3.9.14. v3.9.13: 26.12.14 19:51 드라이브 ☆시책/손해보험/3주차 메리츠화재 12월 3주차 전단지(12.14~20) 반영 — 12월 정규(익월) 100%(펫퍼민트 제외)·인보험 100%·재물&단체 100%·펫퍼민트 300%, SKY 자체시상 260%·2차년도 170%(12월 1~31일, 월납P 10만↑)는 그대로, 13회차는 인보험 100%+주요상품(통합·간편·어린이·운전자) 100%+2차년도 170% → 주력 730%·일반 630%, 메리츠플럼 플러스(MC PLUS+) 100%[13회차]·10~12월 연속 최대 300%는 연속 조건 별도, 인보험 연속가동(2주차 12.13)은 종료. 나머지 손보 8개 사는 3주차 시책지 대기중 · 시상 0원. 버전 3.9.13. v3.9.12: 26.12.14 흥국생명 12월 3~4주차 전단지(12.14~27) 반영 — 익월 건강보험 400%·13회차 전략6종 특별시상(최대 200%)은 그대로, 13회차 가동을 1~2주차(12.1~13)에서 3~4주차(12.14~27)로 교체(10만↑30만/20만↑60만/30만↑90만/50만↑200만/70만↑280만/100만↑500만, 최대 500%). 11~12월 연속가동은 3~4주차 전단지에서 종료되어 미적용(요청 시 미적용 안내)으로 정리하고, 남은 연속시상인 핑크멤버스(전월 10만↑·당월 10만↑, 최대 500%)만 합산. 표준형 50% 인정·종신·저축성 지급제외 유지. 버전 3.9.12. v3.9.11: 26.12.02 조견표·12월 생보 17개 사 시책지·SKY 본사 시상·손보 1·2주차 전단지 전수 재검수 — 상품명·납기 매칭 오류(‘15년납’을 ‘5년납’으로 집기, ‘미보증형’→‘보증형’, 상품명 가로채기, 납기 선택지 오염) 수정, 시책 요율·각주 오적용 30여 건 정정, 손보 10만원 미만 구간 보강. 상세는 DECEMBER_TRANSITION_NOTES.md v3.9.11. v3.9.10: 12월 2주차 손보 4개 사(메리츠·DB손보·롯데손보·흥국화재) 전단지(12.07~12.13) 추가 반영 — 메리츠 주력 730%·일반 630%(익월360 + 13회차370: 인보험100+주요상품100+2차년도170), DB손보 주력 830%·일반 730%(익월360 + 주간가동100+주력상품100+플래티넘FC100+2차년도170), 롯데손보 주력 1,730%·일반 530%(익월360 + 전략상품기분 최대500+운전자 최대300+얼리버드400+2차년도170), 흥국화재 주력 700%·일반 500%(익월100 + 인보험시상400+전략담보200). 4개 사 모두 10만원 미만은 기본 요율만(below_100k). 연속·기간 합산 시상은 cont_desc로 병기. 2주차는 한화·KB 포함 6개 사 완비, 현대해상·농협손보·하나손보 3개 사는 시책지 대기중·0원. v3.9.9: KB손보 12월 2주차 전단지(12.07~12.13) 반영 — 인보험 기본 100%·펫보험 300%, 익월 360%(기본100+SKY 월간평가260), 13회차 370%(인보험 가동100+주력보종100+자체운영 170) = 주력 730%·일반 630%, 10만원 미만은 기본 100%만. 12월 2주차 적용기간을 12.07~12.13(KB 전단지 7~13일)으로 넓히고, 회사별 적용기간(period) 표기를 도입해 한화손보는 12.07~12.11을 그대로 유지. v3.9.7: 12월 2주차 한화손보 전단지(12.07~12.11) 반영 — 익월 150%(기본100+전략50)·13회차 400%(인보험 주차시상300+주력상품 합산100), 연계시상 최대 500%·멤버십 100%는 기간·연속 조건 별도. 12월 주차 판정을 전단지에 인쇄된 적용 기간 기준으로 바꿔 12/7부터 2주차로 계산. 나머지 손보 8개 사는 12월 2주차 시책지 대기중·0원. v3.9.6: 26.12.02 S환산 조견표 전수 반영 — 교보 가치더함종신·하나 하나플러스건강종신·iM 당당한인생플러스종신 신규 등록, 하나 3상품(원!투!종신·CEO경영인정기·더넥스트케어) 조견표 제외 반영. 전 회사 12월 기준 — SKY·DB·교보·농협·메트·푸본현대·한화·신한라이프·동양·하나·미래에셋·KB라이프·iM라이프·IBK연금·ABL생명·흥국·라이나·KDB 12월 시책지 반영, 미업로드 생보 2개 사(삼성·처브)는 12월 시책지 대기중 시상 0원 / 손보는 12월 1주차 9개 사(한화 포함 완비) 반영, 2~4주차는 대기중 시상 0원)
- 단건 시상 및 전월/당월 연속·연계·브릿지 시상 선택/합산 기능 탑재
- v3.9.8 보안 패치: 관리자 키를 환경변수(ADMIN_KEY)로 분리, 코드에 박혀 있던 GitHub 토큰 제거, auth_db.json의 GitHub 커밋 차단, 시책지 이미지를 raw.githubusercontent.com 대신 서버 자체 /flyer-img/로 서빙(저장소 비공개 전환 대응)
- 시상 세부 산출근거(익월 N% + 13회차 N%) 명시
- 카카오 i 오픈빌더 ItemCard 영수증 포맷 및 퀵리플라이 원클릭 전환
"""

import os
import re
import tempfile
import json
import base64
import datetime
import hashlib
import hmac
from typing import Dict, Any, List, Optional, Tuple
from fastapi import FastAPI, Request
from fastapi.responses import FileResponse, HTMLResponse
try:
    from fastapi.responses import JSONResponse, RedirectResponse
except ImportError:  # 구형 단위테스트의 fastapi mock 호환
    def JSONResponse(*args, **kwargs):
        return None
    def RedirectResponse(*args, **kwargs):
        return None
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

app = FastAPI(title="스카이블루에셋 정산 챗봇", version="3.9.67")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# ==========================================
# 0. 사용자 인증 및 접근 제어 모듈 (자유이용 + 참여자 명단 및 강퇴 관리)
# ==========================================
import base64
import datetime
import urllib.error
import threading
import time

# v3.9.8 보안: 코드에 박혀 있던 GitHub 토큰(공개 저장소 노출로 이미 폐기·401)을 제거했다.
# 이제 토큰은 Render 환경변수 GITHUB_TOKEN으로만 주입하며, 없으면 GitHub 동기화를 건너뛴다.
GITHUB_TOKEN = (os.environ.get("GITHUB_TOKEN") or "").strip()
# v3.9.8 보안: 저장소 비공개 전환에 맞춰 auth_db.json의 GitHub 커밋을 기본 차단한다.
AUTH_PUSH_ENABLED = (os.environ.get("AUTH_PUSH_TO_GITHUB") or "0").strip() == "1"
GITHUB_REPO = "jwchoi2313-alt/skyblue-kakao-bot"
AUTH_FILE = "auth_db.json"

AUTH_CACHE: Dict[str, Any] = {
    "admins": [],
    "participants": {},
    "blocked": {},
    "invite_code": "스카이본부장",
    "authorized_users": {}
}
AUTH_SHA: Optional[str] = None

# ==========================================
# 0-1. 금액만 재계산용 직전계산 세션 캐시 (v3.8.8)
# ==========================================
# 특정 상품을 조회해 계산 카드를 받은 직후, 금액만 입력하면
# 같은 회사·상품·납기·형(종)·주차 조건 그대로 금액만 바꿔 재계산한다.
# 계산 카드 다음 1턴 동안만 유효하고(다른 입력이 오면 폐기), 순수 메모리에만 두어
# auth_db.json(GitHub)에는 어떤 계산 정보도 남기지 않는다.
LAST_CALC_CACHE: Dict[str, Dict[str, Any]] = {}
LAST_CALC_TTL_SEC = 1800      # 30분
LAST_CALC_MAX_USERS = 1000

def _now_ts() -> float:
    return datetime.datetime.now(datetime.timezone.utc).timestamp()

def remember_last_calc(user_id: str, ctx: Optional[Dict[str, Any]]) -> None:
    """직전 계산 조건을 세션에 기억 (금액만 재계산의 기준)"""
    if not user_id or not ctx:
        return
    if len(LAST_CALC_CACHE) >= LAST_CALC_MAX_USERS and user_id not in LAST_CALC_CACHE:
        try:
            oldest = min(LAST_CALC_CACHE.items(), key=lambda kv: kv[1].get("ts", 0))[0]
            LAST_CALC_CACHE.pop(oldest, None)
        except Exception:
            LAST_CALC_CACHE.clear()
    saved = dict(ctx)
    saved["ts"] = _now_ts()
    LAST_CALC_CACHE[user_id] = saved

def get_last_calc(user_id: str) -> Optional[Dict[str, Any]]:
    if not user_id:
        return None
    ctx = LAST_CALC_CACHE.get(user_id)
    if not ctx:
        return None
    if _now_ts() - ctx.get("ts", 0) > LAST_CALC_TTL_SEC:
        LAST_CALC_CACHE.pop(user_id, None)
        return None
    return ctx

def clear_last_calc(user_id: str) -> None:
    if user_id:
        LAST_CALC_CACHE.pop(user_id, None)

# 상품명·금액을 되묻는 단계에서 사용자가 금액만 입력했을 때,
# 되묻던 회사·상품·납기를 이어받아 계산을 완성하기 위한 임시 세션 (v3.8.9).
# LAST_CALC_CACHE와 동일하게 순수 메모리에만 두고 auth_db.json에는 남기지 않는다.
PENDING_ASK_CACHE: Dict[str, Dict[str, Any]] = {}
PENDING_ASK_TTL_SEC = 600     # 10분

def remember_pending_ask(user_id: str, ctx: Optional[Dict[str, Any]]) -> None:
    if not user_id or not ctx:
        return
    if len(PENDING_ASK_CACHE) >= LAST_CALC_MAX_USERS and user_id not in PENDING_ASK_CACHE:
        try:
            oldest = min(PENDING_ASK_CACHE.items(), key=lambda kv: kv[1].get("ts", 0))[0]
            PENDING_ASK_CACHE.pop(oldest, None)
        except Exception:
            PENDING_ASK_CACHE.clear()
    saved = dict(ctx)
    saved["ts"] = _now_ts()
    PENDING_ASK_CACHE[user_id] = saved

def get_pending_ask(user_id: str) -> Optional[Dict[str, Any]]:
    if not user_id:
        return None
    ctx = PENDING_ASK_CACHE.get(user_id)
    if not ctx:
        return None
    if _now_ts() - ctx.get("ts", 0) > PENDING_ASK_TTL_SEC:
        PENDING_ASK_CACHE.pop(user_id, None)
        return None
    return ctx

def clear_pending_ask(user_id: str) -> None:
    if user_id:
        PENDING_ASK_CACHE.pop(user_id, None)

def get_now_kst() -> str:
    now = datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=9)))
    return now.strftime("%Y-%m-%d %H:%M:%S")

def _load_auth_db_local():
    """GitHub 동기화를 쓸 수 없을 때(토큰 없음·저장소 비공개) 로컬 auth_db.json으로 폴백 (v3.9.8)."""
    global AUTH_CACHE
    if not os.path.exists(AUTH_FILE):
        return
    try:
        with open(AUTH_FILE, "r", encoding="utf-8") as f:
            AUTH_CACHE = json.load(f)
        for k in ["admins", "participants", "blocked", "authorized_users"]:
            if k not in AUTH_CACHE:
                AUTH_CACHE[k] = [] if k == "admins" else {}
        print(f"Auth DB loaded from local file. Participants: {len(AUTH_CACHE.get('participants', {}))}")
    except Exception as e:
        print(f"Error loading local auth DB: {e}")


def load_auth_db():
    global AUTH_CACHE, AUTH_SHA
    if not GITHUB_TOKEN:
        print("GITHUB_TOKEN 미설정 — GitHub auth DB 동기화를 건너뛰고 로컬 파일을 사용합니다.")
        _load_auth_db_local()
        return
    url = f"https://api.github.com/repos/{GITHUB_REPO}/contents/{AUTH_FILE}"
    headers = {
        "Authorization": f"Bearer {GITHUB_TOKEN}",
        "User-Agent": "Pickle-Agent",
        "Accept": "application/vnd.github.v3+json"
    }
    try:
        req = urllib.request.Request(url, headers=headers)
        with urllib.request.urlopen(req, timeout=5) as resp:
            data = json.loads(resp.read().decode("utf-8"))
            AUTH_SHA = data.get("sha")
            content_decoded = base64.b64decode(data["content"]).decode("utf-8")
            AUTH_CACHE = json.loads(content_decoded)
            for k in ["admins", "participants", "blocked", "authorized_users"]:
                if k not in AUTH_CACHE:
                    AUTH_CACHE[k] = [] if k == "admins" else {}
            if "invite_code" not in AUTH_CACHE or not AUTH_CACHE["invite_code"]:
                AUTH_CACHE["invite_code"] = "스카이본부장"
                if k not in AUTH_CACHE:
                    AUTH_CACHE[k] = [] if k == "admins" else {}
            # 이전 버전 approved 데이터가 있을 경우 participants로 이전
            if "approved" in AUTH_CACHE:
                for uid, uinfo in AUTH_CACHE.pop("approved", {}).items():
                    if uid not in AUTH_CACHE["participants"]:
                        AUTH_CACHE["participants"][uid] = {
                            "id": uid,
                            "first_seen": uinfo.get("approved_at", get_now_kst()),
                            "last_seen": uinfo.get("approved_at", get_now_kst()),
                            "count": 1,
                            "last_utterance": uinfo.get("name", "이전 이용자")
                        }
            AUTH_CACHE.pop("pending", None)
            try:
                with open(AUTH_FILE, "w", encoding="utf-8") as f:
                    json.dump(AUTH_CACHE, f, ensure_ascii=False, indent=2)
            except Exception:
                pass
            print(f"Auth DB loaded from GitHub. Admins: {len(AUTH_CACHE.get('admins', []))}, Participants: {len(AUTH_CACHE.get('participants', {}))}, Blocked: {len(AUTH_CACHE.get('blocked', {}))}")
    except Exception as e:
        print(f"Error loading auth DB from GitHub: {e}")
        if os.path.exists(AUTH_FILE):
            try:
                with open(AUTH_FILE, "r", encoding="utf-8") as f:
                    AUTH_CACHE = json.load(f)
                    for k in ["admins", "participants", "blocked"]:
                        if k not in AUTH_CACHE:
                            AUTH_CACHE[k] = [] if k == "admins" else {}
            except Exception:
                pass

def _push_auth_to_github_worker(commit_msg: str):
    # v3.9.8 보안: 참여자 명단·강퇴 목록(auth_db.json)을 저장소에 커밋하지 않는다(기본 차단).
    # 필요하면 Render 환경변수 AUTH_PUSH_TO_GITHUB=1 로만 되살린다.
    if not AUTH_PUSH_ENABLED or not GITHUB_TOKEN:
        print(f"Auth push skipped ({commit_msg}) — AUTH_PUSH_TO_GITHUB={os.environ.get('AUTH_PUSH_TO_GITHUB', '0')}, token={'set' if GITHUB_TOKEN else 'none'}")
        return
    global AUTH_SHA
    url = f"https://api.github.com/repos/{GITHUB_REPO}/contents/{AUTH_FILE}"
    headers = {
        "Authorization": f"Bearer {GITHUB_TOKEN}",
        "User-Agent": "Pickle-Agent",
        "Accept": "application/vnd.github.v3+json"
    }
    try:
        # 최신 sha 먼저 조회하여 409 충돌 방지
        req_get = urllib.request.Request(url, headers=headers)
        with urllib.request.urlopen(req_get, timeout=5) as r:
            AUTH_SHA = json.loads(r.read().decode("utf-8")).get("sha")

        content_str = json.dumps(AUTH_CACHE, ensure_ascii=False, indent=2)
        b64_content = base64.b64encode(content_str.encode("utf-8")).decode("utf-8")
        payload = {
            "message": commit_msg,
            "content": b64_content,
            "sha": AUTH_SHA
        }
        req_put = urllib.request.Request(url, data=json.dumps(payload).encode("utf-8"), headers=headers, method="PUT")
        with urllib.request.urlopen(req_put, timeout=5) as resp:
            res = json.loads(resp.read().decode("utf-8"))
            AUTH_SHA = res.get("content", {}).get("sha")
            print(f"Pushed auth update to GitHub: {commit_msg}")
    except Exception as e:
        print(f"Error pushing auth to GitHub: {e}")

def save_auth_db(commit_msg: str, sync_github: bool = False):
    global AUTH_CACHE
    try:
        with open(AUTH_FILE, "w", encoding="utf-8") as f:
            json.dump(AUTH_CACHE, f, ensure_ascii=False, indent=2)
    except Exception:
        pass

    if sync_github:
        # 비동기 백그라운드 스레드로 실행하여 사용자/관리자 응답 지연 0초 보장!
        t = threading.Thread(target=_push_auth_to_github_worker, args=(commit_msg,), daemon=True)
        t.start()

load_auth_db()

def get_invite_code() -> str:
    return AUTH_CACHE.get("invite_code", "스카이본부장")

def set_invite_code(new_code: str):
    code = new_code.strip()
    AUTH_CACHE["invite_code"] = code
    save_auth_db(f"Update invite code to {code}", sync_github=True)

def reset_authorized_users():
    AUTH_CACHE["authorized_users"] = {}
    save_auth_db("Reset all authorized users", sync_github=True)

def is_authorized(user_id: str) -> bool:
    # 2026-11-13 본부장님 지침: 초대코드 입력 절차 완전 폐지 (누구나 즉시 이용)
    return True

def authorize_user(user_id: str, code_used: str):
    if not user_id:
        return
    if "authorized_users" not in AUTH_CACHE:
        AUTH_CACHE["authorized_users"] = {}
    AUTH_CACHE["authorized_users"][user_id] = {
        "id": user_id,
        "authorized_at": get_now_kst(),
        "code": code_used
    }
    save_auth_db(f"Authorize user {user_id[-6:]}", sync_github=True)

def check_invite_code_match(utterance: str) -> bool:
    target_code = get_invite_code().strip().replace(" ", "").lower()
    clean_utt = utterance.strip().replace(" ", "").lower()
    if not clean_utt or not target_code:
        return False
    return clean_utt == target_code or target_code in clean_utt

def is_admin(user_id: str) -> bool:
    if not user_id:
        return False
    return user_id in AUTH_CACHE.get("admins", [])

def is_blocked(user_id: str) -> bool:
    if not user_id:
        return False
    return user_id in AUTH_CACHE.get("blocked", {})

def register_admin(user_id: str, name: str = "최정우 본부장 (Admin)"):
    if user_id not in AUTH_CACHE["admins"]:
        AUTH_CACHE["admins"].append(user_id)
    AUTH_CACHE.get("blocked", {}).pop(user_id, None)
    save_auth_db(f"Register admin: {name}", sync_github=True)

def track_participant(user_id: str, utterance: str):
    if not user_id:
        return
    if "participants" not in AUTH_CACHE:
        AUTH_CACHE["participants"] = {}
    now_str = get_now_kst()
    p = AUTH_CACHE["participants"].get(user_id)
    if not p:
        AUTH_CACHE["participants"][user_id] = {
            "id": user_id,
            "first_seen": now_str,
            "last_seen": now_str,
            "count": 1,
            "last_utterance": utterance[:60]
        }
    else:
        p["last_seen"] = now_str
        p["count"] = p.get("count", 0) + 1
        p["last_utterance"] = utterance[:60]
    # 실시간 로컬 초고속 저장 (GitHub 동기화는 강퇴 시에만 수행하여 속도 극대화)
    save_auth_db(f"Track user {user_id[-6:]}", sync_github=False)

def get_sorted_participants() -> List[Dict[str, Any]]:
    parts = list(AUTH_CACHE.get("participants", {}).values())
    parts.sort(key=lambda x: x.get("last_seen", ""), reverse=True)
    return parts

def block_user_by_target(target: str) -> Tuple[bool, str]:
    target = target.strip()
    parts = get_sorted_participants()
    target_uid = None
    target_info = None

    if target.isdigit():
        idx = int(target) - 1
        if 0 <= idx < len(parts):
            target_info = parts[idx]
            target_uid = target_info.get("id")
        else:
            return False, f"❌ 유효하지 않은 번호입니다. (1~{len(parts)}번 선택 가능)"
    else:
        for p in parts:
            p_id = p.get("id", "")
            if target.lower() in p_id.lower() or p_id.endswith(target):
                target_uid = p_id
                target_info = p
                break

    if not target_uid:
        if target in AUTH_CACHE.get("participants", {}):
            target_uid = target
            target_info = AUTH_CACHE["participants"][target]

    if not target_uid:
        return False, f"❌ 참여자 명단에서 '{target}' 이용자를 찾을 수 없습니다.\n`명단` 입력 후 표시되는 번호(예: `강퇴 1`)로 시도해 주세요."

    if target_uid in AUTH_CACHE.get("admins", []):
        return False, "⚠️ 최고 관리자 계정은 강퇴할 수 없습니다."

    # 참여자 및 인증 목록에서 제거하고 차단 목록에 등록
    AUTH_CACHE.get("participants", {}).pop(target_uid, None)
    AUTH_CACHE.get("authorized_users", {}).pop(target_uid, None)
    AUTH_CACHE["blocked"][target_uid] = {
        "id": target_uid,
        "blocked_at": get_now_kst(),
        "last_seen": target_info.get("last_seen", ""),
        "last_utterance": target_info.get("last_utterance", ""),
        "count": target_info.get("count", 1)
    }
    save_auth_db(f"Block user: {target_uid[-6:]}", sync_github=True)
    short_id = target_uid[-6:]
    last_utt = target_info.get("last_utterance", "-")
    return True, f"🚫 [{target}번 이용자] 강퇴(차단) 완료\n\n• 최근 질의: {last_utt}\n• ID: ...{short_id}\n\n해당 사용자는 이제 챗봇을 이용할 수 없습니다.\n(차단 해제: `차단해제 1` 또는 `차단목록` 확인)"

def unblock_user_by_target(target: str) -> Tuple[bool, str]:
    target = target.strip()
    blocked = list(AUTH_CACHE.get("blocked", {}).values())
    blocked.sort(key=lambda x: x.get("blocked_at", ""), reverse=True)
    target_uid = None
    target_info = None

    if target.isdigit():
        idx = int(target) - 1
        if 0 <= idx < len(blocked):
            target_info = blocked[idx]
            target_uid = target_info.get("id")
        else:
            return False, f"❌ 유효하지 않은 번호입니다. (1~{len(blocked)}번)"
    else:
        for b in blocked:
            b_id = b.get("id", "")
            if target.lower() in b_id.lower() or b_id.endswith(target):
                target_uid = b_id
                target_info = b
                break

    if not target_uid:
        return False, f"❌ 차단 목록에서 '{target}' 이용자를 찾을 수 없습니다."

    AUTH_CACHE.get("blocked", {}).pop(target_uid, None)
    AUTH_CACHE["participants"][target_uid] = {
        "id": target_uid,
        "first_seen": target_info.get("blocked_at", get_now_kst()),
        "last_seen": get_now_kst(),
        "count": target_info.get("count", 1),
        "last_utterance": target_info.get("last_utterance", "")
    }
    save_auth_db(f"Unblock user: {target_uid[-6:]}", sync_github=True)
    short_id = target_uid[-6:]
    return True, f"✅ [...{short_id}] 이용자 차단 해제 완료!\n다시 정상적으로 챗봇을 이용할 수 있습니다."

def build_blocked_response():
    return {
        "version": "2.0",
        "template": {
            "outputs": [
                {
                    "simpleText": {
                        "text": "🚫 이용이 제한된 사용자입니다.\n\n관리자에 의해 챗봇 이용 권한이 차단되었습니다.\n(문의: 최정우 본부장)"
                    }
                }
            ]
        }
    }

def build_invite_code_required_response():
    return {
        "version": "2.0",
        "template": {
            "outputs": [
                {
                    "simpleText": {
                        "text": "🔒 스카이블루에셋 안양비전본부 전용 챗봇입니다.\n\n본 챗봇은 본부 설계사 전용으로 운영되며, 최초 1회 [초대코드] 입력 후 이용하실 수 있습니다.\n\n본부장님이 공유해 주신 초대코드를 채팅창에 그대로 입력해 주세요.\n\n(문의: 최정우 본부장)"
                    }
                }
            ]
        }
    }

def build_invite_code_success_response():
    return {
        "version": "2.0",
        "template": {
            "outputs": [
                {
                    "simpleText": {
                        "text": "🎉 스카이블루에셋 안양비전본부 인증 완료!\n\n초대코드가 정상 확인되었습니다.\n이제 수수료 및 시책 계산 챗봇을 자유롭게 이용하실 수 있습니다.\n\n[사용 방법]\n• 상품명과 금액을 입력해 주세요.\n  예: 흥국 오튼튼 20만 20년납\n  예: 현대해상 주력 20만\n• 시책 확인: KB손보 2주차 시책지"
                    }
                }
            ],
            "quickReplies": [
                {"label": "흥국 오튼튼 20만 20년납", "action": "message", "messageText": "흥국 오튼튼 20만 20년납"},
                {"label": "현대해상 주력 20만", "action": "message", "messageText": "현대해상 주력 20만"},
                {"label": "도움말", "action": "message", "messageText": "도움말"}
            ]
        }
    }

def build_already_authorized_response():
    return {
        "version": "2.0",
        "template": {
            "outputs": [
                {
                    "simpleText": {
                        "text": "✅ 이미 인증이 완료된 계정입니다!\n\n언제든 상품명과 보험료를 입력하시면 즉시 수수료와 시책을 계산해 드립니다.\n\n(예: `흥국 오튼튼 20만 20년납`, `현대해상 주력 20만`)"
                    }
                }
            ],
            "quickReplies": [
                {"label": "흥국 오튼튼 20만 20년납", "action": "message", "messageText": "흥국 오튼튼 20만 20년납"},
                {"label": "현대해상 주력 20만", "action": "message", "messageText": "현대해상 주력 20만"},
                {"label": "도움말", "action": "message", "messageText": "도움말"}
            ]
        }
    }

def build_admin_registered_response():
    return {
        "version": "2.0",
        "template": {
            "outputs": [
                {
                    "simpleText": {
                        "text": "👑 최고 관리자(Admin) 인증 완료\n\n최정우 본부장님, 관리자 권한이 등록되었습니다.\n챗봇은 누구나 바로 계산기를 이용할 수 있으며, 본부장님은 참여자 명단 조회 및 강퇴(차단)가 가능합니다.\n\n[관리자 명령어]\n• 명단 : 최근 챗봇 참여자/이용자 확인\n• 강퇴 [번호] : 해당 이용자 강퇴 및 차단 (예: 강퇴 1)\n• 차단목록 : 현재 차단된 이용자 목록\n• 차단해제 [번호] : 차단 해제 (예: 차단해제 1)"
                    }
                }
            ]
        }
    }

def handle_admin_command(utterance: str) -> Optional[Dict[str, Any]]:
    utt = utterance.strip()

    # 초대코드 관련 문의
    if utt in ["초대코드", "코드", "코드확인", "비밀번호", "초대장"] or utt.startswith("코드변경 ") or utt.startswith("초대코드변경 ") or utt.startswith("초대코드 ") or utt in ["인증초기화", "인증리셋", "초대초기화"]:
        return {
            "version": "2.0",
            "template": {
                "outputs": [
                    {
                        "simpleText": {
                            "text": "💡 현재 챗봇은 초대코드 제한이 완전히 해제되어 누구나 자유롭게 즉시 이용할 수 있습니다.\n\n[관리자 명령어]\n• 명단 : 최근 참여자 명단 확인\n• 강퇴 [번호] : 특정 이용자 차단\n• 차단목록 : 현재 차단된 이용자 목록\n• 차단해제 [번호] : 차단 해제"
                        }
                    }
                ]
            }
        }
    if utt in ["명단", "참여자", "참여자명단", "참여자목록", "사용자", "사용자명단", "이용자", "이용자명단"]:
        parts = get_sorted_participants()
        if not parts:
            return {
                "version": "2.0",
                "template": {
                    "outputs": [{"simpleText": {"text": "👥 현재 기록된 챗봇 참여자가 없습니다.\n(설계사들이 챗봇을 이용하면 자동으로 명단에 등록됩니다)"}}]
                }
            }
        lines = [f"👥 최근 챗봇 참여자 명단 (총 {len(parts)}명 - 전체 자유 이용)\n"]
        for i, p in enumerate(parts[:15], 1):
            short_id = p.get("id", "")[-6:]
            last_time = p.get("last_seen", "")[11:16]
            last_utt = p.get("last_utterance", "-")
            count = p.get("count", 1)
            is_adm = " (👑본부장)" if p.get("id") in AUTH_CACHE.get("admins", []) else ""
            lines.append(f"{i}. [{last_time}] {last_utt}{is_adm}\n   • 누적 {count}회 | ID: ...{short_id}")
        lines.append(f"\n────────────────\n🚫 강퇴: `강퇴 1` | 💡 초대코드 없이 누구나 즉시 계산 가능")
        return {
            "version": "2.0",
            "template": {
                "outputs": [{"simpleText": {"text": "\n".join(lines)}}]
            }
        }

    elif utt.startswith("강퇴 ") or utt.startswith("차단 "):
        target = utt.replace("강퇴 ", "").replace("차단 ", "").strip()
        ok, msg = block_user_by_target(target)
        return {
            "version": "2.0",
            "template": {
                "outputs": [{"simpleText": {"text": msg}}]
            }
        }

    elif utt in ["차단목록", "강퇴목록"]:
        blocked = list(AUTH_CACHE.get("blocked", {}).values())
        blocked.sort(key=lambda x: x.get("blocked_at", ""), reverse=True)
        if not blocked:
            return {
                "version": "2.0",
                "template": {
                    "outputs": [{"simpleText": {"text": "📋 현재 차단(강퇴)된 이용자가 없습니다."}}]
                }
            }
        lines = [f"🚫 차단(강퇴) 이용자 목록 (총 {len(blocked)}명)\n"]
        for i, b in enumerate(blocked[:15], 1):
            short_id = b.get("id", "")[-6:]
            b_time = b.get("blocked_at", "")[5:16]
            last_utt = b.get("last_utterance", "-")
            lines.append(f"{i}. ID: ...{short_id} ({b_time})\n   • 최근 질의: {last_utt}")
        lines.append("\n💡 차단 해제 방법: `차단해제 1` 또는 `차단해제 [번호]`")
        return {
            "version": "2.0",
            "template": {
                "outputs": [{"simpleText": {"text": "\n".join(lines)}}]
            }
        }

    elif utt.startswith("차단해제 ") or utt.startswith("강퇴해제 ") or utt.startswith("해제 "):
        target = utt.replace("차단해제 ", "").replace("강퇴해제 ", "").replace("해제 ", "").strip()
        ok, msg = unblock_user_by_target(target)
        return {
            "version": "2.0",
            "template": {
                "outputs": [{"simpleText": {"text": msg}}]
            }
        }

    return None

import json
MASTER_JSON_PATH = os.path.join(os.path.dirname(__file__), 'master_life_products.json')
if os.path.exists(MASTER_JSON_PATH):
    with open(MASTER_JSON_PATH, 'r', encoding='utf-8') as _f:
        LIFE_PRODUCTS = json.load(_f)
else:
    LIFE_PRODUCTS = []

# 손보 주차별 시책 마스터 데이터 로드
NONLIFE_WEEKLY_PATH = os.path.join(os.path.dirname(__file__), 'nonlife_weekly_incentives.json')
if os.path.exists(NONLIFE_WEEKLY_PATH):
    try:
        with open(NONLIFE_WEEKLY_PATH, 'r', encoding='utf-8') as _nwf:
            NONLIFE_WEEKLY_DATA = json.load(_nwf)
    except Exception as _e:
        NONLIFE_WEEKLY_DATA = {}
else:
    NONLIFE_WEEKLY_DATA = {}

WEEK_LABELS = ["1주차", "2주차", "3주차", "4주차", "5주차"]


def week_index(week_label: str) -> int:
    """'2주차' → 1. 목록에 없는 표기는 -1."""
    try:
        return WEEK_LABELS.index(week_label)
    except (ValueError, AttributeError):
        return -1


def current_calendar_week(now: Optional[datetime.datetime] = None) -> str:
    """오늘 날짜가 속한 손보 시책 주차 (1~8일=1주차, 9~15일=2주차, 16~22일=3주차, 23일 이후=4주차)."""
    now = now or datetime.datetime.now()
    day = now.day
    if day <= 8:
        return "1주차"
    if day <= 15:
        return "2주차"
    if day <= 22:
        return "3주차"
    return "4주차"


def latest_week_with_data(up_to: Optional[str] = None, company: Optional[str] = None) -> Optional[str]:
    """시책 데이터가 실제로 존재하는 가장 최근(늦은) 주차.
    up_to(대기 기준 주차) 이하 주차를 우선하고, 그 범위에 없으면 전체에서 가장 늦은 주차를 돌려준다.
    company를 주면 그 회사의 전단지가 있는 주차만 본다. (v3.8.10)
    """
    weeks_data = NONLIFE_WEEKLY_DATA.get("weeks", {}) or {}
    available = []
    for wk in weeks_data:
        comps = (weeks_data.get(wk) or {}).get("companies", {}) or {}
        if company:
            if comps.get(company):
                available.append(wk)
        elif comps:
            available.append(wk)
    available = [w for w in available if week_index(w) >= 0]
    if not available:
        return None
    available.sort(key=week_index)
    if up_to and week_index(up_to) >= 0:
        bounded = [w for w in available if week_index(w) <= week_index(up_to)]
        if bounded:
            return bounded[-1]
    return available[-1]


def has_nonlife_dec_data(month: str = "2026-12") -> bool:
    """12월 손보 시책지가 1건이라도 반영됐는지 (v3.9.1)."""
    months = NONLIFE_WEEKLY_DATA.get("months", {}) or {}
    weeks = ((months.get(month) or {}).get("weeks") or {})
    return any((w or {}).get("companies") for w in weeks.values())


def nonlife_december_mode() -> bool:
    """손보 계산이 12월 주기인지 (v3.9.1). false면 보존된 11월 주차 데이터를 쓴다."""
    return NONLIFE_WEEKLY_DATA.get("current_month") == "2026-12"


def nonlife_month_label() -> str:
    """손보 카드·안내에 쓰는 월 표기 (데이터의 current_month 기준)."""
    cur = str(NONLIFE_WEEKLY_DATA.get("current_month") or "2026-12")
    try:
        return f"{int(cur.split('-')[1])}월"
    except Exception:
        return CURRENT_MONTH_LABEL


def _parse_dec_period(period: str):
    """'12.07 ~ 12.11' → (1207, 1211). 형식이 다르면 None (v3.9.7)."""
    m = re.match(r'\s*(\d{1,2})\s*\.\s*(\d{1,2})\s*~\s*(\d{1,2})\s*\.\s*(\d{1,2})', period or '')
    if not m:
        return None
    return (int(m.group(1)) * 100 + int(m.group(2)), int(m.group(3)) * 100 + int(m.group(4)))


def dec_period_week(now: Optional[datetime.datetime] = None) -> Optional[str]:
    """12월 시책지에 인쇄된 적용 기간으로 '오늘의 주차'를 판정 (v3.9.7).

    손보 시책 주차 경계가 달력 기준(1~8 / 9~15 / 16~22 / 23~)과 다르다 — 12월 1주차는
    12.01~12.06, 2주차는 12.07~12.11(12/12~13 전산통합으로 수납 중단)로 인쇄됐다.
    달력 함수만 쓰면 12/7에도 이미 끝난 1주차 시책으로 계산된다.
    기간이 인쇄된 주차만 대상으로 하고, 오늘이 모든 기간 밖이면 다음 주차(대기중 표기용)를 돌려준다.
    """
    now = now or datetime.datetime.now()
    if now.month != 12:
        return None
    today = now.month * 100 + now.day
    known = []
    for wk, w_obj in (dec_nonlife_weeks() or {}).items():
        idx = week_index(wk)
        rng = _parse_dec_period((w_obj or {}).get("period"))
        if idx >= 0 and rng:
            known.append((idx, wk, rng))
    if not known:
        return None
    known.sort()
    for idx, wk, (s, e) in known:
        if s <= today <= e:
            return wk
    if today < known[0][2][0]:
        return known[0][1]
    later = [k for k in known if k[2][1] < today]
    if later:
        nxt = later[-1][0] + 1
        for wk in WEEK_LABELS:
            if week_index(wk) == nxt:
                return wk
        return later[-1][1]
    return known[-1][1]


def nonlife_target_week(now: Optional[datetime.datetime] = None) -> str:
    """대기 기준 주차 — 12월 기준인데 날짜가 아직 11월이면 12월 1주차로 본다 (v3.9.1).

    v3.9.7: 12월에는 전단지 적용 기간(months.2026-12.weeks.*.period)으로 판정한다.
    """
    now = now or datetime.datetime.now()
    if nonlife_december_mode() and now.year == 2026 and now.month < 12:
        return "1주차"
    if nonlife_december_mode():
        wk = dec_period_week(now)
        if wk:
            return wk
    return current_calendar_week(now)


def resolve_nonlife_week(requested_week: Optional[str] = None) -> Tuple[str, str, bool, Dict[str, Any], str]:
    """
    주차별 손보 시책 데이터 매칭:
    (반환: resolved_week, period_str, is_fallback, week_companies_dict, target_week)
      - target_week: 사용자가 지정했거나 오늘 날짜가 속한 '대기 기준' 주차 (예: 3주차)
      - resolved_week: 그 주차 데이터가 없을 때 데이터가 존재하는 가장 최근 주차로 폴백
      - is_fallback: target_week 시책지가 아직 없어 이전(직전 최신 완료) 주차 요율로 계산 중

    v3.9.1: NONLIFE_WEEKLY_DATA['current_month']가 "2026-12"이면 11월 주차로 폴백하지 않는다.
            12월 주차 데이터가 없으면 빈 dict를 돌려주고 시상 0원(대기중)으로 계산한다.
    """
    weeks_data = NONLIFE_WEEKLY_DATA.get("weeks", {}) or {}

    def _pick(week_label: str):
        w_obj = weeks_data.get(week_label, {}) or {}
        return w_obj, (w_obj.get("companies", {}) or {})

    # 0. 12월 기준 전환 — 11월 주차 데이터로 폴백하지 않는다
    if NONLIFE_WEEKLY_DATA.get("current_month") == "2026-12":
        target_week = requested_week if requested_week in WEEK_LABELS else nonlife_target_week()
        dec_weeks = (((NONLIFE_WEEKLY_DATA.get("months") or {}).get("2026-12") or {}).get("weeks") or {})
        w_obj = dec_weeks.get(target_week) or {}
        comps = (w_obj.get("companies", {}) or {})
        period = w_obj.get("period") or f"12월 {target_week} 시책지 대기중"
        if comps:
            return target_week, period, False, comps, target_week
        return target_week, period, True, {}, target_week

    # 1. 사용자가 '1주차', '2주차' 등 명시한 경우
    if requested_week and requested_week in weeks_data:
        w_obj, comps = _pick(requested_week)
        if comps:
            return requested_week, w_obj.get("period", ""), False, comps, requested_week
        # 지정 주차 시책지 업로드 전: 1주차 고정이 아니라 데이터가 있는 가장 최근 주차로 폴백 (v3.8.10)
        fb_week = latest_week_with_data(up_to=requested_week)
        if fb_week:
            fb_obj, fb_comps = _pick(fb_week)
            return fb_week, fb_obj.get("period", ""), True, fb_comps, requested_week
        return requested_week, w_obj.get("period", ""), True, {}, requested_week

    # 2. 날짜 기준 현재 주차 자동 판별
    target_week = current_calendar_week()
    w_obj, comps = _pick(target_week)
    if comps:
        return target_week, w_obj.get("period", ""), False, comps, target_week

    # 해당 주차 시책지 업로드 전: 데이터가 있는 가장 최근(직전 완료) 주차로 계산하되 폴백 알림 플래그 (v3.8.10)
    fb_week = latest_week_with_data(up_to=target_week)
    if fb_week:
        fb_obj, fb_comps = _pick(fb_week)
        return fb_week, fb_obj.get("period", ""), True, fb_comps, target_week
    return target_week, w_obj.get("period", ""), True, {}, target_week

EMBEDDED_RATES_DATA = json.loads('{"life_rules": {"next_month_rate": 3.32, "company_installments": {"흥국": {"default": 0.96, "건강": 0.96, "종신": 0.96, "오튼튼": 0.96, "다사랑": 0.96}, "한화": {"default": 1.56, "H종신": 1.56, "제로백": 1.56, "일반보장": 2.76}, "DB": {"default": 1.32, "건강": 1.32, "알행종": 1.56}, "신한": {"default": 0.84, "건강": 0.84, "종신": 1.56}, "KB": {"default": 3.48}, "메트": {"default": 3.84, "연금": 4.8, "종신": 3.84, "백만인": 2.52}, "농협": {"default": 1.56, "투스텝": 1.56, "기타": 0.6}, "동양": {"default": 1.08, "어린이": 1.08, "쑥쑥": 1.08, "단기납": 1.56, "종신": 1.8, "경영인": 2.28}, "라이나": {"default": 1.56, "건강": 1.56}, "교보": {"default": 2.76}, "KDB": {"default": 1.56}, "ABL": {"default": 1.56}, "미래": {"default": 2.76}, "하나": {"default": 0.96, "건강": 0.96, "일반": 1.56}, "푸본현대": {"default": 1.56, "표준": 6.12, "MAX원픽": 1.56, "마이픽": 1.56}, "IM": {"default": 2.04}, "IBK": {"default": 2.76}}, "incentives": {"흥국": {"전략": {"name": "흥국생명 전략 6종 (오튼튼/다사랑 등)", "next_month_base": 4.0, "next_month_sky": 2.0, "install_period_bonus": 6.0, "install_strategy_bonus": 2.0, "total_rate": 14.0, "note": "20만원 구간 기준, 본사 전략시책(+200%) 포함"}, "일반": {"name": "흥국생명 일반 건강", "next_month_base": 4.0, "next_month_sky": 0.0, "install_period_bonus": 6.0, "install_strategy_bonus": 0.0, "total_rate": 10.0, "note": "20만원 구간 기준"}}}}, "nonlife_rules": {"conversion_rate": 0.92, "next_month_rate": 6.1, "installment_rate": 1.32, "total_commission_rate": 7.42, "companies": ["현대해상", "메리츠", "KB손보", "한화손보", "DB손보", "롯데손보", "흥국화재", "농협손보", "하나손보"], "incentives": {"현대해상": {"주력": {"name": "현대해상 주력보종 (퍼펙트/간편/굿앤굿)", "next_month_base": 1.0, "next_month_sky": 2.6, "install_week_bonus": 2.0, "install_main_bonus": 3.0, "install_sky_2nd": 1.7, "total_rate": 10.3, "note": "1주차 가동(200%) + 주력가동(300%) + SKY 2차년도(170%) 포함"}, "일반": {"name": "현대해상 일반 인보험", "next_month_base": 1.0, "next_month_sky": 2.6, "install_week_bonus": 2.0, "install_main_bonus": 0.0, "install_sky_2nd": 1.7, "total_rate": 7.3, "note": "주력보종 가동시상(300%) 제외"}}, "KB손보": {"주력": {"name": "KB손해보험 1주차 주력보종", "next_month_base": 1.0, "next_month_sky": 2.6, "install_week_bonus": 2.0, "install_main_bonus": 2.0, "install_sky_2nd": 0.0, "total_rate": 7.6, "note": "익월 360% + 1주차 가동 200% + 주력 200%"}}, "한화손보": {"주력": {"name": "한화손해보험 1주차 주력보종", "next_month_base": 1.0, "next_month_sky": 0.5, "install_week_bonus": 4.0, "install_main_bonus": 2.0, "install_sky_2nd": 0.0, "total_rate": 7.5, "note": "익월 150% + 1주차 인보험 400% + 주력 200%"}}, "메리츠": {"주력": {"name": "메리츠화재 1주차 주력보종", "next_month_base": 1.0, "next_month_sky": 2.5, "install_week_bonus": 2.0, "install_main_bonus": 2.0, "install_sky_2nd": 0.0, "total_rate": 7.5, "note": "익월 350% + 1주차 가동 200% + 주력 200%"}}}}}')

COMPANY_RATES = EMBEDDED_RATES_DATA
LIFE_RULES = COMPANY_RATES['life_rules']
NONLIFE_RULES = COMPANY_RATES['nonlife_rules']

# 손보사 1주차 시책 규칙 확장 (DB손보 포함)
NONLIFE_RULES['incentives']['DB손보'] = {
    "주력": {
        "next_month_base": 1.0,
        "next_month_sky": 2.6,
        "install_week_bonus": 2.0,
        "install_main_bonus": 2.0,
        "install_sky_2nd": 1.7,
        "install_sky_add": 1.0,
        "total_rate": 10.3,
        "basis": "익월 360%(기본100+SKY260) + 13회차 670%(2차년도170+주간200+주력200+SKY100)",
        "cont_bonus_rate": 2.0,
        "cont_desc": "전월(10월) 10만↑ 달성 시 연속가동 +20만 원(200%) 추가 합산 가능"
    },
    "일반": {
        "next_month_base": 1.0,
        "next_month_sky": 2.6,
        "install_week_bonus": 2.0,
        "install_main_bonus": 0.0,
        "install_sky_2nd": 1.7,
        "install_sky_add": 1.0,
        "total_rate": 8.3,
        "basis": "익월 360%(기본100+SKY260) + 13회차 470%(2차년도170+주간200+SKY100)",
        "cont_bonus_rate": 2.0,
        "cont_desc": "전월(10월) 10만↑ 달성 시 연속가동 +20만 원(200%) 추가 합산 가능"
    }
}
NONLIFE_RULES['incentives']['현대해상']['주력']['basis'] = "익월 360%(기본100+SKY260) + 13회차 670%(2차년도170+1주가동200+주력가동300)"
NONLIFE_RULES['incentives']['현대해상']['주력']['cont_bonus_rate'] = 2.0
NONLIFE_RULES['incentives']['현대해상']['주력']['cont_desc'] = "전월 연속가동 달성 시 추가시상 합산 가능"

NONLIFE_RULES['incentives']['KB손보']['주력']['basis'] = "익월 360%(기본100+SKY260) + 13회차 400%(1주가동200+주력200)"
NONLIFE_RULES['incentives']['한화손보']['주력']['basis'] = "익월 150%(기본100+전략50) + 13회차 600%(주차400+주력200)"
NONLIFE_RULES['incentives']['메리츠']['주력']['basis'] = "익월 150%(기본100+전략50) + 13회차 600%(주차400+주력200)"

# ==========================================
# 1. 26개 보험사 마스터 정보 (동의어, 대표상품, 시책지 등)
# ==========================================
ALL_COMPANIES = {
    # 손해보험사 (9개사)
    "현대해상": {
        "category": "손해보험",
        "aliases": ["현대해상", "현대"],
        "default_prod": "주력보종",
        "flyer": "현대해상_12월_5주차.png",
        "recommendations": ["주력보종 20만원", "주력보종 10만원", "퍼펙트 20만원"]
    },
    "DB손보": {
        "category": "손해보험",
        "aliases": ["DB손해보험", "DB손보", "디비손보", "디비손", "동부화재"],
        "default_prod": "주력보종",
        "flyer": "DB손보_12월_5주차.png",
        "recommendations": ["주력보종 20만원", "주력보종 10만원", "주력보종 20만원 연속포함"]
    },
    "KB손보": {
        "category": "손해보험",
        "aliases": ["KB손해보험", "KB손보", "케이비손보"],
        "default_prod": "주력보종",
        "flyer": "KB손보_12월_5주차.jpg",
        "recommendations": ["주력보종 20만원", "주력보종 10만원"]
    },
    "한화손보": {
        "category": "손해보험",
        "aliases": ["한화손해보험", "한화손보"],
        "default_prod": "주력보종",
        "flyer": "한화손보_12월_5주차.jpg",
        "recommendations": ["주력보종 20만원", "주력보종 10만원"]
    },
    "메리츠": {
        "category": "손해보험",
        "aliases": ["메리츠화재", "메리츠"],
        "default_prod": "인보험",
        "flyer": "메리츠_12월_5주차.png",
        "recommendations": ["인보험 20만원", "인보험 10만원"]
    },
    "롯데손보": {
        "category": "손해보험",
        "aliases": ["롯데손해보험", "롯데손보", "롯데"],
        "default_prod": "주력보종",
        "flyer": "롯데손보_12월_5주차.png",
        "recommendations": ["주력보종 20만원", "주력보종 10만원"]
    },
    "흥국화재": {
        "category": "손해보험",
        "aliases": ["흥국화재"],
        "default_prod": "주력보종",
        "flyer": "흥국화재_12월_5주차.jpg",
        "recommendations": ["주력보종 20만원", "주력보종 10만원"]
    },
    "농협손보": {
        "category": "손해보험",
        "aliases": ["농협손해보험", "농협손보"],
        "default_prod": "주력보종",
        "flyer": "농협손보_12월_1주차.jpg",
        "recommendations": ["주력보종 20만원", "주력보종 10만원"]
    },
    "하나손보": {
        "category": "손해보험",
        "aliases": ["하나손해보험", "하나손보"],
        "default_prod": "주력보종",
        "flyer": "하나손보_12월_1주차.jpg",
        "recommendations": ["주력보종 20만원", "주력보종 10만원"]
    },

    # 생명보험사 (17개사)
    "흥국생명": {
        "category": "생명보험",
        "aliases": ["흥국생명", "흥국"],
        "default_prod": "오튼튼",
        "default_term": "20년납",
        "flyer": "흥국생명_12월.jpg",
        "recommendations": ["오튼튼 20만 20년납", "오튼튼 20만 핑크멤버스 포함", "3.10.5 20만 20년납", "다사랑 20만 20년납"]
    },
    "한화생명": {
        "category": "생명보험",
        "aliases": ["한화생명", "한화"],
        "default_prod": "건강더한종신",
        "default_term": "10년납",
        "flyer": "한화생명_12월.jpg",
        "recommendations": ["건강더한종신 50만 10년납", "건강더한종신 100만 10년납", "하나로H종신 50만 15년납"]
    },
    "DB생명": {
        "category": "생명보험",
        "aliases": ["DB생명", "디비생명", "동부생명", "DB", "디비"],
        "default_prod": "알행플종신",
        "default_term": "10년납",
        "flyer": "DB생명_12월.jpg",
        "recommendations": ["알행플종신 10만 10년납", "알행플종신 20만 10년납"]
    },
    "신한라이프": {
        "category": "생명보험",
        "aliases": ["신한라이프", "신한생명", "신한"],
        "default_prod": "신한통합건강 원",
        "default_term": "20년납",
        "flyer": "신한라이프_건강_12월.jpg",
        "recommendations": ["신한통합건강 원 20만", "신한통합건강 원 20만 연속포함", "모아더드림종신 20만"]
    },
    "KB라이프": {
        "category": "생명보험",
        "aliases": ["KB라이프", "KB생명", "케이비라이프", "케이비생명"],
        "default_prod": "딱좋은건강",
        "default_term": "20년납",
        "flyer": "KB라이프_12월.jpg",
        "recommendations": ["딱좋은건강 20만", "100세든든연금 20만"]
    },
    "라이나생명": {
        "category": "생명보험",
        "aliases": ["라이나생명", "라이나"],
        "default_prod": "새로담는건강보험",
        "default_term": "20년납",
        "flyer": "라이나생명_12월.jpg",
        "recommendations": ["새로담는건강 20만", "브레인케어 10만", "THE채우는종신 10년납 일반 20만", "THE채우는종신 7년납 20만"]
    },
    "미래에셋": {
        "category": "생명보험",
        "aliases": ["미래에셋생명", "미래에셋", "미래"],
        "default_prod": "M-케어건강",
        "default_term": "20년납",
        "flyer": "미래에셋_12월.jpg",
        "recommendations": ["M-케어건강 20만", "M-케어건강 10만", "M-케어건강 30만", "변액연금 20만"]
    },
    "메트라이프": {
        "category": "생명보험",
        "aliases": ["메트라이프", "메트"],
        "default_prod": "달러종신Plus",
        "default_term": "10년납",
        "flyer": "메트라이프_12월.jpg",
        "recommendations": ["달러종신Plus 20만 10년납", "달러종신Plus 20만 5년납", "달러종신Plus 20만 20년납", "변액리치 정기 20만"]
    },
    "동양생명": {
        "category": "생명보험",
        "aliases": ["동양생명", "동양"],
        "default_prod": "쑥쑥어린이",
        "default_term": "15년납",
        "flyer": "동양생명_12월.jpg",
        "recommendations": ["쑥쑥어린이 20만 15년납", "수호천사 20만"]
    },
    "교보생명": {
        "category": "생명보험",
        "aliases": ["교보생명", "교보"],
        "default_prod": "보장성",
        "default_term": "20년납",
        "flyer": "교보생명_12월.jpg",
        "recommendations": ["보장성 20만", "보장성 10만"]
    },
    "농협생명": {
        "category": "생명보험",
        "aliases": ["농협생명"],
        "default_prod": "건강플러스",
        "default_term": "20년납",
        "flyer": "농협생명_12월.jpg",
        "recommendations": ["건강플러스 20만", "투스텝종신 20만"]
    },
    "KDB생명": {
        "category": "생명보험",
        "aliases": ["KDB생명", "KDB"],
        "default_prod": "버팀목",
        "default_term": "10년납",
        "flyer": "KDB생명_12월.jpg",
        "recommendations": ["버팀목 20만", "버팀목 10만"]
    },
    "ABL생명": {
        "category": "생명보험",
        "aliases": ["ABL생명", "ABL"],
        "default_prod": "우리WON더채움",
        "default_term": "20년납",
        "flyer": "ABL생명_12월.jpg",
        "recommendations": ["우리WON더채움 20만", "우리WON세븐 20만"]
    },
    "하나생명": {
        "category": "생명보험",
        "aliases": ["하나생명"],
        "default_prod": "하나로라이트",
        "default_term": "20년납",
        "flyer": "하나생명_12월.jpg",
        "recommendations": ["하나로라이트 20만", "연결된종신 20만"]
    },
    "푸본현대": {
        "category": "생명보험",
        "aliases": ["푸본현대", "푸본"],
        "default_prod": "MAX원픽",
        "default_term": "20년납",
        "flyer": "푸본현대_12월.jpg",
        "recommendations": ["MAX원픽 20만", "마이픽 20만"]
    },
    "IM라이프": {
        "category": "생명보험",
        "aliases": ["IM라이프", "IM", "아이엠라이프", "아이엠생명", "아이엠"],
        "default_prod": "당당한인생",
        "default_term": "7년납",
        "flyer": "IM라이프_12월.jpg",
        "recommendations": ["당당한인생 20만", "트래블PRO 20만"]
    },
    "IBK연금": {
        "category": "생명보험",
        "aliases": ["IBK연금", "IBK"],
        "default_prod": "프리미엄연금",
        "default_term": "10년납",
        "flyer": "IBK연금_12월.jpg",
        "recommendations": ["프리미엄연금 20만", "하이브리드연금 20만"]
    }
}


def clean_product_display_name(prod_name: str) -> str:
    cleaned = re.sub(r'\(.*?\)', '', prod_name)
    cleaned = re.sub(r'가입금액\s*[:：]?\s*.*', '', cleaned)
    cleaned = re.sub(r'[,\/].*', '', cleaned)
    cleaned = re.sub(r'[\(\)]', ' ', cleaned)   # 짝이 안 맞은 괄호 잔여물 제거 (v3.8.13)
    cleaned = re.sub(r'\s+', ' ', cleaned).strip()
    return cleaned if cleaned else prod_name


def parse_premium(text: str) -> Optional[int]:
    """텍스트에서 보험료(원 단위)를 추출 (외화 가입금액 및 달러/불 제외)"""
    # 1. 외화 및 가입금액 마스킹
    cleaned = re.sub(r'\d+[\d,]*\s*만?\s*(?:달러|불|USD)', '', text, flags=re.IGNORECASE)
    cleaned = re.sub(r'가입금액\s*[:：]?\s*\S+', '', cleaned)
    
    # 2. 'X만원' 또는 'X만 원' 우선 매칭
    m_won = re.search(r'(\d+[\d,]*)\s*만\s*원', cleaned)
    if m_won:
        return int(m_won.group(1).replace(',', '')) * 10000
        
    # 3. 'X만' 매칭 (뒤에 년/회/세/차/건/대/달러 등이 오지 않는 경우)
    m_man = re.search(r'(\d+[\d,]*)\s*만(?!\s*(?:년|회|세|차|건|대|달러|불|USD))', cleaned)
    if m_man:
        return int(m_man.group(1).replace(',', '')) * 10000
        
    # 4. 'X,000원' 또는 'X원'
    m2 = re.search(r'(\d+[\d,]{3,})\s*원', cleaned)
    if m2:
        return int(m2.group(1).replace(',', ''))
        
    # 5. 고립된 숫자
    m3 = re.search(r'\b(\d{1,4})\b', cleaned)
    if m3:
        val = int(m3.group(1))
        if val in [5, 7, 10, 15, 20, 25, 30, 40, 50, 60, 70, 100, 150, 200, 300, 500]:
            return val * 10000
    return None


# 입력 "전체"가 금액 하나뿐인지 판별 (v3.8.8 금액만 재계산)
#   인정: 30만 / 30만원 / 50만 원 / 150000 / 150,000원 / 월 보험료 30만 / 30만으로
#   배제: 1, 2 (상품·납기·형 선택 번호), 10년납, 150000원 20년납, 30만 비교 (상품명 동반)
AMOUNT_ONLY_RE = re.compile(
    r'^(?:월\s*)?(?:보험료)?\s*'
    r'(?P<num>\d[\d,]*(?:\.\d+)?)\s*'
    r'(?P<unit>만원|만\s*원|만|원)?'
    r'\s*(?:으로|로)?$'
)

def parse_amount_only(text: str) -> Optional[int]:
    """문장 전체가 보험료 금액 하나일 때만 원 단위 금액으로 해석한다."""
    if not text:
        return None
    t = text.strip()
    if not t or len(t) > 16:
        return None
    m = AMOUNT_ONLY_RE.match(t)
    if not m:
        return None
    num_raw = m.group("num")
    unit = (m.group("unit") or "").replace(" ", "")
    try:
        num = float(num_raw.replace(",", ""))
    except ValueError:
        return None
    if unit.startswith("만"):
        value = int(round(num * 10000))
    elif unit == "원":
        value = int(round(num))
    else:
        # 단위 없는 숫자는 선택번호·연도 오인 방지를 위해 5만원 이상만 인정
        value = int(round(num))
        if value < 50000:
            return None
    if value < 10000 or value > 10000000:
        return None
    return value


def make_life_calc_ctx(company: str, product_name: str, s_factor: float, term: str,
                       gubun: str = "", contract_type: str = "개인",
                       continuous_mode: str = "none", premium: int = 200000) -> Dict[str, Any]:
    return {
        "category": "생명보험",
        "company": company,
        "product_name": product_name,
        "s_factor": s_factor,
        "term": term,
        "gubun": gubun or "",
        "contract_type": contract_type or "개인",
        "continuous_mode": continuous_mode or "none",
        "incentive_type": "전략",
        "premium": premium,
    }


def make_nonlife_calc_ctx(company: str, product_name: str, continuous_mode: str = "none",
                          requested_week: Optional[str] = None,
                          incentive_type: str = "주력", premium: int = 200000) -> Dict[str, Any]:
    return {
        "category": "손해보험",
        "company": company,
        "product_name": product_name,
        "continuous_mode": continuous_mode or "none",
        "requested_week": requested_week,
        "incentive_type": incentive_type,
        "premium": premium,
    }


def find_companies_in_text(text: str) -> List[str]:
    """문장에서 언급된 보험사 목록을 정확하고 중복 없이 추출 (긴 별칭 우선)"""
    alias_map = []
    for comp, data in ALL_COMPANIES.items():
        for alias in data['aliases']:
            alias_map.append((alias, comp))
    alias_map.sort(key=lambda x: len(x[0]), reverse=True)
    
    found = []
    used_spans = []
    for alias, comp in alias_map:
        for m in re.finditer(re.escape(alias), text, re.IGNORECASE):
            span = m.span()
            if not any(s <= span[0] < e or s < span[1] <= e for s, e in used_spans):
                used_spans.append(span)
                if comp not in found:
                    found.append(comp)
    return found


def pick_best_term_product(candidates: List[Dict[str, Any]], term: str, default_term: str = "10년납") -> Dict[str, Any]:
    target_term = term if term else default_term
    m = re.search(r'(\d+)\s*년', target_term)
    target_years = m.group(1) if m else ""
    
    # 1. Regex boundary match: e.g. 5년 does not match 15년 or 25년
    if target_years:
        pattern = rf'(?<!\d){target_years}년'
        for p in candidates:
            if re.search(pattern, p.get('term', '')):
                return p
                
    for p in candidates:
        if default_term in p.get('term', ''):
            return p
    return candidates[0]


EN_KO_SYNONYMS = {
    'plus': '플러스',
    'one': '원',
    'max': '맥스',
    'pro': '프로',
    'ai': '에이아이',
    'gold': '골드',
    'classic': '클래식',
    'vip': '브이아이피',
    'gi': '지아이',
    'top': '탑',
    'pick': '픽',
    'h': '에이치',
    's': '에스',
    'w': '더블유',
    'new': '뉴',
    'up': '업',
    'free': '프리',
}

def normalize_text(text: str) -> str:
    if not text:
        return ""
    t = text.lower()
    t = t.replace('(多)', '').replace('多', '').replace('(무)', '').replace('무배당', '')
    for en, ko in EN_KO_SYNONYMS.items():
        t = re.sub(rf'\b{en}\b|{en}', ko, t)
    t = t.replace('ⅲ', '3').replace('ⅱ', '2').replace('ⅰ', '1')
    t = t.replace('iii', '3').replace('ii', '2').replace('i', '1')
    return re.sub(r'[\s\(\)\[\]\{\}\-\_\,\.\:\/\+\#\*\~\!]', '', t)

GUBUN_KEYWORDS = [
    '1/2종', '1,2종', '1·2종', '1종', '2종', '3종',
    '간편가입', '간편심사형', '간편고지형', '간편가입형', '간편',
    '일반가입', '일반심사형', '일반가입형', '일반형', '일반',
    '체증형', '평준형', '체감형',
    '기본형', '기본납입형', '기본보장형', '기본',
    '해약환급금미지급형', '해지환급금미지급형', '해약환급금이없는유형', '미지급형', '미지급',
    '해약환급금일부지급형', '해지환급금일부지급형', '일부지급형',
    '표준형', '상생협력형',
    '라이프밸런스형', '라이프밸런스', '프리미엄보장형',
    '종합설계형', '3대질환보장형', '3대질환',
    '보증형', '미보증형', '계약자적립액보증형', '계약자적립액미보증형',
    '비갱신형', '비갱신', '갱신형', '갱신',
    '300천이상', '250천이상', '200천이상', '150천이상', '100천이상',
    '250달러이상', '200달러이상', '150달러이상', '100달러이상',
    '3천만이상', '2천만이상', '1억이상'
]

GUBUN_SYNONYMS = {
    '비갱신형': ['해약환급금 미지급형', '해지환급금 미지급형', '해약환급금이없는유형', '미지급형', '표준형'],
    '비갱신': ['해약환급금 미지급형', '해지환급금 미지급형', '해약환급금이없는유형', '미지급형', '표준형'],
    '미지급형': ['해약환급금 미지급형', '해지환급금 미지급형'],
    '미지급': ['해약환급금 미지급형', '해지환급금 미지급형'],
    '갱신형': ['갱신형', '갱신'],
    '갱신': ['갱신형'],
    '일반': ['일반가입', '일반심사형', '일반가입형', '일반형'],
    '간편': ['간편가입', '간편심사형', '간편고지형', '간편가입형'],
    '기본': ['기본형', '기본납입형', '기본보장형'],
    '체증': ['체증형', '1형 (5%체증형)', '2형 (10%체증형)']
}

REGULATORY_PATTERNS = [
    r'\(무\)',
    r'무배당',
    r'\(해약환급금\s*미지급형\)',
    r'\(해지환급금\s*미지급형\)',
    r'\(해약환급금\s*일부지급형\)',
    r'\(해지환급금\s*일부지급형\)',
    r'\(해약환급금일부지급형[ⅠⅡⅢ]*\)',
    r'\(해지환급금일부지급형[ⅠⅡⅢ]*\)',
    r'\(해약환급금\s*일부\(50%\)지급형\)',
    r'\(보증비용부과형\)',
    r'\(해지환급금보증형\)',
    r'\(주계약기준\)',
    r'\(주계약\)',
    r'가입금액:.*',
    r'보종코드:.*',
]

def clean_prod_short_name(prod: str) -> str:
    p = prod
    for pat in REGULATORY_PATTERNS:
        p = re.sub(pat, '', p)
    p = re.sub(r'\s+', ' ', p).strip()
    return p if len(p) >= 2 else prod

LIFE_CATALOG: Dict[Tuple[str, str], Dict[str, Any]] = {}
for d in LIFE_PRODUCTS:
    d['company'] = d.get('company', '').replace('\n', '').strip()
    sheet = d.get('sheet', '').strip()
    prod = d.get('product', '').strip()
    key = (sheet, prod)
    if key not in LIFE_CATALOG:
        has_ganpyeon_in_name = any(k in prod for k in ['(간편)', '(간편한)', '간편가입', '간편심사'])
        clean_p = clean_prod_short_name(prod)
        search_keys = set()
        norm_p = normalize_text(prod)
        search_keys.add(norm_p)
        search_keys.add(normalize_text(clean_p))

        # 회사명 접두어 제거 버전
        no_comp = re.sub(r'^(교보|한화|동양|신한|흥국|db|kb|kdb|abl|하나|푸본|im|ibk|라이나|메트|농협|미래)\s*', '', prod, flags=re.IGNORECASE)
        search_keys.add(normalize_text(no_comp))
        search_keys.add(normalize_text(clean_prod_short_name(no_comp)))

        # (간편) 포함 상품인 경우: 간편 제거 및 일반 버전 추가 (일반/간편 동일 환산·시책)
        if has_ganpyeon_in_name:
            no_ganpyeon = re.sub(r'\(간편한?\)|간편한?가입?심사?', '', prod)
            search_keys.add(normalize_text(no_ganpyeon))
            search_keys.add(normalize_text(clean_prod_short_name(no_ganpyeon)))

            no_comp_no_g = re.sub(r'^(교보|한화|동양|신한|흥국|db|kb|kdb|abl|하나|푸본|im|ibk|라이나|메트|농협|미래)\s*', '', no_ganpyeon, flags=re.IGNORECASE)
            search_keys.add(normalize_text(no_comp_no_g))
            search_keys.add(normalize_text(clean_prod_short_name(no_comp_no_g)))

            ilban_ver = re.sub(r'\(간편한?\)|간편한?가입?심사?', '일반', prod)
            search_keys.add(normalize_text(ilban_ver))
            search_keys.add(normalize_text(clean_prod_short_name(ilban_ver)))

        if '3밸런스' in prod:
            search_keys.update(['3밸런스', '3밸런스보장보험', '3밸런스보장보험플러스', '3밸런스플러스', '3밸런스plus'])
        if '밸런스건강' in prod:
            search_keys.update(['밸런스건강', '밸런스건강보험'])
        if '드림종신' in prod:
            search_keys.update(['우리won드림종신', '우리won드림종신3', 'won드림종신', '드림종신', '드림종신3'])
        if '연금' in prod:
            # 연금 상품 전용 현장 약칭 (상품군 통짜 단어인 '연금/연금보험'은 넣지 않는다 —
            # 다른 연금 상품까지 줄줄이 걸려 오매칭이 난다. 상품군 질의는 category pool이 처리한다)
            search_keys.update(['변액연금보험', '연금보험상품'])
        if '영리한' in prod:
            search_keys.update(['영리한', '영리한연금', '영리한변액연금', '영리한변액연금보험'])
        if '행복드림' in prod:
            search_keys.update(['행복드림', '행복드림변액연금', '행복드림변액연금보험', '더행복드림변액연금'])
        if '행복플러스up' in prod.lower():
            search_keys.update(['행복플러스up연금', '행복플러스업연금', 'up연금', '업연금', '더행복플러스up연금',
                                '더행복플러스업연금', '행복플러스up연금보험', '행복플러스업연금보험'])

        search_keys = {normalize_text(k) for k in search_keys if k}
        # v3.9.11: 현장에서 '보험'을 떼고 부르는 표기 대응 (예: '농협 스텝업700NH종신')
        for _k in list(search_keys):
            if _k.endswith('보험') and len(_k) - 2 >= 4:
                search_keys.add(_k[:-2])
        # v3.9.11: '하나로 THE연결된 종신'을 '하나 THE연결된 종신'으로 부르는 현장 표기
        if '연결된' in prod:
            search_keys.update([normalize_text(x) for x in [
                'THE연결된', 'THE연결된종신', '하나THE연결된종신', '하나로THE연결된종신', '연결된종신'
            ]])
        # 'Plus/플러스'를 빼고 부르는 현장 표기 대응 (예: 변액연금 동행 2종 사망보장형)
        for k in list(search_keys):
            for token in ['플러스', 'plus']:
                if token in k:
                    search_keys.add(k.replace(token, ''))
        # 12월 신상품 하나플러스 건강종신(암종신) — 시책지 표기 '암종신'으로도 찾게 한다
        if '하나플러스건강종신' in norm_p:
            search_keys.update([normalize_text(k) for k in [
                '암종신', '하나암종신', '하나플러스건강종신보험', '하나플러스암종신', '플러스건강종신'
            ]])
        # 12월 신상품 교보(간편)가치더함종신 — 현장 표기
        if '가치더함' in prod:
            search_keys.update([normalize_text(k) for k in ['가치더함종신보험', '교보가치더함', '가치더함']])
        if '더블업' in prod:
            search_keys.update([normalize_text(k) for k in [
                '더블업', '더블업암', '더블업암치료', '더블업암치료보장', '더블업암치료보장간편포함', '더블업보장',
                '더블암', '더블암치료', '더블암보장', '더블암치료보장', '더블암암치료보장', '더블암암치료',
                '디비더블암', '디비더블업', 'db더블암', 'db더블업',
                '백년친구더블업', '백년친구더블업암치료보장', '백년친구더블암', '백년친구더블암보장'
            ]])

        LIFE_CATALOG[key] = {
            'sheet': sheet,
            'company': d.get('company', '').strip(),
            'full_product': prod,
            'norm_name': norm_p,
            'clean_norm': normalize_text(clean_p),
            'search_keys': {k for k in search_keys if k},
            'has_ganpyeon_merged': has_ganpyeon_in_name,
            'gubuns': [],
            'terms': [],
            'items': []
        }
    g = d.get('gubun', '').strip()
    t = d.get('term', '').strip()
    # 납기형 표기(10년납, 20년납 이상)나 일반,간편 병합 표기는 별도 선택지 질문에서 제외
    # (v3.9.11: 숫자로 시작해도 납기와 같지 않은 구분은 살린다 — 푸본현대 정기보험 스마트픽 가입기간 10년·31년이상)
    if g:
        if g not in ['-', '일반,간편', '일반심사 간편심사']:
            if g not in LIFE_CATALOG[key]['gubuns']:
                LIFE_CATALOG[key]['gubuns'].append(g)
    if t and t not in LIFE_CATALOG[key]['terms']:
        LIFE_CATALOG[key]['terms'].append(t)
    LIFE_CATALOG[key]['items'].append(d)


# v3.9.11: 구분 칸이 납기를 그대로 옮겨 적은 것(=납기와 같은 값)은 구분 선택지에서 뺀다.
for _key, _grp in LIFE_CATALOG.items():
    _term_norms = {normalize_text(x) for x in _grp['terms'] if x}
    _grp['gubuns'] = [g for g in _grp['gubuns'] if normalize_text(g) not in _term_norms]

# v3.9.11: 'Plus/플러스'를 떼어 낸 검색키가 다른 상품의 이름과 똑같아지면 그 키를 지운다.
# (신한모아더드림Plus종신의 '신한모아더드림종신' 키가 진짜 신한모아더드림종신을 가로챘다)
_comp_names = {}
for _key, _grp in LIFE_CATALOG.items():
    _c = _grp['company'].replace('\n', '').strip()
    _comp_names.setdefault(_c, set()).update({_grp['norm_name'], _grp['clean_norm']})
for _key, _grp in LIFE_CATALOG.items():
    _c = _grp['company'].replace('\n', '').strip()
    _others = _comp_names.get(_c, set()) - {_grp['norm_name'], _grp['clean_norm']}
    if _others:
        _grp['search_keys'] = {k for k in _grp['search_keys'] if k not in _others}


def extract_gubun_from_query(query: str) -> Optional[str]:
    q_norm = normalize_text(query)
    for g in sorted(GUBUN_KEYWORDS, key=len, reverse=True):
        if normalize_text(g) in q_norm:
            return g
    return None


# ==========================================
# 상품군(카테고리) 판정 — 연금/종신/건강/암/치매간병/어린이 (v3.8.13)
# ==========================================
# 현장에서는 상품명 대신 '연금보험', '종신보험', '변액연금'처럼 상품군만 말하는 경우가 많다.
# 이때 같은 회사의 다른 상품군(예: 연금 질의 → 종신 상품)으로 새는 것을 막기 위해
# 질의에서 상품군을 먼저 판정하고 그 상품군 안에서만 매칭한다.
CATEGORY_KEYWORDS = {
    '연금': ['연금보험', '연금저축', '변액연금', '연금'],
    '종신': ['종신보험', '종신'],
    '정기': ['정기보험'],
    '치매간병': ['치매보험', '치매간병', '간병보험', '치매', '간병'],
    '어린이': ['어린이보험', '어린이', '쑥쑥'],
    '암': ['암보험', '암'],
    '건강': ['건강보험', '건강'],
}

# '연금보험'처럼 상품군 단어에 붙은 '보험'은 상품명에 없을 수 있으므로 매칭 전에 떼어 낸다.# 상품군만 달랑 입력된 질의(예: 'KDB 연금', '신한 종신')로 볼 단어들
CATEGORY_BARE_WORDS = {
    '연금': ['연금', '연금보험', '변액연금'],
    '종신': ['종신', '종신보험'],
    '정기': ['정기보험'],
    '치매간병': ['치매', '치매보험', '간병', '간병보험', '치매간병'],
    '어린이': ['어린이', '어린이보험'],
    '암': ['암', '암보험'],
    '건강': ['건강', '건강보험'],
}

CATEGORY_SUFFIX_STRIP = [
    ('연금보험', '연금'), ('종신보험', '종신'), ('정기보험', '정기'),
    ('치매보험', '치매'), ('간병보험', '간병'), ('어린이보험', '어린이'), ('암보험', '암'), ('건강보험', '건강'),
]


def strip_company_tokens(text: str, company: str = "") -> str:
    """상품군 판정 전에 회사명을 지운다 (IBK연금·KDB생명 같은 회사명 속 단어 오인 방지)."""
    t = text or ""
    tokens = set()
    if company:
        info = ALL_COMPANIES.get(company) or {}
        tokens.add(company)
        for a in info.get('aliases', []):
            tokens.add(a)
    for tok in sorted([x for x in tokens if x], key=len, reverse=True):
        t = re.sub(re.escape(tok), ' ', t, flags=re.IGNORECASE)
    t = re.sub(r'\b(kdb|kb|db|abl|im|ibk)\b', ' ', t, flags=re.IGNORECASE)
    return t


def detect_product_category(utterance: str, company: str = "") -> str:
    """발화에 담긴 상품군 키워드 하나를 돌려준다 (없으면 '')."""
    u = strip_company_tokens(utterance, company)
    for cat, keys in CATEGORY_KEYWORDS.items():
        for k in keys:
            if k in u:
                return cat
    return ""


def product_category_of(product_name: str) -> str:
    n = (product_name or '').replace(' ', '')
    if '연금' in n:
        return '연금'
    if '종신' in n:
        return '종신'
    if '정기' in n or '경영인' in n:
        return '정기'
    if '치매' in n or '간병' in n:
        return '치매간병'
    if '어린이' in n or '쑥쑥' in n:
        return '어린이'
    if '암' in n:
        return '암'
    if '건강' in n:
        return '건강'
    return ''


def matches_category(product_name: str, cat: str) -> bool:
    """상품명에 해당 상품군 단어가 들어 있는지 (종신이면서 '건강'이 들어간 상품도 건강 질의에 포함)."""
    if not cat:
        return True
    n = (product_name or '').replace(' ', '')
    tokens = {
        '연금': ['연금'],
        '종신': ['종신'],
        '정기': ['정기', '경영인'],
        '치매간병': ['치매', '간병'],
        '어린이': ['어린이', '쑥쑥'],
        '암': ['암'],
        '건강': ['건강'],
    }.get(cat)
    if not tokens:
        return True
    return any(t in n for t in tokens)


def merge_identical_candidates(cands: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
    """납기·구분·S환산이 완전히 같은 상품군은 하나로 합쳐 보여 준다.

    조견표에서 같은 칸에 병기된 상품(예: KDB 연금보험 3종)은 환산율이 동일하므로
    현장에서 '연금보험'이라고만 물어도 상품 선택 없이 바로 계산되게 한다.
    """
    if len(cands) <= 1:
        return cands

    def sig(p):
        return tuple(sorted((it.get('term', ''), it.get('gubun', ''), round(float(it.get('s_factor') or 0), 4))
                            for it in p.get('items', [])))

    if len({sig(p) for p in cands}) != 1:
        return cands
    base = dict(cands[0])
    base['items'] = list(cands[0]['items'])
    short_names = []
    for p in cands:
        nm = clean_prod_short_name(p['full_product'])
        nm = nm.replace('변액연금', '').replace('더!', '').replace(' ', '')
        short_names.append(nm or p['full_product'][:8])
    cat = product_category_of(cands[0]['full_product'])
    label = f"{cat}{len(cands)}종" if cat else "병기상품"
    base['full_product'] = f"{label} (" + "·".join(short_names) + ")"
    base['merged_group'] = [p['full_product'] for p in cands]
    base['search_keys'] = set().union(*[set(p.get('search_keys') or []) for p in cands])
    base['terms'] = list(cands[0].get('terms', []))
    base['gubuns'] = list(cands[0].get('gubuns', []))
    return [base]


COMPANY_PRIORITY_PRODUCTS = {
    "DB": [
        "더블업",
        "뉴-알행플종신 (해지환급금일부지급형) (기본형)",
        "뉴-알행플종신 (해지환급금일부지급형) (체증형)",
        "알차고 행복한 리턴 종신",
        "10년더드림플러스유니버셜종신",
        "뉴-올케어 암종신",
        "경영인 정기"
    ],
    "동양": ["쑥쑥어린이", "치매간병", "우리WON하는보장", "건강플러스종신", "알뜰플러스종신", "안심상속"],
    "흥국": ["다(多)사랑", "트리플더블업", "리턴100", "플렉스", "치매담은시니어", "치매담은Plus"],
    "한화": ["건강더한종신", "제로백H종신", "H 종신", "밸류플러스보장보험", "하나로", "경영인H정기"],
    "신한": ["통합건강", "세븐Plus골드", "세븐PlusⅡ", "모아더드림종신", "모아더드림Plus", "위너스"],
    "라이나": ["새로담는", "건강해지는", "THE채우는 335", "착한 간편고지 건강", "초간편종신", "THE채우는 종신"],
    "KB": ["약속플러스", "7년의약속", "리턴종신", "경영인 정기보험Ⅲ", "트리플 레벨업", "넥스트레벨업"],
    "교보": ["평생건강보험", "3밸런스", "K-실속종신", "모두지킴종신", "다시채움", "밸런스건강"],
    "미래": ["M-케어", "헬스케어", "변액", "헤리티지"],
    "ABL": ["THE건강한", "THE나은", "종신"],
    "KDB": ["버팀목", "원더풀", "케어"],
    "농협": ["투스텝", "스마트", "마이픽"],
    "IM": ["당당한", "iM", "더블"],
    "IBK": ["연금", "종신"],
    "푸본현대": ["MAX원픽", "마이픽", "표준"],
    "하나": ["하나로", "건강", "원큐"]
}

def sort_major_products_first(comp_clean: str, sheet_prods: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
    p_keys = COMPANY_PRIORITY_PRODUCTS.get(comp_clean, [])
    if not p_keys:
        for k, v in COMPANY_PRIORITY_PRODUCTS.items():
            if k.lower() in comp_clean.lower() or comp_clean.lower() in k.lower():
                p_keys = v
                break
    if not p_keys:
        return sheet_prods

    def get_sort_index(p):
        full = p['full_product']
        for idx, pk in enumerate(p_keys):
            if pk in full or any(pk in k for k in p.get('search_keys', set())):
                return idx
        return 1000

    return sorted(sheet_prods, key=get_sort_index)

def _sheet_matches_company(sheet: str, comp_clean: str, company: str) -> bool:
    """조견표 시트와 회사명 매칭 — 짧은 코드('DB' vs 'KDB')가 서로 섞이지 않도록 한다 (v3.8.13).

    기존에는 'db' in 'kdb'가 참이라 KDB 질의에 DB 생보 상품이 함께 후보로 올라왔다.
    """
    s = (sheet or '').strip().lower()
    c = (comp_clean or '').strip().lower()
    com = (company or '').strip().lower()
    if not s or not c:
        return False
    if s == c:
        return True
    # 짧은 코드('DB' vs 'KDB')가 서로 섞이지 않도록 '접두' 관계만 인정한다
    if len(s) >= 2 and c.startswith(s):
        return True
    if len(c) >= 2 and s.startswith(c):
        return True
    return False


def find_candidate_products(company: str, utterance: str) -> List[Dict[str, Any]]:
    """상품 후보 검색 — 상품군(연금/종신 등)이 지정된 질의는 같은 환산율끼리 하나로 합쳐 바로 계산되게 한다 (v3.8.13)."""
    cands = _find_candidate_products_core(company, utterance)
    query_category = detect_product_category(utterance, company)
    if query_category and len(cands) > 1:
        cands = merge_identical_candidates(cands)
    return cands


def _find_candidate_products_core(company: str, utterance: str) -> List[Dict[str, Any]]:
    comp_clean = company.replace('생명', '').replace('라이프', '').replace('화재', '').replace('손보', '').replace('연금', '').strip().lower()
    if comp_clean in ['kb', '케이비']: comp_clean = 'KB'
    elif comp_clean in ['디비', 'db']: comp_clean = 'DB'
    elif comp_clean in ['아이엠', 'im']: comp_clean = 'IM'
    elif comp_clean in ['미래', '미래에셋']: comp_clean = '미래'
    elif comp_clean in ['ibk', '기업']: comp_clean = 'IBK'

    sheet_prods = [
        p for (s, _), p in LIFE_CATALOG.items()
        if _sheet_matches_company(s, comp_clean, p.get('company', ''))
    ]
    if not sheet_prods:
        return []

    # [상품군 가드] '연금', '종신', '건강'처럼 상품군만 지정된 질의는 그 상품군 안에서만 매칭한다.
    # (연금 질의가 종신 상품으로 새는 것을 막는 1차 관문)
    query_category = detect_product_category(utterance, company)
    category_pool = None
    if query_category:
        cat_pool = [p for p in sheet_prods if matches_category(p['full_product'], query_category)]
        if cat_pool:
            sheet_prods = cat_pool
            category_pool = cat_pool

    # 1. 원본 쿼리 정제 (회사명, 상품군 접미 '보험', 납기, 금액, 계산어만 제거)
    cleaned_raw = utterance
    comp_tokens = {comp_clean, '생명', '라이프', '화재', '손보'}
    # '미래에셋생명'처럼 긴 회사명을 먼지 지우고 짧은 별칭을 지우면 '에셋' 같은 조각이 남는다
    info_aliases = (ALL_COMPANIES.get(company) or {}).get('aliases', [])
    comp_tokens.add(company)
    for a in info_aliases:
        if len(a) > len(comp_clean):
            comp_tokens.add(a)
    for comp_token in sorted([t for t in comp_tokens if t], key=len, reverse=True):
        cleaned_raw = re.sub(re.escape(comp_token), ' ', cleaned_raw, flags=re.IGNORECASE)
    for full_word, core_word in CATEGORY_SUFFIX_STRIP:
        cleaned_raw = cleaned_raw.replace(full_word, core_word)
    cleaned_raw = re.sub(r'(\d+)\s*년\s*납?\s*(?:이상|미만|이하|만기)?|전기납', ' ', cleaned_raw)
    cleaned_raw = re.sub(r'(\d+[\d,]*)\s*(?:만원|만|원)', ' ', cleaned_raw)
    cleaned_raw = re.sub(r'계산|시책|얼마|수수료|알려줘|비교|안내|문의|설계|상품', ' ', cleaned_raw)
    double_aliases = [
        '더블암', '더블암보장', '더블암치료보장', '더블암치료', '더블암암치료보장', '더블암암치료',
        '더블업', '더블업암', '더블업보장', '더블업암치료', '더블업암치료보장', '디비더블암', 'db더블암'
    ]
    if any(k in utterance for k in double_aliases):
        double_matches = [p for p in sheet_prods if '더블업' in p['full_product'] or any(k in p.get('search_keys', set()) for k in double_aliases)]
        if double_matches:
            return double_matches[:1]
    cleaned_raw = re.sub(r'\b\d{5,}\b', ' ', cleaned_raw)  # 금액 성격의 5자리 이상 숫자만 제거

    q_norm_raw = normalize_text(cleaned_raw)

    # [상품군만 지정된 질의] '연금', '연금보험', '종신'처럼 상품군만 말하면 그 상품군 전체로 바로 간다
    # (같은 환산율 병기 상품은 wrapper에서 합쳐져 상품 선택 없이 계산된다 — v3.8.13)
    if category_pool:
        cat_words = {normalize_text(w) for w in CATEGORY_BARE_WORDS.get(query_category, [])}
        if q_norm_raw in cat_words or re.search(r'(연금|종신|건강|암|치매|간병)\s*\d+\s*종', utterance):
            return sort_major_products_first(comp_clean, sheet_prods)

    # [0단계 우선 검증] 원본 정제 텍스트 그대로 정확히 일치하는 단일 상품이 있으면 즉시 반환 (루프 방지)
    if q_norm_raw:
        exact_raw = [p for p in sheet_prods if p['norm_name'] == q_norm_raw or q_norm_raw in p.get('search_keys', set())]
        if len(exact_raw) == 1:
            # v3.9.11: 상품군 접미('종합건강보험'→'종합건강')를 떼기 전 원문에 더 긴 이름이 통째로 들어 있으면
            # 그 상품을 우선한다 (ABL '우리WON건강N더보장 종합건강보험' 갱신형이 다른 상품으로 새지 않게)
            _raw_n = normalize_text(utterance)
            _base_len = len(exact_raw[0]['norm_name'])
            _longer = [p for p in sheet_prods
                       if p is not exact_raw[0] and p['norm_name'] and len(p['norm_name']) > _base_len
                       and (p['norm_name'] in _raw_n or any(k in _raw_n for k in p.get('search_keys', set()) if len(k) > _base_len))]
            if not _longer:
                return exact_raw

    # 2. 구분(종: 일반/간편/기본/체증형/비갱신/갱신/미지급 등) 키워드 분리
    detected_gubun = extract_gubun_from_query(utterance)
    q_norm = q_norm_raw
    if detected_gubun:
        d_norm = normalize_text(detected_gubun)
        if d_norm and d_norm in q_norm:
            q_norm = q_norm.replace(d_norm, '')
        if detected_gubun in ['비갱신형', '비갱신']:
            for syn in ['비갱신형', '비갱신', '해약환급금미지급형', '해지환급금미지급형', '해약환급금이없는유형', '미지급형', '미지급']:
                q_norm = q_norm.replace(syn, '')
        elif detected_gubun in ['갱신형', '갱신']:
            q_norm = q_norm.replace('갱신형', '').replace('갱신', '')

    if not q_norm:
        sorted_prods = sort_major_products_first(comp_clean, sheet_prods)
        return sorted_prods[:6]

    # [3단계] 원본 발화(공백·특수문자만 제거) 내에 상품명 전체가 포함되어 있는 경우 (최우선 부분문자열 일치)
    raw_norm = normalize_text(utterance)
    # 회사명 제거한 순수 상품명 검색
    #   v3.9.11: 상품명 길이가 아니라 '실제로 걸린 키의 길이'로 우선순위를 정한다.
    #   (신한모아더드림Plus종신의 '모아더드림종신' 키가 진짜 신한모아더드림종신 질의를 가로채지 않게)
    _contained = []
    for p in sheet_prods:
        if len(p['clean_norm']) < 3:
            continue
        hit_len = 0
        for _k in [p['norm_name'], p.get('clean_norm', '')] + list(p.get('search_keys', set())):
            if _k and len(_k) >= 3 and _k in raw_norm:
                hit_len = max(hit_len, len(_k))
        if hit_len:
            _contained.append((hit_len, p))
    contained_in_raw = [p for _, p in _contained]
    if len(contained_in_raw) == 1:
        return contained_in_raw
    elif len(contained_in_raw) > 1:
        max_l = max(hit for hit, _ in _contained)
        longest = [p for hit, p in _contained if hit == max_l]
        if len(longest) == 1:
            return longest
        if detected_gubun:
            d_norm = normalize_text(detected_gubun)
            g_filter = [c for c in longest if d_norm in c['norm_name'] or any(d_norm in normalize_text(g) for g in c.get('gubuns', []))]
            if len(g_filter) == 1:
                return g_filter
        return longest[:6]

    # [4단계] 구분 제거 후 정규화 텍스트 완전 일치 (원본 norm 또는 clean_norm 또는 search_keys)
    exact_matches = [p for p in sheet_prods if p['norm_name'] == q_norm or p.get('clean_norm') == q_norm or q_norm in p.get('search_keys', set())]
    if len(exact_matches) == 1:
        return exact_matches
    elif len(exact_matches) > 1:
        if detected_gubun:
            d_norm = normalize_text(detected_gubun)
            g_filter = [c for c in exact_matches if d_norm in c['norm_name'] or any(d_norm in normalize_text(g) for g in c.get('gubuns', [])) or (c.get('has_ganpyeon_merged') and d_norm in ['일반', '간편'])]
            if len(g_filter) == 1:
                return g_filter
            elif len(g_filter) > 1:
                return g_filter
        return exact_matches

    # [5단계] 쿼리가 상품명을 포함하는 경우
    contains_matches = [p for p in sheet_prods if (p['norm_name'] in q_norm and len(p['norm_name']) >= 2) or any(k in q_norm and len(k) >= 2 for k in p.get('search_keys', set()))]
    if len(contains_matches) == 1:
        return contains_matches
    elif len(contains_matches) > 1:
        max_len = max(len(p['norm_name']) for p in contains_matches)
        longest = [p for p in contains_matches if len(p['norm_name']) == max_len]
        if len(longest) == 1:
            return longest
        if detected_gubun:
            d_norm = normalize_text(detected_gubun)
            g_filter = [c for c in longest if d_norm in c['norm_name'] or any(d_norm in normalize_text(g) for g in c.get('gubuns', [])) or (c.get('has_ganpyeon_merged') and d_norm in ['일반', '간편'])]
            if len(g_filter) == 1:
                return g_filter
        return longest[:6]

    # [6단계] 상품명이 쿼리를 포함하는 경우 (사용자가 단축 상품명 입력)
    sub_matches = [p for p in sheet_prods if (q_norm in p['norm_name'] and len(q_norm) >= 2) or any(q_norm in k and len(q_norm) >= 2 for k in p.get('search_keys', set()))]
    if len(sub_matches) == 1:
        return sub_matches
    elif len(sub_matches) > 1:
        if detected_gubun:
            d_norm = normalize_text(detected_gubun)
            g_filter = [c for c in sub_matches if d_norm in c['norm_name'] or any(d_norm in normalize_text(g) for g in c.get('gubuns', [])) or (c.get('has_ganpyeon_merged') and d_norm in ['일반', '간편'])]
            if len(g_filter) == 1:
                return g_filter
            elif len(g_filter) > 1:
                return g_filter[:6]
        return sub_matches[:6]

    # [7단계] 숫자 버전 패턴 매칭 (3.10.5, 5.10.5 등 특수 버전코드만)
    q_vers = [v for v in re.findall(r'\d+n\d+|\d+', q_norm) if len(v) >= 3 and v not in ['100', '10', '15', '20', '30']]
    if q_vers:
        num_matches = []
        for p in sheet_prods:
            p_vers = [v for v in re.findall(r'\d+n\d+|\d+', p['norm_name']) if len(v) >= 3 and v not in ['100', '10', '15', '20', '30']]
            if any(v in p_vers for v in q_vers):
                num_matches.append(p)
        if len(num_matches) == 1:
            return num_matches
        elif len(num_matches) > 1:
            if detected_gubun:
                d_norm = normalize_text(detected_gubun)
                g_filter = [c for c in num_matches if d_norm in c['norm_name'] or any(d_norm in normalize_text(g) for g in c.get('gubuns', []))]
                if len(g_filter) == 1:
                    return g_filter
            return num_matches[:6]

    # [8단계] 2-gram 유사도 매칭 (최후의 수단)
    fuzzy_matches = []
    for p in sheet_prods:
        pn = p['norm_name']
        matches = sum(1 for i in range(len(q_norm)-1) if q_norm[i:i+2] in pn)
        if matches >= 2:
            fuzzy_matches.append((matches, p))
    if fuzzy_matches:
        fuzzy_matches.sort(key=lambda x: x[0], reverse=True)
        top_score = fuzzy_matches[0][0]
        top_fuzzies = [p for s, p in fuzzy_matches if s == top_score]
        if len(top_fuzzies) == 1:
            return top_fuzzies
        return top_fuzzies[:6]

    return []

def filter_candidates_by_leading_company(candidates: List[Dict[str, Any]], utterance: str) -> List[Dict[str, Any]]:
    """발화 선두의 회사명이 후보 회사를 가리면 그 회사 후보만 남긴다 (v3.8.9).

    상품 선택 버튼이 'KB …', '농협 …'처럼 회사명으로 시작하는데 그 이름이 회사 별칭에 없을 때
    같은 상품 목록이 계속 되돌아오는 무한루프를 막는다.
    """
    if len(candidates) <= 1:
        return candidates
    u_norm = normalize_text(utterance)
    if not u_norm:
        return candidates
    best = None  # (company, matched_token_len)
    for c in candidates:
        comp = (c.get('company') or '').strip()
        if not comp:
            continue
        tokens = {comp, re.sub(r'(생명|라이프|손해보험|손보|화재|연금)$', '', comp).strip()}
        for tok in tokens:
            t_norm = normalize_text(tok)
            if len(t_norm) >= 2 and u_norm.startswith(t_norm):
                if best is None or len(t_norm) > best[1]:
                    best = (comp, len(t_norm))
    if not best:
        return candidates
    filtered = [c for c in candidates if (c.get('company') or '').strip() == best[0]]
    return filtered if filtered else candidates


def match_gubun_in_text(prod_group: Optional[Dict[str, Any]], utterance: str) -> Optional[str]:
    if not prod_group:
        return ""
    gubuns = prod_group.get('gubuns', [])
    if not gubuns:
        # 조견표에 구분 열이 없어도 시책지가 일반형/간편심사형을 나누는 상품이 있다 (v3.8.13 KDB 서포트100건강종신)
        if '간편' in utterance:
            return '간편'
        return ""
    if len(gubuns) == 1:
        return gubuns[0]

    u_norm = normalize_text(utterance)
    # 1. 직접 포함 검사 — 긴 구분부터 본다 ('미보증형'이 '보증형'으로 새지 않게, v3.9.11)
    #    '10년'·'31년이상'처럼 납기와 모양이 같은 구분(푸본현대 정기보험 스마트픽 가입기간)은
    #    발화에서 납기 토큰('10년납')을 걷어낸 뒤 본다.
    u_wo_term_norm = normalize_text(re.sub(r'\d+\s*년\s*납', ' ', utterance))
    gubuns_ordered = sorted(gubuns, key=lambda g: len(normalize_text(g)), reverse=True)
    for g in gubuns_ordered:
        g_norm = normalize_text(g)
        if not g_norm:
            continue
        if g_norm in u_norm:
            if re.match(r'^\d+년', g_norm) and g_norm not in u_wo_term_norm:
                continue  # 납기('10년납')에 붙은 숫자를 가입기간 구분으로 오인하지 않는다
            return g

    detected = extract_gubun_from_query(utterance)
    if detected:
        d_norm = normalize_text(detected)
        for g in gubuns:
            if d_norm in normalize_text(g) or normalize_text(g) in d_norm:
                return g
        syns = GUBUN_SYNONYMS.get(detected, [])
        for syn in syns:
            s_norm = normalize_text(syn)
            for g in gubuns:
                if s_norm in normalize_text(g) or normalize_text(g) in s_norm:
                    return g

    # 1/2종 및 3종 전용 매핑
    if '1/2종' in gubuns:
        if any(k in utterance for k in ['1/2종', '1,2종', '1·2종', '1/2', '1종', '2종']):
            return '1/2종'
    if '3종' in gubuns:
        if '3종' in utterance:
            return '3종'

    # 비갱신 vs 갱신형 전용 매핑
    if any(k in u_norm for k in ['비갱신', '미지급', '무해지']):
        for g in gubuns:
            if any(k in normalize_text(g) for k in ['미지급', '표준형', '비갱신']):
                return g
    if any(k in u_norm for k in ['갱신', '갱신형']):
        for g in gubuns:
            if '갱신' in normalize_text(g):
                return g

    return None

def parse_term_to_years(t_str: str) -> Optional[int]:
    m = re.search(r'(\d+)\s*년', t_str)
    return int(m.group(1)) if m else None

def term_in_text(term: str, text: str) -> bool:
    """납기 문자열이 발화에 포함되는지 — 숫자 꼬리 오인식을 막는다 (v3.9.11).

    '15년납' 안의 '5년납', '15년납 이상' 안의 '5년납 이상'처럼
    더 긴 숫자의 일부로 걸리는 것을 포함으로 치지 않는다.
    """
    t = (term or '').replace(' ', '')
    if not t or t == '-':
        return False
    plain = (text or '').replace(' ', '')
    start = 0
    while True:
        i = plain.find(t, start)
        if i < 0:
            return False
        if i == 0 or not plain[i - 1].isdigit():
            return True
        start = i + 1

def _terms_longest_first(terms: List[str]) -> List[str]:
    return sorted([t for t in terms if t], key=lambda t: len(t.replace(' ', '')), reverse=True)

def terms_for_gubun(prod_group: Optional[Dict[str, Any]], gubun: str = "") -> List[str]:
    """선택된 구분('종')에 조견표에 실제로 존재하는 납기만 돌려준다 (v3.9.11).

    예: 푸본현대 MAX 경영인정기 탑픽Ⅱ 간편가입은 조견표 납기 칸이 '-' 하나뿐인데
    일반가입의 55세미만/55세이상까지 선택지로 내밀면 없는 납기를 고르게 된다.
    """
    if not prod_group:
        return []
    items = prod_group.get('items', [])
    all_terms = prod_group.get('terms', [])
    if not gubun:
        return all_terms
    g_norm = normalize_text(gubun)
    matched = []
    for it in items:
        ig = it.get('gubun', '') or ''
        ig_norm = normalize_text(ig)
        if not ig_norm:
            continue
        if ig_norm == g_norm or ig_norm in g_norm or g_norm in ig_norm:
            t = it.get('term', '')
            if t and t not in matched:
                matched.append(t)
    if matched:
        return matched
    return all_terms

def resolve_term_against_valid_terms(user_term_str: str, valid_terms: List[str]) -> Optional[str]:
    if not valid_terms:
        return user_term_str

    u_clean = user_term_str.replace(' ', '')

    # 1. 완전 텍스트 일치 → 접두 일치(짧은 납기 우선) → 포함 일치(긴 납기 우선)
    #    '15년납'을 '5년납'으로, '10년'을 '10년미만'으로 떨어뜨리지 않는다 (v3.9.11)
    for t in valid_terms:
        if t.replace(' ', '') == u_clean:
            return t
    if u_clean:
        for t in sorted(valid_terms, key=lambda x: len(x.replace(' ', ''))):
            t_clean = t.replace(' ', '')
            if not t_clean:
                continue
            if t_clean.startswith(u_clean):
                rest = t_clean[len(u_clean):]
                if not rest or not rest[0].isdigit():
                    if ('미만' in t or '이하' in t) and not ('미만' in user_term_str or '이하' in user_term_str):
                        continue
                    return t
    for t in _terms_longest_first(valid_terms):
        if term_in_text(t, u_clean):
            # 사용자가 '10년'처럼 명시했는데 '10년미만', '10년이하'에 오매칭되는 것 방지
            if ('미만' in t or '이하' in t) and not ('미만' in user_term_str or '이하' in user_term_str):
                continue
            return t

    # 2. 숫자(년수) 기반 정밀 매칭
    req_y = parse_term_to_years(user_term_str)
    if req_y is None:
        for t in valid_terms:
            if '전기' in user_term_str and '전기' in t:
                return t
        return None

    # 2-A: 단일 연도 완전 일치 우선 (범위/이상/미만 제외한 순수 연도)
    for t in valid_terms:
        if not any(k in t for k in ['~', '–', '-', '이상', '미만', '이하', '↑', '만기', '세', '/']):
            y = parse_term_to_years(t)
            if y == req_y:
                return t

    # 2-B: 구간/범위 매칭 (예: 5~6년, 7~9년, 10~14년, 10-14년, 15-19년)
    for t in valid_terms:
        m_range = re.search(r'(\d+)\s*[\~–\-]\s*(\d+)\s*년', t)
        if m_range:
            start_y, end_y = int(m_range.group(1)), int(m_range.group(2))
            if start_y <= req_y <= end_y:
                return t

    # 2-C: N년이상 매칭 (예: 10년이상, 15년이상, 20년이상)
    ge_candidates = []
    for t in valid_terms:
        if any(k in t for k in ['이상', '↑']):
            y = parse_term_to_years(t)
            if y is not None and req_y >= y:
                ge_candidates.append((y, t))
    if ge_candidates:
        ge_candidates.sort(key=lambda x: x[0], reverse=True)
        return ge_candidates[0][1]

    # 2-D: N년미만 / 이하 매칭 (예: 10년미만, 9년납이하)
    le_candidates = []
    for t in valid_terms:
        if '미만' in t:
            y = parse_term_to_years(t)
            if y is not None and req_y < y:
                le_candidates.append((y, t))
        elif '이하' in t:
            y = parse_term_to_years(t)
            if y is not None and req_y <= y:
                le_candidates.append((y, t))
    if le_candidates:
        le_candidates.sort(key=lambda x: x[0])
        return le_candidates[0][1]

    # 2-E: 슬래시/쉼표 복합 매칭 (예: 10,11년납, 10년/12년, 15년/20년납)
    for t in valid_terms:
        nums = [int(n) for n in re.findall(r'\d+', t)]
        if req_y in nums:
            return t

    return None

def extract_requested_term_from_utterance(utterance: str, prod_group: Optional[Dict[str, Any]] = None) -> Optional[str]:
    u = utterance
    if prod_group:
        p_clean = clean_prod_short_name(prod_group.get('full_product', ''))
        u = u.replace(p_clean, ' ')
        for k in prod_group.get('search_keys', set()):
            if len(k) >= 3:
                u = u.replace(k, ' ')

    m = re.search(r'(\d+)\s*년\s*(?:납\s*)?(?:이상|미만|이하|만기)?|전기납|(\d+)\s*세\s*납', u)
    if m:
        return m.group(0).replace(" ", "")
    return None

def match_term_in_text(prod_group: Optional[Dict[str, Any]], utterance: str, gubun: str = "") -> Tuple[Optional[str], Optional[str]]:
    """
    반환: (matched_term, invalid_requested_term)
    - matched_term: 유효한 조견표 납기 (계산 가능)
    - invalid_requested_term: 사용자가 명시했으나 조견표에 존재하지 않는 납기 (예: 7년납 없음)
    - 둘 다 None: 사용자가 납기를 입력하지 않음
    """
    if not prod_group:
        return None, None
    valid_terms = terms_for_gubun(prod_group, gubun) or prod_group.get('terms', [])
    if not valid_terms:
        return "20년납", None
    # 조견표 납기 칸이 '-' 하나뿐인 상품(푸본현대 MAX 경영인정기 탑픽Ⅱ 간편가입 등)은 묻지 않고 계산
    if [t for t in valid_terms if t and t != '-'] == []:
        return '-', None

    u_clean = utterance.replace(" ", "")

    # 1. 발화 내에 유효 납기가 직접 포함되어 있는지 검사
    #    긴 납기부터 보므로 '15년납'을 '5년납'으로 집지 않는다 (v3.9.11)
    for t in _terms_longest_first(valid_terms):
        if t and t != '-' and term_in_text(t, u_clean):
            # 단, '10년'이 '10년미만'에 부분일치되는 오인식 방지
            if ('미만' in t or '이하' in t) and not ('미만' in utterance or '이하' in utterance):
                continue
            return t, None

    # 1-B. 괄호 수식어를 뗀 핵심 표기도 인정 (예: '1형 (5%체증형)' → '1형')
    #      납기 버튼이 짧게 표기돼도 같은 조견표 납기로 되돌아오게 한다 (경영인 정기 무한루프 방지)
    core_hits = []
    for t in _terms_longest_first(valid_terms):
        if not t or t == '-':
            continue
        core = re.sub(r'\(.*?\)', '', t).replace(" ", "").strip()
        if len(core) >= 2 and term_in_text(core, u_clean):
            if ('미만' in t or '이하' in t) and not ('미만' in utterance or '이하' in utterance):
                continue
            core_hits.append(t)
    if len(core_hits) == 1:
        return core_hits[0], None

    # 2. 사용자가 발화한 납기 문자열 추출
    req_term = extract_requested_term_from_utterance(utterance, prod_group)

    if req_term:
        resolved = resolve_term_against_valid_terms(req_term, valid_terms)
        if resolved:
            return resolved, None
        else:
            return None, req_term

    # 3. 사용자가 납기를 명시하지 않은 경우
    if len(valid_terms) == 1:
        return valid_terms[0], None
    if valid_terms == ['-'] or valid_terms == ['']:
        return '-', None

    return None, None

def match_master_item(prod_group: Dict[str, Any], term: str, gubun: str) -> Dict[str, Any]:
    items = prod_group.get('items', [])
    if not items:
        return {'s_factor': 1000.0, 'adj_coef': 1.0, 'raw_factor': 1000.0}
    if gubun:
        matched = [it for it in items if it['term'] == term and it['gubun'] == gubun]
        if matched: return matched[0]
        matched = [it for it in items if it['term'] == term and (gubun in it['gubun'] or it['gubun'] in gubun)]
        if matched: return matched[0]

    # 납기 완전 일치 우선 — '10년'이 '10년미만' 행을 집지 않게 한다 (v3.9.11)
    matched = [it for it in items if it['term'] == term]
    if matched: return matched[0]
    for it in items:
        if term and term != '-' and term_in_text(term, it['term']):
            return it
    return items[0]

def search_life_product(company: str, query: str, term: str = "") -> Optional[Dict[str, Any]]:
    candidates = find_candidate_products(company, query)
    if not candidates:
        return None
    prod_group = candidates[0]
    gubun = match_gubun_in_text(prod_group, query)
    item = match_master_item(prod_group, term or (prod_group['terms'][0] if prod_group['terms'] else "10년납"), gubun or "")
    return item

# ==========================================
# 11-A. 12월 기준 전환 (v3.9.1, 정우 님 지시 2026-11-30)
#   "알행플종신은 10년납만 시상이 있는거야. 10년납만 적용하도록 해.
#    지금부터 12월기준으로 챗봇 전부 반영해줘"
#   → 12월 시책지가 올라온 회사만 12월 요율로 계산하고, 올라오지 않은 회사는
#     11월 요율을 그대로 쓰지 않고 "12월 시책지 대기중 · 시상 0원"으로 계산한다.
#     (수수료 S환산·분급은 조견표 기준이므로 회사와 무관하게 정상 계산)
# ==========================================
CURRENT_MONTH_LABEL = "12월"

# 12월 원수사 시책지가 실제 업로드된 생보사 (드라이브 ☆시책, 2026-12-02 v3.9.5 기준 18개 사 —
#   동양·하나·미래에셋·KB라이프·iM라이프·IBK연금·ABL생명 7개 사 + 신한라이프 종신 추가(v3.9.3)
#   + 흥국생명·라이나생명·KDB생명 3개 사(v3.9.5))
DEC_LIFE_FLYER_KEYS = ('db', '디비', '동부', '교보', '농협', '메트', '푸본', '한화', '신한',
                       '동양', '하나', '미래', 'kb', 'im', 'ibk', 'abl',
                       '흥국', '라이나', 'kdb')

# 12월 시책지 미업로드 생보사 (11월 요율 사용 금지 → 원수사 시상 0원)
DEC_LIFE_PENDING_NAMES = [
    '삼성생명', '처브라이프',
]

# 12월 주차 시책지가 0건인 손해보험 9개 사
DEC_NONLIFE_PENDING_NAMES = [
    '현대해상', 'DB손해보험', 'KB손해보험', '한화손해보험', '메리츠',
    '롯데손해보험', '흥국화재', '농협손해보험', '하나손해보험',
]

# 11월 회사별 분기(요율표)는 12월 파일이 올라오면 참고·교체용으로 남겨 둔다.
#   False = 12월 기준(대기중 회사는 위 pending 응답), True = 예전 11월 분기 그대로
ENABLE_NOVEMBER_LEGACY_LIFE_RULES = False


def _norm_company(name: str) -> str:
    return (name or '').replace(' ', '').lower()


def is_dec_life_flyer_registered(comp_name: str) -> bool:
    """12월 원수사 시책지가 실제 올라온 생보사인지. (KDB는 'db'·'kb'에 걸리지 않게, 손보사는 'kb'에 걸리지 않게 먼저 제외)"""
    c = _norm_company(comp_name)
    if not c:
        return False
    if 'kdb' in c:
        # KDB생명은 'db'·'kb' 키에 걸리지 않게 따로 판정한다 (v3.9.5: 12월 시책지 입고 → 등록)
        return 'kdb' in DEC_LIFE_FLYER_KEYS
    if any(k in c for k in ('손보', '손해보험', '화재')):
        return False
    return any(k in c for k in DEC_LIFE_FLYER_KEYS)


def incentive_month_label(comp_name: str = "") -> str:
    """시책 월 표기 — v3.9.1부터 전 회사 12월 기준."""
    return CURRENT_MONTH_LABEL


def dec_pending_company_name(comp_name: str) -> Optional[str]:
    """12월 시책지 미등록 회사의 표기용 정식 이름. 등록된 회사면 None (v3.9.1)."""
    c = _norm_company(comp_name)
    if not c:
        return None
    if 'sky' in c or '스카이' in c:
        return None
    if not is_dec_life_flyer_registered(c):
        hits = [n for n in DEC_LIFE_PENDING_NAMES
                if _norm_company(n) in c or (len(c) >= 2 and c in _norm_company(n))]
        if hits:
            return max(hits, key=len)
    return None


# 2026년 12월 SKY 본사 종신전략상품 추가지원안 (flyers/SKY_12월.jpg)
#   ①지급시기: 익월 50%, 15회차 50% (13회 정상입금 후)
#   ⑥1,200만원 초과분은 초과보험료 해당그레이드 추가지급
SKY_DEC_JONGSHIN = {
    # 10년납(↑) DB알행종 증권형 — 전 구간 350% 정액
    'db_alhaeng': ([(1200000, 4200000), (2400000, 8400000), (3600000, 12600000),
                    (6000000, 21000000), (8400000, 29400000), (12000000, 42000000)], 42000000, 3.5),
    # 10년납(↑) 한화하나라 15년납(법인계약만) · 한화·DB 경영인 — 구간 계단식
    'hana_kyungyungin': ([(1200000, 1200000), (2400000, 2400000), (3600000, 9000000),
                          (6000000, 15000000), (8400000, 21000000), (12000000, 30000000)], 30000000, 2.5),
    # 7년납 푸본현대 맥스원픽(개인+법인계약) — 구간 계단식
    'pubon_maxpick': ([(1200000, 2000000), (2400000, 4000000), (3600000, 6000000),
                       (6000000, 10000000), (8400000, 15000000), (12000000, 20000000)], 20000000, 5.0 / 3.0),
}


def get_sky_jongshin_bonus(comp: str, prod: str, term: str, premium: int, is_corp: bool = False) -> Tuple[int, str]:
    """스카이블루에셋 12월 본사 종신전략상품 추가지원안 (v3.9.0, SKY_12월.jpg).

    10년납(↑): DB알행종 증권형 350% · 한화하나라 15년납(법인계약만)/한화·DB 경영인 계단식
    7년납   : 푸본현대 맥스원픽(개인+법인계약) 계단식
    지급: 익월 50% + 15회차 50% / 1,200만원 초과분은 초과보험료 해당그레이드 추가지급.
    """
    c = comp.lower()
    p = prod.replace(" ", "").lower()
    t = term.replace(" ", "").lower()
    if premium <= 0:
        return 0, ""

    def grade(key: str) -> int:
        tiers, top_amount, top_rate = SKY_DEC_JONGSHIN[key]
        amount = 0
        for need, pay in tiers:
            if premium >= need:
                amount = pay
        if amount and premium > 12000000:
            amount = top_amount + int(round((premium - 12000000) * top_rate))
        return amount

    is_10plus = (not t) or any(k in t for k in ['10년', '15년', '20년', '전기', '전납'])
    is_7 = ('7년' in t) and not is_10plus

    # 1. DB 종신(알행종·알행플·알차고) 10년납(↑) — 350%
    if ('db' in c or '디비' in c or '동부' in c) and any(k in p for k in ['알행종', '알행플', '알차고']) and not ('경영인' in p):
        if is_10plus:
            amount = grade('db_alhaeng')
            if amount > 0:
                return amount, f"DB알행종 10년납 SKY본사추가 {amount//10000:,}만원(익월50%+15회50%)"
        return 0, ""

    # 2. 한화하나라 15년납(법인계약만) · 한화·DB 경영인 — 계단식
    if ('하나로' in p and '한화' in c and '15년' in t and is_corp) or \
       ('경영인' in p and ('한화' in c or 'db' in c or '디비' in c)):
        label = "한화하나라 15년납" if '하나로' in p else ("DB경영인" if ('db' in c or '디비' in c) else "한화경영인")
        amount = grade('hana_kyungyungin')
        if amount > 0:
            return amount, f"{label} SKY본사추가 {amount//10000:,}만원(익월50%+15회50%)"
        return 0, ""

    # 3. 푸본현대 맥스원픽 7년납 (개인+법인계약 모두 지급 — 12월 확대)
    if '푸본' in c and '원픽' in p and is_7:
        amount = grade('pubon_maxpick')
        if amount > 0:
            return amount, f"푸본맥스원픽 7년납 SKY본사추가 {amount//10000:,}만원(익월50%+15회50%)"
        return 0, ""

    # 4. IM당당한인생 — 12월 SKY 시상지 미수록
    return 0, ""


def get_sky_health_bonus(comp: str, prod: str, premium: int, gubun: str = "") -> Tuple[float, str]:
    """스카이블루에셋 12월 본사 건강전략상품 추가시상안 (P 10만↑ 100%, P 20만↑ 200% 익월지급 — 11월과 동일)

    SKY_12월.jpg 3항: 대상은 'DB건강 4종'과 '흥국건강 6종'에 한정하고 DB 표준형은 제외한다 (v3.9.11 정정).
    """
    c = comp.lower()
    p = prod.lower()
    g = (gubun or '').lower()

    # 1. DB건강 4종: {생활비암, 내가고른, 건강100, 치매간병} (더블업 암치료는 별도 건강종신 추가지원안 적용)
    #    시책지 각주 'DB표준형 제외'
    if ('db' in c or '디비' in c) and any(k in p for k in ['생활비암', '내가고른', '건강100', '치매간병', '7대질병']) and not any(k in p for k in ['더블업', '암치료']):
        if '표준' in g or '표준' in p:
            return 0.0, ""
        if premium >= 200000: return 2.0, "SKY본사 건강추가 200%(익월)"
        elif premium >= 100000: return 1.0, "SKY본사 건강추가 100%(익월)"
            
    # 2. 흥국건강 6종: {오튼튼, 5.10.5, 3.10.5, 고당+, 3.8.5.5, 다사랑3N5, 치매담은(시니어, PLUS)}
    #    '건강'·'암'만으로는 넓게 걸려 대상 아닌 상품(다사랑암·3.1.1 등)에 붙었다 (v3.9.11 정정)
    elif '흥국' in c and any(k in p for k in ['오튼튼', '5.10.5', '3.10.5', '고당', '3.8.5.5', '3n5', '치매담은']):
        if premium >= 200000: return 2.0, "SKY본사200"
        elif premium >= 100000: return 1.0, "SKY본사100"
            
    return 0.0, ""


def pending_life_incentive(comp_name: str, product_name: str, term: str = "", premium: int = 200000,
                           contract_type: str = "개인") -> Dict[str, Any]:
    """12월 원수사 시책지 미업로드 생보사 — 원수사 시상 0원, SKY 본사 12월 시상만 반영 (v3.9.1).

    정우 님 지시(2026-11-30): "지금부터 12월기준으로 챗봇 전부 반영해줘"
    - 11월 원수사 요율이 12월 계산에 섞이지 않도록 회사 분기 자체를 타지 않는다.
    - SKY 본사 12월 시상지(SKY_12월.jpg)에 대상 상품이 있으면 그 부분만 계산한다.
      · 종신전략(DB알행종 10년↑·한화하나라 15년 법인·한화/DB 경영인·푸본 맥스원픽 7년): 익월 50% + 15회차 50%
      · 건강전략(DB건강 4종·흥국건강 6종): 10만↑ 100% / 20만↑ 200% 익월
    - 수수료(S환산·분급)는 calculate_life가 조견표 기준으로 그대로 계산한다.
    """
    comp = comp_name or ""
    parts = ["[12월 원수사 시책지 대기중 · 0원]"]
    sky_next = 0.0
    sky_split = 0.0
    if premium > 0:
        amount, desc = get_sky_jongshin_bonus(
            comp, product_name, term, premium, is_corp=(contract_type == "법인"))
        if amount > 0:
            rate = amount / premium
            sky_next += rate * 0.5
            sky_split += rate * 0.5
            parts.append(desc)
        elif ('하나로' in (product_name or '') and '한화' in comp
              and ('15년' in term or '20년' in term) and contract_type != "법인"):
            parts.append("개인계약: SKY본사 법인지원 제외")
        health_rate, health_desc = get_sky_health_bonus(comp, product_name, premium)
        if health_rate > 0:
            sky_next += health_rate
            parts.append(health_desc)
    if len(parts) == 1:
        parts.append("원수사 시상 0원 · 수수료는 S환산 기준 정상 계산")
    return {
        "next_month": sky_next,
        "split": sky_split,
        "total": sky_next + sky_split,
        "basis": " + ".join(parts),
        "cont_bonus": 0.0,
        "cont_desc": "",
        "month_pending": True,
    }


def resolve_kdb_pension_week_bonus(now: Optional[datetime.datetime] = None) -> Tuple[str, float]:
    """KDB 연금보험 2종 조기가동 추가시상 주차 판정 (v3.8.13 → 12월 v3.9.5).

    12월 시책지(flyers/KDB생명_12월.jpg): 연금보험 2종(더!행복드림변액연금·더!행복플러스UP연금)
      · 1주차(12/1~5) 월납초회×70% / 2주차(6~12일)×50% / 3주차(13~18일)×30%
      · 10년납 이상 한함 · 13회차 지급
    반환: (주차 라벨, 요율) — 해당 주차가 없으면 요율 0.
    """
    if now is None:
        now = datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=9)))
    if now.year == 2026 and now.month == 12:
        d = now.day
        if 1 <= d <= 5:
            return "12월 1주차(12/1~5)", 0.7
        if 6 <= d <= 12:
            return "12월 2주차(12/6~12)", 0.5
        if 13 <= d <= 18:
            return "12월 3주차(12/13~18)", 0.3
        return "12월 3주차 이후(12/19~)", 0.0
    if now.month != 11 or now.year != 2026:
        return "11월 시책 기간 외", 0.0
    d = now.day
    if 1 <= d <= 7:
        return "11월 1주차(11/1~7)", 0.7
    if 8 <= d <= 14:
        return "11월 2주차(11/8~14)", 0.5
    if 15 <= d <= 20:
        return "11월 3주차(11/15~20)", 0.3
    return "11월 4주차 이후(11/21~)", 0.0


def no_life_incentive(comp_name: str = "", product_name: str = "") -> Dict[str, Any]:
    """해당 월 시책지에 이름이 없는 상품 → 시책 0원 (정우 님 원칙, v3.8.17).

    정우 님 지시(2026-11-18): "각 회사 시책지에 이름이 없는상품은 시책이 0원인거야."
    → 어느 회사 분기에도 걸리지 않거나, 그 회사 시책지에 이름이 없는 상품은
      익월·13회차·연속 시상 모두 0으로 돌려준다.
      (S환산 수수료·분급 수수료는 calculate_life에서 그대로 계산된다 — 시상만 0)
    """
    month_label = incentive_month_label(comp_name)
    return {"next_month": 0.0, "split": 0.0, "total": 0.0,
            "basis": f"{month_label} 시책지 미수록 상품 — 시상 0원 (원수사 확인)",
            "cont_bonus": 0.0, "cont_desc": "", "not_listed": True}


# ── 2026년 12월 한화생명 통합보험 13회 프로모션 (flyers/한화생명_12월.jpg) ──
#   [1] 13회 구간 프로모션 · [2] 13회 연속가득(11월 업적 10만↑ 요건) · [3] 13회 이글스 햅버십(직전 3개월 5만↑ 가동)
#   [특별시책] 12.1~20 합산 보장 월조 5만↑ → 10만 / *구간별 중복 지급 없음
HW_DEC_TIER_STEPS = [(100000, 0), (200000, 1), (300000, 2), (500000, 3), (700000, 4), (1000000, 5)]
HW_DEC_PROMO1 = {
    "12.1~27": [700000, 1400000, 2100000, 3500000, 4900000, 7000000],
    "12.28~31": [500000, 1000000, 1500000, 2500000, 3500000, 5000000],
}
HW_DEC_PROMO2 = {
    "12.1~27": [600000, 1200000, 1800000, 3000000, 4200000, 7000000],
    "12.28~31": [400000, 800000, 1200000, 2000000, 2800000, 4000000],
}
HW_DEC_PROMO3 = [300000, 600000, 1050000, 2000000, 2800000, 4000000]
HW_DEC_SPECIAL_AMOUNT = 100000


def _hw_dec_now() -> datetime.datetime:
    return datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=9)))


def hw_dec_promo_period(now: Optional[datetime.datetime] = None) -> str:
    """한화생명 12월 통합보험 13회 프로모션 구간 — 12.1~27 / 12.28~31."""
    now = now or _hw_dec_now()
    if now.year == 2026 and now.month == 12 and now.day >= 28:
        return "12.28~31"
    return "12.1~27"


def hw_dec_special_open(now: Optional[datetime.datetime] = None) -> bool:
    """한화 특별시책(13회 조기 가동) — 12.1~20 까지."""
    now = now or _hw_dec_now()
    return now.year == 2026 and now.month == 12 and now.day <= 20


def hw_dec_tier_amount(table: list, premium: int) -> int:
    if premium <= 0:
        return 0
    idx = None
    for need, i in HW_DEC_TIER_STEPS:
        if premium >= need:
            idx = i
    return table[idx] if idx is not None else 0


# ── 2026년 12월 신한라이프 건강보험 프로모션 (flyers/신한라이프_건강_12월.jpg, v3.9.65) ──
#   대상: 원(ONE)(갱신형 포함) · 슈퍼원 · 라이트원 · 라이트원 고당지알파 · 케어받는암보험
#   ※ 통합건강보험 원(ONE)·라이트원 고당지알파의 10년납 이하(비갱신)은 보험료의 50% 인정(특약별 적용)
#   익월 250% · 13회차 유지 업적 프로모션(1~4주차, 2·3주차는 추가시상 조건부)
#   · 11~12월 집중연속가동(최대 200%) · 11~12월 연속가동(최대 300%) · 12월 연말 프로모션(최대 500%)
#   · 신한 멤버십 제도 혜택(최대 300%, 모두투어 여행POINT)
SH_DEC_SPLIT_TIERS = [(70000, 700000, "7만↑"), (150000, 1500000, "15만↑"),
                      (250000, 2500000, "25만↑"), (400000, 4800000, "40만↑"),
                      (600000, 7200000, "60만↑")]
SH_DEC_WEEK2_BASE = [(70000, 560000, "7만↑"), (150000, 1200000, "15만↑"), (250000, 2000000, "25만↑"),
                     (400000, 4000000, "40만↑"), (600000, 6000000, "60만↑")]
SH_DEC_WEEK2_ADD = [(70000, 140000), (150000, 300000), (250000, 500000), (400000, 800000), (600000, 1200000)]
SH_DEC_WEEK4_BASE = [(70000, 420000, "7만↑"), (150000, 900000, "15만↑"), (250000, 1500000, "25만↑"),
                     (400000, 3200000, "40만↑"), (600000, 4800000, "60만↑")]
SH_DEC_CONT_TIERS = [(70000, 420000), (150000, 660000), (250000, 960000)]     # 11/16~30 7·15·25만↑ + 12/1~13 7만↑
SH_DEC_FOCUS_TIERS = [(70000, 240000), (150000, 400000), (250000, 600000)]    # 11/23~30 7·15·25만↑ + 12/1~6 5만↑
SH_DEC_YEAREND_TIERS = [(70000, 420000), (150000, 880000), (250000, 1280000),
                        (400000, 2350000), (600000, 3350000)]                  # 12/1~13 7만↑ + 12/14~31
SH_DEC_TRAVEL_POINT_TIERS = [(100000, 300000), (200000, 600000), (300000, 900000),
                             (400000, 1200000), (500000, 1500000)]            # 신한 멤버십(모두투어 여행POINT)


def shinhan_dec_split_tier(premium: int) -> Tuple[int, str]:
    """신한 12월 주차별 13회차 구간시상 — (금액, 구간 라벨). 2·3주차는 기본 56/120/200/400/600만(추가 별도)."""
    if premium <= 0:
        return 0, "구간 미달"
    amount, label = 0, "7만 미만"
    for need, pay, lbl in shinhan_dec_week()[2]:
        if premium >= need:
            amount, label = pay, lbl
    return amount, label


# 주차별 13회차 유지 업적 프로모션 표 — (마지막 날, 라벨, 기본표, 추가표, 추가조건)
SH_DEC_WEEKS = [
    (6, "1주차(12/1~6)", SH_DEC_SPLIT_TIERS, None, ""),
    (13, "2주차(12/7~13)", SH_DEC_WEEK2_BASE, SH_DEC_WEEK2_ADD, "1주차 7만↑ 달성 시"),
    (20, "3주차(12/14~20)", SH_DEC_WEEK2_BASE, SH_DEC_WEEK2_ADD, "1주차 또는 2주차 7만↑ 달성 시"),
    (31, "4주차(12/21~31)", SH_DEC_WEEK4_BASE, None, ""),
]


# 대시보드 REF(건별 요율 1벌)는 날짜가 없으므로 dashboard_ref가 기준일을 고정한다. 챗봇은 비워 둔다(오늘 날짜).
DEC_WEEK_DAY_PIN: Dict[str, int] = {}


def shinhan_dec_week(now: Optional[datetime.datetime] = None) -> Tuple[int, str, list, Optional[list], str]:
    """오늘(KST)이 속한 신한 12월 주차 — (일자, 라벨, 기본표, 추가표, 추가조건). 대시보드 __SY_RULES__와 같은 표."""
    now = now or _hw_dec_now()
    day = DEC_WEEK_DAY_PIN.get('신한') or (now.day if (now.year == 2026 and now.month == 12) else 31)
    for last, label, table, add_table, add_cond in SH_DEC_WEEKS:
        if day <= last:
            return day, label, table, add_table, add_cond
    return (day,) + SH_DEC_WEEKS[-1][1:]


def _shinhan_dec_tier(table: list, premium: int) -> int:
    if premium <= 0:
        return 0
    amount = 0
    for need, pay in table:
        if premium >= need:
            amount = pay
    return amount


# ── 2026년 12월 흥국생명 3~4주차 시상 (flyers/흥국생명_12월.jpg, v3.9.12) ──
#   익월 건강보험 400% / 13회차: 전략6종 특별 + 3~4주차 가동(12.14~27) + 핑크멤버스
#   · 11~12월 연속가동(1~2주차 12.1~13)은 3~4주차 전단지에서 종료 → 이 엔진에서 미적용
#   · 표준형 상품은 산출액의 50% 인정 · 종신·저축성은 시책비 지급제외(0원)
# 시책지 13회차 '전략6종 특별시상' 대상: 오튼튼 / 3.10.5.5 / 3.10.5 / 3.8.5.5 / 3.6.5.1 / 치매담은Plus
HK_DEC_STRAT_KEYS = ('오튼튼', '3.10.5', '3.8.5.5', '3.6.5.1', '치매담은plus')
HK_DEC_WEEK_LABEL = '3~4주차가동'
HK_DEC_WEEK12_TIERS = [(100000, 500000), (200000, 1000000), (300000, 1500000),
                       (500000, 3000000), (700000, 4200000), (1000000, 7000000)]


def hk_dec_week(now: Optional[datetime.datetime] = None) -> Tuple[list, str]:
    """흥국 12월 가동시상 — 1~13일 / 14~27일 / 28일 이후 없음(시책지 기간 밖)."""
    now = now or _hw_dec_now()
    if DEC_WEEK_DAY_PIN.get('흥국'):
        now = datetime.datetime(2026, 12, DEC_WEEK_DAY_PIN['흥국'])
    if now.year == 2026 and now.month == 12 and now.day <= 13:
        return HK_DEC_WEEK12_TIERS, '1~2주차가동'
    if now.year == 2026 and now.month == 12 and now.day <= 27:
        return HK_DEC_WEEK_TIERS, HK_DEC_WEEK_LABEL
    return [], '주차가동(12/27 종료)'
# 12.14~27 전단지: 10만↑30만 / 20만↑60만 / 30만↑90만 / 50만↑200만 / 70만↑280만 / 100만↑500만 (최대 500%)
HK_DEC_WEEK_TIERS = [(100000, 300000), (200000, 600000), (300000, 900000),
                     (500000, 2000000), (700000, 2800000), (1000000, 5000000)]
HK_DEC_STRAT_TIERS = [(100000, 200000), (200000, 400000), (300000, 600000),
                      (500000, 1000000), (700000, 1400000), (1000000, 2000000)]
# v3.9.12: 3~4주차 전단지에 '건강보험 11~12월 연속 가동' 표가 없다(1~2주차 12.13 종료) → 연속시상은 핑크멤버스 1종만 남는다
HK_DEC_CONT_TIERS: list = []
# 핑크멤버스(전월 11월 10만↑ + 당월 10만↑): 10만↑50만 ~ 100만↑500만 (최대 500%)
HK_DEC_PINK_TIERS = [(100000, 500000), (200000, 1000000), (300000, 1500000),
                     (500000, 2500000), (700000, 3500000), (1000000, 5000000)]


def _dec_tier_amount(table: list, premium: int) -> int:
    """12월 시책지 구간표(달성구간, 시상금)에서 해당 월납보험료의 시상금."""
    if premium <= 0:
        return 0
    amount = 0
    for need, pay in table:
        if premium >= need:
            amount = pay
    return amount


def get_life_incentive(comp_name: str, product_name: str, term: str = "", premium: int = 200000, incentive_type: str = "전략", continuous_mode: str = "none", contract_type: str = "개인", gubun: str = "") -> Dict[str, Any]:
    """17개 생보사 시책표 정밀 판정 (v3.9.2: 전 회사 12월 기준).

    - 12월 시책지 반영 7개 사(SKY·DB·교보·농협·메트·푸본현대·한화·신한라이프)만 회사별 12월 요율로 계산
    - 나머지 생보 10개 사는 원수사 시책지 대기중 → 원수사 시상 0원 + SKY 본사 12월 시상만
    """
    comp = comp_name.replace('생명', '').replace('라이프', '').strip().lower()
    prod = product_name.replace(" ", "").lower()

    # 0. 12월 원수사 시책지 미업로드 회사 — 11월 요율을 쓰지 않고 대기중/0원 처리 (v3.9.1)
    #    (ENABLE_NOVEMBER_LEGACY_LIFE_RULES=True로 두면 예전 11월 분기를 그대로 사용)
    if not ENABLE_NOVEMBER_LEGACY_LIFE_RULES and not is_dec_life_flyer_registered(comp_name):
        return pending_life_incentive(comp_name, product_name, term, premium, contract_type)
    
    # 1. 메트라이프생명 (11월 시책지 기준 · 연금/종신/정기/건강 분리, v3.8.13)
    if '메트' in comp:
        m_y = re.search(r'(\d+)\s*년', term)
        years = int(m_y.group(1)) if m_y else None

        # ── 연금 (종신 판정보다 먼지) ──
        if '연금' in prod:
            if '동행' in prod:
                if '사망보장' in prod:
                    return {"next_month": 1.0, "split": 0.0, "total": 1.0, "basis": "익월 100% (변액연금 동행Plus 사망보장형 · 전기납)", "cont_bonus": 0.0, "cont_desc": ""}
                return {"next_month": 0.7, "split": 0.0, "total": 0.7, "basis": "익월 70% (변액연금 동행Plus 고도해지해형 · 전기납)", "cont_bonus": 0.0, "cont_desc": ""}
            if '달러' in prod:
                return {"next_month": 3.0, "split": 0.0, "total": 3.0, "basis": "익월 300% (오로지 연금을 위한 달러연금보험 · 전기납)", "cont_bonus": 0.0, "cont_desc": ""}
            # 메트 11월 시책지 연금 = 변액연금 동행Plus 2종 · 오로지 연금을 위한 달러연금보험 뿐
            return no_life_incentive(comp_name, product_name)

        # ── 정기/변액리치 ──
        if '변액리치' in prod:
            return {"next_month": 2.0, "split": 2.5, "total": 4.5, "basis": "익월 200% + 15차월 250% (변액리치 정기보험 450%)", "cont_bonus": 0.3, "cont_desc": "전략상품 1건 이상 가동 시 15차월 추가 +30%"}
        if '경영인정기' in prod:
            if '달러' in prod:
                return {"next_month": 1.0, "split": 1.0, "total": 2.0, "basis": "익월 100% + 15차월 100% (The Classic 달러경영인정기보험)", "cont_bonus": 0.0, "cont_desc": ""}
            return {"next_month": 1.0, "split": 0.0, "total": 1.0, "basis": "익월 100% (The Classic 원화경영인정기보험)", "cont_bonus": 0.0, "cont_desc": ""}
        if '더해주고채워주는' in prod or '미리받는' in prod:
            # 11월 메트 시책지에 없는 상품(더해주고채워주는정기·미리받는GI종신) → 0원
            return no_life_incentive(comp_name, product_name)

        # ── 종신 ──
        if '3년내고' in prod:
            return {"next_month": 2.5, "split": 0.0, "total": 2.5, "basis": "익월 250% (3년내고 만족하는 달러종신보험)", "cont_bonus": 0.0, "cont_desc": ""}
        if '모두의달러종신' in prod:
            return {"next_month": 3.0, "split": 0.0, "total": 3.0, "basis": "익월 300% (모두의 달러종신)", "cont_bonus": 0.0, "cont_desc": ""}
        if '백만인' in prod:
            if '달러' in prod:
                # 시책지: 5년납 250% / 7·10년납 400% — 그 밖의 납기는 수록 없음 (v3.9.11)
                if years is not None and years <= 5:
                    return {"next_month": 2.5, "split": 0.0, "total": 2.5, "basis": "익월 250% (백만인을 위한 달러종신 Plus 5년납)", "cont_bonus": 0.0, "cont_desc": ""}
                if years in (7, 10):
                    return {"next_month": 4.0, "split": 0.0, "total": 4.0, "basis": f"익월 400% (백만인을 위한 달러종신 Plus {term} 400%)", "cont_bonus": 0.0, "cont_desc": ""}
                return no_life_incentive(comp_name, product_name)
            # 원화 백만인 종신 Plus: 11월 시책지 미수록 (달러종신 Plus만 기재) → 0원
            return no_life_incentive(comp_name, product_name)
        if '오늘의종신' in prod or 'vip' in prod or '모두의상속' in prod or '모두의종신' in prod:
            return {"next_month": 1.0, "split": 0.0, "total": 1.0, "basis": "익월 100% (종신보험 100%)", "cont_bonus": 0.0, "cont_desc": ""}

        # ── 보장성 ──
        if '무해약' in prod and '종합' in prod:
            return {"next_month": 0.0, "split": 4.0, "total": 4.0, "basis": "13차월 400% (간편가입 360 종합보장보험 무해약환급형)", "cont_bonus": 0.0, "cont_desc": ""}
        if '암' in prod:
            return {"next_month": 1.0, "split": 0.0, "total": 1.0, "basis": "익월 100% (360 암보험 100%)", "cont_bonus": 0.0, "cont_desc": ""}
        # 시책지 수록: '간편가입 360 종합보장보험(갱신형)' 200% 한정.
        #   일반 '360 종합보장보험'까지 '종합'으로 묶어 200%를 주지 않는다 (v3.9.11)
        if '간편' in prod and '종합' in prod:
            return {"next_month": 2.0, "split": 0.0, "total": 2.0, "basis": "익월 200% (간편가입 360 종합보장보험 갱신형 200%)", "cont_bonus": 0.0, "cont_desc": ""}
        # 11월 시책지에 이름이 없는 메트 상품 → 0원
        return no_life_incentive(comp_name, product_name)

    # 2. 흥국생명 (12월 3~4주차 시상 12.14~27 — flyers/흥국생명_12월.jpg, v3.9.12)
    #    익월 건강보험 400% + 13회차: 전략6종특별/3~4주차가동/핑크멤버스(연속)
    elif '흥국' in comp:
        # 시책지 하단: "시책비 지급제외 — 종신보험, 저축성보험, 단체보험…"
        if '종신' in prod:
            return {"next_month": 0.0, "split": 0.0, "total": 0.0,
                    "basis": "12월 흥국 시책지 시책비 지급제외(종신보험) — 시상 0원",
                    "cont_bonus": 0.0, "cont_desc": "", "not_listed": True}
        # 표준형 상품은 산출액의 50% 인정 (시책지 하단 ③)
        is_std = ('표준' in (gubun or '')) or ('표준' in prod)
        std_mult = 0.5 if is_std else 1.0
        is_strat = any(k in prod for k in HK_DEC_STRAT_KEYS)

        base_next = 4.0 * std_mult
        sky_next, sky_health_desc = get_sky_health_bonus(comp_name, product_name, premium)

        week_tiers, week_label = hk_dec_week()
        week_amount = int(round(_dec_tier_amount(week_tiers, premium) * std_mult))
        strat_amount = int(round(_dec_tier_amount(HK_DEC_STRAT_TIERS, premium) * std_mult)) if is_strat else 0

        # 3~4주차: 11~12월 연속가동 표 없음(1~2주차 종료) → c1 0원, 연속시상은 핑크멤버스만
        c1_amount = 0
        c2_amount = int(round(_dec_tier_amount(HK_DEC_PINK_TIERS, premium) * std_mult))

        week_rate = (week_amount / premium) if premium > 0 else 0.0
        strat_rate = (strat_amount / premium) if premium > 0 else 0.0
        c1_rate = 0.0
        c2_rate = (c2_amount / premium) if premium > 0 else 0.0

        applied_cont_rate = 0.0
        applied_desc = ""
        c_mode = (continuous_mode or "none").lower()
        # '연속' 요청은 이제 핑크멤버스 한 가지 — 풀연속(둘다)도 핑크멤버스로 계산한다
        wants_pink = ("c2" in c_mode or "핑크" in c_mode
                      or "both" in c_mode or "all" in c_mode or "full" in c_mode
                      or "풀" in c_mode or "모두" in c_mode or "둘다" in c_mode
                      or "연속포함" in c_mode or c_mode == "true")
        wants_c1_only = (not wants_pink) and ("c1" in c_mode or "11-12" in c_mode or "10-11" in c_mode
                                             or "10월연속" in c_mode or "11월연속" in c_mode or "연속가동" in c_mode)
        if wants_pink:
            applied_cont_rate = c2_rate
            applied_desc = f"[핑크멤버스 +{c2_amount//10000}만 원({int(round(c2_rate*100))}%) 합산]"
        elif wants_c1_only:
            applied_cont_rate = 0.0
            applied_desc = ("[11~12월 연속가동은 1~2주차(12.13) 종료 — 3~4주차 미적용, "
                            "3~4주차 연속시상은 핑크멤버스뿐]")

        split_parts = [f"{week_label} {int(round(week_rate*100))}%"]
        if strat_rate > 0:
            split_parts.append(f"전략6종특별 {int(round(strat_rate*100))}%")
        split_rate = week_rate + strat_rate + applied_cont_rate
        basis = (f"익월 {int(round((base_next+sky_next)*100))}%(원수사{int(round(base_next*100))}+{sky_health_desc or 'SKY본사0'})"
                 f" + 13회차 {int(round((week_rate+strat_rate)*100))}%({' + '.join(split_parts)})")
        if is_std:
            basis += " · 표준형 50% 인정"
        if applied_desc:
            basis += f" {applied_desc}"

        return {
            "next_month": base_next + sky_next,
            "split": split_rate,
            "total": base_next + sky_next + split_rate,
            "basis": basis,
            "c1_amount": c1_amount,
            "c2_amount": c2_amount,
            "cont_bonus": c1_rate + c2_rate,
            "cont_desc": (f"3~4주차 연속시상은 핑크멤버스 1종 — +{c2_amount//10000}만 "
                          "(전월 11월 10만↑ · 당월 10만↑ 달성 시, 11~12월 연속가동은 1~2주차 종료)"),
            "is_heungkuk": True,
            "continuous_mode": continuous_mode
        }

    # 3. 한화생명 (12월 시책지 '26년 12월 프로모션 반영 — v3.9.2)
    #    flyers/한화생명_12월.jpg : 보장성 표 요율은 11월과 같고, 통합보험 13회 프로모션 기간만 12월로 교체.
    #    익월/13회차 분리와 납기·형(일반/간편) 구분을 시책지 하단 주석까지 따라 계산한다.
    elif '한화' in comp:
        g = gubun or ''
        is_ganpyeon = ('간편' in g) and ('일반' not in g)

        def _hw(nm, sp, txt):
            return {"next_month": nm, "split": sp, "total": nm + sp, "basis": txt,
                    "cont_bonus": 0.0, "cont_desc": ""}

        # 3-1) 통합보험 (시그니처H·실속가득H통합보험 / [보장통장]) — 익월 400% + 13회 구간 프로모션
        if '통합' in prod:
            period = hw_dec_promo_period()
            p1_amount = hw_dec_tier_amount(HW_DEC_PROMO1[period], premium)
            p1_rate = (p1_amount / premium) if premium > 0 else 0.0
            opt_amount = 0
            opt_parts = []
            if continuous_mode and continuous_mode != "none" and premium > 0:
                p2_amount = hw_dec_tier_amount(HW_DEC_PROMO2[period], premium)
                p3_amount = hw_dec_tier_amount(HW_DEC_PROMO3, premium)
                if p2_amount:
                    opt_amount += p2_amount
                    opt_parts.append(f"연속가득 {p2_amount // 10000}만")
                if p3_amount:
                    opt_amount += p3_amount
                    opt_parts.append(f"햅버십 {p3_amount // 10000}만")
                if hw_dec_special_open() and premium >= 50000:
                    opt_amount += HW_DEC_SPECIAL_AMOUNT
                    opt_parts.append("특별시책 10만")
            opt_rate = (opt_amount / premium) if premium > 0 else 0.0
            basis = f"익월 400% + 13회 구간프로모션({period}) {p1_amount // 10000}만 원"
            if opt_parts:
                basis += f" + 연속포함 합산[{', '.join(opt_parts)}]"
            basis += " · 대상: 시그니처H·실속가득H통합보험[보장통장]"
            if p1_amount == 0:
                basis = "익월 400% (통합보험 기본 프로모션, 합산 10만 미달로 13회 구간프로모션 없음)"
            return {
                "next_month": 4.0,
                "split": p1_rate + opt_rate,
                "total": 4.0 + p1_rate + opt_rate,
                "basis": basis,
                "cont_bonus": opt_rate,
                "cont_desc": (f"13회 연속가득·이글스햅버십·특별시책 합산(+{opt_amount // 10000}만 원)"
                              if opt_amount else "13회 연속가득·이글스햅버십·특별시책 합산 가능"),
            }

        # 3-2) 보장성 상품 표 (12월 요율 동일 — 납기·형 구분 정밀 반영)
        if '치매담은' in prod or '케어백' in prod:
            if '20년' in term:
                return _hw(4.0, 0.0, "익월 400% (치매담은 간병플러스·케어백 간병플러스 20년납 400%)")
            if '15년' in term:
                return _hw(3.0, 2.5, "익월 300% + 13회차 250% (치매담은 간병플러스·케어백 간병플러스 15년납 550%)")
            return _hw(4.5, 3.5, "익월 450% + 13회차 350% (치매담은 간병플러스·케어백 간병플러스 10년납 800%)")
        if '실속가득' in prod and ('치매' in prod or '간병' in prod):
            return _hw(4.5, 0.0, "익월 450% (실속가득H치매간병보험 450%)")
        if 'h치매' in prod:
            return _hw(4.5, 0.0, "익월 450% (H치매간병 450%)")
        if '시그니처' in prod and '암' in prod:
            if premium < 100000:
                return _hw(3.0, 0.0, "익월 300% (시그니처H암 10만 미만 — 13회 지급 없음)")
            return _hw(5.0, 8.0, "익월 500% + 13회차 800% (시그니처H암 1,300%)")
        if '경영인' in prod:
            base_next, base_split = 1.0, 4.0
            sky_amount, sky_desc = get_sky_jongshin_bonus(
                "한화생명", prod, term, premium, is_corp=(contract_type == "법인"))
            sky_next = sky_split = 0.0
            if sky_amount > 0 and premium > 0:
                sky_rate = sky_amount / premium
                sky_next = sky_rate * 0.5
                sky_split = sky_rate * 0.5
            basis = "익월 100% + 13회차 400% (경영인H정기 500%)"
            if sky_desc:
                basis += f" + {sky_desc}"
            return {"next_month": base_next + sky_next, "split": base_split + sky_split,
                    "total": base_next + base_split + sky_next + sky_split, "basis": basis,
                    "cont_bonus": 0.0, "cont_desc": ""}
        if '하나로' in prod:
            if '10년' in term:
                base_next, base_split = 2.5, 2.5
            else:
                base_next, base_split = 2.5, 4.5
            is_corp = (contract_type == "법인")
            sky_amount, sky_desc = get_sky_jongshin_bonus(
                "한화생명", prod, term, premium, is_corp=is_corp)
            sky_next = sky_split = 0.0
            if sky_amount > 0 and premium > 0:
                sky_rate = sky_amount / premium
                sky_next = sky_rate * 0.5
                sky_split = sky_rate * 0.5
            basis = (f"익월 {int(base_next * 100)}% + 13회차 {int(base_split * 100)}% "
                     f"(하나로H종신 {term or '10년납'} {int((base_next + base_split) * 100)}%)")
            if sky_desc:
                basis += f" + {sky_desc}"
            elif not is_corp and ('15년' in term or '20년' in term):
                basis += " (개인계약: SKY본사법인지원 제외)"
            return {"next_month": base_next + sky_next, "split": base_split + sky_split,
                    "total": base_next + base_split + sky_next + sky_split, "basis": basis,
                    "cont_bonus": 0.0, "cont_desc": ""}
        if '필요할때' in prod:
            if '12년' in term:
                return _hw(3.0, 5.5, "익월 300% + 13회차 550% (필요할때쓰는종신 12년납 850%)")
            return _hw(3.0, 3.5, "익월 300% + 13회차 350% (필요할때쓰는종신 10년납 650%)")
        if '밸류플러스' in prod:
            if '5년' in term:
                if is_ganpyeon:
                    return _hw(4.0, 1.0, "익월 400% + 13회차 100% (밸류플러스2.0 5년납 간편 500%)")
                return _hw(4.5, 0.5, "익월 450% + 13회차 50% (밸류플러스2.0 5년납 500%)")
            if '10년' in term:
                if is_ganpyeon:
                    return _hw(3.5, 0.5, "익월 350% + 13회차 50% (밸류플러스2.0 10년납 간편 — 각주 '13회 50% 제외')")
                return _hw(3.5, 1.0, "익월 350% + 13회차 100% (밸류플러스2.0 10년납 450%)")
            if is_ganpyeon:
                # 시책지 각주는 10년납 간편(13회 50% 제외)·5년납 간편(익월400+13회100)만 달리 적고
                # 7년납은 일반과 같은 요율이다 — 이전 350%가 400%로 새던 것을 정정 (v3.9.11)
                return _hw(4.0, 0.5, "익월 400% + 13회차 50% (밸류플러스2.0 7년납 간편 450%)")
            return _hw(4.0, 0.5, "익월 400% + 13회차 50% (밸류플러스2.0 7년납 450%)")
        if '건강더한' in prod:
            if '7년' in term:
                if is_ganpyeon:
                    return _hw(3.5, 1.0, "익월 350% + 13회차 100% (건강더한종신 7년납 간편 450%)")
                return _hw(4.0, 1.0, "익월 400% + 13회차 100% (건강더한종신 7년납 500%)")
            if is_ganpyeon:
                return _hw(4.0, 0.5, "익월 400% + 13회차 50% (건강더한종신 10년납 간편 450%)")
            return _hw(3.5, 1.5, "익월 350% + 13회차 150% (건강더한종신 10년납 500%)")
        if '제로백' in prod:
            # 표에 없지만 시책지 하단 '상기외 보장성 100%' 각주가 그대로 적용된다 (v3.9.11 정정)
            return _hw(1.0, 0.0, "익월 100% (시책지 하단 '상기외 보장성' 100%)")
        if 'h종신' in prod and '상속' not in prod:
            if '5년' in term and premium >= 1500000:
                return _hw(4.5, 0.0, "익월 450% (H종신 5년납 150만 이상 450%)")
            return _hw(4.0, 0.0, "익월 400% (H종신 5·7년납 400%)")
        # 시책지 하단 '상기외 보장성 100%'
        return _hw(1.0, 0.0, "익월 100% (시책지 하단 '상기외 보장성' 100%)")

    # 4. DB생명 (12월 전단지 반영, v3.9.0)
    elif ('kdb' not in comp) and ('db' in comp or '디비' in comp or '동부' in comp):
        # 1) 더블업 암치료보장 (3종 800% 익월250+13회550 / 1·2종 700% 익월300+13회400 — 12월 동일)
        if any(k in prod for k in ['더블업', '더블암', '암치료']):
            is_3jong = ('3종' in gubun or '3종' in prod)
            if is_3jong:
                base_next = 2.5   # 익월 250%
                base_split = 5.5  # 13회차 550%
                basis_desc = "원수사 800%(익월250+13회550)"
            else:
                base_next = 3.0   # 익월 300%
                base_split = 4.0  # 13회차 400%
                basis_desc = "원수사 700%(익월300+13회400)"

            # 고능률 구간 시상 (2차년 13회차 시상, 3종은 실적 150% 인정)
            effective_p = int(premium * 1.5) if is_3jong else premium
            high_bonus = 0
            if effective_p >= 3000000: high_bonus = 6000000
            elif effective_p >= 2000000: high_bonus = 4000000
            elif effective_p >= 1000000: high_bonus = 2000000
            elif effective_p >= 500000: high_bonus = 1000000
            elif effective_p >= 300000: high_bonus = 500000

            high_split_rate = (high_bonus / premium) if (premium > 0 and high_bonus > 0) else 0.0
            basis_parts = [basis_desc]
            if high_bonus > 0:
                mult_note = "(3종150%인정)" if is_3jong else ""
                basis_parts.append(f"고능률 {high_bonus//10000}만{mult_note}(13회)")

            # SKY 본사 건강종신 추가지원안 (12월): 10년납 — 120만↓ P*250%, 120만↑ 350% (15회차 지급)
            #   시책지 표기 '120만↓' / '120만↑' → 딱 120만 원은 '120만↑' 구간(350%).
            sky_split_rate = 0.0
            if '10년' in term or not term:
                if premium >= 1200000:
                    sky_split_rate = 3.5
                    basis_parts.append("SKY 건강종신 350%(15회)")
                elif premium > 0:
                    sky_split_rate = 2.5
                    basis_parts.append("SKY 건강종신 250%(15회)")

            tot_next = base_next
            # v3.9.29: SKY 건강종신 추가지원(더블업)은 '13회 입금 후 15회차' 지급분 → 13회차(split)와 분리해 sy_split 으로
            tot_split = base_split + high_split_rate
            sy_split = sky_split_rate
            tot_rate = tot_next + tot_split + sy_split
            basis = " + ".join(basis_parts)
            return {"next_month": tot_next, "split": tot_split, "sy_split": sy_split, "total": tot_rate, "basis": basis, "cont_bonus": 0.0, "cont_desc": ""}

        # 2) 올케어 암종신
        elif '올케어' in prod:
            is_20yr = ('20년' in term)
            if is_20yr:
                base_next = 2.0
                base_split = 4.0
                basis_desc = "원수사 600%(익월200+13회400)"
            else:
                base_next = 4.0
                base_split = 6.0
                basis_desc = "원수사 1,000%(익월400+13회600)"
                
            # 고능률 구간시상 (암종신 150% 실적인정)
            effective_p = int(premium * 1.5)
            high_bonus = 0
            if effective_p >= 3000000: high_bonus = 6000000
            elif effective_p >= 2000000: high_bonus = 4000000
            elif effective_p >= 1000000: high_bonus = 2000000
            elif effective_p >= 500000: high_bonus = 1000000
            elif effective_p >= 300000: high_bonus = 500000
            high_split_rate = (high_bonus / premium) if (premium > 0 and high_bonus > 0) else 0.0
            
            basis_parts = [basis_desc]
            if high_bonus > 0:
                basis_parts.append(f"고능률 {high_bonus//10000}만(150%인정)(13회)")
                
            tot_next = base_next
            tot_split = base_split + high_split_rate
            return {"next_month": tot_next, "split": tot_split, "total": tot_next + tot_split, "basis": " + ".join(basis_parts), "cont_bonus": 0.0, "cont_desc": ""}

        # 3) 알차고 행복한 리턴 종신
        elif '리턴' in prod:
            is_5yr = ('5년' in term)
            if is_5yr:
                base_next = 4.0
                base_split = 1.0
                basis_desc = "원수사 500%(익월400+13회100)"
            else:
                base_next = 4.0
                base_split = 4.0
                basis_desc = "원수사 800%(익월400+13회400)"
                
            # 고능률 구간시상
            high_bonus = 0
            if premium >= 3000000: high_bonus = 6000000
            elif premium >= 2000000: high_bonus = 4000000
            elif premium >= 1000000: high_bonus = 2000000
            elif premium >= 500000: high_bonus = 1000000
            elif premium >= 300000: high_bonus = 500000
            high_split_rate = (high_bonus / premium) if (premium > 0 and high_bonus > 0) else 0.0
            
            basis_parts = [basis_desc]
            if high_bonus > 0:
                basis_parts.append(f"고능률 {high_bonus//10000}만(13회)")
                
            tot_next = base_next
            tot_split = base_split + high_split_rate
            return {"next_month": tot_next, "split": tot_split, "total": tot_next + tot_split, "basis": " + ".join(basis_parts), "cont_bonus": 0.0, "cont_desc": ""}

        # 4) 알차고 행복한 Plus 종신 — 12월 시책지: 10년납 600%(익월200+13회400) 한 납기만 수록
        elif '알행플' in prod or '알행종' in prod or '알차고' in prod:
            if '10년' in term:
                base_next = 2.0
                base_split = 4.0
                basis_desc = "원수사 600%(익월200+13회400)"
            else:
                return no_life_incentive(comp_name, product_name)

            sky_amount, sky_desc = get_sky_jongshin_bonus("DB생명", prod, term, premium, is_corp=(contract_type == "법인"))
            sky_next = 0.0
            sky_split = 0.0
            if sky_amount > 0 and premium > 0:
                sky_rate = sky_amount / premium
                sky_next = sky_rate * 0.5
                sky_split = sky_rate * 0.5
            tot_next = base_next + sky_next
            tot_split = base_split + sky_split
            basis_parts = [basis_desc]
            if sky_desc:
                basis_parts.append(sky_desc)
            return {"next_month": tot_next, "split": tot_split, "total": tot_next + tot_split, "basis": " + ".join(basis_parts), "cont_bonus": 0.0, "cont_desc": ""}

        # 5) 경영인 정기 — 12월 350%(익월130+13회220) + SKY 경영인 추가지원(한화·DB 경영인 열)
        elif '경영인' in prod:
            base_next = 1.3
            base_split = 2.2
            basis_desc = "원수사 350%(익월130+13회220)"
            sky_amount, sky_desc = get_sky_jongshin_bonus("DB생명", prod, term, premium, is_corp=(contract_type == "법인"))
            sky_next = 0.0
            sky_split = 0.0
            if sky_amount > 0 and premium > 0:
                sky_rate = sky_amount / premium
                sky_next = sky_rate * 0.5
                sky_split = sky_rate * 0.5
            tot_next = base_next + sky_next
            tot_split = base_split + sky_split
            basis_parts = [basis_desc]
            if sky_desc:
                basis_parts.append(sky_desc)
            return {"next_month": tot_next, "split": tot_split, "total": tot_next + tot_split, "basis": " + ".join(basis_parts), "cont_bonus": 0.0, "cont_desc": ""}

        # 6) 건강보험 6종 (생활비암 · 내가고른 · 건강100 · 초경증 간편 내가고른 · 실속N · 당신곁에 치매간병)
        #    12월 DB 시책지 '기본 현금시상 ◆건강보험◆' 수록 상품:
        #      생활비 암보험 / 내가고른 건강(초경증 포함) / 건강100 내가고른 통합보험 / 당신곁에 치매간병
        #      → 1,000%(익월 400% + 2차년 600%) — 납기 구분 없이 동일 (12월 동일)
        elif any(k in prod for k in ['생활비암', '내가고른', '건강100', '초경증', '7대질병', '6대질병', '실속n', '치매', '간병']):
            base_next = 4.0
            base_split = 6.0
            basis_desc = "원수사 1,000%(익월400+13회600)"

            # 건강보험 구간 시상 (2차년·13회차): 5만↑25만 / 10만↑50만 / 20만↑100만 / 30만↑150만
            # 시책지 각주 '건강 최대 인정금액 30만원' → 계약 1건은 30만원까지만 인정(그 위 구간은 누적 실적용)
            # 시책지 각주 '표준형 50% 실적 인정' (v3.9.11 — 금액도 절반으로 계산)
            _std = 0.5 if ('표준' in (gubun or '')) else 1.0
            eff_p = min(premium, 300000)
            high_bonus = 0
            if eff_p >= 300000: high_bonus = 1500000
            elif eff_p >= 200000: high_bonus = 1000000
            elif eff_p >= 100000: high_bonus = 500000
            elif eff_p >= 50000: high_bonus = 250000
            high_split_rate = (high_bonus * _std / premium) if (premium > 0 and high_bonus > 0) else 0.0

            # 주차별 가동 시상 (2차년·13회차): 대상 건강보험, 11/1~15·11/16~30 각 기간 5만↑
            # 1회 달성 20만 / 2회 달성 40만(월 최대 40만) → 단건 계산은 1회 달성분 20만 반영
            week_bonus = int(200000 * _std) if premium >= 50000 else 0
            week_split_rate = (week_bonus / premium) if (premium > 0 and week_bonus > 0) else 0.0

            # 연속 가동 팬클럽 시상 (2차년·13회차): 대상 건강보험
            #   11~12월 연속(12월 금액 기준) — 11월 5만↑→12월 10만↑ 50만 / 11월 10만↑→12월 20만↑ 100만 · 합산 20·40·60만↑
            #                    11월 20만↑→12월 30만↑ 150만
            #   (10~11월 연속 표는 같은 보상에 11월 기준이 5·10·20만으로 더 높아, 11~12월이 항상 이상)
            fan_amount = 0
            if premium >= 300000: fan_amount = 1500000
            elif premium >= 200000: fan_amount = 1000000
            elif premium >= 100000: fan_amount = 500000
            fan_amount = int(fan_amount * _std)
            fan_rate = (fan_amount / premium) if premium > 0 else 0.0
            applied_fan = fan_rate if (continuous_mode and continuous_mode != "none") else 0.0

            sky_rate, sky_desc = get_sky_health_bonus("DB생명", prod, premium, gubun)
            basis_parts = [basis_desc]
            if high_bonus > 0:
                basis_parts.append(f"건강구간 {high_bonus//10000}만(13회)")
            if week_bonus > 0:
                basis_parts.append(f"주차별가동 {week_bonus//10000}만(1회·최대60만, 13회)")
            if applied_fan > 0:
                basis_parts.append(f"연속팬클럽 {fan_amount//10000}만(11~12월연속, 13회)")
            if sky_desc:
                basis_parts.append(sky_desc)
            if '표준형' in (gubun or ""):
                basis_parts.append("표준형은 구간 실적 50% 인정(시책지 각주)")

            tot_next = base_next + sky_rate
            tot_split = base_split + high_split_rate + week_split_rate + applied_fan
            return {"next_month": tot_next, "split": tot_split, "total": tot_next + tot_split,
                    "basis": " + ".join(basis_parts), "cont_bonus": fan_rate,
                    "cont_desc": f"연속가동 팬클럽 11~12월 연속 달성 시 +{fan_amount//10000}만 원(13회차)"}

        # 7) 그 밖의 DB생명 상품 — 11월 시책지에 이름이 없으면 시책 0원
        #    (10년더드림플러스유니버셜종신 등)
        else:
            return no_life_incentive(comp_name, product_name)

    # 5. 신한라이프 (12월 시책지 2종 — v3.9.3)
    #   ① flyers/신한라이프_건강_12월.jpg : 12월 건강보험 프로모션(1~4주차·연속·집중연속·연말·멤버십, v3.9.65)
    #      (구간시상 12/1~6 · 연속가동 12/1~13 · 집중연속가동 12/1~6 · 연말 프로모션 12/14~31 · 여행포인트)
    #   ② flyers/신한라이프_종신_12월.jpg : GA소식지 상품별 익월 요율
    #      (건강 익월 250% · 종신 400~500% · 정기 200% · 연금 200% · 변액연금 50~100%/일시납 1.7%)
    #   → v3.9.2에서 '상품별 12월 자료 없음'으로 0%였던 익월 요율을 ②로 확정 반영.
    elif '신한' in comp:
        # ── 종신 ──
        if '모아' in prod and ('플러스' in prod or 'plus' in prod):
            if '5년' in term:
                return {"next_month": 5.0, "split": 0.0, "total": 5.0,
                        "basis": "익월 500% (신한모아드림Plus 종신 5년납 — 완납시 99.9%)",
                        "cont_bonus": 0.0, "cont_desc": ""}
            return {"next_month": 4.0, "split": 1.0, "total": 5.0,
                    "basis": "익월 400% + 13회차 100% (신한모아드림Plus 종신 7·10년납 500%)",
                    "cont_bonus": 0.0, "cont_desc": ""}
        if '모아' in prod:
            return {"next_month": 4.0, "split": 0.0, "total": 4.0,
                    "basis": "익월 400% (신한모아드림 종신 5·7년납)",
                    "cont_bonus": 0.0, "cont_desc": ""}
        if '리필' in prod or '케어리워드' in prod:
            return {"next_month": 4.0, "split": 0.0, "total": 4.0,
                    "basis": "익월 400% (신한리필·신한3케어리워드 종신)",
                    "cont_bonus": 0.0, "cont_desc": ""}
        if 'the든든한' in prod or ('든든한' in prod and ('실속' in prod or 'vip상속' in prod)):
            return {"next_month": 4.0, "split": 0.0, "total": 4.0,
                    "basis": "익월 400% (THE든든한·든든한실속(상속)종신 — 특약은 업적의 50%)",
                    "cont_bonus": 0.0, "cont_desc": ""}
        if '통합종신' in prod:
            return {"next_month": 0.5, "split": 0.0, "total": 0.5,
                    "basis": "익월 50% (신한통합종신보험ONE)", "cont_bonus": 0.0, "cont_desc": ""}
        # ── 정기 ──
        if '위너스' in prod or '경영인' in prod:
            return {"next_month": 1.0, "split": 1.0, "total": 2.0,
                    "basis": "익월 100% + 13회차 100% (위너스 정기보험 200%)",
                    "cont_bonus": 0.0, "cont_desc": ""}
        # ── 변액연금·연금 ──
        if '변액' in prod:
            if '일시납' in term:
                return {"next_month": 0.017, "split": 0.0, "total": 0.017,
                        "basis": "익월 1.7% (ONE드림 변액연금 일시납)", "cont_bonus": 0.0, "cont_desc": ""}
            if '기본형' in (gubun or ''):
                return {"next_month": 0.5, "split": 0.0, "total": 0.5,
                        "basis": "익월 50% (ONE드림 변액연금 기본형 — 납기무관)", "cont_bonus": 0.0, "cont_desc": ""}
            return {"next_month": 1.0, "split": 0.0, "total": 1.0,
                    "basis": "익월 100% (ONE드림 변액연금 연금강화형 5·7·10년납)", "cont_bonus": 0.0, "cont_desc": ""}
        if '연금' in prod:
            return {"next_month": 2.0, "split": 0.0, "total": 2.0,
                    "basis": "익월 200% (ONE드라이프 연금보험 5·7·10년납↑)", "cont_bonus": 0.0, "cont_desc": ""}
        # ── 주니어 종합건강상해 (건강시상 대상 아님) ──
        if '주니어' in prod:
            return {"next_month": 2.0, "split": 0.0, "total": 2.0,
                    "basis": "익월 200% (신한주니어큐브 종합건강상해 · 일반형)", "cont_bonus": 0.0, "cont_desc": ""}

        # ── 건강보험 상품군: 익월 250% + 13회차 주차별 구간시상 ──
        is_health = any(k in prod for k in ['통합건강', '원(one)', '슈퍼원', '라이트원',
                                            '고당', '케어받는암', '건강보장'])
        if not is_health:
            return {"next_month": 0.0, "split": 0.0, "total": 0.0,
                    "basis": "12월 신한 시책지 미수록 상품 — 시상 0원 (원수사 확인)",
                    "cont_bonus": 0.0, "cont_desc": "", "not_listed": True}

        # 익월 250% (통합건강ONE·라이트원 고당지는 10년납 이하 비갱신형이면 50% 인정 → 125%)
        next_m = 2.5
        m_y = re.search(r'(\d+)\s*년', term)
        term_years = int(m_y.group(1)) if m_y else 20
        is_renew = ('갱신' in (gubun or '')) or ('갱신' in prod)
        #   시책지 각주: 통합건강ONE·라이트원 고당지(납기 10년 이하·비갱신)만 50% 인정,
        #   슈퍼원·라이트원·케어받는암·통합건강ONE(갱신형)은 100% 인정 (v3.9.11 — 슈퍼원·라이트원 정정)
        _half_target = ('고당' in prod) or ('통합건강' in prod and '슈퍼원' not in prod and '라이트원' not in prod)
        if term_years <= 10 and not is_renew and _half_target:
            next_m = 1.25

        sh_day, sh_week, _sh_table, sh_add_table, sh_add_cond = shinhan_dec_week()
        # 10년납 이하 비갱신(통합건강ONE·라이트원 고당지)은 업적 50% 인정 → 구간 판정도 절반
        _half_applied = (term_years <= 10 and not is_renew and _half_target)
        sh_perf = premium // 2 if _half_applied else premium
        tier_amount, tier_label = shinhan_dec_split_tier(sh_perf)
        base_rate = (tier_amount / premium) if premium > 0 else 0.0
        # 2·3주차 추가시상(1주차 또는 1·2주차 7만↑ 달성 시) · 12월 연말 프로모션(12/1~13 7만↑ → 12/14~31 계약)
        add_amount = _shinhan_dec_tier(sh_add_table, sh_perf) if sh_add_table else 0
        year_amount = _shinhan_dec_tier(SH_DEC_YEAREND_TIERS, sh_perf) if sh_day >= 14 else 0
        member_point = _shinhan_dec_tier(SH_DEC_TRAVEL_POINT_TIERS, sh_perf)   # 신한 멤버십(모두투어 여행POINT)
        opt_amount = 0
        opt_parts = []
        c_mode = (continuous_mode or "").lower()
        if c_mode and c_mode != "none" and premium > 0:
            c_amount = _shinhan_dec_tier(SH_DEC_CONT_TIERS, sh_perf) if sh_day <= 13 else 0
            f_amount = _shinhan_dec_tier(SH_DEC_FOCUS_TIERS, sh_perf) if sh_day <= 6 else 0
            if c_amount:
                opt_amount += c_amount
                opt_parts.append(f"연속가동 {c_amount // 10000}만")
            if f_amount:
                opt_amount += f_amount
                opt_parts.append(f"집중연속가동 {f_amount // 10000}만")
            if add_amount:
                opt_amount += add_amount
                opt_parts.append(f"{sh_week[:3]} 추가 {add_amount // 10000}만")
            if year_amount:
                opt_amount += year_amount
                opt_parts.append(f"연말프로모션 {year_amount // 10000}만")
        opt_rate = (opt_amount / premium) if premium > 0 else 0.0
        basis = (f"익월 {int(next_m*100)}% · 13회차 {sh_week} 건강시상 {tier_amount // 10000}만 원({tier_label})")
        if _half_applied:
            basis += " · 10년납 이하 비갱신 50% 인정"
        if opt_parts:
            basis += f" + 연속포함 합산[{', '.join(opt_parts)}]"
        else:
            if add_amount:
                basis += f" [추가 {add_amount // 10000}만 원 — {sh_add_cond}]"
            if year_amount:
                basis += f" · 연말프로모션 {year_amount // 10000}만 원(12/1~13 7만↑ 시)"
        if member_point:
            basis += (f" · 신한 멤버십(10~12월 3개월 연속 또는 11~12월 2개월 달성 시)"
                      f" 여행POINT {member_point // 10000}만P")
        return {
            "next_month": next_m,
            "split": base_rate + opt_rate,
            "total": next_m + base_rate + opt_rate,
            "basis": basis,
            "cont_bonus": opt_rate,
            "cont_desc": ("연속가동(11/16~30 7·15·25만↑ & 12/1~13 7만↑) 42/66/96만 · "
                          "집중연속가동(11/23~30 7·15·25만↑ & 12/1~6 5만↑) 24/40/60만 · "
                          "12월 연말프로모션(12/1~13 7만↑ & 12/14~31) 42/88/128/235/335만(최대 500%) · "
                          "2주차 추가 14/30/50/80/120만(1주차 7만↑ 시) · 3주차 추가 동일(1·2주차 중 7만↑ 시) → 최대 1,200% · "
                          "신한 멤버십(10~12월 3개월 연속 또는 11~12월 2개월 달성자 1회 지급, 연속 10/20/30/40/50만↑) "
                          "30/60/90/120/150만 모두투어 여행POINT(최대 300%, 현금 아님) · "
                          "[연속포함]을 누르면 연속·집중연속·주차 추가·연말 프로모션만 합산(멤버십 포인트는 별도)"),
        }

    # 6. 라이나생명 (12월 프로모션 — 새로담는건강·브레인케어·치아/치매·종신, v3.9.5)
    elif '라이나' in comp:
        # 시책지 수록: '새로담는 건강보험(간편·플러스)'와 '브레인케어건강보험(간편)'만.
        # '건강'만으로 넓게 잡으면 시책지에 없는 골라담는(간편)건강보험까지 2,500%가 붙는다 (v3.9.11 정정)
        if '새로담는' in prod or '브레인' in prod:
            next_m = 3.0
            # v3.9.29 시책지 재검증: 13회차 100% 추가는 브레인케어건강보험만 / 기본형은 13회차 추가시상 제외
            is_basic_lina = ('기본형' in (gubun or '')) or ('기본형' in prod)
            base_split = 0.0 if is_basic_lina else (1.0 if '브레인' in prod else 0.0)
            split_amount = 0
            if is_basic_lina:
                split_amount = 0
            elif premium >= 300000: split_amount = 5400000
            elif premium >= 200000: split_amount = 3400000
            elif premium >= 100000: split_amount = 1600000
            elif premium >= 50000: split_amount = 500000

            split_rate_from_amount = (split_amount / premium) if premium > 0 else 0.0
            core_rate = (4.0 if premium >= 100000 else 0.0) if not is_basic_lina else 0.0
            # 연속가동 '12월 단독' 구간(시책지 or 열) — 10만↑10만 / 15만↑20만 / 30만↑60만 / 45만↑90만
            # v3.9.46: 12월 단독 구간은 11월 실적(continuous_mode)과 무관하게 확정 지급 —
            #   기본 조회('none')에서도 기본 합계에 항상 포함하고, 연속가동과 중복 합산하지 않는다(cont_bonus 0).
            cont_amount = 0
            if not is_basic_lina:
                if premium >= 450000: cont_amount = 900000
                elif premium >= 300000: cont_amount = 600000
                elif premium >= 150000: cont_amount = 200000
                elif premium >= 100000: cont_amount = 100000
            cont_rate = (cont_amount / premium) if premium > 0 else 0.0

            tot_split_rate = base_split + split_rate_from_amount + core_rate + cont_rate
            tot_rate = next_m + tot_split_rate

            _bp = []
            if base_split > 0: _bp.append('브레인케어 100%추가')
            _bp.append(f'구간가동 {split_amount//10000}만')
            if core_rate > 0: _bp.append(f'핵심담보 {int(core_rate*100)}%')
            if cont_amount > 0: _bp.append(f'12월 단독 +{cont_amount//10000}만')
            basis = f"익월 300%({int(premium*next_m):,}원) + 13회차 {int(round((base_split+split_rate_from_amount+core_rate+cont_rate)*100))}%({'+'.join(_bp)})"
            if is_basic_lina:
                basis += ' · 기본형은 13회차 추가시상 제외'
            elif cont_amount > 0:
                basis += f" [12월 단독 +{cont_amount//10000}만 원 자동 합산 — 11월 실적 무관 · 연속가동과 or 조건]"
            # v3.9.62: 시책지 — 새로담는은 월보험료가 아니라 '건당 핵심담보 합산보험료 10만↑'이 조건(브레인케어는 건당보험료 10만↑)
            if core_rate > 0 and '브레인' not in prod:
                basis += f" [※ 핵심담보 {int(core_rate*100)}%({int(premium*core_rate):,}원)는 건당 핵심담보 합산보험료 10만 원 이상일 때만 지급]"

            cont_desc = ""
            if not is_basic_lina:
                cont_desc = ("11월 5만↑ 실적이 있으면 12월 5만↑ +10만 원 등 연속가동 구간도 적용 가능 "
                             "(단, 12월 단독과 중복 지급 아님 · or 조건)")
                if cont_amount > 0:
                    cont_desc = f"12월 단독 +{cont_amount//10000}만 원은 11월 실적과 무관하게 기본 합산 · " + cont_desc

            return {
                "next_month": next_m,
                "split": tot_split_rate,
                "total": tot_rate,
                "basis": basis,
                "cont_bonus": 0.0,
                "cont_desc": cont_desc
            }

        elif '치아' in prod or '치매' in prod or '암' in prod:
            next_m = 3.0
            split_amount = 0
            if premium >= 300000: split_amount = 1800000
            elif premium >= 200000: split_amount = 1000000
            elif premium >= 100000: split_amount = 400000
            elif premium >= 50000: split_amount = 150000
            split_rate = (split_amount / premium) if premium > 0 else 0.0
            tot_rate = next_m + split_rate
            basis = f"익월 300% + 13회차 구간 {split_amount//10000}만 원({int(split_rate*100)}%)"
            return {"next_month": next_m, "split": split_rate, "total": tot_rate, "basis": basis, "cont_bonus": 0.0, "cont_desc": ""}
        elif '채우는' in prod:
            # 시책지: THE채우는종신 7년 500 / 10년(일반심사) 1,000 / 10년(간편심사) 450 — 수록 납기만 지급
            if '7년' in term:
                return {"next_month": 3.5, "split": 1.5, "total": 5.0, "basis": "익월 350% + 13회차 150% (THE채우는종신 7년납 500%)", "cont_bonus": 0.0, "cont_desc": ""}
            if '10년' in term:
                if '간편' in prod or '간편' in (gubun or ''):
                    return {"next_month": 3.0, "split": 1.5, "total": 4.5, "basis": "익월 300% + 13회차 150% (THE채우는종신 10년납 간편 450%)", "cont_bonus": 0.0, "cont_desc": ""}
                return {"next_month": 3.0, "split": 7.0, "total": 10.0, "basis": "익월 300% + 13회차 700% (THE채우는종신 10년납 일반심사 1,000%)", "cont_bonus": 0.0, "cont_desc": ""}
            return no_life_incentive(comp_name, product_name)
        elif any(k in prod for k in ['착한', '간편고지종신']):
            # THE건강/간편/착한간편종신 — 익월 250% + 13회차 100% (기본형 제외)
            return {"next_month": 2.5, "split": 1.0, "total": 3.5, "basis": "익월 250% + 13회차 100% (THE착한간편종신 350%)", "cont_bonus": 0.0, "cont_desc": ""}
        else:
            # 11월 라이나 시책지에 이름이 없는 상품(THE건강해지는종신·전에없던초간편종신·GOLD 등) → 0원
            return no_life_incentive(comp_name, product_name)

    # 7. 미래에셋생명 (건강파트 익월 250% + 구간시상)
    elif '미래' in comp:
        if '연금' in prod:
            # 시책지: 연금액 강화형 & 10년납 & 건당 20만원↑ 익월 200% / 10만원↑ 100% / 일시납 0.5%
            #   '기본형' 변액연금은 시책지 미수록 → 0원 (v3.9.11 — 전 납기 200%로 새던 것 정정)
            if '일시납' in term or '일시납' in (gubun or ''):
                return {"next_month": 0.005, "split": 0.0, "total": 0.005, "basis": "익월 0.5% (변액연금 일시납)", "cont_bonus": 0.0, "cont_desc": ""}
            # 조견표에는 이 변액연금 한 종만 있어(구분 칸이 보종코드) '연금액 강화형' 조건을 이름으로 가릴 수 없다.
            #   → 시책지 조건(10년납·20만원↑)을 그대로 적용하고 산출근거에 조건을 적는다.
            is_enhanced = True
            if is_enhanced and '10년' in term:
                if premium >= 200000:
                    return {"next_month": 2.0, "split": 0.0, "total": 2.0, "basis": "익월 200% (연금액 강화형·10년납·20만원↑)", "cont_bonus": 0.0, "cont_desc": ""}
                if premium >= 100000:
                    return {"next_month": 1.0, "split": 0.0, "total": 1.0, "basis": "익월 100% (연금액 강화형·10년납·10만원↑)", "cont_bonus": 0.0, "cont_desc": ""}
            return no_life_incentive(comp_name, product_name)
        elif '변액' in prod and '정기' in prod:
            # 헤리티지 변액정기보험: 11월 미래에셋 시책지 미수록(변액종신·연금만) → 0원
            return no_life_incentive(comp_name, product_name)
        elif '치매' in prod or '간병' in prod:
            # M-케어 치매간병: 11월 시책지 미수록(건강보험·암치료보험만) → 0원
            return no_life_incentive(comp_name, product_name)
        elif '헤리티지' in prod and '변액' in prod:
            # 헤리티지 변액유니버셜종신 280% (익월 100% + 13회차 180%)
            return {"next_month": 1.0, "split": 1.8, "total": 2.8, "basis": "익월 100% + 13회차 180% (헤리티지 변액유니버셜종신 280%)", "cont_bonus": 0.0, "cont_desc": ""}
        elif '미담' in prod:
            return {"next_month": 2.5, "split": 0.6, "total": 3.1, "basis": "익월 250% + 13회차 60% (변액종신 미담 310%)", "cont_bonus": 0.0, "cont_desc": ""}
        elif '변액' in prod or '약속' in prod:
            return {"next_month": 1.0, "split": 2.8, "total": 3.8, "basis": "익월 100% + 13회차 280% (변액종신 미래의약속 380%)", "cont_bonus": 0.0, "cont_desc": ""}
        elif '상속' in prod or '헤리티지' in prod:
            return {"next_month": 2.0, "split": 4.5, "total": 6.5, "basis": "익월 200% + 13회차 450% (상속종신 헤리티지 650%)", "cont_bonus": 0.0, "cont_desc": ""}
        elif '치아' in prod:
            return {"next_month": 1.0, "split": 1.0, "total": 2.0, "basis": "익월 100% + 13회차 100% (치아보험 200%)", "cont_bonus": 0.0, "cont_desc": ""}
        elif '기본형' in (gubun or ''):
            # 시책지 주석: M-케어 건강 & 0세부터 건강 '기본형'은 익월 250% + 13회 150% (구간시상 대신)
            #   조견표가 '기본형, 해약환급금이없는유형'을 한 칸에 묶은 행은 구분이 갈리지 않아 구간시상으로 계산한다
            return {"next_month": 2.5, "split": 1.5, "total": 4.0, "basis": "익월 250% + 13회차 150% (M-케어 건강 기본형 400%)", "cont_bonus": 0.0, "cont_desc": ""}
        else:
            next_m = 2.5
            split_amount = 0
            if premium >= 2000000: split_amount = 35700000
            elif premium >= 1500000: split_amount = 20700000
            elif premium >= 1000000: split_amount = 10700000
            elif premium >= 700000: split_amount = 9200000
            elif premium >= 500000: split_amount = 8200000
            elif premium >= 300000: split_amount = 5700000
            elif premium >= 200000: split_amount = 3600000
            elif premium >= 100000: split_amount = 1500000
            elif premium >= 50000: split_amount = 150000
            
            split_rate = (split_amount / premium) if premium > 0 else 0.0
            tot_rate = next_m + split_rate
            basis = f"익월 250%({int(premium*next_m):,}원) + 13회차 구간시상 {split_amount//10000}만 원({int(split_rate*100)}%) = 총 {int(tot_rate*100)}%"
            return {"next_month": next_m, "split": split_rate, "total": tot_rate, "basis": basis, "cont_bonus": 0.0, "cont_desc": ""}

    # 8. KB라이프 (11월 공식 시책: 5.10.5 비갱신형 전용, 갱신형/비갱신형 구간시상 정밀 판정)
    elif 'kb' in comp:
        prod_low = product_name.replace(" ", "").lower()
        gubun_low = gubun.replace(" ", "").lower() if gubun else ""

        # 연금 / 종신 / 정기 라인업
        if '100세' in prod_low or ('든든' in prod_low and '연금' in prod_low):
            m_y = re.search(r'(\d+)\s*년', term)
            years = int(m_y.group(1)) if m_y else 10
            if years >= 10:
                return {"next_month": 2.0, "split": 5.0, "total": 7.0, "basis": "익월 200% + 13회차 500% (100세 든든 연금 10년납↑ 700%)", "cont_bonus": 0.0, "cont_desc": ""}
            else:
                return {"next_month": 2.0, "split": 0.0, "total": 2.0, "basis": "익월 200% (100세 든든 연금 5·7년납 200%)", "cont_bonus": 0.0, "cont_desc": ""}
        elif '트리플' in prod_low:
            return {"next_month": 2.0, "split": 2.0, "total": 4.0, "basis": "익월 200% + 13회차 200% (트리플레벨업 연금 400%)", "cont_bonus": 0.0, "cont_desc": ""}
        elif '경영인' in prod_low:
            return {"next_month": 1.0, "split": 1.5, "total": 2.5, "basis": "익월 100% + 13회차 150% (경영인정기Ⅲ 250%)", "cont_bonus": 0.0, "cont_desc": ""}
        elif '7년의약속' in prod_low:
            # 7년의약속 플러스 평생종신: 11월 KB 시책지 미수록(약속플러스종신만 기재) → 0원
            # ('약속플러스' 키워드보다 먼저 봐야 300% 분기로 새지 않는다)
            return no_life_incentive(comp_name, product_name)
        elif '익모기지' in prod_low:
            if '일시납' in term:
                return {"next_month": 0.005, "split": 0.0, "total": 0.005, "basis": "익월 0.5% (KB 익모기지종신 일시납)", "cont_bonus": 0.0, "cont_desc": ""}
            return {"next_month": 1.5, "split": 1.5, "total": 3.0, "basis": "익월 150% + 13회차 150% (KB 익모기지종신 체증형 300%)", "cont_bonus": 0.0, "cont_desc": ""}
        elif '리턴' in prod_low:
            # 12월 KB 시책지에는 리턴종신 요율이 표기되지 않음(환수표 '그 외 상품'에만 이름) → 11월 400%/300% 잔재 제거
            return {"next_month": 0.0, "split": 0.0, "total": 0.0,
                    "basis": "12월 KB 시책지에 리턴종신 시상 요율 미표기 — 11월 요율(400%/300%) 미적용 · 원수사 확인",
                    "cont_bonus": 0.0, "cont_desc": "", "not_listed": True}
        elif '약속플러스' in prod_low:
            return {"next_month": 3.0, "split": 0.0, "total": 3.0, "basis": "익월 300% (약속플러스종신 300%)", "cont_bonus": 0.0, "cont_desc": ""}
        elif '넥스트' in prod_low:
            # 시책지 표기 '넥스트레벨업 연금 (보증형) 익월 400%' — 미보증형은 수록 없음 (v3.9.11)
            if '미보증' in gubun_low:
                return no_life_incentive(comp_name, product_name)
            return {"next_month": 4.0, "split": 0.0, "total": 4.0, "basis": "익월 400% (넥스트레벨업 연금 보증형 — 12월 시책지 익월 400%)", "cont_bonus": 0.0, "cont_desc": ""}

        # 딱좋은 건강보험 상품군 (5.10.5, 3.10.5, 3.N.5, 딱좋은 0540, 골든라이프 간병 등)
        elif '행복한약속' not in prod_low and any(k in prod_low for k in ['딱좋은', '3.n.5', '5.10.5', '3.10.5', '0540', '골든라이프', '건강']):
            next_m = 3.0
            
            # 13회차 구간 시상금 (보험료 합산)
            gugan_amt = 0
            if premium >= 1000000: gugan_amt = 12000000
            elif premium >= 500000: gugan_amt = 8000000
            elif premium >= 400000: gugan_amt = 6800000
            elif premium >= 300000: gugan_amt = 5400000
            elif premium >= 200000: gugan_amt = 3600000
            elif premium >= 100000: gugan_amt = 1800000
            elif premium >= 50000: gugan_amt = 250000
            
            # 13회차 전략담보 시상금
            strat_amt = 0
            if premium >= 300000: strat_amt = 150000
            elif premium >= 200000: strat_amt = 100000
            elif premium >= 100000: strat_amt = 50000
            elif premium >= 50000: strat_amt = 20000
            
            # 5.10.5 및 3.10.5 상품은 비갱신형밖에 없으므로 갱신형 시상금(400%)은 전면 제외!
            is_5105 = ('5105' in prod_low or '5.10.5' in prod_low or '초경증' in prod_low or '3105' in prod_low or '3.10.5' in prod_low)
            is_renew = False
            if not is_5105:
                if '갱신' in gubun_low or '갱신형' in prod_low or '갱신' in prod_low:
                    is_renew = True
            
            renew_amt = 0
            if is_renew:
                if premium >= 300000: renew_amt = 1200000
                elif premium >= 200000: renew_amt = 800000
                elif premium >= 100000: renew_amt = 400000
                elif premium >= 50000: renew_amt = 200000
            
            tot_split_amt = gugan_amt + renew_amt + strat_amt
            split_rate = (tot_split_amt / premium) if premium > 0 else 0.0
            tot_rate = next_m + split_rate
            
            gugan_p = int(round((gugan_amt / premium) * 100)) if premium > 0 else 0
            renew_p = int(round((renew_amt / premium) * 100)) if premium > 0 else 0
            strat_p = int(round((strat_amt / premium) * 100)) if premium > 0 else 0
            
            if is_5105:
                basis = f"익월 300%({int(premium*next_m):,}원) + 13회차 구간 {gugan_amt//10000}만({gugan_p}%) + 전략담보 {strat_amt//10000}만({strat_p}%) = 총 {int(tot_rate*100)}% (5.10.5 비갱신형 전용: 갱신형 시상 제외)"
            elif is_renew:
                basis = f"익월 300%({int(premium*next_m):,}원) + 13회차 구간 {gugan_amt//10000}만({gugan_p}%) + 갱신형 {renew_amt//10000}만({renew_p}%) + 전략담보 {strat_amt//10000}만({strat_p}%) = 총 {int(tot_rate*100)}% (갱신형 기준)"
            else:
                basis = f"익월 300%({int(premium*next_m):,}원) + 13회차 구간 {gugan_amt//10000}만({gugan_p}%) + 전략담보 {strat_amt//10000}만({strat_p}%) = 총 {int(tot_rate*100)}% (비갱신형: 갱신형 시상 제외)"
            basis += " [※전략담보는 특약보험료 비율 30%↑ 또는 3만원↑일 때만]"
                
            return {
                "next_month": next_m,
                "split": split_rate,
                "total": tot_rate,
                "basis": basis,
                "cont_bonus": 0.0,
                "cont_desc": ""
            }
        else:
            # 11월 KB 시책지에 이름이 없는 상품 → 0원
            return no_life_incentive(comp_name, product_name)

    # 9. 동양생명 (12월 전단지 — 익월/13회차 동일, 월마감 하한만 20만 800% → 25만 700%로 상향, v3.9.3)
    elif '동양' in comp:
        # (1) 우리WON하는쑥쑥어린이보장보험 (어린이, 쑥쑥)
        if any(k in prod for k in ['쑥쑥', '어린이']):
            if '태아' in prod or '태아' in gubun:
                return {
                    "next_month": 0.0,
                    "split": 0.0,
                    "total": 0.0,
                    "basis": "쑥쑥어린이 태아형 시책 지급 없음",
                    "cont_bonus": 0.0,
                    "cont_desc": ""
                }
            next_m = 5.0  # 익월 500% (고정)
            
            # 하단 구간시상 (13회차): 주간마감 + 월마감 [저/무해지형 限]
            # 주간마감(12.1~18 / 12.19~31 동일): 10만↑ 800% 정률 (10만 80만, 20만 160만, 30만 240만, 50만 400만, 70만 560만)
            weekly_rate = 8.0 if premium >= 100000 else 0.0
            
            # 월마감(12.1~31): 25만↑ 700%(175만), 30만↑ 1,200%(360만, 600만, 840만, 1200만)
            #   (11월은 20만 800%였으나 12월 전단지는 하한이 25만으로 올라갔다)
            if premium >= 300000:
                monthly_rate = 12.0
            elif premium >= 250000:
                monthly_rate = 7.0
            else:
                monthly_rate = 0.0
                
            split_rate = weekly_rate + monthly_rate
            tot_rate = next_m + split_rate
            weekly_percent = int(weekly_rate * 100)
            monthly_percent = int(monthly_rate * 100)
            tot_percent = int(tot_rate * 100)
            
            if monthly_rate > 0:
                basis = f"익월 500% + 13회차 {int(split_rate*100)}%(주간 {weekly_percent}% + 월마감 {monthly_percent}%) [쑥쑥어린이 {tot_percent}%]"
            elif weekly_rate > 0:
                basis = f"익월 500% + 13회차 {weekly_percent}%(주간마감) [쑥쑥어린이 {tot_percent}%]"
            else:
                basis = "익월 500% (쑥쑥어린이 기본, 10만 미만 구간시상 제외)"
                
            return {
                "next_month": next_m,
                "split": split_rate,
                "total": tot_rate,
                "basis": basis,
                "cont_bonus": 0.0,
                "cont_desc": ""
            }

        # (2) 우리WON하는치매간병보험 & 우리WON하는보장보험 (보장, 간편보장, 건강보장)
        #  구분(형) '(보장형_평준납입형)'의 '보장' 글자 때문에 종신 알뜰플러스가 2,400% 구간시상 분기로
        #  새던 오류를 막는다. 알뜰플러스종신은 아래 (4) 분기에서 5년납 550%·7년납 600%·10년납 180%다. (v3.8.15)
        #  12월 전단지(v3.9.3): 대상상품에서 '우리WON하는암'이 빠져 '암' 키워드 제거 → 암보험은 기타 0원.
        elif any(k in prod for k in ['치매', '간병', '보장', '건강한보장']) and '알뜰' not in prod:
            is_standard = ('표준형' in prod) or ('표준형' in gubun)
            if is_standard:
                # 전단지: 치매간병 표준형은 익월 200%, 보장보험 표준형은 익월 400% (구간시상은 자/무지급형만)
                _std_nm = 2.0 if ('치매' in prod or '간병' in prod) else 4.0
                return {
                    "next_month": _std_nm,
                    "split": 0.0,
                    "total": _std_nm,
                    "basis": f"익월 {int(_std_nm*100)}% (표준형, 구간시상 제외)",
                    "cont_bonus": 0.0,
                    "cont_desc": ""
                }
            else:
                next_m = 4.0
                weekly_rate = 8.0 if premium >= 100000 else 0.0
                # 12월 월마감: 25만↑ 700%, 30만↑ 1,200% (11월 20만 800%에서 하한 상향)
                if premium >= 300000:
                    monthly_rate = 12.0
                elif premium >= 250000:
                    monthly_rate = 7.0
                else:
                    monthly_rate = 0.0
                    
                split_rate = weekly_rate + monthly_rate
                tot_rate = next_m + split_rate
                weekly_percent = int(weekly_rate * 100)
                monthly_percent = int(monthly_rate * 100)
                tot_percent = int(tot_rate * 100)
                
                if monthly_rate > 0:
                    basis = f"익월 400% + 13회차 {int(split_rate*100)}%(주간 {weekly_percent}% + 월마감 {monthly_percent}%) [무해지 {tot_percent}%]"
                elif weekly_rate > 0:
                    basis = f"익월 400% + 13회차 {weekly_percent}%(주간마감) [무해지 {tot_percent}%]"
                else:
                    basis = "익월 400% (무해지 기본, 10만 미만 구간시상 제외)"
                    
                return {
                    "next_month": next_m,
                    "split": split_rate,
                    "total": tot_rate,
                    "basis": basis,
                    "cont_bonus": 0.0,
                    "cont_desc": ""
                }

        # (3) 건강플러스종신보험
        elif '건강플러스' in prod:
            return {
                "next_month": 3.0,
                "split": 3.0,
                "total": 6.0,
                "basis": "익월 300% + 13회차 300% (건강플러스종신 600%)",
                "cont_bonus": 0.0,
                "cont_desc": ""
            }

        # (4) 우리WON하는알뜰플러스종신 / 간편알뜰플러스종신
        elif '알뜰' in prod:
            if '5년' in term:
                return {"next_month": 5.0, "split": 0.5, "total": 5.5, "basis": "익월 500% + 13회차 50% (알뜰플러스 5년납 550%)", "cont_bonus": 0.0, "cont_desc": ""}
            elif '10년' in term:
                return {"next_month": 1.8, "split": 0.0, "total": 1.8, "basis": "익월 180% (알뜰플러스 10년납 180%)", "cont_bonus": 0.0, "cont_desc": ""}
            else:
                return {"next_month": 5.0, "split": 1.0, "total": 6.0, "basis": "익월 500% + 13회차 100% (알뜰플러스 7년납 600%)", "cont_bonus": 0.0, "cont_desc": ""}

        # (5) 우리WON하는꿈나무우리아이보험
        elif '꿈나무' in prod:
            return {
                "next_month": 4.0,
                "split": 8.0,
                "total": 12.0,
                "basis": "익월 400% + 13회차 800% (꿈나무아이 무해지형 1,200%)",
                "cont_bonus": 0.0,
                "cont_desc": ""
            }

        # (6) 우리WON안심상속보험
        elif '안심상속' in prod:
            return {
                "next_month": 4.0,
                "split": 5.0,
                "total": 9.0,
                "basis": "익월 400% + 13회차 500% (안심상속 900%)",
                "cont_bonus": 0.0,
                "cont_desc": ""
            }

        # (7) 우리WON하는유니버셜종신
        elif '유니버셜' in prod:
            if '10년' in term:
                return {"next_month": 0.5, "split": 0.0, "total": 0.5, "basis": "익월 50% (유니버셜 10년납 시책제외 50%)", "cont_bonus": 0.0, "cont_desc": ""}
            else:
                return {"next_month": 0.5, "split": 1.0, "total": 1.5, "basis": "익월 50% + 13회차 100% (유니버셜종신 150%)", "cont_bonus": 0.0, "cont_desc": ""}

        # (8) VIP플러스정기보험
        elif 'vip' in prod or '정기' in prod:
            return {
                "next_month": 0.5,
                "split": 0.0,
                "total": 0.5,
                "basis": "익월 50% (VIP플러스정기 50%)",
                "cont_bonus": 0.0,
                "cont_desc": ""
            }

        else:
            return {
                "next_month": 0.0,
                "split": 0.0,
                "total": 0.0,
                "basis": "동양생명 프로모션 지급 없음 (기타상품)",
                "cont_bonus": 0.0,
                "cont_desc": ""
            }

    # 10. 푸본현대생명 (12월 시책지 — MAX원픽 5년 800%/7년 500%, 탑픽II 55세이상 신설, v3.9.0)
    elif '푸본' in comp:
        if '연금' in prod:
            if '연금다운' in prod:
                # 형(1형/2형)은 구분 칸에 적혀 있다 — 구분까지 봐야 2형(보증비용미부과형)을 0원 처리한다 (v3.9.11)
                if '2형' in prod or '미부과' in prod or '2형' in (gubun or '') or '미부과' in (gubun or ''):
                    return {"next_month": 0.0, "split": 0.0, "total": 0.0,
                            "basis": "MAX 연금다운 연금보험 2형(보증비용미부과형)은 12월 시책 없음",
                            "cont_bonus": 0.0, "cont_desc": ""}
                if '20년' in term:
                    return {"next_month": 4.0, "split": 3.0, "total": 7.0,
                            "basis": "MAX 연금다운 연금보험 20년납 총 700% (익월 400% + 13회차 300%)",
                            "cont_bonus": 0.0, "cont_desc": ""}
                return {"next_month": 3.0, "split": 3.0, "total": 6.0,
                        "basis": "MAX 연금다운 연금보험 10년납 총 600% (익월 300% + 13회차 300%)",
                        "cont_bonus": 0.0, "cont_desc": ""}
            return {"next_month": 0.0, "split": 0.0, "total": 0.0,
                    "basis": "12월 푸본현대 시책지 미수록 연금 상품 (시상 미적용 — 원수사 확인)",
                    "cont_bonus": 0.0, "cont_desc": ""}
        if '탑픽' in prod:
            # 12월: 55세미만 간편 550%(13회 일시) · 일반 460%(13회 일시) / 55세이상 간편·일반 300%(13회 일시)
            is_over55 = ('55세이상' in term) or ('55세 이상' in term)
            is_ganpyeon = ('간편' in gubun) or ('간편' in prod)
            if is_over55:
                return {"next_month": 0.0, "split": 3.0, "total": 3.0, "basis": "13회차 300% (MAX 경영인정기 탑픽Ⅱ 55세이상 · 간편/일반 동일, 익월 없음)", "cont_bonus": 0.0, "cont_desc": ""}
            if is_ganpyeon:
                return {"next_month": 0.0, "split": 5.5, "total": 5.5, "basis": "13회차 550% (MAX 경영인정기 탑픽Ⅱ 55세미만 간편가입 · 익월 없음)", "cont_bonus": 0.0, "cont_desc": ""}
            return {"next_month": 0.0, "split": 4.6, "total": 4.6, "basis": "13회차 460% (MAX 경영인정기 탑픽Ⅱ 55세미만 일반가입 · 익월 없음)", "cont_bonus": 0.0, "cont_desc": ""}
        if '스마트픽' in prod:
            return {"next_month": 3.0, "split": 6.0, "total": 9.0, "basis": "익월 300% + 13회차 600% (정기보험 스마트픽 900% · 전납기)", "cont_bonus": 0.0, "cont_desc": ""}
        if '마이픽' in prod:
            if '10년' in term or '15년' in term:
                return {"next_month": 0.0, "split": 0.0, "total": 0.0, "basis": "건강보험 마이픽 10·15년납은 시책지에 요율 미표기(지급률 상이, 공문 확인) — 확인 전 시상 0원", "cont_bonus": 0.0, "cont_desc": ""}
            return {"next_month": 3.1, "split": 6.0, "total": 9.1, "basis": "익월 310% + 13회차 600% (건강보험 마이픽 20·30년납 910%)", "cont_bonus": 0.0, "cont_desc": ""}
        if '원픽' in prod and '연금' not in prod:
            is_corp = (contract_type == "법인")
            m_term = re.search(r'(\d+)\s*년', term or "")
            term_years = int(m_term.group(1)) if m_term else None
            if term_years is not None and term_years <= 5:
                base_next = 4.1   # 익월 410%
                base_split = 3.9  # 13회차 390%
                base_basis = "원수사 800%(익월410+13회390 · 5년납)"
            elif term_years == 7:
                base_next = 2.0   # 익월 200%
                base_split = 3.0  # 13회차 300%
                base_basis = "원수사 500%(익월200+13회300 · 7년납)"
            else:
                # 시책지는 5·7년납만 명시 — 다른 납기는 원수사 시상 없음 (v3.9.11)
                return no_life_incentive(comp_name, product_name)
            sky_amount, sky_desc = get_sky_jongshin_bonus("푸본현대", prod, term, premium, is_corp=is_corp)
            sky_next = 0.0
            sky_split = 0.0
            if sky_amount > 0 and premium > 0:
                sky_rate = sky_amount / premium
                sky_next = sky_rate * 0.5
                sky_split = sky_rate * 0.5
            tot_next = base_next + sky_next
            tot_split = base_split + sky_split
            basis = base_basis
            if sky_desc:
                basis += f" + {sky_desc}"
            if term_years is not None and term_years not in (5, 7):
                basis += " (시책지는 5·7년만 명시 — 원수사 확인)"
            return {"next_month": tot_next, "split": tot_split, "total": tot_next + tot_split, "basis": basis, "cont_bonus": 0.0, "cont_desc": ""}
        else:
            # 11월 푸본현대 시책지에 이름이 없는 상품 → 0원
            return no_life_incentive(comp_name, product_name)

    # 11. KDB생명 (12월 시책지 — 연금보험 2종 / 종신보험 3종 / 건강보험 2종, v3.9.5)
    elif 'kdb' in comp:
        m_y = re.search(r'(\d+)\s*년', term)
        years = int(m_y.group(1)) if m_y else None
        is_std = ('표준' in (gubun or '')) or ('표준' in prod)

        def _kdb_dec(nm, sp, txt, pension=False):
            """12월 KDB 공통 주석 적용 — 10년납 미만 50%(연금 제외), 표준형 50% 인정."""
            mult = 1.0
            notes = []
            if not pension:
                if years is not None and years < 10:
                    mult *= 0.5
                    notes.append("10년납 미만 50% 지급")
                if is_std:
                    mult *= 0.5
                    notes.append("표준형 50% 인정")
            if notes:
                txt += " · " + " · ".join(notes)
            return {"next_month": nm * mult, "split": sp * mult, "total": (nm + sp) * mult,
                    "basis": txt, "cont_bonus": 0.0, "cont_desc": ""}

        # ── 연금보험 ──────────────────────────────────────────────
        # 반드시 종신 판정보다 먼저 본다 ('더!행복플러스UP연금'에 '행복플러스'가 들어 있음).
        if '연금' in prod or '행복드림' in prod or '행복플러스up' in prod:
            # 영리한 변액연금: 12월 연금보험 2종(행복드림·행복플러스UP)에 없는 상품 → 0원
            # ('연금3종(영리한·행복드림·행복플러스UP)' 병기 질의는 2종 요율로 계산)
            if '영리한' in prod and '3종' not in prod:
                return no_life_incentive(comp_name, product_name)
            if years is not None and years < 10:
                return _kdb_dec(1.5, 0.0, "연금보험 10년납 미만: 익월 150% (13회차 시상 없음)", pension=True)
            # 10년납 이상: 익월 350% + 조기가동 주차 추가시상(13회차)
            week_label, week_rate = resolve_kdb_pension_week_bonus()
            basis = "연금보험 10년납 이상 익월 350%"
            if week_rate > 0:
                basis += (f" + {week_label} 조기가동 추가시상 {int(round(week_rate*100))}%"
                          " (월납초회 기준·13회차 지급·10년납 이상 한정 · 연금보험 2종 공통)")
            else:
                basis += f" · 조기가동 추가시상 {week_label} 적용 없음"
            return _kdb_dec(3.5, week_rate, basis, pension=True)
        # ── 종신보험 ──────────────────────────────────────────────
        elif '행복세븐' in prod:
            # 더!행복세븐종신: 12월 종신보험 3종에 없는 상품 → 0원
            return no_life_incentive(comp_name, product_name)
        elif '행복플러스' in prod:
            return _kdb_dec(4.0, 4.0, "종신 총 800% (익월 400% + 13회차 400% · 더!행복플러스종신 10/20년 일반·간편)")
        elif '서포트100' in prod:
            is_ganpyeon = '간편' in gubun or '간편' in prod
            if '20년' in term:
                if is_ganpyeon:
                    return _kdb_dec(4.0, 4.0, "서포트100건강종신 간편심사형 20년납 총 800% (익월 400% + 13회차 400%)")
                return _kdb_dec(4.0, 6.0, "서포트100건강종신 일반형 20년납 총 1,000% (익월 400% + 13회차 600%)")
            if is_ganpyeon:
                return _kdb_dec(3.0, 2.0, "서포트100건강종신 간편심사형 10/15년납 총 500% (익월 300% + 13회차 200%)")
            return _kdb_dec(3.0, 4.0, "서포트100건강종신 일반형 10/15년납 총 700% (익월 300% + 13회차 400%)")
        elif '더블찬스' in prod:
            # 시책지 종신보험 3종은 더!행복플러스종신·서포트100건강종신·더블찬스종신Ⅱ뿐.
            #   '무심사 버팀목 종신'이 이 분기에 묶여 200%를 받던 것을 제외 (v3.9.11)
            return _kdb_dec(2.0, 0.0, "종신 익월 200% (더블찬스종신Ⅱ 5/7/10년납)")
        elif any(k in prod for k in ['라이프핏', '암만생각해도', '암보험']):
            return _kdb_dec(5.0, 7.0, "건강보험 총 1,200% (익월 500% + 13회차 700%) · 다건시상(2건100·3건150·5건↑200%)·특약10개↑ 보너스 300%는 건수·담보 조건 별도")
        else:
            # 버팀목 NEW케어보험·버팀목 치매보장·트리플찬스종신 등
            # 12월 KDB 시책지(연금 2종·종신 3종·건강 2종)에 이름이 없는 상품 → 0원
            return no_life_incentive(comp_name, product_name)

    # 12. ABL생명
    elif 'abl' in comp:
        if '더채움' in prod:
            return {"next_month": 3.0, "split": 5.0, "total": 8.0, "basis": "익월 300% + 13차월 500% (우리WON더채움종신 800%)", "cont_bonus": 0.0, "cont_desc": ""}
        elif '스테이블' in prod:
            if '7년' in term:
                return {"next_month": 3.0, "split": 2.0, "total": 5.0, "basis": "익월 300% + 13차월 200% (우리WON스테이블종신 7년납 500%)", "cont_bonus": 0.0, "cont_desc": ""}
            else:
                return {"next_month": 3.0, "split": 4.0, "total": 7.0, "basis": "익월 300% + 13차월 400% (우리WON스테이블종신 10년납 이상 700%)", "cont_bonus": 0.0, "cont_desc": ""}
        elif '드림종신iii' in prod.replace(" ", "").lower() or '드림종신Ⅲ' in prod:
            # 우리WON드림종신III: 11월 ABL 시책지 미수록(더드림종신만 기재) → 0원
            return no_life_incentive(comp_name, product_name)
        elif any(k in prod for k in ['더드림', '드림종신']):
            _dream_y = parse_term_to_years(term)
            if _dream_y == 7:
                return {"next_month": 3.0, "split": 1.5, "total": 4.5, "basis": "익월 300% + 13차월 150% (우리WON더드림종신 7년납 450%)", "cont_bonus": 0.0, "cont_desc": ""}
            elif _dream_y in (5, 10):
                return {"next_month": 2.0, "split": 0.0, "total": 2.0, "basis": "익월 200% (우리WON더드림종신 5/10년납 200%)", "cont_bonus": 0.0, "cont_desc": ""}
            else:
                return {"next_month": 1.0, "split": 0.0, "total": 1.0, "basis": "익월 100% (우리WON더드림종신 15년납 이상 100%)", "cont_bonus": 0.0, "cont_desc": ""}
        elif '더블종신' in prod:
            if '7년' in term:
                return {"next_month": 2.5, "split": 0.0, "total": 2.5, "basis": "익월 250% (우리WON더블종신 7년납 250%)", "cont_bonus": 0.0, "cont_desc": ""}
            elif '10년' in term:
                return {"next_month": 2.0, "split": 0.0, "total": 2.0, "basis": "익월 200% (우리WON더블종신 10년납 200%)", "cont_bonus": 0.0, "cont_desc": ""}
            else:
                return {"next_month": 1.0, "split": 0.0, "total": 1.0, "basis": "익월 100% (우리WON더블종신 15년납 이상 100%)", "cont_bonus": 0.0, "cont_desc": ""}
        elif any(k in prod for k in ['간편건강', '3.10.5', '건강n더보장', '케어간병', '톡톡튀는', '더담은암']):
            # 시책지: 건강/암/간병 5종은 '10년납 이상' 한정 (5년납은 수록 없음 — v3.9.11 정정)
            _y = parse_term_to_years(term)
            if _y is not None and _y < 10:
                return no_life_incentive(comp_name, product_name)
            return {"next_month": 2.5, "split": 8.0, "total": 10.5, "basis": "익월 250% + 13차월 800% (우리WON 건강/암/간병 10년납 이상 1,050%)", "cont_bonus": 0.0, "cont_desc": ""}
        elif '상속' in prod:
            return {"next_month": 2.0, "split": 2.0, "total": 4.0, "basis": "익월 200% + 13차월 200% (우리WON상속종신 전 납기 400%)", "cont_bonus": 0.0, "cont_desc": ""}
        else:
            # 우리WON세븐종신 등 11월 ABL 시책지에 이름이 없는 상품 → 0원
            return no_life_incentive(comp_name, product_name)

    # 13. 농협생명 (12월 시책지 상품별 요율 · 미수록 상품은 0원, v3.9.0)
    elif '농협' in comp:
        is_std = ('표준' in gubun) or ('표준' in prod)
        is_renew = ('갱신' in gubun) or ('갱신' in prod)

        # 투스텝NH종신 (10년 600% = 익월450+13회150 · 12년 200% = 익월150+13회50)
        if '투스텝' in prod:
            if '12년' in term:
                return {"next_month": 1.5, "split": 0.5, "total": 2.0, "basis": "익월 150% + 13회차 50% (투스텝NH종신 12년납 200%)", "cont_bonus": 0.0, "cont_desc": ""}
            if '10년' in term:
                return {"next_month": 4.5, "split": 1.5, "total": 6.0, "basis": "익월 450% + 13회차 150% (투스텝NH종신 10년납 600%)", "cont_bonus": 0.0, "cont_desc": ""}
            return no_life_incentive(comp_name, product_name)
        # 건강채움NH암종신 (스마트피 10/15년 500% · 일반피 10년 700% / 15년 600%)
        if '건강채움' in prod:
            # 구분 표기는 '스마트 페이형' — '스텝'으로 찾아 스마트페이가 일반페이 요율로 새던 것 정정 (v3.9.11)
            if '스마트' in (gubun or '') or '스마트' in prod:
                return {"next_month": 4.5, "split": 0.5, "total": 5.0, "basis": "익월 450% + 13회차 50% (건강채움NH암종신 스마트피 500%)", "cont_bonus": 0.0, "cont_desc": ""}
            if '15년' in term:
                return {"next_month": 3.8, "split": 2.2, "total": 6.0, "basis": "익월 380% + 13회차 220% (건강채움NH암종신 일반피 15년납 600%)", "cont_bonus": 0.0, "cont_desc": ""}
            if '10년' in term:
                return {"next_month": 4.5, "split": 2.5, "total": 7.0, "basis": "익월 450% + 13회차 250% (건강채움NH암종신 일반피 10년납 700%)", "cont_bonus": 0.0, "cont_desc": ""}
            return no_life_incentive(comp_name, product_name)
        # 마이초이스NH종신 (10년 500% = 익월300+13회200 · 12년 150% = 익월150 · 나머지 납기 미수록)
        if '마이초이스' in prod:
            if '10년' in term:
                return {"next_month": 3.0, "split": 2.0, "total": 5.0, "basis": "익월 300% + 13회차 200% (마이초이스NH종신 10년납 500%)", "cont_bonus": 0.0, "cont_desc": ""}
            if '12년' in term:
                return {"next_month": 1.5, "split": 0.0, "total": 1.5, "basis": "익월 150% (마이초이스NH종신 12년납 150% · 13회차 없음)", "cont_bonus": 0.0, "cont_desc": ""}
            return no_life_incentive(comp_name, product_name)
        # 건강플러스NH통합보험 (해약미지급 10년 1,700% / 15년이상 1,590%, 표준형 10년이상 200%)
        if '건강플러스' in prod:
            if is_std:
                return {"next_month": 2.0, "split": 0.0, "total": 2.0, "basis": "익월 200% (건강플러스NH통합 표준형)", "cont_bonus": 0.0, "cont_desc": ""}
            if '10년' in term:
                return {"next_month": 5.0, "split": 12.0, "total": 17.0, "basis": "익월 500% + 13회차 1,200% (건강플러스NH통합 해약미지급 10년 1,700%)", "cont_bonus": 0.0, "cont_desc": ""}
            return {"next_month": 4.9, "split": 11.0, "total": 15.9, "basis": "익월 490% + 13회차 1,100% (건강플러스NH통합 해약미지급 15년이상 1,590%)", "cont_bonus": 0.0, "cont_desc": ""}
        # NH올원더풀간병안심요양 (해약미지급 10/15/20년 800% · 30년 750% / 표준형 10/15/20년 200% · 30년 150%)
        if '간병' in prod:
            if is_std:
                if '30년' in term:
                    return {"next_month": 1.5, "split": 0.0, "total": 1.5, "basis": "익월 150% (올원더풀간병안심 표준형 30년)", "cont_bonus": 0.0, "cont_desc": ""}
                return {"next_month": 2.0, "split": 0.0, "total": 2.0, "basis": "익월 200% (올원더풀간병안심 표준형 10/15/20년)", "cont_bonus": 0.0, "cont_desc": ""}
            if '30년' in term:
                return {"next_month": 2.0, "split": 5.5, "total": 7.5, "basis": "익월 200% + 13회차 550% (올원더풀간병안심 해약미지급 30년 750%)", "cont_bonus": 0.0, "cont_desc": ""}
            return {"next_month": 4.0, "split": 4.0, "total": 8.0, "basis": "익월 400% + 13회차 400% (올원더풀간병안심 해약미지급 10/15/20년 800%)", "cont_bonus": 0.0, "cont_desc": ""}
        # NH올원더풀기억안심치매 (10/15년 900% · 20년 720%)
        if '치매' in prod:
            if '20년' in term:
                return {"next_month": 2.7, "split": 4.5, "total": 7.2, "basis": "익월 270% + 13회차 450% (기억안심치매 20년 720%)", "cont_bonus": 0.0, "cont_desc": ""}
            return {"next_month": 3.0, "split": 6.0, "total": 9.0, "basis": "익월 300% + 13회차 600% (기억안심치매 10·15년 900%)", "cont_bonus": 0.0, "cont_desc": ""}
        # 핑크케어NH건강보험 (10년납이상 750% = 익월350+13회400 · 10년미만 미수록)
        if '핑크케어' in prod:
            if '10년미만' in term:
                return no_life_incentive(comp_name, product_name)
            return {"next_month": 3.5, "split": 4.0, "total": 7.5, "basis": "익월 350% + 13회차 400% (핑크케어NH건강 10년납이상 750%)", "cont_bonus": 0.0, "cont_desc": ""}
        # 치료비안심해2NH건강 (갱신 450% · 비갱신 1,130% = 익월380+13회750)
        if '치료비안심' in prod:
            if '10년미만' in (term or ''):
                return no_life_incentive(comp_name, product_name)
            if is_renew:
                return {"next_month": 3.0, "split": 1.5, "total": 4.5, "basis": "익월 300% + 13회차 150% (치료비안심해2 갱신형 450%)", "cont_bonus": 0.0, "cont_desc": ""}
            return {"next_month": 3.8, "split": 7.5, "total": 11.3, "basis": "익월 380% + 13회차 750% (치료비안심해2 비갱신형 1,130%)", "cont_bonus": 0.0, "cont_desc": ""}
        # 백세팔팔NH건강 (갱신 500% · 비갱신 400%)
        if '백세팔팔' in prod:
            if is_renew:
                return {"next_month": 4.0, "split": 1.0, "total": 5.0, "basis": "익월 400% + 13회차 100% (백세팔팔NH건강 갱신형 500%)", "cont_bonus": 0.0, "cont_desc": ""}
            return {"next_month": 4.0, "split": 0.0, "total": 4.0, "basis": "익월 400% (백세팔팔NH건강 비갱신형 400%)", "cont_bonus": 0.0, "cont_desc": ""}
        # 9988NH건강 (10년납이상 450% = 익월50+13회400)
        if '9988' in prod:
            return {"next_month": 0.5, "split": 4.0, "total": 4.5, "basis": "익월 50% + 13회차 400% (9988NH건강 10년납이상 450%)", "cont_bonus": 0.0, "cont_desc": ""}
        # 행복한NH경영인정기 (표준형 150% · 해약일부지급 300%)
        if '경영인' in prod:
            if is_std:
                return {"next_month": 1.5, "split": 0.0, "total": 1.5, "basis": "익월 150% (행복한NH경영인정기 표준형 20년납이상)", "cont_bonus": 0.0, "cont_desc": ""}
            return {"next_month": 1.5, "split": 1.5, "total": 3.0, "basis": "익월 150% + 13회차 150% (행복한NH경영인정기 해약일부지급 300%)", "cont_bonus": 0.0, "cont_desc": ""}
        # 그 외 건강보장보험 (10년납이상 200% = 익월50+13회150)
        if '건강' in prod:
            if '10년' in term and '미만' not in term:
                return {"next_month": 0.5, "split": 1.5, "total": 2.0, "basis": "익월 50% + 13회차 150% (그 외 건강보장보험 10년납이상 200%)", "cont_bonus": 0.0, "cont_desc": ""}
            return no_life_incentive(comp_name, product_name)
        # 12월 농협 시책지에 이름이 없는 상품(스텝업700NH종신 등) → 0원
        return no_life_incentive(comp_name, product_name)

    # 14. 교보생명 (12월 시책지 기준 — 3밸런스·다시채움·실속건강·경영인·밸런스건강 11월과 동일, v3.9.0)
    elif '교보' in comp:
        # 1) (간편)3밸런스보장보험PLUS (일반/간편 동일 환산·시책)
        if '3밸런스' in prod:
            # '15년납~19년납'이 '5년' 부분일치로 5년납 제외 분기에 걸리던 오류 (v3.9.11)
            if re.match(r'^\s*5\s*년', term):
                return {"next_month": 0.0, "split": 0.0, "total": 0.0, "basis": "3밸런스 5년납: 시상 지원 제외 (0%)", "cont_bonus": 0.0, "cont_desc": ""}
            elif any(t in term for t in ['20년', '20년납']):
                return {"next_month": 2.5, "split": 4.5, "total": 7.0, "basis": "익월 250% + 13차월 450% (3밸런스보장보험PLUS 20년납 700% · 일반/간편 동일)", "cont_bonus": 0.0, "cont_desc": ""}
            else:  # 7년~15년납 (7~9년, 10~14년, 15~19년)
                return {"next_month": 2.5, "split": 4.0, "total": 6.5, "basis": "익월 250% + 13차월 400% (3밸런스보장보험PLUS 7~15년납 650% · 일반/간편 동일)", "cont_bonus": 0.0, "cont_desc": ""}

        # 2) (간편)다시채움건강종신보험 (일반/간편 동일 시책)
        elif '다시채움' in prod:
            if any(t in term for t in ['10년미만', '10년납 미만', '미만']):
                return {"next_month": 1.25, "split": 0.0, "total": 1.25, "basis": "익월 125% (다시채움 10년납 미만 125% · 일반/간편 동일 시책)", "cont_bonus": 0.0, "cont_desc": ""}
            else:
                return {"next_month": 2.5, "split": 2.5, "total": 5.0, "basis": "익월 250% + 13차월 250% (다시채움 10년납 이상 500% · 일반/간편 동일 시책)", "cont_bonus": 0.0, "cont_desc": ""}

        # 3) (간편)실속건강종신보험 (일반/간편 동일 시책)
        elif '실속건강' in prod:
            if any(t in term for t in ['10년미만', '10년납 미만', '미만']):
                return {"next_month": 0.75, "split": 0.0, "total": 0.75, "basis": "익월 75% (실속건강종신 10년납 미만 75% · 일반/간편 동일 시책)", "cont_bonus": 0.0, "cont_desc": ""}
            else:
                return {"next_month": 1.5, "split": 2.0, "total": 3.5, "basis": "익월 150% + 13차월 200% (실속건강종신[저해지] 10년납 이상 350% · 일반/간편 동일)", "cont_bonus": 0.0, "cont_desc": ""}

        # 4) (간편)경영인정기보험 (일반/간편 동일 시책)
        elif '경영인' in prod:
            return {"next_month": 2.7, "split": 2.3, "total": 5.0, "basis": "익월 270% + 13차월 230% (경영인정기 500% · 일반/간편 동일)", "cont_bonus": 0.0, "cont_desc": ""}

        # 5) (간편)밸런스건강보험 (일반/간편 동일 시책)
        elif '밸런스건강' in prod:
            return {"next_month": 2.5, "split": 0.5, "total": 3.0, "basis": "익월 250% + 13차월 50% (밸런스건강보험 10년납 이상 300% · 일반/간편 동일)", "cont_bonus": 0.0, "cont_desc": ""}

        # 6) (간편)모두지킴종신보험 (일반/간편 동일 시책 — 12월: 7년납 이상 600%)
        elif '모두지킴' in prod:
            return {"next_month": 3.0, "split": 3.0, "total": 6.0, "basis": "익월 300% + 13차월 300% (모두지킴종신 7년납이상 600% · 일반/간편 동일)", "cont_bonus": 0.0, "cont_desc": ""}

        # 7) (간편)가치더함종신보험 (12월 신상품) — 20년납 250% / 15년납 200% (모두 익월 지급)
        elif '가치더함' in prod:
            if '20년' in term:
                return {"next_month": 2.5, "split": 0.0, "total": 2.5, "basis": "익월 250% (가치더함종신 20년납 250% · 13차월 없음)", "cont_bonus": 0.0, "cont_desc": ""}
            if '15년' in term:
                return {"next_month": 2.0, "split": 0.0, "total": 2.0, "basis": "익월 200% (가치더함종신 15년납 200% · 13차월 없음)", "cont_bonus": 0.0, "cont_desc": ""}
            return no_life_incentive(comp_name, product_name)

        # 8) 그 밖의 교보 상품 (평생건강, K-실속종신, K-밸류업, 치매간병안심 등)
        #    12월 시책지에 이름이 없는 상품 → 시책 0원
        else:
            return no_life_incentive(comp_name, product_name)

    # 15. 하나생명 (12월 시책지 flyers/하나생명_12월.jpg — v3.9.3)
    #   ① 암종신 [NEW] 하나플러스건강종신보험 10/20년납: 일반 익월500%+13회250% / 간편 익월500%+13회50%
    #   ② 종신 단기납 5/7/10년: 익월 450% + 13회차 50% (12월 시책지에 15·20년납 표기 없음 → 0원)
    #   ③ 건강 전상품(하나로라이트 3.10.5·하나로누리는건강): 익월 500% + 13회차 판매활성화 1,200%(10만↑)
    #      + 릴레이 챌린지 + 연속가동(11월 5만↑ 가동 400%) → 시책지 최대 2,600%
    elif '하나' in comp:
        if '연금' in prod:
            return {"next_month": 0.0, "split": 0.0, "total": 0.0,
                    "basis": "12월 하나생명 시책지에 연금 상품 없음 (시상 미적용 — 원수사 확인)",
                    "cont_bonus": 0.0, "cont_desc": ""}
        if '플러스건강종신' in prod or ('건강종신' in prod and '플러스' in prod):
            is_ganpyeon = ('간편' in gubun) or ('간편' in prod)
            split = 0.5 if is_ganpyeon else 2.5
            return {"next_month": 5.0, "split": split, "total": 5.0 + split,
                    "basis": f"하나플러스건강종신(암종신) 10·20년납 익월 500% + 13회차 {int(split*100)}%"
                             f" ({'간편' if is_ganpyeon else '일반'}심사) = {int((5.0+split)*100)}%",
                    "cont_bonus": 0.0, "cont_desc": ""}
        if '연결된' in prod:
            m_y = re.search(r'(\d+)\s*년', term)
            t_years = int(m_y.group(1)) if m_y else 20
            if t_years in (5, 7, 10):
                return {"next_month": 4.5, "split": 0.5, "total": 5.0,
                        "basis": "THE연결된 종신 단기납 5·7·10년납 익월 450% + 13회차 50% (500%)",
                        "cont_bonus": 0.0, "cont_desc": ""}
            return {"next_month": 0.0, "split": 0.0, "total": 0.0,
                    "basis": "12월 하나 시책지에 THE연결된 종신 15·20년납 시상 없음 (단기납 5·7·10년만 표기) — 원수사 확인",
                    "cont_bonus": 0.0, "cont_desc": ""}
        if '라이트' in prod or '누리는' in prod:
            _m = re.search(r'(\d+)\s*년', term or '')
            half = ('표준' in (gubun or '')) or (_m and int(_m.group(1)) <= 10 and '갱신' not in (gubun or '') + prod)
            perf = premium // 2 if half else premium
            sales = _dec_tier_amount([(100000, 1200000), (200000, 2400000), (300000, 3600000),
                                      (500000, 6000000), (700000, 8400000)], perf)
            cont = _dec_tier_amount([(100000, 400000), (200000, 800000), (300000, 1200000),
                                     (500000, 2000000), (700000, 2800000)], perf)
            sp = (sales / premium) if premium > 0 else 0.0
            cr = (cont / premium) if premium > 0 else 0.0
            use_cont = (continuous_mode or "none").lower() != "none"
            sp_all = sp + (cr if use_cont else 0.0)
            basis = f"익월 500% + 13회차 판매활성화 {sales // 10000}만({int(round(sp * 100))}%)"
            if use_cont:
                basis += f" + 연속가동 {cont // 10000}만(11월 5만↑ 가동 시)"
            if half:
                basis += " · 표준형·10년납 이하 업적 50% 인정"
            return {"next_month": 5.0, "split": sp_all, "total": 5.0 + sp_all, "basis": basis,
                    "cont_bonus": cr,
                    "cont_desc": f"11월 5만↑ 가동 시 연속가동 +{cont // 10000}만 · 릴레이 챌린지는 11·12월 각 10만↑ + 합산 25만↑ + 특약 조건 충족 시 별도"}
        return {"next_month": 0.0, "split": 0.0, "total": 0.0,
                "basis": "12월 하나생명 시책지 미수록 상품 (시상 미적용 — 원수사 확인)",
                "cont_bonus": 0.0, "cont_desc": "", "not_listed": True}

    # 16. IM라이프 (12월 시책지 flyers/IM라이프_12월.jpg — v3.9.3)
    #    종신: 당당한인생 5년 일반300/간편200 · 7년 일반350/간편300 · 당당한인생플러스(신상품) 10년 800%(익월400+13회400)
    #    연금: 스타트·마스터 10년↑250/15년↑300 · 세이프 5·7년200/10년↑400 · 마이솔루션AI S 10년↑50/12년↑150
    #          · 트래블 5·7년100 · PlusPRO 5년100
    #    치매간병: iM Active Care 10·15년 500%(300+200) / 20·30년 1,200%(400+800)
    elif 'im' in comp or '아이엠' in comp:
        # ── 치매간병: iM Active Care 치매간병 (10·15년 500%, 20·30년 1,200%) ──
        if '치매간병' in prod or 'activecare' in prod or '마이액티브' in prod:
            if '20년' in term or '30년' in term:
                return {"next_month": 4.0, "split": 8.0, "total": 12.0, "basis": "익월 400% + 13회차 800% (iM Active Care 치매간병 20·30년 1,200%)", "cont_bonus": 0.0, "cont_desc": ""}
            return {"next_month": 3.0, "split": 2.0, "total": 5.0, "basis": "익월 300% + 13회차 200% (iM Active Care 치매간병 10·15년 500%)", "cont_bonus": 0.0, "cont_desc": ""}
        # ── 연금: 마이솔루션AI S(변액) · 트래블(변액) ──
        if '마이솔루션' in prod:
            _m = re.search(r'(\d+)\s*년', term or '')
            _y = int(_m.group(1)) if _m else 0
            if _y >= 12:
                return {"next_month": 1.5, "split": 0.0, "total": 1.5, "basis": "익월 150% (마이솔루션AI S 12년↑, 보험료 20만↑)", "cont_bonus": 0.0, "cont_desc": ""}
            return {"next_month": 0.5, "split": 0.0, "total": 0.5, "basis": "익월 50% (마이솔루션AI S 10년↑, 보험료 20만↑)", "cont_bonus": 0.0, "cont_desc": ""}
        if '트래블' in prod:
            return {"next_month": 1.0, "split": 0.0, "total": 1.0, "basis": "익월 100% (트래블 변액연금 5·7년납)", "cont_bonus": 0.0, "cont_desc": ""}
        if '세이프' in prod:
            if '10년' in term:
                return {"next_month": 3.0, "split": 1.0, "total": 4.0, "basis": "익월 300% + 13차월 100% (세이프 비변액연금 10년↑ 400%)", "cont_bonus": 0.0, "cont_desc": ""}
            return {"next_month": 2.0, "split": 0.0, "total": 2.0, "basis": "익월 200% (세이프 비변액연금 5·7년납)", "cont_bonus": 0.0, "cont_desc": ""}
        if '플러스프로' in prod or 'pluspro' in prod:
            return {"next_month": 1.0, "split": 0.0, "total": 1.0, "basis": "익월 100% (PlusPRO 연금 5년납)", "cont_bonus": 0.0, "cont_desc": ""}
        if '스타트' in prod or '마스터' in prod:
            if '15년' in term:
                return {"next_month": 3.0, "split": 0.0, "total": 3.0, "basis": "익월 300% (스타트·마스터 변액연금 15년↑)", "cont_bonus": 0.0, "cont_desc": ""}
            if '10년' in term:
                return {"next_month": 2.5, "split": 0.0, "total": 2.5, "basis": "익월 250% (스타트·마스터 변액연금 10년↑)", "cont_bonus": 0.0, "cont_desc": ""}
            return {"next_month": 1.0, "split": 0.0, "total": 1.0, "basis": "익월 100% (스타트·마스터·트래블 변액연금 5·7년납)", "cont_bonus": 0.0, "cont_desc": ""}
        # ── 종신: 당당한인생종신(5년 일반300·간편200 / 7년 일반350·간편300) · 당당한인생플러스종신(10년 800%) ──
        if '당당한' in prod:
            is_ganpyeon = ('간편' in gubun) or ('간편' in prod)
            if '플러스' in prod:
                # 신상품: 10년납 익월 400% + 13회차 400% (일반/간편 구분 없음)
                base_next, base_split = 4.0, 4.0
            elif '7년' in term:
                # 시책지: 7년납 일반 350% / 간편 300% (v3.9.11 — 간편 250% 오기 정정)
                base_next, base_split = (3.0 if is_ganpyeon else 3.5), 0.0
            else:
                base_next, base_split = (2.0 if is_ganpyeon else 3.0), 0.0
            is_corp = (contract_type == "법인")
            sky_amount, sky_desc = get_sky_jongshin_bonus("IM라이프", prod, term, premium, is_corp=is_corp)
            sky_next = 0.0
            sky_split = 0.0
            if sky_amount > 0 and premium > 0:
                sky_rate = sky_amount / premium
                sky_next = sky_rate * 0.5
                sky_split = sky_rate * 0.5
            tot_next = base_next + sky_next
            tot_split = base_split + sky_split
            basis = f"원수사 {int((base_next+base_split)*100)}%(익월{int(base_next*100)}+13회{int(base_split*100)})"
            if sky_desc:
                basis += f" + {sky_desc}"
            elif '당당한' in prod and '7년' in term:
                basis += " (12월 SKY 시상: 당당한인생 제외)"
            return {"next_month": tot_next, "split": tot_split, "total": tot_next + tot_split, "basis": basis, "cont_bonus": 0.0, "cont_desc": ""}
        # 그 밖의 IM 상품(Plus세븐UP종신·더행복한종신·든든한인생치매 등)
        # 12월 시책지에 이름이 없는 상품 → 0원
        return no_life_incentive(comp_name, product_name)

    # 17. IBK연금보험 (12월 시책 flyers/IBK연금_12월.jpg — v3.9.3)
    #   개인: 연금액평생보증 변액 5·7년 50% / 10·11년 220% / 12년↑ 260% · 평생든든 변액 50%
    #        · 하이브리드 연금저축 5·7년 30% / 10년↑ 50%
    #   법인: 평생든든 변액 50%
    elif 'ibk' in comp:
        if '평생보증' in prod:
            if '12년' in term:
                return {"next_month": 2.6, "split": 0.0, "total": 2.6, "basis": "익월 260% (연금액 평생보증받는 변액연금 12년납 이상)", "cont_bonus": 0.0, "cont_desc": ""}
            if '10년' in term or '11년' in term:
                return {"next_month": 2.2, "split": 0.0, "total": 2.2, "basis": "익월 220% (연금액 평생보증받는 변액연금 10·11년납)", "cont_bonus": 0.0, "cont_desc": ""}
            return {"next_month": 0.5, "split": 0.0, "total": 0.5, "basis": "익월 50% (연금액 평생보증받는 변액연금 5·7년납)", "cont_bonus": 0.0, "cont_desc": ""}
        if '하이브리드' in prod:
            m_y = re.search(r'(\d+)\s*년', term)
            years = int(m_y.group(1)) if m_y else 5
            if years >= 10:
                return {"next_month": 0.5, "split": 0.0, "total": 0.5, "basis": "익월 50% (IBK하이브리드 연금저축 10년납 이상)", "cont_bonus": 0.0, "cont_desc": ""}
            return {"next_month": 0.3, "split": 0.0, "total": 0.3, "basis": "익월 30% (IBK하이브리드 연금저축 5·7년납)", "cont_bonus": 0.0, "cont_desc": ""}
        if '평생든든' in prod:
            return {"next_month": 0.5, "split": 0.0, "total": 0.5, "basis": "익월 50% (평생든든 변액연금 · 개인/법인 전납기)", "cont_bonus": 0.0, "cont_desc": ""}
        # (무)IBK NEW 프리미엄 연금보험·(무)IBK 프리미엄 연금보험: 12월 시책지 미수록 → 0원
        return no_life_incentive(comp_name, product_name)

    # 18. 그 밖의 회사 · 상품 — 시책지 근거가 없으므로 0원
    return no_life_incentive(comp_name, product_name)


def calculate_life(
    company: str,
    product_name: str,
    premium: int,
    s_factor: float = 1000.0,
    term: str = "20년납",
    incentive_type: str = "전략",
    continuous_mode: str = "none",
    contract_type: str = "개인",
    gubun: str = ""
) -> Dict[str, Any]:
    comp_clean = company.replace('생명', '').replace('라이프', '').strip()
    
    conversion_rate = s_factor / 10.0
    s_grade = round(premium * (s_factor / 1000.0))
    
    next_month_rate = LIFE_RULES['next_month_rate']
    
    comp_inst_dict = LIFE_RULES.get('company_installments', {}).get(comp_clean, {})
    inst_rate = 1.32
    if isinstance(comp_inst_dict, dict):
        inst_rate = comp_inst_dict.get('default', 1.32)
        prod_lower = product_name.lower()
        for k, v in comp_inst_dict.items():
            if k != 'default' and k in prod_lower:
                inst_rate = v
                break
    elif isinstance(comp_inst_dict, (int, float)):
        inst_rate = float(comp_inst_dict)
        
    next_month_comm = round(s_grade * next_month_rate)
    if '더블업' in product_name:
        # DB생명 백년친구 더블업 암치료보장 전용 분급 수수료 (사내 규정 100% 일치)
        if '3종' in gubun or '3종' in product_name:
            # 3종 10년납: 7~12회 36%(S환산) + 13~24회 12%(2차환산 3000) + 25~36회 84%(3차환산 1560)
            installment_comm = round(s_grade * 0.36) + round(premium * 3.00 * 0.12) + round(premium * 1.56 * 0.84)
            inst_rate = round(installment_comm / s_grade, 4) if s_grade > 0 else 1.4817
        elif '20년' in term:
            # 1/2종 20년납: 7~12회 36% + 13~24회 36% + 25~36회 84% (합계 156%)
            inst_rate = 1.56
            installment_comm = round(s_grade * inst_rate)
        else:
            # 1/2종 10년납: 7~12회 36%(S환산) + 13~24회 12%(2차환산 3360) + 25~36회 84%(3차환산 1800)
            installment_comm = round(s_grade * 0.36) + round(premium * 3.36 * 0.12) + round(premium * 1.80 * 0.84)
            inst_rate = round(installment_comm / s_grade, 4) if s_grade > 0 else 1.8175
    else:
        installment_comm = round(s_grade * inst_rate)
    total_comm = next_month_comm + installment_comm
    
    inc_info = get_life_incentive(comp_clean, product_name, term, premium, incentive_type, continuous_mode, contract_type=contract_type, gubun=gubun)
    next_month_inc_rate = inc_info.get("next_month", 0.0)
    split_inc_rate = inc_info.get("split", 0.0)
    sy_inc_rate = inc_info.get("sy_split", 0.0)   # v3.9.29: 15회차 지급분(DB 더블업 SKY 건강종신 등)
    basis_desc = inc_info.get("basis", "")
    cont_bonus_rate = inc_info.get("cont_bonus", 0.0)
    cont_desc = inc_info.get("cont_desc", "")
    c1_amount = inc_info.get("c1_amount", 0)
    c2_amount = inc_info.get("c2_amount", 0)
    is_heungkuk = inc_info.get("is_heungkuk", False)
    
    next_month_inc = round(premium * next_month_inc_rate)
    split_inc = round(premium * split_inc_rate)
    sy_inc = round(premium * sy_inc_rate)
    total_inc = next_month_inc + split_inc + sy_inc
    total_inc_rate = round((next_month_inc_rate + split_inc_rate + sy_inc_rate) * 100, 1)
    
    total_next_month = next_month_comm + next_month_inc
    total_split = installment_comm + split_inc + sy_inc
    grand_total = total_comm + total_inc
    
    display_comp = company
    if not display_comp.endswith("생명") and not display_comp.endswith("라이프"):
        display_comp += "생명"
        
    return {
        "category": "생명보험",
        "company": display_comp,
        "product_name": product_name,
        "gubun": gubun,
        "term": term,
        "premium": premium,
        "s_factor": s_factor,
        "conversion_rate": conversion_rate,
        "s_grade": s_grade,
        "next_month_comm": next_month_comm,
        "next_month_comm_rate": round(next_month_rate * 100, 1),
        "installment_comm": installment_comm,
        "installment_comm_rate": round(inst_rate * 100, 1),
        "total_comm": total_comm,
        "next_month_inc": next_month_inc,
        "next_month_inc_rate": round(next_month_inc_rate * 100, 1),
        "split_inc": split_inc,
        "split_inc_rate": round(split_inc_rate * 100, 1),
        "sy_inc": sy_inc,
        "sy_inc_rate": round(sy_inc_rate * 100, 1),
        "total_inc": total_inc,
        "total_inc_rate": total_inc_rate,
        "total_next_month": total_next_month,
        "total_split": total_split,
        "grand_total": grand_total,
        "basis_desc": basis_desc,
        "cont_bonus_rate": cont_bonus_rate,
        "cont_desc": cont_desc,
        "c1_amount": c1_amount,
        "c2_amount": c2_amount,
        "is_heungkuk": is_heungkuk,
        "month_pending": inc_info.get("month_pending", False),
        "not_listed": inc_info.get("not_listed", False),
        "contract_type": contract_type or "개인",
        "continuous_mode": continuous_mode
    }


def calculate_company_for_compare(comp: str, premium: int, utterance: str, continuous_mode: str = "none") -> Dict[str, Any]:
    info = ALL_COMPANIES.get(comp, {})
    if info.get("category") == "손해보험":
        m_week = re.search(r'([1-5])\s*주차?', utterance)
        req_w = f"{m_week.group(1)}주차" if m_week else None
        return calculate_nonlife(comp, "주력보종", premium, "주력", continuous_mode, requested_week=req_w)
    else:
        candidates = find_candidate_products(comp, utterance)
        prod = candidates[0] if candidates else None
        p_name = clean_prod_short_name(prod['full_product']) if prod else info.get("default_prod", "보장성")
        gubun = match_gubun_in_text(prod, utterance) if prod else None
        if not gubun and prod and prod.get("gubuns"):
            gubun = prod["gubuns"][0]
        term = prod.get("terms", ["20년납"])[0] if prod else "20년납"
        s_factor = 1000.0
        if prod:
            item = match_master_item(prod, term, gubun or "")
            s_factor = item.get('s_factor', 1000.0)
        return calculate_life(comp, p_name, premium, s_factor=s_factor, term=term, gubun=gubun or "", continuous_mode=continuous_mode)


# 2026-12 손보 시책지의 정액 구간시상 — 요율 1개로는 표현이 안 되는 것만
LOTTE_DEC_STRAT = {"1주차": [(500000, 3000000), (300000, 1500000), (200000, 800000), (100000, 300000)],
                   "2주차": [(500000, 2500000), (300000, 1200000), (200000, 600000), (100000, 200000)],
                   "3주차": [(500000, 2000000), (300000, 900000), (200000, 400000), (100000, 100000)]}
LOTTE_DEC_DRIVER = {"1주차": [(200000, 800000), (100000, 350000), (50000, 150000)],
                    "2주차": [(200000, 600000), (100000, 250000), (50000, 100000)],
                    "3주차": [(200000, 400000), (100000, 150000), (50000, 50000)]}


def nonlife_dec_fixed_awards(comp, week, product_name, premium, incentive_type, inc_dict, split_rate, basis):
    """(13회차 시상 배수, 산출근거)를 정액 구간표 기준으로 보정한다."""
    if premium <= 0:
        return split_rate, basis
    if comp == "롯데손보" and week in LOTTE_DEC_STRAT:
        is_drv = "운전자" in product_name
        table = LOTTE_DEC_DRIVER[week] if is_drv else (LOTTE_DEC_STRAT[week] if incentive_type == "주력" else [])
        amt = next((a for th, a in table if premium >= th), 0)
        sky2 = inc_dict.get("install_sky_2nd", 0.0) if premium >= 100000 else 0.0
        label = "운전자 주차시상" if is_drv else "전략상품 기본"
        parts = ([f"{label} {amt // 10000}만원"] if amt else []) + (["2차년도 170%"] if sky2 else [])
        note = " · 얼리버드(11월 3주~12월 2주 합산 40만↑)는 합산 조건이라 제외" if week in ("1주차", "2주차") else ""
        nm = inc_dict.get("next_month_base", 1.0) + inc_dict.get("next_month_sky", 0.0)
        return amt / premium + sky2, f"익월 {round(nm * 100)}% + 13회차 " + (" + ".join(parts) or "해당 없음") + note
    if comp == "하나손보" and week == "1주차" and premium >= 50000:
        split_rate += 150000 / premium - inc_dict.get("install_main_bonus", 0.0)
        basis += " · [조기가동은 5만↑ 정액 15만원] · ※더블시상은 전월(11월)·당월(12월) 연속 가동자만"
    if comp == "DB손보" and 50000 <= premium < 100000:
        run = 100000 if week == "1주차" else 50000
        main_amt = 50000 if (incentive_type == "주력" and week != "5주차") else 0
        split_rate += (run + main_amt) / premium
        basis += f" · 5만↑ 구간: 주간가동 {run // 10000}만원" + (f" + 주력상품 {main_amt // 10000}만원" if main_amt else "")
    if comp == "DB손보" and inc_dict.get("install_sky_add"):
        basis += " · ※플래티넘FC 특별 100%는 DB손보를 3개월 연속 매월 10만원 이상 체결한 설계사만(아니면 제외)"
    return split_rate, basis


def calculate_nonlife(
    company: str,
    product_name: str,
    premium: int,
    incentive_type: str = "주력",
    continuous_mode: str = "none",
    requested_week: Optional[str] = None
) -> Dict[str, Any]:
    resolved_week, period_str, is_fallback, week_comps, target_week = resolve_nonlife_week(requested_week)

    comp_matched = "현대해상"
    for c in NONLIFE_RULES['companies']:
        if c in company or company in c:
            comp_matched = c
            break
            
    conv_rate = NONLIFE_RULES['conversion_rate']
    s_grade = round(premium * conv_rate)
    
    next_month_rate = NONLIFE_RULES['next_month_rate']
    inst_rate = NONLIFE_RULES['installment_rate']
    
    next_month_comm = round(s_grade * next_month_rate)
    if '더블업' in product_name:
        # DB생명 백년친구 더블업 암치료보장 전용 분급 수수료 (사내 규정 100% 일치)
        if '3종' in gubun or '3종' in product_name:
            # 3종 10년납: 7~12회 36%(S환산) + 13~24회 12%(2차환산 3000) + 25~36회 84%(3차환산 1560)
            installment_comm = round(s_grade * 0.36) + round(premium * 3.00 * 0.12) + round(premium * 1.56 * 0.84)
            inst_rate = round(installment_comm / s_grade, 4) if s_grade > 0 else 1.4817
        elif '20년' in term:
            # 1/2종 20년납: 7~12회 36% + 13~24회 36% + 25~36회 84% (합계 156%)
            inst_rate = 1.56
            installment_comm = round(s_grade * inst_rate)
        else:
            # 1/2종 10년납: 7~12회 36%(S환산) + 13~24회 12%(2차환산 3360) + 25~36회 84%(3차환산 1800)
            installment_comm = round(s_grade * 0.36) + round(premium * 3.36 * 0.12) + round(premium * 1.80 * 0.84)
            inst_rate = round(installment_comm / s_grade, 4) if s_grade > 0 else 1.8175
    else:
        installment_comm = round(s_grade * inst_rate)
    total_comm = next_month_comm + installment_comm
    
    comp_week_info = week_comps.get(comp_matched, {})
    comp_is_fallback = is_fallback
    comp_period = period_str
    comp_week = resolved_week
    month_pending = False

    if not comp_week_info and NONLIFE_WEEKLY_DATA.get("current_month") == "2026-12":
        # 12월 기준: 12월 시책지가 아직 없는 회사는 11월 주차로 폴백하지 않고 시상 0원 (v3.9.1)
        month_pending = True
        comp_is_fallback = True
        comp_period = f"{nonlife_month_label()} {comp_week} 시책지 대기중"
    elif not comp_week_info:
        # 해당 주차에 이 회사의 전단지가 아직 없으면 그 회사 데이터가 있는 가장 최근 주차로 폴백 (v3.8.10)
        fb_week = latest_week_with_data(up_to=target_week, company=comp_matched)
        if fb_week:
            fb_obj = NONLIFE_WEEKLY_DATA.get("weeks", {}).get(fb_week, {}) or {}
            comp_week_info = (fb_obj.get("companies", {}) or {}).get(comp_matched, {})
            comp_is_fallback = True
            comp_period = fb_obj.get("period", "")
            comp_week = fb_week
        else:
            w1_data = NONLIFE_WEEKLY_DATA.get("weeks", {}).get("1주차", {})
            comp_week_info = w1_data.get("companies", {}).get(comp_matched, {})
            comp_is_fallback = True
            comp_period = w1_data.get("period", "11.01 ~ 11.08")
            comp_week = "1주차"

    # v3.9.9: 같은 주차라도 회사별 적용기간이 다르다 — 회사 전단지에 인쇄된 기간을 우선 표기
    #         (12월 2주차: KB손보 12.07~12.13 / 한화손보 12.07~12.11)
    if not month_pending and (comp_week_info or {}).get("period"):
        comp_period = comp_week_info["period"]

    flyer_file = comp_week_info.get("flyer", ALL_COMPANIES.get(comp_matched, {}).get("flyer", f"{comp_matched}_1주.jpg"))
    inc_dict = comp_week_info.get(incentive_type, {})
    
    if month_pending:
        # 12월 손보 시책지 업로드 대기중 — 수수료만 정상 계산, 시상 0원
        flyer_file = ""
        inc_dict = {}
    elif not inc_dict:
        inc_dict = NONLIFE_RULES.get('incentives', {}).get(comp_matched, {}).get(incentive_type, {})
    if not inc_dict and not month_pending:
        inc_dict = NONLIFE_RULES.get('incentives', {}).get('현대해상', {}).get('주력', {})

    # v3.9.9: 회사별 '10만원 미만' 최소 구간 — 전단지의 10만↑ 요건 때문에 10만 미만 단건은 기본 요율만
    if not month_pending and premium < 100000 and (comp_week_info or {}).get("below_100k"):
        inc_dict = comp_week_info["below_100k"]
        
    if month_pending:
        next_month_inc_rate = 0.0
        split_inc_rate = 0.0
        basis_desc = "[12월 손보 시책지 업로드 대기중 · 시상 0원] 업로드 시 자동 반영"
        cont_bonus_rate = 0.0
        cont_desc = ""
    else:
        next_month_inc_rate = inc_dict.get('next_month_base', 1.0) + inc_dict.get('next_month_sky', 2.6)
        split_inc_rate = (
            inc_dict.get('install_week_bonus', 0.0) +
            inc_dict.get('install_main_bonus', 0.0) +
            inc_dict.get('install_sky_2nd', 0.0) +
            inc_dict.get('install_sky_add', 0.0)
        )
        basis_desc = inc_dict.get('basis', '')
        cont_bonus_rate = inc_dict.get('cont_bonus_rate', 0.0)
        cont_desc = inc_dict.get('cont_desc', '')
    
    if not month_pending and NONLIFE_WEEKLY_DATA.get("current_month") == "2026-12":
        split_inc_rate, basis_desc = nonlife_dec_fixed_awards(
            comp_matched, comp_week, product_name, premium, incentive_type, inc_dict, split_inc_rate, basis_desc)

    include_cont = (continuous_mode != "none" and continuous_mode != "")
    if include_cont and cont_bonus_rate > 0:
        split_inc_rate += cont_bonus_rate
        basis_desc += f" [전월 연속가동 +{int(round(cont_bonus_rate*100))}% 합산]"
        
    next_month_inc = round(premium * next_month_inc_rate)
    split_inc = round(premium * split_inc_rate)
    total_inc = next_month_inc + split_inc
    total_inc_rate = round((next_month_inc_rate + split_inc_rate) * 100, 1)
    
    total_next_month = next_month_comm + next_month_inc
    total_split = installment_comm + split_inc
    grand_total = total_comm + total_inc
    
    full_comp_name = comp_matched
    if not full_comp_name.endswith("해상") and not full_comp_name.endswith("손보") and not full_comp_name.endswith("화재"):
        full_comp_name += "화재"
        
    return {
        "category": "손해보험",
        "company": full_comp_name,
        "product_name": product_name,
        "term": "장기보장성",
        "premium": premium,
        "s_factor": 920.0,
        "conversion_rate": 92.0,
        "s_grade": s_grade,
        "next_month_comm": next_month_comm,
        "next_month_comm_rate": round(next_month_rate * 100, 1),
        "installment_comm": installment_comm,
        "installment_comm_rate": round(inst_rate * 100, 1),
        "total_comm": total_comm,
        "next_month_inc": next_month_inc,
        "next_month_inc_rate": round(next_month_inc_rate * 100, 1),
        "split_inc": split_inc,
        "split_inc_rate": round(split_inc_rate * 100, 1),
        "total_inc": total_inc,
        "total_inc_rate": total_inc_rate,
        "total_next_month": total_next_month,
        "total_split": total_split,
        "grand_total": grand_total,
        "basis_desc": basis_desc,
        "cont_bonus_rate": cont_bonus_rate,
        "cont_desc": cont_desc,
        "is_heungkuk": False,
        "incentive_type": incentive_type,
        "continuous_mode": continuous_mode,
        "week": comp_week,
        "period": comp_period,
        "is_fallback": comp_is_fallback,
        "target_week": target_week,
        "month_pending": month_pending,
        "flyer": flyer_file
    }


# ==========================================
# 2. 시책지 원본 매핑 및 검색 (KB라이프, 신한라이프 등 완벽 수정)
# ==========================================
FLYER_MAP = {
    "신한라이프": "신한라이프_건강_12월.jpg",
    "신한생명": "신한라이프_건강_12월.jpg",
    "신한": "신한라이프_건강_12월.jpg",
    "KB라이프": "KB라이프_12월.jpg",
    "KB생명": "KB라이프_12월.jpg",
    "케이비라이프": "KB라이프_12월.jpg",
    "케이비생명": "KB라이프_12월.jpg",
    "라이나생명": "라이나생명_12월.jpg",
    "라이나": "라이나생명_12월.jpg",
    "한화생명": "한화생명_12월.jpg",
    "한화": "한화생명_12월.jpg",
    "흥국생명": "흥국생명_12월.jpg",
    "흥국": "흥국생명_12월.jpg",
    "DB생명": "DB생명_12월.jpg",
    "동부생명": "DB생명_12월.jpg",
    "디비생명": "DB생명_12월.jpg",
    "DB손해보험": "DB손보_12월_5주차.png",
    "DB손보": "DB손보_12월_5주차.png",
    "디비손보": "DB손보_12월_5주차.png",
    "디비": "DB손보_12월_5주차.png",
    "현대해상": "현대해상_12월_5주차.png",
    "현대": "현대해상_12월_5주차.png",
    "KB손보": "KB손보_12월_5주차.jpg",
    "KB손해보험": "KB손보_12월_5주차.jpg",
    "한화손보": "한화손보_12월_5주차.jpg",
    "한화손해보험": "한화손보_12월_5주차.jpg",
    "메리츠": "메리츠_12월_5주차.png",
    "메리츠화재": "메리츠_12월_5주차.png",
    "동양생명": "동양생명_12월.jpg",
    "동양": "동양생명_12월.jpg",
    "교보생명": "교보생명_12월.jpg",
    "교보": "교보생명_12월.jpg",
    "농협생명": "농협생명_12월.jpg",
    "농협": "농협생명_12월.jpg",
    "KDB생명": "KDB생명_12월.jpg",
    "KDB": "KDB생명_12월.jpg",
    "푸본현대": "푸본현대_12월.jpg",
    "푸본": "푸본현대_12월.jpg",
    "미래에셋": "미래에셋_12월.jpg",
    "미래": "미래에셋_12월.jpg",
    "메트라이프": "메트라이프_12월.jpg",
    "메트": "메트라이프_12월.jpg",
    "ABL생명": "ABL생명_12월.jpg",
    "ABL": "ABL생명_12월.jpg",
    "하나생명": "하나생명_12월.jpg",
    "IBK연금": "IBK연금_12월.jpg",
    "IM라이프": "IM라이프_12월.jpg",
    "롯데손보": "롯데손보_12월_5주차.png",
    "롯데": "롯데손보_12월_5주차.png",
    "하나손보": "하나손보_12월_1주차.jpg",
    "하나손해보험": "하나손보_12월_1주차.jpg",
    "농협손보": "농협손보_12월_1주차.jpg",
    "농협손해보험": "농협손보_12월_1주차.jpg",
    "흥국화재": "흥국화재_12월_5주차.jpg",
    "SKY": "SKY_12월.jpg",
    "스카이블루에셋": "SKY_12월.jpg",
    "SKY시상": "SKY_12월.jpg"
}

def _comp_alias_key(name: str) -> str:
    """회사명 표기 차이 흡수용 키 — '한화손해보험'과 '한화손보'를 같은 회사로 본다 (v3.8.12)."""
    return name.replace(" ", "").lower().replace("손해보험", "손보")


# 12월 시책지 미등록 회사 판별 (v3.9.1)
_NONLIFE_NAME_ALIASES = [
    ('현대', '현대해상'), ('디비손', 'DB손해보험'), ('db손', 'DB손해보험'),
    ('동부화재', 'DB손해보험'), ('동부손보', 'DB손해보험'),
    ('kb손', 'KB손해보험'), ('케이비손', 'KB손해보험'),
    ('한화손', '한화손해보험'), ('메리츠', '메리츠'), ('롯데손', '롯데손해보험'),
    ('롯데화재', '롯데손해보험'), ('흥국화재', '흥국화재'),
    ('농협손', '농협손해보험'), ('하나손', '하나손해보험'),
]


def nonlife_company_display_name(comp_name: str) -> Optional[str]:
    """손해보험사로 보이는 이름이면 정식 표기명을 돌려준다."""
    c = _norm_company(comp_name)
    if not c:
        return None
    for key, disp in _NONLIFE_NAME_ALIASES:
        if _norm_company(key) in c:
            return disp
    if any(k in c for k in ('손보', '손해보험', '화재')):
        return comp_name
    return None


def dec_nonlife_weeks() -> Dict[str, Any]:
    """12월 손보 주차 데이터(main.py 안에서 한 곳으로 모은다) (v3.9.4)."""
    return (((NONLIFE_WEEKLY_DATA.get("months") or {}).get("2026-12") or {}).get("weeks") or {})


def has_nonlife_dec_company(comp_name: str) -> bool:
    """12월 주차 데이터에 '그 손보사'의 전단지가 실제로 올라왔는지 (v3.9.4).

    v3.9.1의 has_nonlife_dec_data()는 12월에 1개 사라도 올라오면 True가 되어,
    한화손보가 올라온 순간 나머지 8개 사까지 '대기중'이 풀려 11월 전단지가 서빙되는 문제가 있었다.
    회사 단위로 판단한다.
    """
    disp = nonlife_company_display_name(comp_name) or comp_name
    ali = _comp_alias_key(disp)
    for w_obj in (dec_nonlife_weeks() or {}).values():
        for c, info in (((w_obj or {}).get("companies") or {})).items():
            if _comp_alias_key(c) == ali or c in disp or disp in c:
                if (info or {}).get("flyer") or any(k in (info or {}) for k in ("주력", "일반")):
                    return True
    return False


def dec_flyer_pending_name(comp_name: str) -> Optional[str]:
    """12월 시책지가 아직 없는 회사 — 11월 전단지를 대신 띄우지 않는다 (v3.9.1 / 회사 단위 판정 v3.9.4).

    반환값: 안내에 쓸 정식 회사명. 12월 시책지가 있는 회사(또는 SKY 본사)는 None.
    """
    c = _norm_company(comp_name)
    if not c:
        return None
    if 'sky' in c or '스카이' in c:
        return None
    # 1) 손보사 이름은 그 회사의 12월 주차 데이터가 올라오기 전까지 대기중
    if any(k in c for k in ('손보', '손해보험', '화재')):
        if nonlife_december_mode() and not has_nonlife_dec_company(comp_name):
            return nonlife_company_display_name(comp_name) or comp_name
        return None
    # 2) 12월 시책지가 올라온 생보사는 그대로 서빙 (푸본현대가 '현대'로 잡히지 않게 먼저 확인)
    if is_dec_life_flyer_registered(c):
        return None
    # 3) 나머지 손보사 표기(현대·메리츠·롯데 등)
    nonlife_name = nonlife_company_display_name(comp_name)
    if nonlife_name:
        if nonlife_december_mode() and not has_nonlife_dec_company(comp_name):
            return nonlife_name
        return None
    # 4) 12월 시책지 미업로드 생보사
    return dec_pending_company_name(c)


def find_flyer(comp_name: str, week: Optional[str] = None) -> Tuple[str, str]:
    # 0. 12월 시책지 미등록 회사 — 11월 전단지를 대신 보여주지 않는다 (v3.9.1)
    #    (파일명이 빈 문자열이면 build_flyer_response/view_flyer_html이 '12월 시책지 미등록' 안내를 낸다)
    pending_name = dec_flyer_pending_name(comp_name)
    if pending_name:
        return pending_name, ""

    c_norm = comp_name.replace(" ", "").lower()
    c_alias = _comp_alias_key(comp_name)

    # 1. 주차별 손보 전단지 우선 확인 (week 지정 또는 자동 활성 주차)
    resolved_week, _, _, week_comps, target_week = resolve_nonlife_week(week)
    for c in week_comps:
        if c in comp_name or comp_name in c or c.replace(" ", "").lower() in c_norm or c_norm in c.replace(" ", "").lower() or _comp_alias_key(c) == c_alias:
            fn = week_comps[c].get("flyer")
            if fn:
                return c, fn

    # 1-b. 12월 기준: 그 주차 시책지가 아직 없는 손보사는 이전 주차 전단지를 '그 주차 시책지'처럼 띄우지 않는다 (v3.9.13)
    #      (계산 카드가 '시책지 대기중 · 0원'인데 전단지 화면만 지난 주차 이미지를 보여 주던 것을 맞춘다.
    #       지난 주차 전단지는 '2주차 메리츠 시책지'처럼 주차를 지정하면 그대로 볼 수 있다.)
    _pending_nonlife = nonlife_company_display_name(comp_name)
    if (nonlife_december_mode() and _pending_nonlife and not is_dec_life_flyer_registered(comp_name)
            and (week is None or week == target_week)):
        return _pending_nonlife, ""

    # 1-c. 계산에 쓰인 주차에 이 회사 전단지가 없으면, 그 회사 전단지가 있는 가장 최근 주차로 폴백 (v3.8.10)
    #      12월 기준에서는 12월 주차 안에서만 찾는다 — 11월 전단지를 12월 화면에 띄우지 않는다 (v3.9.4)
    _weeks_data = dec_nonlife_weeks() if nonlife_december_mode() else (NONLIFE_WEEKLY_DATA.get("weeks", {}) or {})
    _ceiling = week_index(target_week) if week_index(target_week) >= 0 else len(WEEK_LABELS)
    _order = sorted([w for w in _weeks_data if week_index(w) >= 0], key=week_index, reverse=True)
    for _wk in [w for w in _order if week_index(w) <= _ceiling]:
        _comps = (_weeks_data.get(_wk) or {}).get("companies", {}) or {}
        for c in _comps:
            if c in comp_name or comp_name in c or c.replace(" ", "").lower() in c_norm or c_norm in c.replace(" ", "").lower() or _comp_alias_key(c) == c_alias:
                fn = _comps[c].get("flyer")
                if fn:
                    return c, fn

    if "kb생명" in c_norm or "kb라이프" in c_norm or "케이비생명" in c_norm or "케이비라이프" in c_norm:
        return "KB라이프", "KB라이프_12월.jpg"
    if "신한생명" in c_norm or "신한라이프" in c_norm or c_norm == "신한":
        return "신한라이프", "신한라이프_건강_12월.jpg"
    if "kb손" in c_norm:
        return "KB손해보험", "KB손보_12월_5주차.jpg"
    if "kdb" in c_norm:
        return "KDB생명", "KDB생명_12월.jpg"
    if "db생명" in c_norm or "동부생명" in c_norm or "디비생명" in c_norm:
        return "DB생명", "DB생명_12월.jpg"
    if "db손" in c_norm or "동부화재" in c_norm or "디비손" in c_norm:
        return "DB손해보험", "DB손보_12월_5주차.png"
    if "흥국생명" in c_norm:
        return "흥국생명", "흥국생명_12월.jpg"
    if "흥국화재" in c_norm:
        return "흥국화재", "흥국화재_12월_5주차.jpg"
    if "한화생명" in c_norm:
        return "한화생명", "한화생명_12월.jpg"
    if "한화손" in c_norm:
        return "한화손해보험", "한화손보_12월_5주차.jpg"
    if "미래" in c_norm:
        return "미래에셋", "미래에셋_12월.jpg"
    if "라이나" in c_norm:
        return "라이나생명", "라이나생명_12월.jpg"
    if "메트" in c_norm:
        return "메트라이프", "메트라이프_12월.jpg"

    for k, v in FLYER_MAP.items():
        if k == comp_name or k.replace(" ", "").lower() == c_norm:
            return k, v
            
    sorted_keys = sorted(FLYER_MAP.keys(), key=lambda x: len(x), reverse=True)
    for k in sorted_keys:
        if k in comp_name or comp_name in k:
            return k, FLYER_MAP[k]
            
    return comp_name, "SKY_12월.jpg"


def build_pending_flyer_response(comp_name: str, week: Optional[str] = None) -> Dict[str, Any]:
    """12월 시책지가 없는 회사 — 11월 전단지 대신 '12월 시책지 미등록' 안내 (v3.9.1)."""
    is_nonlife = bool(nonlife_company_display_name(comp_name))
    week_txt = f" {week}" if week else ""
    if is_nonlife:
        nl = nonlife_month_label()
        text = (
            f"📑 {comp_name} {nl}{week_txt} 시책지 대기중\n\n"
            f"{nl} 손해보험 시책지가 아직 업로드되지 않았습니다.\n"
            "11월 주차 시책지는 12월 기준이 아니므로 안내하지 않습니다.\n\n"
            "• 지금은 수수료(92% 환산)만 정상 계산되고 시상은 0원입니다.\n"
            "• [12월 손보 시책지 업로드 대기중 · 업로드 시 자동 반영]"
        )
    else:
        text = (
            f"📑 {comp_name} 12월 시책지 미등록\n\n"
            "12월 원수사 시책지가 아직 업로드되지 않았습니다.\n"
            "11월 시책지는 12월 기준이 아니므로 안내하지 않습니다.\n\n"
            "• 지금은 수수료(S환산·분급)만 정상 계산되고 원수사 시상은 0원(대기중)입니다.\n"
            "• SKY 본사 12월 시상 대상 상품이면 그 부분만 계산됩니다.\n"
            "• 12월 시책지가 올라오는 대로 자동 반영됩니다."
        )
    return {
        "version": "2.0",
        "template": {
            "outputs": [{"simpleText": {"text": text}}],
            "quickReplies": with_top10_quick([
                {"messageText": "사용법", "action": "message", "label": "💡 사용법 (회사 상품 금액)"},
                {"messageText": f"{comp_name} 20만원", "action": "message", "label": f"{comp_name} 20만 계산"},
                {"messageText": "SKY 시책지", "action": "message", "label": "📑 SKY 12월 시책지"},
            ])
        }
    }


def build_flyer_response(comp_name: str, week: Optional[str] = None) -> Dict[str, Any]:
    matched_k, filename = find_flyer(comp_name, week=week)
    if not filename:
        return build_pending_flyer_response(matched_k, week=week)
    encoded_comp = urllib.parse.quote(matched_k)
    encoded_filename = urllib.parse.quote(filename)
    week_param = f"?week={urllib.parse.quote(week)}" if week else ""
    flyer_url = f"https://skyblue-kakao-bot.onrender.com/flyer/{encoded_comp}{week_param}"
    img_url = f"https://skyblue-kakao-bot.onrender.com/flyer-img/{encoded_filename}"
    
    month_label = "12월" if "_12월" in filename else "11월"
    return {
        "version": "2.0",
        "template": {
            "outputs": [
                {
                    "basicCard": {
                        "title": f"📑 {matched_k} {month_label} 공식 시책지",
                        "description": "아래 [시책지 원본 열기]를 누르시면 고화질로 확대해 보실 수 있습니다.",
                        "thumbnail": {
                            "imageUrl": img_url
                        },
                        "buttons": [
                            {
                                "action": "webLink",
                                "label": "🔍 시책지 원본 열기",
                                "webLinkUrl": flyer_url
                            }
                        ]
                    }
                }
            ],
            "quickReplies": with_top10_quick([
                {"messageText": "사용법", "action": "message", "label": "💡 사용법 (회사 상품 금액)"},
                {"messageText": f"{matched_k} 10만원", "action": "message", "label": f"{matched_k} 10만 계산"},
                {"messageText": f"{matched_k} 20만원", "action": "message", "label": f"{matched_k} 20만 계산"},
                {"messageText": "도움말", "action": "message", "label": "💡 도움말"}
            ])
        }
    }


# ==========================================
# 3. 대화형 되묻기 인터랙션 (회사만 / 금액누락 / 생보사 납기질의 / 흥국연속질의)
# ==========================================
def get_suggested_terms_for_life(comp: str, prod_name: str) -> List[str]:
    """생보사 상품별 최적화된 추천 납기 목록 생성 (사용자 지시: 납기 질의 및 메트라이프 납기별 차이 완벽 지원)"""
    c = comp.replace("생명", "").replace("라이프", "").strip()
    p = prod_name.replace(" ", "").lower()
    
    if c == "메트" or "달러" in p or "백만인" in p:
        return ["5년납(250%)", "7년납(400%)", "10년납(400%)", "15년납", "20년납"]
    elif "라이나" in c and ("종신" in p or "채우는" in p):
        return ["10년납 일반(950%)", "10년납 간편(450%)", "7년납(500%)", "착한간편종신(350%)"]
    elif "건강더한" in p:
        return ["7년납", "10년납", "15년납", "20년납"]
    elif "하나로" in p:
        return ["10년납", "15년납(법인시상)", "20년납"]
    elif "원픽" in p:
        return ["5년납", "7년납(법인시상)", "20년납"]
    elif "당당한" in p:
        return ["5년납", "7년납(법인시상)", "20년납"]
    elif "필요할때" in p:
        return ["10년납", "12년납", "15년납", "20년납"]
    elif "알행플" in p or "알행종" in p:
        return ["7년납(SKY시상)", "10년납(SKY시상)", "15년납", "20년납"]
    elif "쑥쑥" in p or "어린이" in p:
        return ["15년납", "20년납", "30년납"]
    elif "연금" in p:
        return ["10년납", "15년납", "20년납", "전기납"]
    elif "오튼튼" in p or "다사랑" in p or "3.10.5" in p:
        return ["10년납", "15년납", "20년납", "30년납"]
    elif "리턴100" in p:
        return ["10년납", "15년납", "20년납"]
    else:
        return ["10년납", "15년납", "20년납", "30년납"]


BRAND_PREFIXES = [
    r'^백년친구\s*',
    r'^우리WON하는\s*',
    r'^우리WON\s*',
    r'^골든라이프\s*',
    r'^iM\s*',
    r'^NH올원\s*',
    r'^NH\s*',
    r'^KB\s*',
    r'^K-\s*',
    r'^교보\(간편\)\s*',
    r'^교보\s*',
]

def make_similar_btn_label(num: int, prod_name: str) -> str:
    if ('더블업' in prod_name or '더블암' in prod_name) and '암치료' in prod_name:
        return f"{num}. 더블암보장"
    p = prod_name
    for bp in BRAND_PREFIXES:
        p = re.sub(bp, '', p)
    p = re.sub(r'\(간편포함\)', '', p).strip()
    p = re.sub(r'\(보증비용부과형\)', '', p).strip()
    p = re.sub(r'\(해약환급금 일부지급형\)', '', p).strip()
    p = re.sub(r'\(해지환급금일부지급형\)', '', p).strip()
    label = f"{num}. {p}"
    if len(label) > 13:
        m = re.search(r'\((.*?)\)$', label)
        if m:
            type_str = m.group(1)
            base = re.sub(r'\s*\(.*?\)$', '', label)
            avail = 13 - len(f"({type_str})") - 1
            if avail > 3:
                label = f"{base[:avail]}…({type_str})"
            else:
                label = label[:12] + "…"
        else:
            label = label[:12] + "…"
    return label

def continuous_phrase(mode: str) -> str:
    """연속시상 선택을 되묻기 버튼 문구에 그대로 이어붙일 문구 (v3.8.9)"""
    m = (mode or "none").lower()
    if m in ("c2", "핑크"):
        return "핑크멤버스 포함"
    if m in ("c1", "10-11", "11-12"):
        return "11-12월 연속포함"
    if "both" in m or "all" in m or m in ("full", "true"):
        return "풀연속포함"
    return ""


def build_ask_similar_product_response(comp: str, candidates: list, premium: int, term: str = "", gubun: str = "", continuous_mode: str = "none") -> dict:
    prem_man = premium // 10000
    prem_str = f"{prem_man}만원" if prem_man > 0 else f"{premium:,}원"
    cont_phrase = continuous_phrase(continuous_mode)

    quick_replies = []
    for i, c in enumerate(candidates[:6]):
        short_name = clean_prod_short_name(c['full_product'])
        btn_label = make_similar_btn_label(i+1, short_name)
        c_comp = c.get('company') or comp
        msg_parts = [c_comp, short_name]
        if gubun: msg_parts.append(gubun)
        if term: msg_parts.append(term)
        msg_parts.append(prem_str)
        if cont_phrase: msg_parts.append(cont_phrase)
        quick_replies.append({
            "messageText": " ".join(msg_parts),
            "action": "message",
            "label": btn_label
        })
    quick_replies.append({"messageText": "도움말", "action": "message", "label": "💡 사용법"})

    # 여러 회사가 섞여 있으면 회사명을 함께 표기
    has_diff_comps = len({c.get('company', comp) for c in candidates}) > 1
    if has_diff_comps:
        prod_list_text = "\n".join([
            f"{i+1}. [{c.get('company', '')}] " + ("더블암보장" if ('더블업' in c['full_product'] and '암치료' in c['full_product']) else clean_prod_short_name(c['full_product']))
            for i, c in enumerate(candidates[:6])
        ])
        title_head = "🔍 상품 선택"
    else:
        prod_list_text = "\n".join([
            f"{i+1}. " + ("더블암보장" if ('더블업' in c['full_product'] and '암치료' in c['full_product']) else clean_prod_short_name(c['full_product']))
            for i, c in enumerate(candidates[:6])
        ])
        title_head = f"🔍 {comp}"

    return {
        "version": "2.0",
        "template": {
            "outputs": [
                {
                    "simpleText": {
                        "text": f"{title_head} ({prem_str})\n\n유사한 상품이 여러 개 있습니다. 어떤 상품으로 계산해 드릴까요?\n\n{prod_list_text}\n\n원하시는 상품 버튼을 눌러주세요!"
                    }
                }
            ],
            "quickReplies": with_top10_quick(quick_replies)
        }
    }

def build_ask_gubun_response(comp: str, prod_group: dict, premium: int, term: str = "", continuous_mode: str = "none") -> dict:
    if term and term.strip() == '-':
        term = ""  # 조견표 납기 칸이 '-'인 상품은 버튼 문구에 '-'를 남기지 않는다 (v3.9.11)
    prem_man = premium // 10000
    prem_str = f"{prem_man}만원" if prem_man > 0 else f"{premium:,}원"
    prod_name = clean_prod_short_name(prod_group['full_product'])
    cont_phrase = continuous_phrase(continuous_mode)

    quick_replies = []
    for g in prod_group['gubuns'][:6]:
        btn_label = g
        if len(btn_label) > 13:
            btn_label = btn_label[:12] + "…"
        msg_parts = [comp, prod_name, g]
        if term: msg_parts.append(term)
        msg_parts.append(prem_str)
        if cont_phrase: msg_parts.append(cont_phrase)
        quick_replies.append({
            "messageText": " ".join(msg_parts),
            "action": "message",
            "label": btn_label
        })
    quick_replies.append({"messageText": "도움말", "action": "message", "label": "💡 사용법"})

    is_kb_health = ('kb' in comp.lower() and ('딱좋은' in prod_name or '건강' in prod_name))
    if is_kb_health:
        info_text = (
            f"📋 {comp} · {prod_name} ({prem_str})\n\n"
            f"이 상품은 갱신형 여부('종')에 따라 갱신형 시상금(+400%) 및 환산 성적이 다릅니다. 어떤 구분을 적용할까요?\n\n"
            f"• 비갱신형 (해약환급금 미지급형)\n"
            f"• 갱신형\n\n"
            f"원하시는 구분 버튼을 눌러주세요!"
        )
    else:
        gubun_list_text = "\n".join([f"• {g}" for g in prod_group['gubuns'][:6]])
        info_text = (
            f"📋 {comp} · {prod_name} ({prem_str})\n\n"
            f"이 상품은 가입 유형('종')에 따라 환산 성적이 다릅니다. 어떤 구분을 적용할까요?\n\n"
            f"{gubun_list_text}\n\n"
            f"원하시는 구분 버튼을 눌러주세요!"
        )

    return {
        "version": "2.0",
        "template": {
            "outputs": [
                {
                    "simpleText": {
                        "text": info_text
                    }
                }
            ],
            "quickReplies": with_top10_quick(quick_replies)
        }
    }

def build_ask_term_response(comp: str, prod_name: str, premium: int, terms: List[str], gubun: str = "", invalid_term: Optional[str] = None, continuous_mode: str = "none") -> Dict[str, Any]:
    prem_man = premium // 10000
    prem_str = f"{prem_man}만원" if prem_man > 0 else f"{premium:,}원"
    clean_prod = clean_prod_short_name(prod_name)
    cont_phrase = continuous_phrase(continuous_mode)
    
    quick_replies = []
    terms = [t for t in terms if t] or ['10년납']
    # 조견표 납기 칸이 '-'뿐인 상품 외에는 '-' 버튼을 내밀지 않는다 (눌러도 빈 발화가 되어 루프가 난다 — v3.9.11)
    _real_terms = [t for t in terms if t.strip() != '-']
    if _real_terms:
        terms = _real_terms
    for t in terms[:8]:
        clean_t = re.sub(r'\(.*?\)', '', t).strip()
        btn_label = clean_t
        if len(btn_label) > 13:
            btn_label = btn_label[:12] + "…"
        msg_parts = [comp, clean_prod]
        if gubun: msg_parts.append(gubun)
        msg_parts.append(prem_str)
        # 버튼 문구에는 조견표 원문 납기를 그대로 실어 다시 눌러도 같은 납기로 매칭되게 한다 (v3.8.9)
        msg_parts.append(t if t else clean_t)
        if cont_phrase: msg_parts.append(cont_phrase)
        quick_replies.append({
            "messageText": " ".join(msg_parts),
            "action": "message",
            "label": btn_label
        })
    quick_replies.append({"messageText": "도움말", "action": "message", "label": "💡 사용법 안내"})
    
    gubun_str = f" · {gubun}" if gubun else ""
    cont_str = f"\n🔥 연속시상 조건({cont_phrase})이 함께 적용됩니다." if cont_phrase else ""
    term_like = any(re.search(r'\d+\s*년|전기납|\d+\s*세', t) for t in terms)
    if invalid_term:
        guide_text = f"⚠️ {comp} · {clean_prod}{gubun_str} ({prem_str})\n\n해당 상품은 '{invalid_term}'이(가) 조견표에 없습니다.\n\n아래 실제 납기 버튼을 누르시면 해당 납기로 즉시 계산됩니다!"
    elif term_like:
        guide_text = f"📋 {comp} · {clean_prod}{gubun_str} ({prem_str})\n\n생명보험사는 납입기간(*년납)에 따라 S환산 성적과 시상률이 다릅니다. 몇 년납으로 계산해 드릴까요?\n\n원하시는 납기 버튼을 누르시거나 직접 입력해 주세요!{cont_str}"
    else:
        guide_text = f"📋 {comp} · {clean_prod}{gubun_str} ({prem_str})\n\n이 상품은 아래 구분(형/종)에 따라 S환산 성적과 시상률이 다릅니다. 어떤 조건으로 계산해 드릴까요?\n\n원하시는 버튼을 누르시거나 직접 입력해 주세요!{cont_str}"
    
    return {
        "version": "2.0",
        "template": {
            "outputs": [
                {
                    "simpleText": {
                        "text": guide_text
                    }
                }
            ],
            "quickReplies": with_top10_quick(quick_replies)
        }
    }

def is_corp_incentive_target(comp: str, prod_name: str, term: str = "") -> bool:
    """SKY 본사 법인계약 한정 추가지원 대상인지 확인 (12월: 한화생명 하나로 15년납만).

    12월 SKY 시상지에서 푸본현대 맥스원픽 7년납은 개인+법인계약으로 확대되고
    IM당당한인생은 빠졌으므로 법인 여부를 묻지 않는다 (v3.9.0).
    """
    c = comp.lower()
    p = prod_name.replace(" ", "").lower()
    t = term.replace(" ", "").lower()
    if ('한화' in c) and ('하나로' in p):
        return ('15' in t) if t else True
    return False

def build_ask_contract_type_response(comp: str, prod_name: str, premium: int, term: str, gubun: str = "", continuous_mode: str = "none") -> Dict[str, Any]:
    prem_man = premium // 10000
    prem_str = f"{prem_man}만원" if prem_man > 0 else f"{premium:,}원"
    clean_prod = clean_prod_short_name(prod_name)
    term_str = f" · {term}" if term else ""
    gubun_str = f" · {gubun}" if gubun else ""
    cont_phrase = continuous_phrase(continuous_mode)
    
    msg_base = [comp, clean_prod]
    if gubun: msg_base.append(gubun)
    if term: msg_base.append(term)
    msg_base.append(prem_str)
    if cont_phrase: msg_base.append(cont_phrase)
    
    return {
        "version": "2.0",
        "template": {
            "outputs": [
                {
                    "simpleText": {
                        "text": (
                            f"📋 {comp} · {clean_prod}{gubun_str} ({prem_str}{term_str})\n\n"
                            "본 상품의 SKY 본사 추가 시상은 **법인계약**에만 지급됩니다.\n"
                            "계약자가 개인인가요, 법인인가요?\n\n"
                            "아래 버튼을 눌러 선택해 주세요!"
                        )
                    }
                }
            ],
            "quickReplies": with_top10_quick([
                {
                    "messageText": " ".join(msg_base + ["법인계약"]),
                    "action": "message",
                    "label": "🏢 법인계약 (SKY시상 포함)"
                },
                {
                    "messageText": " ".join(msg_base + ["개인계약"]),
                    "action": "message",
                    "label": "👤 개인계약"
                },
                {
                    "messageText": "사용법",
                    "action": "message",
                    "label": "💡 사용법 안내"
                }
            ])
        }
    }


def list_company_products(comp: str) -> List[Dict[str, Any]]:
    """해당 생보사의 조견표 상품군 전체 (상품군 없음 안내용)."""
    comp_clean = comp.replace('생명', '').replace('라이프', '').replace('연금', '').strip().lower()
    return [p for (s, _), p in LIFE_CATALOG.items() if _sheet_matches_company(s, comp_clean, comp)]


def build_no_category_response(comp: str, cat: str, all_products: List[Dict[str, Any]]) -> Dict[str, Any]:
    """해당 상품군 상품이 조견표에 없을 때 — 다른 상품군으로 엉뚱하게 계산하지 않고 안내한다 (v3.8.13)."""
    groups: List[str] = []
    examples: List[str] = []
    for p in all_products:
        g = product_category_of(p['full_product'])
        if g and g not in groups:
            groups.append(g)
            examples.append(clean_prod_short_name(p['full_product']))
    order = ['연금', '종신', '정기', '건강', '암', '치매간병', '어린이']
    groups = sorted(groups, key=lambda x: order.index(x) if x in order else 99)
    ex = sorted(examples, key=len)[:1]
    ex_txt = f"\n(예: `{comp} {ex[0]} 20만원`)" if ex else ""
    text = (
        f"🔍 {comp}은(는) 12월 조견표에 {cat} 상품이 없습니다.\n\n"
        f"{comp}에서 조회 가능한 상품군: {', '.join(groups) if groups else '없음'}"
        f"{ex_txt}\n\n"
        "다른 상품군으로 바꿔 계산하시거나, 상품명을 정확히 입력해 주세요."
    )
    return {
        "version": "2.0",
        "template": {
            "outputs": [{"simpleText": {"text": text}}],
            "quickReplies": with_top10_quick([
                {"messageText": "도움말", "action": "message", "label": "💡 사용법 안내"},
                {"messageText": "계산초기화", "action": "message", "label": "🔄 계산초기화"},
            ]),
        },
    }


def build_ask_product_and_amount_response(comp: str) -> Dict[str, Any]:
    """회사명만 입력했을 때 상품과 금액을 함께 되묻는다 (v3.8.9: 누락 함수 복구)."""
    info = ALL_COMPANIES.get(comp, {})
    cat = info.get("category", "생명보험")
    default_prod = info.get("default_prod", "주력보종" if cat == "손해보험" else "보장성")
    default_term = info.get("default_term", "")
    short_prod = clean_prod_short_name(default_prod)

    quick_replies = []
    amounts = [("10만원", "10만"), ("20만원", "20만"), ("30만원", "30만")]
    if cat == "손해보험":
        for amt, short in amounts:
            quick_replies.append({"messageText": f"{comp} {amt}", "action": "message", "label": short})
        guide_text = (
            f"📋 {comp}\n\n"
            "보종과 월 보험료를 함께 입력해 주세요. (예: `" + comp + " 20만`)\n"
            "주력보종(퍼펙트/간편 등)은 금액만 입력하셔도 바로 계산됩니다!\n\n"
            "아래 금액 버튼을 눌러도 됩니다."
        )
    else:
        base_parts = [comp, short_prod]
        for amt, short in amounts:
            label = f"{short_prod} {short}"
            if len(label) > 13:
                label = label[:12] + "…"
            msg_parts = base_parts + [amt] + ([default_term] if default_term else [])
            quick_replies.append({"messageText": " ".join(msg_parts), "action": "message", "label": label})
        example = " ".join([comp, short_prod, "20만", default_term]).replace("  ", " ")
        guide_text = (
            f"📋 {comp}\n\n"
            "상품명과 월 보험료를 함께 입력해 주세요. (예: `" + example + "`)\n"
            "금액만 입력하셔도 상품 → 납기 → 형(종) 순서로 여쭤보고 계산해 드립니다!\n\n"
            "아래 버튼으로 바로 시작하셔도 됩니다."
        )
    quick_replies.append({"messageText": "도움말", "action": "message", "label": "💡 사용법 안내"})
    quick_replies.append({"messageText": "계산초기화", "action": "message", "label": "🔄 계산초기화"})

    return {
        "version": "2.0",
        "template": {
            "outputs": [{"simpleText": {"text": guide_text}}],
            "quickReplies": with_top10_quick(quick_replies[:6])
        }
    }


def build_ask_amount_response(comp: str, prod_name: str = "", term: str = "") -> Dict[str, Any]:
    """상품명은 있는데 금액이 없을 때 금액만 되묻는다 (v3.8.9: 누락 함수 복구)."""
    info = ALL_COMPANIES.get(comp, {})
    clean_prod = clean_prod_short_name(prod_name) if prod_name else ""
    if not clean_prod:
        clean_prod = info.get("default_prod", "")
    term_str = f" · {term}" if term else ""

    base_parts = [comp]
    if clean_prod:
        base_parts.append(clean_prod)
    if term:
        base_parts.append(term)

    quick_replies = []
    for amt, short in [("10만원", "10만"), ("20만원", "20만"), ("30만원", "30만"), ("50만원", "50만"), ("100만원", "100만")]:
        quick_replies.append({"messageText": " ".join(base_parts + [amt]), "action": "message", "label": short})
    quick_replies.append({"messageText": "도움말", "action": "message", "label": "💡 사용법 안내"})

    guide_text = (
        f"📋 {comp} · {clean_prod}{term_str}\n\n"
        "월 보험료(금액)가 아직 없습니다.\n"
        "금액을 입력해 주시면 바로 계산해 드립니다. (예: `30만`, `300000`)\n\n"
        "아래 금액 버튼을 눌러도 됩니다!"
    )
    return {
        "version": "2.0",
        "template": {
            "outputs": [{"simpleText": {"text": guide_text}}],
            "quickReplies": with_top10_quick(quick_replies[:6])
        }
    }


def build_heungkuk_continuous_inquiry_response() -> Dict[str, Any]:
    """흥국생명 연속시상 질의(상품·금액 없음)에 연속 선택지와 함께 되묻는다 (v3.9.12: 3~4주차 12.14~27 기준)."""
    info = ALL_COMPANIES.get("흥국생명", {})
    prod = clean_prod_short_name(info.get("default_prod", "오튼튼"))
    term = info.get("default_term", "20년납")
    base = f"흥국생명 {prod} 20만원 {term}".strip()

    quick_replies = [
        {"messageText": f"{base} 핑크멤버스 포함", "action": "message", "label": "🌸 핑크멤버스"},
        {"messageText": base, "action": "message", "label": "단건 시상"},
        {"messageText": "도움말", "action": "message", "label": "💡 사용법 안내"},
    ]

    guide_text = (
        "🔥 흥국생명 3~4주차(12.14~27) 연속시상 안내\n\n"
        "3~4주차 시책지 기준 연속시상은 핑크멤버스 1종입니다.\n"
        "• 전월(11월) 10만원↑ + 당월(12월) 10만원↑ 달성 시\n"
        "  10만 50만 / 20만 100만 / 30만 150만 / 50만 250만 / 70만 350만 / 100만 500만 (최대 500%)\n"
        "• 11~12월 연속가동은 1~2주차(12.1~13)로 종료되어 3~4주차에는 없습니다.\n\n"
        "상품과 월 보험료를 함께 입력하시면 연속 조건까지 합산해 계산해 드립니다.\n"
        f"(예: `흥국생명 {prod} 20만 {term} 핑크멤버스 포함`)\n\n"
        "아래 버튼으로 바로 확인하실 수 있습니다!"
    )
    return {
        "version": "2.0",
        "template": {
            "outputs": [{"simpleText": {"text": guide_text}}],
            "quickReplies": with_top10_quick(quick_replies[:6])
        }
    }


def build_item_card_dict(calc_result: Dict[str, Any], tag: str = "") -> Dict[str, Any]:
    cat = calc_result.get("category", "")
    comp = calc_result.get("company", "")
    prod = calc_result.get("product_name", "")
    prem = calc_result.get("premium", 0)
    term = calc_result.get("term", "")
    
    prem_man = prem // 10000
    prem_str = f"{prem_man}만원" if prem_man > 0 else f"{prem:,}원"
    
    conv_rate = calc_result.get("conversion_rate", 0.0)
    s_grade = calc_result.get("s_grade", 0)
    
    next_comm = calc_result.get("next_month_comm", 0)
    next_comm_rate = calc_result.get("next_month_comm_rate", 0.0)
    inst_comm = calc_result.get("installment_comm", 0)
    inst_comm_rate = calc_result.get("installment_comm_rate", 0.0)
    tot_comm = calc_result.get("total_comm", 0)
    
    next_inc = calc_result.get("next_month_inc", 0)
    next_inc_rate = calc_result.get("next_month_inc_rate", 0.0)
    split_inc = calc_result.get("split_inc", 0)
    split_inc_rate = calc_result.get("split_inc_rate", 0.0)
    tot_inc = calc_result.get("total_inc", 0)
    tot_inc_rate = calc_result.get("total_inc_rate", 0.0)
    
    tot_next = calc_result.get("total_next_month", 0)
    tot_split = calc_result.get("total_split", 0)
    grand_total = calc_result.get("grand_total", 0)
    
    week = calc_result.get("week", "")
    period = calc_result.get("period", "")
    is_fallback = calc_result.get("is_fallback", False)
    month_pending = calc_result.get("month_pending", False)
    target_week = calc_result.get("target_week") or week

    if cat == "손해보험":
        nl_month = nonlife_month_label()
        if month_pending:
            _week_desc = f"{nl_month} {week} [시책지 대기중 · 시상 0원]"
        else:
            _week_desc = f"{nl_month} {week}" + (f" [{target_week} 대기]" if is_fallback else "")
        card_desc = f"{clean_product_display_name(prod)} · {_week_desc}" if week else clean_product_display_name(prod)
        flyer_btn_label = f"📑 {comp} {nl_month} 시책지 대기중" if month_pending else (f"📑 {comp} {week} 시책지" if week else f"📑 {comp} 시책지")
        flyer_query = f"?week={urllib.parse.quote(week)}" if week else ""
        flyer_btn_url = f"https://skyblue-kakao-bot.onrender.com/flyer/{urllib.parse.quote(comp)}{flyer_query}"
    else:
        # 납기 칸이 '-'인 상품(농협 행복한NH경영인정기 등)은 카드에 형(구분)을 보여 준다 (v3.9.11)
        _desc_term = term
        if not _desc_term or str(_desc_term).strip() in ('-', 'None'):
            _desc_term = calc_result.get('gubun', '') or ''
        card_desc = f"{clean_product_display_name(prod)} · {_desc_term}" if _desc_term and str(_desc_term).strip() != '-' else clean_product_display_name(prod)
        flyer_btn_label = f"📑 {comp} 12월 시책지 대기중" if month_pending else f"📑 {comp} 시책지 보기"
        flyer_btn_url = f"https://skyblue-kakao-bot.onrender.com/flyer/{urllib.parse.quote(comp)}"

    item_list = [
        {"title": "월 보험료 (월납)", "description": f"{prem:,}원"},
        {"title": f"S환산성적 ({conv_rate:.1f}%)", "description": f"{s_grade:,}원"},
        {"title": "수수료 합계", "description": f"{tot_comm:,}원"},
        {"title": f"  • 익월 ({next_comm_rate:.0f}%)", "description": f"{next_comm:,}원"},
        {"title": f"  • 분급 ({inst_comm_rate:.0f}%)", "description": f"{inst_comm:,}원"},
        {"title": f"시상금 합계 ({tot_inc_rate:.0f}%)", "description": f"{tot_inc:,}원"},
        {"title": f"  • 익월시상 ({next_inc_rate:.0f}%)", "description": f"{next_inc:,}원"},
        {"title": f"  • 13회차/분할 ({split_inc_rate:.0f}%)", "description": f"{split_inc:,}원"},
        {"title": "────────────────", "description": "──────────"},
        {"title": "⚡ 익월 총수령 (수수료+시상)", "description": f"{tot_next:,}원"},
        {"title": "⏳ 분할/13회 총수령", "description": f"{tot_split:,}원"}
    ]
    # v3.9.29: 15회차 지급분(DB 더블업 SKY 건강종신 등)은 13회차/분할 앞에 별도 줄로 표시
    if (calc_result.get("sy_inc") or 0) > 0:
        item_list.insert(len(item_list) - 3, {
            "title": f"  • 15회차 SKY ({calc_result.get('sy_inc_rate', 0):.0f}%)",
            "description": f"{calc_result.get('sy_inc', 0):,}원"
        })

    title_prefix = f"[{tag}] " if tag else ""

    return {
        "imageTitle": {
            "title": f"{title_prefix}[{cat}] {comp}",
            "description": card_desc
        },
        "title": f"총 수령액 {grand_total:,}원",
        "itemList": item_list,
        "itemListSummary": {
            "title": "최종 합계 (수수료 + 시상)",
            "description": f"{grand_total:,}원"
        },
        "buttons": [
            {
                "label": flyer_btn_label,
                "action": "webLink",
                "webLinkUrl": flyer_btn_url
            }
        ]
    }

def build_carousel_compare_response(res1: Dict[str, Any], res2: Dict[str, Any]) -> Dict[str, Any]:
    card1 = build_item_card_dict(res1, tag="좌측·기준")
    card2 = build_item_card_dict(res2, tag="우측·비교군")
    
    tot1 = res1.get("grand_total", 0)
    tot2 = res2.get("grand_total", 0)
    next1 = res1.get("total_next_month", 0)
    next2 = res2.get("total_next_month", 0)
    
    comp1 = res1.get("company", "")
    comp2 = res2.get("company", "")
    prod1 = clean_product_display_name(res1.get("product_name", ""))
    prod2 = clean_product_display_name(res2.get("product_name", ""))
    
    if tot1 > tot2:
        diff = tot1 - tot2
        summary_verdict = f"🏆 최종 총수령액: [좌측] {comp1}이(가) +{diff:,}원 더 높습니다!"
    elif tot2 > tot1:
        diff = tot2 - tot1
        summary_verdict = f"🏆 최종 총수령액: [우측] {comp2}이(가) +{diff:,}원 더 높습니다!"
    else:
        summary_verdict = "🤝 양사 최종 총수령액이 동일합니다!"
        
    summary_text = (
        f"⚖️ [양사 수수료·시상 비교 분석]\n\n"
        f"• [좌측] {comp1} {prod1}\n"
        f"  - 익월 총수령: {next1:,}원\n"
        f"  - 최종 총수령: {tot1:,}원\n\n"
        f"• [우측] {comp2} {prod2}\n"
        f"  - 익월 총수령: {next2:,}원\n"
        f"  - 최종 총수령: {tot2:,}원\n\n"
        f"{summary_verdict}\n\n"
        f"👉 카드를 좌우로 넘겨 각 사의 상세 수수료/시상 내역을 비교해 보세요!"
    )
    
    return {
        "version": "2.0",
        "template": {
            "outputs": [
                {
                    "carousel": {
                        "type": "itemCard",
                        "items": [card1, card2]
                    }
                },
                {
                    "simpleText": {
                        "text": summary_text
                    }
                }
            ],
            "quickReplies": with_top10_quick([
                {"messageText": "계산초기화", "action": "message", "label": "🔄 계산초기화"},
                {"messageText": "DB생명 100만", "action": "message", "label": "DB생명 100만"},
                {"messageText": "KB손보 20만", "action": "message", "label": "KB손보 20만"},
                {"messageText": "도움말", "action": "message", "label": "💡 사용법"}
            ])
        }
    }

def evaluate_single_product_calc(utterance: str, default_premium: int = 200000) -> Optional[Dict[str, Any]]:
    matched_comps = find_companies_in_text(utterance)
    premium = parse_premium(utterance)
    if premium is None:
        premium = default_premium
        
    if not matched_comps:
        for (s, _), p in LIFE_CATALOG.items():
            if any(k in utterance for k in p.get('search_keys', set())) or p['clean_norm'] in utterance:
                matched_comps = [p['company']]
                break
                
    if not matched_comps:
        return None
        
    comp = matched_comps[0]
    info = ALL_COMPANIES.get(comp, {})
    
    if info.get('category') == '손해보험':
        prod_name = "주력보종"
        for p in ['퍼펙트', '간편', '굿앤굿', '주력', '종합', '자녀', '나에게맞춘', '참좋은', '훼밀리', '아이러브', '행복플러스']:
            if p in utterance:
                prod_name = p
                break
        return calculate_nonlife(comp, prod_name, premium, "주력")
    else:
        candidates = find_candidate_products(comp, utterance)
        if not candidates:
            return None
        prod_group = candidates[0]
        prod_name = clean_prod_short_name(prod_group['full_product'])
        
        _g_pre = match_gubun_in_text(prod_group, utterance)
        term, _ = match_term_in_text(prod_group, utterance, _g_pre or "")
        if not term:
            term = prod_group['terms'][0] if prod_group['terms'] else "10년납"
            
        gubun = _g_pre
        if not gubun and prod_group['gubuns']:
            gubun = prod_group['gubuns'][0]
            
        item = match_master_item(prod_group, term, gubun or "")
        return calculate_life(
            company=comp,
            product_name=f"{prod_name} ({gubun})" if gubun and gubun not in prod_name else prod_name,
            premium=premium,
            s_factor=item['s_factor'],
            term=term,
            incentive_type="전략",
            gubun=gubun or ""
        )

def build_compare_response(results: List[Dict[str, Any]], premium: int, continuous_mode: str = "none") -> Dict[str, Any]:
    if len(results) == 2:
        return build_carousel_compare_response(results[0], results[1])
    prem_man = premium // 10000
    sorted_results = sorted(results, key=lambda x: x['grand_total'], reverse=True)
    diff = sorted_results[0]['grand_total'] - sorted_results[-1]['grand_total']
    winner = sorted_results[0]['company']
    
    ranks = ["🥇 1위", "🥈 2위", "🥉 3위"]
    item_list = []
    for i, r in enumerate(sorted_results):
        rank_label = ranks[i] if i < len(ranks) else f"{i+1}위"
        p_name = r.get('product_name', '')
        if len(p_name) > 10:
            p_name = p_name[:9] + "…"
        item_list.append({
            "title": f"{rank_label} {r['company']}",
            "description": f"{r['grand_total']:,}원"
        })
        
    buttons = []
    for r in sorted_results[:2]:
        buttons.append({
            "label": f"🔍 {r['company']} 상세 계산",
            "action": "message",
            "messageText": f"{r['company']} {r.get('product_name', '')} {prem_man}만원"
        })
        
    comp_names = " vs ".join(r['company'] for r in sorted_results)
    title_desc = f"{comp_names} 총합(수수료+시상) 비교"
    
    quick_replies = [
        {"messageText": f"{comp_names} 10만 비교", "action": "message", "label": "10만 비교"},
        {"messageText": f"{comp_names} 20만 비교", "action": "message", "label": "20만 비교"},
        {"messageText": f"{comp_names} 30만 비교", "action": "message", "label": "30만 비교"},
        {"messageText": f"{comp_names} {prem_man}만 연속포함 비교", "action": "message", "label": "🔥 연속시상 포함"},
        {"messageText": "도움말", "action": "message", "label": "💡 사용법"}
    ]
    
    return {
        "version": "2.0",
        "template": {
            "outputs": [
                {
                    "itemCard": {
                        "imageTitle": {
                            "title": f"⚖️ {prem_man}만 원 판매 시 총수령액 비교",
                            "description": title_desc
                        },
                        "title": f"🏆 최고: {winner} (+{diff:,}원)",
                        "itemList": item_list,
                        "itemListSummary": {
                            "title": "1위 vs 최하위 격차",
                            "description": f"{diff:,}원"
                        },
                        "buttons": buttons
                    }
                }
            ],
            "quickReplies": with_top10_quick(quick_replies)
        }
    }


# ==========================================
# 5. 미답변 질문 표준 폴백 안내 (사용자 지정 문구)
# ==========================================
def build_fallback_response() -> Dict[str, Any]:
    return {
        "version": "2.0",
        "template": {
            "outputs": [
                {
                    "simpleText": {
                        "text": "회사명 상품명 금액을 입력해 주세요\n(예: DB생명 100만, KB손보 20만)"
                    }
                }
            ],
            "quickReplies": with_top10_quick([
                {"messageText": "DB생명 100만", "action": "message", "label": "DB생명 100만"},
                {"messageText": "KB손보 20만", "action": "message", "label": "KB손보 20만"},
                {"messageText": "흥국생명 오튼튼 20만 20년납", "action": "message", "label": "흥국 오튼튼 20만"},
                {"messageText": "동양생명 쑥쑥어린이 30만 20년납", "action": "message", "label": "동양 쑥쑥 30만"},
                {"messageText": "한화생명 건강더한종신 50만원", "action": "message", "label": "한화 건강더한 50만"},
                {"messageText": "계산초기화", "action": "message", "label": "🔄 계산초기화"}
            ])
        }
    }


# ==========================================
# 4-D. 종신보험 총수령 TOP10 순위 (v3.8.16)
# ==========================================
# 정우 님 지시(2026-11-18):
#   "5년납 종신보험 총수령 top10 / 7년납 종신보험, 10년납 종신보험 / 이런질문엔 10개씩
#    총 수령액 순위로 답변해주고, 챗봇하단에 이 내용은 항상 떠있어서 누르면 바로 답이 나오게 해줘."
#   "하단에 약식으로는 종신top10 이고 누르면 5년 7년 10년 15년 20년 이런식으로 선택하게해줘."
# - 순위는 라이브 정산 엔진(calculate_life + get_life_incentive)을 그대로 호출해 구한
#   최종 총수령액(수수료+시상) 내림차순이다. 임의 요율을 쓰지 않는다.
TOP10_TERMS = ["5년납", "7년납", "10년납", "15년납", "20년납"]
TOP10_DEFAULT_PREMIUM = 1000000      # 금액 미지정 시 월 100만원 기준
TOP10_QUICK_MAX = 10                 # 카카오톡 quickReplies 최대 10개
TOP10_QUICK = {"messageText": "종신TOP10", "action": "message", "label": "🏆 종신TOP10"}
TOP10_TOKEN_RE = re.compile(r'top\s*10|탑\s*10|탑텐|top\s*텐', re.IGNORECASE)

# 조견표 시트명 → 화면 표기 회사명 (생보 17개사)
TOP10_COMPANY_NAMES = {
    '흥국': '흥국생명', '한화': '한화생명', 'DB': 'DB생명', '신한': '신한라이프',
    'KB': 'KB라이프', '라이나': '라이나생명', '메트': '메트라이프', '동양': '동양생명',
    '교보': '교보생명', '농협': '농협생명', 'KDB': 'KDB생명', 'ABL': 'ABL생명',
    '미래': '미래에셋생명', '하나': '하나생명', '푸본현대': '푸본현대생명',
    'IM': 'iM라이프', 'IBK': 'IBK연금보험',
}

# TOP10 순위를 본 직후 금액만 입력하면 같은 납기 그대로 금액만 바꿔 다시 순위를 낸다.
# LAST_CALC_CACHE와 동일하게 순수 메모리에만 두고 auth_db.json에는 남기지 않는다.
TOP10_SESSION: Dict[str, Dict[str, Any]] = {}
TOP10_SESSION_TTL_SEC = 1800

def remember_top10_session(user_id: str, term: str, premium: int) -> None:
    if not user_id or not term:
        return
    if len(TOP10_SESSION) >= LAST_CALC_MAX_USERS and user_id not in TOP10_SESSION:
        try:
            oldest = min(TOP10_SESSION.items(), key=lambda kv: kv[1].get("ts", 0))[0]
            TOP10_SESSION.pop(oldest, None)
        except Exception:
            TOP10_SESSION.clear()
    TOP10_SESSION[user_id] = {"term": term, "premium": premium, "ts": _now_ts()}

def get_top10_session(user_id: str) -> Optional[Dict[str, Any]]:
    if not user_id:
        return None
    sess = TOP10_SESSION.get(user_id)
    if not sess:
        return None
    if _now_ts() - sess.get("ts", 0) > TOP10_SESSION_TTL_SEC:
        TOP10_SESSION.pop(user_id, None)
        return None
    return sess

def clear_top10_session(user_id: str) -> None:
    if user_id:
        TOP10_SESSION.pop(user_id, None)


def with_top10_quick(quick_replies, limit: int = TOP10_QUICK_MAX) -> List[Dict[str, Any]]:
    """모든 주요 응답 하단에 [🏆 종신TOP10] 버튼을 상시 유지한다 (v3.8.16).

    - 이미 있으면 중복 추가하지 않는다(멱등).
    - 정우 님 지시(2026-11-18): "종신top10을 아래창 맨앞으로 빼줘" → 항상 quickReplies[0].
    - 카카오톡 quickReplies 최대 10개를 넘지 않도록 뒤쪽 버튼부터 줄인다.
    """
    items = [dict(q) for q in (quick_replies or []) if isinstance(q, dict)]
    items = [q for q in items if (q.get("messageText") or "").strip() != "종신TOP10"]
    cap = max(int(limit) - 1, 0)
    if len(items) > cap:
        items = items[:cap]
    return [dict(TOP10_QUICK)] + items


def is_top10_query(utterance: str) -> bool:
    """'종신TOP10'·'종신 top10'·'5년납 종신보험 총수령 top10' 등을 감지한다."""
    return bool(TOP10_TOKEN_RE.search(utterance or ""))


def strip_top10_tokens(text: str) -> str:
    """금액 파싱 전에 top10 표기를 지운다 ('종신 top 10'의 10을 10만원으로 읽지 않게)."""
    return TOP10_TOKEN_RE.sub(" ", text or "")


def top10_requested_term(utterance: str) -> Optional[str]:
    m = re.search(r'(\d{1,2})\s*년', strip_top10_tokens(utterance))
    if not m:
        return None
    years = int(m.group(1))
    if years <= 0 or years > 60:
        return None
    return f"{years}년납"


def top10_premium(utterance: str) -> int:
    return parse_premium(strip_top10_tokens(utterance)) or TOP10_DEFAULT_PREMIUM


def _top10_years(term_text: str) -> Optional[int]:
    m = re.search(r'(\d+)', term_text or "")
    return int(m.group(1)) if m else None


# 상품명에 '종신'이 없어도 종신보험으로 분류하는 상품 (정우 님 지시 2026-11-19, v3.8.19)
#   "10년납 종신에서 DB생명 더블업 암보장이 총 수수료1등인데 상품명에 종신이 없어서 누락했나봐.
#    종신으로 분류해줘. / 한화생명 밸류플러스2.0도 종신으로 분류해줘."
#   - DB생명 '백년친구 더블업 암치료보장 (간편포함)': 이름은 암치료보장이지만 S환산 조견표상
#     종신 계열 행(1/2종 10·20년납, 3종 10년납)만 있고, 10년납 종신 총수령 1위 상품이다.
#   - 한화생명 '밸류플러스보장보험2.0': 종신 보장보험2.0 (5·7·10년납, 시책 450%).
TOP10_WHOLELIFE_ALIASES = ('더블업암치료보장', '밸류플러스보장보험')


def is_wholelife_product(product_name: str) -> bool:
    """종신보험 상품군 판정 — 이름에 '종신'이 있으면 종신(암종신·건강종신 포함).

    연금·건강·암·치매간병 등 다른 상품군은 이름에 종신이 없어 자동 제외되지만,
    정우 님이 종신으로 확정한 상품(TOP10_WHOLELIFE_ALIASES)은 이름과 무관하게 포함한다.
    """
    p = (product_name or "").replace(" ", "")
    if '연금' in p:
        return False
    if any(alias in p for alias in TOP10_WHOLELIFE_ALIASES):
        return True
    return '종신' in p


TOP10_EXACT_TERM_RE = re.compile(r'^\d{1,2}년$')

# 20년납 조회에서 함께 볼 '20년납 이상' 표기들 — '20년납↑'·'20년납이상'·'20년이상'·'20년 이상'·
# 슬래시 병기('20년/30년납'·'15년/20년납')까지 20년납을 포함하는 행으로 본다. (v3.8.17)
TOP10_AT_OR_ABOVE_20_RE = re.compile(
    r'^(?:20년(?:납)?\s*(?:이상|↑|~)?|(?:15|20)년/20년(?:납)?|20년/(?:25|30)년납?|20년[&,]\s*(?:25|30)년납?)$'
)


def normalize_top10_term(term_text: str) -> str:
    """조견표 납기 표기를 비교용으로 정규화한다 — '5년납' == '5년' (납 기재만 다른 동일 납기).

    공백·전각공백·'납' 자만 지운다. 범위/이상/미만 같은 조건어는 그대로 남겨
    '5년납이상'·'5~6년'·'10년납 미만'이 '5년납'과 같아지지 않게 한다.
    """
    t = (term_text or "").replace(" ", "").replace("\u00a0", "").replace("　", "")
    return t.replace("납", "")


def resolve_top10_term(terms: List[str], requested: str) -> Optional[str]:
    """상품(구분)이 실제 가진 납기 중 요청 납기에 **정확히 명시된** 조견표 납기만 고른다 (v3.8.16).

    정우 님 지시(2026-11-18):
      "5년납을 선택했는데 10년납 종신보험들이 순위에 올라있어.
       s환산 조견표에 5년납이라고 명시되어있는것만 모아서 계산하도록 해"
    → '5년납이상'·'5년납 이상'·'5~6년'·'10년납 미만'·'20년↑' 같은 범위형·조건형·
      다른 납기 폴백은 절대 쓰지 않는다. 정규화 결과가 정확히 '5년'/'7년'/'10년'/'15년'/'20년'
      (즉 '5년납'/'7년납'/'10년납'/'15년납'/'20년납')인 행만 매칭한다.
    """
    req = normalize_top10_term(requested)
    if not req or not TOP10_EXACT_TERM_RE.match(req):
        return None
    for t in (terms or []):
        raw = str(t or "").strip()
        if not raw or raw == "-":
            continue
        if normalize_top10_term(raw) == req:
            return raw
    # 20년납은 '20년납 이상' 표기 행까지 같은 납기로 본다 (정우 님 지시 2026-11-18:
    # "20년납 이상이면 20년납으로 넣는게맞아") — 5/7/10/15년납은 정확 일치만 유지한다.
    if req == "20년":
        for t in (terms or []):
            raw = str(t or "").strip()
            if not raw or raw == "-":
                continue
            if TOP10_AT_OR_ABOVE_20_RE.match(normalize_top10_term(raw)):
                return raw
    return None


TOP10_LABEL_MAX = 30

def _top10_prod_label(prod_full: str, gubun: str = "") -> str:
    """순위 목록용 짧은 상품명 — 브랜드 접두어·선두 (간편)을 떼고 구분(형)을 뒤에 붙인다.

    구분(형)은 순위에서 서로 다른 상품을 가르는 핵심이므로 절대 잘리지 않게
    상품명 본문만 줄이고 구분은 마지막에 그대로 남긴다.
    """
    p = clean_prod_short_name(prod_full)
    for bp in BRAND_PREFIXES:
        p = re.sub(bp, '', p)
    p = re.sub(r'^\((?:간편한?|간편가입)\)\s*', '', p)
    p = re.sub(r'\s+', ' ', p).strip()
    g = (gubun or "").strip()
    g = g.replace("납입형", "").replace("_", "·").replace("해약환급금", "해약")
    g = re.sub(r'\s+', '', g).strip('·')
    suffix = f"({g})" if (g and g != '-' and g not in p) else ""
    room = TOP10_LABEL_MAX - len(suffix)
    if len(p) > room:
        # '종신'이 잘려 나가면 종신 상품으로 보이지 않으므로 종신까지 살리고 뒤 수식어만 줄인다
        idx = p.rfind('종신')
        if idx >= 0 and idx + 2 <= room:
            p = p[:idx + 2]
        else:
            p = p[:max(room - 1, 1)] + "…"
    return p + suffix


TOP10_FAMILY_BRACKET_RE = re.compile(r'\([^()]*\)|\[[^\[\]]*\]')


def top10_family_key(product_name: str) -> str:
    """같은 회사의 '같은 기본 상품'을 묶는 키 — 형/종 표기를 모두 지운 이름 (v3.8.19).

    정우 님 지시(2026-11-19):
      "그리고 체증형,기본형이나 일반가입,간편가입이 나뉘어서 순위상에 동일회사가 여러번
       들어가지 않도록 1개 회사의 유사상품은 그중에 가장 총수수료가 높은형만 순위에 넣어줘."
    → 상품명의 괄호 표기((기본형)·(체증형)·(간편)·(해약환급금 일부지급형)·(2501)·
      (베이직,프라임형)·(100%형) 등)는 '형·종' 구분일 뿐이므로 모두 지운다.
      '뉴-올케어 암종신'과 '뉴-알행플종신', '모두의 종신보험'과 '모두의 달러종신'처럼
      이름 자체가 다른 상품은 괄호를 지워도 이름이 남아 절대 합쳐지지 않는다.
    """
    p = product_name or ""
    prev = None
    while prev != p:              # 중첩 괄호('(해약환급금 일부(50%)지급형)')까지 안쪽부터 지운다
        prev = p
        p = TOP10_FAMILY_BRACKET_RE.sub(' ', p)
    p = re.sub(r'[\(\)\[\]]', ' ', p)   # 짝이 맞지 않는 괄호 잔여분
    return re.sub(r'\s+', '', p)


def _top10_variant_rank(row: Dict[str, Any]) -> Tuple:
    """유사상품 중 대표 1개를 고르는 기준 — 총수령액(수수료+시책) 우선.

    금액이 완전히 동점이면 일반가입(일반심사형) → 기본형(평준형) 순으로 안정적으로 고른다.
    """
    c = row.get("calc") or {}
    g = row.get("gubun") or ""
    return (
        c.get("grand_total", 0),
        c.get("total_next_month", 0),
        1 if '일반' in g else 0,
        1 if '기본' in g else 0,
        -len(row.get("label") or ""),
    )


def dedup_wholelife_variants(results: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
    """같은 회사·같은 기본 상품의 형/종 변형 중 총수령액이 가장 높은 1개만 남긴다 (v3.8.19).

    체증형/기본형, 일반가입/간편가입, 1/2종/3종, 해약환급금 미지급형/일부지급형,
    (2501)/(2509)처럼 한 회사가 유사상품으로 순위를 여러 번 차지하지 않게 한다.
    """
    best: Dict[Tuple[str, str], Dict[str, Any]] = {}
    order: List[Tuple[str, str]] = []
    for row in results:
        key = (row.get("company", ""), top10_family_key(row.get("prod_full") or ""))
        cur = best.get(key)
        if cur is None:
            best[key] = row
            order.append(key)
        elif _top10_variant_rank(row) > _top10_variant_rank(cur):
            best[key] = row
    return [best[k] for k in order]


def collect_wholelife_top10(term_label: str, premium: int = TOP10_DEFAULT_PREMIUM) -> List[Dict[str, Any]]:
    """전 생보사 종신보험을 라이브 정산 엔진으로 계산해 총수령액 내림차순으로 돌려준다.

    상품(구분/형) 하나당 한 줄로 집계하며, 조견표 term에 해당 납기가 **정확히 명시된**
    상품만 대상이다 (v3.8.16 — resolve_top10_term 참조).
    같은 회사의 유사상품(형/종만 다른 상품)은 총수령액이 가장 높은 1개만 남긴다 (v3.8.19).
    """
    groups: Dict[Tuple[str, str, str], List[Dict[str, Any]]] = {}
    for row in LIFE_PRODUCTS:
        prod_full = (row.get('product') or '').strip()
        if not is_wholelife_product(prod_full):
            continue
        sheet = (row.get('sheet') or '').strip()
        gubun = (row.get('gubun') or '').strip()
        groups.setdefault((sheet, prod_full, gubun), []).append(row)

    results: List[Dict[str, Any]] = []
    for (sheet, prod_full, gubun), rows in groups.items():
        terms = [str(r.get('term') or '').strip() for r in rows]
        matched_term = resolve_top10_term(terms, term_label)
        if not matched_term:
            continue
        row = next((r for r in rows if str(r.get('term') or '').strip() == matched_term), None)
        if not row:
            continue
        company = TOP10_COMPANY_NAMES.get(sheet, (row.get('company') or '').replace('\n', '').strip())
        gubun_label = '' if gubun in ('', '-') else gubun
        label = _top10_prod_label(prod_full, gubun_label)
        # 정산 엔진에는 단건 계산과 똑같은 상품명(조견표 전체명 + 구분)을 넘긴다.
        # (표시용 짧은 라벨을 넘기면 시책 분기가 달라질 수 있다 — v3.8.15)
        engine_name = clean_prod_short_name(prod_full)
        if gubun_label and gubun_label not in engine_name:
            engine_name = f"{engine_name} ({gubun_label})"
        try:
            s_factor = float(row.get('s_factor') or 1000.0)
        except (TypeError, ValueError):
            s_factor = 1000.0
        calc = calculate_life(
            company=company,
            product_name=engine_name,
            premium=premium,
            s_factor=s_factor,
            term=matched_term,
            incentive_type="전략",
            continuous_mode="none",
            contract_type="개인",
            gubun=gubun_label,
        )
        results.append({
            "company": company,
            "label": label,
            "prod_full": prod_full,
            "gubun": gubun_label,
            "master_term": matched_term,
            "s_factor": s_factor,
            "calc": calc,
        })
    results = dedup_wholelife_variants(results)
    results.sort(key=lambda r: (r["calc"].get("grand_total", 0), r["calc"].get("total_next_month", 0)),
                 reverse=True)
    return results


def build_top10_term_select_response(premium: int = TOP10_DEFAULT_PREMIUM) -> Dict[str, Any]:
    """'종신TOP10' 버튼을 눌렀을 때 — 납기(5/7/10/15/20년)를 고르게 한다."""
    premium = int(premium or TOP10_DEFAULT_PREMIUM)
    prem_man = premium // 10000
    prem_str = f"{prem_man}만원" if prem_man > 0 else f"{premium:,}원"
    premium_arg = "" if premium == TOP10_DEFAULT_PREMIUM else f" {prem_str}"

    quick_replies = []
    for t in TOP10_TERMS:
        quick_replies.append({
            "messageText": f"{t} 종신보험 총수령 top10{premium_arg}",
            "action": "message",
            "label": t,
        })
    quick_replies.append({"messageText": "계산초기화", "action": "message", "label": "🔄 계산초기화"})

    text = (
        "🏆 종신보험 총수령 TOP10\n\n"
        "종신은 납입기간별로 S환산·시책이 크게 달라집니다.\n"
        f"어떤 납기로 순위를 볼까요? (기준: 월 {prem_str})\n\n"
        "납기 버튼을 누르면 17개 생보사 종신 상품을\n"
        "총수령액(수수료+시상) 순으로 10개까지 바로 보여 드립니다.\n\n"
        "💡 금액을 바꾸시려면 `10년납 종신보험 총수령 top10 50만원`처럼 함께 입력해 주세요."
    )
    return {
        "version": "2.0",
        "template": {
            "outputs": [{"simpleText": {"text": text}}],
            "quickReplies": with_top10_quick(quick_replies),
        },
    }


def _top10_card_item(rank: int, row: Dict[str, Any]) -> Dict[str, Any]:
    """listCard 한 줄 — 순위·회사명·상품명(구분)·총수령액·수수료/시상 요약."""
    c = row.get("calc") or {}
    total = c.get("grand_total", 0)
    comm = c.get("total_comm", 0)
    inc_rate = c.get("total_inc_rate", 0.0)
    return {
        "title": f"{rank}위 {row['company']} {row['label']}",
        "description": f"총 {total:,}원 · 수수료 {comm:,}원 · 시상 {inc_rate:,.0f}%",
    }


def build_top10_list_response(term_label: str, premium: int = TOP10_DEFAULT_PREMIUM) -> Dict[str, Any]:
    """지정 납기의 종신보험 총수령액 상위 10개를 카드(캐러셀) 형식으로 보여 준다 (v3.8.16).

    정우 님 지시(2026-11-18):
      "카드형식으로 보기편하게 해주고 근거자료는 굳이 안넣어도 돼."
    → simpleText 순위 목록 대신 listCard 2장(1~5위 / 6~10위) 캐러셀로 내보내고,
      두 번째 말풍선의 '근거자료/산출근거' 문구는 넣지 않는다.
    """
    term_label = (term_label or "").strip()
    premium = int(premium or TOP10_DEFAULT_PREMIUM)
    prem_man = premium // 10000
    prem_str = f"{prem_man}만원" if prem_man > 0 else f"{premium:,}원"
    premium_arg = "" if premium == TOP10_DEFAULT_PREMIUM else f" {prem_str}"

    quick_replies = []
    for t in TOP10_TERMS:
        label = f"✅{t}" if t == term_label else t
        quick_replies.append({
            "messageText": f"{t} 종신보험 총수령 top10{premium_arg}",
            "action": "message",
            "label": label,
        })
    quick_replies.append({"messageText": "계산초기화", "action": "message", "label": "🔄 계산초기화"})

    rows = collect_wholelife_top10(term_label, premium)
    if not rows:
        text = (
            f"🔍 {term_label} 종신보험 순위를 낼 조견표 상품이 없습니다.\n\n"
            "S환산 조견표에 해당 납기가 명시된 상품만 순위에 올립니다.\n"
            "5년납·7년납·10년납·15년납·20년납 중에서 선택해 주세요."
        )
        return {
            "version": "2.0",
            "template": {
                "outputs": [{"simpleText": {"text": text}}],
                "quickReplies": with_top10_quick(quick_replies),
            },
        }

    top = rows[:10]
    cards: List[Dict[str, Any]] = []
    # 카카오 carousel 안의 listCard는 items가 최대 4개까지만 허용된다
    # (응답 타입 문서: listCard items '최대 5개 · 케로셀형: 최대 4개').
    # 10개를 빠짐없이 보여주려면 4-4-2 세 장으로 나눠야 5위·10위가 잘리지 않는다.
    for start in range(0, len(top), 4):
        chunk = top[start:start + 4]
        start_rank = start + 1
        end_rank = start + len(chunk)
        header: Dict[str, Any] = {
            "title": f"🏆 {term_label} 종신 TOP10 ({prem_str}) · {start_rank}~{end_rank}위",
        }
        if start == 0:
            header["description"] = f"17개 생보사 종신 {len(rows)}개 상품 중 상위 {len(top)}개"
        cards.append({
            "header": header,
            "items": [_top10_card_item(start_rank + i, r) for i, r in enumerate(chunk)],
        })

    # 두 번째 말풍선: 상위 3개의 익월/분할만 간단히 (근거·산출근거 문구는 넣지 않는다)
    detail_lines = [f"💰 상위 3개 익월·분할 ({term_label} · 월 {prem_str})"]
    for i, r in enumerate(top[:3], 1):
        c = r["calc"]
        detail_lines.append(f"{i}위 {r['company']} {r['label']}")
        detail_lines.append(
            f"  · 익월 {c.get('total_next_month', 0):,}원 · 분할/13회 {c.get('total_split', 0):,}원"
        )
    detail_lines.append("")
    detail_lines.append("👉 상품명을 그대로 입력하시면 그 상품만 단건 상세로 계산해 드립니다.")
    detail_text = "\n".join(detail_lines)

    return {
        "version": "2.0",
        "template": {
            "outputs": [
                {"carousel": {"type": "listCard", "items": cards}},
                {"simpleText": {"text": detail_text}},
            ],
            "quickReplies": with_top10_quick(quick_replies),
        },
    }


def is_wholelife_term_only_query(utterance: str) -> bool:
    """회사·상품명 없이 '15년납 종신보험'처럼 납기+종신보험만 말한 질의인지 판정.

    정우 님 지시의 "7년납 종신보험, 10년납 종신보험"처럼 회사를 지정하지 않은 종신
    납기 질의는 총수령 순위로 답한다. 반면 '알행플종신 10년납 50만'처럼 특정 상품명이
    들어간 질의는 기존 단건 조회로 보내야 하므로 여기서 잡지 않는다.
    """
    if '종신' not in (utterance or ""):
        return False
    if not top10_requested_term(utterance):
        return False
    if find_companies_in_text(utterance):
        return False
    u = strip_top10_tokens(utterance)
    u = re.sub(r'(\d+)\s*년\s*납?\s*(?:이상|미만|이하|만기)?', ' ', u)
    u = re.sub(r'(\d+[\d,]*)\s*(?:만원|만|원)', ' ', u)
    u = re.sub(r'총수령액|총수령|순위|랭킹|상위|톱|베스트|best|top|시책|수수료|조회|알려줘|보여줘|정리|비교',
               ' ', u, flags=re.IGNORECASE)
    u = re.sub(r'[\s?.,!~·\-]', '', u)
    return u in ('', '종신', '종신보험')


def handle_wholelife_top10_query(utterance: str, user_id: str = "") -> Dict[str, Any]:
    """종신TOP10 진입 처리 — 납기가 있으면 순위, 없으면 납기 선택 버튼."""
    premium = top10_premium(utterance)
    term = top10_requested_term(utterance)
    if not term:
        clear_top10_session(user_id)
        return build_top10_term_select_response(premium)
    remember_top10_session(user_id, term, premium)
    return build_top10_list_response(term, premium)


def ensure_top10_in_response(resp: Dict[str, Any]) -> Dict[str, Any]:
    """어떤 응답이든 하단에 [🏆 종신TOP10] 버튼을 상시 유지한다 (최종 안전망)."""
    if not isinstance(resp, dict):
        return resp
    template = resp.get("template")
    if not isinstance(template, dict):
        return resp
    template["quickReplies"] = with_top10_quick(template.get("quickReplies"))
    return resp


# ==========================================
# v3.9.17: 답변 직후 동적 '이어서 보기' 힌트
# ==========================================
# 정우 님이 직접 확인·승인한 기능(2026-12-18 통화):
#   "...연계해서 찾아볼 수 있는 다른 어떤 힌트를 좀 줬으면 좋겠는데, 거의 정해진 대로만
#    챗봇이 나오니까 그게 좀 아쉽더라고." / "응, 그럼 너무 좋지. 그렇게 해야 이게 계속
#    연속적으로 이어져서 질문을 해보고 어떤 게 더 유리한지 나쁜지 이걸 명확하게 판단하지 않을까?"
# 고정 목록이 아니라 방금 계산한 상품·금액·납기·형·주차 맥락에서 매번 새로 만든다.
# 모든 숫자는 기존 calculate_life/calculate_nonlife(☆시책 데이터)로만 산출한다.
HINT_BASIS_QUERY = "산출근거 보기"
HINT_MAX_CONTENT = 4
LIFE_TABLE_CRITERIA_DATE = "26.12.02"


def _hint_won(n) -> str:
    try:
        return f"{int(round(float(n))):,}원"
    except Exception:
        return "0원"


def _hint_prem_str(prem) -> str:
    try:
        prem = int(prem)
    except Exception:
        return str(prem)
    if prem > 0 and prem % 10000 == 0:
        return f"{prem // 10000}만원"
    return f"{prem:,}원"


def _hint_norm_comp(name: str) -> str:
    c = (name or '').replace('생명', '').replace('라이프', '').replace('화재', '').replace('손보', '').replace('연금', '').strip().lower()
    if c in ['kb', '케이비']:
        return 'KB'
    if c in ['디비', 'db']:
        return 'DB'
    if c in ['아이엠', 'im']:
        return 'IM'
    if c in ['미래', '미래에셋']:
        return '미래'
    if c in ['ibk', '기업']:
        return 'IBK'
    return c


def _hint_company_display(mcomp: str) -> str:
    """조견표 회사 표기('한화'·'DB'·'KB'·'흥국' 등)를 정식 생보사명으로 바꾼다.
    손보사('한화손보'·'DB손보'·'KB손보' 등)가 접두로 먼저 걸리지 않도록 생보사만 먼저 본다."""
    mc = (mcomp or '').replace('\n', '').replace(' ', '').strip()
    if not mc:
        return ''
    life_comps = [c for c, i in ALL_COMPANIES.items() if i.get('category') == '생명보험']
    for comp in life_comps:
        if comp == mc:
            return comp
    for comp in life_comps:
        if comp.startswith(mc):
            return comp
    for comp in life_comps:
        if any(a.replace(' ', '') == mc for a in ALL_COMPANIES[comp].get('aliases', [])):
            return comp
    for comp in ALL_COMPANIES.keys():
        if comp == mc or comp.startswith(mc):
            return comp
    return mc


def _hint_term_key(term: str) -> str:
    """납기 비교용 키 — '20년납↑'·'20년납이상'·'20년/30년납' 같은 20년납 이상 표기는 20년납으로 묶는다."""
    t = (term or '').replace(' ', '')
    if not t or t == '-':
        return ''
    if '전기' in t:
        return '전기납'
    m = re.search(r'(\d+)', t)
    if not m:
        return t
    y = int(m.group(1))
    if y == 20 and (any(k in t for k in ['이상', '↑', '/']) or t in ('20년납', '20년')):
        return '20년납'
    if '20년' in t and '/' in t:
        return '20년납'
    return t


def _hint_family(prod_name: str) -> str:
    if is_wholelife_product(prod_name or ''):
        return '종신'
    return product_category_of(prod_name or '') or ''


def _hint_gubun_kind(g: str) -> str:
    g = g or ''
    if '간편' in g:
        return '간편'
    if '갱신' in g:
        return '갱신'
    if '미지급' in g or '무해지' in g:
        return '미지급'
    if '일반' in g or '표준' in g:
        return '일반'
    if '종' in g:
        return '종'
    return ''


def _hint_life_message(comp_disp: str, short_name: str, gubun: str, term: str, prem_str: str, cr: Dict[str, Any]) -> str:
    """기존 생보 계산 경로(회사 상품 구분 금액 납기)로 그대로 들어가는 버튼 문구."""
    parts = [comp_disp, short_name]
    if gubun and gubun.replace(' ', '').lower() not in short_name.replace(' ', '').lower():
        parts.append(gubun)
    parts.append(prem_str)
    if term and str(term).strip() != '-':
        parts.append(term)
    if (cr.get("contract_type") or "개인") == "법인":
        parts.append("법인")
    cp = continuous_phrase(cr.get("continuous_mode", "none"))
    if cp:
        parts.append(cp)
    return " ".join(p for p in parts if p).strip()


def _hint_find_life_group(cr: Dict[str, Any]):
    """계산 결과를 조견표 상품군(group)과 행(item)으로 되짚는다."""
    comp_clean = _hint_norm_comp(cr.get("company", ""))
    prod_raw = cr.get("product_name", "") or ""
    gubun = cr.get("gubun", "") or ""
    base = prod_raw
    if gubun:
        base = re.sub(r'\s*\(\s*' + re.escape(gubun) + r'\s*\)\s*$', '', base).strip()
    nb = normalize_text(clean_prod_short_name(base))
    term = cr.get("term", "") or ""
    sf = float(cr.get("s_factor") or 0)
    matches = []
    for key, g in LIFE_CATALOG.items():
        if not _sheet_matches_company(g.get('sheet', ''), comp_clean, g.get('company', '')):
            continue
        names = {normalize_text(clean_prod_short_name(g['full_product'])), g.get('norm_name', ''), g.get('clean_norm', '')}
        if nb and (nb in names or normalize_text(g['full_product']) == nb):
            matches.append(g)
    if not matches and nb:
        for key, g in LIFE_CATALOG.items():
            if not _sheet_matches_company(g.get('sheet', ''), comp_clean, g.get('company', '')):
                continue
            cname = normalize_text(clean_prod_short_name(g['full_product']))
            if cname and (nb in cname or cname in nb):
                matches.append(g)
    if not matches:
        return None, None
    kind = _hint_gubun_kind(gubun)
    for g in matches:
        for it in g.get('items', []):
            if it.get('term') == term and abs(float(it.get('s_factor') or 0) - sf) < 0.05:
                ig = it.get('gubun', '') or ''
                if (not gubun) or ig == gubun or _hint_gubun_kind(ig) == kind:
                    return g, it
    for g in matches:
        for it in g.get('items', []):
            if it.get('term') == term and abs(float(it.get('s_factor') or 0) - sf) < 0.05:
                return g, it
    return matches[0], None


def _hint_calc_life_candidate(comp_disp: str, group: Dict[str, Any], item: Dict[str, Any], cr: Dict[str, Any], prem: int):
    short = clean_prod_short_name(group['full_product'])
    gubun = item.get('gubun', '') or ''
    pname = f"{short} ({gubun})" if gubun and gubun not in short else short
    return calculate_life(
        company=comp_disp,
        product_name=pname,
        premium=prem,
        s_factor=item.get('s_factor', 1000.0),
        term=item.get('term', ''),
        incentive_type="전략",
        continuous_mode=cr.get("continuous_mode", "none"),
        contract_type=cr.get("contract_type", "개인") or "개인",
        gubun=gubun,
    )


def _hint_life_peer_candidates(cr: Dict[str, Any], group, cur_item, same_company: bool, limit: int = 3):
    """같은 회사(또는 타사) 같은 납기의 상품 후보를 실제 엔진으로 계산해 총수령 순으로 돌려준다."""
    comp_disp = cr.get("company", "")
    comp_clean = _hint_norm_comp(comp_disp)
    prem = int(cr.get("premium") or 0)
    cur_tk = _hint_term_key(cr.get("term", ""))
    cur_kind = _hint_gubun_kind(cr.get("gubun", ""))
    fam = _hint_family(group['full_product']) if group else _hint_family(cr.get("product_name", ""))
    cur_norm = normalize_text(clean_prod_short_name(group['full_product'])) if group else normalize_text(clean_prod_short_name(cr.get("product_name", "")))
    entries = []
    pending = 0
    for key, g in LIFE_CATALOG.items():
        is_same = _sheet_matches_company(g.get('sheet', ''), comp_clean, g.get('company', ''))
        if same_company != is_same:
            continue
        g_norm = normalize_text(clean_prod_short_name(g['full_product']))
        if same_company and (g_norm == cur_norm):
            continue
        if not same_company and _hint_family(g['full_product']) != fam:
            continue
        cand_items = [it for it in g.get('items', []) if _hint_term_key(it.get('term', '')) == cur_tk]
        if not cand_items:
            continue
        if cur_kind:
            pref = [it for it in cand_items if _hint_gubun_kind(it.get('gubun', '')) == cur_kind]
            if pref:
                cand_items = pref
        target_comp = comp_disp if is_same else _hint_company_display(g.get('company', ''))
        best = None
        for it in cand_items:
            try:
                r = _hint_calc_life_candidate(target_comp, g, it, cr, prem)
            except Exception:
                continue
            if r.get("not_listed") or r.get("month_pending"):
                pending += 1
                continue
            if best is None or r.get('grand_total', 0) > best['res'].get('grand_total', 0):
                best = {
                    'res': r, 'item': it, 'gubun': it.get('gubun', '') or '',
                    'comp': target_comp, 'short': clean_prod_short_name(g['full_product']),
                    'term': it.get('term', ''), 'group': g,
                }
        if best:
            entries.append(best)
    entries.sort(key=lambda x: x['res'].get('grand_total', 0), reverse=True)
    # 같은 회사는 상품 중복만 정리하고, 타사 비교는 회사당 대표 1개(최고 총수령)만 남긴다
    uniq, seen = [], set()
    for e in entries:
        if same_company:
            k = (e['comp'], normalize_text(e['short']))
        else:
            k = normalize_text(_hint_company_display(e['comp']))
        if k in seen:
            continue
        seen.add(k)
        uniq.append(e)
    return uniq[:limit], pending


def _hint_life_same_company_any_term(cr: Dict[str, Any], group, cur_item):
    """납기가 특이해 같은 납기 후보가 없을 때 — 같은 회사·같은 상품군(종)의 다른 상품을 자기 납기로 계산해 TOP3로 보여 준다."""
    comp = cr.get("company", "")
    comp_clean = _hint_norm_comp(comp)
    prem = int(cr.get("premium") or 0)
    cur_kind = _hint_gubun_kind(cr.get("gubun", ""))
    fam = _hint_family(group['full_product']) if group else _hint_family(cr.get("product_name", ""))
    cur_norm = normalize_text(clean_prod_short_name(group['full_product'])) if group else normalize_text(clean_prod_short_name(cr.get("product_name", "")))
    entries = []
    for key, g in LIFE_CATALOG.items():
        if not _sheet_matches_company(g.get('sheet', ''), comp_clean, g.get('company', '')):
            continue
        if normalize_text(clean_prod_short_name(g['full_product'])) == cur_norm:
            continue
        if fam and _hint_family(g['full_product']) != fam:
            continue
        cand_items = list(g.get('items', []))
        if cur_kind:
            pref = [it for it in cand_items if _hint_gubun_kind(it.get('gubun', '')) == cur_kind]
            if pref:
                cand_items = pref
        best = None
        for it in cand_items:
            try:
                r = _hint_calc_life_candidate(comp, g, it, cr, prem)
            except Exception:
                continue
            if r.get("not_listed") or r.get("month_pending"):
                continue
            if best is None or r.get('grand_total', 0) > best['res'].get('grand_total', 0):
                best = {'res': r, 'item': it, 'gubun': it.get('gubun', '') or '',
                        'comp': comp, 'short': clean_prod_short_name(g['full_product']),
                        'term': it.get('term', ''), 'group': g}
        if best:
            entries.append(best)
    entries.sort(key=lambda x: x['res'].get('grand_total', 0), reverse=True)
    if not entries:
        return None
    top3 = entries[:3]
    parts = [f"{i}위 {p['short']}({p['term']}) {_hint_won(p['res'].get('grand_total', 0))}" for i, p in enumerate(top3, 1)]
    line = f"같은 회사 {fam or '다른'} 다른 납기 상품 TOP{len(top3)}: " + " · ".join(parts)
    top = top3[0]
    msg = _hint_life_message(comp, top['short'], top['gubun'], top['term'], _hint_prem_str(prem), cr)
    return {"line": line, "message": msg, "label": "↪ 같은회사 1위"}


def _hint_life_term_options(cr: Dict[str, Any], group, cur_item):
    """같은 상품·같은 형의 납기별 총수령 비교(20년납 이상 표기는 20년납 기준으로 묶음)."""
    if not group or not cur_item:
        return [], []
    comp_disp = cr.get("company", "")
    prem = int(cr.get("premium") or 0)
    gubun = cr.get("gubun", "") or cur_item.get('gubun', '') or ''
    short = clean_prod_short_name(group['full_product'])
    cur_tk = _hint_term_key(cr.get("term", ""))
    items = group.get('items', [])
    same_g = [it for it in items if gubun and (it.get('gubun', '') == gubun or gubun in (it.get('gubun', '') or '') or (it.get('gubun', '') or '') in gubun)]
    if same_g:
        items = same_g
    # 20년납 이상 표기 여러 행이면 첫 행 사용
    by_key = {}
    for it in items:
        tk = _hint_term_key(it.get('term', ''))
        if tk and tk not in by_key:
            by_key[tk] = it
    curious = {'tk': cur_tk, 'term': cr.get("term", ""), 'gubun': gubun, 'res': cr, 'current': True}
    opts = [curious]
    for tk, it in by_key.items():
        if tk == cur_tk:
            continue
        try:
            r = _hint_calc_life_candidate(comp_disp, group, it, cr, prem)
        except Exception:
            continue
        if r.get("not_listed") or r.get("month_pending"):
            continue
        opts.append({'tk': tk, 'term': it.get('term', ''), 'gubun': it.get('gubun', '') or gubun, 'res': r, 'current': False})
    def _year_key(o):
        m = re.search(r'(\d+)', o.get('term', '') or '')
        return int(m.group(1)) if m else 999
    opts.sort(key=_year_key)
    others = [o for o in opts if not o.get('current')]
    return opts, others


def _hint_life_tier(cr: Dict[str, Any], group, cur_item):
    """시상 구간 경계 — 시책지 구간표가 있는 경우에만 실제 구간표로 계산한다."""
    comp = cr.get("company", "")
    prod = cr.get("product_name", "") or ""
    gubun = cr.get("gubun", "") or ""
    term = cr.get("term", "") or ""
    prem = int(cr.get("premium") or 0)
    basis = cr.get("basis_desc", "") or ""
    if prem <= 0:
        return None

    # 1) 흥국생명 3~4주차: 13회차 가동 + 전략6종 특별 구간표 (12.14~27)
    if '흥국' in comp and '종신' not in prod:
        mult = 0.5 if (('표준' in gubun) or ('표준' in prod)) else 1.0
        is_strat = any(k in prod for k in HK_DEC_STRAT_KEYS)
        next_need = None
        week_tiers, _wl = hk_dec_week()
        for need, _pay in week_tiers:
            if need > prem:
                next_need = need
                break
        if next_need is None:
            return None
        def _tot13(p):
            w = _dec_tier_amount(week_tiers, p)
            s = _dec_tier_amount(HK_DEC_STRAT_TIERS, p) if is_strat else 0
            return int(round((w + s) * mult))
        cur_need = 0
        for need, _pay in week_tiers:
            if prem >= need:
                cur_need = need
        cur_txt = f"{cur_need // 10000}만↑ {_hint_won(_tot13(prem))}" if cur_need else "구간 미달"
        nxt_txt = f"{next_need // 10000}만↑ {_hint_won(_tot13(next_need))}"
        line = (f"시상 구간: 현재 {cur_txt} · 다음 {nxt_txt}까지 "
                f"{_hint_won(next_need - prem)} 남음(13회차{'·전략6종 포함' if is_strat else ''})")
        return {"line": line, "prem": next_need, "label": f"↪ {next_need // 10000}만 구간 보기"}

    # 2) DB생명 더블업·암종신·리턴 등 고능률 구간 (2차년 13회차)
    if ('DB생명' in comp) and ('고능률' in basis or any(k in prod for k in ['더블업', '암종신', '리턴'])):
        is_3jong = ('3종' in gubun) or ('3종' in prod)
        mult = 1.5 if is_3jong else 1.0
        eff = int(prem * mult)
        tiers = [(300000, 500000), (500000, 1000000), (1000000, 2000000),
                 (2000000, 4000000), (3000000, 6000000)]
        next_t = next_amt = None
        for need, amt in tiers:
            if need > eff:
                next_t, next_amt = need, amt
                break
        if next_t is None:
            return None
        cur_need = 0
        cur_amt = 0
        for need, amt in tiers:
            if eff >= need:
                cur_need, cur_amt = need, amt
        if is_3jong:
            raw = (next_t * 2) // 3
            need_prem = ((raw + 9999) // 10000) * 10000
            cur_part = f"현재 인정 {_hint_won(eff)}" + (f"({cur_need // 10000}만↑ {_hint_won(cur_amt)})" if cur_need else "")
            line = (f"고능률 구간(3종 150% 인정): {cur_part} · 다음 {next_t // 10000}만↑ "
                    f"{_hint_won(next_amt)}까지 월납 {_hint_won(need_prem)}({_hint_won(need_prem - prem)} 추가)")
        else:
            cur_part = f"현재 {_hint_won(eff)}" + (f"({cur_need // 10000}만↑ {_hint_won(cur_amt)})" if cur_need else "")
            line = (f"고능률 구간: {cur_part} · 다음 {next_t // 10000}만↑ {_hint_won(next_amt)}까지 "
                    f"{_hint_won(next_t - eff)} 남음(13회차)")
            need_prem = next_t
        return {"line": line, "prem": need_prem, "label": f"↪ {need_prem // 10000}만 구간 보기"}

    # 3) 한화생명 통합보험 13회 구간프로모션
    if ('한화생명' in comp) and ('통합' in prod):
        period = hw_dec_promo_period()
        promo = HW_DEC_PROMO1.get(period) or HW_DEC_PROMO1.get("12.1~27")
        steps = HW_DEC_TIER_STEPS
        next_idx = next_need = None
        for i, (need, _idx) in enumerate(steps):
            if need > prem:
                next_idx, next_need = i, need
                break
        if next_need is None or not promo or next_idx >= len(promo):
            return None
        cur_idx = 0
        for i, (need, _idx) in enumerate(steps):
            if prem >= need:
                cur_idx = i
        cur_amt = promo[cur_idx] if cur_idx < len(promo) else 0
        nxt_amt = promo[next_idx]
        line = (f"13회 구간프로모션({period}): 현재 {steps[cur_idx][0] // 10000}만↑ {_hint_won(cur_amt)} · "
                f"다음 {next_need // 10000}만↑ {_hint_won(nxt_amt)}까지 {_hint_won(next_need - prem)}")
        return {"line": line, "prem": next_need, "label": f"↪ {next_need // 10000}만 구간 보기"}

    return None


def _hint_nonlife_comp_key(comp_disp: str, week_obj: Dict[str, Any]) -> Optional[str]:
    ali = _comp_alias_key(comp_disp)
    for c in ((week_obj or {}).get("companies") or {}).keys():
        if _comp_alias_key(c) == ali or c in comp_disp or comp_disp.startswith(c):
            return c
    return None


def _hint_nonlife_tier(cr: Dict[str, Any]):
    """손보 시상 구간 경계 — 해당 주차 시책지 비고(note)에 적힌 구간표에서 다음 경계를 찾는다."""
    week = cr.get("week", "")
    comp = cr.get("company", "")
    prem = int(cr.get("premium") or 0)
    if not week or prem <= 0 or cr.get("month_pending"):
        return None
    w_obj = (dec_nonlife_weeks() or {}).get(week) or {}
    ckey = _hint_nonlife_comp_key(comp, w_obj) or comp
    cinfo = (w_obj.get("companies") or {}).get(ckey) or {}
    note = (cinfo.get("note") or "") + " " + ((cinfo.get(cr.get("incentive_type", "주력")) or {}).get("basis") or "")
    # 시책지 구간표 표기 '10만↑10만·20만↑20만·30만↑30만·50만↑50만' 형태에서
    # 가장 먼저 나오는 괄호 안의 본 시책 구간표만 취한다(뒤따르는 연속·선택 조건 구간과 섞지 않는다).
    thresholds = []
    for m in re.finditer(r'\(([^()]{2,220})\)', note):
        seg = m.group(1)
        vals = [int(x) * 10000 for x in re.findall(r'(\d{1,3})\s*만\s*↑', seg) if 50000 <= int(x) * 10000 <= 1000000]
        vals = sorted(set(vals))
        if len(vals) >= 2:
            thresholds = vals
            break
    if not thresholds:
        # 괄호 구간표가 없으면 시책 전문 첫 구간표의 달성구간 하나라도 경계로 쓴다
        m = re.search(r'(\d{1,3})\s*만\s*↑', note)
        if m:
            v = int(m.group(1)) * 10000
            if 50000 <= v <= 1000000:
                thresholds = [v]
    if not thresholds:
        return None
    next_need = None
    for t in thresholds:
        if t > prem:
            next_need = t
            break
    if next_need is None:
        return None
    try:
        nxt = calculate_nonlife(comp, cr.get("product_name", "주력보종"), next_need,
                                cr.get("incentive_type", "주력"), cr.get("continuous_mode", "none"),
                                requested_week=week)
        nxt_txt = f"{next_need // 10000}만↑ 총 {_hint_won(nxt.get('grand_total', 0))}"
    except Exception:
        nxt_txt = f"{next_need // 10000}만↑"
    line = f"시상 구간: 현재 {_hint_won(prem)} · 다음 {nxt_txt}까지 {_hint_won(next_need - prem)} 남음"
    return {"line": line, "prem": next_need,
            "message": f"{next_need // 10000}만원 {comp}" + (f" {week}" if week else ""),
            "label": f"↪ {next_need // 10000}만 구간 보기"}


def _hint_nonlife_messages(cr: Dict[str, Any]):
    """손보사 계산 결과용 동적 힌트(타사 비교·주력/일반·주차 비교·구간 경계)."""
    comp = cr.get("company", "")
    prem = int(cr.get("premium") or 0)
    week = cr.get("week", "") or ""
    cur_type = cr.get("incentive_type", "주력") or "주력"
    prem_str = _hint_prem_str(prem)
    hints = []
    if prem <= 0:
        return hints

    # 1) 같은 금액 타사 같은 주차 비교 TOP3 (현재 주력/일반 구분 그대로 비교)
    if week:
        w_obj = (dec_nonlife_weeks() or {}).get(week) or {}
        cur_key = _hint_nonlife_comp_key(comp, w_obj)
        if cur_key is None:
            for ck in NONLIFE_RULES.get('companies', []):
                if _comp_alias_key(ck) == _comp_alias_key(comp) or ck in comp or comp.startswith(ck):
                    cur_key = ck
                    break
        rows, pending = [], 0
        for ckey in NONLIFE_RULES.get('companies', []):
            if ckey == cur_key or _comp_alias_key(ckey) == _comp_alias_key(comp):
                continue
            try:
                r = calculate_nonlife(ckey, "주력보종" if cur_type != "일반" else "일반 인보험", prem, cur_type,
                                      cr.get("continuous_mode", "none"), requested_week=week)
            except Exception:
                continue
            if r.get("month_pending"):
                pending += 1
                continue
            rows.append(r)
        rows.sort(key=lambda x: x.get('grand_total', 0), reverse=True)
        top = rows[:3]
        if top:
            parts = []
            for i, r in enumerate(top, 1):
                parts.append(f"{i}위 {r.get('company', '')} {_hint_won(r.get('grand_total', 0))}")
            type_tag = f" {cur_type}" if cur_type == "일반" else ""
            line = f"타사 {week} {_hint_won(prem)}{type_tag} TOP{len(top)}: " + " · ".join(parts)
            if pending:
                line += f" (미입고 {pending}개사 시책 업데이트중)"
            first = top[0]
            msg = f"{first.get('company', '')} {prem_str} {week}".strip()
            hints.append({"line": line, "message": msg, "label": f"↪ 타사 {first.get('company', '')}"[:14]})

    # 2) 같은 회사 주력 vs 일반 비교
    if week and not cr.get("month_pending"):
        w_obj = (dec_nonlife_weeks() or {}).get(week) or {}
        ckey = _hint_nonlife_comp_key(comp, w_obj)
        cinfo = (w_obj.get("companies") or {}).get(ckey) or {} if ckey else {}
        if cinfo.get('주력') and cinfo.get('일반'):
            other_type = "일반" if cur_type != "일반" else "주력"
            try:
                ro = calculate_nonlife(comp, f"{other_type} 인보험", prem, other_type,
                                       cr.get("continuous_mode", "none"), requested_week=week)
                diff = ro.get('grand_total', 0) - cr.get('grand_total', 0)
                if diff > 0:
                    cmp_txt = f"{other_type}이 {_hint_won(diff)} 높음"
                elif diff < 0:
                    cmp_txt = f"{other_type}이 {_hint_won(-diff)} 낮음"
                else:
                    cmp_txt = "동일"
                line = (f"같은 회사 {other_type} 비교: 현재 {cur_type} {_hint_won(cr.get('grand_total', 0))} · "
                        f"{other_type} {_hint_won(ro.get('grand_total', 0))} ({cmp_txt})")
                msg = f"{comp} {prem_str} {week} {other_type}".strip()
                hints.append({"line": line, "message": msg, "label": f"↪ {other_type} 보기"})
            except Exception:
                pass

    # 3) 같은 회사 다른 주차와 비교 (현재 주차가 대기중이어도 데이터가 있는 주차와 비교)
    if week:
        other_weeks = []
        for wk, w_obj in (dec_nonlife_weeks() or {}).items():
            if wk == week:
                continue
            ckey = _hint_nonlife_comp_key(comp, w_obj or {})
            if not ckey:
                continue
            try:
                rw = calculate_nonlife(comp, "주력보종" if cur_type != "일반" else "일반 인보험", prem, cur_type,
                                       cr.get("continuous_mode", "none"), requested_week=wk)
            except Exception:
                continue
            if rw.get("month_pending"):
                continue
            other_weeks.append((week_index(wk), wk, rw))
        other_weeks.sort()
        if other_weeks:
            # 현재 주차에 가장 가까운 이전 주차 1개 + 다음 주차 1개까지
            cur_i = week_index(week)
            prevs = [x for x in other_weeks if x[0] < cur_i]
            nxts = [x for x in other_weeks if x[0] > cur_i]
            picks = (prevs[-1:] if prevs else []) + (nxts[:1] if nxts else [])
            parts = []
            for _, wk, rw in picks:
                parts.append(f"{wk} {_hint_won(rw.get('grand_total', 0))}")
            if parts:
                line = f"주차별 비교({_hint_won(prem)}): " + " · ".join(parts) + f" · 현재 {week} {_hint_won(cr.get('grand_total', 0))}"
                target = picks[0][1]
                msg = f"{target} {comp} {prem_str}".strip()
                hints.append({"line": line, "message": msg, "label": f"↪ {target} 보기"})

    # 4) 시상 구간 경계
    tier = _hint_nonlife_tier(cr)
    if tier:
        hints.append({"line": tier["line"], "message": tier["message"], "label": tier["label"]})

    return hints


def _hint_life_messages(cr: Dict[str, Any]):
    """생보사 계산 결과용 동적 힌트(같은 회사 TOP·납기 비교·타사 비교·구간 경계)."""
    comp = cr.get("company", "")
    prem = int(cr.get("premium") or 0)
    prem_str = _hint_prem_str(prem)
    hints = []
    if prem <= 0 or cr.get("month_pending"):
        return hints
    group, cur_item = _hint_find_life_group(cr)

    # 1) 같은 회사·같은 납기 다른 상품 TOP3
    peers, same_pending = _hint_life_peer_candidates(cr, group, cur_item, same_company=True, limit=3)
    if peers:
        parts = [f"{i}위 {p['short']} {_hint_won(p['res'].get('grand_total', 0))}" for i, p in enumerate(peers, 1)]
        line = f"같은 회사 같은 납기 TOP{len(peers)}: " + " · ".join(parts)
        if same_pending:
            line += f" · 시책 업데이트중 {same_pending}건 제외"
        top = peers[0]
        msg = _hint_life_message(comp, top['short'], top['gubun'], top['term'], prem_str, cr)
        hints.append({"line": line, "message": msg, "label": "↪ 같은회사 1위"})
    elif same_pending:
        hints.append({"line": f"같은 회사 같은 납기 다른 상품 {same_pending}건 시책 업데이트중"})

    # 2) 같은 상품 납기별 비교 (20년납↑ 등 20년납 이상 표기는 20년납 기준으로 묶어 계산)
    opts, others = _hint_life_term_options(cr, group, cur_item)
    if others:
        parts = []
        for o in opts[:4]:
            parts.append(f"{o['term']} {_hint_won(o['res'].get('grand_total', 0))}")
        has_20plus = any(_hint_term_key(o.get('term', '')) == '20년납' and ('↑' in (o.get('term') or '') or '이상' in (o.get('term') or '')) for o in opts)
        line = ("납기별 비교(20년납↑=20년납 기준): " if has_20plus else "납기별 비교: ") + " · ".join(parts)
        # 현재보다 총수령이 큰 대안이 있으면 그 납기, 없으면 가장 높은 대안
        best = max(others, key=lambda x: x['res'].get('grand_total', 0))
        msg = _hint_life_message(comp, clean_prod_short_name(group['full_product']) if group else clean_product_display_name(cr.get('product_name', '')), best['gubun'], best['term'], prem_str, cr)
        hints.append({"line": line, "message": msg, "label": f"↪ {best['term']} 보기"[:14]})

    # 3) 타사 유사 상품(같은 종·같은 형·같은 납기) TOP3
    fam = _hint_family(group['full_product']) if group else _hint_family(cr.get("product_name", ""))
    opp, opending = _hint_life_peer_candidates(cr, group, cur_item, same_company=False, limit=3)
    if opp:
        parts = [f"{i}위 {p['comp']} {p['short']} {_hint_won(p['res'].get('grand_total', 0))}" for i, p in enumerate(opp, 1)]
        line = f"타사 {fam or '유사'} 같은 납기 TOP{len(opp)}: " + " · ".join(parts)
        if opending:
            line += f" · 시책 업데이트중 {opending}건 제외"
        top = opp[0]
        msg = _hint_life_message(top['comp'], top['short'], top['gubun'], top['term'], prem_str, cr)
        hints.append({"line": line, "message": msg, "label": f"↪ 타사 {top['comp']}"[:14]})

    # 4) 시상 구간 경계
    tier = _hint_life_tier(cr, group, cur_item)
    if tier:
        if group:
            g_for_btn = cr.get("gubun", "") or (cur_item.get('gubun', '') if cur_item else '')
            msg = _hint_life_message(comp, clean_prod_short_name(group['full_product']), g_for_btn,
                                     cr.get("term", ""), _hint_prem_str(tier['prem']), cr)
        else:
            msg = f"{comp} {clean_product_display_name(cr.get('product_name', ''))} {_hint_prem_str(tier['prem'])} {cr.get('term', '')}".strip()
        hints.append({"line": tier["line"], "message": msg, "label": tier["label"]})

    # 납기·형이 특이해 위 후보가 거의 없으면 같은 회사 같은 상품군의 다른 납기 상품으로 채운다
    if len(hints) < 2:
        extra = _hint_life_same_company_any_term(cr, group, cur_item)
        if extra:
            hints.append(extra)

    return hints


def _hint_basis_line(cr: Dict[str, Any]) -> str:
    if cr.get("category") == "손해보험":
        return (f"📋 계산 근거 보기 — 적용 요율·시상 항목·12월 {cr.get('week', '')} 시책 기준"
                f"({cr.get('period', '')})")
    return (f"📋 계산 근거 보기 — 적용 요율·시상 항목·S환산 조견표 "
            f"{LIFE_TABLE_CRITERIA_DATE} 기준")


def build_dynamic_hints(calc_result: Dict[str, Any]):
    """(힌트 텍스트, 힌트 퀵버튼 목록) 반환. 힌트 3~5개를 항상 같은 형식으로 만든다."""
    cr = calc_result or {}
    prem = int(cr.get("premium") or 0)
    if prem <= 0:
        return "", []
    content = []
    if cr.get("category") == "손해보험":
        content = _hint_nonlife_messages(cr)
    else:
        content = _hint_life_messages(cr)
    content = content[:HINT_MAX_CONTENT]

    # 힌트가 3개 미만이면 같은 상품의 금액대별 총수령 비교로 채운다(임의 계산 없이 엔진 재계산).
    if len(content) < 2 and cr.get("category") != "손해보험":
        try:
            amounts = [100000, 200000, 300000]
            if prem not in amounts:
                amounts.append(prem)
                amounts = sorted(set(amounts))[:4]
            parts = []
            alt_ctx = None
            for a in amounts:
                if cr.get("category") == "생명보험":
                    r = calculate_life(cr.get("company", ""), cr.get("product_name", ""), a,
                                       cr.get("s_factor", 1000.0), cr.get("term", ""),
                                       cr.get("incentive_type", "전략"), cr.get("continuous_mode", "none"),
                                       contract_type=cr.get("contract_type", "개인") or "개인",
                                       gubun=cr.get("gubun", ""))
                else:
                    continue
                parts.append(f"{a // 10000}만 {_hint_won(r.get('grand_total', 0))}")
            if parts:
                top_a = amounts[-1]
                line = "금액대별 총수령: " + " · ".join(parts)
                msg = f"{cr.get('company', '')} {clean_product_display_name(cr.get('product_name', ''))} {_hint_prem_str(top_a)} {cr.get('term', '')}".strip()
                content.append({"line": line, "message": msg, "label": f"↪ {top_a // 10000}만 보기"})
        except Exception:
            pass

    # 그래도 2개 미만이면(힌트+근거 합계 3개를 채우기 위해) 금액만 바꿔 재계산하는 힌트를 더한다.
    if len(content) < 2 and cr.get("category") != "손해보험":
        try:
            alt_amount = 300000 if prem != 300000 else 500000
            if cr.get("category") == "생명보험":
                r_alt = calculate_life(cr.get("company", ""), cr.get("product_name", ""), alt_amount,
                                       cr.get("s_factor", 1000.0), cr.get("term", ""),
                                       cr.get("incentive_type", "전략"), cr.get("continuous_mode", "none"),
                                       contract_type=cr.get("contract_type", "개인") or "개인",
                                       gubun=cr.get("gubun", ""))
                line = (f"금액만 바꿔 보기: {_hint_won(alt_amount)} 기준 총 "
                        f"{_hint_won(r_alt.get('grand_total', 0))}(금액만 입력하면 같은 조건으로 재계산)")
                content.append({"line": line, "message": f"{alt_amount // 10000}만",
                                "label": f"↪ {alt_amount // 10000}만 재계산"})
        except Exception:
            pass

    hint_qrs = []
    lines = []
    for i, h in enumerate(content, 1):
        lines.append(f"{i}) {h['line']}")
        m = h.get("message") or ""
        if m:
            lbl = h.get("label") or ("↪ 보기")
            if len(lbl) > 14:
                lbl = lbl[:13] + "…"
            hint_qrs.append({"messageText": m, "action": "message", "label": lbl})
    # 마지막 힌트: 계산 근거 보기
    n = len(lines) + 1
    lines.append(f"{n}) {_hint_basis_line(cr)}")
    hint_qrs.append({"messageText": HINT_BASIS_QUERY, "action": "message", "label": "📋 산출근거"})

    if not lines:
        return "", []
    header = (f"🔎 이어서 보기(총수령=수수료+시상) · {cr.get('company', '')} "
              f"{clean_product_display_name(cr.get('product_name', ''))}"
              + (f" · {cr.get('term', '')}" if cr.get('category') != '손해보험' and cr.get('term') else "")
              + f" · {_hint_won(prem)}")
    return header + "\n" + "\n".join(lines), hint_qrs


def _recalc_from_ctx(prev_ctx: Dict[str, Any]) -> Dict[str, Any]:
    if prev_ctx.get("category") == "손해보험":
        return calculate_nonlife(
            prev_ctx.get("company", "현대해상"),
            prev_ctx.get("product_name", "주력보종"),
            prev_ctx.get("premium", 200000),
            prev_ctx.get("incentive_type", "주력"),
            prev_ctx.get("continuous_mode", "none"),
            requested_week=prev_ctx.get("requested_week")
        )
    return calculate_life(
        company=prev_ctx.get("company", ""),
        product_name=prev_ctx.get("product_name", ""),
        premium=prev_ctx.get("premium", 200000),
        s_factor=prev_ctx.get("s_factor", 1000.0),
        term=prev_ctx.get("term", "10년납"),
        incentive_type=prev_ctx.get("incentive_type", "전략"),
        continuous_mode=prev_ctx.get("continuous_mode", "none"),
        contract_type=prev_ctx.get("contract_type", "개인"),
        gubun=prev_ctx.get("gubun", "")
    )


def build_basis_detail_response(prev_ctx: Dict[str, Any]) -> Dict[str, Any]:
    """'계산 근거 보기' — 직전 계산의 적용 요율·시상 항목·조견표 기준일을 그대로 보여 준다."""
    try:
        cr = _recalc_from_ctx(prev_ctx)
    except Exception:
        return build_fallback_response()
    cat = cr.get("category", "")
    comp = cr.get("company", "")
    prod = clean_product_display_name(cr.get("product_name", ""))
    term = cr.get("term", "")
    gubun = cr.get("gubun", "") or ""
    prem = int(cr.get("premium") or 0)
    head = f"📋 계산 근거 — [{cat}] {comp} · {prod}"
    if cat != "손해보험" and term:
        head += f" · {term}"
    if gubun and gubun not in prod:
        head += f" · {gubun}"
    head += f" · 월 {prem:,}원"

    lines = [head]
    lines.append(f"• S환산: {cr.get('conversion_rate', 0):.1f}% (s_factor {cr.get('s_factor', 0):g}) → S환산성적 {cr.get('s_grade', 0):,}원")
    lines.append(f"• 수수료: 익월 {cr.get('next_month_comm_rate', 0):.0f}% {cr.get('next_month_comm', 0):,}원 + "
                 f"분급 {cr.get('installment_comm_rate', 0):.0f}% {cr.get('installment_comm', 0):,}원 = {cr.get('total_comm', 0):,}원")
    lines.append(f"• 시상: 익월시상 {cr.get('next_month_inc_rate', 0):.0f}% {cr.get('next_month_inc', 0):,}원 + "
                 f"13회차/분할 {cr.get('split_inc_rate', 0):.0f}% {cr.get('split_inc', 0):,}원 = {cr.get('total_inc', 0):,}원({cr.get('total_inc_rate', 0):g}%)")
    if (cr.get("sy_inc") or 0) > 0:
        lines.append(f"• 15회차 SKY(13회 입금 후): {cr.get('sy_inc_rate', 0):.0f}% {cr.get('sy_inc', 0):,}원")
    lines.append(f"• 시상 산출: {cr.get('basis_desc', '')}")
    if cr.get("cont_desc"):
        lines.append(f"• 연속 시상 조건: {cr.get('cont_desc')}")
    if cr.get("not_listed"):
        lines.append("• 시책지 미수록 상품 — 시상 업데이트중(수수료는 S환산 기준)")
    if cr.get("month_pending"):
        lines.append("• 12월 시책지 업로드 대기중 — 시상 업데이트중(업로드 시 자동 반영)")
    if cat == "손해보험":
        lines.append(f"• 기준: 12월 {cr.get('week', '')} 손보 시책 [적용기간: {cr.get('period', '')}] · 92% 환산 · 전단지 {cr.get('flyer', '') or '대기중'}")
    else:
        lines.append(f"• 기준: 12월 원수사 시책지 · S환산 조견표 {LIFE_TABLE_CRITERIA_DATE} 기준")
        tk = _hint_term_key(term)
        if tk == '20년납' and term.replace(' ', '') not in ('20년납',):
            lines.append("• 20년납 이상 표기(20년납↑·20년납이상)는 20년납 기준으로 산입")
    lines.append(f"• 최종 합계(수수료+시상): {cr.get('grand_total', 0):,}원")

    qr = with_top10_quick([
        {"messageText": "계산초기화", "action": "message", "label": "🔄 계산초기화"},
        {"messageText": "도움말", "action": "message", "label": "💡 사용법"},
    ])
    return {
        "version": "2.0",
        "template": {
            "outputs": [{"simpleText": {"text": "\n".join(lines)}}],
            "quickReplies": qr,
        },
    }


def build_kakao_response(calc_result: Dict[str, Any]) -> Dict[str, Any]:
    cat = calc_result.get("category", "")
    comp = calc_result.get("company", "")
    prod = calc_result.get("product_name", "")
    prem = calc_result.get("premium", 0)
    term = calc_result.get("term", "")
    
    prem_man = prem // 10000
    prem_str = f"{prem_man}만원" if prem_man > 0 else f"{prem:,}원"
    
    conv_rate = calc_result.get("conversion_rate", 0.0)
    s_grade = calc_result.get("s_grade", 0)
    
    next_comm = calc_result.get("next_month_comm", 0)
    next_comm_rate = calc_result.get("next_month_comm_rate", 0.0)
    inst_comm = calc_result.get("installment_comm", 0)
    inst_comm_rate = calc_result.get("installment_comm_rate", 0.0)
    tot_comm = calc_result.get("total_comm", 0)
    
    next_inc = calc_result.get("next_month_inc", 0)
    next_inc_rate = calc_result.get("next_month_inc_rate", 0.0)
    split_inc = calc_result.get("split_inc", 0)
    split_inc_rate = calc_result.get("split_inc_rate", 0.0)
    tot_inc = calc_result.get("total_inc", 0)
    tot_inc_rate = calc_result.get("total_inc_rate", 0.0)
    
    tot_next = calc_result.get("total_next_month", 0)
    tot_split = calc_result.get("total_split", 0)
    grand_total = calc_result.get("grand_total", 0)
    
    basis_desc = calc_result.get("basis_desc", "")
    cont_bonus_rate = calc_result.get("cont_bonus_rate", 0.0)
    c1_amount = calc_result.get("c1_amount", 0)
    c2_amount = calc_result.get("c2_amount", 0)
    is_heungkuk = calc_result.get("is_heungkuk", False)
    c_mode = calc_result.get("continuous_mode", "none")
    
    item_list = [
        {"title": "월 보험료 (월납)", "description": f"{prem:,}원"},
        {"title": f"S환산성적 ({conv_rate:.1f}%)", "description": f"{s_grade:,}원"},
        {"title": f"수수료 합계", "description": f"{tot_comm:,}원"},
        {"title": f"  • 익월 ({next_comm_rate:.0f}%)", "description": f"{next_comm:,}원"},
        {"title": f"  • 분급 ({inst_comm_rate:.0f}%)", "description": f"{inst_comm:,}원"},
        {"title": f"시상금 합계 ({tot_inc_rate:.0f}%)", "description": f"{tot_inc:,}원"},
        {"title": f"  • 익월시상 ({next_inc_rate:.0f}%)", "description": f"{next_inc:,}원"},
        {"title": f"  • 13회차/분할 ({split_inc_rate:.0f}%)", "description": f"{split_inc:,}원"},
        {"title": "────────────────", "description": "──────────"},
        {"title": "⚡ 익월 총수령 (수수료+시상)", "description": f"{tot_next:,}원"},
        {"title": "⏳ 분할/13회 총수령", "description": f"{tot_split:,}원"}
    ]
    
    # v3.9.29: 15회차 지급분(DB 더블업 SKY 건강종신 등)은 13회차/분할 앞에 별도 줄로 표시
    if (calc_result.get("sy_inc") or 0) > 0:
        item_list.insert(len(item_list) - 3, {
            "title": f"  • 15회차 SKY ({calc_result.get('sy_inc_rate', 0):.0f}%)",
            "description": f"{calc_result.get('sy_inc', 0):,}원"
        })

    quick_replies = [
        {"messageText": "사용법", "action": "message", "label": "💡 사용법 (회사 상품 금액)"}
    ]
    
    if is_heungkuk:
        c2_man = c2_amount // 10000
        if c_mode != "none":
            quick_replies.append({
                "messageText": f"흥국생명 {prod} {prem_str} {term}".strip(),
                "action": "message",
                "label": "↩️ 단건 시상으로 보기"
            })
        # v3.9.12 3~4주차: 연속시상은 핑크멤버스 1종 (11~12월 연속가동은 1~2주차 종료 — 버튼 제거)
        _pink_applied = any(k in c_mode for k in ("c2", "핑크", "both", "all", "full", "풀",
                                                  "모두", "둘다", "연속포함", "true"))
        if not _pink_applied and c2_man > 0:
            quick_replies.append({
                "messageText": " ".join(x for x in ["흥국생명", prod, prem_str, term, "핑크멤버스 포함"] if x),
                "action": "message",
                "label": f"🌸 핑크멤버스 (+{c2_man}만)"
            })
    else:
        if cont_bonus_rate > 0:
            if c_mode != "none":
                quick_replies.append({
                    "messageText": f"{comp} {prod} {prem_str} {term}".strip(),
                    "action": "message",
                    "label": "↩️ 단건 시상으로 보기"
                })
            else:
                quick_replies.append({
                    "messageText": f"{comp} {prod} {prem_str} {term} 연속포함".strip(),
                    "action": "message",
                    "label": f"🔥 연속포함 (+{int(round(prem * cont_bonus_rate // 10000))}만)"
                })
            
    week = calc_result.get("week", "")
    period = calc_result.get("period", "")
    is_fallback = calc_result.get("is_fallback", False)
    target_week = calc_result.get("target_week") or week
    
    comp_clean = comp.replace('생명', '').replace('손보', '').replace('화재', '').replace('라이프', '')
    quick_replies.append({
        "messageText": f"비교선택:{comp}|{prod}|{prem_str}|{term}",
        "action": "message",
        "label": "⚖️ 비교하기"
    })
    quick_replies.append({
        "messageText": "계산초기화",
        "action": "message",
        "label": "🔄 계산초기화"
    })
    if cat == "손해보험":
        # 계산에 쓰인 주차와 대기 중인 주차를 그대로 버튼으로 제공 (v3.8.10: 1·2주차 고정 제거)
        wk_buttons = [w for w in [week, target_week] if w]
        wk_buttons = list(dict.fromkeys(wk_buttons)) or ["1주차", "2주차"]
        for wk_label in wk_buttons[:2]:
            quick_replies.append({
                "messageText": f"{wk_label} {comp} 10만원",
                "action": "message",
                "label": f"{wk_label} 계산"
            })
    else:
        quick_replies.extend([
            {"messageText": f"{comp} {prod} 10만원 {term}".strip(), "action": "message", "label": "10만 계산"},
            {"messageText": f"{comp} {prod} 20만원 {term}".strip(), "action": "message", "label": "20만 계산"}
        ])
    
    month_pending = calc_result.get("month_pending", False)
    nl_month = nonlife_month_label()
    basis_text = f"💡 시상 산출근거: {basis_desc}"
    if cat == "손해보험":
        if month_pending:
            basis_text += f"\n(※ {nl_month} 기준 · {nl_month} {week} 손보 시책지 업로드 대기중 — 시상 0원, 수수료는 92% 환산 기준 정상 계산. [업로드 시 자동 반영])"
        elif is_fallback:
            basis_text += f"\n(※ 현재 {nl_month} {week}({period}) 기준이며, {target_week} 시책지 업로드 시 즉시 자동 갱신됩니다)"
        elif period:
            basis_text += f"\n(※ {nl_month} {week} 시책 기준 [적용기간: {period}])"
    elif month_pending:
        basis_text += f"\n(※ 12월 기준 · {comp} 원수사 시책지 업로드 대기중 — 원수사 시상 0원. 수수료는 S환산 기준 정상 계산)"
    elif is_heungkuk and c_mode == "none":
        basis_text += ("\n(※ 3~4주차(12.14~27) 연속시상은 핑크멤버스 1종 — "
                       "아래 [🌸 핑크멤버스] 버튼으로 합산됩니다. 11~12월 연속가동은 1~2주차(12.13) 종료)")
    elif not is_heungkuk and c_mode == "none" and cont_bonus_rate > 0:
        basis_text += f"\n(※ 연속가동 시상은 아래 [🔥 연속포함] 버튼을 누르면 즉시 합산됩니다)"

    # v3.9.17: 방금 계산한 상품·금액·납기 맥락에서 매번 새로 만드는 '이어서 보기' 힌트
    hint_text, hint_qrs = build_dynamic_hints(calc_result)
    if hint_text:
        basis_text += "\n\n" + hint_text

    if cat == "손해보험":
        if month_pending:
            card_desc = f"{clean_product_display_name(prod)} · {nl_month} {week} [시책지 대기중 · 시상 0원]"

        elif is_fallback:
            card_desc = f"{clean_product_display_name(prod)} · {nl_month} {week}({period}) [{target_week} 대기]"
        else:
            card_desc = f"{clean_product_display_name(prod)} · {nl_month} {week}({period})"
        if month_pending:
            flyer_btn_label = f"📑 {comp} {nl_month} 시책지 대기중"
        else:
            flyer_btn_label = f"📑 {comp} {week} 시책지 보기" if week else f"📑 {comp} 시책지 보기"
        flyer_query = f"?week={urllib.parse.quote(week)}" if week else ""
        flyer_btn_url = f"https://skyblue-kakao-bot.onrender.com/flyer/{urllib.parse.quote(comp)}{flyer_query}"
    else:
        # 납기 칸이 '-'인 상품(농협 행복한NH경영인정기 등)은 카드에 형(구분)을 보여 준다 (v3.9.11)
        _desc_term = term
        if not _desc_term or str(_desc_term).strip() in ('-', 'None'):
            _desc_term = calc_result.get('gubun', '') or ''
        card_desc = f"{clean_product_display_name(prod)} · {_desc_term}" if _desc_term and str(_desc_term).strip() != '-' else clean_product_display_name(prod)
        flyer_btn_label = f"📑 {comp} 12월 시책지 대기중" if month_pending else f"📑 {comp} 시책지 보기"
        flyer_btn_url = f"https://skyblue-kakao-bot.onrender.com/flyer/{urllib.parse.quote(comp)}"
        
    return {
        "version": "2.0",
        "template": {
            "outputs": [
                {
                    "itemCard": {
                        "imageTitle": {
                            "title": f"[{cat}] {comp}",
                            "description": card_desc
                        },
                        "title": f"총 수령액 {grand_total:,}원",
                        "itemList": item_list,
                        "itemListSummary": {
                            "title": "최종 합계 (수수료 + 시상)",
                            "description": f"{grand_total:,}원"
                        },
                        "buttons": [
                            {
                                "label": flyer_btn_label,
                                "action": "webLink",
                                "webLinkUrl": flyer_btn_url
                            }
                        ]
                    }
                },
                {
                    "simpleText": {
                        "text": basis_text
                    }
                }
            ],
            "quickReplies": with_top10_quick(_compose_calc_quick_replies(quick_replies, hint_qrs), TOP10_QUICK_MAX)
        }
    }


def _compose_calc_quick_replies(existing: List[Dict[str, Any]], hint_qrs: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
    """계산 카드 퀵버튼 순서: 연속/핑크 같은 기존 연계질문 → 이어서 보기 힌트 → 비교하기·초기화 → 사용법 → 금액 버튼.
    카카오톡 quickReplies는 최대 10개(TOP10 포함)라 낮은 우선순위 버튼부터 잘린다."""
    special, usage, compare, reset, amounts = [], [], [], [], []
    for q in (existing or []):
        if not isinstance(q, dict):
            continue
        lbl = q.get("label", "")
        if any(k in lbl for k in ("연속", "핑크", "단건")):
            special.append(q)
        elif "사용법" in lbl:
            usage.append(q)
        elif "비교하기" in lbl:
            compare.append(q)
        elif "계산초기화" in lbl:
            reset.append(q)
        else:
            amounts.append(q)
    ordered = special + list(hint_qrs or []) + compare + reset + usage + amounts
    out, seen = [], set()
    for q in ordered:
        key = (q.get("messageText", ""), q.get("label", ""))
        if key in seen:
            continue
        seen.add(key)
        out.append(q)
    return out


def build_recalc_response(prev_ctx: Dict[str, Any], new_premium: int) -> Tuple[Dict[str, Any], Dict[str, Any]]:
    """직전 계산 조건(회사·상품·납기·형/종·주차·연속여부)을 그대로 두고 금액만 바꿔 재계산 (v3.8.8)."""
    if prev_ctx.get("category") == "손해보험":
        calc_res = calculate_nonlife(
            prev_ctx.get("company", "현대해상"),
            prev_ctx.get("product_name", "주력보종"),
            new_premium,
            prev_ctx.get("incentive_type", "주력"),
            prev_ctx.get("continuous_mode", "none"),
            requested_week=prev_ctx.get("requested_week")
        )
    else:
        calc_res = calculate_life(
            company=prev_ctx.get("company", ""),
            product_name=prev_ctx.get("product_name", ""),
            premium=new_premium,
            s_factor=prev_ctx.get("s_factor", 1000.0),
            term=prev_ctx.get("term", "10년납"),
            incentive_type=prev_ctx.get("incentive_type", "전략"),
            continuous_mode=prev_ctx.get("continuous_mode", "none"),
            contract_type=prev_ctx.get("contract_type", "개인"),
            gubun=prev_ctx.get("gubun", "")
        )

    resp = build_kakao_response(calc_res)

    prod_label = clean_product_display_name(calc_res.get("product_name", ""))
    term_label = calc_res.get("term", "")
    cond = f"{calc_res.get('company', '')} · {prod_label}"
    if calc_res.get("category") != "손해보험" and term_label:
        cond += f" · {term_label}"
    note = {
        "simpleText": {
            "text": (
                f"🔁 금액만 재계산했습니다 (같은 상품·동일 조건)\n"
                f"👉 {cond} · 월 {new_premium:,}원"
            )
        }
    }
    resp["template"]["outputs"] = [note] + resp["template"]["outputs"]

    # 재계산 결과에도 동적 힌트와 [⚖️ 비교하기]·[🔄 계산초기화]를 그대로 남긴다 (v3.9.17)
    qr = [q for q in resp["template"].get("quickReplies", []) if q.get("messageText") != TOP10_QUICK.get("messageText")]
    labels = " ".join(q.get("label", "") for q in qr)
    if "비교하기" not in labels:
        prem_man = new_premium // 10000
        prem_str = f"{prem_man}만원" if prem_man > 0 else f"{new_premium:,}원"
        qr.append({
            "messageText": f"비교선택:{calc_res.get('company', '')}|{calc_res.get('product_name', '')}|{prem_str}|{calc_res.get('term', '')}",
            "action": "message",
            "label": "⚖️ 비교하기"
        })
    if "계산초기화" not in labels:
        qr.append({"messageText": "계산초기화", "action": "message", "label": "🔄 계산초기화"})
    resp["template"]["quickReplies"] = with_top10_quick(qr, TOP10_QUICK_MAX)
    return resp, calc_res


def build_help_response() -> Dict[str, Any]:
    help_text = (
        "🤖 스카이블루에셋 정산 계산기\n\n"
        "회사명, 상품명, 금액을 입력하시면 익월/분급 수수료와 해당 월 공식 시상금을 즉시 계산해 드립니다.\n\n"
        "📌 [단건 계산 예시]\n"
        "• DB생명 100만 (신상품 더블업 암치료보장)\n"
        "• KB손보 20만 (주력 2주차)\n"
        "• 흥국생명 오튼튼 20만 20년납\n"
        "• 동양생명 쑥쑥어린이 30만 20년납\n"
        "• 한화생명 건강더한종신 50만\n"
        "• 메트라이프 달러종신 20만\n\n"
        "⚖️ [비교 계산]\n"
        "• 계산 후 [⚖️ 비교하기]를 누르면 원하는 상품과 좌우 카드로 직접 비교하실 수 있습니다!\n"
        "• [🔄 계산초기화]를 누르면 언제든 처음 화면으로 돌아옵니다.\n\n"
        "🔁 계산 결과에서 금액만 입력하면(예: 30만) 같은 조건으로 바로 재계산\n\n"
        "💡 회사명과 금액만 입력하시면 상품 > 납기 > 형 순서로 연계 질문을 통해 손쉽게 선택하실 수 있습니다!"
    )
    return {
        "version": "2.0",
        "template": {
            "outputs": [{"simpleText": {"text": help_text}}],
            "quickReplies": with_top10_quick([
                {"messageText": "DB생명 100만", "action": "message", "label": "DB생명 100만"},
                {"messageText": "KB손보 20만", "action": "message", "label": "KB손보 20만"},
                {"messageText": "흥국생명 오튼튼 20만 20년납", "action": "message", "label": "흥국 오튼튼 20만"},
                {"messageText": "동양생명 쑥쑥어린이 30만 20년납", "action": "message", "label": "동양 쑥쑥 30만"},
                {"messageText": "한화생명 건강더한종신 50만원", "action": "message", "label": "한화 건강더한 50만"},
                {"messageText": "계산초기화", "action": "message", "label": "🔄 계산초기화"}
            ])
        }
    }


@app.get("/")
def health_check():
    return {
        "status": "healthy",
        "service": "스카이블루에셋 카카오 챗봇 스킬 서버",
        "version": app.version,
        "total_life_products": len(LIFE_PRODUCTS)
    }


@app.get("/api/dashboard-ref")
def api_dashboard_ref():
    """소득면담 대시보드(__REF_DATA__) 12월 실시간 연동용 데이터 (v3.9.18).

    - 생보 원수사 시상 규칙: 12월 시책 로직을 조견표 878행에 평가해 생성
    - SKY 12월 영업지원안(종신전략·건강전략·DB 더블업 건강종신)
    - 손보 12월 최신 주차 기본요율(시책지 미업로드 회사 0원)
    로컬 HTML(file://)에서도 호출할 수 있도록 CORS 헤더를 허용한다.
    """
    import dashboard_ref
    from fastapi.responses import JSONResponse
    data = dashboard_ref.build_dashboard_ref(app.version)
    return JSONResponse(content=data, headers={
        "Access-Control-Allow-Origin": "*",
        "Cache-Control": "no-cache",
    })


@app.get("/flyer-img/{filename}")
def get_flyer_img(filename: str):
    import os
    from fastapi.responses import FileResponse, JSONResponse
    safe_name = os.path.basename(filename)
    path = os.path.join("flyers", safe_name)
    if os.path.isfile(path):
        return FileResponse(path)
    # 저장소 비공개 전환(v3.9.8): raw.githubusercontent.com 폴백은 404가 되므로 제거.
    return JSONResponse({"error": "not_found", "filename": safe_name}, status_code=404)


def _pending_flyer_html(comp_name: str, week: Optional[str] = None) -> HTMLResponse:
    """12월 시책지 미등록 회사용 안내 페이지 (v3.9.1) — 11월 전단지를 대신 띄우지 않는다."""
    is_nonlife = bool(nonlife_company_display_name(comp_name))
    week_txt = f" {week}" if week else ""
    if is_nonlife:
        nl = nonlife_month_label()
        title = f"{comp_name} {nl}{week_txt} 시책지 대기중"
        body = (
            f"<p>{nl} 손해보험 시책지가 아직 업로드되지 않았습니다.</p>"
            "<p>11월 주차 시책지는 12월 기준이 아니므로 안내하지 않습니다.</p>"
            "<p>지금은 수수료(92% 환산)만 정상 계산되고 시상은 0원입니다.<br>"
            "[12월 손보 시책지 업로드 대기중 · 업로드 시 자동 반영]</p>"
        )
    else:
        title = f"{comp_name} 12월 시책지 미등록"
        body = (
            "<p>12월 원수사 시책지가 아직 업로드되지 않았습니다.</p>"
            "<p>11월 시책지는 12월 기준이 아니므로 안내하지 않습니다.</p>"
            "<p>지금은 수수료(S환산·분급)만 정상 계산되고 원수사 시상은 0원(대기중)입니다.<br>"
            "12월 시책지가 올라오는 대로 자동 반영됩니다.</p>"
        )
    html = f"""<!DOCTYPE html>
<html lang="ko"><head><meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0, user-scalable=yes">
<title>{title}</title>
<style>body{{margin:0;padding:24px;background:#0f172a;color:#f8fafc;font-family:-apple-system,BlinkMacSystemFont,'Segoe UI',Roboto,sans-serif;line-height:1.7}}h1{{font-size:18px}}p{{font-size:15px;color:#cbd5e1}}</style>
</head><body><h1>📑 {title}</h1>{body}</body></html>"""
    return HTMLResponse(content=html)


@app.get("/flyer/{company_name}")
def view_flyer_html(company_name: str, week: Optional[str] = None):
    matched_k, filename = find_flyer(company_name, week=week)
    if not filename:
        return _pending_flyer_html(matched_k, week=week)
    month_label = "12월" if "_12월" in filename else "11월"
    encoded_filename = urllib.parse.quote(filename)
    abs_img_url = f"https://skyblue-kakao-bot.onrender.com/flyer-img/{encoded_filename}"
    local_img_url = f"/flyer-img/{encoded_filename}"
    week_str = f" ({week})" if week else ""
    
    if "신한" in matched_k and "_11월" in filename:
        pages = ["신한라이프_11월_p1.png", "신한라이프_11월_p2.png", "신한라이프_11월_p3.png"]
        img_tags = "".join([f'<div style="margin-bottom:16px;"><img src="https://skyblue-kakao-bot.onrender.com/flyer-img/{urllib.parse.quote(p)}" alt="신한라이프 시책지 {i+1}페이지"><p style="text-align:center;font-size:12px;color:#94a3b8;margin:6px 0 20px;">[ {i+1} / 3 페이지 ]</p></div>' for i, p in enumerate(pages)])
    elif "신한" in matched_k and ("신한라이프_12월" in filename or "신한라이프_건강_12월" in filename):
        # 12월 신한라이프는 시책지 2종 — ① 건강보험 프로모션 ② 상품별 익월 시상(GA소식지) (v3.9.65 건강 본편 교체)
        pages = [("신한라이프_건강_12월.jpg", "12월 건강보험 프로모션 (1~4주차·연속·집중연속·연말·멤버십)"),
                 ("신한라이프_종신_12월.jpg", "12월 상품별 시상 (건강 익월 250% · 종신·정기·연금·변액)")]
        img_tags = "".join([f'<div style="margin-bottom:16px;"><img src="https://skyblue-kakao-bot.onrender.com/flyer-img/{urllib.parse.quote(p)}" alt="신한라이프 {label}"><p style="text-align:center;font-size:12px;color:#94a3b8;margin:6px 0 20px;">[ {i+1} / 2 · {label} ]</p></div>' for i, (p, label) in enumerate(pages)])
    else:
        img_tags = f'<img src="{local_img_url}" alt="{matched_k} 시책지">'
        
    html = f"""<!DOCTYPE html>
<html lang="ko">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0, user-scalable=yes">
    <title>{matched_k} {month_label}{week_str} 공식 시책지</title>
    <style>
        body {{
            margin: 0;
            padding: 0;
            background-color: #0f172a;
            color: #f8fafc;
            font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, "Helvetica Neue", Arial, sans-serif;
            display: flex;
            flex-direction: column;
            align-items: center;
        }}
        .header {{
            position: sticky;
            top: 0;
            width: 100%;
            max-width: 800px;
            background-color: #1e293b;
            padding: 12px 16px;
            box-sizing: border-box;
            display: flex;
            justify-content: space-between;
            align-items: center;
            border-bottom: 1px solid #334155;
            z-index: 100;
        }}
        .title {{
            font-size: 16px;
            font-weight: 700;
            margin: 0;
        }}
        .btn-group {{
            display: flex;
            gap: 8px;
        }}
        .action-btn {{
            background-color: #0284c7;
            color: white;
            text-decoration: none;
            padding: 6px 12px;
            border-radius: 6px;
            font-size: 13px;
            font-weight: 600;
        }}
        .action-btn.secondary {{
            background-color: #475569;
        }}
        .container {{
            width: 100%;
            max-width: 800px;
            padding: 8px 0;
            box-sizing: border-box;
        }}
        img {{
            width: 100%;
            height: auto;
            display: block;
        }}
    </style>
</head>
<body>
    <div class="header">
        <h1 class="title">📑 {matched_k} {month_label} 공식 시책지</h1>
        <div class="btn-group">
            <a class="action-btn secondary" href="{abs_img_url}" target="_blank">고화질 원본</a>
            <a class="action-btn" href="{local_img_url}" download>다운로드</a>
        </div>
    </div>
    <div class="container">
        {img_tags}
    </div>
</body>
</html>"""
    return HTMLResponse(content=html)


# ==========================================
# 6. 메인 카카오 스킬 라우터
# ==========================================

# ==========================================
# 0-1. 관리자 REST API (최총무 앱 전용)
# ==========================================
# v3.9.8 보안: 관리자 키를 코드에 두지 않고 Render 환경변수 ADMIN_KEY로만 받는다.
# 값이 비어 있으면 관리자 API는 전부 unauthorized(비활성)로 응답한다.
ADMIN_KEY = (os.environ.get("ADMIN_KEY") or "").strip()


def _is_admin_key(key: Optional[str]) -> bool:
    return bool(ADMIN_KEY) and key is not None and key.strip() == ADMIN_KEY


@app.get("/admin/users")
def get_admin_users(key: str = ""):
    if not _is_admin_key(key):
        return {"error": "unauthorized"}
    return AUTH_CACHE

@app.post("/admin/reload")
def admin_reload(key: str = ""):
    if not _is_admin_key(key):
        return {"error": "unauthorized"}
    load_auth_db()
    return {"ok": True, "msg": "Auth DB reloaded from GitHub"}


# ==========================================
# 0-2. 본부장 전용 웹 대시보드 (/dashboard) — v3.9.19
# ==========================================
# 보안 원칙:
#  - ADMIN_KEY는 Render 환경변수에만 둔다. HTML/코드/응답 본문에 절대 싣지 않는다.
#  - 미인증 GET /dashboard는 잠금 로그인 화면만 반환한다. dashboard.html(시책·코드 포함)은
#    유효한 HMAC-SHA256 세션 쿠키가 있을 때만 FileResponse로 내려준다.
#  - ADMIN_KEY 미설정 시 모든 인증은 fail-closed(503)로 차단한다.
DASHBOARD_SESSION_COOKIE = "skyblue_dashboard_session"
DASHBOARD_SESSION_TTL = 12 * 3600  # 12시간


def _dashboard_secret() -> bytes:
    return hmac.new((ADMIN_KEY or "").encode("utf-8"), b"skyblue-dashboard-session-v1", hashlib.sha256).digest()


def _issue_dashboard_token(now: Optional[int] = None) -> str:
    exp = int(now if now is not None else _now_ts()) + DASHBOARD_SESSION_TTL
    payload = f"v1.{exp}"
    sig = hmac.new(_dashboard_secret(), payload.encode("ascii"), hashlib.sha256).hexdigest()
    return f"{payload}.{sig}"


def _verify_dashboard_token(token: Optional[str]) -> bool:
    if not ADMIN_KEY or not token:
        return False
    try:
        parts = str(token).split(".")
        if len(parts) != 3 or parts[0] != "v1":
            return False
        exp = int(parts[1])
        if exp < int(_now_ts()):
            return False
        payload = f"{parts[0]}.{parts[1]}"
        good = hmac.new(_dashboard_secret(), payload.encode("ascii"), hashlib.sha256).hexdigest()
        return hmac.compare_digest(parts[2], good)
    except Exception:
        return False


def _dashboard_session_ok(request: Request) -> bool:
    return _verify_dashboard_token(request.cookies.get(DASHBOARD_SESSION_COOKIE))


def _dashboard_headers() -> Dict[str, str]:
    return {
        "Cache-Control": "no-store, no-cache, must-revalidate, max-age=0",
        "Pragma": "no-cache",
        "X-Content-Type-Options": "nosniff",
        "X-Frame-Options": "DENY",
        "Referrer-Policy": "no-referrer",
    }


def _set_dashboard_cookie(resp):
    resp.set_cookie(
        key=DASHBOARD_SESSION_COOKIE,
        value=_issue_dashboard_token(),
        max_age=DASHBOARD_SESSION_TTL,
        httponly=True,
        secure=True,
        samesite="lax",
        path="/",
    )
    return resp


def _clear_dashboard_cookie(resp):
    resp.delete_cookie(
        key=DASHBOARD_SESSION_COOKIE,
        path="/",
        httponly=True,
        secure=True,
        samesite="lax",
    )
    return resp


def _dashboard_login_page(error: Optional[str] = None, not_configured: bool = False) -> str:
    """잠금 화면 — 대시보드 본문·시책 데이터·스크립트를 전혀 포함하지 않는다."""
    import html as _html
    msg = ""
    if not_configured:
        msg = ('<div class="alert">Render 환경변수 <code>ADMIN_KEY</code> 설정이 필요합니다. '
               '환경변수 설정 후 재배포해 주세요.</div>')
    elif error:
        msg = f'<div class="alert">{_html.escape(error)}</div>'
    return f"""<!DOCTYPE html>
<html lang="ko"><head><meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<meta name="robots" content="noindex,nofollow">
<title>🔐 본부장 전용 대시보드 — 잠금</title>
<style>
*{{box-sizing:border-box}} body{{margin:0;min-height:100vh;display:flex;align-items:center;justify-content:center;background:linear-gradient(160deg,#0e1c36 0%,#16325c 100%);color:#eaf1fb;font-family:-apple-system,BlinkMacSystemFont,'Apple SD Gothic Neo','Malgun Gothic',sans-serif;padding:20px}}
.card{{width:100%;max-width:420px;background:#fff;color:#14213d;border-radius:20px;padding:30px 28px 26px;box-shadow:0 24px 70px rgba(0,0,0,.35)}}
.eyebrow{{font-size:11px;letter-spacing:.12em;color:#7c8aa5;font-weight:700;text-transform:uppercase}}
h1{{margin:8px 0 8px;font-size:23px;letter-spacing:-.02em}} p.sub{{margin:0 0 18px;font-size:13.5px;color:#4c5a75;line-height:1.6}}
label{{display:block;font-size:12px;font-weight:700;color:#4c5a75;margin-bottom:6px}}
input[type=password]{{width:100%;padding:13px 14px;border:1.5px solid #dbe3ef;border-radius:11px;font-size:16px;outline:none;background:#f8fafd;color:#14213d}}
input[type=password]:focus{{border-color:#3e63a6;box-shadow:0 0 0 3px #e7edf9}}
button{{width:100%;margin-top:14px;padding:13px 16px;border:0;border-radius:11px;background:#2b5a9f;color:#fff;font-size:15px;font-weight:800;cursor:pointer}}
button:hover{{background:#204a86}}
.alert{{background:#fdecec;border:1px solid #f5c2c0;color:#9b2c28;font-size:13px;line-height:1.55;padding:10px 12px;border-radius:10px;margin-bottom:14px}}
code{{background:#f1f5fb;padding:1px 5px;border-radius:5px;font-size:12px}}
.foot{{margin-top:18px;padding-top:14px;border-top:1px solid #e9eef6;font-size:11.5px;color:#7c8aa5;line-height:1.55}}
</style></head>
<body><main class="card">
  <div class="eyebrow">SKYBLUE ASSET · ANYANG VISION</div>
  <h1>🔐 본부장 전용 대시보드</h1>
  <p class="sub">이 화면은 본부장 인증 후에만 열립니다. 인증 전에는 대시보드 본문·자료·시책 데이터가 전송되지 않습니다.</p>
  {msg}
  <form method="post" action="/dashboard/auth" autocomplete="off">
    <label for="key">관리자 키 (ADMIN_KEY)</label>
    <input id="key" name="key" type="password" required autofocus placeholder="관리자 키를 입력하세요">
    <button type="submit">인증하고 대시보드 열기</button>
  </form>
  <div class="foot">세션은 12시간 유효하며 HttpOnly·Secure·SameSite=Lax 쿠키로 발급됩니다. 보안을 위해 사용 후 <b>로그아웃</b>해 주세요.</div>
</main></body></html>"""


def _dashboard_status_payload() -> Dict[str, Any]:
    """현재 서버 버전과 12월 시책 적용 기준 — 대시보드 관리 패널 표시용."""
    sisang = ""
    meta: Dict[str, Any] = {}
    try:
        import dashboard_ref
        ref = dashboard_ref.build_dashboard_ref(app.version)
        sisang = ref.get("sisangBasis", "") or ""
        meta = ref.get("meta", {}) or {}
    except Exception as e:
        meta = {"error": str(e)}
    return {
        "serverVersion": app.version,
        "sisangBasis": sisang,
        "basisMonth": meta.get("basisMonth", "2026-12"),
        "generatedAt": meta.get("generatedAt", ""),
        "ruleCount": meta.get("ruleCount", 0),
        "lifeProductCount": meta.get("lifeProductCount", len(LIFE_PRODUCTS)),
    }


def _dashboard_admin_payload() -> Dict[str, Any]:
    """관리자 API(get_admin_users)를 서버 측에서 호출해 대시보드용으로 정리한다."""
    users = get_admin_users(key=ADMIN_KEY)
    if not isinstance(users, dict) or users.get("error"):
        return {"ok": False, "error": "unauthorized"}
    admins = list(users.get("admins", []) or [])
    raw_parts = get_sorted_participants()
    participants = []
    for p in raw_parts:
        q = dict(p or {})
        q["is_admin"] = q.get("id") in admins
        q["is_authorized"] = is_authorized(q.get("id", ""))
        participants.append(q)
    blocked = []
    for b in (users.get("blocked", {}) or {}).values():
        if isinstance(b, dict):
            blocked.append(dict(b))
    auth = _dashboard_status_payload()
    auth.update({
        "ok": True,
        "users": users,
        "participants": participants,
        "admins": admins,
        "blocked": blocked,
        "counts": {
            "participants": len(participants),
            "admins": len(admins),
            "blocked": len(blocked),
            "authorized": len(users.get("authorized_users", {}) or {}),
        },
        "inviteCode": users.get("invite_code", get_invite_code()),
    })
    return auth


# ── v3.9.29: 팀장 유지·수금 지표 월별 스냅숏 (대시보드 1p 우측 상단 박스 전월 대비) ──
#   {YYYY-MM: {팀장명: [생보유지율 2~25회, 생보수금율 2~13회, 손보수금율 2~13회]}}
#   고객 개인정보 없음 · 런타임(/tmp)에만 저장하고 Git에는 절대 커밋하지 않는다.
DASHBOARD_RETENTION_PATH = os.path.join(tempfile.gettempdir(), "skyblue_dashboard_retention.json")
DASHBOARD_RETENTION_CACHE: Dict[str, Any] = {"loaded": False, "snapshots": {}}


def _dashboard_retention_load() -> None:
    if DASHBOARD_RETENTION_CACHE.get("loaded"):
        return
    DASHBOARD_RETENTION_CACHE["loaded"] = True
    try:
        if os.path.isfile(DASHBOARD_RETENTION_PATH):
            with open(DASHBOARD_RETENTION_PATH, "r", encoding="utf-8") as f:
                data = json.load(f)
            if isinstance(data, dict) and isinstance(data.get("snapshots"), dict):
                DASHBOARD_RETENTION_CACHE["snapshots"] = data["snapshots"]
    except Exception:
        pass


def _dashboard_retention_save() -> None:
    try:
        tmp = DASHBOARD_RETENTION_PATH + ".tmp"
        with open(tmp, "w", encoding="utf-8") as f:
            json.dump({"snapshots": DASHBOARD_RETENTION_CACHE["snapshots"]}, f, ensure_ascii=False)
        os.replace(tmp, DASHBOARD_RETENTION_PATH)
    except Exception:
        pass


def _clean_retention_by_team(raw: Any) -> Dict[str, List[Optional[float]]]:
    out: Dict[str, List[Optional[float]]] = {}
    if not isinstance(raw, dict):
        return out
    for team, vals in raw.items():
        name = str(team or "").strip()[:40]
        if not name or not isinstance(vals, (list, tuple)):
            continue
        row: List[Optional[float]] = []
        for v in list(vals)[:3]:
            try:
                row.append(None if v is None or v == "" else round(float(v), 2))
            except Exception:
                row.append(None)
        while len(row) < 3:
            row.append(None)
        out[name] = row
    return out


@app.post("/api/dashboard-prev-retention")
async def api_dashboard_retention_post(request: Request):
    """{ym, byTeam} 유지·수금 지표 스냅숏 저장 (관리자 인증 · 런타임 저장)."""
    if not _is_admin_authed(request):
        return JSONResponse({"ok": False, "error": "unauthorized"}, status_code=401, headers=_dashboard_headers())
    try:
        body = await request.body()
        payload = json.loads(body.decode("utf-8") or "{}")
    except Exception:
        return JSONResponse({"ok": False, "error": "bad_json"}, status_code=400, headers=_dashboard_headers())
    payload = payload if isinstance(payload, dict) else {}
    ym = str(payload.get("ym") or "").strip()
    if not re.match(r"^\d{4}-\d{2}$", ym):
        return JSONResponse({"ok": False, "error": "bad_ym"}, status_code=400, headers=_dashboard_headers())
    by_team = _clean_retention_by_team(payload.get("byTeam") or payload.get("rows"))
    if not by_team:
        return JSONResponse({"ok": False, "error": "empty_byTeam"}, status_code=400, headers=_dashboard_headers())
    _dashboard_retention_load()
    snaps = DASHBOARD_RETENTION_CACHE["snapshots"]
    snaps[ym] = by_team
    for old in sorted(snaps.keys())[:-24]:
        snaps.pop(old, None)
    _dashboard_retention_save()
    return JSONResponse({"ok": True, "ym": ym, "teams": len(by_team), "months": sorted(snaps.keys())}, headers=_dashboard_headers())


@app.get("/api/dashboard-prev-retention")
def api_dashboard_retention_get(request: Request):
    """?ym=YYYY-MM (생략 시 최신) 스냅숏 반환 — 대시보드 1p 전월 대비(%p) 계산용."""
    if not _is_admin_authed(request):
        return JSONResponse({"ok": False, "error": "unauthorized"}, status_code=401, headers=_dashboard_headers())
    _dashboard_retention_load()
    snaps = DASHBOARD_RETENTION_CACHE["snapshots"]
    ym = (request.query_params.get("ym") or "").strip()
    if not ym:
        ym = max(snaps.keys()) if snaps else ""
    by_team = snaps.get(ym) if ym else None
    return JSONResponse({
        "ok": True, "hasData": bool(by_team), "ym": ym, "byTeam": by_team or {},
        "months": sorted(snaps.keys()),
    }, headers=_dashboard_headers())


@app.get("/dashboard")
def dashboard_page(request: Request):
    if not ADMIN_KEY:
        return HTMLResponse(_dashboard_login_page(not_configured=True), status_code=200, headers=_dashboard_headers())
    # 관리자가 링크로 바로 열 때: ?key=... 가 유효하면 세션 쿠키를 발급하고 URL에서 키를 제거한다.
    qkey = request.query_params.get("key")
    if qkey is not None and _is_admin_key(qkey):
        resp = RedirectResponse(url="/dashboard", status_code=303)
        _set_dashboard_cookie(resp)
        for k, v in _dashboard_headers().items():
            resp.headers[k] = v
        return resp
    if not _dashboard_session_ok(request):
        return HTMLResponse(_dashboard_login_page(), status_code=200, headers=_dashboard_headers())
    path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "dashboard.html")
    if not os.path.isfile(path):
        return HTMLResponse(
            "<!DOCTYPE html><html lang='ko'><meta charset='utf-8'><body style='font-family:sans-serif;padding:40px'>"
            "<h2>대시보드 파일을 찾을 수 없습니다</h2><p>서버에 dashboard.html 배포가 필요합니다.</p></body></html>",
            status_code=503, headers=_dashboard_headers())
    return FileResponse(path, media_type="text/html; charset=utf-8", headers=_dashboard_headers())


@app.post("/dashboard/auth")
async def dashboard_auth(request: Request):
    if not ADMIN_KEY:
        return HTMLResponse(_dashboard_login_page(not_configured=True), status_code=503, headers=_dashboard_headers())
    key = ""
    try:
        body = await request.body()
        ctype = (request.headers.get("content-type") or "").lower()
        if "application/json" in ctype:
            data = json.loads(body.decode("utf-8") or "{}")
            key = str(data.get("key", "") if isinstance(data, dict) else "")
        else:
            form = urllib.parse.parse_qs(body.decode("utf-8", "ignore"))
            key = (form.get("key") or [""])[0]
    except Exception:
        key = ""
    if not _is_admin_key(key):
        return HTMLResponse(_dashboard_login_page("관리자 키가 일치하지 않습니다."), status_code=401, headers=_dashboard_headers())
    resp = RedirectResponse(url="/dashboard", status_code=303)
    _set_dashboard_cookie(resp)
    for k, v in _dashboard_headers().items():
        resp.headers[k] = v
    return resp


@app.post("/dashboard/logout")
def dashboard_logout():
    resp = RedirectResponse(url="/dashboard", status_code=303)
    _clear_dashboard_cookie(resp)
    for k, v in _dashboard_headers().items():
        resp.headers[k] = v
    return resp


@app.get("/dashboard/api/admin/users")
def dashboard_api_admin_users(request: Request):
    if not _dashboard_session_ok(request):
        return JSONResponse({"error": "unauthorized"}, status_code=401, headers=_dashboard_headers())
    payload = _dashboard_admin_payload()
    return JSONResponse(payload, headers=_dashboard_headers())


@app.post("/dashboard/api/admin/reload")
def dashboard_api_admin_reload(request: Request):
    if not _dashboard_session_ok(request):
        return JSONResponse({"error": "unauthorized"}, status_code=401, headers=_dashboard_headers())
    res = admin_reload(key=ADMIN_KEY)
    if not res.get("ok"):
        return JSONResponse({"error": "unauthorized"}, status_code=401, headers=_dashboard_headers())
    payload = _dashboard_admin_payload()
    payload["reload"] = res
    return JSONResponse(payload, headers=_dashboard_headers())

# ==========================================
# 0-3. 대시보드 전체 계약 엑셀 자동 연동 (Work AI · v3.9.21)
# ==========================================
# 구글 드라이브 Work AI 폴더의 계약 엑셀(계약자·피보험자 성명·생년월일·증권번호 등
# 개인정보 포함)은 서버 메모리와 /tmp(인스턴스 로컬)에만 보관한다. GitHub 저장소에는
# 절대 커밋하지 않는다. 모든 엑셀 API는 본부장 세션 쿠키(_dashboard_session_ok) 또는
# X-Admin-Key / Authorization: Bearer <ADMIN_KEY> 인증을 통과해야만 접근할 수 있고,
# 미인증·ADMIN_KEY 미설정 시 401로 차단한다(fail-closed).
DASHBOARD_EXCEL_PATH = "/tmp/work_ai_dashboard.xlsx"
DASHBOARD_EXCEL_META_PATH = "/tmp/work_ai_dashboard_meta.json"
DASHBOARD_EXCEL_MAX_BYTES = 25 * 1024 * 1024  # 25MB
DASHBOARD_EXCEL_CACHE: Dict[str, Any] = {"data": None, "meta": {}}
_DASHBOARD_EXCEL_LOCK = threading.Lock()
# v3.9.22: 구글 드라이브 Work AI 실시간 브릿지 — URL·관리자 키 모두 환경변수에서만 읽는다(하드코딩 금지).
WORK_AI_DRIVE_BRIDGE_TIMEOUT = 30  # 초
_DASHBOARD_SYNC_FAIL_COOLDOWN = 20.0  # 자동 복구 실패 직후 같은 요청 폭주 방지(초)
_dashboard_excel_sync_lock = threading.Lock()
_dashboard_excel_last_sync_fail = 0.0
# v3.9.51: Work AI 폴더에 함께 올라오는 '본인가족계약' 파일을 전체 계약 엑셀로 덮어쓰지 않는다.
#   (2026-12-28 본인가족 파일이 1분 늦게 올라와 doGet 자동복구가 257건을 전체 계약으로 집어 온 문제)
_DASHBOARD_FAMILY_FILE_MARKERS = ("본인가족", "가족계약", "본인·가족", "본인_가족", "본인-가족")
_DASHBOARD_FAMILY_REJECT: Dict[str, Any] = {"info": None}


def _is_family_contract_file_name(name: Any) -> bool:
    """파일명에 본인가족·가족계약·본인·가족이 들어가면 전체 계약 엑셀이 아니다 (v3.9.51)."""
    s = re.sub(r"\s+", "", str(name or ""))
    return any(m in s for m in _DASHBOARD_FAMILY_FILE_MARKERS)


def _is_admin_authed(request: Request) -> bool:
    """관리자 세션 쿠키 또는 X-Admin-Key / Authorization: Bearer <ADMIN_KEY> 인증."""
    if not ADMIN_KEY:
        return False
    try:
        if _dashboard_session_ok(request):
            return True
        xkey = (request.headers.get("x-admin-key") or "").strip()
        if xkey and _is_admin_key(xkey):
            return True
        auth = (request.headers.get("authorization") or "").strip()
        if auth.lower().startswith("bearer ") and _is_admin_key(auth[7:].strip()):
            return True
    except Exception:
        return False
    return False


def _dashboard_excel_kst_now() -> str:
    tz = datetime.timezone(datetime.timedelta(hours=9))
    return datetime.datetime.now(tz).isoformat(timespec="seconds")


def _dashboard_excel_load_from_disk() -> None:
    """서버 재시작 뒤 /tmp 에 남아 있는 최신 엑셀·메타를 메모리로 복원한다."""
    try:
        with _DASHBOARD_EXCEL_LOCK:
            if DASHBOARD_EXCEL_CACHE.get("data"):
                return
            if os.path.isfile(DASHBOARD_EXCEL_PATH):
                with open(DASHBOARD_EXCEL_PATH, "rb") as f:
                    data = f.read()
                if data:
                    meta: Dict[str, Any] = {}
                    if os.path.isfile(DASHBOARD_EXCEL_META_PATH):
                        try:
                            with open(DASHBOARD_EXCEL_META_PATH, "r", encoding="utf-8") as f:
                                meta = json.load(f) or {}
                        except Exception:
                            meta = {}
                    meta["size"] = meta.get("size") or len(data)
                    DASHBOARD_EXCEL_CACHE["data"] = data
                    DASHBOARD_EXCEL_CACHE["meta"] = meta
    except Exception:
        pass


def _work_ai_drive_bridge_url() -> str:
    """Render 환경변수 WORK_AI_DRIVE_BRIDGE_URL (구글 Apps Script 실행 URL). 콜드스타트 고려해 매 호출 시 읽는다."""
    return (os.environ.get("WORK_AI_DRIVE_BRIDGE_URL", "") or "").strip()


def _save_dashboard_excel(data: bytes, meta: Dict[str, Any]) -> Dict[str, Any]:
    """계약 엑셀 바이트 + 메타를 /tmp(인스턴스 로컬)와 메모리에 저장한다."""
    with _DASHBOARD_EXCEL_LOCK:
        with open(DASHBOARD_EXCEL_PATH + ".tmp", "wb") as f:
            f.write(data)
        os.replace(DASHBOARD_EXCEL_PATH + ".tmp", DASHBOARD_EXCEL_PATH)
        with open(DASHBOARD_EXCEL_META_PATH + ".tmp", "w", encoding="utf-8") as f:
            json.dump(meta, f, ensure_ascii=False)
        os.replace(DASHBOARD_EXCEL_META_PATH + ".tmp", DASHBOARD_EXCEL_META_PATH)
        DASHBOARD_EXCEL_CACHE["data"] = data
        DASHBOARD_EXCEL_CACHE["meta"] = dict(meta)
    return dict(meta)


def _dashboard_drive_sync() -> Tuple[bool, Dict[str, Any]]:
    """드라이브 실시간 브릿지에서 최신 계약 엑셀을 내려받아 저장한다 (v3.9.22).

    GET WORK_AI_DRIVE_BRIDGE_URL?key=<ADMIN_KEY> (리다이렉트 따라가기, timeout 30s)
    → JSON {ok, fileId, fileName, modifiedTime, size, base64} → base64 디코딩 → _save_dashboard_excel.
    성공 시 (True, {ok:true, hasFile, fileName, fileId, modifiedTime, syncedAt, size}),
    실패 시 (False, {ok:false, error:<원인 코드>}).
    """
    global _dashboard_excel_last_sync_fail

    def _fail(code: str, **extra: Any) -> Tuple[bool, Dict[str, Any]]:
        global _dashboard_excel_last_sync_fail
        _dashboard_excel_last_sync_fail = time.time()
        payload: Dict[str, Any] = {"ok": False, "error": code}
        payload.update(extra)
        return False, payload

    bridge = _work_ai_drive_bridge_url()
    if not bridge:
        return _fail("bridge_not_configured")
    if not ADMIN_KEY:
        return _fail("admin_key_not_configured")
    sep = "&" if "?" in bridge else "?"
    # v3.9.51: 브릿지 doGet 이 exclude=family 를 지원하면 본인가족 파일을 처음부터 제외해 준다(구버전은 무시).
    url = bridge + sep + urllib.parse.urlencode({"key": ADMIN_KEY, "exclude": "family"})
    try:
        req = urllib.request.Request(url, headers={
            "Accept": "application/json",
            "User-Agent": "skyblue-dashboard-sync/1.0",
        })
        with urllib.request.urlopen(req, timeout=WORK_AI_DRIVE_BRIDGE_TIMEOUT) as resp:
            raw = resp.read()
    except urllib.error.HTTPError as e:
        return _fail("bridge_http_%d" % e.code)
    except Exception as e:
        ename = type(e).__name__.lower()
        if "timeout" in ename or "timed out" in str(e).lower():
            return _fail("bridge_timeout")
        return _fail("bridge_unreachable", detail=str(e)[:200])
    try:
        j = json.loads(raw.decode("utf-8"))
    except Exception:
        return _fail("bridge_bad_json")
    if not isinstance(j, dict):
        return _fail("bridge_bad_json")
    if j.get("ok") is not True:
        detail = str(j.get("error") or j.get("message") or "")[:200]
        return _fail("bridge_rejected", detail=detail)
    # v3.9.51 방어: 본인가족계약 파일이면 절대 저장하지 않고 기존 전체 계약을 유지한다(무시 + 경고).
    incoming_name = str(j.get("fileName") or "").strip()
    if _is_family_contract_file_name(incoming_name):
        kept = str((DASHBOARD_EXCEL_CACHE.get("meta") or {}).get("fileName") or "")
        _DASHBOARD_FAMILY_REJECT["info"] = {
            "fileName": incoming_name, "at": _dashboard_excel_kst_now(), "kept": kept,
        }
        return _fail("family_file_ignored", fileName=incoming_name, kept=kept)
    b64 = j.get("base64")
    if not isinstance(b64, str) or not b64.strip():
        return _fail("bridge_empty")
    try:
        data = base64.b64decode(b64, validate=False)
    except Exception:
        return _fail("bridge_bad_base64")
    if not data:
        return _fail("bridge_empty")
    if len(data) > DASHBOARD_EXCEL_MAX_BYTES:
        return _fail("too_large", size=len(data))
    # xlsx(ZIP) / xls(OLE) 매직 확인 — 엑셀이 아닌 응답은 저장하지 않는다
    if not (data.startswith(b"PK\x03\x04") or data.startswith(b"\xd0\xcf\x11\xe0")):
        return _fail("not_xlsx")
    meta = {
        "fileName": str(j.get("fileName") or "").strip() or "생.손보계약사항_관리자.xlsx",
        "fileId": j.get("fileId") or None,
        "modifiedTime": j.get("modifiedTime") or None,
        "syncedAt": _dashboard_excel_kst_now(),
        "size": len(data),
    }
    try:
        _save_dashboard_excel(data, meta)
    except Exception as e:
        return _fail("save_failed", detail=str(e)[:200])
    _dashboard_excel_last_sync_fail = 0.0
    _DASHBOARD_FAMILY_REJECT["info"] = None
    payload = {"ok": True, "hasFile": True}
    payload.update(meta)
    return True, payload


def _dashboard_sync_in_cooldown() -> bool:
    return bool(_dashboard_excel_last_sync_fail) and (
        (time.time() - _dashboard_excel_last_sync_fail) < _DASHBOARD_SYNC_FAIL_COOLDOWN
    )


def _dashboard_excel_auto_sync_if_empty() -> Optional[Dict[str, Any]]:
    """메모리·/tmp에 계약 엑셀이 없고 브릿지가 설정돼 있으면 한 번 자동으로 채운다 (Render 재시작 자동 복구)."""
    _dashboard_excel_load_from_disk()
    if DASHBOARD_EXCEL_CACHE.get("data"):
        return None
    if not _work_ai_drive_bridge_url():
        return None
    if _dashboard_sync_in_cooldown():
        return {"ok": False, "error": "bridge_cooldown"}
    if not _dashboard_excel_sync_lock.acquire(timeout=WORK_AI_DRIVE_BRIDGE_TIMEOUT + 5):
        return {"ok": False, "error": "bridge_busy"}
    try:
        _dashboard_excel_load_from_disk()
        if DASHBOARD_EXCEL_CACHE.get("data"):
            return None
        if _dashboard_sync_in_cooldown():
            return {"ok": False, "error": "bridge_cooldown"}
        ok, payload = _dashboard_drive_sync()
        return payload
    finally:
        _dashboard_excel_sync_lock.release()


def _dashboard_excel_status_payload() -> Dict[str, Any]:
    _dashboard_excel_load_from_disk()
    _dashboard_excel_auto_sync_if_empty()
    data = DASHBOARD_EXCEL_CACHE.get("data")
    meta = dict(DASHBOARD_EXCEL_CACHE.get("meta") or {})
    return {
        "ok": True,
        "hasFile": bool(data),
        "fileName": meta.get("fileName"),
        "fileId": meta.get("fileId"),
        "modifiedTime": meta.get("modifiedTime"),
        "syncedAt": meta.get("syncedAt"),
        "size": meta.get("size") or (len(data) if data else None),
        "history": meta.get("history") or [],
        "lastDailyUploadAt": meta.get("lastDailyUploadAt"),
        "familyRejected": _DASHBOARD_FAMILY_REJECT.get("info"),
    }


def _parse_multipart_form(body: bytes, content_type: str) -> Tuple[Dict[str, str], Dict[str, Tuple[str, bytes]]]:
    """python-multipart 의존성 없이 multipart/form-data 의 텍스트 필드와 파일을 꺼낸다."""
    fields: Dict[str, str] = {}
    files: Dict[str, Tuple[str, bytes]] = {}
    m = re.search(r'boundary=(?:"([^"]+)"|([^;]+))', content_type or "", re.I)
    if not m:
        return fields, files
    boundary = (m.group(1) or m.group(2) or "").strip()
    if not boundary:
        return fields, files
    delim = ("--" + boundary).encode("latin-1")
    for chunk in body.split(delim):
        if not chunk or chunk in (b"--", b"--\r\n", b"\r\n"):
            continue
        if chunk.startswith(b"\r\n"):
            chunk = chunk[2:]
        if chunk.endswith(b"\r\n"):
            chunk = chunk[:-2]
        if chunk.endswith(b"--"):
            chunk = chunk[:-2]
        sep = chunk.find(b"\r\n\r\n")
        if sep < 0:
            continue
        head = chunk[:sep].decode("utf-8", "ignore")
        content = chunk[sep + 4:]
        name_m = re.search(r'name="([^"]*)"', head)
        if not name_m:
            continue
        name = name_m.group(1)
        fn_m = re.search(r'filename="([^"]*)"', head)
        if fn_m is not None:
            files[name or "file"] = (fn_m.group(1), content)
        else:
            fields[name] = content.decode("utf-8", "ignore").strip()
    return fields, files


@app.post("/api/dashboard-excel")
async def api_dashboard_excel_upload(request: Request):
    """최신 계약 엑셀 업로드 — multipart/form-data 또는 raw body(+쿼리/헤더 메타)."""
    if not _is_admin_authed(request):
        return JSONResponse({"ok": False, "error": "unauthorized"}, status_code=401, headers=_dashboard_headers())
    try:
        body = await request.body()
    except Exception:
        body = b""
    ctype = request.headers.get("content-type") or ""
    fields: Dict[str, str] = {}
    files: Dict[str, Tuple[str, bytes]] = {}
    fname = ""
    if "multipart/form-data" in ctype.lower():
        fields, files = _parse_multipart_form(body, ctype)
        data = b""
        for k in ("file", "excel", "upload", "xlsx"):
            if k in files:
                fname, data = files[k]
                break
        if not data and files:
            fname, data = next(iter(files.values()))
    else:
        data = body
    if not data:
        return JSONResponse({"ok": False, "error": "empty_body"}, status_code=400, headers=_dashboard_headers())
    if len(data) > DASHBOARD_EXCEL_MAX_BYTES:
        return JSONResponse({"ok": False, "error": "too_large"}, status_code=413, headers=_dashboard_headers())
    # xlsx(ZIP) / xls(OLE) 매직 확인 — 엑셀이 아닌 파일은 저장하지 않는다
    if not (data.startswith(b"PK\x03\x04") or data.startswith(b"\xd0\xcf\x11\xe0")):
        return JSONResponse({"ok": False, "error": "not_xlsx"}, status_code=400, headers=_dashboard_headers())

    qp = request.query_params
    def _pick_meta(key: str) -> str:
        v = fields.get(key) or qp.get(key) or request.headers.get("x-" + re.sub(r"([A-Z])", lambda m: "-" + m.group(1).lower(), key)) or ""
        return str(v).strip()
    fileName = _pick_meta("fileName") or fname or "생.손보계약사항_관리자 (3).xlsx"
    # v3.9.51: 본인가족계약 파일은 전체 계약 엑셀 자리에 저장하지 않는다.
    if _is_family_contract_file_name(fileName):
        return JSONResponse({"ok": False, "error": "family_file_rejected", "fileName": fileName,
                             "message": "본인가족계약 파일은 전체 계약 엑셀로 저장할 수 없습니다. Work AI 폴더의 전체 계약 엑셀을 올려 주세요."},
                            status_code=400, headers=_dashboard_headers())
    fileId = _pick_meta("fileId")
    modifiedTime = _pick_meta("modifiedTime")
    syncedAt = _dashboard_excel_kst_now()
    meta = {
        "fileName": fileName,
        "fileId": fileId or None,
        "modifiedTime": modifiedTime or None,
        "syncedAt": syncedAt,
        "size": len(data),
    }
    try:
        _save_dashboard_excel(data, meta)
    except Exception as e:
        return JSONResponse({"ok": False, "error": "save_failed", "detail": str(e)[:200]}, status_code=500, headers=_dashboard_headers())
    payload = {"ok": True, "hasFile": True}
    payload.update(meta)
    return JSONResponse(payload, headers=_dashboard_headers())


@app.post("/api/dashboard-excel/sync-drive")
def api_dashboard_excel_sync_drive(request: Request):
    """구글 드라이브 Work AI 폴더의 최신 계약 엑셀을 실시간 브릿지에서 당겨와 즉시 저장한다 (v3.9.22)."""
    if not _is_admin_authed(request):
        return JSONResponse({"ok": False, "error": "unauthorized"}, status_code=401, headers=_dashboard_headers())
    ok, payload = _dashboard_drive_sync()
    return JSONResponse(payload, status_code=(200 if ok else 502), headers=_dashboard_headers())


@app.get("/api/dashboard-excel/status")
def api_dashboard_excel_status(request: Request):
    if not _is_admin_authed(request):
        return JSONResponse({"ok": False, "error": "unauthorized"}, status_code=401, headers=_dashboard_headers())
    return JSONResponse(_dashboard_excel_status_payload(), headers=_dashboard_headers())


@app.get("/api/dashboard-excel")
def api_dashboard_excel_download(request: Request):
    if not _is_admin_authed(request):
        return JSONResponse({"ok": False, "error": "unauthorized"}, status_code=401, headers=_dashboard_headers())
    _dashboard_excel_load_from_disk()
    _dashboard_excel_auto_sync_if_empty()
    data = DASHBOARD_EXCEL_CACHE.get("data")
    if not data:
        return JSONResponse({"ok": False, "error": "no_file", "hasFile": False}, status_code=404, headers=_dashboard_headers())
    meta = dict(DASHBOARD_EXCEL_CACHE.get("meta") or {})
    from fastapi.responses import Response
    headers = _dashboard_headers()
    quoted = urllib.parse.quote(meta.get("fileName") or "work_ai_contracts.xlsx")
    headers["Content-Disposition"] = "attachment; filename=\"work_ai_contracts.xlsx\"; filename*=UTF-8''" + quoted
    headers["Content-Length"] = str(len(data))
    return Response(content=data, media_type="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet", headers=headers)


# ── v3.9.51: 본인가족 체크(family overrides) — 257건 초기 시드 + 관리자 조회·저장 API ──
#   시드: standalone_chatbot/family_overrides_seed.json (git tracked · 보험사|증권번호 → '본인'/'가족')
#   런타임 변경: /tmp/skyblue_family_overrides.json (인스턴스 로컬). 시드 위에 런타임이 덮어쓴다.
#   명시 체크값('일반'/'본인'/'가족')이 있으면 본부계약관리는 이름 추론보다 이 값을 최우선으로 쓴다.
FAMILY_OVERRIDES_SEED_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "family_overrides_seed.json")
FAMILY_OVERRIDES_PATH = os.path.join(tempfile.gettempdir(), "skyblue_family_overrides.json")
FAMILY_OVERRIDE_VALUES = ("일반", "본인", "가족")
_FAMILY_OVERRIDES_CACHE: Dict[str, Any] = {"loaded": False, "seed": {}, "runtime": {}, "overrides": {}, "updatedAt": None}


def _family_overrides_load() -> None:
    if _FAMILY_OVERRIDES_CACHE.get("loaded"):
        return
    seed: Dict[str, str] = {}
    try:
        with open(FAMILY_OVERRIDES_SEED_PATH, "r", encoding="utf-8") as f:
            raw = json.load(f)
        src = raw.get("overrides") if isinstance(raw, dict) else None
        if isinstance(src, dict):
            for k, v in src.items():
                key = str(k or "").strip()
                if key and v in FAMILY_OVERRIDE_VALUES:
                    seed[key] = v
    except Exception:
        seed = {}
    runtime: Dict[str, str] = {}
    updated_at = None
    try:
        if os.path.isfile(FAMILY_OVERRIDES_PATH):
            with open(FAMILY_OVERRIDES_PATH, "r", encoding="utf-8") as f:
                j = json.load(f) or {}
            ov = j.get("overrides") if isinstance(j, dict) else None
            if isinstance(ov, dict):
                for k, v in ov.items():
                    key = str(k or "").strip()
                    if key and v in FAMILY_OVERRIDE_VALUES:
                        runtime[key] = v
            if isinstance(j, dict) and j.get("updatedAt"):
                updated_at = j.get("updatedAt")
    except Exception:
        runtime = {}
    merged = dict(seed)
    merged.update(runtime)
    _FAMILY_OVERRIDES_CACHE.update({"loaded": True, "seed": seed, "runtime": runtime, "overrides": merged, "updatedAt": updated_at})


def _family_overrides_save_runtime() -> None:
    try:
        tmp = FAMILY_OVERRIDES_PATH + ".tmp"
        with open(tmp, "w", encoding="utf-8") as f:
            json.dump({"overrides": _FAMILY_OVERRIDES_CACHE["runtime"], "updatedAt": _FAMILY_OVERRIDES_CACHE.get("updatedAt")}, f, ensure_ascii=False)
        os.replace(tmp, FAMILY_OVERRIDES_PATH)
    except Exception:
        pass


def _family_overrides_counts(overrides: Dict[str, str]) -> Dict[str, int]:
    c = {v: 0 for v in FAMILY_OVERRIDE_VALUES}
    for v in overrides.values():
        if v in c:
            c[v] += 1
    return c


@app.get("/api/family-overrides")
def api_family_overrides_get(request: Request):
    """본인·가족 체크 맵(시드 + 런타임) 조회 — 관리자 세션/ADMIN_KEY 보호 (v3.9.51)."""
    if not _is_admin_authed(request):
        return JSONResponse({"ok": False, "error": "unauthorized"}, status_code=401, headers=_dashboard_headers())
    _family_overrides_load()
    ov = dict(_FAMILY_OVERRIDES_CACHE["overrides"])
    return JSONResponse({
        "ok": True, "count": len(ov), "counts": _family_overrides_counts(ov),
        "overrides": ov,
        "seedCount": len(_FAMILY_OVERRIDES_CACHE["seed"]),
        "runtimeCount": len(_FAMILY_OVERRIDES_CACHE["runtime"]),
        "updatedAt": _FAMILY_OVERRIDES_CACHE.get("updatedAt"),
        "version": app.version,
    }, headers=_dashboard_headers())


@app.post("/api/family-overrides")
async def api_family_overrides_post(request: Request):
    """본인·가족 체크 저장 — {overrides:{key:'일반'|'본인'|'가족'}} 또는 {key, value} (v3.9.51)."""
    if not _is_admin_authed(request):
        return JSONResponse({"ok": False, "error": "unauthorized"}, status_code=401, headers=_dashboard_headers())
    try:
        body = await request.body()
        payload = json.loads(body.decode("utf-8") or "{}")
    except Exception:
        return JSONResponse({"ok": False, "error": "bad_json"}, status_code=400, headers=_dashboard_headers())
    if not isinstance(payload, dict):
        return JSONResponse({"ok": False, "error": "bad_json"}, status_code=400, headers=_dashboard_headers())
    patch: Dict[str, str] = {}
    raw = payload.get("overrides")
    if isinstance(raw, dict):
        for k, v in raw.items():
            key = str(k or "").strip()
            val = str(v or "").strip()
            if key and len(key) <= 240 and val in FAMILY_OVERRIDE_VALUES:
                patch[key] = val
    if "key" in payload:
        key = str(payload.get("key") or "").strip()
        val = str(payload.get("value") or payload.get("g") or "").strip()
        if key and len(key) <= 240 and val in FAMILY_OVERRIDE_VALUES:
            patch[key] = val
    if not patch:
        return JSONResponse({"ok": False, "error": "empty_overrides"}, status_code=400, headers=_dashboard_headers())
    _family_overrides_load()
    rt = _FAMILY_OVERRIDES_CACHE["runtime"]
    rt.update(patch)
    _FAMILY_OVERRIDES_CACHE["overrides"].update(patch)
    _FAMILY_OVERRIDES_CACHE["updatedAt"] = _dashboard_excel_kst_now()
    _family_overrides_save_runtime()
    ov = dict(_FAMILY_OVERRIDES_CACHE["overrides"])
    return JSONResponse({
        "ok": True, "saved": len(patch), "count": len(ov), "counts": _family_overrides_counts(ov),
        "overrides": ov, "updatedAt": _FAMILY_OVERRIDES_CACHE.get("updatedAt"),
    }, headers=_dashboard_headers())


# ── v3.9.49: 당일 계약 엑셀 병합 업로드 · Work AI 드라이브 자동 저장 · 수수료·시책 계산기 API ──
WORK_AI_DRIVE_FOLDER_ID = "1lGanAjlhDMWH7DqWQf1Hw0oYi5NKdMDW"

# 계약 엑셀 열 별칭(대시보드 COL_ALIASES 와 동일 규칙) — 병합용 서버 파서는 이 별칭으로 헤더를 찾는다
_MERGE_ALIASES: Dict[str, List[str]] = {
    "team": ["팀장명", "설계사명", "팀장", "담당팀장", "담당설계사"],
    "company": ["보험사명", "보험사", "원수사", "원수사명", "보험회사", "회사명"],
    "product": ["상품명", "상품", "상품이름", "종목명", "계약상품명"],
    "life": ["생/손", "생손", "생·손", "생손구분", "생보손보"],
    "category": ["보종", "보험종목", "보종명", "종목"],
    "contractor": ["계약자", "계약자명", "계약자성명"],
    "insured": ["피보험자", "피보험자명", "피보험자성명"],
    "beneficiary": ["수익자", "수익자명", "수익자성명"],
    "premium": ["월보험료", "보험료", "월납보험료", "월보험료(원)"],
    "sky": ["SKY환산", "SKY 환산", "환산", "SKY환산금액", "SKY환산액", "스카이환산"],
    "term": ["납입기간", "납기", "납기년수", "납입년수", "납입기간(년)"],
    "payType": ["지급구분", "지급유형", "지급방법"],
    "policy": ["증권번호", "계약번호", "증권번호(계약번호)", "보험증권번호"],
    "date": ["계약일자", "계약일", "청약일자", "청약일", "신계약일", "접수일", "계약일시", "가입일자", "가입일", "일자"],
    "paidN": ["납입개월", "납입회차", "납입회수", "납입차수", "회차"],
    "status": ["보험상태", "계약상태", "상태", "유지상태"],
    "pay": ["납입방법", "납입주기", "납입방식", "납방법"],
    "note": ["비고", "메모", "참고"],
}
_MERGE_REQUIRED = ["team", "company", "premium", "contractor", "date", "policy"]


def _merge_norm_key(v: Any) -> str:
    return re.sub(r"[\s/·•_\-()\[\]\n]", "", str(v or "")).lower()


def _merge_canon_map(header_keys: List[str]) -> Dict[str, int]:
    out: Dict[str, int] = {}
    for field, aliases in _MERGE_ALIASES.items():
        for a in aliases:
            ak = _merge_norm_key(a)
            if ak in header_keys:
                out[field] = header_keys.index(ak)
                break
    return out


def _merge_date_str(v: Any) -> str:
    if v is None:
        return ""
    if hasattr(v, "strftime"):
        try:
            return v.strftime("%Y-%m-%d")
        except Exception:
            pass
    if isinstance(v, (int, float)) and not isinstance(v, bool):
        try:
            import datetime as _dt
            return (_dt.date(1899, 12, 30) + _dt.timedelta(days=float(v))).isoformat()
        except Exception:
            return str(v)
    s = str(v).strip().replace(".", "-").replace("/", "-")
    m = re.match(r"^(\d{4})-(\d{1,2})-(\d{1,2})", s)
    if m:
        return f"{m.group(1)}-{int(m.group(2)):02d}-{int(m.group(3)):02d}"
    return s


def _merge_num(v: Any) -> float:
    if v is None:
        return 0.0
    if isinstance(v, (int, float)) and not isinstance(v, bool):
        return float(v)
    try:
        return float(re.sub(r"[^0-9.\-]", "", str(v)) or 0)
    except Exception:
        return 0.0


def _dashboard_parse_excel_for_merge(data: bytes) -> Dict[str, Any]:
    """계약 엑셀(xlsx)에서 헤더·데이터 행을 읽는다 (v3.9.49 병합용 · 서버 openpyxl)."""
    import io
    from openpyxl import load_workbook

    wb = load_workbook(io.BytesIO(data), read_only=True, data_only=True)
    try:
        for ws in wb.worksheets:
            it = ws.iter_rows(values_only=True)
            header: Optional[List[str]] = None
            header_keys: List[str] = []
            cmap: Dict[str, int] = {}
            for i, r in enumerate(it):
                vals = list(r)
                keys = [_merge_norm_key(x) for x in vals]
                cm = _merge_canon_map(keys)
                if all(f in cm for f in _MERGE_REQUIRED):
                    header = [("" if x is None else str(x).replace("\n", " ").strip()) for x in vals]
                    header_keys = keys
                    cmap = cm
                    break
                if i > 15:
                    break
            if header is None:
                continue
            rows: List[List[Any]] = []
            skipped = 0
            for r in it:
                vals = list(r)
                if not any(v is not None and str(v).strip() != "" for v in vals):
                    continue
                co = str(vals[cmap["company"]] or "").strip() if cmap["company"] < len(vals) else ""
                first = str(vals[0] or "").strip() if vals else ""
                team = str(vals[cmap["team"]] or "").strip() if cmap["team"] < len(vals) else ""
                if not co:
                    skipped += 1
                    continue
                if any(x in (first + team) for x in ("합계", "총계", "소계")):
                    skipped += 1
                    continue
                rows.append(vals)
            if rows:
                return {"sheetName": (ws.title or "보험계약사항")[:31], "header": header, "headerKeys": header_keys,
                        "canon": cmap, "rows": rows, "skipped": skipped}
    finally:
        try:
            wb.close()
        except Exception:
            pass
    raise ValueError("required_columns_not_found")


def _dashboard_merge_daily(full_bytes: bytes, daily_bytes: bytes) -> Tuple[bytes, Dict[str, Any]]:
    """기존 전체 계약 엑셀에 당일 계약 엑셀을 중복 제거 후 병합한다 (v3.9.49).

    중복 판정: 증권번호(보험사명+증권번호) 우선 · 증권번호가 없으면 계약일자+팀장명+보험사명+상품명+월보험료.
    같은 계약이면 당일 파일의 최신 내용으로 갱신하고 새 계약이면 추가한다.
    """
    import io
    from openpyxl import Workbook

    full = _dashboard_parse_excel_for_merge(full_bytes)
    daily = _dashboard_parse_excel_for_merge(daily_bytes)
    fkeys = list(full["headerKeys"])
    fcmap = full["canon"]
    dcmap = daily["canon"]
    # 전체 파일 헤더에 없는 당일 파일의 표준 열은 헤더를 추가해 보존한다
    for field, idx in dcmap.items():
        dk = daily["headerKeys"][idx]
        if field not in fcmap and dk and dk not in fkeys:
            fkeys.append(dk)
            full["header"].append(daily["header"][idx] if idx < len(daily["header"]) else field)
            fcmap[field] = len(fkeys) - 1

    def _row_rec(vals: List[Any], keys: List[str], cmap: Dict[str, int]) -> Dict[str, Any]:
        rec: Dict[str, Any] = {}
        for i, k in enumerate(keys):
            if k:
                rec[k] = vals[i] if i < len(vals) else None
        return rec

    def _canonical(rec: Dict[str, Any], cmap: Dict[str, int], keys: List[str]) -> Dict[str, Any]:
        out: Dict[str, Any] = {}
        for field, idx in cmap.items():
            out[field] = rec.get(keys[idx]) if idx < len(keys) else None
        return out

    def _key(c: Dict[str, Any]) -> str:
        pol = str(c.get("policy") or "").strip()
        co = str(c.get("company") or "").strip()
        if pol:
            return "p|" + co + "|" + pol
        return "k|" + "|".join([
            _merge_date_str(c.get("date")), str(c.get("team") or "").strip(), co,
            str(c.get("product") or "").strip(), str(int(round(_merge_num(c.get("premium"))))),
        ])

    merged: Dict[str, Dict[str, Any]] = {}
    order: List[str] = []
    for vals in full["rows"]:
        rec = _row_rec(vals, full["headerKeys"], full["canon"])
        k = _key(_canonical(rec, full["canon"], full["headerKeys"]))
        if k not in merged:
            order.append(k)
        merged[k] = rec

    added = updated = 0
    for vals in daily["rows"]:
        drec = _row_rec(vals, daily["headerKeys"], daily["canon"])
        dcanon = _canonical(drec, daily["canon"], daily["headerKeys"])
        k = _key(dcanon)
        # 당일 행 → 전체 파일 헤더 키 도메인으로 변환
        conv: Dict[str, Any] = {}
        for field, didx in dcmap.items():
            if field in fcmap:
                conv[fkeys[fcmap[field]]] = vals[didx] if didx < len(vals) else None
        for i, dk in enumerate(daily["headerKeys"]):
            if dk and dk in fkeys and i < len(vals):
                conv[dk] = vals[i]
        if k in merged:
            base = merged[k]
            for kk, vv in conv.items():
                if vv is not None and str(vv).strip() != "":
                    base[kk] = vv
            updated += 1
        else:
            merged[k] = conv
            order.append(k)
            added += 1

    wb = Workbook(write_only=True)
    ws = wb.create_sheet(title=full["sheetName"] or "보험계약사항")
    ws.append(full["header"])
    for k in order:
        rec = merged[k]
        ws.append([rec.get(fk) for fk in fkeys])
    buf = io.BytesIO()
    wb.save(buf)
    try:
        wb.close()
    except Exception:
        pass
    stats = {
        "received": len(daily["rows"]),
        "added": added,
        "updated": updated,
        "duplicates": updated,
        "totalRows": len(order),
        "sheetName": full["sheetName"],
    }
    return buf.getvalue(), stats


def _work_ai_drive_upload(data: bytes, file_name: str) -> Tuple[bool, Dict[str, Any]]:
    """병합된 계약 엑셀을 Work AI 드라이브 폴더에 자동 저장한다 (v3.9.49 · 브릿지 doPost).

    POST WORK_AI_DRIVE_BRIDGE_URL?key=<ADMIN_KEY>  JSON {key, action:'upload', fileName, mimeType, base64, folderId}
    브릿지가 아직 doPost 미지원(HTML/404/405)이면 (False, {error:'bridge_bad_json' 등})을 돌려준다.
    """
    bridge = _work_ai_drive_bridge_url()
    if not bridge:
        return False, {"ok": False, "error": "bridge_not_configured"}
    if not ADMIN_KEY:
        return False, {"ok": False, "error": "admin_key_not_configured"}
    payload = {
        "key": ADMIN_KEY,
        "action": "upload",
        "fileName": file_name,
        "mimeType": "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
        "base64": base64.b64encode(data).decode("ascii"),
        "folderId": WORK_AI_DRIVE_FOLDER_ID,
    }
    body = json.dumps(payload, ensure_ascii=False).encode("utf-8")
    sep = "&" if "?" in bridge else "?"
    url = bridge + sep + "key=" + urllib.parse.quote(ADMIN_KEY, safe="")
    try:
        req = urllib.request.Request(url, data=body, method="POST", headers={
            "Content-Type": "application/json; charset=utf-8",
            "Accept": "application/json",
            "User-Agent": "skyblue-dashboard-upload/1.0",
        })
        with urllib.request.urlopen(req, timeout=WORK_AI_DRIVE_BRIDGE_TIMEOUT) as resp:
            raw = resp.read()
    except urllib.error.HTTPError as e:
        return False, {"ok": False, "error": "bridge_http_%d" % e.code}
    except Exception as e:
        ename = type(e).__name__.lower()
        if "timeout" in ename or "timed out" in str(e).lower():
            return False, {"ok": False, "error": "bridge_timeout"}
        return False, {"ok": False, "error": "bridge_unreachable", "detail": str(e)[:200]}
    txt = raw.decode("utf-8", "ignore")
    try:
        j = json.loads(txt)
    except Exception:
        return False, {"ok": False, "error": "bridge_bad_json",
                       "detail": ("html" if "<html" in txt.lower() else "not_json")}
    if not isinstance(j, dict):
        return False, {"ok": False, "error": "bridge_bad_json"}
    if j.get("ok") is not True:
        return False, {"ok": False, "error": "bridge_rejected", "detail": str(j.get("error") or j.get("message") or "")[:200]}
    return True, {"ok": True, "fileId": j.get("fileId"), "fileName": j.get("fileName") or file_name, "url": j.get("url")}


def _dashboard_record_history(meta: Dict[str, Any], entry: Dict[str, Any]) -> None:
    hist = list(meta.get("history") or [])
    hist.insert(0, entry)
    meta["history"] = hist[:30]


def _upload_extract_file(request: Request, body: bytes) -> Tuple[bytes, str, Dict[str, str]]:
    ctype = request.headers.get("content-type") or ""
    fields: Dict[str, str] = {}
    files: Dict[str, Tuple[str, bytes]] = {}
    fname = ""
    if "multipart/form-data" in ctype.lower():
        fields, files = _parse_multipart_form(body, ctype)
        data = b""
        for k in ("file", "excel", "upload", "xlsx"):
            if k in files:
                fname, data = files[k]
                break
        if not data and files:
            fname, data = next(iter(files.values()))
    else:
        data = body
    return data, fname, fields


@app.post("/api/dashboard-excel/upload-daily")
async def api_dashboard_excel_upload_daily(request: Request):
    """당일 계약 엑셀을 기존 전체 계약 엑셀에 병합하고 Work AI 드라이브로 자동 저장 시도 (v3.9.49)."""
    if not _is_admin_authed(request):
        return JSONResponse({"ok": False, "error": "unauthorized"}, status_code=401, headers=_dashboard_headers())
    try:
        body = await request.body()
    except Exception:
        body = b""
    data, fname, fields = _upload_extract_file(request, body)
    qp = request.query_params
    if not data:
        return JSONResponse({"ok": False, "error": "empty_body"}, status_code=400, headers=_dashboard_headers())
    if len(data) > DASHBOARD_EXCEL_MAX_BYTES:
        return JSONResponse({"ok": False, "error": "too_large"}, status_code=413, headers=_dashboard_headers())
    if not (data.startswith(b"PK\x03\x04") or data.startswith(b"\xd0\xcf\x11\xe0")):
        return JSONResponse({"ok": False, "error": "not_xlsx"}, status_code=400, headers=_dashboard_headers())
    uploaded_name = (fields.get("fileName") or qp.get("fileName") or fname or "당일계약.xlsx").strip()
    _dashboard_excel_load_from_disk()
    full = DASHBOARD_EXCEL_CACHE.get("data")
    if not full:
        _dashboard_excel_auto_sync_if_empty()
        full = DASHBOARD_EXCEL_CACHE.get("data")
    if not full:
        return JSONResponse({"ok": False, "error": "no_base_file",
                             "message": "먼저 전체 계약 엑셀이 등록되어 있어야 당일 파일을 병합할 수 있습니다."},
                            status_code=409, headers=_dashboard_headers())
    try:
        merged_bytes, stats = _dashboard_merge_daily(full, data)
    except ValueError as e:
        return JSONResponse({"ok": False, "error": "invalid_excel", "detail": str(e)[:200]},
                            status_code=400, headers=_dashboard_headers())
    except Exception as e:
        return JSONResponse({"ok": False, "error": "merge_failed", "detail": str(e)[:200]},
                            status_code=500, headers=_dashboard_headers())
    now = _dashboard_excel_kst_now()
    prev_meta = dict(DASHBOARD_EXCEL_CACHE.get("meta") or {})
    base_name = str(prev_meta.get("fileName") or "생.손보계약사항_관리자.xlsx").strip() or "생.손보계약사항_관리자.xlsx"
    if _is_family_contract_file_name(base_name):
        base_name = "생.손보계약사항_관리자.xlsx"
    drive_ok, drive_res = _work_ai_drive_upload(merged_bytes, base_name)
    entry = {
        "at": now, "kind": "daily", "fileName": uploaded_name,
        "received": stats["received"], "added": stats["added"], "updated": stats["updated"],
        "totalRows": stats["totalRows"], "driveSaved": bool(drive_ok),
        "driveError": None if drive_ok else drive_res.get("error"),
    }
    new_meta = dict(prev_meta)
    new_meta.update({
        "fileName": base_name, "syncedAt": now, "modifiedTime": now,
        "size": len(merged_bytes), "lastDailyUploadAt": now,
    })
    _dashboard_record_history(new_meta, entry)
    try:
        _save_dashboard_excel(merged_bytes, new_meta)
    except Exception as e:
        return JSONResponse({"ok": False, "error": "save_failed", "detail": str(e)[:200]},
                            status_code=500, headers=_dashboard_headers())
    payload = {
        "ok": True, "hasFile": True, "merged": True,
        "received": stats["received"], "added": stats["added"], "updated": stats["updated"],
        "duplicates": stats["duplicates"], "totalRows": stats["totalRows"],
        "sheetName": stats["sheetName"], "fileName": base_name, "uploadedName": uploaded_name,
        "syncedAt": now, "size": len(merged_bytes),
        "driveSaved": bool(drive_ok), "driveError": None if drive_ok else drive_res.get("error"),
        "driveDetail": None if drive_ok else drive_res.get("detail"),
    }
    return JSONResponse(payload, headers=_dashboard_headers())


@app.post("/api/dashboard-excel/upload-full")
async def api_dashboard_excel_upload_full(request: Request):
    """전체 계약 엑셀 교체 + Work AI 드라이브 자동 저장 시도 (v3.9.49)."""
    if not _is_admin_authed(request):
        return JSONResponse({"ok": False, "error": "unauthorized"}, status_code=401, headers=_dashboard_headers())
    try:
        body = await request.body()
    except Exception:
        body = b""
    data, fname, fields = _upload_extract_file(request, body)
    qp = request.query_params
    if not data:
        return JSONResponse({"ok": False, "error": "empty_body"}, status_code=400, headers=_dashboard_headers())
    if len(data) > DASHBOARD_EXCEL_MAX_BYTES:
        return JSONResponse({"ok": False, "error": "too_large"}, status_code=413, headers=_dashboard_headers())
    if not (data.startswith(b"PK\x03\x04") or data.startswith(b"\xd0\xcf\x11\xe0")):
        return JSONResponse({"ok": False, "error": "not_xlsx"}, status_code=400, headers=_dashboard_headers())
    fileName = (fields.get("fileName") or qp.get("fileName") or fname or "생.손보계약사항_관리자.xlsx").strip()
    # v3.9.51: 전체 계약 교체 자리에도 본인가족계약 파일은 받지 않는다.
    if _is_family_contract_file_name(fileName):
        return JSONResponse({"ok": False, "error": "family_file_rejected", "fileName": fileName,
                             "message": "본인가족계약 파일은 전체 계약 엑셀로 교체할 수 없습니다. Work AI 폴더의 전체 계약 엑셀을 올려 주세요."},
                            status_code=400, headers=_dashboard_headers())
    now = _dashboard_excel_kst_now()
    try:
        rows_info = _dashboard_parse_excel_for_merge(data)
        total_rows = len(rows_info["rows"])
    except Exception:
        total_rows = None
    drive_ok, drive_res = _work_ai_drive_upload(data, fileName)
    entry = {"at": now, "kind": "full", "fileName": fileName, "received": total_rows or 0,
             "added": 0, "updated": 0, "totalRows": total_rows or 0,
             "driveSaved": bool(drive_ok), "driveError": None if drive_ok else drive_res.get("error")}
    _dashboard_excel_load_from_disk()
    meta = {
        "fileName": fileName, "fileId": (fields.get("fileId") or qp.get("fileId") or None),
        "modifiedTime": (fields.get("modifiedTime") or qp.get("modifiedTime") or now),
        "syncedAt": now, "size": len(data),
        "history": list((DASHBOARD_EXCEL_CACHE.get("meta") or {}).get("history") or []),
    }
    _dashboard_record_history(meta, entry)
    try:
        _save_dashboard_excel(data, meta)
    except Exception as e:
        return JSONResponse({"ok": False, "error": "save_failed", "detail": str(e)[:200]},
                            status_code=500, headers=_dashboard_headers())
    payload = {"ok": True, "hasFile": True, "replaced": True, "totalRows": total_rows,
               "fileName": fileName, "syncedAt": now, "size": len(data),
               "driveSaved": bool(drive_ok), "driveError": None if drive_ok else drive_res.get("error"),
               "driveDetail": None if drive_ok else drive_res.get("detail")}
    return JSONResponse(payload, headers=_dashboard_headers())


# ── v3.9.49: /dashboard '수수료·시책 계산기' 게시판 API (챗봇과 100% 같은 계산 함수 호출) ──
_CALC_CATALOG_CACHE: Dict[str, Any] = {"built": False, "data": None}


def _calc_life_comp_clean(name: str) -> str:
    cc = name.replace("생명", "").replace("라이프", "").replace("연금", "").strip().lower()
    if cc in ("아이엠",):
        cc = "im"
    if cc in ("미래에셋",):
        cc = "미래"
    return cc


def _calc_build_catalog() -> Dict[str, Any]:
    life_items = list(LIFE_CATALOG.items())
    life_companies: List[Dict[str, Any]] = []
    for name, info in ALL_COMPANIES.items():
        if info.get("category") != "생명보험":
            continue
        cc = _calc_life_comp_clean(name)
        prods: List[Dict[str, Any]] = []
        for (sheet, prod), grp in life_items:
            if not _sheet_matches_company(sheet, cc, grp.get("company", "")):
                continue
            matrix: Dict[str, Dict[str, Any]] = {}
            for it in grp.get("items", []):
                g = str(it.get("gubun") or "기본")
                t = str(it.get("term") or "-")
                matrix.setdefault(g, {})[t] = it.get("s_factor")
            prods.append({
                "name": prod,
                "clean": clean_product_display_name(prod),
                "gubuns": list(matrix.keys()),
                "terms": list(dict.fromkeys(t for g in matrix.values() for t in g.keys())),
                "matrix": matrix,
            })
        prods.sort(key=lambda x: x["name"])
        life_companies.append({"name": name, "products": prods})

    months = NONLIFE_WEEKLY_DATA.get("months") or {}
    latest_ym = max(months.keys()) if months else ""
    month_obj = months.get(latest_ym) or {}
    wk_objs = month_obj.get("weeks") or {}
    cur = nonlife_target_week()
    week_ids = [w for w in WEEK_LABELS if w in wk_objs]
    if cur and cur not in week_ids:
        week_ids.append(cur)
    weeks: Dict[str, Any] = {}
    for w in week_ids:
        wo = wk_objs.get(w) or {}
        comps: Dict[str, Any] = {}
        for cname, cv in (wo.get("companies") or {}).items():
            types = []
            for key, label in (("주력", "주력보종"), ("일반", "일반 인보험")):
                inc = cv.get(key)
                if isinstance(inc, dict) and inc:
                    types.append({"id": key, "label": label, "name": inc.get("name") or ""})
            comps[cname] = {"period": cv.get("period") or wo.get("period") or "", "types": types}
        weeks[w] = {"id": w, "period": wo.get("period") or "", "companies": comps}
    nonlife = {
        "currentMonth": NONLIFE_WEEKLY_DATA.get("current_month") or latest_ym,
        "monthLabel": nonlife_month_label(),
        "currentWeek": cur,
        "weekIds": week_ids,
        "weeks": weeks,
        "companies": list(NONLIFE_RULES.get("companies") or []),
    }
    return {"life": {"companies": life_companies}, "nonlife": nonlife}


@app.get("/api/calc/catalog")
def api_calc_catalog(request: Request):
    """수수료·시책 계산기 선택 트리 — 생보 상품/구분/납기(조견표) + 손보 회사/주차/구분 (v3.9.49)."""
    if not _is_admin_authed(request):
        return JSONResponse({"ok": False, "error": "unauthorized"}, status_code=401, headers=_dashboard_headers())
    if not _CALC_CATALOG_CACHE.get("built"):
        _CALC_CATALOG_CACHE["data"] = _calc_build_catalog()
        _CALC_CATALOG_CACHE["built"] = True
    data = dict(_CALC_CATALOG_CACHE["data"])
    data["ok"] = True
    data["version"] = app.version
    return JSONResponse(data, headers=_dashboard_headers())


def _calc_inc_split(res: Dict[str, Any]) -> Dict[str, Any]:
    """산출 근거(basis)에서 '익월' 안의 SKY(%) 요율을 읽어 익월 원수사/SKY 시책을 나눈다 (v3.9.49)."""
    basis = str(res.get("basis_desc") or "")
    prem = int(res.get("premium") or 0)
    nm = int(res.get("next_month_inc") or 0)
    sky_pct = 0.0
    m = re.search(r"익월[^()]*\(([^)]*)\)", basis)
    if m:
        for tok in m.group(1).split("+"):
            if re.search(r"(?:SKY|스카이)", tok, re.I):
                nums = re.findall(r"\d+(?:\.\d+)?", tok)
                if nums:
                    sky_pct = float(nums[-1])
                    break
    if sky_pct <= 0:
        m2 = re.search(r"익월[^+]{0,60}?(?:SKY|스카이)[^0-9+]{0,24}?(\d+(?:\.\d+)?)\s*%", basis, re.I)
        if m2:
            sky_pct = float(m2.group(1))
    nm_sky = min(int(round(prem * sky_pct / 100.0)), nm) if sky_pct > 0 else 0
    return {"nextMonthCompany": nm - nm_sky, "nextMonthSky": nm_sky, "nextMonthSkyPct": round(sky_pct, 1)}


def _calc_run_engine(kind: str, req: Dict[str, Any], premium: int) -> Dict[str, Any]:
    """calculate_life / calculate_nonlife 를 그대로 호출한다 (별도 복제 금지 · v3.9.49)."""
    if kind == "life":
        comp = str(req.get("company") or "").strip()
        prod = str(req.get("product") or "").strip()
        gubun = str(req.get("gubun") or "").strip()
        term = str(req.get("term") or "").strip()
        cc = _calc_life_comp_clean(comp)
        grp = None
        for (sheet, pname), g in LIFE_CATALOG.items():
            if pname == prod and _sheet_matches_company(sheet, cc, g.get("company", "")):
                grp = g
                break
        if grp is None:
            raise ValueError("bad_product")
        items = grp.get("items", [])
        all_gubuns = list(dict.fromkeys(str(it.get("gubun") or "기본") for it in items))
        all_terms = list(dict.fromkeys(str(it.get("term") or "-") for it in items))
        if gubun and gubun not in all_gubuns:
            raise ValueError("bad_gubun")
        if term and term != "-" and term not in all_terms:
            raise ValueError("bad_term")
        match = [it for it in items if (not gubun or str(it.get("gubun") or "기본") == gubun) and (not term or str(it.get("term") or "-") == term)]
        if not term:
            match = [it for it in items if (not gubun or it.get("gubun") == gubun)]
        if not match:
            raise ValueError("invalid_combination")
        it = match[0]
        return calculate_life(
            comp, prod, premium, s_factor=float(it.get("s_factor") or 1000.0), term=term,
            incentive_type="전략", continuous_mode=str(req.get("continuous_mode") or "none"),
            contract_type=str(req.get("contract_type") or "개인"), gubun=gubun)
    else:
        comp = str(req.get("company") or "").strip()
        if comp not in (NONLIFE_RULES.get("companies") or []):
            raise ValueError("bad_company")
        itype = str(req.get("incentive_type") or "주력")
        if itype not in ("주력", "일반"):
            raise ValueError("bad_incentive_type")
        week = req.get("week") or None
        if week and week not in WEEK_LABELS:
            raise ValueError("bad_week")
        label = "주력보종" if itype == "주력" else "일반 인보험"
        return calculate_nonlife(comp, label, premium, itype, str(req.get("continuous_mode") or "none"),
                                 requested_week=week)


def _calc_result_payload(kind: str, res: Dict[str, Any]) -> Dict[str, Any]:
    prem = int(res.get("premium") or 0)
    sy = int(res.get("sy_inc") or 0)
    split_13 = int(res.get("split_inc") or 0) - sy
    inc_split = _calc_inc_split(res)
    return {
        "category": res.get("category"), "company": res.get("company"), "productName": res.get("product_name"),
        "gubun": res.get("gubun") or "", "term": res.get("term") or "", "premium": prem,
        "sFactor": res.get("s_factor"), "conversionRate": res.get("conversion_rate"), "sGrade": res.get("s_grade"),
        "fee": {
            "nextMonth": int(res.get("next_month_comm") or 0), "nextMonthRate": res.get("next_month_comm_rate", 0),
            "installment": int(res.get("installment_comm") or 0), "installmentRate": res.get("installment_comm_rate", 0),
            "total": int(res.get("total_comm") or 0),
        },
        "incentive": {
            "nextMonth": int(res.get("next_month_inc") or 0), "nextMonthRate": res.get("next_month_inc_rate", 0),
            "nextMonthCompany": inc_split["nextMonthCompany"], "nextMonthSky": inc_split["nextMonthSky"],
            "nextMonthSkyPct": inc_split["nextMonthSkyPct"],
            "split13": split_13,
            "split13Rate": round(split_13 / prem * 100.0, 1) if prem else 0,
            "sy15": sy, "sy15Rate": res.get("sy_inc_rate", 0),
            "splitTotal": int(res.get("split_inc") or 0), "splitTotalRate": res.get("split_inc_rate", 0),
            "total": int(res.get("total_inc") or 0), "totalRate": res.get("total_inc_rate", 0),
        },
        "totals": {
            "nextMonth": int(res.get("total_next_month") or 0),
            "split": int(res.get("total_split") or 0),
            "grandTotal": int(res.get("grand_total") or 0),
        },
        "basis": res.get("basis_desc") or "", "contDesc": res.get("cont_desc") or "",
        "contBonusRate": res.get("cont_bonus_rate", 0),
        "monthPending": bool(res.get("month_pending")), "notListed": bool(res.get("not_listed")),
        "week": res.get("week") or "", "period": res.get("period") or "",
        "isFallback": bool(res.get("is_fallback")), "targetWeek": res.get("target_week") or "",
        "flyer": res.get("flyer") or "",
    }


@app.post("/api/calc/run")
async def api_calc_run(request: Request):
    """수수료·시책 계산기 — 챗봇과 같은 계산 함수로 즉시 산출 (v3.9.49)."""
    if not _is_admin_authed(request):
        return JSONResponse({"ok": False, "error": "unauthorized"}, status_code=401, headers=_dashboard_headers())
    try:
        body = await request.body()
        req = json.loads(body.decode("utf-8") or "{}")
    except Exception:
        return JSONResponse({"ok": False, "error": "bad_json"}, status_code=400, headers=_dashboard_headers())
    if not isinstance(req, dict):
        return JSONResponse({"ok": False, "error": "bad_json"}, status_code=400, headers=_dashboard_headers())
    kind = str(req.get("kind") or "life").strip().lower()
    if kind not in ("life", "nonlife"):
        return JSONResponse({"ok": False, "error": "bad_kind"}, status_code=400, headers=_dashboard_headers())
    try:
        premium = int(round(float(req.get("premium") or 0)))
    except Exception:
        premium = 0
    if premium < 10000 or premium > 10000000:
        return JSONResponse({"ok": False, "error": "bad_premium"}, status_code=400, headers=_dashboard_headers())
    if kind == "life":
        comp = str(req.get("company") or "").strip()
        if comp not in ALL_COMPANIES or ALL_COMPANIES[comp].get("category") != "생명보험":
            return JSONResponse({"ok": False, "error": "bad_company"}, status_code=400, headers=_dashboard_headers())
    else:
        if str(req.get("company") or "").strip() not in (NONLIFE_RULES.get("companies") or []):
            return JSONResponse({"ok": False, "error": "bad_company"}, status_code=400, headers=_dashboard_headers())
    try:
        res = _calc_run_engine(kind, req, premium)
    except ValueError as e:
        return JSONResponse({"ok": False, "error": str(e)}, status_code=400, headers=_dashboard_headers())
    except Exception as e:
        return JSONResponse({"ok": False, "error": "calc_failed", "detail": str(e)[:200]},
                            status_code=500, headers=_dashboard_headers())
    quick = []
    for p2 in (100000, 200000, 300000):
        try:
            r2 = _calc_run_engine(kind, req, p2)
            quick.append({"premium": p2, "grandTotal": int(r2.get("grand_total") or 0),
                          "totalComm": int(r2.get("total_comm") or 0), "totalInc": int(r2.get("total_inc") or 0),
                          "totalNextMonth": int(r2.get("total_next_month") or 0),
                          "totalSplit": int(r2.get("total_split") or 0)})
        except Exception:
            pass
    payload = {"ok": True, "kind": kind, "version": app.version, "input": dict(req, premium=premium),
               "result": _calc_result_payload(kind, res), "quickCompare": quick}
    return JSONResponse(payload, headers=_dashboard_headers())


@app.get("/admin/participants")
def get_admin_participants(key: str = ""):
    if not _is_admin_key(key):
        return {"error": "unauthorized"}
    parts = get_sorted_participants()
    for p in parts:
        p["is_authorized"] = is_authorized(p.get("id", ""))
    return {
        "invite_code": get_invite_code(),
        "authorized_count": len(AUTH_CACHE.get("authorized_users", {})),
        "participants": parts,
        "blocked": list(AUTH_CACHE.get("blocked", {}).values()),
        "admins": AUTH_CACHE.get("admins", [])
    }

class InviteCodeApiRequest(BaseModel):
    key: str
    action: str  # "get", "set", "reset"
    code: Optional[str] = None

@app.post("/admin/invite_code")
async def admin_manage_invite_code(request: Request):
    data = await request.json()
    if not _is_admin_key(data.get("key")):
        return {"error": "unauthorized"}
    action = data.get("action", "get")
    if action == "set" and data.get("code"):
        set_invite_code(data["code"])
        return {"ok": True, "msg": f"초대코드가 '{data['code']}'(으)로 변경되었습니다.", "invite_code": data["code"]}
    elif action == "reset":
        reset_authorized_users()
        return {"ok": True, "msg": "인증 사용자가 전체 초기화되었습니다.", "invite_code": get_invite_code()}
    else:
        return {"ok": True, "invite_code": get_invite_code(), "authorized_count": len(AUTH_CACHE.get("authorized_users", {}))}

@app.post("/admin/block")
async def admin_block_user(request: Request):
    data = await request.json()
    if not _is_admin_key(data.get("key")):
        return {"error": "unauthorized"}
    target = str(data.get("target", ""))
    ok, msg = block_user_by_target(target)
    return {"ok": ok, "msg": msg}

@app.post("/admin/unblock")
async def admin_unblock_user(request: Request):
    data = await request.json()
    if not _is_admin_key(data.get("key")):
        return {"error": "unauthorized"}
    target = str(data.get("target", ""))
    ok, msg = unblock_user_by_target(target)
    return {"ok": ok, "msg": msg}

@app.post("/skill/calculate")
async def kakao_skill_calculate(request: Request):
    """카카오 스킬 진입점 — 어떤 응답이든 하단에 [🏆 종신TOP10]을 상시 유지한다 (v3.8.15)."""
    resp = await handle_kakao_skill_request(request)
    return ensure_top10_in_response(resp)


async def handle_kakao_skill_request(request: Request):
    try:
        body = await request.json()
    except Exception:
        return build_fallback_response()

    user_request = body.get("userRequest", {})
    utterance = user_request.get("utterance", "").strip()
    user = user_request.get("user", {})
    user_id = user.get("id", "")

    # [0단계] 관리자 등록 키워드 감지 (최정우 본부장님 카카오톡 연결)
    if any(k in utterance for k in ["관리자", "본부장"]) and any(k in utterance for k in ["최정우", "안양비전", "비전본부", "skyblue", "관리자", "등록"]):
        register_admin(user_id, "최정우 본부장 (Admin)")
        return build_admin_registered_response()

    # [1단계] 차단(강퇴) 계정 차단
    if is_blocked(user_id):
        return build_blocked_response()

    # [2단계] 관리자 전용 명령어 (명단, 강퇴, 차단목록, 차단해제)
    if is_admin(user_id):
        admin_res = handle_admin_command(utterance)
        if admin_res:
            return admin_res

    # [3단계] 참여자 활동 자동 기록 (초고속 로컬 0.0001초)
    track_participant(user_id, utterance)

    # [계산초기화 핸들러]
    if utterance in ["계산초기화", "초기화", "리셋", "reset", "처음으로", "처음"]:
        if user_id and user_id in AUTH_CACHE.get("participants", {}):
            AUTH_CACHE["participants"][user_id].pop("pending_compare", None)
        clear_last_calc(user_id)
        clear_top10_session(user_id)
        return build_help_response()

    # [계산 근거 보기] (v3.9.17) — 직전 계산 조건 그대로 적용 요율·시상 항목·조견표 기준일을 보여 준다
    if utterance.strip() in (HINT_BASIS_QUERY, "산출근거", "계산근거 보기", "📋 산출근거"):
        prev_ctx = get_last_calc(user_id)
        if prev_ctx:
            return build_basis_detail_response(prev_ctx)
        return {
            "version": "2.0",
            "template": {
                "outputs": [{"simpleText": {
                    "text": "📋 계산 근거를 볼 직전 계산이 없습니다.\n회사·상품·금액을 입력해 계산한 뒤 다시 눌러 주세요."
                }}],
                "quickReplies": with_top10_quick([
                    {"messageText": "도움말", "action": "message", "label": "💡 사용법"}
                ])
            }
        }

    # [종신보험 총수령 TOP10] (v3.8.15)
    #  "5년납 종신보험 총수령 top10", "종신TOP10" 버튼, "종신 top 10" 모두 여기서 처리한다.
    #  단건 계산·비교·금액 재계산 라우팅보다 먼저 잡아 종신 상품 매칭과 충돌하지 않게 한다.
    if is_top10_query(utterance):
        if user_id and user_id in AUTH_CACHE.get("participants", {}):
            AUTH_CACHE["participants"][user_id].pop("pending_compare", None)
        clear_last_calc(user_id)
        clear_pending_ask(user_id)
        return handle_wholelife_top10_query(utterance, user_id)

    # [회사 없는 종신 납기 질의] "15년납 종신보험", "7년납 종신보험 총수령" → 총수령 순위 (v3.8.15)
    if is_wholelife_term_only_query(utterance):
        if user_id and user_id in AUTH_CACHE.get("participants", {}):
            AUTH_CACHE["participants"][user_id].pop("pending_compare", None)
        clear_last_calc(user_id)
        clear_pending_ask(user_id)
        term = top10_requested_term(utterance) or TOP10_TERMS[2]
        premium = parse_premium(utterance) or TOP10_DEFAULT_PREMIUM
        remember_top10_session(user_id, term, premium)
        return build_top10_list_response(term, premium)

    # [비교하기 버튼 탭 핸들러]
    if utterance.startswith("비교선택:"):
        raw_info = utterance.replace("비교선택:", "").strip()
        parts = raw_info.split("|")
        b_comp = parts[0] if len(parts) > 0 else ""
        b_prod = parts[1] if len(parts) > 1 else ""
        b_prem = parts[2] if len(parts) > 2 else ""
        b_term = parts[3] if len(parts) > 3 else ""
        
        if user_id:
            if "participants" not in AUTH_CACHE:
                AUTH_CACHE["participants"] = {}
            if user_id not in AUTH_CACHE["participants"]:
                AUTH_CACHE["participants"][user_id] = {"id": user_id, "first_seen": get_now_kst(), "count": 0}
            AUTH_CACHE["participants"][user_id]["pending_compare"] = f"{b_comp} {b_prod} {b_prem} {b_term}".strip()
            
        display_name = f"{b_comp} · {b_prod} ({b_prem}"
        if b_term: display_name += f" · {b_term}"
        display_name += ")"
        
        candidates_comp = ["KB손보", "DB생명", "현대해상", "흥국생명", "동양생명"]
        q_replies = []
        for sc in candidates_comp:
            if sc != b_comp:
                q_replies.append({
                    "messageText": f"{sc} {b_prem}".strip(),
                    "action": "message",
                    "label": f"{sc} {b_prem}"
                })
        q_replies.append({"messageText": "계산초기화", "action": "message", "label": "🔄 계산초기화"})
        
        return {
            "version": "2.0",
            "template": {
                "outputs": [
                    {
                        "simpleText": {
                            "text": (
                                f"⚖️ [비교 상품 선택]\n\n"
                                f"앞서 조회하신 기준 상품 (좌측 카드):\n"
                                f"👉 {display_name}\n\n"
                                f"어떤 상품과 비교하고 싶으신가요?\n"
                                f"비교할 회사명이나 상품명을 입력해 주세요!\n"
                                f"(예: `KB손보 20만`, `흥국 20만`, `현대 20만`)\n\n"
                                f"※ 비교를 멈추시려면 아래 [🔄 계산초기화]를 눌러주세요."
                            )
                        }
                    }
                ],
                "quickReplies": with_top10_quick(q_replies[:6])
            }
        }

    # [비교 진행 중 사용자 입력 핸들러]
    if user_id and user_id in AUTH_CACHE.get("participants", {}):
        pending_base = AUTH_CACHE["participants"][user_id].get("pending_compare")
        if pending_base and not utterance.startswith("비교:"):
            # 기준 상품과 사용자가 입력한 비교군 계산
            res1 = evaluate_single_product_calc(pending_base)
            base_prem = res1.get("premium", 200000) if res1 else 200000
            res2 = evaluate_single_product_calc(utterance, default_premium=base_prem)
            if res1 and res2:
                AUTH_CACHE["participants"][user_id].pop("pending_compare", None)
                return build_carousel_compare_response(res1, res2)

    # [금액만 재계산 핸들러] (v3.8.8)
    # 계산 카드를 받은 직후 금액만 입력하면 같은 회사·상품·납기·형(종)·주차 조건 그대로
    # 금액만 바꿔 즉시 재계산한다. 유사상품·납기·형 선택 및 비교/초기화 플로우는 건드리지 않는다.
    amount_only = parse_amount_only(utterance)
    if amount_only is not None:
        prev_ctx = get_last_calc(user_id)
        if prev_ctx:
            try:
                recalc_resp, recalc_calc = build_recalc_response(prev_ctx, amount_only)
            except Exception:
                clear_last_calc(user_id)
            else:
                # 새 금액으로 세션 기준 갱신 → 30만 → 50만처럼 연속 재계산 유지
                updated_ctx = dict(prev_ctx)
                updated_ctx["premium"] = amount_only
                remember_last_calc(user_id, updated_ctx)
                # 비교 대기 중이었다면 기준 상품을 바뀐 금액으로 교체 (비교 플로우 유지)
                if user_id and AUTH_CACHE.get("participants", {}).get(user_id, {}).get("pending_compare"):
                    prem_man = amount_only // 10000
                    prem_str = f"{prem_man}만원" if prem_man > 0 else f"{amount_only:,}원"
                    base_parts = [recalc_calc.get("company", ""), recalc_calc.get("product_name", ""), prem_str]
                    if recalc_calc.get("term"):
                        base_parts.append(recalc_calc.get("term"))
                    AUTH_CACHE["participants"][user_id]["pending_compare"] = " ".join(p for p in base_parts if p).strip()
                return recalc_resp
        if not prev_ctx:
            # 종신TOP10 순위를 본 직후 금액만 입력 → 같은 납기로 금액만 바꿔 순위를 다시 낸다 (v3.8.15)
            top10_sess = get_top10_session(user_id)
            if top10_sess and top10_sess.get("term"):
                remember_top10_session(user_id, top10_sess["term"], amount_only)
                return build_top10_list_response(top10_sess["term"], amount_only)
            # 상품·금액을 되묻던 중 금액만 입력한 경우 → 되묻던 회사·상품·납기로 계산을 이어간다 (v3.8.9)
            pend = get_pending_ask(user_id)
            if pend:
                clear_pending_ask(user_id)
                prem_man = amount_only // 10000
                prem_part = f"{prem_man}만원" if prem_man > 0 else f"{amount_only:,}원"
                utterance = " ".join(x for x in [pend.get("company", ""), pend.get("product_name", ""), prem_part, pend.get("term", "")] if x)
        # 직전 계산도 없고 되묻던 조건도 없으면 기존 처리로 넘긴다
    else:
        # 금액만 입력이 아닌 새 질의는 직전 계산 기준·되묻던 조건·TOP10 세션을 모두 폐기
        clear_last_calc(user_id)
        clear_pending_ask(user_id)
        clear_top10_session(user_id)

    # 초대코드 입력 시 친절 안내 (2026-11-13 본부장님 지침: 초대코드 폐지)
    if check_invite_code_match(utterance) and not is_admin(user_id):
        return {
            "version": "2.0",
            "template": {
                "outputs": [
                    {
                        "simpleText": {
                            "text": "💡 현재 챗봇은 초대코드 입력 없이 누구나 바로 이용하실 수 있습니다!\n\n상품명과 보험료를 입력하시면 즉시 수수료와 시책을 계산해 드립니다.\n(예: `DB 더블업 20만 10년납`, `흥국 20만`)"
                        }
                    }
                ]
            }
        }

    # [5단계] 계산 및 일반 대화 처리 (인증 완료된 설계사)
    if not utterance or utterance in ["도움말", "사용법", "메뉴", "시작", "help", "?"]:
        return build_help_response()

    try:
        # 1. 시책지 전단지 직접 요청 처리 (v3.9.0: 가장 긴 회사명 우선 — '푸본현대 시책지'가 '현대'로 잡히던 오매칭 수정)
        if any(kw in utterance for kw in ['시책지', '시책표', '전단지', '시책확인']):
            matched_keys = [k for k in FLYER_MAP.keys() if k in utterance]
            if matched_keys:
                return build_flyer_response(max(matched_keys, key=len))
            return build_flyer_response("스카이블루")

        # 2. 회사명 및 금액 추출
        matched_comps = find_companies_in_text(utterance)
        premium = parse_premium(utterance)
        # 계약자 형태 (개인 vs 법인) 추출
        contract_type = ""
        if any(k in utterance for k in ['법인', '법인계약']):
            contract_type = "법인"
        elif any(k in utterance for k in ['개인', '개인계약']):
            contract_type = "개인"
        
        # 연속시상 모드 판정
        continuous_mode = "none"
        if "핑크" in utterance:
            continuous_mode = "c2"
        elif any(kw in utterance for kw in ['10-11', '11-12', '10월연속', '11월연속', '연속가동']):
            continuous_mode = "c1"
        elif any(kw in utterance for kw in ['풀', '모두', '둘다', '전체', '연속포함', '연속', '연계']):
            continuous_mode = "both"
            
        # 흥국생명 연속시상 질의 판정 (12월 원수사 시책지 대기중인 동안은 연속시상 안내를 타지 않는다 · v3.9.1)
        if (any(k in utterance for k in ['흥국']) and any(kw in utterance for kw in ['연속시상', '연속얼마', '10월실적', '10월'])
                and premium is None and (is_dec_life_flyer_registered("흥국생명") or ENABLE_NOVEMBER_LEGACY_LIFE_RULES)):
            remember_pending_ask(user_id, {"company": "흥국생명"})
            return build_heungkuk_continuous_inquiry_response()

        is_compare_query = (
            len(matched_comps) >= 2 or
            (len(matched_comps) >= 2 and any(k in utterance for k in ['비교', 'vs', 'VS', '대', '차이']))
        )

        # 3. 2개 또는 3개 회사 비교 처리 (총합만 비교하는 카드)
        if is_compare_query:
            target_comps = matched_comps[:3]
            # 상품군 비교에서 특정 회사에 그 상품군이 없으면 엉뚱한 상품으로 비교되지 않도록 안내 (v3.8.13)
            req_cat = detect_product_category(utterance, target_comps[0]) if target_comps else ''
            if req_cat:
                missing = []
                for c in target_comps:
                    if ALL_COMPANIES.get(c, {}).get('category') == '손해보험':
                        continue
                    prods = list_company_products(c)
                    if prods and not any(matches_category(p['full_product'], req_cat) for p in prods):
                        missing.append(c)
                if missing:
                    have = [c for c in target_comps if c not in missing]
                    msg = (f"🔍 {', '.join(missing)}은(는) 12월 조견표에 {req_cat} 상품이 없어 비교할 수 없습니다.")
                    if have:
                        msg += f"\n{req_cat} 상품이 있는 {', '.join(have)}만으로 비교하시려면 회사명을 다시 말씀해 주세요."
                    msg += "\n(상품명을 정확히 입력하시면 상품 단건 비교는 가능합니다.)"
                    return {"version": "2.0", "template": {"outputs": [{"simpleText": {"text": msg}}],
                                                          "quickReplies": [{"messageText": "도움말", "action": "message", "label": "💡 사용법 안내"}]}}
            comp_prem = premium or 200000
            comp_results = []
            for c in target_comps:
                res = calculate_company_for_compare(c, comp_prem, utterance, continuous_mode)
                comp_results.append(res)
            return build_compare_response(comp_results, comp_prem, continuous_mode)

        # 4. 단일 회사 처리
        if len(matched_comps) == 1:
            comp = matched_comps[0]

            # [상품군 없음 안내] '연금'을 물었는데 그 회사에 연금 상품이 없을 때 종신 등 다른 상품으로
            # 엉뚱하게 계산되는 것을 막는다 (v3.8.13)
            if ALL_COMPANIES.get(comp, {}).get('category') != '손해보험':
                req_cat = detect_product_category(utterance, comp)
                if req_cat:
                    comp_products = list_company_products(comp)
                    if comp_products and not any(matches_category(p['full_product'], req_cat) for p in comp_products):
                        return build_no_category_response(comp, req_cat, comp_products)

            cleaned = utterance
            for alias in ALL_COMPANIES[comp]['aliases']:
                cleaned = re.sub(re.escape(alias), '', cleaned, flags=re.IGNORECASE)
            cleaned_tokens = re.sub(r'[시책|계산|얼마|수수료|시상|조회|알려줘|해줘|\s|\?|\!|\.]', '', cleaned)
            
            # Case 4-A: 상품과 금액 없이 회사명만 입력한 경우 -> 둘 다 되묻기
            if premium is None and len(cleaned_tokens) == 0:
                remember_pending_ask(user_id, {"company": comp})
                return build_ask_product_and_amount_response(comp)
                
            # Case 4-B: 상품명은 있으나 금액이 없는 경우 -> 금액만 되묻기
            if premium is None:
                info = ALL_COMPANIES[comp]
                m_term = re.search(r'(\d+)\s*년\s*납?|전기납', utterance)
                term = m_term.group(0) if m_term else ""
                # 상품명 토큰에서 납기·금액 잔여물을 걷어내고 상품명만 남긴다
                prod_name = cleaned_tokens
                if term:
                    prod_name = prod_name.replace(term.replace(" ", ""), "")
                prod_name = re.sub(r'\d+\s*만?\s*원?', '', prod_name).strip()
                if not prod_name:
                    prod_name = info.get("default_prod", "주력")
                remember_pending_ask(user_id, {"company": comp, "product_name": prod_name, "term": term})
                return build_ask_amount_response(comp, prod_name, term)
                
            # Case 4-C: 금액이 명시된 정상 단건 계산
            calc_prem = premium
            info = ALL_COMPANIES[comp]
            
            # 손해보험: 92% 고정 및 주차별 시책 즉시 계산
            if info['category'] == "손해보험":
                m_week = re.search(r'([1-5])\s*주차?', utterance)
                requested_week = f"{m_week.group(1)}주차" if m_week else None

                incentive_type = "주력"
                prod_name = "주력보종"
                for p in ['퍼펙트', '간편', '굿앤굿', '주력', '종합', '자녀', '나에게맞춘', '참좋은', '훼밀리', '아이러브', '행복플러스']:
                    if p in utterance:
                        prod_name = p
                        break
                # v3.9.17: '일반'으로 계산해 달라는 힌트·질의는 일반 인보험 시책으로 계산
                if "일반" in utterance and "주력" not in utterance:
                    incentive_type = "일반"
                    prod_name = "일반 인보험"
                calc_res = calculate_nonlife(comp, prod_name, calc_prem, incentive_type=incentive_type, continuous_mode=continuous_mode, requested_week=requested_week)
                remember_last_calc(user_id, make_nonlife_calc_ctx(comp, prod_name, continuous_mode, requested_week, incentive_type, calc_prem))
                return build_kakao_response(calc_res)
                
            # 생명보험: 계층형 질의 유도 및 정밀 S환산 계산
            else:
                candidates = find_candidate_products(comp, utterance)
                
                # 유사 상품이 2개 이상 매칭된 경우 -> 챗봇이 상품 선택 질문 유도!
                if len(candidates) > 1:
                    m_term = re.search(r'(\d+)\s*년\s*납?|전기납', utterance)
                    t_str = m_term.group(0) if m_term else ""
                    return build_ask_similar_product_response(comp, candidates, calc_prem, term=t_str, continuous_mode=continuous_mode)

                # 단일 상품 매칭 또는 기본 상품
                prod_group = candidates[0] if candidates else None
                if not prod_group:
                    prod_name = info.get("default_prod", "보장성")
                    suggested_terms = get_suggested_terms_for_life(comp, prod_name)
                    return build_ask_term_response(comp, prod_name, calc_prem, suggested_terms, continuous_mode=continuous_mode)

                prod_name = clean_prod_short_name(prod_group['full_product'])

                # [순서: 상품 > 납기 > 형]
                gubun = match_gubun_in_text(prod_group, utterance)

                # 1단계: 납입기간(term) 확인 (납기가 없으면 납기 질문 유도!)
                #    v3.9.11: 고른 구분('종')에 실제로 있는 납기만 묻는다
                term, invalid_term = match_term_in_text(prod_group, utterance, gubun or "")
                if not term:
                    valid_terms = terms_for_gubun(prod_group, gubun or "") or (prod_group['terms'] if prod_group['terms'] else ["10년납", "15년납", "20년납"])
                    return build_ask_term_response(comp, prod_name, calc_prem, valid_terms, gubun=gubun or "", invalid_term=invalid_term, continuous_mode=continuous_mode)

                # 2단계: 구분('형'/'종') 확인 (납기가 결정된 후 구분이 여러 개 있는 경우 질문 유도!)
                if gubun is None and len(prod_group['gubuns']) > 1:
                    return build_ask_gubun_response(comp, prod_group, calc_prem, term=term, continuous_mode=continuous_mode)

                # 3단계: 법인계약 여부 확인 (한화 하나로 15년, 푸본 원픽 7년, IM 당당한 7년)
                if is_corp_incentive_target(comp, prod_name, term) and not contract_type:
                    return build_ask_contract_type_response(comp, prod_name, calc_prem, term, gubun=gubun or "", continuous_mode=continuous_mode)

                # 4단계: 모든 조건(상품, 구분/종, 납기, 법인여부) 확정 -> 0.1초 즉시 계산!
                item = match_master_item(prod_group, term, gubun or "")
                s_factor = item['s_factor']
                
                calc_product_name = f"{prod_name} ({gubun})" if gubun and gubun not in prod_name else prod_name
                calc_res = calculate_life(
                    company=comp,
                    product_name=calc_product_name,
                    premium=calc_prem,
                    s_factor=s_factor,
                    term=term,
                    incentive_type="전략",
                    continuous_mode=continuous_mode,
                    contract_type=contract_type or "개인",
                    gubun=gubun or ""
                )
                remember_last_calc(user_id, make_life_calc_ctx(comp, calc_product_name, s_factor, term, gubun or "", contract_type or "개인", continuous_mode, calc_prem))
                return build_kakao_response(calc_res)

        # 5. 회사명은 없지만 대표 상품명이 직접 들어온 경우 (전체 생보사 카탈로그 자동 검색)
        if premium is not None:
            double_aliases = [
                '더블암', '더블암보장', '더블암치료보장', '더블암치료', '더블암암치료보장', '더블암암치료',
                '더블업', '더블업암', '더블업보장', '더블업암치료', '더블업암치료보장', '디비더블암', 'db더블암'
            ]
            if any(k in utterance for k in double_aliases):
                for (s, _), p in LIFE_CATALOG.items():
                    if ('DB' in p['company'] or '디비' in p['company']) and '더블업' in p['full_product']:
                        comp = p['company']
                        prod_name = "더블암보장"
                        gubun = match_gubun_in_text(p, utterance)
                        term, invalid_term = match_term_in_text(p, utterance, gubun or "")
                        if not term:
                            valid_terms = terms_for_gubun(p, gubun or "") or (p['terms'] if p['terms'] else ["10년납", "15년납", "20년납"])
                            return build_ask_term_response(comp, prod_name, premium, valid_terms, gubun=gubun or "", invalid_term=invalid_term, continuous_mode=continuous_mode)
                        if gubun is None and len(p['gubuns']) > 1:
                            return build_ask_gubun_response(comp, p, premium, term=term, continuous_mode=continuous_mode)
                        item = match_master_item(p, term, gubun or "")
                        calc_res = calculate_life(comp, prod_name, premium, item['s_factor'], term, "전략", continuous_mode, contract_type=contract_type or "개인", gubun=gubun or "")
                        remember_last_calc(user_id, make_life_calc_ctx(comp, prod_name, item['s_factor'], term, gubun or "", contract_type or "개인", continuous_mode, premium))
                        return build_kakao_response(calc_res)
            all_candidates = []
            detected_g = extract_gubun_from_query(utterance)
            for (s, _), p in LIFE_CATALOG.items():
                p_norm = p['norm_name']
                m_term = re.search(r'(\d+)\s*년\s*납?|전기납', utterance)
                t_raw = m_term.group(0) if m_term else ""
                cleaned = re.sub(r'(\d+[\d,]*)\s*(?:만원|만|원)|계산|시책|얼마|수수료|알려줘|비교|안내|\b\d+\b', ' ', utterance)
                if t_raw: cleaned = cleaned.replace(t_raw, ' ')
                if detected_g: cleaned = cleaned.replace(detected_g, ' ')
                for g_token in ['1/2종', '1,2종', '1·2종', '1종', '2종', '3종']:
                    cleaned = cleaned.replace(g_token, ' ')
                q_norm = normalize_text(cleaned)
                if q_norm and (q_norm in p_norm or p_norm in q_norm or any(k == q_norm or (len(k)>=3 and k in q_norm) for k in p.get('search_keys', set()))):
                    all_candidates.append(p)

            if len(all_candidates) > 1:
                # 발화 선두가 특정 회사명이면 그 회사 후보만 남긴다
                # (예: 유사상품 버튼이 'KB 경영인 정기보험Ⅲ'·'농협 행복한NH경영인정기'처럼 회사명으로 시작할 때 목록 반복 방지)
                all_candidates = filter_candidates_by_leading_company(all_candidates, utterance)

            if len(all_candidates) > 1:
                scored = []
                for p in all_candidates:
                    score = 0
                    for token in ['더블암', '더블업', '암치료', '암', '치료', '종신', '건강']:
                        if token in utterance and token in p['full_product']:
                            score += 5
                    if ('더블암' in utterance or '암치료' in utterance) and ('DB' in p['company'] and '더블업' in p['full_product']):
                        score += 50  # DB 더블업 암치료보장 우선
                    scored.append((score, p))
                scored.sort(key=lambda x: x[0], reverse=True)
                if scored[0][0] >= scored[1][0] + 5:
                    all_candidates = [scored[0][1]]

            if len(all_candidates) == 1:
                p = all_candidates[0]
                comp = p['company']
                prod_name = clean_prod_short_name(p['full_product'])
                gubun = match_gubun_in_text(p, utterance)

                # 1단계: 납입기간(term) 확인
                term, invalid_term = match_term_in_text(p, utterance, gubun or "")
                if not term:
                    valid_terms = terms_for_gubun(p, gubun or "") or (p['terms'] if p['terms'] else ["10년납", "15년납", "20년납"])
                    return build_ask_term_response(comp, prod_name, premium, valid_terms, gubun=gubun or "", invalid_term=invalid_term, continuous_mode=continuous_mode)

                # 2단계: 구분('형'/'종') 확인
                if gubun is None and len(p['gubuns']) > 1:
                    return build_ask_gubun_response(comp, p, premium, term=term, continuous_mode=continuous_mode)
                if is_corp_incentive_target(comp, prod_name, term) and not contract_type:
                    return build_ask_contract_type_response(comp, prod_name, premium, term, gubun=gubun or "", continuous_mode=continuous_mode)
                item = match_master_item(p, term, gubun or "")
                calc_res = calculate_life(comp, prod_name, premium, item['s_factor'], term, "전략", continuous_mode, contract_type=contract_type or "개인", gubun=gubun or "")
                remember_last_calc(user_id, make_life_calc_ctx(comp, prod_name, item['s_factor'], term, gubun or "", contract_type or "개인", continuous_mode, premium))
                return build_kakao_response(calc_res)
            elif len(all_candidates) > 1:
                m_term = re.search(r'(\d+)\s*년\s*납?|전기납', utterance)
                t_str = m_term.group(0) if m_term else ""
                first_comp = all_candidates[0]['company']
                return build_ask_similar_product_response(first_comp, all_candidates, premium, term=t_str, continuous_mode=continuous_mode)
            elif any(k in utterance for k in ['퍼펙트', '간편', '굿앤굿', '주력']):
                m_week = re.search(r'([1-5])\s*주차?', utterance)
                requested_week = f"{m_week.group(1)}주차" if m_week else None
                calc_res = calculate_nonlife("현대해상", "주력보종", premium, "주력", continuous_mode, requested_week=requested_week)
                remember_last_calc(user_id, make_nonlife_calc_ctx("현대해상", "주력보종", continuous_mode, requested_week, "주력", premium))
                return build_kakao_response(calc_res)

        # 6. 해석 불가 질문 -> 사용자 지정 표준 폴백 메시지 반환
        return build_fallback_response()

    except Exception as e:
        return build_fallback_response()
