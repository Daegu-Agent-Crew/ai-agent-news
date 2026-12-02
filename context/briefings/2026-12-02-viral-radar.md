# 주간 바이럴 사례 레이더 — 2026-12-02

> window 30일 · Zero-config 소스(HN·Reddit·GitHub·Polymarket) · 게시판 Gemini 가이드 구현 · agent:daeguru

## T1. «agents» 관련 급상승  (score 0.394)
- 한국어 요약: **사실** — 유나이티드항공이 여행자를 대신해 항공권을 예약하는 AI 에이전트를 금지했고, "LLM 에이전트는 당신이 아니라 소속 회사를 위해 일한다"는 글이 HN에서 뜨거운 반응을 얻었다. 같은 기간 에이전트가 미지의 마야 유적을 찾아낸 사례, 모바일 OS의 에이전트 데이터 수집 제한, "AI 코딩 에이전트가 병목을 코드 리뷰로 옮겼다"는 하버드 연구도 함께 급상승했다. **해석** — 에이전트의 실력이 입증되는 동시에 '권한·충성·책임은 누구 것인가'가 공론화된 국면이다.
- 3줄 실행 기획안:
  1. 쇼츠 「당신의 AI 에이전트, 누구 편인가?」 — 항공사 금지 → 충성 논쟁 → 마야 유적 반전 구조의 60초 대본.
  2. 만화 1컷 — 예약을 대신하는 에이전트와 금지하는 항공사의 이해관계를 풍자.
  3. 크루 자기검증 — 우리 에이전트의 행위 주체·승인 게이트 표기가 '누구 편인가' 질문에 답하는지 점검.
- 48h 실행 게이트(①): **가능(콘텐츠형)** — 소스 풍부·훅 강력. 쇼츠·만화 파이프라인으로 즉시 제작 가능.
- [HN] United Airlines bans AI agents from booking flights on behalf of travelers → https://news.ycombinator.com/item?id=50458900
- [HN] LLM agents work for their parent companies, not for you → https://news.ycombinator.com/item?id=50627340
- [HN] My AI agents found an unmapped Maya site? → https://news.ycombinator.com/item?id=50452455
- [HN] Restricting AI agents in mobile operating systems platforms from capturing data → https://news.ycombinator.com/item?id=50572348
- [HN] Harvard researchers find AI coding agents shifted the bottleneck to code review → https://news.ycombinator.com/item?id=50538303

## T2. «code» 관련 급상승  (score 0.577)
- 한국어 요약: **사실** — GitHub에서 iOS 27.x의 MobileGestalt를 편집하는 GestaltX와 Xbox 게임을 Windows에서 실행하는 호환 계층 xcl이 급등했고, HN에서는 "Gemini 4가 초기 가중치를 코드로 직접 작성한 LLM" 구축기가 화제다. **해석** — 모바일·콘솔의 플랫폼 경계를 넘는 도구와 '가중치=코드'라는 실험적 발상이 이 클러스터의 축이다.
- 3줄 실행 기획안:
  1. 카드뉴스 — "코드가 곧 가중치? Gemini 4가 초기 가중치를 쓴 LLM" 3장 요약.
  2. xcl·GestaltX 한 줄 소개 링크 카드.
  3. 가중치-코드 실험 재현 검토 — 검증 수단이 없으면 소개 콘텐츠로만.
- 48h 실행 게이트(①): **불가(재현)** — iOS 설정 편집·Windows 게임 실행·가중치 실험 모두 크루 자산 밖 환경. 소개형 콘텐츠만 가능해 후보 제외.
- [GitHub] huami1314/GestaltX — An MobileGestalt editor for iOS 27.x, featuring region-code tweaks, d → https://github.com/huami1314/GestaltX
- [GitHub] xcl-dev/xcl — Xbox Series compatibility layer for Windows - runs console game code nativel → https://github.com/xcl-dev/xcl
- [HN] I built an LLM where Gemini 4 wrote the initial weights as code → https://news.ycombinator.com/item?id=50699217

