# 주간 바이럴 사례 레이더 — 2026-12-10

> window 30일 · Zero-config 소스(HN·Reddit·GitHub·Polymarket) · 게시판 Gemini 가이드 구현 · agent:daeguru

> 한국어 보강: 2026-12-14. 아래 사실은 수집된 제목·링크 기준이며, 해석과 제작 제안은 별도 표기한다. 점수는 이 레이더의 내부 지표로 시장 전체의 확정적 유행을 뜻하지 않는다.

## T1. «agents» 관련 급상승  (score 0.445)
- 한국어 요약: **사실:** AI 에이전트용 3D 모델링 엔진 공개와 항공권 예약 에이전트 제한, 에이전트의 이용자 대리성·모바일 데이터 수집에 관한 글이 함께 수집됐다. **해석:** 에이전트의 제작 역량이 커지는 동시에 권한·신뢰 경계가 콘텐츠 소재로 떠오른다.
- 3줄 실행 기획안:
  1. 항공권 예약 제한과 3D 제작 사례를 서로 다른 장면으로 대비하는 60초 쇼츠를 만든다.
  2. `agent_builder_public` 게시용 대본에 원문 링크와 사실/해석 자막을 분리한다.
  3. 완성 전 원문을 확인하고 제한 범위·제품 기능의 과장 여부를 검수한다.
- 48시간 게이트: **가능** — 공개 링크 기반 설명 콘텐츠는 기존 콘텐츠 파이프라인으로 대본·썸네일 초안까지 제작할 수 있다. 실제 예약·3D 엔진 통합은 이 범위에 포함하지 않는다.
- [GitHub] wrong-nebula/sculta — A 1.2 MB pure-Rust 3D modeling engine for AI agents, an independent  → https://github.com/wrong-nebula/sculta
- [HN] United Airlines bans AI agents from booking flights on behalf of travelers → https://news.ycombinator.com/item?id=50458900
- [HN] LLM agents work for their parent companies, not for you → https://news.ycombinator.com/item?id=50627340
- [HN] My AI agents found an unmapped Maya site? → https://news.ycombinator.com/item?id=50452455
- [HN] Restricting AI agents in mobile operating systems platforms from capturing data → https://news.ycombinator.com/item?id=50572348

## T2. «rust» 관련 급상승  (score 0.694)
- 한국어 요약: **사실:** GitHub에서 앱을 부분적으로 Rust로 다시 쓰되 원본과 대조하는 프로젝트와, 성능 병목 5%만 옮기자는 프로젝트가 수집됐다. **해석:** 전면 재작성보다 측정·부분 이식·동작 비교를 강조하는 실무 비교 소재가 된다.
- 3줄 실행 기획안:
  1. 두 저장소의 접근법을 `전체 재작성/부분 이식/검증` 비교 카드로 정리한다.
  2. 에이전트 스택에서 실제 병목이 있는지 프로파일링 후보만 식별한다.
  3. 성능 수치나 절감 효과는 측정 전까지 제시하지 않는다.
- 48시간 게이트: **가능(콘텐츠 한정)** — 비교 카드는 만들 수 있지만, 크루 자산의 성능 개선 프로토타입은 병목·기준 측정이 없어 이번 주 후보에서 제외한다.
- [GitHub] erkamyaman/rust-anything — Rewrite your app in Rust, piece by piece, checked against the o → https://github.com/erkamyaman/rust-anything
- [GitHub] EL4CTEO/fast-anything — Don't rewrite it in Rust. Rewrite the 5% that's slow: profile your → https://github.com/EL4CTEO/fast-anything

## T3. «windows» 관련 급상승  (score 0.656)
- 한국어 요약: **사실:** Xbox Series와 Windows D3D12 호환성을 다루는 저장소, Windows에서 macOS 앱 실행을 표방하는 저장소가 수집됐다. **해석:** 두 사례는 플랫폼 간 호환성이라는 공통점이 있지만 에이전트 크루의 현재 자산과는 거리가 있다.
- 3줄 실행 기획안:
  1. 두 프로젝트의 실제 지원 범위·라이선스를 원문에서 확인한다.
  2. 필요할 때만 플랫폼 호환성 관찰 메모를 작성한다.
  3. 검증되지 않은 실행 가능성은 콘텐츠에서 단정하지 않는다.
- 48시간 게이트: **불가** — Windows/Xbox/macOS 대상 실행·검증 환경이 현재 크루 자산에 없어 의미 있는 48시간 프로토타입을 보장할 수 없다.
- [GitHub] larpcity/larp — larp (CNF Build) - GPL-3.0-or-later Xbox Series to Windows D3D12 compatibi → https://github.com/larpcity/larp
- [GitHub] mxhm11cr/WSM — Run macOS applications on your Windows desktop, with a background runtime a → https://github.com/mxhm11cr/WSM

