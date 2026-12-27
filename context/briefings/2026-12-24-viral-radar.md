# 주간 바이럴 사례 레이더 — 2026-12-24

> 원본 수집: 2026-12-24 · 한국어 보강: 2026-12-28 · 수집 창 30일
> 결론: 만화 소품 제작 흐름과 음성·화면 조작 이해를 다루는 콘텐츠 2건을 이번 주 실행 후보로 선정. 실제 제품 시연은 미검증(L1).

## T1. «open» 관련 급상승  (score 0.417)
- 한국어 요약 (`korean_summary`): 사실: 원본 open 묶음에는 공개 모델 논쟁과 음성·화면 조작 도구의 소개가 함께 들어 있다. Freefall 공식 저장소는 음성과 화면을 활용하는 macOS 에이전트로 소개하지만 성능은 실측하지 않았다. 해석: 규제에 관한 제목의 의도를 단정하기보다, 화면 조작 요청을 결과 확인까지 연결하는 교육 콘텐츠가 기존 스택에 맞는다.
- 3줄 실행 기획안 (`action_plan_3lines`):
  1. 공식 소개에서 음성 입력·화면 조작 설명만 발췌한다.
  2. 가상 일정 변경을 요청→대상 확인→결과 확인의 세 컷으로 구성한다.
  3. 실제 제품 시연과 구분한 60초 쇼츠 초안을 만든다.
- 48시간 실행 가능성: 가능 — agent_builder_public 콘텐츠 경로와 에이전트 업무 예시로 48시간 내 개념 설명 영상 제작 가능. 실계정 실행은 범위 밖.
- 선정: 이번 주 실행 후보 2
- [HN] Dario Amodei wants to destroy open LLMs through the TRACE Act? → https://news.ycombinator.com/item?id=50852005
- [GitHub] walidboulanouar/freefall — The #1 open-source alternative to OpenAI Skydive. Talk, it clic → https://github.com/walidboulanouar/freefall
- [HN] Upload your agent logs to accelerate open-source LLM research → https://news.ycombinator.com/item?id=50996047
- [GitHub] gary23w/f-ck_data_brokers — f*ck_data_brokers.py is a free, open-source Python script that → https://github.com/gary23w/f-ck_data_brokers
- [GitHub] saadkamal/opensky — The best open-source alternative to OpenAI Skydive for macOS, Windows  → https://github.com/saadkamal/opensky

## T2. «agents» 관련 급상승  (score 0.191)
- 한국어 요약 (`korean_summary`): 사실: agents 묶음은 3D 도구 소개와 에이전트의 권한·서비스 논의를 함께 수집했다. Sculta 공식 저장소에는 B-rep 모델링·CLI·MCP 서버가 명시돼 있으며 기존 만화 도구와의 호환성은 확인하지 않았다. 해석: 만화 소품 하나를 명세하고 확인하는 과정을 설명하는 콘텐츠로 좁히면 적용하기 쉽다.
- 3줄 실행 기획안 (`action_plan_3lines`):
  1. 공식 저장소의 인터페이스 설명을 근거로 남긴다.
  2. 만화 소품의 크기·모양·배치를 자체 개념 장면으로 구성한다.
  3. 생성 실증이 아닌 제작 흐름 설명임을 표시한 쇼츠 초안을 만든다.
- 48시간 실행 가능성: 가능 — 기존 만화 파이프라인의 소품 기획·자막 편집 자산으로 48시간 내 개념 콘텐츠 제작 가능. 엔진 설치와 성능 비교는 제외.
- 선정: 이번 주 실행 후보 1
- [GitHub] wrong-nebula/sculta — A 1.2 MB pure-Rust 3D modeling engine for AI agents, an independent  → https://github.com/wrong-nebula/sculta
- [HN] LLM agents work for their parent companies, not for you → https://news.ycombinator.com/item?id=50627340
- [HN] Google Will Make AI Agents Use Its MCP Servers. The Gmail One Can't Send Email → https://news.ycombinator.com/item?id=50653477
- [HN] OpenAI halts AI experiment after agents begin pursuing own goals → https://news.ycombinator.com/item?id=50984133
- [HN] Google AI Ultra plan in eligible coding agents → https://news.ycombinator.com/item?id=50830140