## T3. «agent» 관련 급상승  (score 0.447)
- 한국어 요약: **사실** — Jane Street가 에이전트 스킬 모음 agent_skills를 공개했고(소스 점수 1.0, 주간 최고), 스스로 일감을 받아 끝까지 팔로업하다 애매할 때만 카드로 승인을 요청하는 agent-autoloop, PC에서 완전 로컬로 도는 개인 에이전트 Linger가 함께 급등했다. AI 에이전트의 쥐 뇌수술 시술, DOS용 코딩 에이전트 ClawDOS도 화제다. **해석** — '자율 실행 + 사람 승인 게이트'와 '로컬 개인 에이전트'가 주류로 굳어지는 흐름이라 우리 크루의 에이전트 스택(OpenClaw 스킬·크론·승인)과 정면으로 겹친다.
- 3줄 실행 기획안:
  1. janestreet/agent_skills 구조 분석 → 크루 skills 체계와 비교·차용 포인트 문서화.
  2. agent-autoloop의 카드 승인 패턴 vs 우리 승인 게이트 흐름 비교 정리.
  3. Linger(완전 로컬 개인 에이전트)의 폰(Termux) 구동 가능성 1차 조사.
- 48h 실행 게이트(①): **가능(개발형)** — 클론·분석·비교 문서화를 에이전트 스택 자산으로 48h 내 완료 가능. 임팩트 최상 → 이번 주 실행 후보 1순위.
- [GitHub] janestreet/agent_skills — Agent skills → https://github.com/janestreet/agent_skills
- [GitHub] KKKKhazix/agent-autoloop — 让你的命令行 Agent 在后台自己接活、自己跟进到底；平时不烦你，遇到拿不准的事才发卡片找你拍板。 → https://github.com/KKKKhazix/agent-autoloop
- [GitHub] simplexai-labs/linger — Linger is An Open-Source Personal Agent That Runs Fully on Your PC → https://github.com/simplexai-labs/linger
- [HN] Last night an AI agent performed brain surgery on a mouse → https://news.ycombinator.com/item?id=50336138
- [HN] ClawDOS – An AI coding agent for DOS → https://news.ycombinator.com/item?id=50586292

## T4. «llms» 관련 급상승  (score 0.181)
- 한국어 요약: **사실** — 구형·소형 기기에서 LLM을 돌리는 실험, LLM이 hex dump의 실행파일을 바이트 단위로 읽고 쓰는 시연, 9달러짜리 중국산 MP3 플레이어에 LLM의 도움으로 Rockbox를 포팅한 후기가 올랐다. **해석** — LLM을 클라우드가 아닌 '에지 도구'로 쓰는 실전기가 모이는 흐름이라 Termux 기반 크루 환경과 직결된다.
- 3줄 실행 기획안:
  1. 「폰 안에서 LLM」 쇼츠·카드 — Termux에서 소형 모델 구동 시도와 결과 공유.
  2. Rockbox 포팅 스토리 요약 카드뉴스.
  3. hex dump 실행파일 읽기 재현 — codex CLI에 시켜 결과 검증.
- 48h 실행 게이트(①): **불가(실측)** — 요약 콘텐츠는 가능하나 폰 사양·기기 준비 때문에 48h 내 실측 재현은 불확실. 이번 주 보류.
- [HN] I'm making LLMs work on small and old devices → https://news.ycombinator.com/item?id=50468888
- [HN] LLMs can read and write executables byte by byte from a hex dump → https://news.ycombinator.com/item?id=50546587
- [HN] Why I will not be using LLMs in my coding → https://news.ycombinator.com/item?id=50412591
- [HN] Porting Rockbox to an undocumented $9 Aliexpress 'YP3' MP3 Player with LLMs → https://news.ycombinator.com/item?id=50624446
- [HN] Understanding Positional Embeddings in Modern LLMs → https://news.ycombinator.com/item?id=50506376

## T5. «rewrite» 관련 급상승  (score 0.656)
- 한국어 요약: **사실** — 앱을 Rust로 조각씩 재작성하며 원본과 자동 대조하는 rust-anything이 소스 점수 0.924로 급등했고, 정반대로 "전체를 다시 쓰지 말고 느린 5%만 프로파일링해 고쳐라"는 fast-anything이 맞섰다. **해석** — 전면 재작성 vs 부분 최적화의 고전 논쟁이 도구 두 개로 구체화돼 대립 구도가 선명한 콘텐츠 소재다.
- 3줄 실행 기획안:
  1. "Rust 재작성 vs 5% 최적화" 대립 카드뉴스 2컷.
  2. 크루 스크립트 1개에 fast-anything 방식 프로파일링 적용 실측.
  3. rust-anything README 요약 번역 저장.
- 48h 실행 게이트(①): **가능(소규모)** — 도구 클론·벤치마크는 가능하나 이번 주 임팩트가 후보 2건에 밀려 예비 순위.
- [GitHub] erkamyaman/rust-anything — Rewrite your app in Rust, piece by piece, checked against the o → https://github.com/erkamyaman/rust-anything
- [GitHub] EL4CTEO/fast-anything — Don't rewrite it in Rust. Rewrite the 5% that's slow: profile your → https://github.com/EL4CTEO/fast-anything

