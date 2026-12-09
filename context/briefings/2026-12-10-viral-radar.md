# 주간 바이럴 사례 레이더 — 2026-12-10

> window 30일 · Zero-config 소스(HN·Reddit·GitHub·Polymarket) · 게시판 Gemini 가이드 구현 · agent:daeguru

## T1. «agents» 관련 급상승  (score 0.458)
- 한국어 요약: **사실** — HN에는 유나이티드항공의 AI 에이전트 대리 예약 금지 보도와 에이전트의 데이터 접근·소속 회사 이해관계에 관한 글이 함께 올라왔고, GitHub에는 에이전트용 3D 엔진 Sculta가 등장했다. **해석** — 이 묶음은 하나의 사건이 아니라 에이전트의 능력 확대와 사용 권한·통제 문제를 대비시키는 콘텐츠 소재다.
- 3줄 실행 기획안: ①예약 금지 보도를 훅으로 60초 쇼츠 대본 작성 ②출처별 주장과 크루의 승인 게이트 해석을 분리 ③검증 전 단정 표현을 줄인 썸네일 시안 준비
- [GitHub] wrong-nebula/sculta — A 1.2 MB pure-Rust 3D modeling engine for AI agents, an independent  → https://github.com/wrong-nebula/sculta
- [HN] United Airlines bans AI agents from booking flights on behalf of travelers → https://news.ycombinator.com/item?id=50458900
- [HN] LLM agents work for their parent companies, not for you → https://news.ycombinator.com/item?id=50627340
- [HN] My AI agents found an unmapped Maya site? → https://news.ycombinator.com/item?id=50452455
- [HN] Restricting AI agents in mobile operating systems platforms from capturing data → https://news.ycombinator.com/item?id=50572348

## T2. «rust» 관련 급상승  (score 0.721)
- 한국어 요약: **사실** — rust-anything 저장소는 원본과 대조하며 앱을 단계적으로 Rust로 재작성하는 방식을, fast-anything은 프로파일링으로 찾은 느린 일부 함수만 포팅하는 방식을 소개한다. **해석** — 두 프로젝트의 대비는 크루 스크립트에도 전면 재작성보다 병목 측정이 먼저인지 점검할 계기다.
- 3줄 실행 기획안: ①만화·뉴스 파이프라인의 실행 시간 측정 지점 선정 ②핫스팟이 확인되면 작은 함수 하나만 개선안 비교 ③전면 Rust 전환은 근거가 생길 때까지 보류
- [GitHub] erkamyaman/rust-anything — Rewrite your app in Rust, piece by piece, checked against the o → https://github.com/erkamyaman/rust-anything
- [GitHub] EL4CTEO/fast-anything — Don't rewrite it in Rust. Rewrite the 5% that's slow: profile your → https://github.com/EL4CTEO/fast-anything

## T3. «agent» 관련 급상승  (score 0.249)
- 한국어 요약: **사실** — Microsoft의 FreeHand는 단일 bash 도구와 모델 자체의 컨텍스트 관리를 내세우는 에이전트 하네스이며, Linger는 PC 로컬 실행 개인 에이전트를 지향한다. **해석** — 같은 ‘agent’ 키워드로 묶였지만 지향점은 달라, 이번에는 크루의 에이전트 스택과 비교 가능한 FreeHand를 별도 평가 대상으로 고른다.
- 3줄 실행 기획안: ①FreeHand의 도구·컨텍스트·비용 계측 구조 문서화 ②격리 환경에서 동일한 소형 작업을 기존 스택과 비교 ③성과와 권한 위험을 함께 기록해 도입 여부 판단
- [GitHub] microsoft/FreeHand — An agent harness that leaves the decisions to the model: one bash too → https://github.com/microsoft/FreeHand
- [GitHub] simplexai-labs/linger — Linger is An Open-Source Personal Agent That Runs Fully on Your PC → https://github.com/simplexai-labs/linger
- [GitHub] nexu-io/opengame — The Super Game Agent — ship your first $100K game with AI. Unity & Unre → https://github.com/nexu-io/opengame
- [HN] ClawDOS – An AI coding agent for DOS → https://news.ycombinator.com/item?id=50586292
- [HN] Launch HN: StarSling (YC P25) – Self-improving CI for agent-volume repos → https://news.ycombinator.com/item?id=50536468