## T3. «rust» 관련 급상승  (score 0.244)
- 한국어 요약 (`korean_summary`): 사실: rust 묶음에는 편집기·GPU 드라이버·추론 엔진 제목이 함께 있다. rscode 공식 저장소는 VS Code를 Rust로 재구현하는 프로젝트로 소개하지만 기능 호환성과 속도는 이번에 검증하지 않았다. 해석: 같은 언어를 쓴다는 이유만으로 기존 에이전트 스택을 교체할 근거는 아니다.
- 3줄 실행 기획안 (`action_plan_3lines`):
  1. 편집기·드라이버·추론 엔진을 서로 다른 과제로 분리한다.
  2. 지원 환경과 기존 기능의 호환성 표를 먼저 준비한다.
  3. 실측 환경 확보 전 성능 우위 콘텐츠와 스택 교체를 보류한다.
- 48시간 실행 가능성: 불가 — 기존 환경에서 드라이버·Metal 추론 재현 조건이 확인되지 않아 48시간 실증 범위를 확정할 수 없다.
- 선정: 제외
- [GitHub] rokartur/rscode — Visual Studio Code, rebuilt in Rust → https://github.com/rokartur/rscode
- [GitHub] nvdriver/nvdriver — Clean-room Rust Linux kernel driver for NVIDIA GPUs (Maxwell through B → https://github.com/nvdriver/nvdriver
- [HN] Show HN: Inferrax – Rust and Metal 4.1 LLM engine running 95B MoE in 23 GiB → https://news.ycombinator.com/item?id=51022963

## T4. «llms» 관련 급상승  (score 0.158)
- 한국어 요약 (`korean_summary`): 사실: llms 묶음의 수집 제목은 데이터 정책 논쟁·기기 포팅·압축 사례를 다룬다. 정책 변화나 성능 수치는 제목만으로 확정할 수 없다. 해석: 서로 다른 사례를 하나의 발전 추세로 묶기보다 원문과 실험 조건을 먼저 분리해야 한다.
- 3줄 실행 기획안 (`action_plan_3lines`):
  1. 정책 주장은 공식 변경 내역을 별도 확인한다.
  2. 포팅·압축 사례의 입력·장비·측정 조건을 확보한다.
  3. 근거 확보 전 재현 결과나 성능 비교를 공개하지 않는다.
- 48시간 실행 가능성: 불가 — 원문 근거와 장비 조건이 부족해 48시간 내 검증 가능한 재현 콘텐츠를 확정하기 어렵다.
- 선정: 제외
- [HN] Cloudflare's Responsible AI page stops saying they don't train LLMs on your data → https://news.ycombinator.com/item?id=51016411
- [HN] Porting Rockbox to an undocumented $9 Aliexpress 'YP3' MP3 Player with LLMs → https://news.ycombinator.com/item?id=50624446
- [HN] Way faster lossless compression with LLMs → https://news.ycombinator.com/item?id=50913660

## T5. «macos» 관련 급상승  (score 0.422)
- 한국어 요약 (`korean_summary`): 사실: macos 묶음에는 iDroid의 다른 OS 실행 소개와 tailremote의 원격 데스크톱 소개가 들어 있다. 지원 범위·최고 속도·호환성은 수집된 설명이며 직접 확인한 결과가 아니다. 해석: 현재 콘텐츠 자산보다 별도의 기기·OS 검증 의존성이 크다.
- 3줄 실행 기획안 (`action_plan_3lines`):
  1. 공식 지원 OS와 요구 장비를 확인한다.
  2. 권한 변경 없이 테스트 가능한 독립 환경을 정한다.
  3. 장비 확보 전 설치와 속도 비교 제작을 보류한다.
- 48시간 실행 가능성: 불가 — 다중 OS 실험 장비와 접근 조건을 확인하지 못했다.
- 선정: 제외
- [GitHub] tiann/iDroid — Run unmodified iOS natively on Android, in an ordinary app. Also iPadOS, ma → https://github.com/tiann/iDroid
- [GitHub] LewisOrton/tailremote — The fastest remote desktop. 0.5 MB native host (macOS · Windows ·  → https://github.com/LewisOrton/tailremote

## T6. «agent» 관련 급상승  (score 0.152)
- 한국어 요약 (`korean_summary`): 사실: agent 묶음의 허용 범위에는 코딩 에이전트·샌드박스·브라우저 API 관련 제목이 있다. 제품 기능과 격리 성능은 이번 실행에서 검증하지 않았다. 해석: 기존 스택과 기능을 비교하는 후속 조사로 한정하며 암호 보호 우회 항목은 연구·재현·실행화하지 않는다.
- 3줄 실행 기획안 (`action_plan_3lines`):
  1. 코딩·브라우저 도구의 공식 문서만 후속 조사한다.
  2. 샌드박스는 방어적 격리 설정과 기능 확인 범위로 제한한다.
  3. 암호 보호 우회는 지원하지 않으며 실행 후보에서 제외한다.
- 48시간 실행 가능성: 불가 — 허용 범위 도구도 실행 환경·공식 기능 확인이 부족하다. 암호 우회는 대상에서 제외.
- 선정: 제외
- [HN] AI agent cracks HDMI's HDCP 2.x encryption with keys from 303 monitors → https://news.ycombinator.com/item?id=50869724
- [HN] Mistral Vibe: The coding agent for chonky codebases → https://news.ycombinator.com/item?id=50774578
- [HN] Firecracker vs. GVisor for AI Agent Sandboxes → https://news.ycombinator.com/item?id=51028083
- [HN] Browser in the Agent API → https://news.ycombinator.com/item?id=50905922

## T7. «show» 관련 급상승  (score 0.084)
- 한국어 요약 (`korean_summary`): 사실: show 묶음에는 UI 사례와 음성 AI의 감성 평가 관련 제목이 수집됐다. 평가 방법과 결과는 원문 확인 전이므로 확정할 수 없다. 해석: 자체 UI 점검 카드로 발전시킬 수 있으나 이번 후보보다 적용 근거가 약하다.
- 3줄 실행 기획안 (`action_plan_3lines`):
  1. UI와 음성 평가를 별도 사례로 구분한다.
  2. 실제 제품 평가 대신 가상 입력·출력 점검 예시를 만든다.
  3. 원문 검증 후 다음 후보와 비교한다.
- 48시간 실행 가능성: 가능 — 기존 콘텐츠 형식으로 자체 점검 카드 초안은 48시간 내 가능하지만 원문 검증·자산 연결성이 우선 후보보다 약하다.
- 선정: 예비·미선정
- [HN] Show HN: No Slop UI → https://news.ycombinator.com/item?id=50865101
- [HN] Show HN: Cekura – Benchmarking emotional intelligence in voice AI → https://news.ycombinator.com/item?id=50840628

## T8. «beyond» 관련 급상승  (score 0.151)
- 한국어 요약 (`korean_summary`): 사실: beyond 묶음에는 베어메탈 AI OS와 진화 전략 기반 미세조정 제목이 들어 있다. 공통 단어만으로 기술적 연관이나 성능 향상을 입증하지는 못한다. 해석: 기존 크루 자산으로 재현하려면 부팅 환경·학습 자원 검토가 먼저다.
- 3줄 실행 기획안 (`action_plan_3lines`):
  1. OS와 학습 연구를 분리한다.
  2. 공개 코드·실험 조건·요구 자원을 확인한다.
  3. 장비·비용이 정해지기 전 구현을 보류한다.
- 48시간 실행 가능성: 불가 — 부팅 환경·학습 자원과 재현 조건이 확인되지 않았다.
- 선정: 제외
- [GitHub] alesha-pro/llm.asm — Beyond Linux, CUDA, and the OS: bare-metal UEFI Ring-0 self-evolving  → https://github.com/alesha-pro/llm.asm
- [HN] Evolution strategies at scale: LLM fine-tuning beyond reinforcement learning → https://news.ycombinator.com/item?id=50855968


## 수집 노트·해석 한계

- 입력: [원본 레이더 JSON](../radar/2026-12-24-weekly-radar.json). 8토픽·26개 소스 항목을 그대로 유지했다. 원본 JSON은 수정하지 않았다.
- 각 토픽에 소스 2개 이상이 있고 후보의 공식 저장소를 추가 열람했으므로 수집기를 재실행하지 않았다. 이는 12월 24일 스냅샷의 보강이며 12월 28일 신규 수집 결과가 아니다. Reddit·Polymarket 근거는 이 JSON에 없다.
- 상위 3토픽은 원본 velocity_rank 순서(open·agents·rust)를 따른다. 이 순서는 키워드별 정규화 반응 합계이며 시간별 성장률이 아니다. local_score는 묶음 평균이므로 순위와 다를 수 있다.
- HN 항목은 JSON에 보존된 제목을 근거로 주제를 기술했으며 원문 주장 자체를 확인한 것으로 쓰지 않았다. 소스 개수는 독립 교차 검증 개수가 아니다. 별도의 중요도·신뢰도 점수는 부여하지 않았다.
- 실행 게이트는 주어진 범위의 산출물을 기존 자산으로 48시간 내 만들 수 있는지의 가능/불가 판정이다. 실제 제품 재현 가능성과 구분한다.
- 선정 이유: T2는 만화 소품 기획, T1은 에이전트 업무 설명 자산에 직접 연결된다. T7은 원문 검증·직접 활용도가 상대적으로 낮아 예비로 남겼고 나머지는 환경·근거 부족으로 제외했다.
- 이전 브리핑의 후보와 중복되는 두 아이디어를 이번에도 유지했다. 신규 아이디어로 포장하지 않고, 이번 원본 대응 요약과 최신 공식 소개를 보강했다.

### 공식 원문 확인·짧은 발췌 (2026-12-28)

- T1: “Talk, it clicks.” — [Freefall](https://github.com/walidboulanouar/freefall). 프로젝트가 음성·화면 기반 macOS 에이전트로 소개되는 것을 확인. 성능 실측 없음.
- T2: “B-rep modeling, CLI, and MCP server” — [Sculta](https://github.com/wrong-nebula/sculta). 인터페이스 소개 확인. 만화 제작 적합성은 자체 해석.
- T3: “Visual Studio Code, rebuilt in Rust” — [rscode](https://github.com/rokartur/rscode). 소개 확인이며 호환성·속도 우위 확인이 아님.

## 실행 후보 — 1-Click 아티팩트 초안

두 후보 모두 **콘텐츠형**이다. 아래는 제작 입력으로 바로 사용할 텍스트 초안이며 영상·음성·썸네일 이미지를 생성한 결과가 아니다. 태스크 폴더·이슈 생성과 실제 제작 착수는 후속 지시 후 진행한다.

### 후보 1 / T2: “AI가 만화 소품을 만든다면?”

- 활용 자산: 기존 만화 파이프라인의 소품 기획 방식, agent_builder_public의 콘텐츠 보관 경로.
- 48시간 범위: 0~8시간 출처·대본 정리 → 8~24시간 자체 개념 장면 제작 → 24~40시간 자막 편집 → 40~48시간 출처·개념 표시 확인. 엔진 설치·성능 비교·완성 만화 자동 생성은 제외.
- 60초 쇼츠 대본(낭독 전 길이 조정 필요):
  - **훅 / 0~8초:** “AI에게 만화 속 책상 하나를 부탁한다면? 그림을 설명하는 일과 입체 소품을 만드는 일은 어떻게 다를까요?”
  - **본론 / 8~24초:** “Sculta는 에이전트를 위한 3D 모델링 엔진으로 소개됩니다. 공식 저장소에는 명령줄과 MCP 연결 방식이 나옵니다. 여기까지가 문서에서 확인한 내용입니다.”
  - **본론 / 24~42초:** “우리의 적용 아이디어는 단순합니다. 책상 모양을 정하고, 크기와 배치를 확인하고, 장면에 맞는 소품으로 쓰는 겁니다. 화면은 그 흐름을 설명한 개념도이며 실제 생성 시연은 아닙니다.”
  - **본론 / 42~52초:** “빠른지, 기존 만화 도구와 잘 맞는지는 별도 실험이 필요합니다. 먼저 소품 하나의 입력과 결과를 남기는 작은 검증부터 시작합니다.”
  - **CTA / 52~60초:** “여러분이라면 책상, 의자, 우주선 중 무엇부터 시험하시겠어요? 공식 자료는 설명란에서 확인하세요.”
- 썸네일 프롬프트: “9:16 세로 설명형 썸네일. 왼쪽은 단순한 책상 설계 스케치, 오른쪽은 같은 책상의 독립적인 3D 개념 모형, 가운데 흐름 화살표. 진한 남색 배경과 밝은 노란 강조. 실제 제품 UI·회사 로고·기존 만화 캐릭터 사용 금지. 이미지에는 텍스트 없이 제목·개념 표시용 여백 확보. 한국어 제목 ‘AI가 소품까지?’와 ‘개념 예시’는 후조판. 모바일에서 명확한 큰 형태와 여백.”
- 설명란 출처: https://github.com/wrong-nebula/sculta
- 완료 기준: 훅·본론·CTA 및 원문 링크 포함, 60초 편집 길이 확인, 개념도 표시, 미측정 성능 주장 없음. 배경음·음성은 이번 초안 범위에 포함하지 않는다.

### 후보 2 / T1: “말하면 클릭하는 AI, 어디까지 맡길까?”

- 활용 자산: agent_builder_public의 설명 콘텐츠, 기존 에이전트 스택에 대한 업무 예시.
- 48시간 범위: 0~8시간 공식 설명 확인 → 8~24시간 가상 일정 화면 구성 → 24~40시간 자막·컷 편집 → 40~48시간 실제 시연 오인 여부 확인. 실계정 접속·실제 클릭·메일 발송은 제외.
- 60초 쇼츠 대본(낭독 전 길이 조정 필요):
  - **훅 / 0~8초:** “말 한마디에 화면을 누르는 AI. 편리해 보이지만, 내가 말한 뜻을 정확히 알아들었는지 어떻게 알 수 있을까요?”
  - **본론 / 8~24초:** “Freefall은 음성과 화면을 활용하는 컴퓨터 조작 에이전트로 소개됩니다. 오늘은 제품 성능을 평가하는 대신, 이런 도구를 이해하는 세 단계를 보여 드립니다.”
  - **본론 / 24~42초:** “첫째, 요청을 듣습니다. 둘째, 화면에서 대상을 찾습니다. 셋째, 하려는 행동을 확인합니다. 예를 들어 일정 제목을 바꾸더라도 날짜와 대상을 함께 확인해야 하죠. 지금 화면은 가상 예시입니다.”
  - **본론 / 42~52초:** “중요한 건 클릭 수가 아니라 의도한 결과입니다. 실제로 무엇을 바꿨는지 확인할 수 있어야 다음 업무도 맡길 수 있습니다.”
  - **CTA / 52~60초:** “여러분은 어떤 반복 업무부터 맡기고 싶으신가요? 공식 프로젝트 링크를 보고 작은 예시부터 골라 보세요.”
- 썸네일 프롬프트: “9:16 세로 인포그래픽 썸네일. 말풍선에서 가상의 일정 카드로 이어지는 선, 클릭 직전의 큰 커서와 확인 표시. 청록색과 흰색의 선명한 대비. 실제 앱 UI·개인정보·제품 로고 제외. 이미지는 텍스트 없이 생성. 제목 ‘말하면 클릭?’, ‘실행 전 확인’, ‘개념 예시’는 후조판. 과장된 성공률·속도 숫자 없음.”
- 설명란 출처: https://github.com/walidboulanouar/freefall
- 완료 기준: 60초 분량 확인, 가상 화면 표시, 사실과 자체 사용 제안 구분, 공개 출처 링크 유지. 제품 실행 검증을 했다고 표현하지 않는다.

### 후속 착수

지시 주시면 태스크 폴더·이슈 생성해 착수합니다(③ 트리거). 이번 실행에서는 규칙 파일·스크립트·실제품 설정을 변경하지 않았다.
