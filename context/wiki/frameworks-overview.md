# 에이전트 프레임워크 동향 — 2026년 7~9월

## 메타데이터
- **카테고리**: frameworks
- **관련 뉴스 수**: 51
- **최종 업데이트**: 2026-12-06 (34차 갱신)

## 요약
2026년 6월 현재, 에이전트 프레임워크 생태가 8개 주력 SDK로 정리되었다. Microsoft Agent Framework(MAF)가 BUILD 2026에서 Agent Harness·CodeAct·Foundry Hosted Agents를 발표하며 프로덕션 배포 인프라를 통합했고, Anthropic은 Claude Agent SDK를 별도 월간 크레딧 과금제로 전환했다. Cisco의 FAPO는 파이프라인 단계별 자동 디버깅을, 화웨이는 OS 수준 통합이라는 각기 다른 접근을 보여준다. MCP가 200+ 서버를 확보하며 사실상 표준 도구 프로토콜로 자리 잡았고, ACP가 A2A로 통합되며 Linux Foundation 산하로 이관되었다. 9월 들어 하네스의 성숙 축이 세 방향으로 뚜렷해졌다 — 운영 내구성(OpenClaw 원자적 업데이트, 22차), AI 친화성(Flet MCP 서버, 22차), 그리고 비용 효율(AWS Strands Harness의 하네스별 비용·정확도 비교표, 23차). 9월 넷째 주 말, '상시 가동'이 하네스 경쟁의 제4축으로 확립됐다(24차) — OpenAI Dots가 dot마다 전용 클라우드 컴퓨터·브라우저를 부여해 로그오프 후에도 과제를 추구하게 했고(읽기 전용 백그라운드·승인 규칙 등 권한 계층 설계 동반), Shopify는 WebMCP를 체크아웃까지 열어 get·update·complete 3도구와 구매자 승인으로 거래 완결을 프로토콜에 맡겼다. 10월 첫째 주, 하네스의 조립 단위가 변했다(25차) — Earendil Pi 1.0이 Jev 같은 비LLM 판단 모델을 1급 구성요소(Codemode)로 편입하고 '계획 Opus·구현 GPT·전환 판단 Jev'의 가상 모델 데모로 판단 계층의 하네스 편입 실측을 열었으며, 장기 실행용 Pi Durable을 별도 패키지로 분리해 내구성 실행 진영(Restate·Temporal)에 오픈소스 하네스가 합류했다. 10월 둘째 주, 하네스의 교체 단위가 전층으로 일반화됐다(26차) — DeepSeek Harness v0.2가 모델 어댑터·도구 레지스트리·에이전트 루프까지 모두 플러그인으로 교체하는 구조와 공식 데스크톱 앱을 갖추고, 코딩을 넘어 일상 업무(문서 처리·예약 실행)로 영역을 넓혔다. 이어 27차에서는 에이전트의 정의·배포 단위 자체가 패키지화됐다 — Docker Agent가 YAML 선언형 정의·MCP 도구·공급자 무관 모델 지원과 함께 에이전트를 OCI 레지스트리로 push·pull하는 구조를 Docker Desktop 4.63+에 기본 탑재하며, '에이전트 = 배포 가능한 패키지'라는 관점을 수백만 개발자 데스크톱에 도달시켰다. 이어 28차에서는 하네스의 개선 단위가 열렸다 — Google Cloud AI Research의 Harness²가 모델 가중치를 고정한 채 프롬프트·가드레일·메모리·도구 안내·서브에이전트·스킬·스크립트·플러그인 8개 하네스 구성요소(각각 파일로 마운트)를 배포 중 '제안–탐침–조합' 단계로 재귀 개선하고, 채택된 교훈을 EXPERIENCE.md 경험 라이브러리에 축적한다. 정답 검증기가 없는 '열린 세계'가 대상이며, 1회 개선만으로 4개 모델·하네스 조합이 3개 벤치마크 모두 향상(최대 WorkBuddy-Bench +11.5점) — '같은 모델, 더 나은 하네스'의 실측이 열렸다. 이어 29차에서는 내구성이 하네스 바깥의 공통 계층으로 분리됐다 — Vercel이 durable-harness(npm·Apache-2.0·0.0.x)로 Pi·OpenCode·fx·Claude Code·Codex를 수정 없이 감싸고, 턴의 각 단계를 의도·결과 내구성 로그로 기록한 뒤 큐 기반 재개·토큰 이중 과금 방지·replay safe/never 멱등성 명시로 클라우드 상시 코딩 에이전트의 크래시 복구를 인프라 경쟁 포인트로 만들었다(29차). 이어 30차에서는 격리가 실행 계층으로 완성됐다 — NVIDIA OpenShell(Apache-2.0·0.1.x)이 자율 에이전트 무리를 격리 샌드박스에 두고 커널 계측으로 모든 파일 접근·시스템 콜·네트워크 연결에 정책을 강제하며, 에이전트는 실제 자격 증명을 보지 못하고 승인된 엔드포인트로 가는 요청에만 주입을 받으며, 정책 변경은 승인 전 형식 검증으로 위험한 신규 권한을 사전 점검한다(30차). 이어 31차에서는 조정의 위상 자체가 논쟁거리가 됐다 — Microsoft Research의 Agensh가 중앙 오케스트레이터 없이 모든 워커가 같은 5단계 루프(읽기→CLAIM 선점·DM 조정→작업·검증→공유 Git 병합)를 프롬프트 안에서 비동기 반복하는 분산 하네스를 MIT로 공개했고, ProgramBench 최난 5과제에서 1개→128개 에이전트 19.31%→28.78%(GPT-5.6-sol)·pandoc 1,024개 55.06%와 함께 규모별 창발(8개 인터페이스 합의→32개 상호 리뷰→1,024개 통합자 역할, 하드코딩 없음)을 관측했다 — 리드+서브에이전트 주류(Claude Code 팀·Codex·Copilot fleet·Kimi Swarm)에 대한 반대 방향의 실증 데이터다(31차).

