# 주간 바이럴 사례 레이더 — 2026-12-17

> window 30일 · Zero-config 소스(HN·Reddit·GitHub·Polymarket) · 게시판 Gemini 가이드 구현 · agent:daeguru

> 한국어 보강: 2026-12-17. 아래 **사실**은 수집된 제목·링크 기준이며 원문 성능·정책·연구 결과를 독립 검증한 것은 아니다. **해석**과 제작안은 별도 표기한다. 이 레이더는 제목의 공통 단어로 묶은 내부 점수이지 실제 성장률이나 시장 전체의 유행 순위가 아니다. 이번 실행에서 HN 40건·GitHub 15건만 수집됐고 Reddit·Polymarket은 실패해 근거에 포함되지 않았다.

## T1. «agents» 관련 급상승  (score 0.215)
- 한국어 요약: **사실:** 에이전트용 3D 제작 도구와 에이전트의 이용자 대리성·모바일 데이터 수집 제한·코드 리뷰 병목·MCP 권한에 관한 제목이 함께 수집됐다. **해석:** 능력의 확대와 실제 권한·검토 책임 사이의 간극을 설명할 수 있으나, 제목만으로 각 사례의 세부 결론을 단정할 수 없다.
- 3줄 실행 기획안:
  1. `기능/권한/검토` 세 장면으로 에이전트 경계 설명 쇼츠 대본을 만든다.
  2. `agent_builder_public` 게시 후보에 원문 링크와 사실·해석 자막을 구분한다.
  3. 공개 전 원문에서 제품 기능·정책 범위를 확인하고 과장 문장을 지운다.
- 48시간 게이트: **가능(콘텐츠)** — 기존 공개 콘텐츠·만화 파이프라인으로 설명 대본과 표지 초안을 만들 수 있다. 실제 3D 엔진 통합·정책 준수 판정은 범위 밖이다.
- [GitHub] wrong-nebula/sculta — A 1.2 MB pure-Rust 3D modeling engine for AI agents, an independent  → https://github.com/wrong-nebula/sculta
- [HN] LLM agents work for their parent companies, not for you → https://news.ycombinator.com/item?id=50627340
- [HN] Restricting AI agents in mobile operating systems platforms from capturing data → https://news.ycombinator.com/item?id=50572348
- [HN] Harvard researchers find AI coding agents shifted the bottleneck to code review → https://news.ycombinator.com/item?id=50538303
- [HN] Google Will Make AI Agents Use Its MCP Servers. The Gmail One Can't Send Email → https://news.ycombinator.com/item?id=50653477

## T2. «open» 관련 급상승  (score 0.609)
- 한국어 요약: **사실:** 오픈 LLM 규제 우려를 제기하는 HN 글과 음성 자동화·iOS 체험·데이터 브로커 옵트아웃을 표방하는 오픈소스 저장소가 수집됐다. **해석:** `open`이라는 단어만 공유하는 이질적 묶음이므로 규제 추세나 단일 제품 흐름으로 해석하면 안 된다.
- 3줄 실행 기획안:
  1. 규제 주장과 세 저장소를 서로 다른 소주제로 분리한다.
  2. 법안·제품 기능은 각각 1차 자료를 확인한 뒤에만 설명한다.
  3. 크루 자산과 직접 맞닿는 사용 사례가 확인되면 별도 콘텐츠로 재평가한다.
- 48시간 게이트: **불가(묶음 기준)** — 규제·음성 조작·iOS·개인정보 처리가 섞여 있어 하나의 검증 가능한 크루 콘텐츠·프로토타입으로 묶기 어렵다.
- [HN] Dario Amodei wants to destroy open LLMs through the TRACE Act? → https://news.ycombinator.com/item?id=50852005
- [GitHub] walidboulanouar/freefall — The #1 open-source alternative to OpenAI Skydive. Talk, it clic → https://github.com/walidboulanouar/freefall
- [GitHub] tiann/iDroid — Open an app. You're in iOS. → https://github.com/tiann/iDroid
- [GitHub] gary23w/f-ck_data_brokers — f*ck_data_brokers.py is a free, open-source Python script that → https://github.com/gary23w/f-ck_data_brokers