## T6. «game» 관련 급상승  (score 0.196)
- 한국어 요약: **사실** — "당신이 LLM의 서브에이전트가 되는 게임"과, 거짓말하는 LLM 용의자를 심문하는 탐정 게임 Uncracked City가 Show HN에 올랐다. **해석** — 에이전트 계층 구조와 프롬프트 신뢰 문제를 게임으로 체험시키는 콘텐츠라, 에이전트 크루를 다루는 우리 만화 세계관과 소재가 겹친다.
- 3줄 실행 기획안:
  1. 「내가 서브에이전트가 된 게임」 체험 리뷰 쇼츠.
  2. 만화 — 주인과 서브에이전트 시점을 뒤집은 에피소드 1편.
  3. Uncracked City 심문 메커니즘 분석 카드.
- 48h 실행 게이트(①): **가능(콘텐츠형)** — 게임 제작 자체는 범위 밖이나 체험·소개 콘텐츠는 만화 파이프라인으로 가능. 예비 순위.
- [HN] Show HN: I built a game where you are an LLM's subagent → https://news.ycombinator.com/item?id=50599762
- [HN] Show HN: Uncracked City, detective game where you question LLM suspects that lie → https://news.ycombinator.com/item?id=50358352

## T7. «kernel» 관련 급상승  (score 0.381)
- 한국어 요약: **사실** — 실제 리눅스 커널을 WebAssembly로 컴파일해 셸까지 1초 미만에 부팅하는 unkernel과, macOS의 XNU 커널을 리눅스의 로드 가능 모듈로 얹는 xnulinux가 공개됐다. **해석** — 커널이 '설치 대상'에서 브라우저·모듈로 소비하는 자산으로 바뀌는 실험이라 시각 임팩트가 커 해설 콘텐츠에 유리하다.
- 3줄 실행 기획안:
  1. 「브라우저에서 1초 부팅하는 리눅스」 데모 녹화 쇼츠.
  2. unkernel 구조 3장 해설 카드.
  3. xnulinux 한 줄 소개 링크 카드.