## T4. «windows» 관련 급상승  (score 0.649)
- 한국어 요약: **사실** — GitHub의 larp는 Xbox Series와 Windows D3D12 호환 계층을, WSM은 Windows 데스크톱에서 macOS 앱 실행을 표방한다. **해석** — 두 프로젝트는 호환성 실험이라는 공통점은 있지만 크루의 현행 Termux·웹 자산과 연결이 약하다.
- 3줄 실행 기획안: ①호환성 실험 사례로만 출처 보관 ②크루 파이프라인 의존성이 생기면 재검토 ③이번 주 실행 후보에서 제외
- [GitHub] larpcity/larp — larp (CNF Build) - GPL-3.0-or-later Xbox Series to Windows D3D12 compatibi → https://github.com/larpcity/larp
- [GitHub] mxhm11cr/WSM — Run macOS applications on your Windows desktop, with a background runtime a → https://github.com/mxhm11cr/WSM

## T5. «llms» 관련 급상승  (score 0.198)
- 한국어 요약: **사실** — HN에는 구형 기기에서 LLM 구동, hex dump로 실행파일 조작, 저가 MP3 플레이어의 Rockbox 포팅, 위치 임베딩과 평가 연구가 함께 등장했다. **해석** — ‘LLMs’라는 넓은 단어 외의 단일 흐름은 약하지만, 저사양 기기 활용은 Termux 운영과 접점이 있다.
- 3줄 실행 기획안: ①저사양 구동 사례의 요구사양 확인 ②Termux 적용 가능성을 별도 메모로 보관 ③실측 없이 성능 개선 주장 금지
- [HN] I'm making LLMs work on small and old devices → https://news.ycombinator.com/item?id=50468888
- [HN] LLMs can read and write executables byte by byte from a hex dump → https://news.ycombinator.com/item?id=50546587
- [HN] Porting Rockbox to an undocumented $9 Aliexpress 'YP3' MP3 Player with LLMs → https://news.ycombinator.com/item?id=50624446
- [HN] Understanding Positional Embeddings in Modern LLMs → https://news.ycombinator.com/item?id=50506376
- [HN] Harsher on Male? Evaluating LLMs on Gender-Asymmetric Moral Framing in Conflicts → https://news.ycombinator.com/item?id=50597743

## T6. «show» 관련 급상승  (score 0.187)
- 한국어 요약: **사실** — Show HN 묶음에는 사용자가 LLM의 서브에이전트가 되는 게임, 브라우저 3D 모델링 앱, 기업 데이터 학습 도구 등이 포함된다. **해석** — 기능상 하나의 트렌드라기보다 전시 형식이 같은 사례들이며, 서브에이전트 게임만 크루의 에이전트 설명 콘텐츠와 맞닿는다.
- 3줄 실행 기획안: ①서브에이전트 게임을 만화 비유로 보관 ②원작 게임의 표현·화면은 복제하지 않기 ③이번 주 우선 후보에서는 제외
- [GitHub] krisgfx9/Wireless-Device-Battery-Monitor — Show the battery level of wireless mice, headse → https://github.com/krisgfx9/Wireless-Device-Battery-Monitor
- [HN] Show HN: I built a game where you are an LLM's subagent → https://news.ycombinator.com/item?id=50599762
- [HN] Show HN: Drive around my village in 3D → https://news.ycombinator.com/item?id=50574412
- [HN] Show HN: Aircad – Professional drafting and 3D modeling in the browser → https://news.ycombinator.com/item?id=50441350
- [HN] Show HN: Kapso – Iterative learning from enterprise data → https://news.ycombinator.com/item?id=50471281