## T3. «rust» 관련 급상승  (score 0.35)
- 한국어 요약: **사실:** Rust로 다시 만든 편집기를 표방하는 저장소와 NVIDIA GPU용 Linux 커널 드라이버를 표방하는 저장소가 수집됐다. **해석:** 공통점은 구현 언어뿐이며 에이전트 크루에 적용할 동일한 성능·안정성 가설은 아직 없다.
- 3줄 실행 기획안:
  1. 두 저장소의 지원 환경과 재현 절차를 각각 원문에서 확인한다.
  2. 크루 스택에 실제 병목이 있으면 별도 기준 측정을 먼저 한다.
  3. 측정 없이 Rust 이식의 효과를 주장하지 않는다.
- 48시간 게이트: **불가** — 편집기·커널 드라이버를 검증할 대상 환경과 크루 자산의 연결점이 없어 의미 있는 프로토타입을 만들기 어렵다.
- [GitHub] rokartur/rscode — Visual Studio Code, rebuilt in Rust → https://github.com/rokartur/rscode
- [GitHub] nvdriver/nvdriver — Clean-room Rust Linux kernel driver for NVIDIA GPUs (Maxwell through B → https://github.com/nvdriver/nvdriver

## T4. «llms» 관련 급상승  (score 0.129)
- 한국어 요약: **사실:** LLM의 실행 파일 바이트 수정, 저가 MP3 플레이어의 Rockbox 이식, LLM 기반 무손실 압축을 다룬 HN 글이 수집됐다. **해석:** 제약 환경에서 모델을 도구로 쓰는 실험이라는 느슨한 공통점은 있으나 성공·성능 수치는 제목만으로 확인되지 않는다.
- 3줄 실행 기획안:
  1. 세 사례의 원문과 재현 가능한 결과를 개별 확인한다.
  2. 하드웨어 실험과 압축 성능 주장을 분리해 비교한다.
  3. 재현 증거가 나오기 전에는 크루 스택 적용을 제안하지 않는다.
- 48시간 게이트: **불가** — 대상 기기·검증 데이터가 없고 묶음도 분산돼 있어 크루 자산으로 검증 가능한 초안을 만들기 어렵다.
- [HN] LLMs can read and write executables byte by byte from a hex dump → https://news.ycombinator.com/item?id=50546587
- [HN] Porting Rockbox to an undocumented $9 Aliexpress 'YP3' MP3 Player with LLMs → https://news.ycombinator.com/item?id=50624446
- [HN] Way faster lossless compression with LLMs → https://news.ycombinator.com/item?id=50913660

## T5. «windows» 관련 급상승  (score 0.323)
- 한국어 요약: **사실:** Xbox/Windows D3D12 호환, 경량 원격 데스크톱, Windows에서 macOS 앱 실행을 표방하는 저장소가 수집됐다. **해석:** 플랫폼 간 실행이라는 공통 소재는 있지만 각 저장소의 실제 지원 범위는 확인되지 않았다.
- 3줄 실행 기획안:
  1. 각 프로젝트의 지원 플랫폼·라이선스·시연 근거를 확인한다.
  2. 크루의 현행 환경에 필요한 기능인지 구분한다.
  3. 재현 전 호환성·성능 주장을 콘텐츠에 쓰지 않는다.
- 48시간 게이트: **불가** — Windows/Xbox/macOS 검증 환경이 현재 크루 콘텐츠·에이전트 스택에 없어 재현 가능한 프로토타입이 어렵다.
- [GitHub] skuza-oss/vodka — VODKA — high-performance Windows D3D12 Xbox Series compatibility layer a → https://github.com/skuza-oss/vodka
- [GitHub] LewisOrton/tailremote — The fastest remote desktop. 0.5 MB native host (macOS · Windows ·  → https://github.com/LewisOrton/tailremote
- [GitHub] mxhm11cr/WSM — Run Mac apps on Windows in their own windows, with Xcode, iOS Simulator and → https://github.com/mxhm11cr/WSM

## T6. «code» 관련 급상승  (score 0.131)
- 한국어 요약: **사실:** 초기 가중치를 코드로 작성한 LLM이라는 HN 글과 반증 가능한 가설로 코드를 최적화한다는 에이전트 스킬 글이 수집됐다. **해석:** `code`라는 단어 외의 공통 주제는 약하며, 후자는 크루의 검증 흐름과 별도로 연결해 볼 수 있다.
- 3줄 실행 기획안:
  1. 가설형 최적화 사례의 검증 방법만 원문에서 확인한다.
  2. `team-memory` 작업 기록의 가설·측정·판정 형식과 비교한다.
  3. 성능 개선 수치는 실측 전까지 제시하지 않는다.
- 48시간 게이트: **가능(분리 콘텐츠)** — 가설형 검증을 설명하는 짧은 카드 초안은 만들 수 있으나, 묶음 전체를 한 주제로 제작하지는 않는다.
- [HN] I built an LLM where Gemini 4 wrote the initial weights as code → https://news.ycombinator.com/item?id=50699217
- [HN] Show HN: An agent skill that optimizes code with falsifiable hypotheses → https://news.ycombinator.com/item?id=50611593

## T7. «agent» 관련 급상승  (score 0.209)
- 한국어 요약: **사실:** 에이전트 하네스 설계와 대량 변경용 CI, DOS용 코딩 에이전트, HDCP 해독을 주장하는 HN 글이 수집됐다. **해석:** 실무적으로 이어지는 부분은 하네스·CI의 검증 방식이며 HDCP 주장은 별개로 취급해야 한다.
- 3줄 실행 기획안:
  1. FreeHand·StarSling의 원문에서 검증 흐름과 제한을 확인한다.
  2. `team-memory`의 한 작업에 `가설→측정→판정` 템플릿 초안을 대입한다.
  3. 자동 CI 변경이나 제3자 보안 주장 재현은 이번 초안 범위에서 뺀다.
- 48시간 게이트: **가능(콘텐츠)** — 기존 에이전트 스택·기록을 활용해 검증 흐름 설명 대본과 표지 초안을 만들 수 있다.
- [GitHub] microsoft/FreeHand — The bitter lesson, applied to agent harnesses: preset workflows help  → https://github.com/microsoft/FreeHand
- [HN] AI agent cracks HDMI's HDCP 2.x encryption with keys from 303 monitors → https://news.ycombinator.com/item?id=50869724
- [HN] ClawDOS – An AI coding agent for DOS → https://news.ycombinator.com/item?id=50586292
- [HN] Launch HN: StarSling (YC P25) – Self-improving CI for agent-volume repos → https://news.ycombinator.com/item?id=50536468

## T8. «anything» 관련 급상승  (score 0.263)
- 한국어 요약: **사실:** 게임을 통한 학습을 표방하는 저장소와 느린 명령의 병목을 찾아 고친다는 저장소가 함께 수집됐다. **해석:** `anything`이라는 단어만 공유하므로 하나의 기술 추세로 보기 어렵지만 성능 프로파일링 사례는 별도 검토할 만하다.
- 3줄 실행 기획안:
  1. 게임 학습과 성능 도구를 별도 관찰 항목으로 나눈다.
  2. 크루 명령 중 실제로 느린 작업이 있는지 측정 가능성을 확인한다.
  3. 병목 데이터가 없으면 성능 개선 주장을 보류한다.
- 48시간 게이트: **불가(묶음 기준)** — 공통 프로토타입이 없고 크루 스택의 구체적 병목 측정도 준비되지 않았다.
- [GitHub] HKUDS/Game-Anything — Game-Anything: Play Games. Learn Anything → https://github.com/HKUDS/Game-Anything
- [GitHub] EL4CTEO/fast-anything — Fix the 5% that's slow. Give it the command that feels slow: it pr → https://github.com/EL4CTEO/fast-anything

## T9. «show» 관련 급상승  (score 0.094)
- 한국어 요약: **사실:** LLM 하위 에이전트 역할 게임, UI 품질 주장, 3D 마을 탐험, 음성 AI 감성 평가를 다룬 Show HN 글이 수집됐다. **해석:** 게시 형식만 같은 서로 다른 시연이므로 하나의 바이럴 주제로 묶을 근거는 부족하다.
- 3줄 실행 기획안:
  1. 하위 에이전트 게임만 에이전트 콘텐츠 후보로 별도 관찰한다.
  2. 실제 시연과 접근 가능 여부를 원문에서 확인한다.
  3. 나머지는 크루 자산과 연결되는 사례가 생길 때 재평가한다.
- 48시간 게이트: **불가(묶음 기준)** — 이질적인 시연들이라 크루 자산으로 공통 검증 산출물을 만들기 어렵다.
- [HN] Show HN: I built a game where you are an LLM's subagent → https://news.ycombinator.com/item?id=50599762
- [HN] Show HN: No Slop UI → https://news.ycombinator.com/item?id=50865101
- [HN] Show HN: Drive around my village in 3D → https://news.ycombinator.com/item?id=50574412
- [HN] Show HN: Cekura – Benchmarking emotional intelligence in voice AI → https://news.ycombinator.com/item?id=50840628

## T10. «beyond» 관련 급상승  (score 0.184)
- 한국어 요약: **사실:** UEFI 기반 AI OS를 표방하는 저장소와 강화학습 외의 진화 전략을 다루는 LLM 미세조정 글이 수집됐다. **해석:** `beyond`라는 단어 외에는 시스템 소프트웨어와 학습 기법 사이의 실질적 공통점이 확인되지 않았다.
- 3줄 실행 기획안:
  1. 저장소의 실행 조건과 연구 글의 방법론을 개별 확인한다.
  2. 검증 가능한 크루 사용 사례가 있는지 별도로 판단한다.
  3. 현행 스택 변경이나 성능 비교는 하지 않는다.
- 48시간 게이트: **불가** — UEFI 검증 환경·미세조정 데이터와 컴퓨트가 없고 크루 자산과 직접 연결되지 않는다.
- [GitHub] alesha-pro/llm.asm — Beyond Linux, CUDA, and the OS: bare-metal UEFI Ring-0 self-evolving  → https://github.com/alesha-pro/llm.asm
- [HN] Evolution strategies at scale: LLM fine-tuning beyond reinforcement learning → https://news.ycombinator.com/item?id=50855968

## 이번 주 실행 후보 — 48시간 내 제작 가능한 초안

### 1. T1 · 에이전트의 기능·권한·검토 경계 — 콘텐츠형
- 선정 이유: 크루의 에이전트 스택 사례와 `agent_builder_public`·만화 파이프라인으로 시각화할 수 있다. 개별 제품·정책의 세부 사실은 원문 확인 전까지 단정하지 않는다.
- 60초 쇼츠 대본 초안
  - **훅(0–8초):** “AI 에이전트가 할 수 있는 일, 해도 되는 일, 사람이 확인할 일은 같을까요?”
  - **본론(8–48초):** “이번 레이더에는 [3D 제작 도구](https://github.com/wrong-nebula/sculta), [모바일 데이터 접근 제한 논의](https://news.ycombinator.com/item?id=50572348), [코드 리뷰 병목 논의](https://news.ycombinator.com/item?id=50538303)가 함께 잡혔습니다. 이 사례들을 한 제품의 기능처럼 섞지 말고, 능력·권한·검토를 각각 확인해야 합니다. 화면은 세 칸 카드와 원문 링크를 번갈아 보여줍니다.”
  - **CTA(48–60초):** “우리 에이전트 작업에서 이 세 칸 중 가장 먼저 점검할 것은 무엇인가요?”
- 썸네일 프롬프트: `세로 9:16 쇼츠 표지, AI 에이전트 아이콘과 세 개의 명확히 분리된 카드: 도구/잠금장치/체크표시, 차분한 SF 인포그래픽, 파랑·주황 높은 대비, 텍스트 없는 이미지, 인물·상표 로고 없음` (한글 제목은 후조판: “에이전트, 가능 ≠ 허용”).

### 2. T7 · 에이전트 작업의 검증 가능한 루프 — 콘텐츠형
- 선정 이유: `team-memory`의 작업 기록과 현행 에이전트 스택에 바로 대응하는 설명 콘텐츠를 만들 수 있다. HDCP·DOS 사례는 본론에서 제외한다.
- 60초 쇼츠 대본 초안
  - **훅(0–8초):** “에이전트가 코드를 고쳤습니다. 그런데 좋아졌다는 증거는 어디 있나요?”
  - **본론(8–48초):** “[FreeHand](https://github.com/microsoft/FreeHand)는 하네스 설계를, [StarSling 소개](https://news.ycombinator.com/item?id=50536468)는 에이전트 변경을 다루는 CI를 화두로 올립니다. 크루에 옮길 수 있는 설명 틀은 ‘변경 전 가설 → 같은 기준 측정 → 결과 판정’입니다. 이는 두 제품의 검증된 효과가 아니라 우리 작업에 대한 제안입니다.”
  - **CTA(48–60초):** “다음 에이전트 작업에 가설·측정·판정 세 칸을 먼저 적어보시겠습니까?”
- 썸네일 프롬프트: `세로 9:16 쇼츠 표지, 에이전트 아이콘 옆에 전후 비교 그래프와 세 칸의 체크리스트, 선명한 파랑·주황 대비, 실무형 인포그래픽, 텍스트 없는 이미지, 브랜드 로고 없음` (한글 제목은 후조판: “성과, 어떻게 증명?”).

> 두 후보는 **대본·썸네일 기획 초안**이다. 영상·이미지 제작, 원문 세부 검증, 공개 게시, 태스크·이슈 생성은 수행하지 않았다.