## 📦 이전 갱신 아카이브
이전 차수와 초기 상세 섹션은 [archive/frameworks-overview-archive.md](archive/frameworks-overview-archive.md)로 분리 (2026-10-13, 위키 비대화로 갱신 작업 지연 대응). 본 문서는 메타데이터·요약 + 최근 8개 차수만 유지. 과거 차수 교차 참조(예: 'N차')는 아카이브에서 찾을 것.

## 2026년 10월 27차 갱신: 에이전트의 패키지화 — 선언형 정의와 OCI 배포

26차가 하네스 안의 교체 단위(전층 플러그인)를 일반화했다면, 27차는 하네스 바깥의 단위 — 에이전트의 정의·배포 — 가 컨테이너 인프라의 관습을 이식받은 갱신이다(이월 처리). Docker Agent는 에이전트를 YAML로 선언해 정의하고 OCI 레지스트리에 push·pull하는 구조로, '에이전트 = 배포 가능한 패키지'라는 관점을 Docker Desktop 기본 탑재라는 도달률과 함께 싣는다.

### Docker Agent — YAML 선언형 멀티에이전트, OCI 레지스트리로 push·pull ⭐⭐⭐⭐ (이월 처리)

**출처**: [Docker 공식 GitHub 저장소](../records/2026-10-08-docker-agent-yaml-multi-agent-cli.md) (10/7 발표·10/8 수집, official, 교차 확인 1 — HN 151pt)