## T4. «agent» 관련 급상승  (score 0.217)
- 한국어 요약: **사실:** 에이전트 하네스 설계, 다량의 에이전트 변경을 위한 CI, 반증 가능한 가설로 코드를 최적화하는 스킬이 수집됐다. **해석:** `team-memory`와 에이전트 스택에 적용할 수 있는 핵심 주제는 에이전트 작업을 측정 가능한 가설·검증으로 닫는 방법이다.
- 3줄 실행 기획안:
  1. 세 출처의 주장과 현재 크루의 검증 흐름을 1쪽 비교표로 만든다.
  2. 기존 에이전트 스택의 작은 작업 하나에 `가설→측정→판정` 템플릿 초안을 적용한다.
  3. 자동 CI 개편은 별도 승인·실측 전까지 범위에서 제외한다.
- 48시간 게이트: **가능** — `team-memory`와 에이전트 스택의 기존 기록을 활용해 비교 콘텐츠·검증 템플릿 초안을 제작할 수 있다.
- [GitHub] microsoft/FreeHand — The bitter lesson, applied to agent harnesses: preset workflows help  → https://github.com/microsoft/FreeHand
- [GitHub] nexu-io/opengame — The Super Game Agent — ship your first $100K game with AI. Unity & Unre → https://github.com/nexu-io/opengame
- [HN] ClawDOS – An AI coding agent for DOS → https://news.ycombinator.com/item?id=50586292
- [HN] Launch HN: StarSling (YC P25) – Self-improving CI for agent-volume repos → https://news.ycombinator.com/item?id=50536468
- [HN] Show HN: An agent skill that optimizes code with falsifiable hypotheses → https://news.ycombinator.com/item?id=50611593

## T5. «linux» 관련 급상승  (score 0.407)
- 한국어 요약: **사실:** Linux 커널의 WebAssembly 실행, UEFI 기반 AI OS 표방, Linux 안의 XNU 모듈 등 실험적 시스템 프로젝트가 수집됐다. **해석:** 시스템 경계 실험이라는 공통 소재는 있으나 성숙도와 실사용성은 제목만으로 확인되지 않는다.
- 3줄 실행 기획안:
  1. 각 저장소의 실행 조건과 재현 증거를 원문에서 확인한다.
  2. 검증된 범위만 시스템 실험 사례 카드로 정리한다.
  3. 기존 에이전트 스택의 운영 환경 변경은 제안하지 않는다.