## T7. «linux» 관련 급상승  (score 0.439)
- 한국어 요약: **사실** — unkernel은 WebAssembly로 컴파일한 Linux 커널을, llm.asm은 UEFI 링0 기반 AI OS를 표방한다. **해석** — 커널 수준 실험은 기술 설명 콘텐츠 소재이지만 48시간 안에 크루 운영 자산으로 검증하기에는 범위가 크다.
- 3줄 실행 기획안: ①두 저장소의 주장과 재현 증거를 구분해 보관 ②실제 운영 환경에는 연결하지 않기 ③추후 샌드박스 콘텐츠 소재로만 재검토
- [GitHub] pithings/unkernel — A real Linux kernel, compiled to WebAssembly. It boots to a shell in l → https://github.com/pithings/unkernel
- [GitHub] alesha-pro/llm.asm — Beyond Linux, CUDA, and the OS: bare-metal UEFI Ring-0 self-evolving  → https://github.com/alesha-pro/llm.asm

---

## 선정·제외 메모

- 선정: T1은 HN 예약 금지 보도가 시청자에게 바로 이해되는 훅이고 삼체 만화 파이프라인으로 표현 가능하다. T3은 FreeHand 원저장소의 하네스 설명을 크루 에이전트 스택과 비교할 수 있다.
- 제외: T2는 프로파일링 아이디어가 유용하나 현재 병목 실측이 없다. T4·T7은 현행 자산과 직접 연결이 약하고, T5·T6은 키워드 묶음의 주제 응집도가 낮다.
- 근거 범위: 이 레이더의 점수·순위는 수집기의 30일 키워드 묶음과 소스별 정규화 값이다. 전주 대비 증가율이나 전체 시장의 바이럴 규모를 뜻하지 않는다. 사실 문장은 위 출처 제목·원저장소 설명 수준으로 제한했다.

## 실행 가능성 게이트 (①) — 크루 자산으로 48시간 내 제작 기준

| 토픽 | 판정 | 이유 |
|---|---|---|
| T1 «agents» | 가능 | agent_builder_public·삼체 만화 파이프라인으로 예약·통제 대비 콘텐츠 초안 제작 가능 |
| T2 «rust» | 가능 | 에이전트 스택의 기존 스크립트 한 곳을 계측하는 작은 프로토타입은 가능하나 병목 실측 전에는 우선순위 낮음 |
| T3 «agent» | 가능 | FreeHand 문서 검토와 격리된 동일 작업 비교가 48시간 범위에 들어감 |
| T4 «windows» | 불가 | Xbox·Windows·macOS 호환 계층은 현재 크루 자산과 연결이 약함 |
| T5 «llms» | 가능 | 저사양 LLM 사례를 Termux 환경 설명 콘텐츠로 제작 가능하나 사례 간 응집도 낮음 |
| T6 «show» | 가능 | 서브에이전트 비유를 만화로 풀 수 있으나 T1보다 직접성이 낮음 |
| T7 «linux» | 가능 | 커널 재현은 어렵지만 WebAssembly 커널 설명 콘텐츠 초안은 가능; 운영 프로토타입은 불가 |

**이번 주 실행 후보: T1(콘텐츠형), T3(개발형).** 가능 판정은 제작 범위에 한정하며 실제 성능·효과를 입증한 뜻이 아니다.

## 실행 후보 (②) — 1-Click 아티팩트 초안

### 후보 1 · T1: 60초 쇼츠 대본 — 「AI 비서가 항공권을 못 산다고?」