- **내용**: `docker` CLI 플러그인(`docker agent`) — 코드 없이 YAML로 에이전트를 정의하고, 전문화된 에이전트들이 작업을 자동 위임하는 멀티에이전트 오케스트레이션, 내장 도구+로컬·원격·Docker 기반 MCP 서버 연결 제공. think·todo·memory 추론 보조 도구와 BM25·임베딩·하이브리드 검색·리랭킹의 RAG 내장. OpenAI·Anthropic·Gemini·Bedrock·Mistral·xAI 등 공급자 무관, 로컬 모델은 Docker Model Runner로 API 키 없이 구동. 에이전트를 OCI 레지스트리에 push해 어디서든 pull·실행. Docker Desktop 4.63+ 기본 설치, Homebrew·GitHub Releases 배포
- **축 배치**: ① YAML 선언형 정의+OCI 아티팩트 배포는 '에이전트=배포 가능한 패키지' — 이미지가 그랬던 것처럼 에이전트의 조립·유통 단위를 기존 컨테이너 인프라 위에 올리는 이식. 8/10 [Docker Sandboxes](archive/frameworks-overview-archive.md#2026년-8월-13차-업데이트-claude-code-auto-mode-기본값-전환--승인-피로-해결과-에이전트-자율성-가속)(격리)와 결합하면 작성→격리→배포의 Docker 일원화 전략이 완성된다. ② 기본 탑재는 [26차](#2026년-10월-26차-갱신-하네스의-전층-교체와-데스크톱-도달--deepseek-harness-v02) 데스크톱 도달 경쟁의 유통 편 — 설치 마찰 없이 수백만 개발자 환경에 에이전트 런타임이 깔리는 효과. LangGraph·CrewAI 같은 코드 중심 프레임워크 대비 설정 중심 접근이라 운영·DevOps 팀의 관리 대상이 된다는 차별화. ③ MCP 채택으로 기존 200+ MCP 서버 생태를 그대로 소비 — 별도 SDK 생태를 새로 만들지 않는 선택은 [22차 Flet MCP 서버](#2026년-9월-22차-갱신-하네스의-성숙--자기-수리와-ai-친화-신뢰성의-두-방향)와 같은 '지식 공급 표준화' 흐름의 소비 편
- **관전**: OCI 공유의 실무 관행(사설 레지스트리·서명·취약점 스캔 — 에이전트 패키지의 공급망 보안), Desktop 기본 탑재의 실제 도달률·사용 전환율, Sandboxes와의 일원화 완성 속도, YAML 선언형 진영과 코드 중심(LangGraph·CrewAI)·전층 플러그인(dsh) 진영의 3구도 (신설 119)

### 27차 갱신 요약
하네스 경쟁이 조립(25차)·교체(26차)에 이어 **배포 단위**로 확장됐다 — 에이전트를 만드는 단위(YAML)와 유통하는 단위(OCI)가 모두 컨테이너 관습을 따른다. 관전점: ① 에이전트 레지스트리 공유의 보안 관행 형성 ② Desktop 기본 탑재가 데스크톱 에이전트 도달률 경쟁(26차 dsh 앱·[산업 42차](industry-trends.md) Apple FDA 관문)을 어떻게 바꾸는가 ③ 격리(Sandboxes)와 배포(Agent)의 결합이 '작성→배포 일원화'의 사실상 표준이 되는지

> 💡 **교차 참조**: [산업 42차](industry-trends.md) Apple FDA 통제·[도구 31차](tools-overview.md) DGX Spark와 '로컬/데스크톱 에이전트' 축의 배포 편. OCI 배포는 [24차](#2026년-9월-24차-갱신-상시-에이전트의-제품화--지속성의-하드웨어화와-거래의-프로토콜화) OpenAI Dots의 '전용 클라우드 컴퓨터'와 대칭 — Dots가 상시 가동을 클라우드에 두었다면 Docker Agent는 실행 환경을 개발자 손안에 둔다. MCP 소비 구조는 [도구 동향](tools-overview.md) 51 AGENTS.md·플러그인 생태 논의와 '규약·확장 표준화' 축.

## 2026년 10월 28차 갱신: 하네스의 자기 개선 — 고정 모델 위의 재귀적 하네싱

27차가 에이전트의 정의·배포 단위(패키지화)를 열었다면, 28차는 하네스 경쟁의 제5축 — **개선 단위**의 등장이다. Google Cloud AI Research의 Harness²는 모델 가중치를 고정한 채 하네스 구성요소를 배포 중에 재귀적으로 다듬는 프레임워크를 오픈소스로 공개했다.

### Google Harness² — 검증기 없는 '열린 세계'에서 하네스를 재귀 개선 ⭐⭐⭐

**출처**: [MarkTechPost](../records/2026-10-19-google-harness2-recursive-agent-harnessing.md) (10/18 발행·10/19 수집, major-media, 교차 확인 2 — DAIR.AI 논문 요약)

- **내용**: 모델 가중치 변경 없이 하네스를 배포 중 개선하는 재귀적 에이전트 하네싱 프레임워크(v0.1.0 — Linux·Python 3.12~3.13, 모델 호출은 Vertex AI). 대상은 정답 검증기가 없는 '열린 세계' 환경 — 대부분의 자기개선 기법이 레이블·테스트 케이스를 전제한다는 지적에서 출발. 편집 가능 8개 구성요소(시스템 프롬프트·가드레일·메모리·도구 안내·서브에이전트·스킬·스크립트·플러그인/미들웨어)는 각각 파일로 마운트. 작업 단위 재귀는 '제안–탐침–조합' — 기본 하네스로 1회 실행 후 편집기가 '불변' 후보(계획·도구 사용 등 일반적 실패 겨냥)와 '도메인' 후보(해당 도메인 지식 겨냥) 2개를 만들고, 두 후보를 같은 작업에 돌려 궤적을 비교해 관찰된 행동으로 뒷받침되는 수정만 채택. 리플렉터가 채택된 하네스와 교훈을 EXPERIENCE.md로 경험 라이브러리에 저장해 다음 제안에 활용(라이브러리 제거 시 WorkBuddy 77.5→74.4 하락 — 라이브러리 기여 실측). 1회 개선만으로 4개 모델·하네스 조합이 3개 벤치마크 모두 향상 — 최대 OpenCode+GLM-5 WorkBuddy-Bench 64.2→75.7(+11.5), 최소 Codex+GLM-5 JobBench 23.6→24.8(+1.2)
- **축 배치**: ① 25차(조립·판단 계층 편입)·26차(전층 교체)·27차(배포)에 이은 **'자기 개선' 축** — 하네스가 정적 산출물에서 배포 후에도 스스로 다듬어지는 자산으로 전환. 62 OpenClaw 원자적 업데이트(운영편)·[research 23차](research-overview.md) RRSI 개선 루프 정규화(학습편)와 같은 축의 하네스 파일 구현. ② '모델은 그대로, 하네스만 고친다'는 구조가 [산업 48차](industry-trends.md) 나델라 모델-하네스 분리 원칙·[모델 44차](models-overview.md) LFM2.5 '하네스 내 RL'과 같은 축의 연구 버전 — 성능 개선의 소재가 가중치에서 주변 파일로 이동하는 실측(+11.5점을 모델 교체 없이 획득). ③ EXPERIENCE.md는 AGENTS.md·SKILL.md(51 '지시 표준화')와 같은 마크다운 규약 계열의 경험 편 — 하네스의 교훈이 사람이 읽는 파일로 축적·재사용되는 구조
- **관전(숙제 신설 160)**: ① 반복 개선 단계의 수렴·한계(논문 실측은 1회 개선) ② 경험 라이브러리의 오염·사용자 과적합 경계 ③ Vertex AI 종속 해소·로컬 모델 지원 ④ dsh·OpenCode 등 타 하네스로의 이식·'모델 고정·하네스 개선'의 TCO(⑰) 실측 (62·[research 23차](research-overview.md)와 통합 관전)

### 28차 갱신 요약
하네스 경쟁의 축이 조립(25차)·교체(26차)·배포(27차)에 이어 **개선**으로 확장됐다 — 같은 모델이라도 하네스가 스스로 다듬어지면 점수가 오른다는 실측(+1.2~+11.5점)과, 개선의 근거가 EXPERIENCE.md 같은 사람이 읽는 파일로 축적된다는 설계. 관전점: ① 열린 세계(검증기 부재) 평가의 방법론 ② 개선 루프의 사용자 과적합 경계 ③ '모델 고정·하네스 개선'이 모델 교체 대비 TCO(⑰)에서 어디에 놓이는가

> 💡 **교차 참조**: [산업 48차](industry-trends.md) 모델-하네스 분리·[모델 44차](models-overview.md) LFM2.5 하네스 내 RL과 같은 축의 연구 편 — 성능 개선 소재의 이동(가중치→하네스). EXPERIENCE.md·스킬·도구 안내의 파일 마운트 구조는 [도구 동향](tools-overview.md) 51 AGENTS.md·152 CLiF 스킬 축과 '규약 파일' 표준화. 자기개선 루프는 [research 23차](research-overview.md) RRSI·62 OpenClaw 자기유지와 개선 루프 축.

## 2026년 10월 29차 갱신: 내구성의 공통 계층 — 하네스를 고치지 않고 감싸다

28차가 하네스의 자기 개선(제5축)이었다면, 29차는 내구성이 하네스 경쟁과 무관한 공통 계층으로 분리된 갱신이다. Vercel이 기존 하네스를 수정 없이 감싸 크래시·타임아웃에도 세션을 살리는 durable-harness를 오픈소스로 공개했다. 이월 처리 1건.

### Vercel durable-harness — 기존 하네스를 감싸는 내구성 계층, 큐 기반 재개·토큰 이중 과금 방지 ⭐⭐⭐ (이월 처리)

**출처**: [MarkTechPost](../records/2026-10-22-vercel-durable-harness-crash-proof-agents.md) (10/21 발행·10/22 수집, major-media, 교차 확인 2 — Vercel 공식 블로그)

- **내용**: npm 패키지(0.0.x·Apache-2.0) — Pi·OpenCode·fx·Claude Code·Codex 5종 어댑터로 기존 하네스를 변경 없이 래핑. 문제의식: 하네스는 메모리에 세션을 든 장기 실행 프로세스라 클라우드에서는 호출 완료 추적이 안 돼 한 턴 실패·네트워크 오류 시 작업 상실. 해결: 모델·도구 호출 전 '의도', 완료 후 '결과'를 턴 단계 내구성 로그에 기록, 각 턴은 Vercel Queues 메시지로 뒷받침 — 함수가 죽으면 큐가 새 함수에 턴을 넘기고 로그를 읽어 이어감. 완료된 호출은 로그에서 읽으므로 **토큰 이중 과금 방지**. 도구 멱등성을 개발자가 명시 — 조회류 `replay: 'safe'`(재실행 가능), 환불류 `replay: 'never'`(두 번 실행 차단·모델에 '이미 일어났을 수 있음' 통보). 실행 기반: Vercel Functions·Queues, Node.js 22 이상·Postgres, 또는 노트북 로컬 파일
- **한계**: API 실험적 0.0.x. Claude Code·Codex는 셀프호스팅에서도 **Vercel Sandbox에서만 실행** — 오픈소스이면서 플랫폼 고착을 유도하는 구조. 지연·처리량 벤치마크 미공개, 복구 주장 전부 자체 보고
- **축 배치 ① (내구성의 분리 완성)**: 25차 Pi Durable이 단일 하네스의 분리였다면 durable-harness는 **하네스 공통의 외부 계층** — 조립(25차)·교체(26차)·배포(27차)·개선(28차)과 직교하는 지점에 내구성을 놓음. [산업 42차](industry-trends.md) Restate가 내구성 실행 엔진의 상용 편이라면 이쪽은 오픈소스 래핑 편. DB·워크플로 엔진의 write-ahead log·durable execution 개념을 에이전트 루프로 이식
- **축 배치 ② (부작용 관리의 제도화)**: `replay: safe/never` 선언은 도구 호출의 멱등성을 프레임워크가 강제하는 구조 — 에이전트의 부작용 관리가 관례에서 계약으로. 83 폭주·[도구 36차](tools-overview.md) SPACE '비밀값 게스트 밖 주입'과 같은 '부작용의 위치' 축의 이중 실행 방지 편
- **축 배치 ③ (상주화의 클라우드 완결)**: 코딩 에이전트가 노트북에서 클라우드 백그라운드로 이동하는 흐름([도구 34차](tools-overview.md) OpenCode 2.0·139 Codex 데몬)에서 '내구성'이 새 인프라 경쟁 포인트로 — Temporal·Inngest 등 기존 durable execution 업체와 Vercel이 에이전트 시장에서 겹치기 시작
- **관전(숙제 신설 172)**: ① 지연·처리량 오버헤드의 독립 실측(자체 보고 한계) ② Vercel Sandbox 종속 완화 여부(타 클라우드·완전 셀프호스팅 경로) ③ replay 멱등성 선언의 관행화·Temporal·Restate와의 귀결 ④ 0.0.x API 안정화·어댑터 확장 속도

### 29차 갱신 요약
하네스 경쟁의 축에 '내구성의 공통화'가 더해졌다 — Vercel durable-harness가 Pi·OpenCode·fx·Claude Code·Codex를 수정 없이 감싸 턴 단계 내구성 로그·큐 기반 재개·토큰 이중 과금 방지·replay safe/never 멱등성 명시를 제공한다. 클라우드 상시 코딩 에이전트의 크래시 복구가 인프라 경쟁 포인트가 된 29차다.

> 💡 **교차 참조**: 25차 Pi Durable·[산업 42차](industry-trends.md) Restate와 내구성 실행 축, [도구 34차](tools-overview.md) OpenCode 2.0·139 Codex 데몬과 상주화 축, 83 폭주·[도구 36차](tools-overview.md) SPACE와 부작용·비밀값 축에서 교차. 관전점(숙제 신설 172): 오버헤드 실측·Sandbox 종속 완화·멱등성 관행화·안정화

## 2026년 10월 30차 갱신: 격리의 런타임 — 커널 정책 강제와 형식 검증된 권한 변경

29차가 내구성의 공통 계층이었다면, 30차는 격리가 같은 구조 — 하네스와 무관한 실행 계층 — 로 완성된 갱신이다. NVIDIA가 자율 에이전트 무리용 런타임 OpenShell을 오픈소스로 공개했다. 에이전트별 접근 대상을 정책으로 선언하면 커널 계측으로 강제하고, 정책 변경은 형식 검증으로 사전 점검한다. 이월 처리 1건.

### NVIDIA OpenShell — 자율 에이전트 무리의 안전·프라이빗 런타임, 커널 계측 정책 강제·정책 변경 형식 검증 ⭐⭐⭐⭐ (이월 처리)

**출처**: [GitHub (NVIDIA/OpenShell)](../records/2026-10-23-nvidia-openshell-0-1-agent-runtime.md) (10/22 발행·10/23 수집, official, 교차 확인 1 — HN 250pt·130댓글, 스타 약 1.77만·포크 1.8천)

- **내용**: 자율 AI 에이전트 무리(fleet)용 안전·프라이빗 런타임(Apache-2.0, 0.1.x — 안정 릴리스 주기·새 격리 프리미티브·확장 인터페이스 도입). 통제 3층: ① 각 에이전트는 격리 샌드박스에서 실행, 커널 계측으로 모든 파일 접근·시스템 콜에 정책 적용, 네트워크 연결은 샌드박스 밖으로 나가기 전 정책 검사 ② 에이전트는 실제 자격 증명을 보지 못하고 OpenShell이 승인된 엔드포인트로 가는 요청에만 이를 덧붙임 ③ 정책 변경은 승인 전 형식 검증으로 '새 호스트에 자격 증명을 들고 접근'하는 등 위험한 신규 권한을 잡아 사람 검토 대기. Linux·Apple Silicon macOS·WSL 2(실험)·Docker·Podman·호스트 가상화에서 동작, 빠른 시작 가이드는 무료 OpenRouter 모델로 OpenCode를 실행하는 예제
- **축 배치 ① (격리의 독립 계층화)**: 90 Open Agent Safety Platform이 제도·조직 축이라면 OpenShell은 그 **런타임 편** — 하네스 경쟁의 5축(조립 25차·교체 26차·배포 27차·개선 28차·내구성 29차)과 직교하는 지점에 격리가 놓인다. 에이전트 무리 운영 시대의 실행 환경 보안이 하네스·모델과 분리된 독립 계층으로 자리 잡는 흐름의 오픈소스 완성편. [도구 36차](tools-overview.md) Perplexity SPACE(microVM·비밀값 게스트 밖 주입)·29차 Vercel Sandbox 종속·E2B 등 상용 격리와 경쟁하는 셀프호스팅형 대안
- **축 배치 ② (정책 변경의 형식 검증)**: 런타임 강제에 더해 **정책 diff를 증명기로 사전 점검**해 위험 변경만 사람 검토로 넘기는 구조 — '무엇을 승인할지'의 부담을 전수 검토에서 위험 신규 권한으로 좁히는 휴먼 인 더 루프 설계. 같은 주 [Anthropic의 어셈블리 수준 형식 검증](../records/2026-10-24-anthropic-llm-formal-verification-100-libraries.md)(오픈소스 라이브러리 123개·research 28차 예정)과 '형식 검증의 실용화'가 겹침 — 검증 대상이 코드(버그 부재 증명)와 권한 변경(위험 권한 탐지)으로 분화하는 국면
- **축 배치 ③ (칩 벤더의 에이전트 스택 수직화)**: '에이전트는 파일·패키지·API·자격 증명을 쓸 수 있을 때 가장 유용하다'는 문제 정의에서 출발 — 능력 부여와 무제한 접근 차단의 양립. NVIDIA의 에이전트 스택 수직화(모델 [모델 47차](models-overview.md) Nemotron·오케스트레이터 Run:ai·안전 90 플랫폼·이제 런타임)의 최하층 편. 자격 증명 '보지 않고 대신 주입'은 같은 날 출시된 [1Password for Agents](../records/2026-10-23-1password-for-agents-credential-delegation.md)(tool 39차 예정)와 같은 **credential brokering 패턴의 인프라 버전** — 126 개인 CFO 유출·[도구 36차](tools-overview.md) SPACE와 '비밀값의 위치' 축 교차
- **관전(숙제 신설 173)**: ① 90 안전 플랫폼과의 통합 구조·비-엔비디아 하드웨어 이식 여부 ② 정책 형식 검증의 오탐률·사람 검토 부담 실측 ③ SPACE·Vercel Sandbox·E2B와의 격리 시장 경쟁 귀결(오픈소스 셀프호스팅 vs 관리형) ④ 커널 계측의 성능 오버헤드 독립 실측

### 30차 갱신 요약
하네스 바깥의 공통 계층에 격리가 합류했다 — NVIDIA OpenShell(0.1.x·Apache-2.0)이 커널 계측 정책 강제·자격 증명 비노출 주입·정책 변경 형식 검증을 한 런타임에 담으며, 90 Open Agent Safety Platform의 런타임 편이자 칩 벤더 에이전트 스택의 최하층으로 놓였다. 내구성(29차)에 이어 격리가 인프라 경쟁 포인트가 된 30차다.

> 💡 **교차 참조**: 90 Open Agent Safety Platform(제도 편)과 격리 축 통합, [도구 36차](tools-overview.md) SPACE·[research 25차](research-overview.md) 인터넷 차단과 격리·비밀값 축, [1Password for Agents](../records/2026-10-23-1password-for-agents-credential-delegation.md)(tool 39차 예정)와 credential brokering 축, [모델 47차](models-overview.md) Nemotron·Run:ai와 NVIDIA 수직화 축에서 교차. 관전점(숙제 신설 173): 플랫폼 통합·검증 오탐·시장 경쟁 귀결·오버헤드 실측

## 2026년 10월 31차 갱신: 조정의 프롬프트화 — 오케스트레이터 없는 1,024개 에이전트 무리

30차가 격리를 하네스와 독립된 실행 계층으로 완성했다면, 31차는 조정(coordination)의 위상을 다시 여는 갱신이다. Microsoft Research가 중앙 오케스트레이터 없이 최대 1,024개 코딩 에이전트가 스스로 하위 작업을 선점·공유·병합하는 분산 하네스 Agensh를 MIT 라이선스로 공개했다 — 조정 로직이 런타임 코드가 아니라 프롬프트 안에 있다. 이월 처리 1건.

### Microsoft Agensh — 오케스트레이터 없는 분산 멀티에이전트 하네스, 최대 1,024개 에이전트 ⭐⭐⭐ (이월 처리)

**출처**: [MarkTechPost](../records/2026-10-26-microsoft-agensh-1024-agent-harness.md) (10/24 발행·10/26 수집, major-media, 교차 확인 2 — microsoft/Agensh 공식 GitHub README)

- **내용**: 대규모 코딩 에이전트 팀용 분산형 하네스(MIT). 모든 워커가 같은 5단계 루프를 비동기로 반복 — 목표·동료 진행·메시지 읽기 → CLAIM으로 하위 작업 선점(겹치면 DM 조정) → 도구 작업·수락 기준 검증 → 공유 저장소 병합. Gitea(공유 Git 작업공간)·Mattermost(팀 채널·DM)·DeLM 유래 공유 컨텍스트 보드(OBSERVED·FACT·FAIL·CLAIM·PATCH_SUMMARY 타입 노트)가 인프라를 맡고, 루프 자체는 프롬프트에 존재(실험은 GitHub Copilot CLI를 단일 에이전트 하네스로 사용, 어댑터로 Claude Code 등 교체 가능 주장). ProgramBench 최난 5과제(FFmpeg·gromacs·pandoc·PHP-src·ctags) 평균 최종 테스트 통과율(GPT-5.6-sol): 1개 19.31%→8개 20.68%→32개 26.52%→128개 28.78%, pandoc 단일 과제는 1,024개 55.06%(README 추가의 GPT-6.1-sol 32개 79.59%는 v1 논문 밖 수치). 규모별 창발: 8개 인터페이스 합의→32개 상호 리뷰·반례에 따른 승인 철회→128개 신뢰 리뷰어 재사용·통합 프로토콜 표준화→1,024개 일부 워커의 통합자 역할·동료 실패 복구 — 하드코딩된 역할 없음
- **축 배치 ① (하네스 축의 '조직 위상' 편)**: 조립(25차)·교체(26차)·배포(27차)·개선(28차)·내구성(29차)·격리(30차)에 이어 '누가 일을 나누는가'의 축 — Claude Code 에이전트 팀·Codex 서브에이전트·Copilot fleet·Kimi Agent Swarm이 모두 오케스트레이터-워커(리드+서브에이전트) 구조인 상황에서 반대 방향(탈중앙)의 정량 실증. 단, 1→8개 +1.37p·128개 평균 28.78%의 낮은 한계 수익과 토큰 비용 선형 이상 증가는 도입 관문이 비용 대비 속도임을 스스로 보여줌
- **축 배치 ② (조정 루프의 프롬프트 내재화)**: 28차 Harness²가 하네스 구성요소 8종을 파일+프롬프트로 재귀 개선했다면, Agensh는 조정 로직 자체(선점·조정·병합)를 프롬프트에 두고 사람 개발 조직의 도구(Git·채팅·컨텍스트 보드)를 인프라로 그대로 재사용 — 하네스-모델-런타임의 느슨한 결합. Microsoft의 제품 편 MAF(관리형 오케스트레이션)와 리서치 편(탈중앙)이 같은 회사에서 양립하는 구도
- **축 배치 ③ (창발의 관측)**: 규모별 역할 분화 관찰은 연구진 자체 궤적 분석(재현 필요)이지만 Docker Compose 재현 가이드를 동반해 외부 검증 장벽은 낮음 — [research 28차](research-overview.md) MIT 에이전트 놀이(자기주도 경험의 창발)와 '규모·경험이 만드는 창발' 축 교차
- **관전(숙제 신설 182)**: ① 19.31→28.78%·pandoc 55.06% 수치의 독립 재현(Docker Compose 가이드 경유) ② 창발 역할 분화의 재현 가능성(자체 분석 한계 해소) ③ 1→8개 +1.37p 낮은 한계 수익 vs 토큰 비용 선형 이상의 비용-속도 판정 실측 ④ 리드+서브에이전트 주류의 응답 — 하이브리드(부분 탈중앙) 구조 등장 여부

### 31차 갱신 요약
조정이 인프라 문제에서 프롬프트 문제로 옮겨졌다 — Agensh(MIT)가 오케스트레이터 없이 CLAIM 선점·공유 Git 병합 루프를 프롬프트에 두고 1,024개 에이전트까지 규모 실험(1개 19.31%→128개 28.78%·규모별 창발 역할 분화)을 공개하며, 중앙집중 주류에 대한 첫 대규모 반대편 실증 데이터를 제공했다. 하네스 축에 '조직 위상'이 합류한 31차다.

> 💡 **교차 참조**: [research 28차](research-overview.md) MIT 에이전트 놀이·창발 축, 28차 Harness²(프롬프트 내재 개선)·25차 Pi(조립)·26차 dsh(전층 교체)와 하네스 축 연결, [모델 50차](models-overview.md) Nanbeige4.3·[도구 39차](tools-overview.md) OSS Scanner·Devin 플러그인과 같은 날 세트. 관전점(숙제 신설 182): 독립 재현·창발 재현·비용-속도 판정·주류의 응답

---

## 2026년 11월 32차 갱신: 에이전트 접근의 관문화 — 구글 Workspace MCP 서버 강제

### 1. 구글, AI 에이전트의 Workspace 접근을 MCP 서버로 강제 ⭐⭐⭐⭐

**출처**: [TechStackUps](../records/2026-11-27-google-workspace-mcp-mandate.md) (11/26 발행·11/27 수집, community·Google 약관 원문 인용, 교차 확인 3)

- **내용**: 구글이 11/24 Workspace MCP 서버 8종 GA + API 약관에 'Workspace AI Tools Addendum' 신설. 2027-02-01부터 AI 에이전트는 Gmail·Drive·Calendar 등 접근 시 구글 MCP 서버 경유 의무화(위장 회피 명시적 금지·위반 시 접근 제거/계정 정지). 같은 날짜부터 에이전트의 REST 직접 호출은 등급 무관 'Standard' 할당량 제한. 에이전트가 아니면(정기 백업·결정적 스크립트) 영향 없음
- **데이터 규칙**: Workspace 데이터는 '활성 상태의 사용자 승인 작업' 목적으로만 처리·연결 해제 시 삭제. Google Technical Information(벡터 임베딩·메모리 인덱스·프로필·조직 그래프 포함) 보관 30일 상한, 학습·파인튜닝·평가·증류 금지 — 장기 기억 에이전트 제품을 직접 제약
- **커버리지 공백**: Docs·Slides·Tasks는 REST 준하는 수준이나 Gmail MCP는 검색·읽기·초안만 가능(발송·답장·전달은 '파트너 액세스' 필요), Drive는 파일 이동·이름 변경·공유 미지원
- **축 배치 (하네스 축의 '접근 관문' 편)**: 25~31차가 조립·교체·배포·개선·내구성·격리·조정을 밟았다면, 32차는 '누가 에이전트 접근을 문지기 하느냐' — Apple Full Disk Access(도구 42차)·월마트 Agent Gateway(산업 53차)·TechCrunch 차단 보도(45차)에 이어 플랫폼 API 전면 관문화의 최대 사례
- **관전**: ① 2027-02-01 전환 실측(개발자 마이그레이션 속도) ② 30일 보관 상한이 장기 기억 제품에 미치는 구조적 영향 ③ Gmail '파트너 액세스' 확대 여부·4주 표의 커버리지 공백 해소 ④ 타 플랫폼(Microsoft·Meta)의 유사 조항 추종

### 32차 갱신 요약
접근 계층이 표준(프로토콜)에서 관문(약관)으로 넘어갔다 — 구글이 Workspace MCP 8종 GA와 함께 에이전트의 REST 직접 접근을 차단하고 30일 데이터 상한을 단 32차다. 하네스 축에 '접근 관문'이 합류.

> 💡 **교차 참조**: [산업 53차](industry-trends.md) 월마트 Agent Gateway·45차 차단 실태 보도의 접근 관문 축, [도구 42차](tools-overview.md) Apple Full Disk Access 권한 관문과 OS-플랫폼 2중 구도, [research 28차](research-overview.md)·31차 하네스 축의 연속선. 관전점: 전환 실측·장기 기억 제약·커버리지 공백·타 플랫폼 추종

---

## 2026년 11월 33차 갱신: 태스크 단위 사고 — Antigravity의 프론티어 모델 라우팅과 셀프 호스팅

### 1. 구글 Antigravity 리더 Varun Mohan — Gemini 4 Neon·Orchestrator·/swarm·Remote Agents, 에이전트 시대의 소프트웨어 엔지니어링 ⭐⭐⭐

**출처**: [Google 공식 블로그](../records/2026-12-01-google-antigravity-varun-mohan.md) (11/30 발행·12/1 수집, official, 교차 확인 1)

- **내용**: Antigravity에 Gemini 4 Neon·Hydrogen·Carbon과 Orchestrator·/swarm·Remote Agents 등 에이전틱 기능 추가 — 데스크톱 앱·CLI·IDE 확장 전반에서 장기(long-horizon) 코딩·테스트·멀티에이전트 워크플로를 한 곳에서 실행. Mohan 본인이 Antigravity로 Antigravity를 만들고 모니터링(자체 하네스·제품 경험을 반복 개선하도록 계측). 50개 이상 개발 도구·클라우드 서비스·MCP 서버 연동, Remote Agents는 클라우드 VM에서 독립 실행 후 모바일·브라우저로 진행 확인. "긴 태스크의 모든 턴에 적합한 단일 모델은 없다" — Neon을 광역 코드베이스 실무형으로, Carbon 등이 다른 역할
- **배치 (모델 라우팅의 공식 입장화)**: 25차 Pi Codemode('계획 Opus·구현 GPT·판단 Jev' 가상 모델)의 빅테크 편 — 턴마다 적합한 모델을 라우팅하는 구조가 구글 공식 제품으로 완성. Remote Agents의 비동기 클라우드 실행은 29차 Vercel durable-harness·24차 Dots 전용 머신과 같은 상시 가동 축. 셀프 호스팅(Antigravity로 Antigravity 개선)은 28차 Harness² 재귀 개선과 같은 '하네스가 자신을 개선한다' 축
- **관전**: ① Codex·Claude Code와의 태스크 단위 개발 패러다임 경쟁 귀결 ② Remote Agents의 노트북 떠난 실행이 감독·리뷰 UX로 어떻게 회귀하는지 ③ "codebases need to be designed for agent testing" 주장의 실무 표준화

### 33차 갱신 분석: 코딩 에이전트의 3단계 이행
1. **자동완성 → 태스크 단위**: "라인 단위가 아니라 태스크 단위" 사고 전환이 코딩 도구 전반의 패러다임 — 개발자 역할이 리뷰·감독 중심으로 이동하는 [산업 위키](industry-trends.md) 인력 구조 논의와 직결
2. **단일 모델 신화의 종언**: 턴마다 모델을 바꾸는 라우팅이 공식 제품 철학으로 선언 — 34차 OpenCode 모델 혼합 오케스트레이션의 프런티어 편
3. **감독의 비동기화**: Remote Agents로 작업이 기기를 떠나고 리뷰만 돌아오는 구조 — 31차 Agensh 분산 조정·38차 Claude Duet 능동형 앱과 함께 '감독 시점'이 재설계되는 흐름

> 💡 **종합 교차 참조**: 25차 Pi Codemode·28차 Harness²·29차 durable-harness·31차 Agensh의 하네스 축 계보, [모델 위키](models-overview.md) 62차 Amazon Ergo·Mistral Clipstral과 같은 주, [도구 위키](tools-overview.md) 52차 OpenAI Dots(배포층 경쟁의 코딩 편 대응)와 교차.

### 33차 갱신 요약
Antigravity가 Gemini 4 3종과 Orchestrator·/swarm·Remote Agents로 장기 코딩·멀티에이전트 워크플로를 통합하며, "태스크 단위 사고"와 턴마다 모델 라우팅을 구글 공식 철학으로 제시한 33차다. Antigravity로 Antigravity를 만드는 셀프 호스팅 개발도 함께 기록.

## 2026년 12월 34차 갱신: 지시의 턴 경계 — 캐시를 지키며 세션 중간에 규칙을 바꾸다

### 1. Gemini API(Interactions API), 대화 중간 시스템 명령·도구 변경 프리뷰 — system_input과 프롬프트 캐시 보존 ⭐⭐⭐⭐⭐

**출처**: [Google Blog](../records/2026-12-04-gemini-mid-conversation-instructions.md) (12/3 발행·12/4 수집, official, 교차 확인 2, 중요도 ⭐⭐⭐⭐⭐ — pending 이월 항목 처리)

- **내용**: Gemini API의 Interactions API에 "대화 중간 시스템 명령·도구 변경(mid-conversation instructions)"이 프리뷰로 추가됐다. 지금까지는 시스템 명령·도구를 고치면 프롬프트 캐시가 무효화돼 모델이 전체 대화를 다시 처리했다(비용·지연 증가). 개발자 우회책이었던 사용자 메시지에 명령 심기(권위가 다르고 프롬프트 인젝션 취약)·명령 재작성(캐시 무효)을 대체한다. 어느 턴에서든 system_input 스텝(user_input 직전)을 넣으면 최상위 시스템 명령과 같은 권위로 적용되고 이전 턴의 캐시는 그대로 재사용된다. 충돌 시 더 최근 명령 우선, 각 system_input은 steps 배열에 순서대로 남아 트레이스 감사·디버깅 가능. 한 턴에 하나의 system_input(텍스트·도구 업데이트 포함)
- **배치 (하네스 축의 '지시 변경' 계층)**: 32차가 접근 관문(약관)을 다뤘다면 34차는 세션 내 지시 계층이다 — 세션 도중 권한 축소·확대 같은 에이전트 안전 제어를 API 수준에서 턴 단위로 넣을 수 있다. 모든 system_input이 기록에 남는 설계는 28차 Whiteboard·30차 OpenShell의 감사 가능성 축과 만난다. 캐시 프리픽스 불변성 유지 + 턴 경계 system_input 추가라는 구조는 29차 durable-harness의 턴 단위 의도·결과 로그와 같은 '세션의 세분화' 흐름
- **관전**: ① 경쟁 API(Anthropic·OpenAI)의 캐시 보존 중간 명령 지원 추종 여부 ② Interactions API 중심 세션 모델의 사실상 표준화 귀결 ③ LangGraph 등 에이전트 프레임워크의 system_input 개념 흡수 ④ 장기 구동 에이전트 운영비·지연 개선 실측

### 34차 갱신 분석: 지시가 정적인 시대의 끝
1. **시스템 프롬프트의 불변성 깨기**: 장기 구동 에이전트의 규칙·권한·도구를 세션 중간에 갱신하는 것이 캐시 무효라는 비용 벽 없이 가능해졌다 — 시스템 명령이 '설정'에서 '턴 경계의 이벤트'로 바뀌는 구조적 전환
2. **인젝션 방어의 정식화**: 사용자 메시지에 명령을 심는 우회책(프롬프트 인젝션 취약)이 system_input이라는 정식 채널로 대체되며, 권위 계층이 API 계층에 명시됐다

> 💡 **종합 교차 참조**: 29차 durable-harness·28차 Harness²·30차 OpenShell의 하네스 축 계보, [도구 위키](tools-overview.md) 52차 OpenAI Dots(장기 구동 소비자 에이전트가 이 기능의 1차 수혜자)와 교차, [모델 위키](models-overview.md) 62차 MiniMax M4·DeepSeek V4.1 Flash와 같은 주 세트.

### 34차 갱신 요약
Google이 Gemini Interactions API에 프롬프트 캐시를 유지한 채 대화 중간에 시스템 명령·도구를 바꾸는 system_input을 프리뷰로 공개하며, 시스템 프롬프트의 불변성이 API 설계에서 공식적으로 깨졌음을 기록한 34차다.