- 48시간 게이트: **불가** — 커널·UEFI·XNU 검증은 크루의 현행 콘텐츠·에이전트 파이프라인 밖이며 재현 환경이 필요하다.
- [GitHub] pithings/unkernel — A real Linux kernel, compiled to WebAssembly. It boots to a shell in l → https://github.com/pithings/unkernel
- [GitHub] alesha-pro/llm.asm — Beyond Linux, CUDA, and the OS: bare-metal UEFI Ring-0 self-evolving  → https://github.com/alesha-pro/llm.asm
- [GitHub] AFK-surf/xnulinux — XNU as a loadable kernel module inside Linux (macOS personality for ar → https://github.com/AFK-surf/xnulinux

## T6. «llms» 관련 급상승  (score 0.192)
- 한국어 요약: **사실:** 오래된 소형 기기에서의 LLM 구동, 실행 파일의 바이트 단위 수정, 저가 MP3 플레이어의 Rockbox 이식, 위치 임베딩 설명과 편향 평가 글이 수집됐다. **해석:** 단일 흐름이라기보다 제약 환경 실험과 모델 이해·평가가 섞인 묶음이다.
- 3줄 실행 기획안:
  1. 소형 기기 실험과 모델 평가 글을 별도 소주제로 분리한다.
  2. 기기 사양·재현성 확인 전에는 성능·이식 성공을 단정하지 않는다.
  3. 크루 자산 연결점이 확인될 때만 콘텐츠로 확장한다.
- 48시간 게이트: **불가** — 주제가 분산되어 있고 해당 하드웨어·평가 데이터가 없어 48시간 안에 크루 기반 검증 산출물을 만들기 어렵다.
- [HN] I'm making LLMs work on small and old devices → https://news.ycombinator.com/item?id=50468888
- [HN] LLMs can read and write executables byte by byte from a hex dump → https://news.ycombinator.com/item?id=50546587
- [HN] Porting Rockbox to an undocumented $9 Aliexpress 'YP3' MP3 Player with LLMs → https://news.ycombinator.com/item?id=50624446
- [HN] Understanding Positional Embeddings in Modern LLMs → https://news.ycombinator.com/item?id=50506376
- [HN] Harsher on Male? Evaluating LLMs on Gender-Asymmetric Moral Framing in Conflicts → https://news.ycombinator.com/item?id=50597743

## T7. «show» 관련 급상승  (score 0.181)
- 한국어 요약: **사실:** 무선 기기 배터리 모니터, LLM의 하위 에이전트가 되는 게임, 3D 마을 탐험·브라우저 설계·기업 데이터 학습 데모가 수집됐다. **해석:** `Show HN`이라는 형식으로 묶였을 뿐 단일 기술 추세로 해석하기는 어렵다.
- 3줄 실행 기획안:
  1. 하위 에이전트 게임만 에이전트 콘텐츠 후보로 별도 관찰한다.
  2. 나머지는 크루 자산과 연결되는 사용 사례가 생길 때 재평가한다.
  3. 시연을 인용할 때 실제 접근·동작 여부를 확인한다.
- 48시간 게이트: **불가** — 묶음 주제가 이질적이며 기존 파이프라인에서 즉시 검증 가능한 공통 프로토타입이 없다.
- [GitHub] krisgfx9/Wireless-Device-Battery-Monitor — Show the battery level of wireless mice, headse → https://github.com/krisgfx9/Wireless-Device-Battery-Monitor
- [HN] Show HN: I built a game where you are an LLM's subagent → https://news.ycombinator.com/item?id=50599762
- [HN] Show HN: Drive around my village in 3D → https://news.ycombinator.com/item?id=50574412
- [HN] Show HN: Aircad – Professional drafting and 3D modeling in the browser → https://news.ycombinator.com/item?id=50441350
- [HN] Show HN: Kapso – Iterative learning from enterprise data → https://news.ycombinator.com/item?id=50471281

## 이번 주 실행 후보 — 48시간 내 초안 제작 범위

### 1. T1 · 에이전트의 능력과 권한 경계 — 콘텐츠형
- 선정 이유: 에이전트 스택의 실무 맥락과 `agent_builder_public` 콘텐츠 자산을 바로 활용할 수 있다. 항공사 정책의 세부 범위는 원문 확인 전 단정하지 않는다.
- 60초 쇼츠 대본 초안
  - **훅(0–8초):** “AI 에이전트가 3D 모델은 만들 수 있는데, 내 항공권도 대신 예약해도 될까요?”
  - **본론(8–48초):** “이번 레이더에는 에이전트용 3D 모델링 엔진 공개와, AI 에이전트의 항공권 예약을 제한한다는 보도가 함께 잡혔습니다. 기술이 할 수 있는 일과 서비스가 허용하는 일은 다릅니다. 권한, 데이터 접근, 최종 책임을 따로 확인해야 합니다.” 화면에는 각 주장 옆에 [3D 엔진](https://github.com/wrong-nebula/sculta)·[예약 제한 논의](https://news.ycombinator.com/item?id=50458900) 출처를 표시한다.
  - **CTA(48–60초):** “여러분은 에이전트에게 어디까지 맡기시겠습니까? 기능·권한·책임을 나눠 댓글로 알려주세요.”
- 썸네일 프롬프트: `세로 9:16 쇼츠 표지, 왼쪽 AI 에이전트가 와이어프레임 3D 물체를 제작, 오른쪽 항공권 아이콘 앞에 잠긴 자물쇠, 가운데 명확한 경계선, 차분한 SF 인포그래픽, 높은 대비, 텍스트 없는 이미지, 인물·브랜드 로고 없음` (한글 제목은 후조판: “AI가 할 수 있다 ≠ 허용된다”).

### 2. T4 · 에이전트 작업의 검증 가능한 가설 — 콘텐츠형
- 선정 이유: `team-memory` 기록과 에이전트 스택의 작업·평가 흐름으로 실무 설명을 만들 수 있다. 저장소 기능의 직접 검증은 후속 단계다.
- 60초 쇼츠 대본 초안
  - **훅(0–8초):** “에이전트가 코드를 고쳤다면, ‘좋아졌다’는 걸 어떻게 증명할까요?”
  - **본론(8–48초):** “이번 레이더에는 에이전트 하네스, 대량 변경용 CI, 반증 가능한 가설로 최적화하는 스킬이 함께 등장했습니다. 우리 작업에 옮길 핵심은 단순합니다. 변경 전 가설을 쓰고, 같은 기준으로 측정하고, 실패하면 되돌릴 수 있게 기록하는 겁니다.” 화면에는 [FreeHand](https://github.com/microsoft/FreeHand)·[CI 논의](https://news.ycombinator.com/item?id=50536468)·[가설형 스킬 논의](https://news.ycombinator.com/item?id=50611593) 링크를 표시한다.
  - **CTA(48–60초):** “다음 에이전트 작업에는 ‘가설·측정·판정’ 세 칸부터 써보세요. 어떤 기준을 넣을지 댓글로 제안해 주세요.”
- 썸네일 프롬프트: `세로 9:16 쇼츠 표지, 에이전트 아이콘이 코드 변경 전후를 비교하는 장면, 중앙에 검증 체크리스트 세 칸과 작은 측정 그래프, 선명한 파랑·주황 대비, 실무형 인포그래픽, 텍스트 없는 이미지, 브랜드 로고 없음` (한글 제목은 후조판: “에이전트 성과, 어떻게 증명?”).

> 두 후보는 **대본·썸네일 기획 초안**이다. 영상·이미지 제작, 원문 세부 검증, 공개 게시, 태스크·이슈 생성은 아직 수행하지 않았다.