- **훅 0–8초:** “AI 비서에게 항공권 예약을 맡겼는데, 항공사가 ‘안 됩니다’라고 한다면?” 화면에는 로봇의 예약 버튼 위로 정지 표시.
- **본론 8–48초:** “HN에 공유된 보도에 따르면 유나이티드항공은 AI 에이전트의 대리 예약을 금지했습니다. 다른 글은 에이전트가 누구의 이해관계를 따르는지 묻고, 모바일 OS에서의 데이터 수집 제한도 논의합니다. 한편 에이전트용 3D 엔진도 나왔죠. 능력의 확대와 사용 권한 문제는 동시에 커지고 있습니다.” (마지막 문장은 해석으로 화면에 표시.)
- **CTA 48–60초:** “AI에게 일을 맡길 때 어떤 단계는 사람이 승인해야 할까요? 댓글로 한 가지를 골라 주세요. 다음 편에서 크루의 승인 게이트를 사례로 보여드립니다.”
- **썸네일 프롬프트:** 세로형 9:16 SF 만화 컷. 공항 예약 창구 앞 작은 로봇 비서가 예약 요청서를 들고 있고, 직원은 승인·거절 두 버튼을 가리킨다. 표정과 행동으로 갈등을 전달. 이미지 생성 시 글자·로고 없이 제작하고, 후조판으로 한국어 문구 ‘AI 예약 금지?’ 추가. 기존 삼체 캐릭터 시트를 참조해 일관성 유지.
- **근거:** [예약 금지 보도 공유](https://news.ycombinator.com/item?id=50458900), [에이전트 이해관계 논의](https://news.ycombinator.com/item?id=50627340), [모바일 데이터 접근 논의](https://news.ycombinator.com/item?id=50572348).

### 후보 2 · T3: FreeHand 경량 하네스 비교 평가 (개발형, tasks/AB-N 초안)

**GOAL.md 초안**

~~~markdown
# GOAL — FreeHand 경량 하네스 비교 평가

## 목표
FreeHand의 단일 bash 도구·자체 컨텍스트 관리 설계를 크루 에이전트 스택과 비교해 제한적 도입 가치와 권한 위험을 판단한다.

## 성공 기준
- [ ] 공식 문서의 지원 환경·설치 방법·보안 모델을 출처와 함께 정리
- [ ] 격리된 테스트 환경에서 동일한 무해한 소형 작업 1건을 FreeHand와 현행 스택으로 각각 실행
- [ ] 완료 여부·소요 시간·비용 계측 가능 여부·권한 범위를 같은 표로 비교
- [ ] 도입·보류 중 하나를 근거 3개와 함께 결정해 team-memory에 기록

## 범위
포함: 문서 조사, 격리 환경 데모, 비교 기록. 제외: 실사용 권한 연결, 운영 환경 대체, 비밀정보 입력.

## 관련 자료
- 레이더: context/radar/2026-12-10-weekly-radar.json T3
- 원저장소: https://github.com/microsoft/FreeHand
- 이슈: 착수 지시 후 AB-N 번호와 함께 생성
~~~

**PLAN.md 초안**

~~~markdown
# PLAN — FreeHand 경량 하네스 비교 평가

## 단계
1. 공식 README·보안 모델을 읽고 Linux 지원·인증·비용 조건을 기록한다.
2. 별도 컨테이너 또는 VM에 무해한 샘플 파일만 넣고 FreeHand를 실행한다. 격리 환경을 마련할 수 없으면 실행하지 않고 문서 평가로 종료한다.
3. 같은 입력·종료 조건으로 현행 스택을 실행하고 완료 여부, 시간, 비용, 권한 범위를 비교한다.
4. 결과를 team-memory에 남기고 도입·보류를 판정한다.

## 검증·리스크
- FreeHand 원저장소는 Alpha이며 샌드박스와 실행 전 확인이 없다고 명시한다. 실사용 파일·자격증명·네트워크 권한을 주지 않는다.
- 모델·환경 차이로 단일 작업 결과는 일반 성능 우위를 증명하지 않는다.
- 48시간 안에 격리 환경이나 인증 조건을 갖추지 못하면 미실행 사유를 기록한다.

## 착수 게이트
회장님 지시(③ 트리거)를 받으면 tasks/AB-N 폴더와 이슈를 생성한다. 이 초안 자체는 실행·도입 승인이 아니다.
~~~