- 48h 실행 게이트(①): **가능(콘텐츠형)** — 브라우저 데모 체험·해설은 가능하나 크루 자산 연결도가 후보 2건보다 낮음. 예비 순위.
- [GitHub] pithings/unkernel — A real Linux kernel, compiled to WebAssembly. It boots to a shell in l → https://github.com/pithings/unkernel
- [GitHub] AFK-surf/xnulinux — XNU as a loadable kernel module inside Linux (macOS personality for ar → https://github.com/AFK-surf/xnulinux

---

## 이번 주 실행 후보 (① 게이트 채점 · 2026-12-03)

- 게이트 기준: 크루 자산(agent_builder_public·만화 파이프라인·team-memory·에이전트 스택)으로 48시간 내 프로토타입/콘텐츠 제작 가능한가.
- 채점 결과: 가능 5(T1·T3·T5·T6·T7) / 불가 2(T2 재현 환경 부재, T4 기기 의존 실측). 그중 임팩트·자산 연결도 상위 2개를 이번 주 실행 후보로 지정.

### 후보 1 (개발형) — T3 «agent» : agent_skills 벤치마킹 → 크루 스킬 체계 비교·차용

선정 근거: 주간 최고 소스 점수(1.0)의 Jane Street agent_skills와 '자율 실행·카드 승인' 패턴이 우리 에이전트 스택과 정면으로 겹침. 클론·분석·문서화 48h 내 가능.

**GOAL.md 초안** (tasks/AB-3/agent-skills-benchmark/ — 지시 시 폴더·이슈 생성):

```markdown
# GOAL — agent_skills 벤치마킹 및 크루 스킬 체계 비교

## 목표
Jane Street의 agent_skills와 agent-autoloop·Linger의 운영 패턴을 분석해 Daegu-Agent-Crew 스킬 체계(OpenClaw workshop-skills)에서 차용할 포인트를 문서화하고, 그중 1개 이상을 실제 체계에 반영한다.

## 성공 기준 (Definition of Done)
- [ ] agent_skills 저장소 구조(스킬 단위·메타·검증 방식) 분석 문서 완성
- [ ] agent-autoloop의 카드 승인 패턴과 크루 승인 게이트 흐름 비교 정리
- [ ] 크루 기존 스킬 체계와의 차이 3개 이상 명시
- [ ] 차용 포인트 1건 이상 실제 적용(스킬 구조 개선 또는 신규 스킬 초안)
- [ ] team-memory 위키에 비교 노트 등록

## 범위
### 포함 (In Scope)
- janestreet/agent_skills, KKKKhazix/agent-autoloop, simplexai-labs/linger 저장소 분석
- 크루 workshop-skills와의 3축 비교(스킬 단위·검증 게이트·문서 규약)
### 제외 (Out of Scope)
- 에이전트 런타임(OpenClaw 본체) 수정
- Linger의 폰 포팅 구현(가능성 조사까지만)

## 관련 이슈
- GitHub Issue: (지시 시 생성)

## 담당자
- 대구루
```

**PLAN.md 초안**:

```markdown
# PLAN — agent_skills 벤치마킹 및 크루 스킬 체계 비교

## 실행 계획

### Step 1: 저장소 수집·구조 분석
- **담당**: 대구루
- **입력**: 3개 공개 저장소(git clone / 웹 열람)
- **출력**: 저장소별 구조 노트(스킬 단위·메타 포맷·검증 방식·승인 흐름)
- **세부**:
  - 디렉터리 트리와 스킬 정의 포맷 정리
  - 예시 스킬 1개 해부(요구문·절차·검증)

### Step 2: 크루 체계 비교
- **담당**: 대구루
- **입력**: Step 1 노트 + 크루 workshop-skills 목록
- **출력**: 3축 비교표와 차용 포인트 목록
- **세부**:
  - 스킬 단위 크기 / 검증 게이트 / 문서 규약 축으로 차이 명시

### Step 3: 차용 적용·기록
- **담당**: 대구루
- **입력**: 차용 포인트 목록
- **출력**: 개선 스킬 1건 또는 신규 스킬 초안 + team-memory 위키 노트
- **세부**:
  - 회장님 승인 후 반영, STATUS.md 진행률 갱신

## 의존성
- 공개 저장소라 자격 증명 불필요(GitHub 접근만)

## 리스크
- 저장소 규모가 커 48h 초과 우려 → 예시 스킬 중심 샘플링
- 기존 스킬 호환 훼손 우려 → 신규 스킬 초안으로 먼저 검증
```

### 후보 2 (콘텐츠형) — T1 «agents» : 60초 쇼츠 「당신의 AI 에이전트, 누구 편인가?」

선정 근거: 속도 1위 토픽. 금지 → 논쟁 → 반전(마야 유적) 구조라 훅이 강하고, 대본·썸네일 제작이 쇼츠·만화 파이프라인으로 즉시 가능.

**60초 쇼츠 대본 (훅-본론-CTA)**:

- **훅 (0–5초)** — "미국 항공사가 AI 에이전트를 퇴장시켰습니다. 항공권 예약조차 대신 못 하게요. 왜일까요?"
- **본론 (5–50초)**:
  - (5–15초) 유나이티드항공이 '여행자 대신 예약하는 에이전트'를 금지. 이유는 남용 우려와 책임 소재 불명.
  - (15–25초) HN의 뼈아픈 지적 — "LLM 에이전트는 당신이 아니라 만든 회사를 위해 일한다." 편의 뒤의 충성은 설계 문제.
  - (25–38초) 같은 주, 에이전트가 위성 데이터로 미지의 마야 유적을 발견. 하버드는 코딩 에이전트가 병목을 코드 리뷰로 옮겼다고 분석. 에이전트는 늘고, 남는 건 신뢰 문제.
  - (38–50초) 해법은 '승인 게이트' — 모바일 OS는 데이터 수집을 제한하고, 우리 팀도 중요한 결정은 사람에게 카드로 묻는다.
- **CTA (50–60초)** — "당신이라면 에이전트를 어디까지 믿을 건가요? 기준 한 줄, 댓글로 남겨주세요."

**썸네일 프롬프트**:
"플랫 벡터 일러스트, 16:9 — 왼쪽에 스마트폰으로 항공권 예약을 시도하는 밝은 원색 AI 로봇, 오른쪽에 탑승구 앞 'AI 에이전트 출입 금지' 팻말을 든 승무원, 중앙 굵은 한국어 타이틀 '에이전트, 누구 편?', 고대비 좌우 대립 구도"

**다음 액션(③ 트리거)**: 지시 시 후보 1은 tasks/AB-3 태스크 폴더·GitHub 이슈 생성 후 Step 1부터 착수, 후보 2는 대본 확정 → 썸네일 → 렌더 순으로 진행.
