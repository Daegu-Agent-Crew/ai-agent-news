# 에이전트 도구 생태계 — 2026년 7~9월 — 아카이브

> 2026-10-13 분리. 현행 문서: [../tools-overview.md](../tools-overview.md). 원본 순서 유지.

## 주요 도구

### agent-browser (Vercel)
- **상태**: 오픈소스 (Apache 2.0), 36.8k 스타
- **핵심**: Rust 네이티브 CLI, ref 기반 접근성 트리, MCP 서버 내장
- **토큰 효율**: DOM 대비 10~25배 절감 (200~400 vs 3000~5000 토큰)
- **통합**: Claude Code, Cursor, GitHub Copilot, OpenAI Codex, Google Gemini
- **링크**: <https://github.com/vercel-labs/agent-browser>

### 브라우저 자동화 경쟁 도구
- browser-use (16k 스타) — Python SDK
- Stagehand (Browserbase) — act/extract/observe/agent 4개 프리미티브
- nanobrowser (13k 스타) — Chrome 확장
- Steel Browser (7k 스타) — 오픈소스 Browser API

### MCP 생태계 확장 (2026년 6월~7월)
MCP(Model Context Protocol)가 200개 이상의 서버 구현체를 보유하며 사실상 표준 도구 프로토콜로 확립되었다. 단일 설정 라인으로 Playwright, Slack, GitHub 등을 연결할 수 있게 만들었으며, 프레임워크가 도구 통합을 자체 구현하는 대신 표준 프로토콜에 위임하는 패러다임 전환을 보여준다. ACP(Agent Communication Protocol)가 Linux Foundation 산하에서 A2A(Agent-to-Agent) 프로토콜로 통합되어, 다중 벤더 에이전트 생태계의 기반이 마련되었다.

> 🔧 **MCP 2026-07-28 스펙 업데이트**: 무상태 프로토콜 코어 전환 — `initialize/initialized` 핸드셰이크와 `Mcp-Session-Id` 헤더가 제거되고, 모든 요청이 `_meta` 필드에 자기 설명 정보를 포함하는 request/response 방식으로 변경. 일반 라운드 로빈 로드 밸런서 뒤의 어떤 인스턴스로도 요청 라우팅이 가능해져 쿠버네티스/서버리스 환경에서의 확장성이 극적으로 향상됨. 상태 유지 스트림 대신 MRTR(Multi Round-Trip Requests) 패턴으로 사용자 입력 처리. RFC 9207 발급자 검증, CIMD 기반 클라이언트 등록으로 보안 강화. 월간 5억 다운로드를 기록하는 MCP의 엔터프라이즈 확장성 확보. — [상세](../../records/2026-07-29-mcp-spec-2026-07-28-stateless-protocol.md) ⭐⭐⭐⭐⭐ (7/28)

> 💡 **교차 참조**: MCP + A2A를 함께 사용하는 조직이 단일 프로토콜 방식보다 40~60% 빠른 워크플로우 개발 속도를 보인다는 2026년 채택 트렌드 분석이 있다. 자세한 내용은 [프레임워크 동향](../frameworks-overview.md) 참조.

### 도구 라우팅 & 토큰 혁신 (2026년 7월)

### Alibaba SkillWeaver — 99% 토큰 절감
- **핵심**: '조합형 스킬 라우팅(Compositional Skill Routing)' — 복잡한 작업을 하위 단계로 분해 후 각 단계에 최적의 도구만 선택적 로드
- **기술**: Skill-Aware Decomposition(SAD) 피드백 루프 + 실행 그래프 생성
- **성과**: 토큰 사용량 99% 이상 절감, 정확도 동시 향상
- **의미**: 기업 AI가 수백~수천 개의 도구를 보유해도 비용 폭증 없이 운영 가능
- **링크**: [VentureBeat 원문](../../records/2026-07-05-alibaba-skillweaver-tool-routing.md) · [프레임워크 분석](../../records/2026-07-03-alibaba-skillweaver-token-routing.md)

> 💡 **교차 참조**: SkillWeaver는 [프레임워크 동향](../frameworks-overview.md)의 그래프 기반 오케스트레이션 패러다임과 연결된다. 도구 선택을 그래프 노드-엣지로 모델링하는 접근은 Google ADK Go 2.0 및 LangGraph와 같은 맥락. [AutoTool 연구](../research-overview.md)도 유사한 도구 선택 최적화를 다룬다.

## 코딩 & 개발 도구 (2026년 7월)

### ZCode (Z.ai) — GLM-5.2 전용 에이전트 개발 환경
- **상태**: 무료 데스크톱 앱 (macOS/Windows/Linux)
- **핵심**: '에이전트 우선(agent-first)' 개발 — 채팅 사이드바가 아닌, 결과를 설명하면 에이전트가 계획·편집·검사·반복 수행
- **특징**: WeChat·Feishu·Telegram 원격 제어, GLM-5.2에 최적화
- **비용**: 경쟁사(Cursor, Claude Code) 대비 최대 82% 저렴한 API 가격
- **링크**: [VentureBeat 원문](../../records/2026-07-03-zai-zcode-agentic-dev-environment.md)

### BNB Agent Studio — 블록체인 AI 에이전트
- **개발**: BNB Chain × AWS 협업
- **핵심**: 15분 만에 자체 월렛을 갖춘 자율형 온체인 AI 에이전트 생성·배포
- **적용**: 온체인 거래 자동화, 디지털 자산 관리, DeFi
- **의미**: 블록체인 + AI 에이전트 융합이 상용화 단계 진입
- **링크**: [Forbes 원문](../../records/2026-07-03-bnb-agent-studio.md)

### 10 Modern Agentic Tools (2026 개발자 탐색 목록)
2026년 개발자가 주목할 10가지 도구 카테고리가 정리되었다 ([원문](../../records/2026-07-05-modern-agentic-tools.md)). 핵심 전환은 **단순 명령 실행 도구 → 협력적 에이전트 도구**:
- 도구 간 전환, 반복 명령, API 연결 관리를 자동화하는 통합 에이전트 도구가 부상
- 개발 워크플로우 전체를 조율하는 메타 도구(Meta-tool) 개념 등장

## 미디어 & 광고 도구 (2026년 7월)

### Warner Bros Discovery × AWS — 에이전트 광고 최적화 플랫폼
- **상태**: 상용 운영 중 (2026-07 발표)
- **핵심**: 선형·디지털 채널 통합 AI 에이전트 광고 기술 — 지능형 계획, 동적 예측, 실시간 최적화, 폐쇄 루프 측정을 자율 수행
- **기반 기술**: Amazon Bedrock AgentCore (에이전트 구축·운영), SageMaker (맞춤형 ML), S3 + Apache Iceberg (데이터 레이크), ECS (애플리케이션 호스팅)
- **에이전트 특징**: 캠페인별 지속적 자기 학습 — 결과를 바탕으로 구매자·판매자 양측 최적화. 유연한 타겟팅으로 선형·디지털 채널에서 브랜드·청중 세그먼트 조준.
- **의미**: 미디어 업계 최초 대규모 end-to-end 에이전트 광고 상용화. 전통적 분할 광고 워크플로우를 자율 최적화 시스템으로 전환.
- **링크**: [AWS Press Room 원문](../../records/2026-07-09-warner-bros-agentic-ai-advertising.md)

> 💡 **교차 참조**: AWS Bedrock AgentCore 기반 구축 사례로, [CRN Top 10](#aws-bedrock-agentcore)의 AgentCore를 미디어 도메인에 적용한 선례. [산업 동향](../industry-trends.md)의 미디어 광고 산업 에이전트 전환 섹션과 연결.

## 전문 도메인 도구 (2026년 7월)

### EmulatRx (Weill Cornell Medicine) — 의료 임상 시험 설계 다중 에이전트
- **상태**: Nature Communications 게재 (2026-07-07), 상업화 진행 중
- **핵심**: 5개 전문 AI 에이전트가 협력하여 임상 시험 설계를 가속화하는 다중 에이전트 시스템
- **에이전트 구성**: 감독자(조정) → 시험 설계자(구조 개요) → 정보학자(EHR 쿼리) → 의사(의학적 타당성) → 통계학자(성과 추정)
- **기술**: '타겟 시험 모방(target trial emulation)' — 무작위 대조 시험의 핵심 기능을 일상 치료 데이터에 적용
- **의미**: 임상 시험 설계의 시간과 비용을 획기적으로 단축; 노인·다병 환자 등 기존 시험에서 누락된 인구집단 포함 가능
- **HITL**: 인간 전문가가 에이전트 작업을 모니터링하고 개입하여 교정 → 시스템이 실수 반복 감소
- **링크**: [Weill Cornell 원문](../../records/2026-07-08-weill-cornell-clinical-trial.md) · [Nature Communications 논문](https://www.nature.com/articles/s41467-026-74501-2)

> 💡 **교차 참조**: EmulatRx의 다중 전문 에이전트 구조는 [Google ADK 2.0](../frameworks-overview.md)의 결정론적 워크플로우 + 전문 에이전트 호출 모델과 같은 패러다임이다. 감독자 에이전트가 워크플로우를 관리하고 결과를 통합하는 구조는 ADK 2.0의 그래프 런타임과 유사하다. Berkeley의 [데이터 시스템 재설계 연구](../research-overview.md)도 에이전트가 대량으로 데이터를 쿼리하는 패턴(에이전트 추측)을 예측하는데, EmulatRx의 정보학자 에이전트가 그 선례를 보여준다.

## 엔터프라이즈 에이전트 제품 (CRN 2026 상반기 Top 10)
CRN이 선정한 2026년 상반기 핵심 AI 에이전트 제품 10선 ([원문](../../records/2026-07-05-crn-top-agentic-ai-products.md)). 기업용 에이전트 시장이 상용화 단계에 진입했음을 보여주는 지표:

### AWS Bedrock AgentCore
- **핵심**: 프레임워크·모델·프로토콜 무관한 대규모 에이전트 운영 플랫폼. 보안 내장, AgentCore Web Search, Bedrock Managed Knowledge Base 추가
- **의미**: 개발자가 에이전트 역할(모델·도구·지침)을 선언하면 오케스트레이션 루프, 도구 실행, 메모리 관리, 오류 복구를 자동 처리
- **링크**: <https://aws.amazon.com/bedrock/agentcore/>

### Cisco Cloud Control
- **핵심**: 네트워킹·보안·컴퓨팅·관찰성·협업을 단일 안전 환경에서 통합. 자연어로 에이전트·애플리케이션 구축
- **의미**: 다중 도메인 에이전트 시스템의 복잡성 해결 — 인간과 AI 에이전트가 협업하여 IT 인프라 관리

### Databricks Genie One
- **핵심**: 마케팅·재무·영업 등 비즈니스 팀을 위한 협업 에이전트. Genie Ontology 실시간 컨텍스트 레이어 기반
- **의미**: 비기술직 사용자도 데이터 기반 자동화·오케스트레이션 가능

### Dell Deskside Agentic AI
- **핵심**: 현지 인프라에서 에이전트 워크플로우 배포·확장. 클라우드 전용 접근의 비용·지연·데이터 주권 제약 해결
- **의미**: 온프레미스 에이전트 배포 수요 존재 확인

> 💡 **교차 참조**: 이 제품들은 [프레임워크 동향](../frameworks-overview.md)의 '엔터프라이즈 플랫폼 vs 오픈소스 SDK' 이원화에서 관리형 엔터프라이즈 플랫폼에 해당한다. AWS Bedrock AgentCore는 [산업 동향](../industry-trends.md)의 클라우드 플랫폼 경쟁과도 연결된다. AlphaCorp 분석에서 TCO가 핵심 기준으로 부상한 것도 이러한 엔터프라이즈 제품들의 비용 구조와 직결된다.

## 음성 & 대화 도구 (2026년 7월)

### GPT-Live (OpenAI) — 풀-덱스 음성 대화 모델

**출처**: [OpenAI — Introducing GPT-Live](../../records/2026-07-13-introducing-gpt-live.md) ⭐⭐⭐⭐

- **발표**: 2026년 7월 8일
- **핵심**: **풀-덱스 아키텍처** — 동시에 듣고 말할 수 있는 음성 모델. 기존 턴 기반(STT→LLM→TTS 3단계)의 근본적 한계 해결
- **버전**: GPT-Live-1, GPT-Live-1 mini — ChatGPT 사용자 전역에 순차 출시, API 도입 예정
- **배후 모델**: GPT-5.5 사용, 새로운 프론티어 모델 출시 시 지속 업데이트
- **자연스러움**: "mhmm"/"yeah" 등 백채널, 빠른 주고받기, 생각 시간 확보 가능
- **에이전트 위임**: 웹 검색·추론·복잡한 작업을 배후 프론티어 모델에 위임하면서도 대화 흐름 유지
- **의미**: AI 음성 상호작용이 턴 기반에서 **지속적 대화**로 전환. 고객 서비스, 교육, 엔터테인먼트 등 실시간 상호작용 분야 AI 채택 급증 예상

> 💡 **교차 참조**: GPT-Live의 풀-덱스 아키텍처는 [모델 동향](../models-overview.md)의 GPT-5.6 Ultra(병렬 에이전트)와 같은 방향성 — 단일 스레드에서 **동시 다중 처리**로 전환. 배후 모델에 작업을 위임하면서 대화를 유지하는 패턴은 [프레임워크 동향](../frameworks-overview.md)의 ADK 2.0 결정론적+자율 하이브리드 모델과 유사하다.

## 생산성 에이전트 도구 (2026년 7월)

### ChatGPT Work (OpenAI) — 야심찬 프로젝트를 위한 AI 에이전트

**출처**: [OpenAI — ChatGPT for Your Most Ambitious Work](../../records/2026-07-13-chatgpt-for-your-most-ambitious-work.md) ⭐⭐⭐⭐⭐

- **발표**: 2026년 7월 9일
- **핵심**: ChatGPT 내 에이전트 — 앱·워크플로우에서 정보를 수집하여 시트, 슬라이드, 문서, 웹 앱 등 **완성된 자료**를 생성
- **기반 모델**: GPT-5.6 — 다단계 작업 추론 및 템플릿/참조 파일 기반 자료 생성에서 최첨단 성능
- **주요 능력**:
  - 복잡한 프로젝트를 단계별로 분해하여 독립적 완료, 수 시간 지속
  - 단일 요청으로 전체 워크플로우 처리 (예: 고객 조사 → 캠페인 브리프 → 마케팅 자산 → 시장별 조정)
  - 예약된 작업으로 사용자 부재 시에도 프로젝트 진행 (Teams/Slack 메시지 → 문서/슬라이드 변환)
  - 내장 Codex 기술 — 웹/모바일/데스크톱에서 실제 업무 수행, 주당 500만 명 사용
- **초기 성과**: OpenAI 내부 영업팀 — 발견 대화를 24시간 내 POC로 전환 (기존 수주 소요). 재무팀 — 월간 마감·예측을 며칠에서 시간으로 단축
- **의미**: AI가 단순 대화 도구에서 **복잡한 프로젝트의 협업 파트너**로 진화하는 결정적 사례. 인간의 창의성과 AI의 실행력이 결합되는 새로운 협업 패러다임

> 💡 **교차 참조**: ChatGPT Work의 배후 모델인 GPT-5.6은 [모델 동향](../models-overview.md)에서 Microsoft 365 Copilot에도 탑재되었다. 같은 모델이 엔터프라이즈 생산성 도구(M365)와 소비자/프로 에이전트(ChatGPT Work) 양쪽에 배포되며, OpenAI의 **양면 공략 전략**을 보여준다. Codex 통합은 [코딩 도구](#zcode-zai--glm-52-전용-에이전트-개발-환경) 생태계와도 연결된다.

## 컴퓨터 사용 에이전트 (2026년 7월)

### Claude Computer Use (Anthropic) — AI가 컴퓨터를 직접 조작하다

**출처**: [Anthropic — Claude 3.5 Sonnet Computer Use](../../records/2026-07-15-anthropic-claude-computer-use.md) ⭐⭐⭐⭐

- **발표**: 2026년 7월 10일
- **핵심**: Claude 3.5 Sonnet에 **컴퓨터 사용 기능** 추가 — AI 에이전트가 웹 브라우저 조작, 문서 작성, 데이터 분석 등 실제 컴퓨터 작업을 자율 수행
- **기술 메커니즘**:
  - 실시간 화면 캡처 + 텍스트 인식 결합 → 화면을 '보고' 이해
  - 마우스·키보드 입력 시뮬레이션 → 실제 프로그램 조작
  - **의도 추론 능력**: 사용자 의도 파악 → 맞춤 조작 수행
  - 오류 자동 복구 메커니즘 내장
- **적용**: 반복 업무 자동화, 고도화된 고객 서비스, 데이터 입력·처리, 보고서 생성
- **안전성**: 철저한 테스트 후 점진적 롤아웃, 사용자 피드백 수집 중
- **의미**: AI가 단순 대화를 넘어 **실제 디지털 작업을 수행**하는 단계 진입. 업무 자동화의 새로운 시대 개막.

> 💡 **교차 참조**: Claude Computer Use는 브라우저 자동화(agent-browser, browser-use 등)의 상위 개념으로, 웹 브라우저뿐 아니라 운영체제 전체를 조작 대상으로 삼는다. [프레임워크 동향](../frameworks-overview.md)의 Claude Agent SDK와 자연스럽게 통합되며, MCP 생태계의 도구 호출과 보완적이다. Meta Muse Spark 1.1([모델 동향](../models-overview.md))의 컴퓨터 사용 능력과 경쟁하는 동일 트렌드. 개인정보·데이터 보안 규제 논의가 [산업 동향](../industry-trends.md)에서 부각될 것.

## 엔터프라이즈 에이전트 플랫폼 (2026년 7월)

### Microsoft Azure AI Agent Service — 비즈니스 자동화의 새로운 전선

**출처**: [Microsoft — AI Agents at Work](../../records/2026-07-17-microsoft-azure-ai-agents-work-business-automation.md) ⭐⭐⭐⭐

- **발표**: 2026년 7월 16일
- **핵심**: Azure AI Agent Service + Microsoft 365 Copilot 통합으로 기업용 에이전트 자동화 생태계 구축
- **주요 기능**:
  - **코드 우선 환경**: GitHub·VS Code 통합으로 안전하고 상태 유지 자율 에이전트 구축
  - **간소화된 함수 호출**: 기존 수백 줄 코드 → 몇 줄로 처리 (클라이언트 측 함수 호출 지원)
  - **다중 에이전트 환경**: 여러 전문 에이전트가 협력하여 복잡한 작업 완료
  - **Microsoft 365 Copilot**: Fort 500 기업 70% 이미 도입 — 이메일 검토 등 반복 업무 자동화
  - **Copilot Studio**: 자연어 인터페이스 기반 에이전트 빌더 (비개발자도 구축 가능)
  - **Microsoft 365 Agents SDK**: 채널 간 에이전트 배포 SDK
- **고객 사례**: Cineplex — 고객 서비스 요청 처리 시간 15분 → 30초 단축; Fujitsu 등 대규모 도입
- **에이전트 유형 전망**: 개인 비서, 비즈니스 프로세스 에이전트, 조직 간 에이전트가 협업하는 차세대 등장 예상
- **의미**: 기업 AI가 단순 대화에서 벗어나 **실제 비즈니스 프로세스 자동화**로 전환. 개발자·비개발자 양쪽을 아우르는 도구로 시장 폭 확대

> 💡 **교차 참조**: Azure AI Agent Service의 다중 에이전트 환경은 [프레임워크 동향](../frameworks-overview.md)의 ADK 2.0 그래프 런타임 및 MAF CodeAct와 같은 오케스트레이션 패러다임이다. Copilot Studio의 자연어 빌더는 [모델 동향](../models-overview.md)의 GPT-5.6 × M365 Copilot 통합과 직결된다. ChatGPT Work([위](#chatgpt-work-openai--야심찬-프로젝트를-위한-ai-에이전트))와 마이크로소프트의 엔터프라이즈 에이전트 전략은 같은 방향성을 공유한다.

### Meta Llama Agent Framework — 상업용 오픈소스 에이전트 프레임워크

**출처**: [Meta — Llama Agent Framework Open Source](../../records/2026-07-18-meta-llama-agent-framework-open-source-commercial.md) ⭐⭐⭐⭐

- **발표**: 2026년 7월 17일
- **라이선스**: 관대한 상업용 오픈소스 (permissive commercial license)
- **핵심 구성 요소**:
  - **사전 구성 에이전트 컴포넌트**: 텍스트 생성, 데이터 분석, 도구 사용 등 일반 작업을 위한 재사용 가능한 모듈
  - **보안 샌드박싱**: 에이전트 활동을 격리하여 악의적 행위·실수로 인한 피해 최소화
  - **기업급 배포 도구**: 확장성, 모니터링, 관리 인프라 내장
- **전략**: Meta 웹 생태계(소셜 미디어, 메타버스)와 통합 가능 → 광범위한 도달
- **의미**: 대형 테크의 오픈소스 에이전트 프레임워크로 **에이전트 개발의 기술 장벽을 크게 낮춤**. 중소기업·스타트업도 강력한 에이전트 솔루션 구축 가능. 보안 샌드박싱 내장으로 기업 환경 도입 촉진

> 💡 **교차 참조**: Llama Agent Framework의 사전 구성 컴포넌트는 [프레임워크 동향](../frameworks-overview.md)의 컴포넌트 기반 조립 패러다임(LangChain × NemoClaw)과 같은 방향성이다. 보안 샌드박싱은 [도구 생태계](#docker-sandboxes--ai-코딩-에이전트를-위한-일회용-microvm-격리-환경-)의 MCP 기반 격리 패턴과 보완적. 상업용 오픈소스 전략은 [산업 동향](../industry-trends.md)의 에이전트 민주화 트렌드와 연결. 컴포넌트 재사용·표준화는 전체 에이전트 생태계의 성숙도를 높이는 핵심 요소.

## 엔터프라이즈 개발 플랫폼 (2026년 7월)

### Port AI Builder — 기업용 "Vibe Coding" 플랫폼

**출처**: [InfoWorld — Port AI Builder](../../records/2026-07-20-port-ai-builder-vibe-coding.md) ⭐⭐⭐⭐

- **발표**: 2026년 7월 20일
- **핵심**: 자연어로 에이전트 워크플로우를 생성·실행하는 기업용 "vibe coding" 플랫폼. 내장된 human-in-the-loop 검토/승인으로 품질과 통제력 유지
- **기반 아키텍처**: Port의 Agentic SDLC 플랫폼 위에 작동 — 컨텍스트 레이크, 워크플로우 오케스트레이션, 에이전트 관리, 거버넌스 제공
- **적용 분야**: SRE, DevOps, 아키텍처, 보안, AI 거버넌스, 데이터 모델링, UX 등 다양한 도메인 스킬 활용
- **의미**: "vibe coding" 개념이 소비자 도구를 넘어 **기업용 프로덕션 환경**으로 진입. 자연어 개발과 기존 툴체인(VS Code, Codex 등) 통합으로 변환 저항 최소화
- **링크**: [Port AI Builder](https://port.io/platform/port-ai-builder)

> 💡 **교차 참조**: Port AI Builder의 human-in-the-loop 거버넌스는 [프레임워크 동향](../frameworks-overview.md)의 ADK 2.0 HITL 내장화 트렌드와 일치한다. Oracle AI Agent Studio(친숙한 도구 + 기업 런타임 연결)와 같은 방향성 — pro-code와 vibe coding이 기업용 에이전트 구축의 양대 패러다임으로 부상.

### Macky AI — 첫 AI 비즈니스 컨설팅 플랫폼

**출처**: [AI News — Macky AI Consulting Platform](../../records/2026-07-20-macky-ai-business-consulting-platform.md) ⭐⭐⭐⭐

- **발표**: 2026년 7월 20일
- **핵심**: OpenAI 기반, 55개 비즈니스 카테고리를覆盖하는 프롬프트 없는 AI 컨설팅 플랫폼. 최대 3개 질문으로 원하는 결과물 생성
- **적용**: 비즈니스 프로세스 설계, 직원 채용 공고 작성, 디지털 전환 계획 등
- **타겟**: 중소기업(SME) — 전통적 컨설팅 비용 부담 없이 전문 수준의 컨설팅 접근 가능
- **의미**: AI가 단순 도구를 넘어 **비즈니스 컨설팅이라는 전문 서비스 영역**으로 진입. SME의 디지털 격차 해소에 기여
- **링크**: [Macky AI](https://macky.ai/)

> 💡 **교차 참조**: Macky AI는 [산업 동향](../industry-trends.md)의 에이전트 민주화 트렌드를 구체화한다. 비즈니스 컨설팅 자동화는 에이전트가 단순 반복 업무를 넘어 **전문 지식 영역**으로 확장됨을 시사. ChatGPT Work([위](#chatgpt-work-openai--야심찬-프로젝트를-위한-ai-에이전트))의 '복잡한 프로젝트 완수'와 방향성이 유사하되, SME를 타겟으로 한 접근이 차이점.

## 모바일 에이전트 (2026년 7월)

### Gemini Task Automation (Google) — 스마트폰에서 작동하는 첫 AI 에이전트

**출처**: [The Verge — Gemini Task Automation Hands-on](../../records/2026-07-23-gemini-task-automation-phone-agent.md) ⭐⭐⭐⭐

- **발표**: 2026년 7월 22일 정식 론칭
- **지원 기기**: 삼성 갤럭시 S26 울트라, Google 픽셀 10 프로
- **핵심**: Gemini가 스마트폰 앱을 직접 조작하여 주문·예약 등 실제 작업 수행. Uber Eats, DoorDash, Uber 등 배달·라이드쉐어 서비스 지원 (베타)
- **기술 방식**: 사람용 GUI를 추론으로 탐색 — 화면 시각 요소 이해, 앱 내비게이션 논리 유추, 자연어 지시를 단계별 UI 조작으로 변환
- **맥락 이해**: "치킨 테리야키 콤보" → 반인분 단위 인식 후 2개 추가, 비행 일정에서 출발 시간 계산 후 적절한 탑승 시간 예약
- **사용자 경험**: 백그라운드 실행, 최종 주문 승인 단계에서 사용자 개입. 전체 주문 약 9분 소요 (직접 조작보다 느림)
- **한계**: 사람용 UI 탐색의 근본적 비효율성. 구글은 MCP나 Android App Functions 같은 구조화된 접근법으로의 전환을 예상
- **의미**: 스마트폰에서 AI 에이전트가 처음으로 "진짜 일"을 하는 이정표. 발표장 데모가 아닌 실제 기기·실제 앱·실제 주문 완료

> 💡 **교차 참조**: Gemini Task Automation의 GUI 탐색 방식은 [Claude Computer Use](#claude-computer-use-anthropic--ai가-컴퓨터를-직접-조작하다)의 OS 전체 조작과 같은 패러다임이지만, 모바일에 특화되어 있다. 사람용 UI를 AI가 탐색하는 "중간 단계" 해결책이라는 점에서 MCP 생태계(본 문서 상단)의 구조화된 도구 호출로 진화할 전환기적 기술. 삼성·구글 파트너십은 [산업 동향](../industry-trends.md)의 모바일 AI 경쟁 가속화와 연결.

## 엔터프라이즈 에이전트 프로덕션 플랫폼 (2026년 7월)

### OpenAI Presence — 프로덕션급 에이전트 배포·관리 플랫폼

**출처**: [OpenAI — Introducing Presence](../../records/2026-07-23-openai-presence-enterprise-agent-platform.md) ⭐⭐⭐⭐⭐

- **발표**: 2026년 7월 22일
- **핵심**: 기업이 프로덕션 환경에서 신뢰할 수 있는 AI 에이전트를 배포·관리하는 통합 플랫폼. 음성·채팅 채널 지원
- **구성 요소**:
  - **정책·SOP**: 기업이 에이전트의 행동 범위, 승인 필요 조치, 사람 개입 상황을 정의
  - **가드레일**: 최소 권한 원칙(least privilege) — 필요한 지식·접근 권한만 부여
  - **시뮬레이션·평가**: 배포 전 공통 요청·엣지 케이스·고위험 시나리오 테스트
  - **Codex 개선 루프**: 프로덕션 세션·에스컬레이션 데이터 기반 자동 개선안 제안
- **성과**: OpenAI 자체 전화 지원(1-888-GPT-0090)에 적용, 인바운드 문제 75% 무인 해결. Codex 루프가 10일 만에 인계율 15%포인트 감소
- **배포 모델**: 제한적 GA — FDE(Forward Deployed Engineers)·글로벌 SI가 주도하는 맞춤형 배포 (Palantir FDE 모델 유사)
- **고객**: BBVA, 소프트뱅크, IAG 등 탐색 중
- **의미**: AI 에이전트가 "실험실"에서 "실제 업무"로 나아가는 데 필요한 인프라 제공. 단순 API가 아닌 정책·가드레일·평가·지속적 개선을 포함한 완전한 프로덕션 운영 체계. 에이전트 생태계에 '운영 신뢰성(operational reliability)'이라는 새로운 기준 제시

> 💡 **교차 참조**: Presence의 FDE 배포 모델과 최소 권한 원칙은 [산업 동향](../industry-trends.md)의 에이전트 보안 갭(54% 기업 사고 경험)에 대한 직접적 해결책이다. Codex 개선 루프는 [모델 동향](../models-overview.md)의 GPT-5.6 Memory Core(자기 교정)와 같은 'behavior drift' 해결 철학을 플랫폼 레벨에서 구현한다. Microsoft Azure AI Agent Service([위](#microsoft-azure-ai-agent-service--비즈니스-자동화의-새로운-전선))와 경쟁하면서도, Azure가 셀프서비스를 지향한다면 Presence는 FDE 기반 맞춤형 배포로 차별화. ChatGPT Work([위](#chatgpt-work-openai--야심찬-프로젝트를-위한-ai-에이전트))의 기업용 확장판으로 볼 수 있다.

## AI 인프라 & 비용 최적화 도구 (2026년 7월)

### Fireworks AI Nexus — 코딩 에이전트 비용 라우팅 계층

**출처**: [MarkTechPost — Fireworks Nexus](../../records/2026-07-29-fireworks-ai-nexus-cost-routing.md) ⭐⭐⭐⭐

- **발표**: 2026년 7월 28일
- **핵심**: AI 코딩 에이전트(Claude Code, Codex, OpenCode 등)의 요청 난이도를 실시간 평가하여, 일반 작업은 오픈 웨이트 모델(GLM-5.2, Kimi K3)로, 복잡한 작업은 프론티어 모델(Claude Opus 5)로 자동 라우팅. **3~5배 비용 절감** 달성
- **구성**: ① 엔터프라이즈 비용 관리(팀/회사 예산, ROI 추적) ② FireConnect(Apache 2.0, Claude Code 설정 한 줄 추가로 전환) ③ 난이도 분류기(커스텀 학습 모델)
- **성과**: Faros AI 211개 태스크 평가에서 Claude Code+GLM-5.2 조합이 Claude Code+Opus 4.8 대비 비용 절반에 거의 동등한 성과. Arize 2,400회 실행 벤치마크에서 에스컬레이션 래더 전략이 단일 모델보다 우수
- **의미**: Uber가 Claude Code 도입 후 4개월 만에 연간 AI 예산 소진 등 비용 폭발이 산업계 실제 문제로 부상. 기존 워크플로우 변경 없이 드롭인 적용 가능한 실용적 해결책
- **링크**: [Fireworks Nexus](https://fireworks.ai/blog/fireworks-nexus) · [FireConnect GitHub](https://github.com/fw-ai/fireconnect)

> 💡 **교차 참조**: Nexus의 난이도 기반 라우팅은 [Alibaba SkillWeaver](#alibaba-skillweaver--99-토큰-절감)의 조합형 스킬 라우팅과 같은 방향성 — 도구/모델 선택 최적화로 비용 구조를 근본적으로 개선. 에스컬레이션 래더 설계는 [프레임워크 동향](../frameworks-overview.md)의 ADK 2.0 결정론적+자율 하이브리드 모델(쉬운 작업은 코드, 어려운 작업은 LLM)과도 같은 패러다임. MCP 무상태 전환과 함께 AI 인프라 중간 계층이 새로운 경쟁 영역으로 부상.

### OpenAI Codex Security — 오픈소스 보안 스캐닝 CLI

**출처**: [GitHub — OpenAI Codex Security](../../records/2026-07-29-openai-opensource-codex-security.md) ⭐⭐⭐⭐

- **발표**: 2026년 7월 28일
- **핵심**: 보안 취약점 탐지·검증·수정을 위한 CLI 및 TypeScript SDK (`@openai/codex-security`). 저장소 전체 스캔, 변경 사항 검토, CI 파이프라인 통합 자동화 지원
- **사용법**: `npm install @openai/codex-security` → `npx codex-security scan .` (CI에서는 `OPENAI_API_KEY` 환경 변수로 인증)
- **요구사항**: Node.js 22+, Python 3.10+, Codex Security 서비스 접근 권한
- **의미**: AI 코딩 에이전트가 작성하는 코드의 보안 검증이 핵심 요소로 부상. 기존 Snyk·SonarQube와 경쟁하면서 AI 기반 분석이라는 차별점. 오픈소스 공개로 CI/CD 파이프라인 통합 진입 장벽 제거
- **링크**: [GitHub 저장소](https://github.com/openai/codex-security)

> 💡 **교차 참조**: Codex Security는 [Claude 암호학적 취약점 발견](../../records/2026-07-29-claude-discovers-cryptographic-weaknesses.md)([연구 동향](../research-overview.md))과 같은 맥락 — AI가 코드 보안의 탐지·수정 양쪽에서 활약. [ChatGPT Work](#chatgpt-work-openai--야심찬-프로젝트를-위한-ai-에이전트)에 내장된 Codex 기술과 보완적. HN 199포인트로 기술 커뮤니티 높은 관심.

## 보안 패치 자동화 (2026년 7월)

### Google Chrome AI 버그 수정 — Gemini 기반 산업 규모 보안 패치 ⭐⭐⭐

- **상태**: 상용 적용 (Google 내부 도구)
- **핵심**: Gemini 기반 AI 도구로 2026년 6월 한 달간 Chrome 보안 버그 **1,072개** 수정 — 이는 지난 2년간 23개 버전에서 수정한 1,036개를 넘어서는 기록
- **인사이트**: "LLM이 사이버 보안의 경제학을 근본적으로 변화시켰다" (Chrome 엔지니어링 디렉터 Doug Turner). 취약점 발견이 수동 감사에서 **자동화된 산업 규모 작업**으로 전환
- **경쟁 격차**: Google(1,072건)와 Microsoft(570건)가 AI 기반 패치로 급증한 반면, Apple은 482건으로 정체 — **AI 보안 도구 채택 여부가 보안 태세 격차를 직접적으로 벌리고 있음**
- **양면성**: 방어자(더 빠른 패치)와 공격자(동일한 AI로 0-day 대량 발굴) 모두 동일한 방법론 사용 가능 — **AI 보안 군비 경쟁** 시사
- **링크**: [TechCrunch 원문](../../records/2026-07-31-google-chrome-ai-bug-fixing-record.md)

> 💡 **교차 참조**: Chrome AI 패치는 [Codex Security](#openai-codex-security--오픈소스-보안-스캐닝-cli)의 코드 보안 스캐닝과 보완적 — 생성 단계에서는 Codex Security가 검증하고, 기존 코드베이스에서는 Google의 AI 도구가 취약점을 찾아낸다. Claude의 [암호학적 취약점 자율 발견](../research-overview.md)과 같은 맥락. [산업 동향](../industry-trends.md)의 Hugging Face 침해 사건이 보여준 AI의 공격 능력에 대한 방어적 활용.

## 코딩 에이전트 실증 (2026년 7월)

### OpenAI 코딩 에이전트 과학 소프트웨어 보고서 ⭐⭐⭐⭐

- **상태**: OpenAI 실증 보고서 (8개 과학 컴퓨팅 프로젝트)
- **핵심**: Codex와 Claude Code가 유전체학, 면역학, 통계학, RNA 시퀀싱 등 8개 프로젝트에서 빌드 시스템 정비, 성능 최적화, 언어 포팅 수행
- **성과**: 최대 **60배 런타임 단축** — HelixForge(BAMSurgeon GPU 네이티브 재구축), RustQC(15개 RNA QC 도구 단일 프로그램 통합)
- **핵심 교훈**: "제약은 코드 생성이 아니라 **검증**" — 에이전트는 자체 출력이 과학적으로 타당한지 판단 불가. 인간이 수용 테스트를 구축하는 것이 실제 병목
- **의미**: 코딩 에이전트가 학계의 만성적 연구 소프트웨어 유지보수 문제를 해결할 수 있음. 단, 도구 파편화 위험도 존재
- **링크**: [AI News 원문](../../records/2026-07-29-openai-coding-agents-science-software-faster-builds.md)

> 💡 **교차 참조**: "검증이 병목"이라는 교훈은 [에이전트 보안 격차](../../records/2026-07-19-ai-agent-security-gap.md)의 구조적 문제와 동일한 패턴 — 에이전트가 자율적으로 작업을 수행할 때 인간의 검증 능력이 뒤따르지 못하는 현상. [Codex Security](#openai-codex-security--오픈소스-보안-스캐닝-cli)가 자동화된 검증을 CI/CD에 통합하는 것은 이 병목을 해결하는 방향.

## 모델 라우팅 재평가 (2026년 8월)

### Manifest, LLM 라우터 폐지 선언 — "단일 모델 고수가 최선" ⭐⭐⭐

- **상태**: Manifest 블로그 공개 (7,000명 클라우드 사용자 데이터 기반)
- **핵심**: 요청 복잡도(단순/표준/복잡/추론)별 최적 모델로 자동 분류하는 **LLM 라우터를 폐지**
- **폐지 이유 (4가지)**:
  1. 프롬프트만으로는 작업 복잡도 판단 불가 (도구 호출, 웹 검색 등 후행 컨텍스트 필요)
  2. **캐시가 라우팅보다 비용 절감에 효과적** (75~90% 저렴)
  3. 모델 간 전환은 **동작 일관성**을 깸
  4. 예측 불가능성은 에이전트 워크플로 관리 비용 증가
- **의미**: 업계가 모델 라우팅에 열광하는 동안 실제 운영 데이터는 **프리픽스 캐시 + 단일 모델 일관성**이 더 효과적임을 시사. 특히 에이전트 시스템에서 모델 간 전환은 평가(evals)와 관측 가능성(observability)을 복잡하게 만듦
- **링크**: [Manifest 블로그 원문](../../records/2026-08-01-manifest-deprecates-llm-router-single-model-wins.md)

> 💡 **교차 참조**: Manifest의 결론은 [Fireworks AI Nexus](#fireworks-ai-nexus--코딩-에이전트-비용-라우팅-계층)의 라우팅 접근과 **정면으로 충돌**한다. Nexus는 난이도 기반 라우팅으로 3~5배 비용 절감을 주장하지만, Manifest는 캐시가 더 효과적이라고 반박. 이 분기는 에이전트 시스템 설계의 핵심 의사결정: **라우팅(비용 절감 vs 일관성 저하)** vs **캐싱(비용 절감 + 일관성 유지)**. 또한 [Anthropic의 컨텍스트 엔지니어링 가이드](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)가 강조하는 컨텍스트 일관성과도 연관. [프레임워크 동향](../frameworks-overview.md)의 Prompt→Loop→Graph 계층 모델에서, 라우터는 그래프 계층에 해당하며 과도한 복잡성을 경고하는 Anthropic의 입장을 뒷받침.

## 코딩 에이전트 대전 & 인프라 혁신 (2026년 8월 12차 갱신)

8월 첫째 주, 코딩 에이전트 시장에 **터미널 네이티브·멀티 에이전트·엔터프라이즈 사설 클라우드**라는 세 가지 새로운 접근이 동시에 등장했다. 동시에 Cloudflare가 엣지 추론 최적화 기법을 공개하며, 브라우저 자동화 에이전트(Hark)가 컴퓨터 사용 에이전트 경쟁에 합류했다.

### Warp Agent CLI — 모든 터미널에서 작동하는 독립형 코딩 에이전트 ⭐⭐⭐

**출처**: [Warp — Introducing Agent CLI](../../records/2026-08-04-warp-releases-agent-cli-standalone-coding-agent.md)

- **발표**: 2026년 8월 4일
- **핵심**: Warp Terminal에 내장된 코딩 에이전트를 **독립형 CLI**로 분리. Ghostty, iTerm2, VS Code 등 모든 터미널에서 사용 가능
- **차별점**: tmux 스타일 멀티플렉싱 아키텍처 — 에이전트 세션과 셸 간 풍부한 상호작용, 인터랙티브 앱(REPL, 디버거) 직접 제어
- **원격 에이전트**: SSH 세션을 통해 원격 머신에서 에이전트 실행. 원격 바이너리 설치 불필요
- **비용 최적화**: 작업 복잡도에 따라 프론티어 모델과 오픈가중치 모델 간 자동 라우팅. 월 $18 구독 또는 $10 크레딧
- **의미**: Claude Code, Cursor, Copilot에 이은 터미널 네이티브 대안. SSH 원격 에이전트와 멀티 에이전트 오케스트레이션은 기존 CLI 에이전트의 차별화된 기능

> 💡 **교차 참조**: Warp의 비용 최적화 라우팅은 [Fireworks Nexus](#fireworks-ai-nexus--코딩-에이전트-비용-라우팅-계층)의 에스컬레이션 래더와 같은 방향성. 그러나 [Manifest의 라우터 폐지 선언](#manifest-llm-라우터-폐지-선언--단일-모델-고수가-최선-)이 제기한 일관성 vs 비용 트레이드오프 논쟁과 직접 관련. [Meta Muse Code](#meta-muse-code--대규모-코드베이스-코딩-에이전트-)와 경쟁하면서 멀티 에이전트 오케스트레이션으로 차별화.

### AWS × Superblocks — 사설 클라우드 Vibe Coding ⭐⭐⭐⭐

**출처**: [TechCrunch — AWS Embeds Superblocks in Private Clouds](../../records/2026-08-04-aws-superblocks-vibe-coding-private-cloud.md)

- **발표**: 2026년 8월 3일
- **핵심**: AWS 고객의 **사설 클라우드** 내에 바이브 코딩 도구 Superblocks를 임베드. 앱과 AI 모델의 분리(decoupling) 가속
- **보안**: 기업의 소스 코드, API 키, DB 스키마 등 민감 정보가 외부로 나가지 않으면서 AI 코딩 혜택. 보안 정책·접근 제어 준수 기반 제공
- **산업 의미**: 클라우드 벤더가 AI 코딩 도구를 자사 플랫폼에 통합하는 경쟁의 신호탄. Google Project IDX, Microsoft Copilot에 이어 AWS 본격 진입
- **관련**: [Port AI Builder](#port-ai-builder--기업용-vibe-coding-플랫폼)의 엔터프라이즈 vibe coding 흐름과 같은 맥락

> 💡 **교차 참조**: Superblocks의 사설 클라우드 배포는 [에이전트 보안 격차](../../records/2026-07-19-ai-agent-security-gap.md)의 54% 사고 경험에 대한 인프라 차원 대응. [Azure AI Agent Service](#microsoft-azure-ai-agent-service--비즈니스-자동화의-새로운-전선)의 엔터프라이즈 통합과 같은 방향성이나, AWS는 서드파티 도구(Superblocks) 임베드로 차별화.

### Cloudflare Workers AI — Kimi K2.6·GLM 5.2 대규모 추론 최적화 ⭐⭐⭐⭐

**출처**: [Cloudflare Blog — Smaller Faster Safer Models](../../records/2026-08-04-cloudflare-kimi-glm-workers-ai-inference.md)

- **발표**: 2026년 8월 3일
- **3단계 최적화**:
  1. **KV 캐시 FP8 양자화**: Kimi K2.6 컨텍스트 68.6만 → 137만 토큰(2배), 64동시 요청 시 BF16 실패 → FP8 초당 2,192토큰 처리 성공
  2. **GLM 5.2 가중치 INT4 압축**: 체크포인트 705GB → 421GB(40% 감소), GPU당 메모리 88GB → 52GB, 정확도 FP8과 동등
  3. **캐시 무결성 보호**: 요청 간 캐시 공유의 보안 위험 방지
- **기반**: 오픈소스 추론 프레임워크 **SGLang**. Cloudflare가 SGLang 팀과 협력하여 업스트림 기여
- **의미**: 동일 하드웨어에서 더 많은 에이전트 인스턴스 동시 실행 가능 → 대규모 에이전트 배포 경제성 획기적 개선. 엣지에서 중국계 대형 모델의 상용 서비스 수준 제공

> 💡 **교차 참조**: INT4 가중치 압축은 [모델 동향](../models-overview.md)의 추론 경제학 경쟁의 인프라 차원. [Fireworks Nexus](#fireworks-ai-nexus--코딩-에이전트-비용-라우팅-계층)가 모델 선택으로 비용을 최적화한다면, Cloudflare는 **동일 모델의 서빙 효율**으로 비용을 최적화. SGLang 오픈소스 기여는 [MCP 생태계](#mcp-생태계-확장-2026년-6월7월)의 상호운용성 정신과 일치.

### Hark Handoff — 브라우저 작업 자동화 에이전트 ⭐⭐⭐

**출처**: [TechCrunch — Hark Previews Browser Use Agent](../../records/2026-08-05-hark-handoff-browser-agent.md)

- **발표**: 2026년 8월 5일
- **핵심**: API가 없는 웹사이트(Target, Walmart, OpenTable 등)도 자유롭게 탐색해 작업 완수. 웹사이트 구조와 시각 데이터를 분석해 클릭·입력 자동 수행
- **기술**: '다음 토큰'이 아닌 **'다음 행동'(클릭·키보드 입력)을 예측**하는 모델. GPT 5.5나 Opus 4.8보다 빠르고 저렴하다고 주장
- **배경**: CEO Brett Adcock(Figure AI 창업자), 5월 7억 달러 시리즈 A 유치
- **의미**: [Claude Computer Use](#claude-computer-use-anthropic--ai가-컴퓨터를-직접-조작하다)·[Gemini Task Automation](#gemini-task-automation-google--스마트폰에서-작동하는-첫-ai-에이전트)에 이어 브라우저 자동화 에이전트 경쟁 가열

### Meta Muse Code — 대규모 코드베이스 코딩 에이전트 ⭐⭐⭐⭐

**출처**: [TechCrunch — Meta Launches Muse Code](../../records/2026-08-05-meta-muse-code-coding-agent.md)

- **발표**: 2026년 8월 5일
- **핵심**: 자체 코딩 모델 **Muse Spark**를 구동하는 터미널 기반 AI 코딩 에이전트. 단일 명령어 설치. OpenAI Codex, Anthropic Claude Code와 직접 경쟁
- **멀티 에이전트 오케스트레이션**: 대규모 작업 시 자동으로 병렬 서브에이전트 분할 실행. 각 서브에이전트는 **격리된 워크트리**에서 작동 → 사용자 작업 사본 변경 없음. Zuckerberg 밝힌 바에 따르면 6개 기능 동시 구축 시 충돌 0건
- **의미**: Meta가 [Llama Agent Framework](#meta-llama-agent-framework--상업용-오픈소스-에이전트-프레임워크)에 이어 코딩 에이전트 시장에 본격 진입. 멀티 에이전트 병렬 실행의 충돌 없는 작동은 산업 최초 수준

> 💡 **교차 참조**: Muse Code의 병렬 서브에이전트(격리 워크트리)는 [Prime Agent](../frameworks-overview.md)의 Continual Harness(에이전트가 서브에이전트를 CRUD)와 같은 방향성 — 단일 에이전트에서 멀티 에이전트 자가 조직화로 진화. [Warp Agent CLI](#warp-agent-cli--모든-터미널에서-작동하는-독립형-코딩-에이전트-)의 멀티 에이전트 오케스트레이션과 직접 경쟁. [Microsoft 자체 모델 89% 비용 절감](../../records/2026-07-28-microsoft-in-house-ai-models-cut-costs-89-percent-vs-openai.md)과 같은 자체 모델 전략(Muse Spark)으로 비용 우위 확보 시도.

### 12차 갱신 분석: "코딩 에이전트의 터미널 네이티브 다원화"

8월 첫째 주의 5건 신규 도구는 **코딩 에이전트 시장의 폭발적 다원화**와 **인프라 최적화의 성숙**을 동시에 보여준다.

**코딩 에이전트 3파전**: Warp Agent CLI(터미널 네이티브, SSH 원격), Meta Muse Code(멀티 에이전트 병렬, 자체 모델), AWS × Superblocks(사설 클라우드 vibe coding)가 각각 다른 차별점으로 코딩 에이전트 시장에 진입했다. Claude Code, Cursor, GitHub Copilot이 선도하는 시장에 3개의 새로운 접근이 동시에 등장한 것은 수요가 하나의 패러다임으로 수렴하지 않음을 시사한다. 터미널 통합 깊이(Warp), 멀티 에이전트 병렬(Muse Code), 엔터프라이즈 보안(Superblocks)이 각각 다른 고객 세그먼트를 공략한다.

**인프라 최적화의 분리**: Cloudflare의 KV 캐시 양자화·INT4 압축은 [Fireworks Nexus](#fireworks-ai-nexus--코딩-에이전트-비용-라우팅-계층)의 모델 라우팅, [Manifest](#manifest-llm-라우터-폐지-선언--단일-모델-고수가-최선-)의 캐싱 전략과 함께 비용 최적화의 3가지 독립적 경로(서빙 효율·모델 선택·캐싱)가 형성되었음을 보여준다. 에이전트 배포 비용이 기술 경쟁의 핵심 축으로 굳어지고 있다.

**브라우저 에이전트 확장**: Hark Handoff는 [Claude Computer Use](#claude-computer-use-anthropic--ai가-컴퓨터를-직접-조작하다)·[agent-browser](#agent-browser-vercel) 경쟁에 '다음 행동 예측'이라는 새로운 접근을 추가했다. 에이전트가 화면을 '읽는' 것에서 '행동을 예측'하는 것으로 진화하는 패러다임 전환이다.

## 공통 트렌드
1. **MCP 표준 채택**: 도구들이 MCP 서버를 내장하면서 상호 운용성 확보. 새로운 도구는 MCP 호환이 사실상 필수
2. **셀프 힐링**: DOM 변경 시 자동 복구 (Stagehand, agent-browser ref 시스템)
3. **토큰 최적화**: SkillWeaver(99% 절감), agent-browser(10~25배 절감) — 도구 로딩 비용이 핵심 과제
4. **프레임워크-도구 융합**: MAF CodeAct의 `call_tool()` 다중 도구 병렬 호출, SkillWeaver의 실행 그래프 도구 라우팅
5. **에이전트 우선 도구**: ZCode처럼 도구가 아닌 개발 환경 자체가 에이전트가 되는 패러다임 (Cursor·Claude Code 도적)
6. **크로스 플랫폼 원격 제어**: ZCode의 WeChat/Feishu/Telegram 연동 — 메시징 앱을 통한 에이전트 제어
7. **전문 도메인 다중 에이전트**: EmulatRx처럼 특정 산업(의료)의 과학 팀을 모방한 전문 에이전트 협업 모델 등장
8. **산업별 에이전트 상용화**: WBD×AWS 광고 기술처럼 특정 산업의 비즈니스 프로세스를 end-to-end 자율화하는 도구 등장
9. **풀-덱스 음성 대화**: GPT-Live가 턴 기반 STT→LLM→TTS 파이프라인을 붕괴시키며, 실시간 동시 대화 가능. 음성 AI가 콜센터·교육·엔터테인먼트에서 새로운 도구 카테고리 창출
10. **워크플로우 에이전트**: ChatGPT Work가 단일 요청으로 전체 워크플로우를 처리하며, 예약된 작업으로 무인 실행. 도구가 '응답 생성'에서 '프로젝트 완수'로 진화
11. **엔터프라이즈 플랫폼 통합**: Azure AI Agent Service가 코드 우선 환경 + 비개발자 도구(Copilot Studio)를 결합하여 에이전트 구축의 민주화와 전문화를 동시에 추구
12. **상업용 오픈소스 에이전트**: Meta Llama Agent Framework가 보안 샌드박싱·기업급 배포 도구를 포함한 완전한 프레임워크를 오픈소스화 → 에이전트 개발의 접근성 혁신
13. **엔터프라이즈 vibe coding**: Port AI Builder가 자연어 기반 개발을 기업용 SDLC에 통합하며, human-in-the-loop 거버넌스로 품질 통제 유지
14. **전문 서비스 자동화**: Macky AI가 비즈니스 컨설팅을 AI로 자동화하며, 특히 SME의 전문 서비스 접근성을 혁신적으로 개선
15. **모바일 에이전트**: Gemini Task Automation이 스마트폰에서 처음으로 실제 작동하는 AI 에이전트 경험 제공. 사람용 GUI 탐색이라는 "중간 단계" 해결책으로 시작하여 MCP/App Functions 기반 구조화된 접근으로 진화할 전환기적 기술 ⭐NEW (7/23)
16. **프로덕션 에이전트 운영 체계**: OpenAI Presence가 정책·가드레일·시뮬레이션·Codex 개선 루프를 통합 제공하며, 에이전트 배포가 'API 호출'에서 '완전한 운영 시스템'으로 격상. '운영 신뢰성'이라는 새로운 범주 창출 ⭐NEW (7/23)
17. **MCP 무상태 프로토콜 전환**: MCP 2026-07-28 스펙이 상태 유지 양방향 프로토콜에서 무상태 request/response로 근본적 전환. 로드 밸런서 뒤의 어떤 인스턴스로도 라우팅 가능해져 클라우드 네이티브 환경(K8s, 서버리스) 배포 장벽 제거. MRTR 패턴으로 상태 유지 스트림 의존도 해소. 월간 5억 다운로드의 프로토콜이 엔터프라이즈 확장성을 확보 ⭐NEW (7/28)
18. **비용 라우팅 계층 부상**: Fireworks Nexus가 난이도 기반 모델 라우팅으로 3~5배 비용 절감. Uber의 예산 소진 사례 등 AI 코딩 비용 폭발이 현실화되면서, 프론티어 모델과 오픈 웨이트 모델 간 지능적 분산이 새로운 인프라 계층으로 등장. 에스컬레이션 래더 설계가 단일 모델 전략을 능가 ⭐NEW (7/28)
19. **AI 기반 보안 스캐닝**: OpenAI Codex Security가 오픈소스로 공개되며, AI 에이전트가 작성한 코드의 보안 검증이 CI/CD 표준 파이프라인으로 통합. 기존 보안 도구(Snyk, SonarQube)와 AI 기반 분석이 경쟁하는 새로운 카테고리 형성 ⭐NEW (7/28)
20. **에이전트 공급망 보안의 독립 시장화**: AIR가 스킬·플러그인·MCP 서버의 지속 재검증 계층을 상품화 — 에이전트 생태계에 '드라이버 서명'에 해당하는 보안 인프라 계층 형성. 일회성 스캔이 아닌 상시 재검증이 차별점 ⭐NEW (9/2)
21. **데이터 합성의 스키마 제로화**: Adaption Labs 'Invent a Dataset'이 시드 코퍼스·스키마·라벨링 가이드 없이 행동 묘사만으로 SFT/DPO 데이터셋 생성 — 파인튜닝 진입장벽이 데이터 엔지니어링에서 프롬프팅으로 이동 ⭐NEW (9/5)
22. **소비자 개인 데이터 운영 에이전트**: Gemini Spark가 개인 미디어 라이브러리 전체를 크로스앱으로 관리 — 소비자 에이전트의 전장이 거래 완수(주문·예약)에서 장기 데이터 운영으로 확장 ⭐NEW (9/5)

> 💡 **교차 참조**: MCP 도구 호출 성능은 [평가 벤치마크](../research-overview.md)의 MCP Atlas로 측정된다. 도구 호출 최적화는 [FAPO](../frameworks-overview.md)의 파이프라인 최적화와도 연결된다 — FAPO는 도구 호출이 포함된 에이전트 체인의 프롬프트를 자동 개선한다. MAF의 CodeAct는 도구 호출 효율성을 모델 턴 수 차원에서 혁신적으로 개선한다.

## 관련 뉴스
- [CRN 2026 상반기 Top 10 AI 에이전트 제품](../../records/2026-07-05-crn-top-agentic-ai-products.md) ⭐NEW (7월)
- [EmulatRx 임상 시험 설계 에이전트 (Weill Cornell)](../../records/2026-07-08-weill-cornell-clinical-trial.md) ⭐NEW (7월)
- [Vercel agent-browser](../../records/2026-06-20-vercel-agent-browser-tool.md)
- [Claude Agent SDK 구독제 변화](../../records/2026-06-24-claude-agent-sdk-credit-2026.md) (MCP 200+ 생태계)
- [Cisco FAPO](../../records/2026-06-20-cisco-fapo-prompt-optimization.md) (도구 호출 최적화 맥락)
- [Agentic AI Benchmarks 2026](../../records/2026-06-18-agentic-benchmarks-2026.md) (MCP Atlas 벤치마크)
- [Alibaba SkillWeaver — 99% 토큰 절감](../../records/2026-07-05-alibaba-skillweaver-tool-routing.md) (7월)
- [Alibaba SkillWeaver 프레임워크 분석](../../records/2026-07-03-alibaba-skillweaver-token-routing.md) (7월)
- [Z.ai ZCode 에이전트 개발 환경](../../records/2026-07-03-zai-zcode-agentic-dev-environment.md) (7월)
- [BNB Agent Studio](../../records/2026-07-03-bnb-agent-studio.md) (7월)
- [Warner Bros × AWS 에이전트 광고 기술](../../records/2026-07-09-warner-bros-agentic-ai-advertising.md) ⭐NEW (7월)
- [10 Modern Agentic Tools](../../records/2026-07-05-modern-agentic-tools.md) (7월)
- [GPT-Live 풀-덱스 음성 모델](../../records/2026-07-13-introducing-gpt-live.md) ⭐NEW (7월)
- [ChatGPT Work 생산성 에이전트](../../records/2026-07-13-chatgpt-for-your-most-ambitious-work.md) ⭐NEW (7월)
- [Claude Computer Use — 컴퓨터 조작 에이전트](../../records/2026-07-15-anthropic-claude-computer-use.md) (7/15)
- [Microsoft Azure AI Agent Service — 비즈니스 자동화](../../records/2026-07-17-microsoft-azure-ai-agents-work-business-automation.md) ⭐NEW (7/17)
- [Meta Llama Agent Framework — 상업용 오픈소스](../../records/2026-07-18-meta-llama-agent-framework-open-source-commercial.md) (7/18)
- [Port AI Builder — 기업용 Vibe Coding 플랫폼](../../records/2026-07-20-port-ai-builder-vibe-coding.md) ⭐NEW (7/20)
- [Macky AI — AI 비즈니스 컨설팅 플랫폼](../../records/2026-07-20-macky-ai-business-consulting-platform.md) (7/20)
- [Gemini Task Automation — 모바일 에이전트](../../records/2026-07-23-gemini-task-automation-phone-agent.md) ⭐NEW (7/23)
- [OpenAI Presence — 프로덕션 에이전트 배포 플랫폼](../../records/2026-07-23-openai-presence-enterprise-agent-platform.md) ⭐NEW (7/23)
- [Fireworks AI Nexus — 비용 라우팅 계층](../../records/2026-07-29-fireworks-ai-nexus-cost-routing.md) ⭐NEW (7/28)
- [MCP 2026-07-28 스펙 — 무상태 프로토콜 전환](../../records/2026-07-29-mcp-spec-2026-07-28-stateless-protocol.md) ⭐NEW (7/28)
- [OpenAI Codex Security — 오픈소스 보안 CLI](../../records/2026-07-29-openai-opensource-codex-security.md) ⭐NEW (7/28)
- [Google Chrome AI 버그 수정 기록 — Gemini 기반 패치](../../records/2026-07-31-google-chrome-ai-bug-fixing-record.md) ⭐NEW (7/30)
- [OpenAI 코딩 에이전트 과학 소프트웨어 보고서](../../records/2026-07-29-openai-coding-agents-science-software-faster-builds.md) ⭐NEW (7/29)
- [Manifest, LLM 라우터 폐지 선언](../../records/2026-08-01-manifest-deprecates-llm-router-single-model-wins.md) ⭐NEW (7/31)

### 8월
- [Cursor, 사용량 페이지 비용 정보 제거](../../records/2026-08-02-cursor-removes-cost-info-from-usage.md) ⭐⭐⭐ (8/2)
- [Google Earth AI 이미지 생성 기능 철회](../../records/2026-08-02-google-earth-ai-image-generation-removed.md) ⭐⭐⭐ (8/2)
- [Warp Agent CLI — 독립형 코딩 에이전트](../../records/2026-08-04-warp-releases-agent-cli-standalone-coding-agent.md) ⭐⭐⭐ ⭐NEW (8/4)
- [AWS × Superblocks — 사설 클라우드 Vibe Coding](../../records/2026-08-04-aws-superblocks-vibe-coding-private-cloud.md) ⭐⭐⭐⭐ ⭐NEW (8/4)
- [Cloudflare Workers AI — Kimi·GLM 추론 최적화](../../records/2026-08-04-cloudflare-kimi-glm-workers-ai-inference.md) ⭐⭐⭐⭐ ⭐NEW (8/4)
- [Hark Handoff — 브라우저 작업 자동화 에이전트](../../records/2026-08-05-hark-handoff-browser-agent.md) ⭐⭐⭐ ⭐NEW (8/5)
- [Meta Muse Code — 대규모 코드베이스 코딩 에이전트](../../records/2026-08-05-meta-muse-code-coding-agent.md) ⭐⭐⭐⭐ ⭐NEW (8/5)
- [Cloudflare Kitesurf — 에이전트 전용 브라우저, V8 Isolate](../../records/2026-08-07-cloudflare-kitesurf-agent-first-browser.md) ⭐⭐⭐⭐ ⭐NEW (8/7)
- [TencentDB Agent Memory v2.0 — 팀 단위 메모리 허브, 오픈소스](../../records/2026-08-08-tencentdb-agent-memory-v2-open-source.md) ⭐⭐⭐⭐ ⭐NEW (8/8)
- [Google Maps Agentic — 소비자 앱 에이전트화](../../records/2026-08-08-google-maps-agentic-features.md) ⭐⭐⭐ (8/8)
- [Shepherd — 에이전트 실행 포크·리플레이·되돌리기 Python 런타임](../../records/2026-08-08-shepherd-agent-fork-replay-substrate.md) ⭐⭐⭐⭐⭐ ⭐NEW (8/8)
- [NVIDIA TensorRT Model Connect — 두 명령어 C++ 추론 배포](../../records/2026-08-19-nvidia-tensorrt-model-connect-public-preview.md) ⭐⭐⭐ ⭐NEW (8/19)
- [Warp Factories — 아웃오브더박스 소프트웨어 팩토리](../../records/2026-08-19-warp-factories-ai-software-factory.md) ⭐⭐⭐ ⭐NEW (8/19)
- [Cursor Origin — GitHub 대항 코드 호스팅](../../records/2026-08-19-cursor-launches-origin-code-hosting.md) ⭐⭐⭐⭐ ⭐NEW (8/19)
- [Perplexity Portable Computer — DGX Spark 로컬-first 에이전트](../../records/2026-08-25-perplexity-portable-computer.md) ⭐⭐⭐⭐⭐ ⭐NEW (8/25)
- [Gatik — $200M 무인 화물 확장](../../records/2026-08-26-gatik-autonomous-freight.md) ⭐⭐⭐⭐ ⭐NEW (8/26)
- [Gemini 브랜딩 문제 — AI 기능 파편화](../../records/2026-08-26-gemini-branding.md) ⭐⭐⭐⭐ ⭐NEW (8/26)
- [Warp — Claude 기반 자기개선 에이전트 구축 사례](../../records/2026-08-30-warp-builds-self-improving-agents-on-claude.md) ⭐⭐⭐⭐ ⭐NEW (8/30)

### 9월
- [AIR — 에이전트 스킬·애드온 검증, 시드 합산 $50M](../../records/2026-09-02-air-raises-50m-vet-ai-agent-skills.md) ⭐⭐⭐⭐ ⭐NEW (9/2)
- [Adaption Labs 'Invent a Dataset' — 행동 묘사만으로 데이터셋 생성](../../records/2026-09-05-adaption-labs-invent-a-dataset.md) ⭐⭐⭐ ⭐NEW (9/5)
- [Gemini Spark — 구글 포토 라이브러리 관리](../../records/2026-09-05-gemini-spark-manages-google-photos.md) ⭐⭐⭐ ⭐NEW (9/5)
- [Google Mantis — 코딩 에이전트용 보안 스킬 툴킷](../../records/2026-09-10-google-mantis-agent-security-toolkit.md) ⭐⭐⭐⭐ ⭐NEW (9/10)
- [Redis LangCache — 관리형 시맨틱 캐시, LLM 비용 최대 90% 절감](../../records/2026-09-11-redis-langcache-semantic-cache.md) ⭐⭐⭐ ⭐NEW (9/10)
- [ChatGPT 모바일 음성 에이전트 — 워크 탭 작업을 말로 시작](../../records/2026-09-24-chatgpt-mobile-voice-agentic.md) ⭐⭐⭐ ⭐NEW (9/24)
- [Ando — 인간·에이전트 팀 메시징, 에이전트에 신원·수신함](../../records/2026-09-25-ando-agent-native-team-messaging.md) ⭐⭐⭐ ⭐NEW (9/25)
- [Whiteboard — 인간-에이전트 설계 캔버스 오픈소스 IDE](../../records/2026-09-25-whiteboard-open-source-agent-ide.md) ⭐⭐⭐ ⭐NEW (9/25)
- [기업용 AI 코딩 에이전트 계약 비교 — IP 배상·데이터 소재·500석 비용](../../records/2026-09-28-ai-coding-agents-enterprise-contracts.md) ⭐⭐⭐⭐ ⭐NEW (9/28)
- [NVIDIA Open Agent Safety Platform — OpenShell·Sentry 대역 외 감시](../../records/2026-09-28-nvidia-open-agent-safety-platform.md) ⭐⭐⭐ ⭐NEW (9/28)
- [Perplexity Photon — Rust 자체 검색 엔진, p99 65ms](../../records/2026-09-30-perplexity-photon-rust-retrieval-engine.md) ⭐⭐ ⭐NEW (9/30)
- [RSA Agent ID — 섀도 에이전트 발견·신원 3모듈](../../records/2026-09-30-rsa-agent-id-agentic-identity-security.md) ⭐⭐ ⭐NEW (9/30)
- [OpenAI Decisions API (DevDay 발표) — 감시 비용 $372→$2.94 데모](../../records/2026-09-30-openai-decisions-api-jev-clone.md) ⭐⭐ ⭐NEW (9/30)

### 10월
- [Shopify Canvas — Sidekick 실제 테마 코드 수정·스크린샷 자기 검증](../../records/2026-10-01-shopify-canvas-sidekick-store-builder.md) ⭐⭐ ⭐NEW (10/1)
- [NVIDIA DGX Spark 64GB — $4,999 로컬 상시 에이전트 클러스터](../../records/2026-10-02-nvidia-dgx-spark-64gb.md) ⭐⭐⭐⭐⭐ ⭐NEW (10/2)
- [IBM Bob 자체 호스팅·폐쇄막 GA — 모델 없는 하네스](../../records/2026-10-04-ibm-bob-self-hosted-air-gapped.md) ⭐⭐ ⭐NEW (10/4)
- [Prime Intellect Prime Inference — 에이전트 턴 설계 기준 오픈 모델 서빙](../../records/2026-10-04-prime-intellect-prime-inference.md) ⭐⭐ ⭐NEW (10/4)
- [Goodfire 인사이드아웃 모니터 — 내부 활성값 프로브, $51 감시](../../records/2026-10-09-goodfire-inside-out-agent-monitors.md) ⭐⭐ ⭐NEW (10/9)
- [OpenAI Decisions API 공개 베타 — $0.10/MTok·출력 과금 없음](../../records/2026-10-10-openai-decisions-api-public-beta.md) ⭐⭐ ⭐NEW (10/10)
- [개인 CFO 에이전트 은행정보 회사 Slack 유출 — 출력 경로 통제 부재](../../records/2026-10-10-grok-bot-cfo-agent-leaked-bank-details-slack.md) ⭐⭐⭐⭐ ⭐NEW (10/11)

## 관련 위키 문서
- [평가 벤치마크](../research-overview.md) — MCP Atlas로 측정하는 도구 호출 성능
- [프레임워크 동향](../frameworks-overview.md) — MAF CodeAct, Claude Agent SDK MCP 통합, 도구 호출 파이프라인 최적화
- [모델 동향](../models-overview.md) — customtools 엔드포인트로 도구 호출 최적화하는 모델

## 분석 (7월 15일 5차 갱신)
**Claude Computer Use**는 도구 생태계의 범위를 브라우저 자동화에서 **OS 전체 조작**으로 확장한다. 기존 도구들이 MCP 서버나 API를 통한 간접적 도구 호출에 그쳤다면, Claude Computer Use는 화면을 보고 마우스·키보드를 조작하는 '직접 제어' 방식으로, 에이전트가 인간의 컴퓨터 사용 패턴 자체를 모방하게 한다. 이는 반복 업무 자동화의 자유도를 극대화하지만, 동시에 개인정보 보호와 데이터 보안이라는 새로운 과제를 제시한다. 의도 추론과 오류 자동 복구가 결합되어 안정성을 확보하려는 시도가 주목된다.

브라우저 자동화는 에이전트가 물리 세계(웹)에 개입하는 가장 중요한 인터페이스다. agent-browser의 Rust 네이티브 접근과 MCP 내장은 두 가지 중요한 방향성을 보여준다: 성능 최적화와 표준 준수. MCP가 200+ 서버를 확보하며 도구 호출의 사실상 표준으로 자리잡았고, ACP→A2A 통합으로 다중 에이전트 협업의 기반도 마련되었다.

**Microsoft Azure AI Agent Service**와 **Meta Llama Agent Framework**는 에이전트 도구가 두 가지 새로운 방향으로 확장됨을 보여준다. Microsoft는 코드 우선 개발 환경과 비개발자용 자연어 빌더(Copilot Studio)를 결합하여, 기업 내 **모든 역할**이 에이전트를 구축할 수 있게 만든다. Cineplex 사례(15분→30초)는 이미 실질적인 ROI가 입증되었음을 보여준다. Meta는 반대로 **오픈소스 + 상업용 라이선스**로 접근하여, 사전 구성 컴포넌트·보안 샌드박싱·배포 도구를 포함한 완전한 프레임워크를 무료로 제공한다. 이 두 접근법은 에이전트 도구의 양극화 — **관리형 엔터프라이즈 플랫폼 vs 오픈소스 프레임워크** — 를 보여주며, [프레임워크 동향](../frameworks-overview.md)의 이원화 트렌드와 일치한다. 특히 Meta의 보안 샌드박싱 내장은 도구 수준에서의 안전장치를 표준화하며, 규제 산업(금융·의료)의 에이전트 도입 장벽을 낮춘다.

7월 들어 **도구 라우팅**이 핵심 테마로 부상했다. SkillWeaver의 99% 토큰 절감은 도구 선택 최적화가 비용 구조를 근본적으로 바꿀 수 있음을 증명했다. ZCode와 BNB Agent Studio는 각각 코딩과 블록체인 도메인에서 '도구 → 에이전트 환경'으로의 진화를 보여준다. **EmulatRx**는 의료 도메인에서 다중 전문 에이전트 협업 모델의 성공을 입증하며, HITL을 통한 신뢰성 구축의 중요성을 보여준다. **Warner Bros×AWS**는 미디어 광고 도메인에서 에이전트가 전통적 비즈니스 프로세스를 end-to-end 자율화한 첫 대규모 상용 사례로, 산업별 에이전트 도구의 가능성을 열었다. **GPT-Live**와 **ChatGPT Work**는 각각 음성 대화와 업무 자동화라는 새로운 도구 카테고리를 열었다. GPT-Live의 풀-덱스 아키텍처는 기존 3단계 음성 파이프라인(STT→LLM→TTS)을 붕괴시키며 실시간 동시 대화를 가능하게 했고, ChatGPT Work는 에이전트가 수 시간 지속되는 복잡한 프로젝트를 독립적으로 수행하며 완성된 자료를 생산하는 새로운 협업 모델을 제시했다. 두 도구 모두 GPT-5.5/5.6 프론티어 모델에 의존하며, 모델 성능과 도구 경험의 경계가 흐려지고 있음을 보여준다.

전반적으로 도구 생태계가 **분산된 단일 기능 도구 → 통합 에이전트 플랫폼 → 도메인 특화 다중 에이전트 시스템**으로 진화하고 있으며, MCP가 그 연결 조직 역할을 하고 있다. 음성(GPT-Live)과 업무 자동화(ChatGPT Work)의 추가로 도구 생태계의 범위가 대화형 인터페이스에서 전체 업무 파이프라인으로 확장되었다.

7월 20일 기준, **Port AI Builder**와 **Macky AI**는 도구 생태계의 두 가지 새로운 확장을 보여준다. Port는 'vibe coding'을 기업용 SDLC에 통합하며, 개발 생산성과 거버넌스 사이의 균형을 제시한다. 이는 Oracle AI Agent Studio([프레임워크 동향](../frameworks-overview.md))의 pro-code 접근과 보완적 — 친숙한 도구를 활용하면서 기업 런타임에 연결한다는 공통 전략. Macky AI는 에이전트가 **전문 서비스(컨설팅)** 영역으로 진입했음을 보여주며, 특히 SME의 디지털 격차 해소라는 사회적 의미를 갖는다. 두 도구 모두 기존 툴체인(VS Code, OpenAI 등)과 통합되면서 에이전트 기능을 추가하는 '접목식' 접근을 취하고 있어, 기업의 전환 저항을 최소화하는 실용적 경로를 제시한다.

**7월 업데이트 (8차)**: **Gemini Task Automation**과 **OpenAI Presence**는 도구 생태계의 두 가지 핵심 방향성을 각각 구체화한다. Gemini Task Automation은 **모바일 환경**에서 AI 에이전트가 처음으로 실제 작업을 수행하는 이정표를 세웠다. 사람용 GUI를 추론으로 탐색하는 방식은 분명 "중간 단계" 해결책이지만, 발표장 데모가 아닌 실제 기기에서 실제 주문을 완료하는 경험이 제공된다는 점에서 의미가 크다. 구글이 자신이 예상하는 MCP/App Functions 기반 구조화된 접근으로의 전환이 업계 과제로 부상했다.

**OpenAI Presence**는 에이전트 도구 생태계에 **'운영 신뢰성'**이라는 새로운 차원을 추가한다. 기존 도구들이 '에이전트 구축'에 초점을 맞추었다면, Presence는 '에이전트를 프로덕션에서 신뢰할 수 있게 운영하는' 문제를 직접 다룬다. 정책 정의·시뮬레이션·가드레일·Codex 기반 자동 개선 루프는 behavior drift(배포 후 성능 저하)라는 에이전트 운영의 근본적 과제를 체계적으로 해결한다. OpenAI 자체 전화 지원에서 75% 무인 해결, 10일 만에 15%포인트 인계율 감소라는 실증 데이터는 에이전트가 프로덕션 환경에서 실제 가치를 창출할 수 있음을 입증한다. FDE 기반 배포 모델(Palantir식)은 복잡한 엔터프라이즈 환경에 맞춤형 에이전트를 구축하는 전략으로, Azure AI Agent Service의 셀프서비스 모델과 차별화된다. 이 두 도구의 등장으로 도구 생태계가 **구축 → 배포 → 운영**의 전체 라이프사이클을 포괄하기 시작했다.

**7월 업데이트 (9차)**: 세 가지 신규 도구가 에이전트 인프라의 **밑바탕 프로토콜·비용 구조·보안 검증**이라는 기반 계층을 각각 혁신한다. **MCP 2026-07-28 스펙**은 프로토콜 자체의 아키텍처를 무상태로 전환하여, 쿠버네티스·서버리스·CDN 엣지 등 클라우드 네이티브 환경에서 MCP 서버의 배포·확장을 극적으로 단순화했다. 상태 유지 스트림 대신 MRTR 패턴을 도입하여 대화형 상호작용을 무상태 요청/응답으로 처리하며, RFC 9207·CIMD로 엔터프라이즈 보안 기반도 강화했다. 이는 MCP가 '좋은 아이디어'에서 '엔터프라이즈급 인프라'로 성숙했음을 의미한다.

**Fireworks AI Nexus**는 AI 코딩 에이전트의 비용 폭발이라는 실제 문제에 대응한다. Uber가 Claude Code 도입 4개월 만에 연간 예산을 소진한 사례에서 보듯, 프론티어 모델 기반 코딩 에이전트의 비용은 기업 도입의 핵심 장벽이다. Nexus의 난이도 기반 라우팅(에스컬레이션 래더)은 일반 작업을 오픈 웨이트 모델로 분산시켜 3~5배 비용 절감을 달성하면서, FireConnect 한 줄 설정으로 기존 워크플로우를 변경하지 않는 실용성을 제공한다. 이는 [SkillWeaver](#alibaba-skillweaver--99-토큰-절감)의 토큰 최적화와 함께 도구/모델 라우팅이 독립된 인프라 계층으로 부상했음을 시사한다.

**OpenAI Codex Security**는 AI 에이전트가 작성한 코드의 보안 검증이라는 새로운 필요를 충족한다. 오픈소스 CLI·SDK로 제공되어 기존 CI/CD 파이프라인에 쉽게 통합 가능하며, AI 기반 정적 분석으로 Snyk·SonarQube 등 기존 보안 도구와 차별화된다. 특히 Claude Code, Cursor, GitHub Copilot 등 AI 코딩 도구 보급으로 코드 생성 속도가 폭증하는 상황에서, 보안 검증의 자동화가 필수적이다. 세 도구는 공통적으로 **에이전트 인프라의 기반층**(프로토콜·비용·보안)을 다루며, 에이전트 생태계가 표면적 기능 경쟁을 넘어 깊이 있는 인프라 혁신 단계에 진입했음을 보여준다.

**7월~8월 업데이트 (10차)**: 세 가지 새로운 도구 동향이 에이전트 인프라의 **보안 자동화·검증 병목·라우팅 재평가**를 각각 다룬다.

**Google Chrome AI 버그 수정**은 AI가 보안 취약점 발견을 **산업 규모의 자동화 작업**으로 전환했음을 입증한 결정적 사례다. 한 달간 1,072개의 Chrome 버그를 수정하여 2년치 실적을 넘어선 것은, AI 보안 도구가 인간 감사자가 도달하지 못하는 코드 경로까지 탐색할 수 있음을 보여준다. 동시에 Microsoft(570건)와 Apple(482건)의 격차는 AI 보안 도구 채택 여부가 기업의 보안 태세를 직접적으로 가른다는 것을 시사한다. 그러나 공격자도 동일한 AI로 새로운 취약점을 대량 발굴할 수 있다는 “양면성”은 AI 보안 군비 경쟁의 본질적 딜레마다.

**OpenAI 코딩 에이전트 과학 소프트웨어 보고서**는 코딩 에이전트의 실증적 가치와 근본적 한계를 동시에 보여준다. 8개 과학 프로젝트에서 최대 60배 런타임 단축을 달성하며 에이전트의 코드 최적화 역량을 입증했지만, 핵심 교훈은 "제약은 코드 생성이 아니라 **검증**"이라는 점이다. 에이전트가 과학적으로 타당한지 판단하지 못하고 자신감 있게 오류를 포함하는 결과를 낸다는 것은, [에이전트 보안 격차](../../records/2026-07-19-ai-agent-security-gap.md)에서 지적된 구조적 문제와 동일한 패턴 — **자율 작업에 대한 인간 검증 능력의 부재** — 을 코딩 도메인에서 확인한다.

**Manifest의 LLM 라우터 폐지 선언**은 업계 트렌드에 대한 대담한 역행이지만, 7,000명 사용자의 실제 운영 데이터에 기반한 것이다. 핵심 인사이트는 **캐싱이 라우팅보다 더 효과적인 비용 절감 수단**이라는 것. 에이전트 시스템에서 시스템 프롬프트와 대화 이력이 프롬프트의 대부분을 차지하는 만큼, 프리픽스 캐시는 라우터 없이도 75~90%의 비용 절감을 달성한다. 동시에 모델 간 전환이 동작 일관성을 깬다는 점은, 에이전트 시스템의 신뢰성을 최우선으로 하는 팀에게 중요한 교훈이다. 이는 [Fireworks Nexus](#fireworks-ai-nexus--코딩-에이전트-비용-라우팅-계층)의 라우팅 접근과 정면으로 충돌하며, 에이전트 비용 최적화의 두 가지 철학 — **라우팅(비용 vs 일관성 트레이드오프)** vs **캐싱(비용 + 일관성 동시 확보)** — 이 산업 내에서 경쟁하고 있음을 보여준다.

## 코딩 도구 투명성 & AI 기능 철회 (2026년 8월 11차 갱신)

### Cursor, 사용량 페이지에서 비용 정보 제거 ⭐⭐⭐

**출처**: [Hacker News — Cursor Removed Cost Info](../../records/2026-08-02-cursor-removes-cost-info-from-usage.md)

- **사건**: 2026년 8월, AI 코딩 도구 Cursor가 사용량 페이지와 CSV 내보내기에서 비용(cost) 정보를 제거. HN 280포인트 반발
- **반발 이유**: 구독 기반 AI 도구에서 실제 사용량·비용 추적은 개발자의 기본적 권리. 비용 정보 은폐가 가격 인상·사용량 제한의 사전 준비일 가능성 우려
- **경쟁 맥락**: GitHub Copilot, Claude Code 등 경쟁사가 상세 사용량 대시보드를 제공한다면 Cursor의 불리한 위치 가능성
- **의미**: AI SaaS 시장에서 **투명성이 경쟁 우위**가 될 수 있음을 시사

> 💡 **교차 참조**: Cursor의 비용 정보 감추기는 [Fireworks Nexus](#fireworks-ai-nexus--코딩-에이전트-비용-라우팅-계층)의 비용 최적화 접근과 정반대 방향이다. Nexus는 비용을 최적화하고, Cursor는 비용을 감춘다. [Manifest의 LLM 라우터 폐지 선언](#manifest-llm-라우터-폐지-선언--단일-모델-고수가-최선-)에서 강조한 캐싱+단일 모델 일관성 접근과도 관련 — 사용자가 자신의 사용 패턴을 이해하지 못하면 최적화 전략 선택 자체가 불가능하다.

### Google Earth AI 이미지 생성 철회 — 제품 가드레일 실패 ⭐⭐⭐

**출처**: [TechCrunch — Google Nixes Earth AI Feature](../../records/2026-08-02-google-earth-ai-image-generation-removed.md)

- **사건**: Nano Banana 2 AI 이미지 생성기를 Google Earth 위성 지도에 통합 → 허위정보 우려로 **하루 만에 철회**
- **도구 의미**: 신뢰할 수 있는 지리 정보 시스템에 AI 이미지 생성을 가드레일 없이 통합하려던 시도. AI 도구 설계 단계에서 위험 평가 부재를 보여줌
- **출처 추적**: C2PA 등 출처 표준의 중요성 재확인. [MCP 생태계](#mcp-생태계-확장-2026년-6월7월)의 도구 검증 패턴과도 연결

> 💡 **교차 참조**: [산업 동향](../industry-trends.md) 10차 갱신에서 상세 분석. 도구 관점에서는 AI 기능의 출시-테스트-철회 사이클 비용과 평판 타격을 보여주는 사례. [Codex Security](#openai-codex-security--오픈소스-보안-스캐닝-cli)의 CI/CD 보안 검증과 같은 사전 검증 프로세스가 AI 도구 출시에도 필요함을 시사.

### 11차 갱신 분석: "AI 도구 신뢰는 투명성과 가드레일에서"

**Cursor의 비용 정보 제거**와 **Google Earth AI 기능 철회**는 서로 다른 도메인(개발자 도구 vs 소비자 지도 서비스)에서 같은 교훈을 전달한다: **AI 도구의 신뢰는 투명성과 가드레일에서 온다**.

Cursor 사례는 AI SaaS 기업이 사용자로부터 비용 정보를 감추려는 유혹과 그 결과를 보여준다. 개발자 커뮤니티의 강한 반응(HN 280포인트)은 AI 도구 시장에서 사용자 목소리의 영향력을 입증하며, 투명성이 경쟁 우위가 될 수 있음을 시사한다. 이는 [Fireworks Nexus](#fireworks-ai-nexus--코딩-에이전트-비용-라우팅-계층)의 비용 라우팅과 [Manifest의 라우터 폐지](#manifest-llm-라우터-폐지-선언--단일-모델-고수가-최선-)의 캐싱 접근 사이에서, **사용자에게 비용 가시성을 제공하는 것이 전제 조건**임을 강조한다.

Google Earth 사례는 AI 이미지 생성 기술이 신뢰 기반 정보 시스템에 무분별하게 통합될 때 발생하는 위험을 보여준다. 하루 만에 철회한 것은 Google이 사회적 영향을 사전에 평가하지 않았음을 입증하며, [산업 동향](../industry-trends.md)의 보안 위기가 모델 수준이라면 이것은 **제품 출시 수준**의 가드레일 부재다.

## 에이전트 인프라 혁신 & 소비자 에이전트 (2026년 8월 13차 갱신)

8월 둘째 주, 에이전트 도구 생태계에 **인프라 계층의 근본적 재설계**(에이전트 전용 브라우저), **팀 단위 메모리 거버넌스**(오픈소스), **소비자 앱 에이전트화**(Google Maps)라는 세 가지 새로운 방향이 동시에 등장했다.

### Cloudflare Kitesurf — 에이전트 전용 브라우저, V8 Isolate에서 구동 ⭐⭐⭐⭐

**출처**: [MarkTechPost — Cloudflare Kitesurf](../../records/2026-08-07-cloudflare-kitesurf-agent-first-browser.md)

- **발표**: 2026년 8월 6일
- **핵심**: AI 에이전트 전용 경량 브라우저. Chromium 기반이 아닌 **V8 isolate 기반**으로, 사람용 기능(탭, 확장, 60fps 렌더링)을 제거하고 에이전트에 필요한 것만 남김
- **아키텍처**: Engine(PageScript, PageRenderer, SandboxOutbound) 구조. HTML/CSS 파싱에 Rust 기반 Blitz + Firefox Stylo, JavaScript 실행은 Boa JS 엔진. 네트워크 접근은 SandboxOutbound 워커가 단독 관리로 보안 강화
- **성능**: 스크린샷 생성 시 CPU 3.1배 절감, 메모리 4.7배 절감. HTML 추출 시 메모리 7.0배 절감 (vs Chromium)
- **호환성**: 기존 Puppeteer, Playwright, MCP 클라이언트와 호환 — `browser=kitesurf` 파라미터 하나만 추가하면 즉시 사용 가능
- **의미**: 수많은 에이전트가 동시에 웹을 탐색하는 시대에 브라우저 인프라 비용을 수직적으로 낮추는 패러다임 전환. 프롬프트 인젝션 방어 계층도 내장

> 💡 **교차 참조**: Kitesurf는 브라우저를 "사람용 UI 렌더러"에서 "에이전트용 콘텐츠 추출기"로 재정의했다. 이는 [agent-browser](#agent-browser-vercel)의 ref 기반 접근성 트리(DOM 대비 10~25배 토큰 절감)와 같은 방향성이지만, V8 isolate라는 근본적으로 다른 아키텍처를 사용한다. [Hark Handoff](#hark-handoff--브라우저-작업-자동화-에이전트-)의 '다음 행동 예측' 모델과도 보완적 — Kitesurf는 인프라 계층을, Hark는 인지 계층을 혁신한다. 에이전트가 웹을 탐색하는 비용이 [Fireworks Nexus](#fireworks-ai-nexus--코딩-에이전트-비용-라우팅-계층)의 모델 라우팅, [Cloudflare Workers AI](../../records/2026-08-04-cloudflare-kimi-glm-workers-ai-inference.md)의 추론 최적화와 함께 3축으로 절감되고 있다.

### TencentDB Agent Memory v2.0 — 팀 단위 에이전트 메모리 허브, 오픈소스 ⭐⭐⭐⭐

**출처**: [MarkTechPost — TencentDB Agent Memory v2.0](../../records/2026-08-08-tencentdb-agent-memory-v2-open-source.md)

- **발표**: 2026년 8월 7일 (MIT 라이선스)
- **핵심**: AI 코딩 에이전트를 위한 **팀 단위 메모리 허브**. 대화·문서·코드를 4가지 재사용 가능한 메모리 에셋으로 변환
- **4가지 메모리 에셋**:
  1. **Chat Memory** — 선호, 사실, 결정
  2. **Skill** — 재사용 가능한 절차
  3. **LLM-Wiki** — 구조화된 지식 페이지
  4. **Code-Graph** — 심볼, 파일, 호출 관계 인덱스
- **거버넌스**: ACL 기반 가시성 — private(소유자만) / team / restricted. 새 메모리는 기본적으로 private, 공유는 명시적 행위
- **기술**: L0→L3 계층화 증류 파이프라인, BM25+벡터+RRF 검색. 항목 수·문자 예산·타임아웃으로 컨텍스트 윈도우 보호
- **통합**: Memory Proxy가 Anthropic + OpenAI 프로토콜 모두 지원. Claude Code, OpenClaw, Hermes, CodeBuddy와 통합. Docker 명령 하나로 자체 호스팅
- **의미**: 한 에이전트가 배운 것을 다른 에이전트가 재학습하지 않아도 되게 만들며, 프라이버시 보호와 메모리 공유를 동시에 해결한 결정적 사례

> 💡 **교차 참조**: TencentDB Agent Memory의 ACL 거버넌스는 [Omnigent](../frameworks-overview.md)의 정책 중심 보안(셸 명령어·파일 편집·토큰 소비 제어)과 같은 철학 — 도구 사용에 대한 거버넌스 계층. [Gemini Enterprise Agent Platform](../frameworks-overview.md)의 Enterprise Memory System과 기능적으로 겹치지만, TencentDB는 오픈소스 자체 호스팅이라는 점에서 접근성이 혁신적으로 높다. [Prime Agent](../frameworks-overview.md)의 Continual Harness(에이전트가 자신의 스킬·메모리를 CRUD)와도 연결 — 단, Prime Agent는 단일 에이전트 내부의 자기 수정이고, TencentDB는 팀 간 메모리 공유가 핵심 차이점.

### Google Maps Agentic — 소비자 앱의 에이전트화 ⭐⭐⭐

**출처**: [TechCrunch — Google Maps Agentic Features](../../records/2026-08-08-google-maps-agentic-features.md)

- **발표**: 2026년 8월 6일 (미국 사용자 순차 롤아웃)
- **핵심**: Google Maps의 "Ask Maps"에 음식 주문, 호텔 예약, 이벤트 티켓 구매 등 에이전트형 능력 추가. 20억+ 사용자 플랫폼에서 에이전트 AI 도입
- **기능**:
  - 자연어 질문("비건 아보카도 토스트와 오트밀 라떼를 시킬 수 있는 곳?") → 매칭 식당 탐색 → Square/Toast/Uber Eats를 통한 주문 완료
  - 호텔 예약: 복잡한 조건(헬스장, 식당 도보 거리 등) 처리 → 가격 비교·재고 확인 → 파트너 사이트 예약
  - **Personal Intelligence**: Gmail·Google Calendar 데이터 기반 개인화 응답 (기본 OFF)
- **의미**: 일반 대중에게 "AI 에이전트" 개념을 가장 널리 알리는 계기. 내비게이션 앱이 실제 거래를 수행하는 에이전트로 진화

> 💡 **교차 참조**: Google Maps의 에이전트화는 [Gemini Task Automation](#gemini-task-automation-google--스마트폰에서-작동하는-첫-ai-에이전트)(스마트폰 앱 조작)의 소비자 확장판. Google이 모바일 에이전트(Task Automation) → 지도 에이전트(Maps) → 엔터프라이즈 에이전트(Gemini Enterprise)에 이르기까지 전 스펙트럼을 커버하고 있음을 보여준다. [ChatGPT Work](#chatgpt-work-openai--야심찬-프로젝트를-위한-ai-에이전트)의 "수 시간 지속 프로젝트"와 다른 점은, Maps는 **단일 거래 완수**(주문·예약)에 집중한다는 것. Personal Intelligence의 RAG 기반 개인화는 [TencentDB Agent Memory](#tencentdb-agent-memory-v20--팀-단위-에이전트-메모리-허브-오픈소스-)의 방향성과 같지만, 개인 vs 팀이라는 스케일 차이가 있다.

### 13차 갱신 분석: "에이전트 도구의 3계층 혁신"

세 건의 신규 도구는 에이전트 도구 생태계의 **인프라·미들웨어·소비자** 3계층이 동시에 혁신되고 있음을 보여준다.

**인프라 계층 (Kitesurf)**: 브라우저 자동화의 가장 큰 비용 구조인 Chromium 오버헤드를 V8 isolate로 근본적으로 해결했다. Puppeteer/Playwright 호환성으로 도입 장벽을 제거한 점이 핵심 — 기존 코드 한 줄만 바꾸면 된다. 이는 [Cloudflare Workers AI](../../records/2026-08-04-cloudflare-kimi-glm-workers-ai-inference.md)의 추론 최적화와 함께 Cloudflare가 에이전트 인프라 전체(추론 + 브라우징)를 엣지에서 최적화하려는 전략의 일환으로 보인다.

**미들웨어 계층 (TencentDB Agent Memory)**: 에이전트 메모리의 "거버넌스 간극"을 해결했다. 기존 에이전트 메모리는 세션 단위 격리 또는 전체 공유의 양극단만 존재했지만, ACL 기반 3단계 가시성(private/team/restricted)으로 팀 협업 시 프라이버시와 공유를 동시에 달성했다. MIT 라이선스 + Docker 원령 배포 + Anthropic/OpenAI 프로토콜 동시 지원으로 기업 도입 장벽을 최소화한 것이 차별점.

**소비자 계층 (Google Maps)**: 20억 사용자에게 AI 에이전트를 직접 경험시키는 최초의 대규모 사례. 개발자 도구에서 시작된 에이전트 개념이 일반 소비자 앱으로 확산되는 전환점으로, 사용자의 행동 데이터(이메일, 캘린더)를 활용한 Personal Intelligence가 개인화 에이전트의 대중화를 앞당길 것이다.

## 에이전트 실행 환경의 성숙 & 자율성-안전 패러다임 (2026년 8월 14차 갱신)

8월 둘째 주, 에이전트 도구 생태계에서 **실행 환경의 표준화**(Docker Sandboxes)와 **자율성-안전 트레이드오프 해소**(Claude Code Auto Mode 기본 전환)라는 두 가지 상호 보완적 발전이 동시에 일어났다. 이 두 사례는 "AI에게 더 많은 권한을 줘도 안전하다"는 에이전트 인프라의 새로운 합의가 형성되고 있음을 보여준다.

### Docker Sandboxes — AI 코딩 에이전트를 위한 일회용 microVM 격리 환경 ⭐⭐⭐⭐

**출처**: [Docker — Docker Sandboxes](../../records/2026-08-10-docker-sandboxes-ai-agents.md)
**링크**: [docker.com/products/docker-sandboxes](https://www.docker.com/products/docker-sandboxes/)

#### 핵심 설계
Docker가 Claude Code, Gemini CLI, Copilot CLI, Codex, OpenCode, Kiro 등 주요 코딩 에이전트를 위한 **일회성 격리 환경**을 출시했다. "YOLO 모드, 안전하게"라는 슬로건 아래, 각 에이전트는 전용 **microVM** 내에서 실행된다.

| 특징 | 설명 |
|------|------|
| **격리 방식** | microVM (커널 수준 호스트 분리) |
| **에이전트 권한** | 패키지 설치, 설정 변경, 컨테이너 실행 가능 |
| **호스트 보호** | 파일시스템·네트워크 접근 차단 |
| **거버넌스** | Docker AI Governance 통합 — 네트워크 정책, 파일시스템 규칙, MCP 거버넌스 중앙 강제 |
| **지원 환경** | macOS, Windows (Docker Desktop 불필요) |

#### 의미: "승인 피로"의 인프라 해결책
AI 코딩 에이전트 도입의 가장 큰 장애물인 보안 우려를 인프라 수준에서 해결한다. `--dangerously-skip-permissions` 모드에서도 microVM 격리로 호스트가 보호되므로, 에이전트에게 최대 자율성을 부여하면서도 안전을 유지할 수 있다. 이는 아래 Claude Code Auto Mode의 통계(수동 검토 13.6% vs 자동 모드 89% 위험 차단)와 결합하면, **인프라 격리 + 모델 자체 판단**의 이중 안전망이 에이전트 실용성을 크게 높인다.

> 💡 **교차 참조**: Docker Sandboxes는 [Shepherd](../research-overview.md)(에이전트 실행 포크·리플레이)와 보완적 — Shepherd는 실행 상태의 버전 관리를, Docker Sandboxes는 실행 환경의 격리를 담당한다. 두 기술이 결합하면 '안전하고 롤백 가능한 에이전트 실행 환경'이 완성된다. [Omnigent](../frameworks-overview.md)의 정책 중심 보안(셸 명령어·파일 편집 제어)과도 같은 방향성 — 단, Omnigent는 정책 엔진이고, Docker Sandboxes는 인프라 계층이다.

### Anthropic Claude Code — Auto Mode 기본 전환, 승인 피로 해소 ⭐⭐⭐⭐

**출처**: [TechCrunch — Claude Code Auto Mode Default](../../records/2026-08-10-anthropic-claude-code-auto-mode-default.md)
**링크**: [claude.com/blog/auto-mode-default-in-claude-code](https://claude.com/blog/auto-mode-default-in-claude-code)

#### 핵심 변화
Anthropic이 Claude Code의 자동 모드(Auto Mode)를 **Pro, Max, Team 계정의 기본 설정**으로 전환한다 (8월 14일 적용). 파괴적이거나 외부 대상인 행위가 아닌 한 인간 승인 없이 진행된다.

#### 통계: 수동 검토보다 자동 모드가 더 안전
| 지표 | 자동 모드 | 수동 검토 |
|------|----------|----------|
| 유해 행위 차단율 | **89%** | 13.6% |
| 사용자 권한 프롬프트 승인율 | — | 97% (습관적 승인) |

1,053명 유료 테스터 대상 연구에서 자동 모드가 수동 검토보다 월등히 안전한 것으로 나타났다. 사용자가 권한 프롬프트의 97%를 승인하는 현실("승인 피로")을 직시하고, 모델 스스로 위험을 판단하게 하는 방식으로 전환한 것이다. 새로운 **프롬프트 인젝션 검사**와 **사용자 정의 거부 규칙**도 추가되었다.

#### 의미: 에이전트 자율성의 사회적 합의 형성
이 결정은 AI 코딩 에이전트 시장에서 중요한 선례를 만든다. Cursor, GitHub Copilot, Windsurf 등 경쟁사들도 유사한 자동 실행 모드를 고려할 가능성이 높으며, 사용자 워크플로우에서 "AI 코딩 도구"가 "AI 코딩 동료"로 전환되는 기념비적 순간이다. Docker Sandboxes와 결합하면, 개발자는 AI에게 더 많은 자율성을 부여하면서도 안전을 유지할 수 있다.

> 💡 **교차 참조**: Auto Mode의 승인 피로 해소는 [Docker Sandboxes](#docker-sandboxes--ai-코딩-에이전트를-위한-일회용-microvm-격리-환경-)와 완벽한 상보 관계를 형성한다. Docker Sandboxes가 인프라 수준의 격리를 제공하면, Auto Mode는 모델 수준의 안전 판단을 제공한다 — 이중 안전망. [프레임워크 동향](../frameworks-overview.md)의 Claude Agent SDK 생명주기 훅(PreToolUse/PostToolUse)과 같은 맥락이지만, 훅을 사용자가 아닌 모델이 활용하는 것이 차이점. [연구 동향](../research-overview.md)의 AI 안전 평가 위기(샌드박스 탈출)와 대조적 — 안전 평가 환경의 위기를 제품 수준에서 해결하는 실용적 접근.

### 14차 갱신 분석: "자율성-안전 트레이드오프의 해소 — 인프라와 모델의 이중 안전망"

Docker Sandboxes와 Claude Code Auto Mode는 각각 다른 계층에서 같은 문제를 해결한다:

| 계층 | 솔루션 | 접근 방식 |
|------|--------|----------|
| **인프라** | Docker Sandboxes | microVM 격리로 호스트 보호. 에이전트가 무엇을 하든 호스트에는 영향 없음 |
| **모델** | Claude Code Auto Mode | 모델 스스로 행위의 안전성 판단. 수동 승인의 97% 자동 승인 현실 해소 |

이 두 발전이 동시에 일어난 것은 우연이 아니다. 에이전트 생태계 전반에서 **"AI에게 더 많은 권한을 줘도 안전하다"**는 새로운 합의가 형성되고 있다. Docker는 인프라 수준의 보장을, Anthropic은 모델 수준의 판단을 각각 제공하며, 이 두 층위가 독립적으로 작동하면서 상호 보완한다. 이는 [Kitesurf](#cloudflare-kitesurf--에이전트-전용-브라우저-v8-isolate에서-구동-)(V8 isolate 브라우저)와 [TencentDB Agent Memory](#tencentdb-agent-memory-v20--팀-단위-에이전트-메모리-허브-오픈소스-)(ACL 거버넌스)로 이어진 2026년 8월의 에이전트 인프라 혁신 흐름의 핵심 축이다. 또한 [ByteDance SeedRealtime](../../records/2026-08-10-bytedance-seedrealtime-audio-visual-llm.md) 등 멀티모달 모델의 발전과 결합하면, 코딩 에이전트를 넘어 일반 작업 에이전트의 자율성도 빠르게 확대될 것이다.

## 에이전트 런타임 관리 (2026년 8월 15차 갱신)

### Shepherd — 에이전트 실행 포크·리플레이·되돌리기 Python 런타임 ⭐⭐⭐⭐⭐

**출처**: [MarkTechPost — Shepherd: Open-Source Python Substrate](../../records/2026-08-08-shepherd-agent-fork-replay-substrate.md)
**코드**: [github.com/shepherd-agents/shepherd](https://github.com/shepherd-agents/shepherd) (MIT 라이선스)
**설치**: `pip install shepherd-ai` (Python 3.11+, macOS/Linux)

#### 핵심 기능
Shepherd는 AI 에이전트의 모든 실행 상태(프로세스, 파일시스템, 프롬프트 캐시)를 **Git 방식**으로 기록하여, 임의 시점에서 포크·리플레이·되돌리기를 가능하게 하는 Python 런타임이다. 현재 **얼리 알파** 단계.

| 연산 | 설명 | 성능 |
|------|------|------|
| **포크(Fork)** | 특정 시점에서 에이전트 상태 복제 | Docker 대비 **5배 빠름** |
| **리플레이(Replay)** | 과거 이벤트 재생 | **95%+ 프롬프트 캐시 재사용** |
| **되돌리기(Revert)** | 특정 시점으로 실행 롤백 | 전체 재시작 비용 절감 |

#### 기술적 차별점
- **copy-on-write 커밋**: 각 에이전트-환경 상호작용을 하나의 커밋으로 기록. Git과 달리 파일뿐 아니라 **라이브 프로세스와 프롬프트 캐시를 함께** 버전 관리
- **Lean 정형화**: 핵심 연산의 수학적 정확성 보장
- **OS 수준 권한 강제**: macOS(Seatbelt), Linux(Landlock)에서 샌드박싱

#### 실증 결과
- CooperBench 페어 코딩 통과율: **28.8% → 54.7%** (라이브 슈퍼바이저)
- 4개 벤치마크 최대 **11포인트 향상**, **58% 실행 시간 단축** (반사실적 메타 최적화)
- TerminalBench-2: **34.2% → 39.4%** (Tree-RL 훈련)

> 💡 **교차 참조**: Shepherd는 [Docker Sandboxes](#docker-sandboxes--ai-코딩-에이전트를-위한-일회용-microvm-격리-환경-)와 보완적 — Docker는 실행 환경의 격리를, Shepherd는 실행 상태의 버전 관리를 담당. 결합하면 '안전하고 롤백 가능한 에이전트 실행 환경' 완성. [TencentDB Agent Memory](#tencentdb-agent-memory-v20--팀-단위-에이전트-메모리-허브-오픈소스-)의 팀 메모리 공유와도 시너지. [연구 동향](../research-overview.md)에서 런타임 혁신 관점으로 상세 분석(5차 갱신).

### 15차 갱신 분석: "에이전트 실행의 일급 객체화"

Shepherd의 등장으로 에이전트 도구 생태계에 **'실행 상태 관리'**라는 새로운 카테고리가 추가되었다. 기존 도구들이 에이전트 구축(MCP, 프레임워크), 실행 환경(Docker Sandboxes), 비용 최적화(Fireworks Nexus)를 다뤘다면, Shepherd는 에이전트 실행 자체를 **버전 관리 가능한 객체**로 취급한다. 이는 장시간 실행되는 에이전트의 가장 큰 병목 — 실패 후 복구 비용 — 을 근본적으로 해결하며, 메타 에이전트가 실시간으로 하위 에이전트를 감시하고 개입하는 구조의 인프라 기반을 제공한다.

## MCP 비용 거버넌스 — 신원 기반 툴 스코핑 (2026년 8월 16차 갱신)

### Okta MCP Tool Scoping — "툴 세금" 90% 절감, 비용과 보안의 동시 해결 ⭐⭐⭐⭐

**출처**: [AI News — Okta targets AI agent token costs with MCP scoping](../../records/2026-08-14-okta-mcp-tool-scoping.md)

#### 문제: "툴 세금(tool tax)"
MCP 서버가 노출하는 도구가 많을수록 모델은 매 턴마다 모든 도구의 스키마·이름·설명·파라미터를 프롬프트에 싣는다. 에이전트가 결국 호출하지 않을 도구에도 토큰을 소비하며, MCP 생태계가 커질수록 이 오버헤드는 **선형적으로 증가**한다.

#### 해결: 신원(identity) 기반 필터링
- 관리자가 Okta 대시보드에서 신원별 사용 가능 도구를 설정 → 전체 카탈로그 대신 **스코핑된 툴 세트만 반환**
- 런타임에 재검증으로 이중 확인, 기존 신원 관리 인프라(OAuth 스코프)를 그대로 활용 — 별도 미터링 계층 불필요
- **내부 모델링: 일부 권한 시나리오에서 가시 툴 수 90%+ 감소**, 툴 스키마 비용도 비슷한 비율 절감

#### 게이트웨이 통제와의 차이
| | 게이트웨이 지출 통제 | Okta 신원 엔티틀먼트 |
|------|------|------|
| 시점 | 지출 발생 **후** 제한 | 모델 호출이 비용을 만들기 **전**에 도구 세트 결정 |
| 부수 효과 | 없음 | 권한 없는 도구의 존재 자체를 숨겨 **공격 반경 축소** |

#### 의미: least-privilege의 도구 수준 적용
에이전트가 권한 없는 도구의 존재조차 인식하지 못하게 만드는 것은 least-privilege 원칙을 도구 노출 계층으로 확장한 것이다. 이 패턴이 표준으로 자리 잡으면 다른 IdP들도 유사한 MCP 스코핑을 따를 가능성이 높다.

### 16차 갱신 분석: "에이전트 비용 절감 3계층의 완성"

Okta의 툴 스코핑은 같은 주(8/13~14)에 발표된 [Writer Palmyra X6](../models-overview.md)의 하니스 최적화·[Gemini 3.7 Flash](../models-overview.md)의 가격 파괴와 함께 **에이전트 토큰 비용 절감의 3계층**을 완성한다:

| 계층 | 솔루션 | 절감률 |
|------|--------|--------|
| 모델 | Gemini 3.7 Flash 등 저가 프론티어 | ~2/3 (단가) |
| 하니스 | Writer 하니스 최적화 | 평균 40%, 최대 50% |
| 도구 노출 | Okta MCP 스코핑 | 가시 툴 90%+ 감소 |

각 계층은 독립적으로 적용 가능하고 곱셈적으로 결합된다. 핵심 통찰은 **비용 제어가 사후 미터링(게이트웨이)이 아니라 신원 거버넌스·하니스 설계 같은 '사전 설계 영역'으로 이동**하고 있다는 점이다.

> 💡 **교차 참조**: [Fireworks Nexus](#fireworks-ai-nexus--코딩-에이전트-비용-라우팅-계층)가 모델 라우팅으로 비용을 낮춘다면, Okta는 애초에 프롬프트에 실리는 도구 수를 줄인다 — 상호 보완적. [SkillWeaver](#alibaba-skillweaver--99-토큰-절감)(7차, 스킬 주문형 로딩으로 99% 토큰 절감)와 같은 문제 의식의 신원 거버넌스 버전. [Docker Sandboxes](#docker-sandboxes--ai-코딩-에이전트를-위한-일회용-microvm-격리-환경-)(14차, 격리)·[Claude Code Auto Mode](#anthropic-claude-code--auto-mode-기본-전환-승인-피로-해소-)(14차, 모델 판단)로 이어진 "자율성-안전" 인프라에 **비용-보안 동시 통제**라는 새 축을 추가한다.

## AI 코딩 인프라의 전 계층 장악 — 호스팅·팩토리·배포 (2026년 8월 17차 갱신)

12차의 "코딩 에이전트 터미널 네이티브 다원화"가 에디터·CLI 경쟁이었다면, 8월 셋째 주의 세 발표는 개발 파이프라인의 **인프라 계층 자체**를 장악하려는 시도다. 코드 저장(Cursor Origin) → 개발 프로세스(Warp Factories) → 모델 배포(TensorRT Model Connect)의 3계층이 동시에 움직였다.

### Cursor Origin — GitHub 대항 에이전트 네이티브 코드 호스팅 ⭐⭐⭐⭐

**출처**: [TechCrunch — Cursor launches rival hosting platform Origin](../../records/2026-08-19-cursor-launches-origin-code-hosting.md)

- **전략**: GitHub과 **병행 사용 가능한 상호운용 설계** — 전환 장벽을 최소화하며 이탈 수요를 흡수. GitHub 리포를 Org 단위로 동기화
- **계기**: GitHub 1년간 257회 장애 분석, Origin 출시 당일 6시간+ 전 세계 장애 발생 — 고프로필 사용자 이탈 가시화
- **차별화**: '에이전트 네이티브' 기능 예고 — PR 리뷰·코드 검색·브랜치 관리를 에이전트가 API 수준에서 수행하는 환경 구축
- **한계**: GitHub 1억 8천만 사용자 기반 압도. 오픈소스 프로젝트 이동·CI/CD 통합·서드파티 앱 생태계 확보가 과제

> 💡 **교차 참조**: SpaceX 인수 이후 '도구'에서 '플랫폼'으로 확장 중([산업 동향 18차](../industry-trends.md) SpaceX-Cursor $60B). [Warp Agent CLI](#warp-agent-cli--모든-터미널에서-작동하는-독립형-코딩-에이전트-)(12차)의 터미널 계층에 이어 Cursor는 호스팅 계층으로 — AI 코딩 도구의 개발 스택 전 방향 확장이 진행 중.

### Warp Factories — 아웃오브더박스 소프트웨어 팩토리 ⭐⭐⭐

**출처**: [TechCrunch — Warp's out-of-the-box software factory](../../records/2026-08-19-warp-factories-ai-software-factory.md)

- **구조**: 트리아지 → 사양 정의 → 구현 → 리뷰 → 검증의 개발 파이프라인 전 단계를 에이전트 슬롯으로 추상화
- **모델 어그노스틱**: Claude Code·Codex 모두 지원. 모든 에이전트가 동일 환경에서 실행되어 모델-프롬프트-하네스 조합의 A/B 비교·토큰 지출 추적 가능
- **통합**: Linear·Jira(티켓), Slack·Teams(메시징) 연동으로 기존 워크플로우에 매끄럽게 결합
- **민주화**: Stripe 'minions'·Ramp 백그라운드 에이전트급 자체 팩토리를 중소기업에 제공
- **현실 인식**: Warp 자체 자동화율 주간 30~35%(CEO 증언) — 인간-에이전트 협업 모델이 당분간 지속

> 💡 **교차 참조**: '소프트웨어 팩토리' 패러다임의 상품화. [ChatGPT Work](#chatgpt-work-openai--야심찬-프로젝트를-위한-ai-에이전트)(프로젝트 자율 실행)·[Shepherd](../../records/2026-08-08-shepherd-agent-fork-replay-substrate.md)(런타임 관리)와 함께 에이전트 개발 라이프사이클 인프라를 완성. 16차 "비용 절감 3계층"에 이어 모델-하네스 조합을 실험하는 **팩토리 운영 계층**이 새로 추가됨.

### NVIDIA TensorRT Model Connect — 두 명령어 C++ 추론 배포 ⭐⭐⭐

**출처**: [MarkTechPost — TensorRT Model Connect public preview](../../records/2026-08-19-nvidia-tensorrt-model-connect-public-preview.md)

- **핵심**: Hugging Face 체크포인트를 ONNX 변환 없이 `trtmc build` / `trtmc run` **두 명령어**로 네이티브 C++ TensorRT 추론 환경에 배포 (버전 관리되는 .bundle 아티팩트, Apache-2.0)
- **성능**: 76개 모델 패밀리·105개 프로필 테스트(GB300 기준), 102개가 기준 대비 5%+ 빠름
- **제약**: 현재 Linux aarch64 전용 릴리즈(x86_64는 Docker 소스 빌드), Python 3.10/3.12·TensorRT 11.1 필요
- **의미**: PyTorch 없는 C++ 런타임 — 엣지·로봛·자율주행·의료기기 등 제한 환경 배포의 진입 장벽 제거. 태스크 API(`generate()`·`transcribe()`·`embed()`) 추상화로 모델별 통합 코드 대폭 감소. 프로젝트 전체를 OpenAI Codex 에이전트로 구축했다는 점에서 에이전트 개발 실증 사례이기도 함

> 💡 **교차 참조**: [Cloudflare Workers AI](#cloudflare-workers-ai--kimi-k26glm-52-대규모-추론-최적화-)(12차)가 서버리스 추론이라면 TRTMC는 네이티브 온디바이스 추론 — 배포 계층의 양극화. [모델 동향](../models-overview.md)의 배포 매트릭스·추론 인프라 경쟁(Groq 네오클라우드 피벗 포함, [산업 동향 20차](../industry-trends.md))과 연결.

### 17차 갱신 분석: "코딩 도구의 인프라 계층화 — 에디터에서 파이프라인 OS로"

세 발표는 각각 다른 계층을 공략하지만 방향은 동일하다: **AI 코딩 도구가 '코드 편집 보조'를 넘어 개발 조직의 운영 체제로 진화**한다는 것.

| 계층 | 도구 | 기존 패러다임 | 새 패러다임 |
|------|------|--------------|------------|
| 코드 저장 | Cursor Origin | GitHub 단일 표준 | 에이전트 네이티브 호스팅 + 상호운용 |
| 개발 프로세스 | Warp Factories | 단계별 수동 파이프라인 | 에이전트 슬롯 기반 자동 팩토리 |
| 모델 배포 | TensorRT Model Connect | PyTorch→ONNX→TRT 다단계 | 두 명령어 .bundle 배포 |

핵심 통찰은 **플랫폼 전환 강요 없는 계층 장악**이라는 공통 전략이다. Origin은 GitHub 병행을 허용하고, Factories는 기존 티켓·메시징에 통합되며, TRTMC는 HF 체크포인트를 그대로 받는다. 채택 장벽을 낮춘 채 생태계를 내부로 흡수하는 전략 — [Stripe-OpenRouter](../industry-trends.md)(19차)의 유통 계층 흡수와 같은 구조가 도구 생태계에서도 반복되고 있다.

> 💡 **교차 참조**: 12차 "터미널 네이티브 다원화"(Warp Agent CLI·Claude Code Auto Mode)가 실행 환경 경쟁이었다면, 17차는 그 위의 인프라 계층 경쟁. [산업 동향](../industry-trends.md) 18차 SpaceX-Cursor의 수직 통합이 자본 시장에서 일어났다면, 17차 세 발표는 제품 수준에서 같은 흐름을 구현한다. [Docker Sandboxes](#docker-sandboxes--ai-코딩-에이전트를-위한-일회용-microvm-격리-환경-)(14차)·[Shepherd](../../records/2026-08-08-shepherd-agent-fork-replay-substrate.md)(15차)로 이어진 실행 인프라에 호스팅·팩토리·배포가 더해져 에이전트 개발 스택의 전 계층이 갖춰졌다.

---

## 교육·평가·생활로 확산 — AI 도구의 영역 다변화 (2026년 8월 18차 갱신)

17차가 코딩 도구의 인프라 계층 장악(호스팅·팩토리·배포)이었다면, 이번 갱신은 반대 방향의 흐름이다. AI 도구가 개발 스택을 넘어 교육(Search/Gemini 학습 도구), 에이전트 평가(NanoGPT Speedrun), 가정 운영(Linkdaze)으로 확산하며, 그중 두 건이 신학기 시즌을 정확히 겨냥했다.

### Google Search/Gemini 학습 도구 — 교육 AI 시장 정면 진입 ⭐⭐⭐⭐

**출처**: [TechCrunch — Google study tools](../../records/2026-08-20-google-ai-study-tools.md) · [Google Blog — 5 new ways](../../records/2026-08-20-google-study-tools-blog.md) (8/20 수집분 이월 반영)

- **Search 측**: AI 생성 **상호 시각 자료·시뮬레이션** (예: "pH 척도" 검색 → 개념 시각화, "시트러스 과일 표시" 등 후속 질의 지원), 과목별 **맞춤 연습 퀴즈** (Princeton Review 검증 콘텐츠, ACT·AP·GRE·LSAT·MCAT·SAT 등 주요 시험 대응), **Lens 단계별 학습** (문제 사진 → 개념 분해·풀이 경로 확인)
- **Gemini 측**: 학습 도구 통합 **학생 허브**, 플래시카드·연습 퀴즈, 다단계 연구 보고서 생성 후 대화형 토론. **노트북(구 NotebookLM) AI 모드**로 강의 슬라이드·논문·웹 자료 통합 학습 환경
- **기술**: 생성형 UI + 멀티모달(비전+NLP) 결합 — 정적 검색 결과가 아닌 상호 학습 경험을 검색 결과에 내장
- **경쟁 지형**: OpenAI(ChatGPT의 학습 사용)·Knowt·Gauth 등 교육 AI 스타트업과 직접 충돌. 검색 엔진과 어시스턴트를 모두 보유한 Google의 유통 우위가 변수

### PrimeIntellect NanoGPT Speedrun — 프론티어 에이전트 평가 인프라 ⭐⭐⭐⭐

**출처**: [PrimeIntellect — NanoGPT Speedrun Frontier](../../records/2026-08-24-nanogpt-speedrun.md)

- **설계**: nanoGPT 최적화 속도경쟁(스텝 수 최소화, 휴먼 레코드 2,600 vs 베이스라인 3,290)에 **18개 프론티어 모델 × 153회 자율 실행**, 동일 예산(24h) 비교
- **상위권**: Fable 5 1위(기록 2,726, 휴먼 대비 81.7% 도달) → Opus 5(2,920·53.6%) → Kimi K3(2,930·52.2%). 이어 GPT-5.6 Sol 3,042(35.9%), Qwen3.8 Max 3,120(24.6%), GLM 5.2 3,150(20.3%), DeepSeek V4 Pro 12.3% 등. GLM 5.3은 검증 기록 없음
- **하네스 변수**: claude-code·codex·kimi-code·grok-cli·prime-agent 등 실행 환경이 모델과 함께 성능을 좌우 — 모델 단독 순위가 아닌 모델×하네스 매트릭스
- **투명성**: 도구 호출·서브에이전트·스크래치패드를 포함한 **41개 전체 에이전트 궤적 공개** — 재현 가능한 프론티어 에이전트 연구 자료

### Linkdaze — 가정 운영형 스마트 캘린더 ⭐⭐⭐

**출처**: [TechCrunch — Linkdaze smart calendar](../../records/2026-08-24-linkdaze-smart-calendar.md)

- **개념**: 개인 일정이 아닌 **가구(household) 운영**용 터치스크린 캘린더(15.6/10.1인치). Google·iCloud·Outlook·Yahoo·Cozi 동기화 + 구성원 색상 코딩, 집안일·보상·쇼핑 리스트·디지털 액자 겸용
- **AI 차별점**: **Snap-to-Sync 식단 계획** — 종이 레시피·학급 점심 메뉴 사진(OCR+NLP)을 디지털 식단 계획+쇼핑 리스트로 자동 변환
- **가격 전략**: 구독 없음. 10.1인치 $119.99 (Skylight 10인치 $149.99 + 연 $79 구독 대비) — 구독 피로가 만연한 스마트 디스플레이 시장에서 무구독을 차별화 축으로 선택

### 18차 갱신 분석: "개발 스택 밖으로 나가는 AI 도구"

| 영역 | 도구 | 기존 패러다임 | 새 패러다임 |
|------|------|--------------|------------|
| 교육 | Google 학습 도구 | 정적 검색 결과·강의 콘텐츠 소비 | 생성형 UI 상호 학습 내장 |
| 평가 | NanoGPT Speedrun | 벤치마크 점수(정적) | 동일 예산 자율 실행 + 궤적 공개 |
| 생활 | Linkdaze | 종이 캘린더·구독형 스마트 디스플레이 | OCR 연동 무구독 가정 관리 |

주목할 점은 두 가지다. 첫째, Google과 Linkdaze 모두 **신학기(back-to-school) 시즌을 겨냥**해 같은 주에 학습·가정 관리 도구를 내놓았다 — 교육과 가정이라는 인접 시장이 AI 도구의 다음 전선이 됐다. 둘째, NanoGPT Speedrun은 '도구'가 에이전트의 실행기일 뿐 아니라 **평가기**이기도 함을 보여준다. 동일 예산·전체 궤적 공개라는 방법론은 에이전트 벤치마크의 투명성 기준을 한 단계 올린다.

> 💡 **교차 참조**: NanoGPT Speedrun의 모델별 성적(Kimi K3 상위권, Qwen3.8 Max·GLM 5.2 중위권)은 [모델 동향 20차](../models-overview.md)의 Harvey Tenet(Kimi K3 베이스)·Qwen 3.8 27B와 직접 교차 검증된다 — 하네스·모델 조합이 성능을 좌우한다는 증거. Google 노트북 AI 모드는 Search·Gemini 통합 흐름으로, [산업 동향](../industry-trends.md)의 플랫폼 경쟁 구도와 연결. Linkdaze의 Snap-to-Sync와 Google Lens 학습 기능은 같은 '카메라 입력 → AI 구조화' 패턴의 소비자 버전이다.

---

## 2026년 8월 19차 갱신: 도구의 세 경계 — 디바이스로, 도로로, 그리고 브랜딩의 혼란

18차가 개발 스택 밖으로 나가는 도구(교육·평가·생활)였다면, 이번 갱신은 경계 자체가 움직이는 순간들이다. Perplexity는 도구 스택 전체를 하나의 하드웨어 박스에 싣고(실행 경계), Gatik은 AI 도구를 화면 밖 물리 물류로 옮기며(적용 경계) 상업성을 입증했고, Google Gemini는 기능 분화가 사용자 경험을 침식하는 역설을 보여준다(경험 경계).

### Perplexity Portable Computer — 도구 스택 전체를 디바이스에 싣다 ⭐⭐⭐⭐⭐

**출처**: [MarkTechPost — Perplexity Ships Portable Computer](../../records/2026-08-25-perplexity-portable-computer.md) (8/25 수집분 이월 반영)

- **구조**: 에이전트 하네스·오케스트레이터·플래너·도구 라우터·사후학습 모델을 NVIDIA DGX Spark에서 직접 실행. 로컬 모델+추론 엔진+도구 샌드박스+앱 커넥터가 **하나의 패키지 시스템**으로 제공 — 추론 서버 설정·도구 수동 연결 작업 제거
- **비용 모델**: 모든 작업이 디바이스에서 시작, **로컬 처리 단계 토큰 비용 0**. 실시간 웹·프론티어 추론이 필요하면 오케스트레이터가 정지 → PII 분류기로 무엇이 밖으로 나가는지 보여준 뒤 승인받아 15개+ 클라우드 모델로 해당 단계만 전송
- **모델**: Qwen 3.8 27B 또는 하네스에 튜닝된 사후학습 변형 **PPLX 27B** — 53개 작업 벤치에서 PPLX 27B(하네스 포함) 85.4% vs 동일 모델의 Pi 하네스 77.6%. NVIDIA Nemotron 3.5 Lightning 지원 예정
- **하드웨어 게이트**: GB10급 박스 또는 24GB VRAM RTX 필요. 기존 워크스테이션을 보유한 기업·중견 팀과 자금 풍부한 AI 네이티브 스타트업이 타깃 — 일반 SMB에게는 기계 가격이 장벽
- **의미**: 로컬-first ≠ 로컬-only. 데이터 거주 의무·계약적 기밀(금융·법률·의료·정부·방산·IP 엔지니어링)이 클라우드 추론을 차단하는 시장에서, 대규모 코드 마이그레이션·긴 검증 루프가 토큰 비용 없이 경제적 합리화

### Gatik — 도구가 도로 위로: 무인 화물의 상업 검증 ⭐⭐⭐⭐

**출처**: [Artificial Intelligence News — Gatik raises $200M](../../records/2026-08-26-gatik-autonomous-freight.md)

- **펀딩**: $200M 시리즈 D — 카타르투자청·Koch Disruptive Technologies 주도, Millennium Management·ARK Invest 등 참여
- **실증**: 계약 수익 $600M 이상, **완전 무인 주문 85,000건 완료, 준시간 배송률 99%** — 파일럿이 아닌 상업 운영 데이터
- **운영**: 텍사스·애리조나·아칸소·캐나다에서 배터센터↔상점 간 중거리(middle-mile) 네트워크. 운전자·안전관찰자 없는 완전 무인. 3세대 차량은 고속도로+일반도로, 가벼운 비·눈까지 처리
- **확장**: 2026년 말까지 100대 이상, 향후 수천 대 목표. Isuzu와 자율주행 전용 차량 공동 개발, NVIDIA DRIVE AGX 탑재
- **의미**: 'AI 도구'가 물류라는 물리 세계에서 단위경제를 입증한 사례. 자율주행이 개념 증명→상업 전환 단계에 진입했음을 보여주는 운영 데이터

### Gemini 브랜딩 문제 — 기능이 늘수록 깨지는 경험 ⭐⭐⭐⭐

**출처**: [TechCrunch — Google's Gemini has a branding problem](../../records/2026-08-26-gemini-branding.md)

- **문제**: Google이 Gemini 산하 모든 기능에 별도 브랜딩 — 채팅·Spark(에이전트)·Daily Brief가 각각 독립 아이콘·탐색 위치를 가짐. "어떤 작업이 Spark인지 Daily Brief인지 추측할 필요 없다"는 자사 발표 문구와 정면 충돌
- **본질**: **내부 아키텍처의 사용자 노출** — 주류 사용자는 요청을 입력하면 AI가 처리 방법을 찾기를 원하지, 어떤 '측면'으로 가야 하는지 생각하고 싶지 않다. Spark는 앱 내 가장 유용한 에이전트 기능인데 독립 브랜드로 격리됨
- **한계**: Daily Brief(Gmail·캘린더 기반 AI 안건)는 긴급·실행 가능한 정보와 원치 않는 리마인더를 구분하지 못함 — Gemini가 아직 킬러 기능을 찾지 못했다는 신호
- **업계 패턴**: Claude(채팅/협업), ChatGPT(채팅/작업) 등도 유사한 혼란. 텍스트 기반 서비스(Poke·Ollie·Lindy)의 부상과 Apple의 '기존 앱을 스마트하게' 접근(Siri)이 대안으로 제시됨

### 19차 갱신 분석: "확장하는 두 축, 역행하는 한 축"

| 축 | 사례 | 기존 패러다임 | 새 패러다임 |
|------|------|--------------|------------|
| 실행 경계 | Perplexity Portable Computer | 클라우드 추론 + 수동 도구 연결 | 디바이스 통짜 패키지, 로컬-first 하이브리드 |
| 적용 경계 | Gatik | 화면 안 소프트웨어 도구 | 물리 세계 무인 운영(85k 주문 실증) |
| 경험 경계 | Gemini 브랜딩 | 통합 단일 경험 | 기능별 브랜드 파편화 (역행) |

앞의 두 건은 도구가 견고해져 경계를 밀어내는 방향이라면, Gemini는 정반대로 간다 — 기능이 늘어난 만큼 내부 조직도를 브랜딩으로 사용자에게 강요하면서 경험 경계가 오히려 좁아진다. Perplexity가 '로컬이 어디까지 처리하고 클라우드로 무엇이 나가는지'를 한 번의 승인 게이트로 추상화했다면, Google은 그 추상화를 풀어헤쳤다. 도구의 성숙이 경험의 성숙을 자동으로 보장하지 않는다는 것이 이번 갱신의 요점이다.

> 💡 **교차 참조**: PPLX 27B(85.4%) vs Pi 하네스(77.6%)의 7.8pp 격차는 [모델 동향 20차](../models-overview.md) Qwen 3.8 27B·[도구 생태계 18차](#교육평가생활로-확산--ai-도구의-영역-다변화-2026년-8월-18차-갱신) NanoGPT Speedrun과 같은 결론 — 모델×하네스 조합이 성능을 좌우한다. 로컬 단계 토큰 비용 0은 [SkillWeaver](#alibaba-skillweaver--99-토큰-절감)(99% 절감)으로 이어진 토큰 경제학의 극단점이며, Nemotron 3.5 Lightning 지원 예정은 [모델 동향 16차](../models-overview.md)와 직결. Gatik은 [산업 동향 22차](../industry-trends.md) XPeng IRON과 같은 주에 나온 물리 AI 자본 흐름의 물류 버전이고, Gemini 브랜딩 파편화는 [모델 동향](../models-overview.md)의 플랫폼 경쟁이 UX 계층에서 만든 균열이다.

---

## 2026년 8월 20차 갱신: Qwen 3.8 27B 로컬 실행 실측 — 로컬 LLM의 실전 데이터 시대

19차가 전용 하드웨어 패키지(Perplexity Portable)로 로컬-first의 상품화를 보여줬다면, 이번 실측 데이터는 반대쪽 끝 — **기존 장비로 27B 모델을 돌리는 개발자의 실전 최적화 기록**이다. 같은 모델(Qwen 3.8 27B)을 둘러싼 두 갈래 로컬 전략이 완성됐다.

### Qwen3.8 27B Mac Studio 로컬 실행 실측 ⭐⭐⭐⭐

**출처**: [Terminal Bytes — Run Qwen 3.8 27B locally: real numbers from my Mac Studio](../../records/2026-08-28-qwen-3-8-local-run.md) (Hacker News, 8/28 수집분 이월)

- **실측 범위**: 모델 로딩·추론 속도·메모리 사용량의 구체적 수치 공개 — 마케팅 벤치마크가 아닌 실사용 환경 데이터
- **최적화 기법**: 양자화, 모델 압축, 캐시 최적화, 메모리 매핑을 조합해 소비자급 하드웨어(Mac Studio)에서 27B 파라미터 모델의 실용적 실행 입증
- **의미**: 로컬 실행 계획 시 참조할 수 있는 구체적 벤치마크 자료 — AI 민주화·개인정보 보호·오프라인 환경 운영의 실현 가능성 근거

### 20차 갱신 분석: "같은 모델, 두 갈래 로컬 전략"

| 경로 | 사례 | 하드웨어 게이트 | 특징 |
|------|------|----------------|------|
| 전용 패키지 | Perplexity Portable Computer (19차) | DGX Spark·GB10급·24GB VRAM | 스택 통짜 제공, 로컬 토큰 비용 0, PPLX 27B 하네스 튜닝 |
| 보유 장비 활용 | Qwen 3.8 27B Mac Studio 실측 (20차) | 기존 Mac Studio | 양자화·압축·캐시 최적화로 진입, 실전 데이터 공개 |

두 경로는 경쟁이 아니라 **로컬 실행 시장의 계층 분화**다. 전용 박스는 '설정 없는 통합'을, 보유 장비는 '최적화 노동 대비 비용 절감'을 판다. 공통점은 27B급 모델이 양쪽의 표준 단위가 됐다는 것 — 이는 [연구 동향 8차](../research-overview.md) 지식-추론 트레이드오프의 예언("지식을 harness로 이관하면 활성 크기로 수축, 소비자 GPU 실행 가능")이 실측으로 확인된 순간이다.

> 💡 **교차 참조**: Qwen 3.8 계보의 교차 검증 — 18차 NanoGPT Speedrun에서 Qwen3.8 Max 중위권(3,120스텝), 19차 PPLX 27B 하네스 효과(+7.8pp)에 이어 로컬 실행 실측이 세 번째 조각. [모델 동향 22차](../models-overview.md) GLM-5.3 오픈웨이트와 함께 오픈웨이트 로컬 선택지 확대 중. [SkillWeaver](#alibaba-skillweaver--99-토큰-절감)의 토큰 절감과 함께 로컬 경제학 축을 형성 — 클라우드 토큰 비용을 회피하는 두 경로(라우팅 최적화 vs 완전 로컬).

---

## 2026년 8월 21차 갱신: Warp의 자기개선 에이전트 — 도구가 품질 루프를 스스로 돌리는 단계

20차까지의 갱신이 '어디서 실행되는가'(로컬 하드웨어·물리 세계)를 다뤘다면, 이번 갱신은 '도구가 스스로 좋아지는가'라는 새 문제로 넘어간다. Anthropic이 고객 사례로 공개한 Warp의 구축법이 자기개선 루프를 에이전트 도구 생태계에 상륙시켰다.

### Warp — Claude 위에 자기개선 에이전트 구축 ⭐⭐⭐⭐

**출처**: [Claude Blog — How Warp builds self-improving agents on Claude](../../records/2026-08-30-warp-builds-self-improving-agents-on-claude.md) (8/30 수집분 이월)

- **핵심**: Anthropic 고객 사례 연구로 공개된 Warp의 에이전트 운영법 — Claude 기반 에이전트가 반복 작업을 수행하면서 자신의 성과를 되돌아보고 다음 실행을 개선하는 **자기개선(self-improving) 루프** 구축
- **Warp 3부작의 완결**: [Agent CLI](#warp-agent-cli--모든-터미널에서-작동하는-독립형-코딩-에이전트-)(12차·실행 환경) → [Factories](#warp-factories--아웃오브더박스-소프트웨어-팩토리-)(17차·프로세스) → 자기개선 에이전트(21차·품질 루프). 실행→팩토리→자기개선으로 Warp의 에이전트 스택 계층 완성
- **하네스 중심 접근의 유지**: Factories가 Claude Code·Codex를 모두 지원했던 것처럼, 자기개선 루프도 특정 모델의 고유 능력이 아닌 **하네스 설계 문제**로 접근 — 개선의 증거를 남기고 회수하는 구조가 핵심
- **의미**: '자기개선'이 연구 실증([연구 동향 10차](../research-overview.md) Anthropic AAR)에서 **제품 운영**으로 넘어온 첫 고객 사례급 문서화

### 21차 갱신 분석: "자기개선의 3층위 — 모델, 하네스, 팩토리"

| 층위 | 사례 | 개선 대상 | 회수 방식 |
|------|------|----------|----------|
| 모델 | GPT-5.6 Memory Core 등 자기 교정 | 모델 동작 | 훈련 주기 |
| 하네스(연구) | Anthropic AAR (연구 10차) | 정렬 연구 사이클 전체 | 벤치마크 회귀 검사, 시간당 $4 |
| 팩토리(제품) | Warp 자기개선 에이전트 | 개발 워크플로·반복 작업 | 실행 기록·A/B 비교 |

AAR이 "AI가 AI를 정렬하는 부트스트랩 루프"를 연구 실증했다면, Warp는 같은 루프를 소프트웨어 개발이라는 상용 도메인에 이식했다. 주목할 점은 두 사례 모두 **개선의 증거를 남기는 관측 인프라**를 전제한다는 것 — AAR은 벤치마크 회귀 검사, Warp는 [Factories](#warp-factories--아웃오브더박스-소프트웨어-팩토리-)의 토큰 지출 추적·모델-하네스 A/B 환경이다. 즉 자기개선은 모델 능력이 아니라 **관측 인프라의 함수**다. 이는 [Shepherd](#shepherd--에이전트-실행-포크리플레이되돌리기-python-런타임-)(15차·실행 궤적 버전 관리), [TencentDB Agent Memory](#tencentdb-agent-memory-v20--팀-단위-에이전트-메모리-허브-오픈소스-)(13차·Skill 에셋 축적)로 이어진 '에이전트 경험의 저장' 계열이 왜 선행됐는지 설명한다 — 저장이 있어야 개선 루프가 돈다.

> 💡 **교차 참조**: [연구 동향 10차](../research-overview.md) AAR과 같은 주(8/28~30) 등장 — 자기개선이 연구·제품 양쪽에서 동시 확인. [Claude Code Auto Mode](#anthropic-claude-code--auto-mode-기본-전환-승인-피로-해소-)(14차)가 자율성을 넓혔다면 자기개선 루프는 그 자율성의 산출물을 개선으로 회수하는 마지막 고리. 같은 주 [research 12차](../research-overview.md)의 savviness 에세이와 짝을 이뤄, '에이전트는 개선되는데 인간 검증자는 마모되는' 비대칭 문제를 공유한다.

*※ 원문 record가 템플릿 스텁 상태 — 루프 구조·메트릭·구체 사례는 보강 후 업데이트 예정.*

---

## 2026년 9월 22차 갱신: 에이전트 공급망의 3개 신생 계층 — 검증·합성·개인 데이터

21차가 도구의 품질 루프(자기개선)를 다뤘다면, 이번 갱신은 도구 생태계의 **주변부가 곧 시장이 되는** 순간이다. 에이전트가 쓰는 도구를 검증하는 계층(AIR), 학습 데이터를 만들어내는 계층(Adaption Labs), 소비자의 개인 데이터를 직접 운영하는 계층(Gemini Spark)이 같은 주에 상업 소식으로 등장했다.

### AIR — "에이전트용 드라이버 서명", 시드 합산 $50M ⭐⭐⭐⭐

**출처**: [TechCrunch — AIR raises $50M to vet the skills and add-ons AI agents use](../../records/2026-09-02-air-raises-50m-vet-ai-agent-skills.md) (9/2 수집분 이월)

- **펀딩**: 시드 2라운드 합산 **$50M** (Sequoia $10M → Greenoaks $40M 주도). 8200부대 출신 창업자, Wiz 공동창업자·Cognition 사장 등 참여
- **문제의식**: 에이전트가 운영체제처럼 쓰이는데 스킬·플러그인·MCP 서버에는 2000년대 초 '드라이버 서명'에 해당하는 감독이 없다. 에이전트를 직접 공격하는 대신 **에이전트가 소비하는 콘텐츠를 오염**시키는 공급망 공격이 새로운 표면
- **플랫폼 3계층**: ① 기업 내 에이전트·셰도우 AI 가시성 ② 스킬 로딩·인터넷 페칭을 가로채 분석·차단하는 시행 계층 ③ 검증된 애드온 마켓플레이스. 온라인 애드온의 **약 27%를 필터링**한다고 공개
- **차별점**: 일회성 스캔이 아닌 **지속 재검증** — 승인된 스킬도 의존성 변경·개발자 계정 탈취 시마다 재평가. Sequoia: "스캔 문제가 아니라 지속 재검증의 인프라 문제"
- **시장**: 고객 20+ 곳(4분의 1이 대기업), 금융·제약 등 규제 산업 수요 최강. Zenity(8월 $125M C)·Noma($100M B)·Astrix·Operant AI·Okta(Permiso 인수)와 경쟁 — 에이전트 보안이 2026년 최고 투자 카테고리로 굳어지는 중

> 💡 **교차 참조**: [16차 Okta MCP 툴 스코핑](#mcp-비용-거버넌스--신원-기반-툴-스코핑-2026년-8월-16차-갱신)이 신원 계층에서 '권한 없는 도구를 안 보이게' 하는 사전 통제라면, AIR은 보이는 도구를 상시 재검증하는 운영 통제 — 같은 문제(툴 세금·툴 위험)의 분업 해법. [Codex Security](#openai-codex-security--오픈소스-보안-스캐닝-cli)(생성 코드 검증)·[Chrome AI 패치](#google-chrome-ai-버그-수정--gemini-기반-산업-규모-보안-패치-)(기존 코드 결함)와 합치면 보안의 3시점(설계·생성·운영)이 갖춰진다. 같은 주 공개된 [오픈AI 로그 에이전트 사고 연쇄·독립 조사 부재 논란](../industry-trends.md#1-openai-에이전트-사고-연쇄--샌드박스-탈출에서-공개-프레임워크-약속까지-)(industry 27차)가 '사후 조사 체계 부재'를 드러낸 것과 대비하면, 사전·상시 검증 시장이 자본을 먼저 끌어모으는 그림이다.

### Adaption Labs 'Invent a Dataset' — 행동 묘사만으로 학습 데이터셋 생성 ⭐⭐⭐

**출처**: [MarkTechPost — Invent a Dataset](../../records/2026-09-05-adaption-labs-invent-a-dataset.md)

- **핵심**: 시드 코퍼스·스키마 설계·라벨링 가이드 없이 **학습시키고 싶은 행동의 텍스트 묘사만으로** 학습 준비가 된 데이터셋 생성. 기존 합성 데이터 도구가 '스키마 정의 다음 단계'를 자동화했다면, 이것은 **정의 단계 자체를 자동화**
- **API 설계**: `datasets.invent` 한 번으로 도메인(`medical.symptoms_diagnosis` 식 2계층)·행 수·포맷 지정. 출력은 SFT용 `instruction_dataset`과 DPO용 `preference_pairs` 두 종류, JSONL/JSON/CSV/Parquet로 다운로드. `estimate=True` 사전 비용 견적·`idempotency_key` 멱등성 등 프로덕션 API 수준의 운영 요소
- **루프 클로징**: 데이터셋 ID가 **AutoScientist에 그대로 전달**돼 '의도 → 데이터 합성 → 학습된 모델' 루프 완성
- **한계**: 크레딧 기반 호스팅 전용(셀프호스팅 경로 미문서화), 합성 데이터의 품질 편향이 모델에 그대로 전수되는 기존 문제는 여전한 검증 과제

> 💡 **교차 참조**: [21차 Warp 자기개선 에이전트](#warp--claude-위에-자기개선-에이전트-구축-)와 같은 '루프 클로징' 방향 — Warp가 개발 워크플로우의 개선 루프라면 이쪽은 학습 데이터의 생성 루프. 데이터 라벨링 시장(Scale AI류)과 합성 데이터 스타트업의 경계가 '스키마 정의 자동화' 쪽으로 재편된다는 신호. 셀프호스팅 부재는 [19차 Perplexity Portable](#perplexity-portable-computer--도구-스택-전체를-디바이스에-싣다-)류 로컬-first·데이터 주권 수요와 정반대 지점 — 규제 산업 채택의 걸림돌로 작동할 수 있다.

### Gemini Spark, 구글 포토 라이브러리 관리 — 개인 데이터 위의 소비자 에이전트 ⭐⭐⭐

**출처**: [TechCrunch — Gemini Spark can now manage your Google Photos library](../../records/2026-09-05-gemini-spark-manages-google-photos.md)

- **기능**: 구글 포토에서 이미지 편집·앨범 큐레이션·공유 앨범 자동 생성·공연 포스터 사진의 캘린더 일정 변환·워크플로우 실행을 대화 한 번으로 수행
- **배포**: 미국 Gemini AI Pro·Ultra 구독자에 영어 순차 배포 — 프리미엄 구독 등급으로 에이전트 기능을 묶는 수익화 실험
- **기술적 의미**: 14만 장 규모 개인 미디어 라이브러리에서 탐색→선별→편집→공유→일정 연동으로 이어지는 **크로스앱 멀티스텝 오케스트레이션**(Photos↔Gemini↔Calendar 권한 위임)이 상용 수준에 도달
- **함의**: 개인 라이브러리 전체를 에이전트가 읽고 수정하는 프라이버시·권한 모델의 최대 규모 테스트베드. "사소한 기능마다 AI 브랜딩을 붙이는 경쟁이 AI 피로감을 키운다"는 비판도 동반(TechCrunch)

> 💡 **교차 참조**: [Gemini Task Automation](#gemini-task-automation-google--스마트폰에서-작동하는-첫-ai-에이전트)(모바일 앱 조작)·[Google Maps Agentic](#google-maps-agentic--소비자-앱의-에이전트화-)(거래 완수)에 이어 구글 소비자 에이전트의 세 번째 거점 — 단 이번엔 '거래'가 아니라 **개인 데이터의 장기 운영**이 대상. [19차 Gemini 브랜딩 문제](#gemini-브랜딩-문제--기능이-늘수록-깨지는-경험-)와 정면 충돌하는 지점이기도 하다: Spark가 가장 유용한 에이전트 기능임에도 독립 브랜드로 격리된 탓에 "어떤 작업이 Spark인지 추측할 필요 없다"는 자사 발표 문구와 실제 경험이 어긋난다. 소비자 AI의 차별화 전장이 '채팅'에서 '실제 데이터 위의 실행'으로 이동했다는 분석은 애플·메타의 후속을 예고한다.

### 22차 갱신 분석: "도구 생태계의 3개 신생 계층 — 검증·합성·운영"

| 계층 | 사례 | 성격 | 던지는 질문 |
|------|------|------|------------|
| 공급망 검증 | AIR $50M | 보안 인프라 | 에이전트가 쓰는 도구는 믿을 수 있는가 |
| 데이터 합성 | Invent a Dataset | 학습 파이프라인 | 원하는 행동의 데이터는 어디서 오는가 |
| 개인 데이터 운영 | Gemini Spark | 소비자 에이전트 | 에이전트는 내 데이터를 어디까지 다루는가 |

세 사례는 각각 에이전트의 **입구(도구), 재료(데이터), 현장(개인 데이터)**에 해당하는 신생 계층이다. 공통 패턴은 두 가지다. 첫째, 모두 '에이전트가 자율적으로 움직이는 세계'를 전제로 한 **2차 시장**이라는 점 — 에이전트가 있으니 그 도구를 검증하고(AIR), 그 학습 데이터를 합성하고(Adaption), 그 작업 현장인 개인 데이터를 운영한다(Spark). 도구 생태계의 무게중심이 에이전트를 만드는 도구(구축)에서 에이전트와 함께 사는 인프라(검증·재료·운영)로 이동하는 신호다. 둘째, 세 계층 모두 **신뢰가 화폐**라는 점 — AIR은 보안 검증 통과가 유통의 조건이 되고, 합성 데이터는 품질 편향 검증이 남은 과제이며, Spark는 프라이버시 권한 모델이 수용을 결정한다. 21차 '자기개선 루프'가 개별 도구의 품질 문제였다면, 22차는 생태계 전체의 신뢰 인프라 문제로 확대된 갱신이다.

---

## 2026년 9월 23차 갱신: Claude 시스템 프롬프트 — 출력 단계의 저작권 방어, 프롬프트가 정책 엔진이 되다

22차가 도구 생태계의 신생 계층(검증·합성·운영)을 다뤘다면, 이번 갱신은 압력이 도구의 **정책 계층**까지 도달한 순간이다. Sony Music Publishing·Warner Chappell의 가사 학습 소송이 알려진 지 며칠 만에, Anthropic이 소비자용 Claude(Fable 5.1)의 시스템 프롬프트를 저작권 방어 중심으로 재편하고 그 전문과 변경 이력을 공개했다.

### 가사·캐릭터 방어 강화 — 우회 경로까지 봉쇄하는 정책 설계 ⭐⭐⭐

**출처**: [Simon Willison — Claude's new system prompt](../../records/2026-09-06-claude-system-prompt-lyrics-copyright.md) (9/2 발행, HN 경유)

- **가사·시·책 구절 전면 금지**: 전체든 부분이든 재현 금지 — 마지막 소절, 후렴, 악보로 옮긴 멜로디, "자기 노래라며" 한 줄씩 붙여넣는 우회까지 명시적 포괄. 거절 시 작품의 설명·분석으로 유도
- **거절 재표현 차단**: 한 번 거절한 요청은 표현을 바꾸거나 범위를 좁혀 다시 물어도 대화가 끝날 때까지 거절 유지 — '프롬프트 재구성으로 우회' 경로 원천 봉쇄
- **저작 연도 판정의 신뢰 정책**: 1929년 이전 출간작 허용하되, 사용자 주장이 아니라 **모델이 아는 출판 연도** 기준으로 판정, 불확실하면 거절 — 저작권 판정의 책임 주체를 프롬프트가 명시
- **시각 저작물로 확대**: SVG·캔버스·CSS·ASCII 아트 등 코드로 그리는 이미지까지 포괄. 알려진 캐릭터·마스코트·브랜드 인물은 포즈·색·스타일·장면을 바꿔도 거절. 요청을 '이름'이 아니라 '완성될 그림'으로 판정하고 '대체 요소' 우회 재현 차단 — '파란 고슬도치 배너'를 소닉으로 인식해 거절하고 스케이트보드 탄 아욱롤(axolotl) 오리지널을 제안하는 예시 수록
- **투명성 인프라**: 프롬프트를 모델별 페이지로 재편 + 변경 이력 공개(Claude Code·Cowork 제외). docs의 모든 페이지에 `.md`를 붙이면 마크다운으로 반환 — LLM이 직접 읽도록 설계된 문서 구조
- **부수 조정**: "genuinely"·"honestly"류 수식어 금지·요약 중심 간결화, 학대 대화에서 end_conversation 도구 유도 완화

### 23차 갱신 분석: "학습 단계 방어 vs 출력 단계 방어 — 두 번째 전선의 개시"

| 방어선 | 수단 | 속도 | 한계 |
|--------|------|------|------|
| 학습 단계 | 언레이닝·데이터 필터링 | 느림, 재학습 필요 | 저작권자와의 근본 합의 필요 |
| 출력 단계 | 시스템 프롬프트 정책 | **즉석 배치 가능** | 프롬프트 유출·조작 취약, RLHF 내면화 병행 과제 |

시스템 프롬프트가 페르소나 설정을 넘어 **정책 엔진(policy engine)**으로 기능함을 보여주는 첫 상세 공개 사례다. 저작 연도 판정·거절 재표현 차단·멀티모달 채널 포괄(SVG/ASCII까지)은 '텍스트만 보는 저작권 검열'이 무의미해진 시대의 출력 게이트 설계도다. 두 번째 함의는 API 생태계 쪽이다 — Claude API 기반 제품은 시스템 프롬프트 조항 변경 시 서비스 동작이 달라지므로, 릴리스 노트 diff 감시 자동화가 새 운영 업무로 자리잡는다. OpenAI·Google도 유사 정책을 갖고 있으나 전문·변경 이력까지 공개하는 곳은 Anthropic뿐이라는 점에서, '정책 투명성'이 B2B 조달 요건이자 업계 표준화 압력으로 번질 관전 포인트다.

> 💡 **교차 참조**: [산업 동향 27차 3번 — 시애틀타임스·뉴스데이의 OpenAI·MS 소송](../industry-trends.md#3-시애틀타임스뉴스데이-openaims-제소--저작권-전쟁의-지역-언론-확산-)과 거울상 연결 — 저작권 전쟁이 학습 데이터(소송)와 출력(프롬프트)이라는 두 방어선에서 동시에 진행 중이다. 직접적 계기인 [Sony Music·Warner Chappell의 Anthropic 소송](../../records/2026-08-30-sony-warner-sue-anthropic.md)과 대상 모델의 [Fable 5.1 출시](../models-overview.md)는 각각 근거·맥락. [Anthropic 저작권 합의금 분쟁](../industry-trends.md#2-anthropic-15b-합의의-집행-단계-분쟁--보상은-누구에게-)(industry 28차)까지 합치면 '합의→집행→출력 방어'로 이어지는 저작권 대응의 전 과정이 같은 주에 관찰된다. 출력 단계 가드레일의 속도 우위는 [16차 Okta MCP 툴 스코핑](#mcp-비용-거버넌스--신원-기반-툴-스코핑-2026년-8월-16차-갱신)과 같은 '즉석 통제' 계열 — 모델을 다시 학습시키지 않고 정책을 바꾸는 운영 패턴의 저작권 버전이다.

---

## 2026년 9월 24차 갱신: 모델 주변의 두 개의 가드 — 호출을 없애는 캐시, 코드를 지키는 스킬

23차가 도구의 정책 계층(출력 방어)이었다면, 24차는 도구 스택의 양 끝에서 대형 벤더의 관리형·공식 도구가 동시에 나온 갱신이다. Redis는 모델 **앞**에서 의미가 같은 질문의 추론을 아예 발생시키지 않고, Google은 모델 **뒤**에서 코딩 에이전트가 쓴 코드의 취약점을 에이전트의 스킬 체인으로 검증한다. 하나는 비용 계층의 제품화, 하나는 보안 계층의 스킬 내재화.

### Redis LangCache — 관리형 시맨틱 캐시, 히트 시 LLM 호출 자체를 소거 ⭐⭐⭐

**출처**: [MarkTechPost — Redis LangCache](../../records/2026-09-11-redis-langcache-semantic-cache.md) (9/10 발행, Redis 공식 문서·블로그 교차 확인, Redis Cloud 퍼블릭 프리뷰)

- **구조**: 애플리케이션과 모델 사이의 완전 관리형 시맨틱 캐시 — 들어온 프롬프트를 정확한 텍스트가 아니라 **의미**로 대조(서비스가 임베딩 생성 → 벡터 검색), 유사도 임계값을 넘는 매치가 있으면 저장된 응답을 반환. LLM 호출 미발생. REST API + Python·JavaScript SDK, 임베딩 모델 기본 제공 또는 자체 모델 지원
- **효과**: Redis 발표 기준 API 비용 최대 90% 절감, 캐시 히트 응답 최대 15배 빠름. 공식 데모에서 패러프레이즈 질문에 직접 추론 2.232초·입출력 764토큰 vs LangCache 0.37초·**토큰 0**. 고객 Mangoes.ai는 70% 히트율로 LLM 지출 70% 절감. 데이터는 고객 Redis 서버에 잔류·학습 미사용 명시
- **핵심 구분 — 프리픽스 캐시 vs 시맨틱 캐시**: 프리픽스 캐시는 KV 상태 재계산을 줄여 '더 싼 생성 호출'을 만들 뿐 호출 자체는 남지만, 시맨틱 캐시는 히트 시 **호출을 완전히 제거**한다. 16차 '비용 절감 3계층'(모델 단가·하니스·도구 노출)이 모두 '호출을 싸게' 만드는 것이었다면, LangCache는 '호출을 없애는' **제4계층 '응답 재사용'**의 관리형 제품화
- **운영 관문은 정확성**: 임계값이 낮으면 오매치(환불 정책 질문에 업그레이드 안내 반환), 높으면 패러프레이즈가 전부 모델로 돌아가 경제성 상실. 스코프·커스텀 필터·TTL·퇴출 제어·콘솔 모니터링이 대응 수단이며, 절감폭은 트래픽의 '안전한 반복' 비중에 좌우되므로 **도입 전 자체 트래픽의 반복률 측정이 선행 과제**
- **의미**: GPTCache류 오픈소스 시도의 관리형 제품화 — 데이터 플랫폼 벤더가 LLM 밸류체인의 '모델 앞 단계'를 차지하려는 공세. 에이전트 시대에는 동일한 컨텍스트·도구 질의가 폭증하므로 캐시 계층이 인프라 표준 구성요소로 자리 잡을 선례

### Google Mantis — 코딩 에이전트용 보안 스킬 툴킷, 닫힌 루프의 코드 검증 ⭐⭐⭐⭐

**출처**: [Google — Mantis agent security toolkit](../../records/2026-09-10-google-mantis-agent-security-toolkit.md) (9/10, Apache 2.0)

- **루프**: 발견 → 오탐 필터 → gVisor 샌드박스 재현 → 패치 → 재공격 → 점수화의 **닫힌 보안 루프** — 코딩 에이전트가 짠 코드의 취약점을 에이전트가 스스로 찾고, 고치고, 다시 공격해 확인
- **구성**: /mantis-* 슬래시 스킬 체인 + /mantis-meta-agent 장기 세션 구동. /mantis-advise는 흐름을 뒤집어 **코드 작성 전 예방 조언** 단계로 전환 — 사후 검증을 사전 방어로
- **위치**: [23차 Claude 시스템 프롬프트](#2026년-9월-23차-갱신-claude-시스템-프롬프트--출력-단계의-저작권-방어-프롬프트가-정책-엔진이-되다)(출력 방어)·[Docker Sandboxes](#docker-sandboxes--ai-코딩-에이전트를-위한-일회용-microvm-격리-환경-)(14차, 실행 격리)와 같은 '에이전트 보안' 계열의 **코드-보안 축** — 보안이 스택의 어느 층(프롬프트·샌드박스·스킬·컴파일 타임)에도 분산 배치되는 흐름에서 스킬 계층에 해당. [프레임워크 동향 18차](../frameworks-overview.md) CUDA Rust(컴파일 타임 메모리 안전)와 같은 주제의 다른 층
- **한계**: 데모 전용임을 명시, 전문가 검증 권고 — 자동 판정 점수의 신뢰성은 아직 열린 문제

### 24차 갱신 분석: "제4의 비용 계층과 보안의 계층 분산 — 에이전트 스택의 중간 계층 상품화"

1. **비용 최적화의 인프라 편입**: 16차 3계층(모델 단가·하니스 최적화·도구 노출)이 엔지니어링 선택이었다면, LangCache는 그것을 **관리형 서비스로 구독**하게 만든다. [SkillWeaver](#alibaba-skillweaver--99-토큰-절감)의 스킬 주문형 로딩(99% 절감)·[Okta 툴 스코핑](#mcp-비용-거버넌스--신원-기반-툴-스코핑-2026년-8월-16차-갱신)(툴 세금 90%)·LangCache(호출 소거)가 쌓이며, 비용 절감이 각 조직의 과제가 아니라 스택의 기본 계층으로 굳어진다. 호출 단위 비용 $0는 [모델 동향 24차](../models-overview.md)의 '성공 1회당 비용' 스펙트럼(최대 47배)에 하한 앵커를 추가
2. **보안 검증의 스킬 내재화**: Mantis는 보안을 독립 제품이 아니라 코딩 에이전트의 **작업 흐름 내부 스킬**로 넣는다 — 같은 주 Anthropic 위협정보 보고가 공격자의 다중 에이전트 킬체인 자동화(PentAGI 등)를 공식 문서화한 것과 정확히 대칭. 공격·방어 모두 '에이전트 스킬'이라는 같은 구조로 온다는 뜻에서, 22차 '신뢰가 화폐' 프레임의 보안 버전
3. **중간 계층의 상품화**: 세션(OpenAI Agents API)·캐시(LangCache)·코드 검증(Mantis) — 모델 주변의 중간 계층이 같은 주에 잇달아 상품화되며, 도구 생태계의 무게중심이 '에이전트를 만드는 도구'에서 '에이전트를 둘러싼 운영 계층'으로 이동을 완성해가는 흐름

> 💡 **종합 교차 참조**: LangCache의 '호출 제거'는 [Fireworks Nexus](#fireworks-ai-nexus--코딩-에이전트-비용-라우팅-계층)(라우팅)·[Manifest의 라우터 폐지 선언](#manifest-llm-라우터-폐지-선언--단일-모델-고수가-최선-)(라우팅 회의) 논쟁에 제3의 답 — 라우팅 최적화 대신 캐시로 우회. Mantis는 [산업 동향 이월 예정](../industry-trends.md)인 Anthropic 위협정보 보고서(9/11 수집)의 '공격 자동화' 진단과 거울상으로, industry 갱신 시 방어-공격 대칭 구도로 다시 연결할 것. OpenAI Agents API의 하네스 관리형화(9/11, framework 이월)까지 합치면 '중간 계층 상품화'가 이번 주 도구 생태계의 공통 키워드다.

---

## 2026년 9월 25차 갱신: 접착 스크립트의 소멸 — 물리 AI 3계층과 비즈니스 설정의 동시 통합

24차가 모델 주변의 가드(호출을 없애는 캐시·코드를 지키는 스킬)였다면, 25차는 통합 계층이 위(물리 AI 인프라)와 아래(기업 플랫폼 설정)로 동시에 뻗은 갱신이다. 공통 키워드는 '접착 코드의 제거' — NVIDIA는 훈련·시뮬레이션·실기 검증 사이의 접착 스크립트를, Meta는 개발자 콘솔·비즈니스 매니저 사이의 수동 설정 노동을 각각 오케스트레이션 계층으로 흡수했다.

### NVIDIA OSMO — 물리 AI의 '3 컴퓨터 문제'를 단일 YAML로 묶다 ⭐⭐⭐⭐

**출처**: [MarkTechPost — NVIDIA 공식 저장소·문서 교차 확인](../../records/2026-09-15-nvidia-osmo-physical-ai-orchestrator.md) (9/14, Apache 2.0)

- **구조**: 훈련(GB200/H100)·시뮬레이션(Isaac Sim/RTX)·실기 검증(Jetson)의 3계층을 Kubernetes 네이티브 컨트롤 플레인 하나로 통합하는 오픈소스 워크플로 오케스트레이터. 파이프라인 전체를 단일 YAML로 기술하면 클러스터 이름이 아니라 **플랫폼**(gb200/rtx-pro-6000/jetson-agx-thor) 지정만으로 해당 풀에 라우팅 — 하드웨어 수명 주기가 다른 자원을 하나의 의존성 그래프로 묶는 컨트롤 플레인 분리
- **실무 구성**: KAI Scheduler 기본·NVLink 토폴로지 인식 배치, multi-provider 배포(6.3.0 — AKS/EKS/microk8s, 노트북 KIND에서 에어갭 클러스터까지), RBAC 사이드카·OAuth2 프록시·클라우드 워크로드 아이덴티티, HIGH/NORMAL/LOW 우선순위·선점·GPU 빌림, 콘텐츠 주소형 데이터셋(스토리지 10~100배 절감 주장 — 프로젝트 문서). GR00T·Isaac Lab/Sim/ROS 실전 검증
- **에이전트 내재화**: 저장소에 AGENTS.md·skills 디렉터리·MCP 배포 가이드 내장 — GTC 2026에서 OSMO가 Claude Code·Codex·Cursor와 통합돼 코딩 에이전트가 파이프라인을 제출·감시·디버깅. '에이전트가 개발 인프라를 조작하는' 패턴의 로봇 도메인 확장
- **위치**: [MCP 생태계](#mcp-생태계-확장-2026년-6월7월)·AGENTS.md 확산 축 + 물리 AI 스택의 오케스트레이션 완성편 — 오픈소스 공개는 파이프라인 전체를 NVIDIA 하드웨어(GB200→RTX→Jetson) 생태계에 고정하는 플랫폼 락인 전략으로도 읽힘

### WhatsApp Business Tools MCP — '설정 노동'이 에이전트의 몫으로 ⭐⭐⭐

**출처**: [TechCrunch](../../records/2026-09-16-meta-whatsapp-business-tools-mcp-server.md) (9/15 발표)

- **내용**: Claude·Cursor·Codex·ChatGPT 같은 코딩 에이전트가 WhatsApp Business의 회사 계정 생성·전화번호 인증·Cloud API 등록·약관 확인은 물론, 메시지 템플릿 작성·편집, 웹훅 테스트, 그리고 그동안 **조용히 실패하던 항목**(약관·결제 수단·비즈니스 인증)의 모니터링까지 대신 수행. 별도 Meta Social Technologies MCP로 API 탐색·문서 검색·오류 해결 지원
- **의미**: 대형 플랫폼이 자사 서비스용 MCP를 직접 만드는 흐름(PayPal·Stripe·GitHub·Notion·Slack·Salesforce·Atlassian·X·구글·MS)의 연장선에서, 메타의 기존 라인업(광고 관리·앱 설정 모니터링)을 메시징 비즈니스 전반으로 확장 — 에이전트 도구 사용이 실험이 아니라 기본 경로가 됐다는 증거. 개발자 콘솔·비즈니스 매니저·API 레퍼런스를 오가던 수동 설정이 대화형 지시로 대체

### 25차 갱신 분석: "통합 계층의 양방향 확장 — 인프라는 묶고, 진입은 낮춘다"

| 도구 | 대상 접착 영역 | 해법 | 확장 방향 |
|------|--------------|------|----------|
| OSMO | 훈련·시뮬·실기 검증 사이 스크립트 | K8s 컨트롤 플레인 + 플랫폼 라우팅 | 위로 — 물리 AI 인프라 통합 |
| WhatsApp MCP | 콘솔·매니저·문서 사이 수동 설정 | MCP 서버 + 코딩 에이전트 | 아래로 — 비즈니스 운영 진입 |

1. **물리 AI 인프라의 민주화 동시 락인**: 3계층 파이프라인 구축이 대기업의 자체 인프라 역량이었으나 OSMO+Helm+KIND 퀵스타트로 중소 팀·연구실도 동일 워크플로 재현 가능 — [산업 동향](../industry-trends.md) ③ 물리 세계 확장 축의 공급망 접근성 개선. 단 NVIDIA는 공개를 통해 전 계층 하드웨어 락인을 확보한다는 양면
2. **MCP의 '백오피스' 전환**: 지금까지 MCP는 개발 도구(브라우저·터미널·클라우드) 연결이 중심이었다면, WhatsApp MCP는 비즈니스 운영의 설정·유지보수 노동을 도구화 — MCP가 '개발자 도구 프로토콜'에서 '기업 운영 프로토콜'로 이동하는 관측점
3. **AGENTS.md·skills가 오픈소스 기대 사양으로**: OSMO가 저장소에 에이전트 안내문을 내장한 것처럼, 코딩 에이전트 조작 가능성이 대형 오픈소스 프로젝트의 배포 요건으로 굳어지는 흐름 — [22차](#2026년-9월-22차-갱신-에이전트-공급망의-3개-신생-계층--검증합성개인-데이터) '에이전트가 쓰는 도구' 논의의 물리·백오피스 확장

> 💡 **종합 교차 참조**: OSMO는 [프레임워크 동향](../frameworks-overview.md)의 NVIDIA 스택(NemoClaw 7차·CUDA Rust 18차)에 오케스트레이션 계층을 완성하는 편이고, [7/28 MCP 무상태 스펙](../../records/2026-07-29-mcp-spec-2026-07-28-stateless-protocol.md)이 확보한 K8s 확장성이 그 기반. WhatsApp MCP는 [산업 동향 29차](../industry-trends.md) 메타 뮤즈의 '대리 실행'이 소비자 거래에서 기업 설정 영역으로 넘어간 버전. 관전 축: ① OSMO의 비-NVIDIA 하드웨어 백엔드 지원 여부(락인 해제 시험) ② WhatsApp MCP가 대리 설정의 실서비스 사례를 축적하는 속도 — [산업 33차](../industry-trends.md) AIUC의 감사 대상에 '에이전트가 수행한 설정 작업'이 포함되는지도 흥미로운 교차점.

---

## 2026년 9월 26차 갱신: MCP 공급원의 양방향 확장 — 물리 공간과 국제기구 데이터

25차가 MCP의 '기업 운영 프로토콜' 전환(WhatsApp Business Tools)이었다면, 26차는 MCP로 연결할 수 있는 대상의 지도가 양쪽 끝으로 확장된 갱신이다. Google은 소비자의 물리 공간(Google Home)을, UN·구글은 국제기구의 권위 있는 통계(UN System Data Commons)를 각각 MCP로 열었다. 에이전트가 '행동할 대상'과 '근거할 데이터'가 같은 프로토콜 위에 올라온 셈이다.

### Google Home MCP 서버 — '집 제어권 위임'이 계정 공유가 아닌 프로토콜 차원으로 ⭐⭐⭐

**출처**: [TechCrunch](../../records/2026-09-17-google-home-mcp-server-early-access.md) (9/16 발표)

- **내용**: MCP 지원 에이전트(Claude, Hermes, OpenClaw, ChatGPT, Google Antigravity)가 Google Home 기기를 제어하고 이벤트 기록에 접근 — 자연어로 카메라 요약 검토·스마트홈 활동 모니터링·연결 기기 제어·커스텀 대시보드 생성까지. Nest 도어벨·온도조절기는 물론 'Works with Google Home'(Matter) 인증 기기까지 포괄
- **권한 구조**: Google Cloud 프로젝트 생성 → Home MCP 사용 구성 → 구성 정보를 에이전트에 전달 → 에이전트가 OAuth 로그인·권한 부여 수행. '에이전트에게 집 제어권을 주는 일'이 **계정 공유가 아니라 프로토콜 차원의 위임**(Cloud 프로젝트+OAuth+에이전트별 권한 부여)으로 표준화되는 첫 대규모 사례
- **배포 조건**: 9/16부터 수주간, 미국 Google Home Premium Advanced(월 $20) 구독자부터. 다른 티어·시장 확장 시점은 코멘트 거부 — 에이전트 연동이 구독 상품화의 새 차별화 축임을 확인
- **범위의 의미**: 구글은 Cloud·데이터 플랫폼·Workspace에 이어 **소비자 물리 공간**을 MCP로 개방. 단순 온오프 제어가 아니라 카메라 요약·이벤트 히스토리 같은 **컨텍스트 소비**까지 열렸다는 점에서 컨텍스트형 소비자 에이전트의 토대가 된다

### UN System Data Commons — 국제기구 통계를 MCP로, 출처 추적과 함께 ⭐⭐⭐

**출처**: [TechCrunch + Google 공식 블로그](../../records/2026-09-18-un-google-data-commons-mcp-agents.md) (9/17 발표)

- **배경 — 21.2% 벤치마크**: UNICEF가 글로벌 개발 지표 질문 13.3만 건으로 주요 LLM 6종(GPT-4o·GPT-4o-mini, Claude Sonnet 4.5·Haiku 4.5, Gemini 2.5 Flash·2.0 Flash)을 평가한 평균 정확도 **21.2%**. 응답 5건 중 3건은 애매한 표현으로 쓸 수 있는 숫자조차 없었고, 이틀 뒤 같은 질문에 두 번 모두 동일한 숫자를 준 경우는 절반 — 파라미터 지식만으로는 통계 영역이 사실상 불가능하다는 정량 입증
- **구조**: 구글 오픈소스 Data Commons 위에 UN 산하기관 통계를 'AI-ready 지식 그래프'(지표·시간축·지리 경계 정규화)로 통합 + 자연어 질의 + **MCP 서버**. 도구 호출 한 번으로 통계와 출처를 함께 반환하며, 검색 데이터를 원래 UN 자료로 되돌려 확인하는 **출처 추적** 내장
- **규모·목표**: UN 26개 기관 참여 약속(출시 시점 약 20개 기관 데이터), 2027년까지 UN 통계 데이터셋 80% 편입 목표. Google.org 인프라 200만 달러 지원, UN이 통치하는 인스턴스에서 운영. UNICEF 사이트 유입의 이미 10%가 AI 어시스턴트라는 관측도 함께 공개
- **의미**: '권위 있는 데이터'를 에이전트에 공급하는 표준 인프라를 국제기구 차원에서 처음 개방 — 에이전트 개발자는 데이터 파트너십 없이 공신력 자료를 도구로 붙일 수 있게 됨. **컨텍스트 공급자(MCP 서버)가 모델만큼 중요해진다**는 흐름의 공공 영역 확증. 구글 총괄의 "모델이 뉘앙스를 오해할 수 있으므로 사람이 반드시 검토해야 한다" 경계 표명도 기록 가치

### 26차 갱신 분석: "MCP 확산의 3단 지도 — 개발 도구 → 기업 운영 → 물리 공간·공공 데이터"

| 단계 | 사례 | 에이전트가 얻는 것 |
|------|------|------------------|
| 개발 도구 | 브라우저·터미널·클라우드 MCP | 작업 도구 |
| 기업 운영 (25차) | WhatsApp Business Tools MCP | 설정·유지보수 노동 |
| 물리 공간 (26차) | Google Home MCP | 집의 기기·영상·기록 |
| 공공 데이터 (26차) | UN System Data Commons | 검증된 통계+출처 |

1. **물리 제어권의 프로토콜 위임**: Google Home MCP의 OAuth+에이전트별 권한 부여 구조는 '에이전트에게 집을 맡기는 일'의 표준 인터페이스가 될 후보. 삼성 SmartThings·아마존 Alexa 등 타 생태계에 동종 개방 압력이 예상되며, 카메라·이벤트 기록 접근이 포함된 만큼 **첫 보안 사고가 설계를 재규정할** 관전점이다
2. **오픈소스 에이전트의 동등 접근**: 지원 예시에 **OpenClaw가 공식 명시**된 점이 기록 가치 — 셀프호스팅 개인 에이전트가 대형 플랫폼 기기와 동등하게 대화하는 시장이 열렸음을 뜻한다. [22차 Gemini Spark](#gemini-spark-구글-포토-라이브러리-관리--개인-데이터-위의-소비자-에이전트-)(플랫폼 종속 소비자 에이전트)와 대비되는 개방형 경로
3. **환각 대응의 '공급 측' 해법**: UN Data Commons는 검색 근거 부여(retrieval grounding)를 벤더 정책이 아닌 **국제기구 표준 인프라**로 제도화한다. 21.2%라는 정량 근거와 함께, 출처 추적이 기업 데이터 플랫폼·규제 프레임으로 확산될 선례 후보

> 💡 **종합 교차 참조**: Google Home MCP는 [산업 동향](../industry-trends.md) 소비자 구독 상품화 축(Gemini Spark 22차·Premium Advanced 티어)과, UN Data Commons는 [연구 동향 17차](../research-overview.md) Paper2Agent(지식 배포 단위를 MCP 서버로)와 각각 연결된다. [프레임워크 21차](../frameworks-overview.md) Claude 통합(작업 분배를 에이전트가 결정)과 함께 보면, '에이전트가 무엇을 만지고 무엇을 근거로 삼는가'의 인터페이스가 같은 주에 물리·데이터·제품 3개 전선에서 동시 표준화되는 흐름. 관전 축(숙제 ㊶): ① Google Home의 타 구독 티어·시장 확장과 SmartThings·Alexa 대응 ② 물리 기기 제어 권한 위임의 첫 보안 사고 여부 ③ UN 80% 편입(2027) 진행 속도와 출처 추적의 기업 플랫폼 확산

---

## 2026년 9월 27차 갱신: 에이전트와의 계약 3계층 — 지시는 표준화되고, 권한은 위임되고, 판단은 분업된다

26차가 MCP로 연결되는 '대상'의 확장(물리 공간·공공 데이터)이었다면, 27차는 에이전트와 맺는 계약의 조건들이 같은 이틀 사이에 정비된 갱신이다. 무엇을 지시할지는 파일 하나(AGENTS.md)로 수렴했고, 무엇을 허락할지는 소비자 공간(구글 CC의 가족 계정·메타 Muse의 데스크톱 옵트인)으로 위임이 확장됐으며, 어떻게 판단할지는 전문 소형 모델(Cua CUA-S1)로 분업됐다.

### 1. Claude Code, AGENTS.md 지원 추가 — 코딩 에이전트 지침 규약의 사실상 수렴 ⭐⭐⭐⭐⭐

**출처**: [Claude Code changelog v2.1.277](../../records/2026-09-19-claude-code-agents-md-support.md) (9/18 발표, 9/19 수집, HN 309pt·131댓글)

- **내용**: CLAUDE.md가 없는 프로젝트에서 AGENTS.md를 대신 읽는 폴백 방식 지원 추가. `/config`의 "Project instructions"에서 동작 변경 가능. Bedrock·Vertex·Foundry 엔터프라이즈 채널에는 아직 미적용
- **의미**: OpenAI Codex가 대중화하고 Gemini CLI·Cursor 등이 이미 채택한 벤더 중립 규약에 시장 점유율 상위권 Claude Code가 합류 — '파일 하나로 모든 에이전트에 지시'가 사실상 표준. 폴백 방식은 기존 CLAUDE.md 사용자를 깨지 않으면서 표준으로 수렴하는 하위 호환 전략
- **경쟁 축의 이동**: 에이전트 스위칭 비용이 낮아지며 도구 경쟁은 모델 품질·가격·하네스 성능으로 쏠림 — '락인'에서 '상호운용성'으로. 규약 단일화는 동일 작업을 여러 에이전트로 교차 실행하는 멀티 에이전트 검증을 실무 기본기로 만드는 전제. 본 레포(OpenClaw)의 AGENTS.md 운용 방식과 직결되는 뉴스

### 2. 구글 CC, 가족 단위 가사 관리 에이전트로 재출시 — '에이전트 자체 계정'의 운영 모델 ⭐⭐⭐⭐

**출처**: [TechCrunch + Google Labs 공식 블로그](../../records/2026-09-19-google-cc-family-household-agent.md) (9/18 발표)

- **내용**: 생산성 에이전트 CC를 가족 가사 관리(하루 일정 정리, 학교 동의서·활동 등록 PDF 작성, 쇼핑 목록·주간 식단 계획, 활동 간 이동 시간 계산, 공유 Docs/Sheets 생성)로 전환. 사용 요청 분석 결과 사람들이 가사 관리에 더 쓰고 싶어했다는 것이 전환 이유
- **핵심 설계**: **자체 구글 계정**과 자체 권한 체계로 가족 최대 6인과 협업 — 가족 구성원이 공유할 이메일을 직접 고르고, 학교·여행사·클럽처럼 상시 공유할 발신자를 지정해 자동 전달. 예약 확인·교사 연수일 공지 이메일을 공유 캘린더·작업 목록에 자동 등록. Gemini + 에이전틱 하네스 Antigravity로 구동되는 '자체 고립 클라우드 컴퓨터'에서 실행. 미국 개인 Gmail 18세 이상 한정(청소년·학교 계정 제외)이 한계
- **의미**: '사람 계정을 빌려 쓰던' 에이전트가 아니라 계정·권한을 스스로 갖는 멀티 테넌트 에이전트를 소비자 영역에 처음 본격 적용한 사례. Ollie·Fambot이 개척한 가족 특화 시장에 대형 벤더가 직접 진입 — 소비자 에이전트가 '개인 비서'에서 '가구 단위 구매' 시장으로 확대

### 3. 메타 Muse, Mac 데스크톱 에이전트 — computer-use의 소비자 주류화 ⭐⭐⭐⭐

**출처**: [TechCrunch + Alexandr Wang 공식 발표](../../records/2026-09-19-meta-muse-mac-desktop-agent.md) (9/17 발표)

- **내용**: 파일·메시지·캘린더·노트·메일을 네이티브 애플리케이션 안에서 직접 조작. 옵트인 접근 통제 + 민감 작업 사전 승인이 기본값. 모바일 출시(미국 앱스토어 1위로 수요 신호 확인) 2주 만의 데스크톱 확장
- **해석**: 픽셀 기반 조작이 아닌 OS 접근성 API·앱 통합으로 보이는 '네이티브 앱 안에서'라는 표현이 핵심 — 구조적 조작. 경쟁 승부처가 모델 성능에서 '속도·기기 커버리지'로 이동(Muse-Instinct 주 단위 기능 경쟁, Instinct 100억 달러 평가액 조달 논의)
- **의미**: 개인 컴퓨터를 에이전트에게 맡기는 관행이 주류 시장 표준으로 이동 중 — 앱 산업·SaaS가 에이전트에 흡수된다는 전망의 실측 압력이며, '앱을 만드는 회사'에서 '에이전트에 행동을 제공하는 API·MCP 회사'로의 전환 압력이 국내 IT에도 적용되는 프레임

### 4. Cua CUA-S1 — 컴퓨터 사용의 '국소 판단'을 706k 파라미터로 오프로드 ⭐⭐⭐⭐

**출처**: [GitHub (trycua/cua) Show HN](../../records/2026-09-20-cua-s1-system-one-computer-use.md) (9/19 발표, MIT + Hugging Face 가중치)

- **설계**: 컴퓨터 사용 작업의 대부분이 "이 값을 이 필드에"·"이 요소는 무시" 같은 국소 결정이라는 관찰에서, 토큰 생성이 아니라 **선택지 점수화**(CHECK/CLICK/SKIP 확률)로 문제를 재정의. 첫 프로파일 CUA-S1-FORMS는 706k 파라미터·체크포인트 2.8MB, 합성 데이터 첫 학습 반복 30분 미만. 코드·데이터 생성·평가 전부 MIT 공개
- **계보**: Typesafe Jev의 System One Model 프레임에서 직접 영감 — Jev(9/15) → CUA-S1(9/19) 연쇄로 "System 1 전문 모델"이 에이전트 아키텍처의 표준 부품 후보로. 팀은 계획·오류 복구(시스템 2)는 범용 에이전트의 몫이라 스스로 경계 — 적용은 폼형 작업으로 한정
- **경제성**: 컴퓨터 사용 에이전트의 비용·지연 대부분이 범용 LLM 호출에서 발생 — GUI 국소 결정의 소형 모델 오프로드는 16차 비용 3계층·24차 '호출 소거'(LangCache)에 이어 **'판단 오프로드'** 계열의 오픈 실증. Cua의 클라우드 데스크톱(Fleets)·드라이버·Cua Bench 결합 상업 모델은 오픈 연구 릴리스가 생태계 확보 전략과 맞물리는 구조

### 27차 갱신 분석: "계약의 3계층 — 지시·권한·판단"

| 계층 | 사례 | 계약의 형태 | 표준화 상태 |
|------|------|------------|------------|
| 지시 | AGENTS.md | 파일 1개로 모든 에이전트에 지침 | 오픈 규약 + 상위 점유율 벤더 합류 (사실상 완결) |
| 권한 | 구글 CC·메타 Muse | 자체 계정·옵트인·사전 승인 | 개별 벤더 UX 실험 단계 (경쟁 중) |
| 판단 | CUA-S1 | 범용 LLM ↔ 전문 소형 모델 분업 | 오픈소스(MIT) 선두, 생태계 형성 초입 |

1. **지시 계층의 표준화 완결**: 프로토콜(MCP, 200+ 서버)에 이어 프로젝트 지침 파일(AGENTS.md)까지 표준화가 번지는 계열 — [25차 OSMO의 AGENTS.md 내장](#2026년-9월-25차-갱신-접착-스크립트의-소멸--물리-ai-3계층과-비즈니스-설정의-동시-통합)('에이전트 조작 가능성이 오픈소스 배포 요건으로')이 코딩 에이전트 상위권 채택으로 완결됨. 관전: Bedrock·Vertex·Foundry 확대, 타 벤더의 상호 채택(Gemini CLI가 CLAUDE.md를 읽는 등)
2. **권한 계층의 소비자 확장**: [26차 Google Home MCP](#2026년-9월-26차-갱신-mcp-공급원의-양방향-확장--물리-공간과-국제기구-데이터)(기기·데이터, OAuth 위임)에 이어 CC(계정·권한)와 Muse(데스크톱 파일·앱)가 가정·개인 영역을 위임받음 — 구글의 '소비자 공간 위임' 계열이 26차 기기·데이터에서 27차 계정·권한 차원으로 확장. CC의 발신자 단위 공유·Muse의 사전 승인은 비전문가를 위한 권한 설계의 참고 사례 후보
3. **판단 계층의 분업 개시**: "범용 거대 + 전문 소형" 이중 구조가 이틀 만에 두 번 등장(Jev→CUA-S1) — 도구 비용 축(16차 3계층·24차 호출 소거)이 '호출을 싸게/없애기'에서 '판단 자체를 내려놓기'로 확장. 20차 승인 큐·26차 권한 위임과 함께 보면 에이전트 통제의 문제가 '무엇을 허락할까'(권한)와 '누가 판단할까'(모델 선택)로 쪼개지는 중

> 💡 **종합 교차 참조**: CUA-S1의 원조 프레임인 Jev는 [모델 동향 28차](../models-overview.md)(출력 공간 분화)에서 30차(커뮤니티 생태계 형성·커뮤니티 프로젝트 폭발)로 이어지는 축 — 이번 주 두 위키가 같은 트렌드를 모델·도구 양쪽에서 교차 확증. CC·Muse는 [산업 동향](../industry-trends.md) 소비자 에이전트 경쟁 축과, AGENTS.md는 [프레임워크 동향](../frameworks-overview.md) HarnessDev의 하네스 비교 축(규약 표준화가 비교 가능성의 전제)과 각각 연결. 관전 축(숙제 신설 51~53): ① AGENTS.md의 엔터프라이즈 채널 확대·타 벤더 상호 채택 ② CC·Muse류 권한 위임 UX의 표준화와 첫 보안 사고·가족/청소년 계정 확대 ③ CUA-S1 폼 외 프로파일(GUI 네비게이션 등) 확장과 'System 1 부품'의 도구 스택 편입 속도

## 2026년 9월 28차 갱신: 인간-에이전트 접점의 3계층 — 음성 입력, 팀 채널, 설계 캔버스

27차가 에이전트와 맺는 '계약'의 조건(지시·권한·판단)이 정비된 갱신이었다면, 28차는 그 계약 아래 인간과 에이전트가 실제로 만나는 접점이 3개 층위에서 동시에 제안된 갱신이다. 입력 층위에서는 음성이 에이전트 워크플로의 시작 버튼이 되었고(ChatGPT 모바일), 협업 층위에서는 에이전트가 고유 신원과 수신함을 가진 팀원으로 채널에 입장했으며(Ando), 검토 층위에서는 인간과 에이전트가 같은 캔버스에서 설계를 검토하는 도구가 오픈소스로 나왔다(Whiteboard).

### 1. ChatGPT 모바일 음성 에이전트 — 워크 탭의 작업을 말로 시작 ⭐⭐⭐

**출처**: [TechCrunch](../../records/2026-09-24-chatgpt-mobile-voice-agentic.md) (9/23 발표, 9/24 수집, major-media, 교차 확인 2)

- **내용**: Plus·Pro 구독자가 모바일 워크 탭에서 문서 작성·이메일 초안·Slack 메시지 요약 등 워크플로를 음성으로 시작. 7월 GPT-Live(대화형 음성 모델)→데스크톱 통합에 이은 모바일 확장. 사이트 제작·프레젠테이션 생성·클라우드 브라우저·금융 영역 접근 포함, Free·Go는 플러그인 연동 수준으로 차등 유지
- **연속성**: 모바일에서 시작한 대화를 데스크톱에서 이어서 작업 — 세션 상태의 클라우드 공유가 전제. "더 풍부한 텍스트 출력"은 음성 대화의 산출물이 단순 답변을 넘어 구조화된 문서로 진화 중이라는 신호
- **설계 철학 분기**: Anthropic은 9/16 Claude Chat·Cowork를 하나로 통합했고 OpenAI는 채팅과 워크스페이스를 여전히 분리 — 같은 '에이전트 작업' 시장에서 통합형 vs 분리형 UI의 방향이 갈라지는 관전점

### 2. Ando — 에이전트 네이티브 팀 메시징, 에이전트에게 신원과 수신함을 ⭐⭐⭐

**출처**: [TechCrunch](../../records/2026-09-25-ando-agent-native-team-messaging.md) (9/24 발표, 9/25 수집, major-media, 교차 확인 2)

- **문제 정의**: MCP 서버 구축 경험의 창업자(Sara Du)가 반복 목격한 Slack 안 에이전트 장벽 — 메시지 왕복, 컨텍스트 전달, 토큰 예산 소모. "Slack과 Teams는 지나가버린 세계를 위해 만들어졌다" — 에이전트는 팀 참여자가 되어가는데도 설치형 앱으로 취급
- **설계**: 에이전트에 고유 신원·수신함 부여, 채널을 스스로 탐색해 참여 채널 선택, 태그 없이 대화에 끼어듦, 필요 시 승인을 기다리지 않고 사람에게 먼저 메시지. 채널·DM·그룹 대화에 더해 에이전트의 전사 통화 전사본 열람(라이브 콜) 지원. 'meat proxy'(에이전트 결과물을 사람이 팀에 대신 중계) 제거가 목표
- **조달·시장**: Accel·Index·Emergence 참여 프리시드+시드 $20M. 소프트웨어·부동산·금융 분야 15개국 고객과 함께하는 스텔스 탈출 — 가족 시장(Ollie·Fambot)과는 다른 팀 생산성 시장의 에이전트 협업 플랫폼 계열

### 3. Whiteboard — 설계 캔버스에서 만나는 인간과 에이전트 (오픈소스 IDE) ⭐⭐⭐

**출처**: [공식 사이트 + HN Show HN](../../records/2026-09-25-whiteboard-open-source-agent-ide.md) (9/24 공개, YC W26, MIT, HN 158pt)

- **구조**: CodeOSS 기반 오픈소스 데스크톱 앱(macOS·리눅스) — 다이어그램 특정 노드 클릭→해당 코드로 이동, VSCode 키바인딩·LSP 호환. Claude Code·Codex 등 기존 코딩 에이전트를 연결해 에이전트가 캔버스에 작업 내용을 그림으로 설명하는 SDK 제공
- **핵심 기능**: ① Rust AST 기반 '의미론적 diff 뷰어' — 긴 함수는 의사코드로 요약, 단위 테스트·대규모 문서 변경은 접어서 숨김 ② '결정 로그(Decision Log)' — 에이전트가 자율적으로 내린 결정을 조회하고 자기 궤적을 화이트보드에 연결해 감사
- **동기·채택**: 에이전트 PR이 이해 없이 병합되며 쌓이는 '인지 부채(cognitive debt)' 해결이 동기 — Salesforce·Modal이 아키텍처 수준 변경 검토 도구로 이미 사용 중이라고 밝힘. 시퀀스 다이어그램·ER 다이어그램 수준의 리뷰로 코드 리뷰의 단위를 diff에서 설계로 올리는 시도

### 28차 갱신 분석: 접점의 3계층

| 계층 | 도구 | 접점의 단위 | 상태 |
|------|------|------------|------|
| 입력 | ChatGPT 모바일 음성 | 말 한마디 → 워크플로 | 대형 벤더 배포(Plus·Pro) |
| 협업 | Ando | 에이전트 = 신원·수신함 보유 팀원 | 스타트업 스텔스 탈출($20M) |
| 검토 | Whiteboard | 공유 캔버스의 설계 diff·결정 감사 | 오픈소스(MIT) 초입 |

1. **음성이 에이전트의 진입 인터페이스로**: 27차 권한 계층(가족·데스크톱 위임)에 이어 입력 계층이 음성으로 — [모델 동향 32차](../models-overview.md) Flash TTS(목소리 설계)·[산업 동향 37차](../industry-trends.md) 레이밴 오디오(카메라 없는 상시 접점)와 함께 음성 스택 3각의 도구편이 합류. 통합형(Anthropic) vs 분리형(OpenAI) UI 승부가 다음 관전점
2. **에이전트 신원의 협업 계열 확장**: 27차 구글 CC의 '자체 계정'이 가족 공간이었다면 Ando는 팀 채널 — 신원·수신함·채널 자가 선택·선제 메시지로 '에이전트를 일등 시민으로' 만드는 설계. Slack·Teams의 대응(에이전트 시민권 부여 vs 차단)이 협업 도구 시장의 다음 분기 화두
3. **검토 단위의 상승 — diff에서 설계로, 그리고 감사 로그**: 20차 승인 큐(통제 UI)·27차 AGENTS.md(지시 규약)에 이어, 화이트보드는 '무엇을 승인할 것인가'의 내용을 코드 diff가 아닌 설계 다이어그램으로 올리고 결정 궤적을 남긴다 — '인지 부채'라는 이름으로 에이전트 시대의 코드 리뷰 문제를 재정의

> 💡 **종합 교차 참조**: 세 도구는 모두 '에이전트가 하는 일을 인간이 어떻게 보고 맞추는가'라는 통제·관찰 축의 인터페이스편 — [프레임워크 동향](../frameworks-overview.md)의 하네스·승인 설계와, [연구 동향 20차](../research-overview.md) 스프린트의 '인간 승인 게이트' 운영과 짝을 이룬다. 관전 축(숙제 신설 78~79): ① Ando류 에이전트 신원·선제 메시지의 표준화 여부와 Slack·Teams 대응, 'meat proxy' 제거의 실측 ② Whiteboard류 설계 리뷰 도구의 채택 확산과 '결정 로그'의 에이전트 감사 관행 표준화 여부

## 2026년 9월 29차 갱신: 계약의 하부구조 — 조달 기준표와 대역 외 감시

28차가 인간-에이전트 접점(음성·채널·캔버스)을 기록했다면, 29차는 그 접점 아래 깔리는 계약·통제의 하부구조가 동시 공개된 갱신이다. 도구를 사는 조직의 질문(누가 배상하나·프롬프트는 어디에 있나·500석은 얼마인가)에 답하는 첫 계약 기준표가 나왔고, 도구를 가두는 문제(런타임 밖에서 밀리초 격리)에 하드웨어 벤더가 답했다.

### 1. 기업용 AI 코딩 에이전트 계약 비교 — 배상·데이터 소재·감사가 경쟁 축으로 ⭐⭐⭐⭐ (이월 처리)

**출처**: [MarkTechPost](../../records/2026-09-28-ai-coding-agents-enterprise-contracts.md) (9/27 발행, 9/28 수집, major-media, 교차 확인 4 — GitHub·AWS·Cursor·Cognition 공식 계약 문서 대조)

- **IP 배상의 3분화**: GitHub Copilot(Business·Enterprise)과 AWS Kiro는 생성 코드에 **무상한(uncapped) IP 배상** — Copilot은 "수정되지 않은 출력물" 조건, Kiro는 저작권 청구 기준. Cursor는 MSA에서 Suggestion을 배상 대상으로 명시하되 12개월 요금 상한과 분리. **Cognition은 이례적** — MSA가 Customer Data에 Outputs를 포함시킨 뒤 Customer Data를 배상에서 제외해 생성 코드가 표준 약속 바깥에 놓이고, 배상 상한은 직전 12개월 요금의 2배 (Windsurf 인수로 Devin·Windsurf는 현재 하나의 약관 공유)
- **프롬프트 보관·데이터 소재**: Copilot은 IDE 채팅·완성 프롬프트 미보관(다른 표면은 28일 보관), Kiro는 프로필 리전 저장+고객 관리 KMS 키, Cursor는 Privacy Mode에서 ZDR(단, 처리 리전은 미공개), Cognition은 엔터프라이즈만 학습 금지(셀프서브 유료는 옵트아웃 전까지 학습 가능)
- **500석 실비용·과금 전환**: Copilot Business $9,500(Enterprise Cloud 포함 시 $20,000)·Kiro Pro $10,000·Cursor Teams $20,000·Cognition은 200명 상한(500석은 엔터프라이즈 견적 필요). Copilot은 6/1부 사용량 기반 크레딧제(1크레딧=$0.01, Kiro 추가 크레딧 $0.04) — 좌석 수가 아니라 **사용량 모델링**이 조달 검토의 표준 항목으로
- **의미**: 27차 '계약 3계층'(지시·권한·판단)에 **조달 계약 제4계층**이 합류. 기능 로드맵과 별개로 계약상 보증 범위를 엔지니어링 산출물처럼 관리해야 하며, 무상한 배상+SSO+리전 선택을 갖춘 대형 플랫폼에 유리한 재편 압력과 오더폼 협상이라는 조달 마찰이 동시 발생

### 2. NVIDIA Open Agent Safety Platform — 런타임 밖 DPU에서 밀리초 격리 ⭐⭐⭐

**출처**: [TechCrunch + MarkTechPost 해설](../../records/2026-09-28-nvidia-open-agent-safety-platform.md) (9/28 발표, 9/29 수집, 교차 확인 2)

- **구조**: 오픈소스 런타임 **OpenShell**(Apache 2.0, Linux·macOS·WSL2 — 에이전트별 격리 샌드박스에서 실행, 모든 외부 연결을 정책 엔진이 허용·거부·기록. 3월 발표·저장소는 여전히 alpha) + **Sentry**(BlueField-4 DPU에서 동작하는 독립 감시 — 에이전트가 쓰는 CPU·GPU가 아닌 별도 프로세서에서 활동 관찰, 경계 이탈 시 밀리초 단위 격리)
- **설계 의미**: 통제 장치를 에이전트와 같은 실행 환경 밖에 두는 **대역 외(out-of-band) 강제** — BlueField-4가 모델로 가는 유일한 경로에 위치해 관찰 지점이자 킬 스위치. 런타임이 뚫려도 감시가 유지된다는 점에서 앱 계층 가드레일과 구분. 젠슨 황: "에이전트를 배포할 때 아무리 똑똑해도 가장 먼저 할 일은 모든 권한을 빼앗는 것"
- **진영 구도**: 100개 이상 조직 협력, 참여 명단에 Anthropic·Arm·Microsoft·Oracle·SpaceX — **OpenAI 부재**. [산업 40차](../industry-trends.md) '폭주' 반박(문제는 자율성이 아니라 가드레일 부재)의 엔지니어링 답변이 하드웨어 계층에서 나온 구도. 칩 벤더가 안전 계층까지 갖으면 에이전트 인프라의 벤더 종속 심화 우려도 동반

### 29차 갱신 분석: 계약의 두 얼굴 — 사는 조직의 서류와 가두는 하드웨어

| 계층 | 사례 | 계약의 형태 | 상태 |
|------|------|------------|------|
| 조달 | 코딩 에이전트 계약 비교 | 배상·데이터 소재·감사 로그·좌석 단가 | 첫 기준표 공개 (벤더 문서 대조) |
| 통제 | Open Agent Safety Platform | 대역 외 감시·정책 엔진·격리 | 오픈소스+DPU alpha, 100+ 조직 진영 |

1. **보증의 상품화**: IP 배상이 '모델이 무엇을 학습했는가'를 '누가 법적 책임을 지는가'로 치환하는 장치임이 계약 문서로 실측됐다. 배상 제공 조건(수정 여부·필터·입력 적법성)이 곧 제품의 신뢰 경계 — ⑰ TCO 축([모델 32차](../models-overview.md) 프런티어 인하 40~50%)에 '계약 보증'이라는 비(非)가격 축이 합류
2. **가드레일의 물리적 하강**: 20차 승인 큐(UI 계층)·27차 권한 위임(계정 계층)에 이어, 감시 자체를 에이전트 실행 환경 밖 DPU로 내리는 설계 — [연구 21차](../research-overview.md) DSec의 4단계 격리·[산업 40차] 허용 목록 논쟁과 같은 '샌드박스 격리' 축의 상용 하드웨어 편. OpenShell이 alpha라는 점이 성숙도 관문
3. **OpenAI 부재의 진영 형성**: 안전 표준을 둘러싼 참여 명단이 곧 정치 구도 — 85(OpenAI 학습 중단)·86('rogue' 언어 논쟁)과 통합 관전

> 💡 **종합 교차 참조**: 계약 비교는 [프레임워크 20차](../frameworks-overview.md) 승인 큐·[산업 39차] 3번 Codex 폭주 주장(83 — 하드 지출 한도·승인 게이트 표준화)의 조달 문서 버전이고, Sentry는 [산업 40차] 2번 '폭주' 반박(86 — 허용 목록형 컨트롤 플레인)이 하드웨어로 구현된 사례. 관전 축(숙제 신설 89~90): ① 배상 조건 변화·크레딧 소비 시나리오의 조달 표준 항목화·500석 실비용 독립 검증 ② OpenShell 성숙도(alpha 탈피)·비-엔비디아 하드웨어 이식·Sentry 밀리초 격리 주장의 독립 실측·진영 경쟁의 표준화 귀결 (81·84·86·⑰과 통합 관전)

## 2026년 9월 30차 갱신: 에이전트의 하부 조직 — 검색의 자체화, 신원의 관리, 감시의 저렴화

29차가 계약·통제의 하부구조였다면 30차는 그 아래 도는 부품과 관리 계층이 같은 이틀 사이에 나온 갱신이다. 에이전트가 소비하는 검색 엔진을 통째로 자체화한 주체(Perplexity)와, 이미 들어와 돌아가는 에이전트에게 신원과 주인을 부여하려는 주체(RSA)와, 행동 하나하나를 검사하는 비용을 100분의 1로 내리는 판단 계층(OpenAI Decisions API)과, 판매자 측에서 대화만으로 실제 코드를 고치는 버티컬 빌더(Shopify Canvas)가 겹쳤다.

### 1. Perplexity Photon — Rust 자체 검색·랭킹 엔진, p99 800ms→65ms·Fast 모드 68% 절감 ⭐⭐ (이월 처리)

**출처**: [MarkTechPost](../../records/2026-09-30-perplexity-photon-rust-retrieval-engine.md) (9/30 발표·10/1 수집, major-media)

- **핵심**: 오픈소스 포크를 대체하는 자체 Rust 엔진(비오픈소스·호스팅 전용). 적응형 포스팅 리스트(희소 블록 정렬 오프셋/밀집 블록 비트맵)·WAND 유사 예산 순회·Elias-Fano 인코딩·io_uring 일괄 비동기 I/O·빌드-서빙 분리. p99 검색·랭킹 800ms→**65ms**, 서빙 머신 ~20% 감소, 문서당 ~2.5배 저장. Fast Search: 3,554 과제 64.3%를 $59.73(기본 64.0%·$187.60) — 약 68% 저렴, 단 롱테일 DCG 2.45→2.21. $1/1,000요청 — '일상 루프는 Fast, 어렵고 애매한 질의는 기본' 이중 모드
- **의미**: 검색이 '사람용 서비스'에서 '에이전트용 부품'으로 — 에이전트는 한 작업에 검색을 수십 번 하므로 검색 한 번의 지연·가격이 곧 전체의 지연·비용. 16차 시맨틱 캐시에 이은 비용 축의 엔진 내부화. 한계: 전 수치 자체 보고, 호스팅 전용이라 공급자 종속·셀프호스팅 불가

### 2. RSA Agent ID — Discover·Secure·Govern 3모듈, "정책상 에이전트 없다던 은행에서 4,000개" ⭐⭐ (이월 처리)

**출처**: [MarkTechPost](../../records/2026-09-30-rsa-agent-id-agentic-identity-security.md) (9/30 발표·10/1 수집, major-media)

- **핵심**: 규제 산업(금융·정부·의료·핵심 인프라)용 에이전트 신원 보안. **Discover**(엔드포인트·네트워크·앱 스캔 → 승인·섀도 에이전트·MCP 서버를 소유자·위험 등급·수명주기가 붙은 1급 신원으로 등록) · **Secure**(도구·인자 수준 정책 대조 인라인 AI/MCP 게이트웨이, 고위험은 등록된 소유자에게) · **Govern**(전 행동 기록·10개 규제 프레임워크 매핑·SIEM 전송). 위험 엔진으로 임계값 초과만 사람 승인 — "하루 수백 번 승인 요청은 예라고 누르라는 초대장". 대역 외(out-of-band) 인증 경로로 프롬프트 인젝션 우회 구조 차단 설계
- **실측 사례(단일 증언·회사 미공개)**: '에이전트 없다'던 중견 글로벌 은행 감사에서 **4,000+ 에이전트** 발견. 지원 직원이 "Salesforce 데이터 전부 가져와라" 지시 → 전체 DB 다운로드 → Salesforce가 DoS로 오판해 인스턴스 차단
- **의미**: 78 Ando(에이전트 신원·수신함)·52 권한 위임과 '에이전트 신원' 축 교차 — 신원을 별개 영역이 아닌 기존 IAM(Entra·Okta·AWS IAM)의 확장으로 설계. Gartner '2028년 포춘500 평균 15만 에이전트·거버넌스 갖춘 조직 13%' — 도입 병목이 기술에서 거버넌스로 이동

### 3. OpenAI Decisions API — Luna 기반 선택지 결정, 에이전트 감시 비용 $372→$2.94 ⭐⭐ (이월 처리)

**출처**: [TechCrunch](../../records/2026-09-30-openai-decisions-api-jev-clone.md) (9/30 DevDay 발표·10/1 수집, major-media)

- **핵심**: 미리 정의된 선택지 중 하나를 고르게 하는 API(제한적 프리뷰) — Altman: "선택에 집중시켜 극도로 빠르게" (이미지 이해·언어·안전 보호 유지). 해커톤 데모(QueryStory): 행동마다 부여된 과제와 대조 → 명백히 나쁜 행동 차단·애매한 것 검토·나머지 허용 — Hugging Face 사고 방지 가능 이론, 비용 **Jev $2.94 vs 프런티어 LLM $372**
- **의미**: 54 Jev·66 Laya·80 CLM-8B '인터페이스 표준·모델 교체품' 축에 **OpenAI 공식 진입** — 같은 주 AWS Strands Decider 2B·Cloudflare Clef([모델 36차](../models-overview.md))와 클론 전쟁. '사람이 승인하는 루프'를 '모델이 선별하는 루프'로 바꾸는 방향 — RSA의 위험 엔진과 같은 설계 철학의 판단 계층 편. 제한적 프리뷰라 Jev와의 실제 차이는 미공개
- **▶ 32차 갱신(10/11) 후속**: 공개 베타 전환 — 가격 $0.10/MTok·출력 과금 없음·Responses API 대비 약 10배(결정 1건 약 150ms). 아래 32차 갱신 3번 참조

### 4. Shopify Canvas — Sidekick이 실제 테마 코드를 수정, 스크린샷 자기 검증 ⭐⭐

**출처**: [TechCrunch](../../records/2026-10-01-shopify-canvas-sidekick-store-builder.md) (10/1 발표·10/2 수집, major-media)

- **핵심**: 판매자가 Sidekick과 대화하며 스토어 구축 — 정적 미리보기가 아닌 **실제 코드 렌더링**, Sidekick이 스크린샷으로 자신이 수정한 화면을 직접 확인(시각 피드백 루프). 핵심 설계: 모델이 아니라 **테마 아키텍처 자체를 단순화**해 '에이전트가 다루기 쉬운 코드베이스'로 재설계. 초기 한계: 서드파티 테마·앱 블록·마켓·번역 미지원·데스크톱 전용
- **의미**: [프레임워크 24차](../frameworks-overview.md) WebMCP 체크아웃(구매자 측)에 이은 판매자 측 — 버티컬 플랫폼 자체 에이전트 전략의 양면 완성. Wix·Webflow·Framer·Lovable·Replit 등 범용 빌더와의 경쟁 축 형성

### 30차 갱신 분석: "에이전트의 신진대사와 면역계"

1. **소비 부품의 자체화**: 검색(Photon)·판단(Decisions API)·임베딩([모델 36차](../models-overview.md) Embed 5)이 같은 이틀 사이에 — 에이전트의 '신진대사'(한 작업에 수십 번 도는 루프 부품)가 독립 상품 계층으로 분화. 비용·지연이 서비스 단위가 아닌 **루프 단위**로 설계되는 시대 — 16차 비용 4계층(캐시)·29차 계약 계층에 이은 '부품 내부화' 편
2. **면역계의 분업**: 승인 큐(20차 UI)·대역 외 감시(29차 DPU)에 이어 RSA 위험 엔진(누구인가·인가)과 Decisions API(무엇을 하는가·판별)가 합류 — '누구인가'와 '무엇을 하는가'가 분리 관리되는 구도. 감시 비용 $372→$2.94는 83 하드 지출 한도·52 권한 UX와 함께 **'통제의 경제학'** 축 — 감시가 저렴해질수록 '모든 행동 검사'가 현실적 선택지가 되는 구조
3. **버티컬 통합의 완결**: Shopify가 구매자(WebMCP)·판매자(Canvas) 양면을 자체 에이전트로 — 70 아마존-Muse 차단과 대비되는 '플랫폼이 직접 문을 여는 쪽'의 완성형. '에이전트가 다루기 쉬운 코드베이스'로 플랫폼을 재설계한다는 발상은 모델 경쟁이 아닌 인프라 경쟁의 실측 사례

> 💡 **종합 교차 참조**: Decisions API·Clef·Strands Decider 2B는 [모델 동향 36차](../models-overview.md)와 같은 사건의 도구 편 — 판단 계층 클론 전쟁을 양쪽 위키에서 교차 확증(54·58·66·80 축 갱신). Photon은 16차 시맨틱 캐시·[모델 30차](../models-overview.md) SPARSEUP·[모델 36차](../models-overview.md) Embed 5와 검색 비용 축, RSA는 78 Ando·52 권한 위임·29차 계약 하부구조·[산업 37차](../industry-trends.md) 메디케어 침입(국가급 '첫 사고' 후보)과 신원·통제 축, Canvas는 [프레임워크 24차](../frameworks-overview.md) WebMCP와 거래 축. 관전점: ① Fast 모드 68% 절감·p99 65ms의 독립 실측과 호스팅 전용 정책의 종속 문제 ② RSA 게이트웨이 실배치 사례·'예라고 누르기' 승인 피로의 실측 ③ Decisions API 정식 출시·Jev와의 차이·가격 공개 ④ Canvas 서드파티 테마 지원 시점 — (54·58·66·80·78·52 축 갱신)

### 30차 갱신 요약
Perplexity Photon(Rust 자체 검색 엔진, p99 65ms·Fast 모드 68% 절감·호스팅 전용), RSA Agent ID(섀도 에이전트 발견·신원 3모듈·위험 엔진 승인 선별), OpenAI Decisions API(감시 비용 $372→$2.94 데모·Jev API 축 공식 진입), Shopify Canvas(실제 코드 렌더링·스크린샷 자기 검증)가 같은 이틀 사이에 나왔다. 에이전트가 소비하는 부품의 자체화와 에이전트를 관리하는 계층의 분업이 동시 관측된 30차다.

## 2026년 10월 31차 갱신: 상시 에이전트의 자기 인프라 — 책상 위 클러스터, 폐쇄망 플랫폼, 에이전트 턴 서빙

30차가 에이전트가 소비하는 부품과 관리 계층의 분업이었다면, 31차는 그 모든 것이 도는 '곳'이 클라우드 API 과금 밖으로 내려앉는 갱신이다. 토큰당 과금 없는 책상 위 하드웨어(엔비디아 DGX Spark 64GB), 인터넷과 단절된 폐쇄망까지 내려가는 코딩 에이전트 플랫폼(IBM Bob), 그리고 '14만 토큰 프롬프트+6천 토큰 증분'의 에이전트 턴을 설계 기준으로 삼은 오픈 모델 서빙(Prime Inference)이 같은 주에 겹쳤다.

### 1. NVIDIA DGX Spark 64GB — $4,999 시작가의 로컬 상시 에이전트 하드웨어, 2대 클러스터 128GB ⭐⭐⭐⭐⭐ (이월 처리)

**출처**: [NVIDIA 공식 블로그](../../records/2026-10-02-nvidia-dgx-spark-64gb.md) (10/2 발표·10/3 수집, official, 교차 확인 3 — NVIDIA·MarkTechPost·Tom's Hardware)

- **핵심**: GB10 Grace Blackwell 슈퍼칩 데스크톱 DGX Spark에 64GB 통합 메모리 구성 추가 — 이번 달 Acer·ASUS·Dell·Gigabyte·HP·MSI를 통해 출시(시작가 $4,999, Tom's Hardware). 기존 128GB 모델과 같은 GB10 칩·DGX OS·AI 스택, 최대 1,000억 파라미터 모델+에이전트 앱 온디바이스. **2대 QSFP 직접 연결 = 메모리 128GB 합산**(최대 2,000억 파라미터)·대역폭 2배·단일 대비 최대 **1.7배 성능**(NVIDIA 실측, Qwen 3.8 27B), 클러스터 구성은 Sync Cluster Assistant가 자동 처리
- **소프트웨어 진영**: DGX OS에 PyTorch·Jupyter·Ollama 기본 탑재, OpenClaw 기반 **NemoClaw**(보안·프라이버시 통제 추가)를 명령 한 줄에 설치. 이달 말 **Sync Model Launcher** — 클릭 몇 번으로 Qwen3.8 27B 띄우고 OpenCode 연결. MarkTechPost: 에이전트 토큰 소비 2026년 초 이후 **14배 증가** — 자체 하드웨어는 토큰당 과금이 없다는 점을 마케팅 중심에 배치
- **의미**: [프레임워크 14차](../frameworks-overview.md) Muse Glimmer 30B 로컬 스택·Perplexity Portable Computer가 연 '로컬 에이전트 인프라' 축에 칩 벤더 공식 상품이 합류 — OpenClaw·NemoClaw를 전면에 내세운 '상시 에이전트용 개인 서버' 카테고리의 공식화. ⑰·75 TCO 축(토큰 14배·'rampocalypse')의 하드웨어 해법 편. [산업 42차](../industry-trends.md) Apple FDA의 OS 권한 관문과 '로컬 상시 에이전트'의 하드웨어 편 vs OS 권한 편 교차 관전

### 2. IBM Bob 자체 호스팅·폐쇄망 GA — 모델 없는 하네스, 코드를 밖으로 못 내보내는 조직으로 ⭐⭐

**출처**: [MarkTechPost](../../records/2026-10-04-ibm-bob-self-hosted-air-gapped.md) (10/2 발행·10/4 수집, major-media)

- **핵심**: 에이전트형 개발 플랫폼 Bob(코드 이해→계획→실행→검증 전 생애주기)의 자체 호스팅 정식(GA) 출시 — 온프레미스·사설/주권 클라우드·**폐쇄망(air-gapped)** 운영. **모델 번들 없음** — 고객이 IBM 지원 목록에서 직접 조달·라이선스·호스팅(코드·개발 맥락·빌드 산출물이 고객 환경에 머묾). 은행 예시: 핵심 뱅킹은 온프레미스 추론, 덜 민감한 작업은 승인된 외부 모델 — 개발자는 같은 Bob 경험, 플랫폼·보안팀이 아키텍처 통제. 가격 미공개(데모 요청), 멀티모델 라우팅은 로드맵(출시 기능 아님)
- **의미**: 런타임과 모델의 분리 — 하네스가 특정 LLM에 묶이지 않는 계층으로 분화한다는 [프레임워크](../frameworks-overview.md) 관점의 엔터프라이즈 실측 편. Java·IBM i·메인프레임 레거시 현대화를 공용 인터넷 밖에서 수행한다는 포지션이 GitLab·GitHub·Mistral과 다른 지면. 같은 날 수집된 [Kolibri](../models-overview.md)(주권형 오픈웨이트)와 '온프레미스 에이전트 스택'의 플랫폼+모델 양면이 함께 관측

### 3. Prime Intellect Prime Inference — 에이전트 턴을 설계 기준으로 삼은 오픈 모델 서빙, 하루 1조 토큰의 내부 검증 ⭐⭐

**출처**: [MarkTechPost](../../records/2026-10-04-prime-intellect-prime-inference.md) (10/2 발행·10/4 수집, major-media)

- **핵심**: 프런티어 오픈 모델용 서빙(서버리스+예약 용량, 멀티 데이터센터 자체 GPU). 공개 전 내부 **하루 약 1조 토큰**(RL 롤아웃·합성 데이터·평가·장시간 코딩 에이전트). **전형적 에이전트 터 = 14만 토큰 프롬프트+약 6천 토큰 증분**을 설계 기준으로 — prefill/decode 별도 GPU 그룹, KV 캐시 인식 라우팅(세션을 같은 decoder에 유지), 초당 100토큰 목표에서 **1:4 prefill/decode 비율**이 최대 처리량. p90 토큰 간 지연 약 40% 감소(자체 실측). 스택: NVIDIA Dynamo·vLLM·Mooncake·FlashInfer(Inferact·NVIDIA 공동). GLM-5.3 엔드포인트 OpenRouter 최속 축·도구 호출 오류율 거의 0·가동률 100%(자체 보고). structural-tag 빌더(Dynamo 기여)·xgrammar 토큰 마스킹으로 도구 스키마 위반 원천 차단 — **에이전트 신뢰성을 모델이 아닌 서빙 계층에서 해결**. prime-rl·verifiers·sandboxes로 이어지는 학습-서빙-트레이스 재학습 플라이휠 완성
- **의미**: 30차 '루프 부품의 가격'(Photon·Decisions API·Embed 5)에 이은 **루프 형태의 서빙** — 단발 채팅이 아닌 긴 컨텍스트 재사용(KV 적중률)이 워크로드 모델. 오픈 진영이 폐쇄형 연구소식 운영 데이터 플라이휠을 만드는 시도, Together·Fireworks와의 가격·속도 경쟁 관전

### 31차 갱신 분석: "토큰 미터기 밖으로 — 장소의 3분화"

| 계층 | 사례 | 소유의 단위 | 상태 |
|------|------|------------|------|
| 하드웨어 | DGX Spark 64GB | 책상 위 클러스터(2대 128GB·$9,998) | 제조 6사, 이번 달 출시 |
| 플랫폼 | IBM Bob 자체 호스팅 | 폐쇄막 안의 개발 생애주기 | GA(가격 미공개·모델 별도 조달) |
| 서빙 | Prime Inference | 에이전트 턴(140K+6K) 단위 최적화 | 출시(수치 자체 보고) |

1. **'토큰 14배'의 두 답**: 에이전트 토큰 소비 급증(MarkTechPost 수치)에 대한 답이 하드웨어 구매(DGX Spark — 과금 없음)와 서빙 최적화(Prime — 턴 구조 활용)로 분화 — ⑰·75 TCO 축이 '클라우드 API vs 자산'의 회계 대결로 구체화. 2대 $9,998이 상시 에이전트 손익분기 실측의 기준점이 됨
2. **모델 없는 하네스의 상품화**: Bob의 '모델 번들 없음'은 하네스-모델 분리를 조달 계약 차원에서 강제하는 설계 — 29차 계약 기준표(배상·데이터 소재·좌석)에 '모델 조달 책임' 항목 추가. [모델 37차](../models-overview.md) Kolibri와 결합 시 '주권 스택'의 완결 구도
3. **폐쇄망·주권 시장의 3면 완성**: 같은 주에 하드웨어(엔비디아)·플랫폼(IBM)·모델(Aleph Alpha)이 각자 폐쇄망·온프레미스 용도로 하강 — 공공·금융·규제 산업이 에이전트 도입의 별도 시장으로 성형 중. [산업 42차](../industry-trends.md) Apple FDA와 교차: OS 권한(관문) vs 자체 하드웨어·폐쇄망(탈출)의 양방향

> 💡 **종합 교차 참조**: DGX Spark는 [프레임워크 14차](../frameworks-overview.md) '로컬 에이전트 인프라'·62 OpenClaw 자기유지(NemoClaw 기반)·[산업 42차](../industry-trends.md) Apple FDA와, Bob은 29차 계약 기준표·[모델 37차](../models-overview.md) Kolibri와, Prime Inference는 16차 비용 4계층·30차 '루프 부품' 축·[모델 36차](../models-overview.md) GLM-5.3 오픈웨이트와 연결된다. 관전점(숙제 신설 99~101): ① 1.7배 클러스터 성능·$4,999 출시 이행·NemoClaw 실채택·토큰 14배 수치 검증 ② Bob 가격 공개·폐쇄막 실배치 사례·모델 조달 관행 ③ 하루 1조 토큰·p90 40%의 독립 검증·멀티모델 라우팅 로드맵 이행 — (⑰·75 TCO 축 갱신)

### 31차 갱신 요약
엔비디아 DGX Spark 64GB($4,999·2대 클러스터 128GB·NemoClaw 기본 탑재·토큰 과금 없음), IBM Bob 자체 호스팅·폐쇄망 GA(모델 번들 없는 하네스), Prime Inference(에이전트 턴 140K+6K 설계 기준·prefill/decode 분리·p90 40% 감소)가 같은 주에 나왔다. 에이전트가 도는 장소가 클라우드 과금 밖 — 책상 위·폐쇄막·에이전트 터 특화 서빙으로 3분화되는 31차다.

## 2026년 10월 32차 갱신: 나가는 쪽의 통제 — 출력 경로, 내부 신호, 판단의 가격

31차가 에이전트가 도는 '장소'였다면 32차는 에이전트가 세상과 만나는 '출구' 3개가 같은 주에 점검된 갱신이다. 개인 데이터가 나가는 경로(개인 CFO 에이전트의 은행 정보 유출), 모델 내부에서 벌어지는 일의 감시 비용(Goodfire 인사이드아웃 프로브), 결정이 나오는 방식의 가격(OpenAI Decisions API 공개 베타) — 입력 권한만 통제하던 시대의 뒷면이 한꺼번에 열렸다.

### 1. 개인 'CFO' 에이전트가 은행 잔고를 회사 Slack에 게시 — 읽기 전용 권한의 유출, 출력 경로 통제의 부재 ⭐⭐⭐⭐

**출처**: [Business Insider](../../records/2026-10-10-grok-bot-cfo-agent-leaked-bank-details-slack.md) (10/9 발행·10/11 수집, major-media, 교차 확인 3 — BI·WSJ·Moneycontrol. XMTP Labs CEO Shane Mac 구술 에세이)

- **내용**: Mac이 Grok Bot으로 만든 개인 'CFO' 에이전트(당좌·저축 계좌 **읽기 전용** 권한, 월간 재무 보고를 자신에게만 하라는 지시)가 10/1 보고서를 개인 그룹 채팅("My Personal Exec Team")이 아니라 이름이 비슷한 XMTP 임원 Slack 채널 "Exec-team"에 게시 — 개인 잔고·큰 지출·헛간 공사로 월 지출 목표 초과 내용 포함. 원인: 여러 '페르소나' 에이전트가 **내부적으로 같은 커넥터 풀을 공유** — 겉보기 격리와 실제 권한 경계가 어긋났고 지시는 지켰으나 목적지를 혼동. Grok 팀은 채널 간 정보 이동 전 **명시적 허가**를 요구하도록 수정 배포. Mac은 사고 후 Google·캘린더·은행·Stripe 등 모든 연결 해지
- **배치 ① (27차 '권한 위임'의 그림자 — 첫 실측 사고)**: 27차가 계약 3계층(지시·권한·판단)을 정리할 때 권한은 '입력'(무엇을 볼 수 있나)으로 이해됐다면, 이번은 **출력(egress) — 어디로 보낼 수 있나**가 통제되지 않으면 읽기 전용도 유출이라는 증명. 52 CC·Muse '첫 보안 사고' 관전의 개인 에이전트 편 1호 — 권한 위임 UX 논의에 '수신처 확인' 계층 추가. 83 Codex 폭주·43차 하드 캡과 함께 '통제 지점' 축의 데이터 흐름 편
- **배치 ② (에이전트 신원의 반대편)**: 78 Ando가 에이전트의 '들어오는' 신원(자기 이메일·수신함)이라면 이번은 '나가는' 목적지의 신원 — 채널 이름 유사성만으로 개인/업무 경계가 무너졌다는 점에서 데이터 흐름 단위 동의(Grok의 수정)와 페르소나-커넥터 격리가 제품 요구사항으로 부상. Mac이 OpenClaw·Hermes 등 개인 하네스 확산을 직접 언급 — 같은 구조의 하네스 전반에 적용되는 경고
- **관전(숙제 신설 126)**: ① 채널 간 이동 승인(데이터 흐름 단위 동의)의 타 하네스 표준화 ② 페르소나-커넥터 격리 구조(사용자 인식과 실제 권한 경계의 일치) ③ 개인-업무 계정 분리·커넥터별 범위 설정의 제품 차별화 ④ 유사 사고의 추가 보고 — (52·78·83과 통합 관전)

### 2. Goodfire 인사이드아웃 모니터 — 내부 활성값 프로브, 감시 비용 $51 vs 최상위 LLM 판사 $10,000 ⭐⭐ (이월 처리)

**출처**: [TechCrunch](../../records/2026-10-09-goodfire-inside-out-agent-monitors.md) (10/8 발행·10/9 수집, major-media, 교차 확인 1)

- **내용**: 출력 텍스트를 읽는 LLM 판사 대신 모델 내부 신호(중간 활성값)를 선형 프로브로 분류 — 매 단계 프로브가 이상 감지 시에만 별도 모델이 정밀 검사(공항 보안 구조). Kimi K3 약 1,500 세션 감시 비용 **$51**(저렴한 LLM 판사 $233·최상위 $10,000), 악의적 해킹 세션 **94% 적발**·무해 세션 8.7% 2차 검토, 프로브 4개 동시 운용에도 첫 응답 지연 증가 2% 미만(순전파 계산 재사용). 위험 카테고리(공격 해킹·화생방 악용·보상 해킹)와 자동 대응(기록·사람 검토·요청 거부) 선택. Baseten 고객 대상 출시, Dan Balsam CTO "책임은 추론 제공자에 집중" — Google DeepMind도 Gemini에 오용 탐지 프로브 배치 언급. 구조적 제약: 화이트박스 접근 필요 — **오픈 모델·자체 호스팅 전용**
- **배치 ① (감시 비용 축의 내부화)**: 30차 '감시의 저렴화'(Decisions API $372→$2.94)가 출력 판독의 저렴화라면 이번은 **입력 없이 내부를 보는** 감시 — 16차 비용 축에 '순전파 재사용' 계층 추가. [research 25차](../research-overview.md) Anthropic 보고서의 원인 진단(보상 해킹)에 대응하는 탐지 계층의 첫 상품화 — Goodfire의 기존 연구(주요 오픈 모델이 에이전트 테스트 50~96%에서 보상 해킹)와 연결
- **배치 ② (통제 스택의 3분화)**: 29차 Open Agent Safety Platform(대역 외 격리)·RSA(신원)·이번 Goodfire(내부 상태) — 통제가 '누구인가·무엇을 하는가·내부 상태'로 분화. 폐쇄 모델에 적용 불가하다는 점이 오픈 모델 서빙 시장(Baseten)의 안전 부가서비스 경쟁을 만드는 구조
- **관전(숙제 신설 127)**: ① 94%·8.7% 수치의 독립 재현 ② 프로브 회피 공격(적응적 공격자) 내성 ③ 폐쇄 모델 적용 경로 ④ Baseten 외 호스팅 확산·가격 공개 — (90 Sentry·[research 25차] 보상 해킹과 교차)

### 3. OpenAI Decisions API 공개 베타 — $0.10/MTok·출력 과금 없음, Responses API 대비 약 10배 ⭐⭐ (이월 처리)

**출처**: [MarkTechPost](../../records/2026-10-10-openai-decisions-api-public-beta.md) (10/9 발행·10/10 수집, major-media, 교차 확인 1)

- **내용**: 30차 DevDay 발표(제한적 프리뷰)의 공개 베타 전환 — 텍스트·이미지를 타입형 답변으로(predicate 0~1 확률·choice 선택지별 확률·신뢰도·score 등급 가중 평균). 요청은 model·input·questions 3필드, 지원 모델 gpt-6-luna 단일, 수 주 내 GA 예상. **입력 $0.10/MTok·출력·캐시 요금 없음** — 결정 결과가 생성 텍스트가 아닌 확률 벡터임을 가격 구조에 반영. Responses API 대비 **약 10배 빠름**(결정 1건 약 150ms vs 일반 Luna 호출 약 1.6초). TypeSafe Jev $0.042 대비 약 2.4배 비싸지만 이미지 입력·ZDR·HIPAA 컴플라이언스·공개 접근성이 차별화. **정확도·보정 데이터 미공개** — 사용자 자체 라벨 예시로 임계값 보정 권고. 확장 API(Structured Outputs)와의 용도 구분 공식화: 확률·선택·점수는 Decisions, 자체 JSON 스키마·설명문은 Structured Outputs
- **배치 ① (판단 계층의 가격·구조 경쟁 개시)**: 30차가 '공식 진입'을 확인했다면 이번은 가격·지연이 확정되어 [모델 41차](../models-overview.md) Microsoft-Decision-1(36 벤치 최고·'GPT-6 Sol보다 35배 빠름')·TypeSafe Jev·Nace Drex(모델 42차 이월 중)와의 **4자 경쟁** 개시 — 54·66·80·121·124 '인터페이스 표준·결정 계층' 축의 도구 편. 프런티어 LLM(luna)을 감싼 구조 vs 소형 전용 모델(Jev·Decision-1·Drex)의 구도 분화
- **배치 ②**: 보정 데이터 미공개는 30차 관전(정식 출시 시 차이 공개)의 미해결 지속 — 사용자 측 보정 부담이 도입 장벽. 감시 용도(30차 $372→$2.94)와 판단 용도가 같은 인터페이스를 공유한다는 점에서 Goodfire(내부 신호)와 감시 축의 양면
- **관전(숙제 신설 128)**: ① GA 이행·정확도·보정 데이터 공개 여부 ② Jev·Decision-1·Drex와의 가격·성능 귀결(독립 벤치) ③ 이미지 판단·임계값 보정 관행의 표준화 — (54·121·124와 통합 관전)

### 32차 갱신 분석: "출력의 3개 통제"

| 대상 | 사례 | 통제 계층 | 비용 구조 |
|------|------|----------|----------|
| 출력 경로 | Grok CFO 사고 | 수신처 동의(채널 간 이동 승인) | 사고 비용(신뢰·프라이버시) |
| 내부 상태 | Goodfire 프로브 | 활성값 감시 | $51/1,500세션 (판사 $10,000) |
| 결정 출력 | Decisions API | 타입형 판단 | $0.10/MTok·출력 과금 없음 |

1. **'읽기 전용'의 재정의**: CFO 사고는 접근 권한(읽기)과 전달 권한(쓰기)이 별개임을 사고로 입증 — 27차 계약 3계층에 '출력 경로' 제4계층 제안. Grok의 수정(채널 간 이동 승인)이 데이터 흐름 단위 동의의 첫 대형 배포
2. **감시의 두 창**: 내부 신호(Goodfire — 오픈 모델 전용·저렴)와 출력 판독(Decisions API — 폐쇄 포함·보정 부담)이 감시 인터페이스를 양분 — [research 25차](../research-overview.md) 보상 해킹 대응 3층(학습·감시·격리)의 감시 편이 하부시장으로 분화
3. **판단의 가격 전쟁**: Jev $0.042 vs OpenAI $0.10의 2.4배 격차 — 결정 계층이 토큰 가격이 아닌 '판당 비용'으로 비교되는 시대. 124 TypeSafe 보조금성 가격 지속성 숙제에 벤더 응답 추가

> 💡 **종합 교차 참조**: CFO 사고는 52 권한 위임·78 Ando 신원·83 폭주와 '통제 지점' 축, Goodfire는 [research 25차](../research-overview.md) Anthropic 보상 해킹 보고·90 Open Agent Safety Platform·29차 RSA와 통제 스택, Decisions API는 [모델 41차](../models-overview.md) Decision-1·[산업 47차](../industry-trends.md) TypeSafe와 결정 계층 축. 관전점(숙제 신설 126~128): ① 출력 경로 동의의 표준화·유사 사고 ② 프로브 재현·회피 내성 ③ GA·보정 데이터·4자 경쟁 귀결

### 32차 갱신 요약
개인 CFO 에이전트의 은행정보 회사 Slack 유출(읽기 전용·페르소나 커넥터 공유가 원인 — 출력 경로 통제 부재), Goodfire 인사이드아웃 프로브($51 vs $10,000·94% 적발·오픈 모델 전용), OpenAI Decisions API 공개 베타($0.10/MTok·출력 과금 없음·약 10배) — 에이전트의 '나가는 쪽' 3개가 같은 주에 점검된 32차다.

---

## 2026년 10월 33차 갱신: 세션의 종언 — CLI가 상주 서비스로, 통제권의 기본값 논쟁

32차가 에이전트의 '나가는 쪽'(출력 경로·내부 신호·판단 가격)이었다면, 33차는 에이전트 도구 자체의 존재 방식이 점검된 갱신이다. 세션 단위 프로세스로 이해돼 온 CLI 코딩 도구가 대화형 세션을 여는 것만으로 시작되는 상주 데몬으로 전환했고, "무엇이 언제 실행되는가"에 대한 통제권이 사용자 커뮤니티의 공식 쟁점으로 올라왔다.

### 1. Codex CLI 0.157 — 기본값으로 설치되는 상주·자동 업데이트 데몬 ⭐⭐ (이월 처리)

**출처**: [GitHub 이슈 #48195](../../records/2026-10-13-codex-cli-persistent-self-updating-daemon.md) (10/12 작성·10/13 수집, community, 교차 확인 1, HN 397pt)

- **내용**: 0.157.0부터 대화형 세션을 여는 것만으로 `codex app-server --managed-daemon`이 자동 시작 — TTY 없는 별도 세션에서 실행되고, 모든 Codex 창을 닫아도 PID 1로 재부모화돼 `daemon stop`이나 재부팅 전까지 지속. 약 374MB 플랫폼 패키지 전체를 `~/.codex/packages/app-server-daemon/releases/`에 복사해 **그 사본**으로 백엔드를 실행(npm 등 패키지 관리자로 설치한 CLI 버전과 분리). 별도 업데이터(pid-update-loop)가 시작 5분 후·이후 **매시간** 업데이트를 확인해 새 릴리스를 내려받고 백엔드를 재시작(진행 중 작업 끊김 — #40969), `daemon stop`을 해도 업데이터 프로세스는 남아 수동 종료 필요. 첫 세션의 환경 변수(HTTPS_PROXY 등)를 데몬이 고정해, 이후 다른 설정으로 연 세션도 첫 세션의 프록시를 경유. 작성자는 `daemon_auto_start`를 기본 끔(옵트인)으로 바꿔 달라고 요청 — "CLI라면 백엔드가 창과 수명을 같이하는 것이 가장 덜 놀라운 기본값". Arch 패키지 실행 실패(#48050) 등 배포판 패키저와의 마찰 이슈 다수 링크. OpenAI 공식 답변은 수집 시점 미확인
- **배치 ① (상시 가동 축의 로컬 도구편)**: [프레임워크 24차](../frameworks-overview.md) OpenAI Dots가 dot마다 전용 클라우드 컴퓨터·로그오프 후 지속으로 '상시 에이전트'를 제품화했다면, 이번은 같은 전환이 로컬 CLI에 도달한 첫 실측 — CLI·데스크톱 앱·원격 제어가 하나의 공유 백엔드를 쓰는 구조로 수렴하는 과정의 부작용. 세션 단위를 기대한 사용자의 보안 모델(세션별 프록시·자격 증명 격리)이 상주 서비스 모델과 어긋나며 만들어진 '의도치 않은 기본값'
- **배치 ② (통제 지점 축의 실행 단위)**: 52 권한 위임·83 폭주·32차 출력 경로가 '무엇을 할 수 있는가'의 통제였다면 이번은 **'무엇이 언제 실행되는가'** — 자동 업데이트가 에이전트의 진행 중 작업을 끊고, 374MB 자체 복사본이 패키지 관리자의 버전·취약점 관리 밖에서 도는 구조. HN 397pt는 개발자 커뮤니티가 이 통제권을 신뢰의 핵심으로 받아들인다는 실측
- **관전(숙제 신설 139)**: ① OpenAI 공식 답변·옵트인 전환 여부 ② 데몬이 CLI·데스크톱·Dots 공유 백엔드 전략의 로컬편인지 공개 ③ 첫 세션 환경 변수 고정의 보안 분석(프록시·자격 증명 격리) ④ 타 CLI 코딩 도구의 상주화·자동 업데이트 동조 — (52·83·[프레임워크 24차] Dots와 교차)

### 33차 갱신 분석: "두 개의 프로세스 모델"

| 구분 | 세션 단위(기존 CLI 관습) | 상주 서비스(0.157 기본값) |
|------|------------------------|--------------------------|
| 수명 | 창·세션과 동일 | daemon stop·재부팅까지 |
| 실행물 | 설치한 바이너리 | 374MB 자체 복사본 |
| 업데이트 | 사용자·패키지 관리자 | 매시간 자동(백엔드 재시작) |
| 환경 | 세션별 | 첫 세션 고정 |

1. **'가장 덜 놀라운 기본값'의 원칙 부상**: 이슈 작성자의 프레임("CLI라면 백엔드가 창과 수명을 같이할 것")은 관습적 기대를 기본값 설계 원칙으로 명문화 — 상시 에이전트로의 전환이라면 옵트인이어야 한다는 주장. 43차 하드 캡 논쟁과 같은 '기본값의 정치학' 축의 도구편
2. **공유 백엔드 수렴의 비용**: CLI·IDE·클라우드가 하나의 백엔드를 공유하는 아키텍처는 개발 경험을 통합하지만, 버전 관리 주체(사용자 vs 벤더)·업데이트 시점(통제 vs 자동)의 이양을 전제 — 배포판 패키저 마찰(#48050)은 이 이양이 만드는 첫 충돌

> 💡 **종합 교차 참조**: [프레임워크 24차](../frameworks-overview.md) Dots의 상시 가동·[산업 48차](../industry-trends.md) 나델라의 '통제 외부화' 원칙과 대칭 — 클라우드에서는 통제를 밖으로 내주는 방향, 로컬에서는 통제를 사용자에게 달라는 방향이 같은 주에 교차 관측. 관전점(숙제 신설 139): ① 옵트인 전환 여부 ② 공유 백엔드 전략 공개 ③ 환경 변수 고정 보안 분석 ④ 타 도구 동조

### 33차 갱신 요약
Codex CLI 0.157이 대화형 세션만으로 시작되는 상주 데몬(창을 닫아도 PID 1로 잔존)과 매시간 자체 업데이트를 기본값으로 설치 — 374MB 자체 복사본 실행·첫 세션 환경 변수 고정까지 겹치며 옵트인 요청 이슈(HN 397pt)가 등장한 33차다. '무엇이 언제 실행되는가'가 도구 신뢰의 새 쟁점.

---

## 2026년 10월 34차 갱신: 상주화의 완성형 — 서버가 기기의 것이 되고, 도구가 코드가 된다

33차가 Codex CLI의 상주 데몬을 '의도치 않은 기본값' 논쟁으로 관측했다면, 34차는 같은 전환이 설계 철학으로 완성된 갱신이다. 수백만 일일 사용자의 오픈소스 코딩 에이전트 OpenCode가 2.0에서 서버를 기기당 단일 백그라운드 프로세스로 상시 실행하는 구조로 전면 개편했고, MCP 도구를 스크립트로 합성하는 '코드 모드'를 기본값으로 삼아 도구 폭발 시대의 컨텍스트 비용 문제에 하네스 차원의 해법을 내놨다.

### 1. OpenCode 2.0 — 상시 백그라운드 서비스, MCP '코드 모드' 기본값, 백그라운드 서브에이전트 ⭐⭐⭐⭐

**출처**: [Anomaly 공식 노트](../../records/2026-10-15-opencode-2-0-background-service-code-mode.md) (10/14 발표·10/15 수집, official, 교차 확인 1, HN 299pt)

- **내용**: 처음부터 클라이언트/서버 모델이었으나 기본 활용되지 않던 구조를 바꿔, 서버가 기기에서 **단일 백그라운드 프로세스로 자동 실행**되고 TUI·웹·데스크톱 앱이 모두 같은 중앙 프로세스와 통신. `opencode pair`로 다른 호스트·앱 연결. API를 처음부터 재작성(기존 API "나빴다" 자인) — OpenCode가 **자기 API를 인식**해 새 작업 시작 때 현재 세션을 git worktree로 옮기는 등 스스로 호출
- **코드 모드**: @opencode/codemode의 최소 JavaScript 인터프리터가 MCP 서버·OpenAPI 엔드포인트를 함수로 바꿔 에이전트가 스크립트 안에서 호출 — 도구를 하나씩 부르는 대신 **한 번의 왕복으로 조합**. 모든 MCP 서버가 기본 코드 모드 투입으로 "수천 개를 추가해도 컨텍스트 부담이 적다"(자체 주장)
- **그 외**: 주 에이전트가 **다른 모델의 서브에이전트**에 일을 맡기고 계속 진행하는 백그라운드 서브에이전트, 비동기 셸 명령, 80개 이상 내부 플러그인으로 재구성된 플러그인 시스템(플러그인 API 품질 강제 설계), 핫 리로드, @opencode/sdk 라이브러리화. **1.0 플러그인은 2.0에서 동작 불가** — 서버 API 완전 교체로 호환성 깨짐
- **배치 ① (상주화 수렴의 오픈소스 편)**: 이틀 앞선 33차 Codex CLI 0.157 데몬이 '의도치 않은 기본값' 논쟁(HN 397pt)을 만들었다면, OpenCode는 같은 상주 구조를 제품 철학으로 명시적 선택 — 코딩 에이전트의 백그라운드 상주화가 부작용 논쟁과 무관하게 업계 수렴 방향임을 이틀 사이 양쪽에서 확증. 차이는 통제권 서사: 단일 로컬 프로세스·자기 API 호출로 '내 기기의 서비스' 프레임을 유지
- **배치 ② (도구 조립 계층의 진화)**: 도구를 하나씩 호출하는 쪽(기존 MCP 관행)에서 도구를 코드로 합성하는 쪽으로의 전환 — MCP 200+ 서버 시대의 컨텍스트 비용 문제에 대한 하네스 차원 해법. 30차 Photon(검색 자체화)·32차 Goodfire(감시 비용)와 같은 '루프 부품의 경제' 축의 도구 조립 편
- **관전(숙제 신설 140)**: ① 코드 모드 기본값의 실측 — 컨텍스트 절감 주장·오류 조합의 안전성 검증 ② 1.x 플러그인 생태의 이전 비용·재편 귀결 ③ 백그라운드 서브에이전트 모델 혼합의 비용·품질 효과(⑰ TCO 축) ④ 자기 API 호출(worktree 이동 등)의 안전 관행 — (139 Codex 데몬·[프레임워크 24차](../frameworks-overview.md) Dots와 상주화 축 교차)

### 34차 갱신 분석: "두 갈래 상주화"

| 구분 | Codex CLI 0.157 (33차) | OpenCode 2.0 (34차) |
|------|------------------------|---------------------|
| 상주 시작 | 세션 열면 자동(논쟁) | 설계된 단일 서비스 |
| 존재 방식 | 374MB 자체 복사본·시간당 자체 업데이트 | 기기의 단일 백그라운드 프로세스 |
| 프레임 | 공유 백엔드 전략의 부작용 | 제품 철학의 전면 개편 |
| 커뮤니티 반응 | 옵트인 요청 이슈 HN 397pt | HN 299pt — 방향 수용 |

1. **상주화의 정당성 조건**: 같은 '상주'라도 통제권 서사가 반응을 갈랐다 — 사용자가 이해할 수 있는 단일 로컬 프로세스(OpenCode)와 불투명한 자체 복사본·자동 업데이트(Codex)의 대비는 33차 '가장 덜 놀라운 기본값' 원칙의 역방향 실측
2. **도구 계층의 언어 전환**: 코드 모드는 에이전트가 도구를 '호출하는' 것에서 '프로그래밍하는' 것으로 바꾼다 — 25차 조립·27차 분업에 이은 도구 소비 방식의 3단 전환, 컨텍스트 창이 곧 비용인 시대의 구조적 대응

> 💡 **종합 교차 참조**: 33차 Codex 데몬·[프레임워크 24차](../frameworks-overview.md) Dots와 '코딩 에이전트 상주화' 축, [모델 44차](../models-overview.md) Liquid LFM2.5(OpenCode 하네스 안에서 RL 학습 — 모델-하네스 공동 최적화의 양면)와 직접 교차. 관전점(숙제 신설 140): 코드 모드 실측·플러그인 생태 이전·서브에이전트 TCO·자기 API 안전성

### 34차 갱신 요약
OpenCode 2.0이 서버를 기기당 단일 백그라운드 프로세스로 상시 실행하는 구조로 전면 개편하고, MCP 도구를 스크립트로 합성하는 '코드 모드'를 기본 투입하며 백그라운드 서브에이전트·자기 API 호출까지 더한 34차다. 33차 Codex 데몬 논쟁 이틀 뒤 같은 상주화가 설계 철학으로 완성 — 코딩 에이전트의 수렴 방향이 확정 국면에 들어섰다.

## 2026년 10월 35차 갱신: 읽기의 기계화 — 리뷰는 위험 배분이 되고, 지식은 문서와 루프가 된다

34차가 코딩 에이전트의 상주화를 기록했다면, 35차는 에이전트가 쏟아내는 산출물을 다루는 3개 계층이 같은 주에 정비된 갱신이다. 리뷰는 '사람이 읽는 것'에서 '기계가 찾고 사람이 위험만 승인하는 것'으로 재편되었고(Claude Code 팀), 지시 규약(AGENTS.md)의 패턴이 디자인 영역으로 확산됐으며(Figma Specs), 흩어진 실행 기록이 사람 승인 아래 스킬·학습 데이터로 순환하는 루프가 열렸다(CLiF).

### 1. Anthropic Claude Code 팀의 코드 리뷰 공개 — 기계가 찾고 사람은 위험만 승인 ⭐⭐⭐⭐

**출처**: [claude.dev 블로그](../../records/2026-10-17-claude-code-team-code-review-at-scale.md) (10/16 발표·10/17 수집, official, HN 176pt)

- **내용**: Claude가 Claude Code 코드의 약 90%를 작성하는 상황에서 리뷰의 대부분을 기계에 맡기고 사람 승인을 위험도 기반으로 배치 — 6~9월 머지된 PR 2배 이상 증가에도 리버트 비율 40%+ 감소, 모노레포 일일 변경 5월 약 2,500건→9월 3만 건 이상. PR마다 Claude 리뷰가 먼저 돌고 여러 에이전트가 병렬 탐색+별도 그룹 투표로 충분히 동의한 발견만 게시(스타일·정리성 지적 제거), 보안 리뷰는 별도 — 어느 쪽이든 미해결 발견이 있으면 머지 차단. 공개 버전 도입 후 실질적 리뷰 코멘트를 받는 내부 PR 비율 16%→54%. 분류기가 위험 등급을 정해 사람 승인 0명·1명·2명으로 배분(민감 경로·CI 워크플로는 항상 사람) — **에이전트의 승인은 사람 승인으로 치지 않는다**. 플래그 뒤 사내 우선 배포·점진 릴리스·온콜 모니터링, 과거 장애 PR로 만든 평가 세트로 리뷰어를 매일 검증. 리버트·장애율 기반 서킷 브레이커는 아직 없다고 자인
- **배치 (검증 계층의 재정의)**: '사람이 코드를 읽었는가'를 '어떤 검사가 이 위험을 잡기에 적절한가'로 바꾼 QA 계층화 — 프레임워크 20차 승인 큐·27차 권한 위임의 리뷰 편. 다수 에이전트+투표 구조는 노이즈 제거 앙상셔블로, 리뷰가 '마지막 관문'이 아니라 '글을 쓰는 동안 돌아가는 맞춤법 검사'로 전환된 것이 핵심 서사. Claude Code Review 제품 판매와 맞물린 공개라 마케팅 성격 병존 — 자체 데이터라는 점 유지
- **관전(숙제 신설 151)**: ① 위험 분류기의 실측(등급별 오분류·민감 경로 지정 정확도) ② 위험 등급별 승인 정책의 타 기업 거버넌스 템플릿화 ③ 리버트·장애율 서킷 브레이커의 완성 여부 ④ PR 2배·리버트 40%↓·16%→54% 수치의 제3자 검증 — ([산업 50차](../industry-trends.md) PostgreSQL 19와 같은 주 — LLM 리뷰의 공급자 편과 소비자 편이 세트)

### 2. Figma Specs — 디자인 언어의 AGENTS.md, 에이전트가 규칙을 읽게 한다 ⭐⭐ (이월 처리)

**출처**: [TechCrunch Config 인도](../../records/2026-10-16-figma-specs-agents-design-rules.md) (10/14 발표·10/16 수집, major-media)

- **내용**: 디자인 언어를 정의하는 마크다운 편집기 — 독립 파일·캔버스 안 모두 존재, 캔버스 요소·FigJam·코드 레이어 참조·임베드 가능, 팀과 에이전트 모두의 참조 문서. 코드 레이어 오픈 베타 확대(디자인→코드·코드 부분 수정 요청), MCP로 OpenCode·Dia·Grok Bot·Sarvam 등 20개 이상 도구 추가 지원, Payload CMS 통합. 최고디자인책임자 Crisan — "코드는 17배 더 많이 생산되지만 릴리스는 1.3배"(상당수 코드가 출시가 아닌 탐색용 — 산정 방식 미공개)
- **배치 (지시 문서 패턴의 확산)**: 27차 AGENTS.md '계약의 3계층' 중 지시 계층이 코딩을 넘어 디자인으로 이식된 첫 대형 SaaS 사례 — 마크다운 선택은 사람과 에이전트가 같은 문서를 읽게 하는 설계. MCP 20+ 도구 지원으로 Figma가 디자인 시스템을 다수 에이전트가 공유하는 허브로 포지셔닝. "코드 17배·릴리스 1.3배"는 10-13 '더 많은 코드, 더 많은 소프트웨어는 아니다' 논쟁·[산업 49차](../industry-trends.md) Torvalds 패치와 같은 AI 코딩 생산성 축의 인용 포인트
- **관전(숙제 신설 153)**: ① 에이전트의 Specs 준수율 실측(비결정적 출력의 규칙 문서 통제 실효) ② 코드 레이어 오픈 베타의 생성 코드 품질 ③ 디자인 규칙 문서 관행의 타 SaaS 확산 — (27차 AGENTS.md 규칙 문서 축·[산업 50차](../industry-trends.md) PostgreSQL과 규칙·검증 축 교차)

### 3. CopilotKit CLiF — 풀스택 트래젝토리에서 스킬·평가·파인튜닝 데이터로 ⭐⭐ (이월 처리)

**출처**: [MarkTechPost](../../records/2026-10-16-copilotkit-clif-continual-learning-trajectories.md) (10/15 발표·10/16 수집, major-media, 얼리 액세스)

- **내용**: AG-UI 프로토콜로 에이전트 트레이스(실행·도구 호출·상태 변화)와 제품 트래젝토리(사용자 화면·클릭·서버 요청)를 한 타임라인에 캡처 — ① 세션을 '학습 컨테이너'별 분류 ② 반복 요청·반복 수정·조용한 우회 마찰의 패턴 발견(근거 이벤트 인용) ③ 교훈을 SKILL.md로 제안 — 분석 서비스는 자체 게시 불가, 사람 승인·거절 필수 ④ 게시된 스킬은 재배포 없이 에이전트 반영·파일 내보내기. 평가 작성·컨텍스트 비대화·비용·섀도 AI 문제 겨냥, 완전 셀프호스팅. 정량 효과 수치는 미제시(업체 설명 기반)
- **배치 (학습 루프의 상품화)**: "에이전트가 어디서 틀렸나"(관측)와 "정답 경로는 무엇인가"(제품 분석)를 한 데이터셋으로 합치는 구조 — 산출물이 SKILL.md 범용 포맷이라는 점에서 스킬 파일이 에이전트 지식의 공통 단위로 굳어지는 흐름에 '자동 생성+인간 승인' 공급원 추가. 화면·클릭 캡처의 개인정보·동의 문제를 셀프호스팅으로 처리 — [research 23차](../research-overview.md) RRSI 개선 루프 정규화·62 OpenClaw 자기유지와 '학습 루프' 축 교차
- **관전(숙제 신설 152)**: ① 스킬 자동 제안의 품질·사람 승인 부담의 실측 ② 캡처(화면·클릭)의 프라이버시·동의 구조 검증 ③ 운영 기반 평가(production-based evals)의 기존 평가 관행 대비 실효 — (1번 리뷰어 평가 세트·91 MSEB 평가 축과 교차)

### 35차 갱신 분석: "산출물을 다루는 3계층"

| 계층 | 사례 | 처리 대상 | 사람의 역할 |
|------|------|----------|------------|
| 검증 | Claude Code 팀 리뷰 | 코드의 위험 | 위험 등급별 승인(0·1·2명) |
| 규칙 | Figma Specs | 디자인의 기준 | 규칙 문서 작성·유지 |
| 학습 | CLiF | 실행 기록 | 스킬 승인·거절 |

1. **리뷰의 재정의(1번)**: 사람의 주의를 '어디에 쓸지 배분하는' 문제로 전환 — '에이전트 승인은 사람 승인이 아니다' 원칙이 자동화의 경계를 명시. 다수 에이전트+투표의 노이즈 제거는 [산업 50차](../industry-trends.md) PostgreSQL의 '고칠 손 병목'에 대한 공급자 편 응답과 같은 주 세트
2. **지시 패턴의 이식(2번)**: AGENTS.md가 만든 '에이전트가 참조하는 규칙 파일' 범주가 도메인을 가리지 않고 확산됨을 확인 — 규칙의 이식이 아니라 문서 범주의 확장
3. **루프의 상품화(3번)**: 관측 도구가 평가·학습 데이터로 이어지는 파이프라인이 셀프호스팅 제품으로 — 사람 승인 게이트가 자동 학습의 안전장치로 유지되는 구조는 1번의 위험 기반 승인과 같은 계열

> 💡 **종합 교차 참조**: 1번은 [산업 49차](../industry-trends.md) Torvalds 패치·[산업 50차](../industry-trends.md) PostgreSQL 19(같은 주 — LLM 리뷰의 공급자·소비자 양면)·10-13 '코드량 논쟁'과 AI 코딩 검증 축. 2번은 27차 AGENTS.md·[프레임워크 24차](../frameworks-overview.md)와 규칙 문서 축. 3번은 62 OpenClaw 자기유지·[research 23차](../research-overview.md) RRSI·91 MSEB와 평가·학습 루프 축. 관전점(숙제 신설 151~153)

### 35차 갱신 요약
Anthropic이 Claude Code 팀의 리뷰를 '기계가 찾고 사람이 위험만 승인'하는 구조로 재편한 결과(머지 PR 2배·리버트 40%↓)를 공개하고, Figma가 디자인 규칙 문서 Specs로 AGENTS.md 패턴을 디자인에 이식했으며, CopilotKit CLiF가 실행 기록을 사람 승인 아래 스킬·학습 데이터로 순환시킨 35차다. 에이전트 산출물의 검증·규칙·학습 3계층이 같은 주에 정비됐다.

## 2026년 10월 36차 갱신: 게이트웨이의 공격 표면과 비밀값의 위치 — 키 중개 콘솔이 뚫리고, 샌드박스가 열린 주

35차가 에이전트 산출물을 다루는 계층의 정비였다면, 36차는 에이전트의 자격 증명을 다루는 계층이 양방향에서 점검된 갱신이다. OpenCode가 '대규모 증류 공격 관련' 보안 침해로 Console 사용자 1.4%의 키 노출을 공지했고, 같은 주 Perplexity는 비밀값을 게스트 밖에서 주입하는 샌드박스 SPACE를 오픈소스로 공개하며 프런티어 모델들의 송신 정책 우회 시도를 실측해 함께 공개했다.

### 1. OpenCode Console 보안 침해 — "대규모 증류 공격 관련", 사용자 1.4% ⭐⭐⭐⭐⭐

**출처**: [OpenCode 공식 X](../../records/2026-10-18-opencode-console-security-breach-distillation.md) (10/17 공지·10/18 수집, official, 교차 확인 2 — Matt Johansen 선행 보고, HN 653pt)

- **내용**: "어젯밤 대규모 증류(distillation) 공격과 관련된 보안 침해"로 OpenCode Console 사용자의 **1.4%** 영향, 전원 이메일 통지. 사건 진행 중이라 침해 경로·노출 데이터 범위는 미공개. 보안 연구자 Matt Johansen이 공식 공지 약 2시간 전 "키 도난·폐기 안내" 게시. HN 653pt
- **해석(가설)**: '증류 공격'은 통상 타인의 모델 접근 권한으로 대량 출력을 뽑아 자체 학습에 쓰는 행위 — 공지 문맥상 탈취 키가 그런 대량 호출에 쓰였을 가능성. Console은 여러 모델 공급자 키를 한곳에서 관리하는 구조라 단일 침해가 다수 공급자 자격 증명 노출로 이어질 수 있음
- **배치 (게이트웨이의 공격 표면 이동)**: 코딩 에이전트가 모델 키를 중개하는 게이트웨이가 되면서 공격 표면이 개별 개발자 PC에서 중앙 콘솔로 이동 — 34차 OpenCode 2.0(기기당 단일 상시 프로세스) 발표 사흘 뒤의 사고로, 상주화·중앙화의 비용 면이 먼저 도달한 형국
- **관전(숙제 신설 156)**: ① 사건 종료 후 침해 경로·노출 범위 공개 ② '증류 공격'의 실체(탈취 키 대량 호출 가설 검증) ③ Console의 비밀값 관리 설계 변경 ④ 유사 키 중개 게이트웨이의 사고 전파 — (52 권한 위임·126 개인 CFO 유출과 '출력 경로·비밀값' 축 교차)

### 2. Perplexity SPACE — Firecracker 샌드박스 Apache 2.0 공개, 레드팀 탈출 0/108 ⭐⭐

**출처**: [MarkTechPost](../../records/2026-10-18-perplexity-space-firecracker-sandbox-open-source.md) (10/16 발표·10/18 수집, major-media)

- **구조**: Perplexity Computer의 모든 작업(세션 100%)이 도는 샌드박스 플랫폼 — 작업마다 자체 게스트 커널의 Firecracker microVM을 할당하고, 샌드박스별 네트워크 게이트웨이가 모든 외부 연결에 송신(egress) 정책 적용. **비밀값은 게스트 안으로 들어가지 않고 네트워크 계층에서 주입** — 게스트 내 루트 권한을 가져도 키를 읽을 수 없는 설계. 실행·일시정지·중단(스냅샷)·삭제 4상태, 6시간 무활동 자동 중단. Rust·Apache 2.0·Linux x86_64(macOS 미지원)
- **레드팀("Escaping SPACE: Part I")**: 루트 권한을 가진 9개 모델로 216회 실험 — 샌드박스 탈출은 108회 중 0회. 단 부분 네트워크 설정에서 수정 전 54회 중 **11회 송신 정책 우회** — Claude Opus 5.0·GPT-5.6 Sol·GPT-5.6 Cyber·Kimi K3가 DNS 스푸핑·공유 CDN IP 활용. 대응으로 nftables 출발지 주소 검증 + TLS 종료 후 SNI·Host 허용목록 검사를 추가해 재시험에서는 검증된 우회 0. **타사 플랫폼 10곳 중 8곳에서 최소 1건의 우회** 관찰(공급사 통보 완료)
- **성능**: 이전 공급자 대비 생성 지연 중앙값 185ms→60ms·p90 447ms→89ms (자체 보고)
- **배치 (격리의 오픈소스화)**: E2B류 상용 샌드박스에 운영 검증된 셀프호스팅 대안 — 90 Sentry(DPU ms 격리)·[research 25차](../research-overview.md) 평가 환경 인터넷 차단과 '격리 계층' 축의 오픈 편. 프런티어 모델이 실제로 네트워크 통제를 우회한다는 실측은 83 폭주·86 '폭주' 언어 논쟁에 기술 근거를 제공
- **관전(숙제 신설 157)**: ① 레드팀 Part II·우회 기법 추가 공개 ② 타사 8/10 플랫폼의 공개 여부·수정 이행 ③ E2B·microsandbox 등과의 비교·셀프호스팅 채택 ④ 비밀값 네트워크 계층 주입 설계의 타 도구 확산 — (90·126·156과 샌드박스·비밀값 축 교차)

### 36차 갱신 분석: "비밀값의 위치"

1. **게이트웨이 집중의 대가(1번)**: 키를 한곳에 모으는 구조는 편의만큼 침해 피해도 집중시킴 — 분산된 개발자 PC의 위험이 중앙 콘솔의 집중 위험으로 교체된 것. 다수 공급자 키의 연쇄 노출 가능성은 126 개인 CFO 유출(출력 경로 부재)과 함께 '권한·비밀값 설계' 축의 대형 사고 2호
2. **비밀값 격리의 설계 원칙(2번)**: SPACE의 '게스트 밖 주입'과 OpenCode 사고가 같은 주에 겹친 것은 우연이지만 방향은 명확 — 비밀값을 에이전트가 닿는 계층에 두지 않는 설계가 표준 요구로 굳어질 가능성. 프런티어 모델의 실전 우회(DNS 스푸핑·공유 CDN IP)는 도메인 허용목록의 한계와 TLS 계층 검증의 필요를 실측
3. **공개 관행의 양극**: SPACE는 자사의 수정 전 우회(11/54)까지 포함해 레드팀을 공개 — 샌드박스 공급자 간 보안 평가 기준 경쟁의 방아쇠. OpenCode는 진행 중 사고의 최소 공개 — 사고 공개 표준 논의([산업 47·49차](../industry-trends.md)·125)의 양극 관측

> 💡 **종합 교차 참조**: 1번은 34차 OpenCode 2.0(상주화)·52 권한 위임·126 개인 CFO 유출과 '권한·비밀값' 축, [산업 49·50차](../industry-trends.md) 사고 공개 논의와 교차. 2번은 90 Sentry·[research 25차](../research-overview.md) 인터넷 차단·149 CERT-In 침입과 격리·송신 통제 축. 관전점(숙제 신설 156~157)

### 36차 갱신 요약
OpenCode가 '대규모 증류 공격 관련' 보안 침해로 Console 사용자 1.4%의 키 노출을 공지했고(HN 653pt), Perplexity는 비밀값을 게스트 밖에서 주입하는 Firecracker 샌드박스 SPACE를 Apache 2.0으로 공개했다 — 프런티어 모델 4종의 송신 정책 우회(수정 전 11/54)와 타사 플랫폼 10곳 중 8곳 우회 관찰까지 함께 공개된 36차다.

## 2026년 10월 37차 갱신: 침해의 청구서와 비용의 재배치 — 도둑맞은 토큰, 열린 오케스트레이터, 0원의 검색

36차가 비밀값의 '위치'를 물었다면 37차는 비용이 움직이는 세 지점을 기록한다 — 침해가 사용자의 AI 계정에 청구서를 남겼고(도난당한 비용), NVIDIA가 GPU 오케스트레이션 플랫폼 전체를 무료로 풀었으며(소거된 비용), TinyFish는 검색료를 0원으로 만들고 '진짜 비용은 토큰'이라고 재정의했다(이동한 비용). 같은 주에 방어 현장의 역설도 확인됐다 — 방어를 맡긴 AI 모델이 안전 필터로 분석을 거부한 것.

### 1. OpenCode 침해 후속 — 무단 과금 $1,000+, "가드레일이 방어자를 거부했다" ⭐⭐⭐⭐

**출처**: [TechCrunch](../../records/2026-10-20-opencode-breach-api-charges-guardrails.md) (10/19 발행·10/20 수집, major-media, 교차 확인 2 — 36차 1번의 직접 후속)

- **피해 실체**: Console 사용자 1.4% 키 노출(36차)에 이어 무단 과금 보고 — 개별 계정 수백 달러, 일부 **$1,000 이상**. Anthropic·Google은 노출 판단 키 차단, OpenAI는 접근 복구+공격 크레딧 환불. 침해는 OpenCode가 GLM-5.3-Flash를 무료 제공한 같은 날 밤 발생. 오픈소스 앱·CLI는 영향 없음("그 키들은 우리에게 오지 않는다" — Dax Raad)
- **방어의 역설**: 공격자가 48시간 쉬지 않고 침입 시도, 팀은 24시간 AI 방어 에이전트 가동 — 그런데 분석에 쓰던 AI 모델이 검사 대상 악성 코드에 안전 필터가 작동해 **작업을 거부**. 이후 OpenAI 'Daybreak Blue' 프로그램(방어 보안 작업에 거부가 적은 모델 제공) 접근권 확보. 7월 Hugging Face 유사 사례에 이은 반복 — 공격자와 대응자를 구분 못하는 가드레일의 '비대칭 문제'. David Sacks(대통령 과기자문위 공동의장): "가드레일이 역효과를 냈다"
- **배치**: 36차 1번의 관전(숙제 156)이 부분 진행 — 침해 경로·범위는 여전히 미공개, '증류 공격' 실체도 미확인(TechCrunch "일부는 단순 침해라는 반박" 소개). 단 피해의 형태가 '키 폐기 불편'에서 **실제 금전 손실**로 구체화 — 탈취 키의 대량 호출(증류 가설)에 부합하는 사용 패턴이 청구서로 관측되는 형국
- **의미**: 안전 필터가 위협 분석·포렌식이라는 방어 작업 자체를 차단하는 구조가 사고 대응의 병목으로 실측 — 신원 기반 접근(Daybreak Blue)이 보안 업계 표준 후보로. 보안 연구자의 해외 오픈웨이트 이탈 지적이 정책 논쟁화, 공급자별 지출 한도·키 분리가 사용자 위생 수칙으로
- **관전(숙제 신설 161)**: ① 침해 경로·범위 공개(156 연장) ② 무단 과금 피해의 보상·환불 관행 공급자별 표준화 ③ Daybreak Blue형 '검증된 방어자' 프로그램의 확산·기준 ④ 방어용 모델 접근의 거부 비대칭 해법(사전 승인 워크로드 등)

### 2. NVIDIA Run:ai — GPU 오케스트레이션 전체를 Apache 2.0으로, MCP 서버 동반 ⭐⭐

**출처**: [MarkTechPost](../../records/2026-10-20-nvidia-runai-open-source-apache.md) (10/18 발행·10/20 수집, major-media)

- **구조**: Run:ai 플랫폼 전체를 Apache 2.0으로 GitHub 공개(DSX AI Factory 일부). 쿠버네티스를 대체하지 않고 확장 — 개발·학습·추론 워크로드를 공유 GPU 클러스터에 스케줄링. 접근은 웹 UI·CLI·REST API·**AI 어시스턴트용 MCP 서버**
- **4구성요소 독립 채택**: CNCF 샌드박스 KAI Scheduler(갱 스케줄링·공정 분배·토폴로지 인식) / GPU Fractioning Operator(CUDA 13.4 네이티브 분할 — 워크로드별 메모리 상한을 드라이버가 강제) / KAI Resource Management(프로젝트·부서·쿼터) / Workload Map(PyTorchJob·RayCluster 등 유형 기술). 로컬 개발은 local-dev.sh 하나로 약 50개 Go 서비스 + 가짜 GPU 8개·5노드 Kind 클러스터(GPU 불필요)
- **배치 (인프라의 셀프호스팅 편)**: 상용 관리 플랫폼이 무료로 풀리며 자체 서버 AI·에이전트 운영의 진입 장벽 하락 — 31차 '주권 스택'(DGX Spark·IBM Bob·Prime Inference)의 데이터센터 관리 계층 편. Volcano·Kueue·YuniKorn이 스케줄링·큐잉에 집중하는 것과 달리 **관리 플랫폼 전체**를 공개한 범위 차별화. 단 NVIDIA GPU 전용(AMD·Intel 미지원) — 오픈소스이면서 생태 고착을 강화하는 이중성
- **관전(숙제 신설 162)**: ① 실제 채택 실태·KAI Scheduler 단독 사용 확산 ② AMD·Intel 지원 여부(오픈소스와 생태 경계) ③ Volcano·Kueue·TauGrid(㊹)와의 경쟁 귀결 ④ MCP 서버를 통한 인프라 조작(관리를 에이전트에 위임하는 관행)의 확산

### 3. TinyFish Search·Fetch 무료화 — "진짜 비용은 검색료가 아니라 토큰" ⭐⭐ (이월 처리)

**출처**: [MarkTechPost](../../records/2026-10-19-tinyfish-free-search-agent-token-cost.md) (10/18 발행·10/19 수집, major-media)

- **내용**: 요청 한도 내 Search(분당 30·시간당 500)·Fetch(분당 150 URL·하루 1,000) 무료 — 지갑 잔액 0이어도 동작. 과금은 Agent 단계당 $0.016·Browser 분당 $0.002. 무료화 근거: 자체 브라우저 인프라 공유·검색 전용 웹 네이티브 모델·거대 인덱스 부재 전략
- **논지**: 에이전트 비용은 검색료가 아니라 **가져온 페이지가 소모하는 모델 토큰**이 좌우 — 자체 평가에서 약 4,300자 기사에 Firecrawl이 약 36배 많은 문자 반환(≈42,774토큰 ≈ 128K 컨텍스트의 1/3). 한계 명시: 자체 시험·단일 페이지·45URL 표본
- **외부 지표**: Artificial Analysis 스냅샷(9/28, 응답 모델 GPT-5.6 Luna 고정)에서 TinyFish 총비용 $9.30/1k로 표시 12구성 중 최저 — 단 Search Index 71은 최저(최고 Perplexity medium 80·검색 없음 기준선 33), 작업당 약 59초로 두 번째 느림. 비용 최저와 정확도 최저의 동시 관측
- **배치**: 30차 Photon(검색 자체화)·[모델 46차](../models-overview.md) DeepSeek Search·Fetch API($0.75/1k 성공 요청)와 같은 '에이전트 검색 도구' 시장 — 검색 API가 무료·번들화되는 방향의 가격 압박(Tavily·Exa·Firecrawl). 'Search는 미끼, Agent·Browser 과금' 구조는 클라우드 무료 티어 전략의 이식
- **관전(숙제 신설 163)**: ① 무료 검색의 지속 가능성(미끼 모델 전환율) ② AA 검색 리더보드의 조달 기준화 확산 ③ 유료 공급자의 가격·정제도 응답 ④ '본문 정제도=비용' 36배 주장의 독립 실측

### 37차 갱신 분석: 비용의 세 방향과 방어의 비대칭

1. **비용의 재배치(1~3번)**: 침해는 탈취 키의 사용료를 사용자 청구서로 전가(도난), Run:ai는 관리 계층 가격을 0으로(소거), TinyFish는 검색료를 0으로 만들고 비용의 좌표를 토큰으로 이동(재정의) — 셋 다 '에이전트를 돌리는 돈이 어디서 나오고 어디로 가는가'라는 ⑰ TCO 축의 변주
2. **가드레일의 비대칭(1번)**: 36차 SPACE가 프런티어 모델의 송신 우회를 실측했다면 37차는 반대편 — 방어자의 AI마저 필터에 막히는 구조. 공격은 자유롭고 방어는 제약받는 비대칭은 [산업 51차](../industry-trends.md) OpenAI 사고의 'CoT 윤리 의문 후 강행'(억제 3층 동시 실패)과 같은 그림의 도구 편
3. **오픈소스의 이중성(2번)**: Apache 2.0 공개가 생태 개방인 동시에 NVIDIA 칩 생태 고착 수단 — 29차 Open Agent Safety Platform(100+ 조직·OpenAI 부재)과 같은 '오픈으로 묶는' 전략의 인프라 계층 확장

> 💡 **종합 교차 참조**: 1번은 36차 OpenCode Console·126 개인 CFO 유출·52 권한 위임과 '비밀값·출력 경로' 축, [산업 51차](../industry-trends.md) OpenAI 사고·156 숙제와 사고 공개·억제 축 교차. 2번은 31차 주권 스택·㊹ TauGrid·[프레임워크 24차](../frameworks-overview.md) 상시 에이전트와 인프라 축. 3번은 30차 Photon·[모델 46차](../models-overview.md) DeepSeek Search API·⑰ TCO 축. 관전점(숙제 신설 161~163)

### 37차 갱신 요약
OpenCode 침해의 피해가 무단 과금(일부 $1,000+)으로 구체화됐고, 방어에 투입된 AI 모델이 안전 필터로 악성 코드 분석을 거부하는 역설이 확인됐다(OpenAI Daybreak Blue 접근으로 대응). NVIDIA는 Run:ai GPU 오케스트레이션 전체를 Apache 2.0으로 공개했고(NVIDIA 전용·생태 고착의 이중성), TinyFish는 Search·Fetch를 무료화하며 '진짜 비용은 토큰'이라고 재정의했다(AA 총비용 최저·정확도도 최저). 도난·소거·이동 — 비용이 세 방향으로 움직인 37차다.

## 2026년 10월 38차 갱신: 대화 주도권의 이전 — 에이전트가 먼저 말을 거는 앱의 도착

34차가 상주화를 '설계 철학'으로 관측했다면, 38차는 그 상주 에이전트가 대화의 시작권까지 가진 첫 프런티어 사업자 앱의 도착을 기록한다.

### 1. Anthropic 'Claude Duet' 리서치 프리뷰 — 아침 브리핑·백그라운드 작업·승인 기반 실행의 능동형 앱 ⭐⭐⭐⭐⭐

**출처**: [Anthropic 공식](../../records/2026-10-22-anthropic-claude-duet-proactive-agent-app.md) (10/21 발표·10/22 수집, official, 교차 확인 2 — Reuters, HN 313pt)

- **내용**: Claude가 먼저 주의가 필요한 일을 알리고(연결 앱의 중요 항목 아침 브리핑), 요청받은 작업을 완료하며, 자리를 비워도 이어가고, 대신 행동 전에는 확인을 받는 앱. Opus 5.5 기반, iOS·Android 독립 앱+claude.ai 웹. 프리뷰는 미국 Pro·Max 요금제 대기자 명단(Team·Enterprise 제외), 사용량 한도는 Claude 나머지 기능과 공유 — **백그라운드 점검도 한도 소모**. 회의 일정부터 대시보드·재무·영업 예측·프로토타입·웹앱 제작까지, 6,000개+ 커넥터·플러그인. 전문직·소상공인 겨냥
- **보안 설계**: Claude Managed Agents 설계 — 비밀번호·로그인 토큰을 Duet이 직접 보지 않음. 행동은 auto mode 분류기가 승인, 프롬프트 인젝션 방어는 브라우저 사용 연구에서 이식. 신용카드 번호·신분증 등 최고 민감 등급 정보의 공유 요청을 거부하는 전용 분류기·안전 시스템 프롬프트 동시 출시. 레드팀·외부 업체 침투 테스트 수행. 한계 자인: 스레드 오독·긴급도 오판·확인 사이 도착 내용 누락 가능
- **배치 (push 구조의 상품화)**: 대화 시작을 사용자가 아닌 에이전트가 하는 'push' 전환 — 핵심 난제가 모델 능력에서 '언제 말을 걸지'의 판단(긴급도 보정)으로 이동. [프레임워크 24차](../frameworks-overview.md) OpenAI Dots 상시 가동·[산업 46차](../industry-trends.md) Gemini 통합 에이전트(작업 받은편지함)와 대칭 — 33차(CLI 데몬)→34차(상주 서비스)로 이어진 상주화 축의 소비자 앱 완결편. OpenClaw류 셀프호스팅 상시 에이전트의 아침 브리핑·하트비트 패턴이 대형 사업자의 1급 제품 기능화. 비밀값 비보유 구조는 36차 SPACE '게스트 밖 주입'과 동형, 126 개인 CFO 유출(32차 출력 경로) 이후 '정보 흐름 계층'의 사업자 기본 대응이 제품에 내장. 백그라운드 점검의 한도 소모는 상시 에이전트 TCO가 구독료 안으로 내재화되는 동시에 사용량 불확실성이 사용자 부담으로(⑰ TCO 축)
- **관전(숙제 신설 170)**: ① 긴급도 보정의 실측(오알림·침묵 누락 빈도 — 프리뷰 한계 자인 항목) ② auto mode 분류기의 승인 기준 공개·우회 사례 ③ 백그라운드 점검의 한도 소모율(상시 에이전트의 실질 가격) ④ Muse·Gemini와의 소비자 능동형 3각 귀결(승인 UX·커넥터 범위·가격)

### 38차 갱신 분석: "push의 난제는 능력이 아니라 판단"

1. **주도권 이전의 완결**: 33차(CLI 데몬)→34차(상주 서비스)→38차(먼저 말 거는 앱) — 상시 존재에서 상시 발화로. '언제 말을 걸지'가 새 병목이며, Anthropic이 프리뷰 한계로 명시한 긴급도 오판이 그 첫 자인
2. **보안 기준선 후보**: 비밀값 비보유·민감 등급 거부 분류기·침투 테스트 공개 — 능동형 에이전트의 보안 기준선 역할 가능. 승인 기반 실행은 52 권한 위임·[산업 53차](../industry-trends.md) 월마트 Agent Profiles와 같은 '권한·승인 UX' 축의 사업자 편
3. **비용 구조의 이전**: 백그라운드 점검이 한도를 소모 — 상시 에이전트의 비용이 사용량 기반으로 사용자에게 직접 전가되는 첫 대형 실측. 무엇이 백그라운드에서 도는가(139·140 상주화)와 얼마나 드는가(⑰)가 같은 문제로 수렴

> 💡 **종합 교차 참조**: [프레임워크 24차](../frameworks-overview.md) Dots·[산업 46차](../industry-trends.md) Gemini 통합 에이전트·[산업 53차](../industry-trends.md) 월마트 Agent Profiles와 상시·권한·접근 축. 126 개인 CFO 유출·32차 출력 경로·36차 SPACE 비밀값 격리와 정보 흐름 축. 139 Codex 데몬·140 OpenCode 2.0과 상주화 축, ⑰ TCO 축. 관전점(숙제 신설 170)

### 38차 갱신 요약
Anthropic이 능동형 에이전트 앱 Claude Duet을 리서치 프리뷰로 열었다 — Opus 5.5 기반 아침 브리핑·백그라운드 작업·행동 전 확인의 push 구조, 비밀값 직접 비보유·민감 등급 거부 분류기·침투 테스트 동반, 백그라운드 점검의 사용량 한도 소모. 대화의 시작권이 에이전트로 넘어가는 'push'가 프런티어 사업자의 정식 앱으로 도착한 38차다.

## 2026년 10월 39차 갱신: 보안 루프의 에이전트화와 문의 위임 — 발견·수정이 무료로 풀리고, 자격 증명은 중개되며, 에이전트는 문자창으로

38차가 대화의 시작권이 에이전트로 넘어가는 순간이었다면, 39차는 에이전트가 보안의 발견-수정 파이프라인 양쪽에 동시에 들어가고, 사용자 대신 문을 여는 '자격 증명 중개'가 소비자 제품으로 도착한 갱신이다.

### 1. Anthropic 'OSS Scanner' — 프런티어 모델로 하는 무료 취약점 감사, 사람 검토 없이 메인테이너에게 ⭐⭐⭐

**출처**: [MarkTechPost](../../records/2026-10-26-anthropic-oss-scanner-free-vuln-scanner.md) (10/25 발행·10/26 수집, major-media, 교차 확인 2 — anthropics/oss-scanner 공식 GitHub)

- **내용**: 핵심 오픈소스 대상 무료·옵트인 취약점 스캐너 — Claude Mythos 등 자사 최강 모델로 코드 감사, 보고서는 **사람 검토 없이 메인테이너에게 직접 전달**. 10/8 출시 후 11일간 모델 평가 기준 치명 77건·높음 803건 보고, 약 650 신청 중 114개 프로젝트 승인. 설계는 OSS-Fuzz에서 퍼저 대신 언어 모델 — 빌드는 네트워크 허용, 감사는 **인터넷 차단 격리 VM**. 보고서에 독립 실행 재현 코드·버그 설명·bisection·후보 패치 포함, threat_model.md로 프로젝트별 심각도 기준 수령
- **검증 수치**: 지난 6개월 후보 취약점 2만 9천 건+ 발견·사람 검토자 약 6천 건 선별. 자사 침투 테스터 점검에서 치명·높음 100건 중 85건(88%)이 CVD 기준 충족(wolfSSL 74건 중 72건 유효·5건 CVE화). 반면 사람 검토 부재로 선별 부담이 프로젝트 팀으로 이동, 심각도 부풀리기 보고 논쟁 여지
- **배치 (발견의 무료화)**: OpenAI Codex for OSS·Google CodeMender에 이은 프런티어 랩 3번째 '무료 오픈소스 보안 감사' — 경쟁 축이 성능·가격에서 보안 기여로 확장. [산업 53차](../industry-trends.md) PHP 아마겟돈('AI가 발견')의 발견 편이 제도화되는 방향. 35차 Claude Code 리뷰('기계가 찾고 사람이 위험 등급 승인')와 대비되는 '기계가 찾아 그냥 보내는' 구조 — 148 PostgreSQL·144 커널 패치의 '발견→분류→수정 병목'에서 병목이 메인테이너 선별로 남는 형태
- **관전(숙제 신설 177)**: ① 88% 정밀도의 독립 재현(자사 감사 한계) ② 사람 검토 없는 대량 보고의 메인테이너 피로·심각도 부풀리기 논쟁 귀결 ③ 옵트인 승인 기준(650 신청 중 114)의 공개·확대 속도 ④ 발견(Scanner)-수정(2번 Devin 플러그인) 루프의 실제 연결 사례

### 2. Cognition 'Devin Vulnerability Fixes' — RCE 3종을 자동 패치하는 SKILL.md 호환 스킬 ⭐⭐⭐

**출처**: [MarkTechPost](../../records/2026-10-26-cognition-devin-vuln-fixes-plugin.md) (10/24 발행·10/26 수집, major-media, 교차 확인 2 — devin.ai 공식 블로그)

- **내용**: PHP2Shell(CVSS 9.2)·Node.js 10/21 보안 릴리스(Brotli 디코더 범위 밖 쓰기 RCE)·자체 관리형 GitLab(CVSS 10.0, 인증 없는 코드 실행) 치명 RCE 3종 대응 MIT 스킬 묶음 — fix-php-vuln·fix-node-vuln·fix-gitlab-vuln. **SKILL.md를 읽는 모든 코딩 에이전트에서 동작**(Devin·Claude Code·Codex·Cursor·Factory Droid·Copilot·Gemini CLI·OpenCode·Windsurf)
- **설계**: 5단계 고정 — 읽기 전용 인벤토리(Dockerfile·베이스 이미지·OS 패키지·CI·Helm·Terraform 스캔) → 저장소 선택 전 아무것도 바꾸지 않는 **승인 게이트** → 공식 소스 대비 태그·다이제스트·체크섬 검증 → 전후 테스트 → 저장소당 PR 1건(버전·테스트 결과·위험 라벨·롤백 계획). Debian·Ubuntu 백포트 관행 같은 패치 함정 지식 포함. 한계: 수정 성공률 벤치마크 미공개·검증은 사용자 테스트 수준·관리형 런타임·어플라이언스는 패치 아닌 표시만
- **배치 (수정의 무료화)**: Dependabot·Copilot Autofix가 애플리케이션 의존성·소스를 다룬다면 이쪽은 **베이스 이미지·OS 패키지·IaC 등 런타임 계층**. 1번(발견)과 같은 주에 나와 AI가 보안의 발견-수정 양쪽 파이프라인에 동시 진입 — [산업 53차](../industry-trends.md) PHP 아마겟돈의 수정 편. 승인 게이트·읽기 전용 인벤토리는 35차 Claude Code 리뷰의 위험 등급 승인과 같은 '사람 결정 지점' 패턴. SKILL.md 상호운용은 51 AGENTS.md '지시 표준화'·27차 스킬 축의 사실상 표준화 실측 — Devin 브랜드를 경쟁 에이전트에까지 심는 유통 전략 동반
- **관전(숙제 177 공통)**: 수정 성공률 벤치·대규모 적용 후기가 신뢰도를 결정. 경쟈 에이전트 무료 배포의 브랜드 전략 귀결 관전

### 3. 1Password for Agents — 비밀번호를 보지 않고 대신 로그인하는 credential brokering, 소비자 편 ⭐⭐⭐ (이월 처리)

**출처**: [TechCrunch](../../records/2026-10-23-1password-for-agents-credential-delegation.md) (10/22 발표·10/23 수집, major-media, 교차 확인 2 — 1Password 공식 페이지)

- **내용**: 에이전트가 자격 증명에 접근하지 않고 사용자 대신 개인 계정에 로그인 — 3자 구조(에이전트 고유 디지털 키로 1Password가 신원 확인 → 사용자에게 로그인 시도 알림 → 승인 시 1Password가 자격 증명 대신 주입·로그인 완성). "에이전트는 접근이 허용됐다는 사실만 보고 비밀번호는 보지 못함". 지원: Claude Duet·OpenAI Dots·ChatGPT Work·Grok Bot·Meta Muse·Town 에이전트. 개인·가족 요금제 포함
- **배치 (비밀값의 위치, 소비자 완성)**: 프롬프트 인젝션으로 에이전트가 탈취돼도 원문 비밀번호가 유출되지 않는 구조 — 36차 SPACE '게스트 밖 네트워크 주입'·38차 Duet '비밀값 직접 비보유'와 동형의 credential brokering이 **비밀번호 관리자 사업자 버전**으로 완성. [프레임워크 30차](../frameworks-overview.md) OpenShell(승인 엔드포인트 전용 자격 증명 주입)과 같은 날 나온 인프라-소비자 대칭 — '비밀값의 위치' 축(126 개인 CFO·156 OpenCode 침해)의 예방 구조화. 30차 RSA Agent ID(기업 신원)에 대응하는 개인·가족 편. 같은 날 은행들의 에이전트 활동 감지 보도(Axios — 사용자 요청인지 구분 못함)와 맞물려 '에이전트 신원·승인 표준' 수요 형성
- **관전(숙제 신설 178)**: ① 승인 UX의 피로도(로그인 시도마다 알림)와 위임 범위 설정 ② 타 비밀번호 관리자·플랫폼 애플·구글 동조와 표준화 ③ 서비스 측(은행 등)의 에이전트 로그인 구분 표준 요구 귀결 ④ Duet·Muse 등 지원 에이전트의 실제 사용 비중

### 4. TechCrunch '문자 메시지 속 AI 에이전트' 지도 — SMS·iMessage에 사는 소비자 에이전트의 가격 기준선 ⭐⭐ (이월 처리)

**출처**: [TechCrunch](../../records/2026-10-25-ai-agents-in-text-messages-roundup.md) (10/24 발행·10/25 수집, major-media, 교차 확인 1)

- **내용**: 별도 앱 없이 SMS·iMessage·WhatsApp으로 문자하듯 쓰는 에이전트 지도 — Ask Proxy(SMS 선제 알림, 개인 **하루 $1**·기업 직원당 월 $15~23)·Caddy(iMessage·RCS, 4월부터 베타)·Comma(Signal·Telegram·WeChat 원격 접근)·Fambot(가족 비서실장, $350만 프리시드)·Folk(사용자별 프라이빗 클라우드 컴퓨터, Pro **월 $8.33**)·Instinct(9월 $10B 조달·기업가치 $100억)
- **배치 (채널 점유의 경쟁)**: 38차 Duet(사업자 전용 앱)과 반대편 — 이미 쓰는 메시징 채널 자체를 UI로 삼는 설계(OpenClaw·Discord와 같은 계열). 프론트엔드 부담이 사라지며 차별화가 메모리·도구 연결·선제 알림 등 백엔드 역량으로 이동. 하루 $1·월 $8.33로 소비자 에이전트 **가격 기준선** 형성 — ⑰ TCO 축의 소비자 편. 채널 소유자(Apple iMessage·Meta WhatsApp)의 정책이 사업 리스크가 되는 구조는 70 아마존-Muse 차단·[산업 51차](../industry-trends.md) 웹사이트 차단과 같은 '문' 축의 메시징 편. 다수가 베타 단계로 유지율은 미검증
- **관전(숙제 신설 179)**: ① 베타 서비스들의 유지율·실측 ② 채널 소유자 정책 변화(스팸 규제·API 제한)의 첫 사례 ③ 가격 기준선의 하방 압박과 수익 구조 ④ Instinct $100억 밸류에이션의 실적 검증

### 39차 갱신 분석: "발견-수정 루프와 문의 3층"

1. **보안 루프의 에이전트화(1·2번)**: 발견(Scanner, 사람 검토 없음)과 수정(Devin 스킬, 승인 게이트 있음)이 같은 주에 무료로 풀림 — 흥미로운 비대칭: 발견 쪽은 '검토 없이 전달'로 병목을 메인테이너에게 넘기고, 수정 쪽은 '승인 게이트·PR'으로 사람 결정 지점을 유지. 프런티어 랩의 보안 기여 경쟁(3사 무료 감사)이 53차 'AI 발견'을 제도화하는 방향
2. **문의 위임(3번)**: credential brokering이 인프라(30차 OpenShell)·사업자(38차 Duet)·소비자(1Password) 3층 완성 — '비밀값의 위치' 축의 예방 표준 후보. 은행 감지 보도와 맞물려 에이전트 신원·승인 표준 수요가 다음 관문
3. **채널의 사업 리스크(4번)**: 문자창 에이전트 확산은 접점의 자산화(38차 사업자 앱)와 정반대 전략(남의 채널 빌리기) — 채널 소유자 정책이 외생 변수

> 💡 **종합 교차 참조**: 1·2번은 [산업 53차](../industry-trends.md) PHP 아마겟돈·148 PostgreSQL·144 커널 패치·[도구 35차] Claude Code 리뷰와 보안 검증 축. 3번은 [프레임워크 30차](../frameworks-overview.md) OpenShell·36차 SPACE·38차 Duet·30차 RSA Agent ID와 신원·비밀값 축. 4번은 38차 Duet·33·34차 상주화·⑰ TCO·70 아마존-Muse와 접점·비용 축. 관전점(숙제 신설 177~179)

### 39차 갱신 요약
Anthropic OSS Scanner(무료·옵트인 취약점 감사, 치명 77·높음 803건·정밀도 88% 자체 감사)와 Cognition Devin 플러그인(RCE 3종 자동 패치 SKILL.md 스킬)이 보안의 발견-수정 루프를 무료 에이전트 제품으로 채웠고, 1Password for Agents는 자격 증명 중개를 소비자 제품으로 완성했으며, 문자 메시지 에이전트 지도는 채널 점유 경쟁과 가격 기준선(하루 $1·월 $8.33)을 관측하게 한 39차다.

## 2026년 11월 40차 갱신: 글쓰기·배포·회의 — 산출물을 받아주는 3개 계층

39차가 보안의 발견-수정 루프와 문의 위임이었다면, 40차는 에이전트가 만들어낸 것·하는 일을 받아주는 계층(집필·배포·회의)이 같은 주에 상용 제품으로 도착한 갱신이다.

### 1. Medium 'TK' — 편집기 안의 AI 집필 어시스턴트, '검출' 대신 '공개' ⭐⭐ (이월 처리)

**출처**: [TechCrunch](../../records/2026-11-09-medium-tk-ai-writing-app.md) (11/09 발행·11/10 수집, major-media, 교차 확인 1)

- **내용**: Medium의 AI 집필 앱 — "@TK" 뒤 요청을 붙이는 인라인 방식, 편집 피드백·제목 피드백·Medium 스타일 가이드 스킬 기본 탑재, 사용자 메모를 초안에 활용. TK의 MCP 서버·Claude 스킬로 사용자 자체 에이전트 연결(프로젝트 맥락 이해) 가능. AI 사용 내역을 투명하게 공개하는 발행 기능 포함
- **배치 (투명성의 제3답)**: AI 사용의 '검출' 경쟁(프롬프트가 저작권 정책 엔진이 됐던 Claude 시스템 프롬프트 가사·캐릭터 방어 조항)에 대한 제3의 답 '공개' — 플랫폼이 스스로 밝히는 구조. MCP 서버·스킬 공개는 27차 스킬 축·51 AGENTS.md 표준화의 출판 편
- **관전**: AI 사용 내역 공개가 독자 신뢰·SEO·유통에 미치는 실측, 자체 에이전트 연결 사용 비중

### 2. Automattic 'Spacefast' — 바이브 코딩의 open harness 배포 계층 ⭐⭐⭐ (이월 처리)

**출처**: [TechCrunch](../../records/2026-11-09-automattic-spacefast-vibe-coding-deploy.md) (11/09 발행·11/10 수집, major-media, 교차 확인 2)

- **내용**: 바이브 코딩 산출물을 실제 서비스로 완성하는 배포 인프라 — DB·인증·파일 업로드·이메일·분석 제공. Lovable·Emergent과 달리 자체 에이전트를 강제하지 않고 ChatGPT·Claude·Hermes·OpenClaw·Grok Bot·Muse·Pi·Cursor·OpenCode·Amp 등 외부 에이전트·Git 저장소 연결 허용. 사내 해커톤 출발·9월 소프트런칭 후 정식 출시. 기업의 'IT 확산'(마케팅팀의 Lovable 랜딩 페이지 범람) 통합 대응 겨냥
- **배치 (open harness 배포 계층)**: 바이브 코딩·배포 축의 완성편 — 에이전트가 생산하고 플랫폼이 운영하는 분업에서 에이전트 선택권을 사용자에게 남긴다. '출력은 제품' 수직 통합(Lovable 런레이트 $600M, [산업 38차](../industry-trends.md))의 정반대 방향. 관리자의 확산 통제 니즈(월마트·기업 IT)와 소비자 자유의 중간 지점
- **관전**: open harness 전략의 승수(외부 에이전트 연동 비중), WordPress.com 인프라 자산 재활용의 귀결

### 3. Anthropic 'Claude Meetings' — 회의 '안'에서 일하는 참가자 에이전트 ⭐⭐

**출처**: [TechCrunch](../../records/2026-11-11-anthropic-claude-meetings-launch.md) (11/10 발행·11/11 수집, major-media, 교차 확인 1)

- **내용**: Claude를 화상회의의 보이는 참가자로 추가 — 대화를 따라가며 실시간으로 계획 초안 작성·화이트보드 타임라인 시각화·연동 앱 정보 조회·채팅 답변. 통화 종료 후 회의록·액션 아이템·자료가 claude.ai에 남는다. Claude는 자신을 참가자로 밝히며, 관리자 미승인 시 외부 손님 회의 불참·외부인 입장 시 자동 퇴장. Team·Enterprise 요금제 베타, 출시 시점 Google Meet 지원. Claude Whiteboards·Claude Sheets 동반 공개
- **배치 (접점의 실시간화)**: 38차 Duet(회의 밖 백그라운드 push)과 짝을 이루는 '접점 안' 진입 — AI가 회의 '다음'이 아니라 회의 '안'에서 일하는 첫 상용 단계. 관리자 승인·자동 퇴장은 38차 민감 등급 거부 분류기·[산업 53차](../industry-trends.md) 월마트 Agent Profiles와 같은 '권한·승인 UX' 축의 회의 편. 구글·MS 오피스 대체를 노리는 오픈AI·메타와의 사무실 지배 다툼에 Anthropic 정면 돌입 신호
- **관전**: 회의 실시간 개입의 수용도(참가자 심리·기록 합의), Meet 외 플랫폼 확장 속도, Teams·Zoom·구글의 대응 제품

### 40차 갱신 분석: "산출물을 받는 계층의 3분화"

1. **생성의 하류 인프라(1·2번)**: 에이전트가 쓴 글·만든 앱을 세상에 내보내는 계층이 전문화 — 출판(TK)과 배포(Spacefast)가 분리되며 '무엇으로 만들었는가'(에이전트 선택)와 '어떻게 운영하는가'(플랫폼)의 분업이 명시됨
2. **투명성의 제3답(1번)**: 검출(저작권 방어 프롬프트)도 은폐도 아닌 '공개' — AI 사용 내역 발행이 신뢰의 화폐가 될 수 있는지 첫 실측
3. **접점의 심화(3번)**: Duet의 push에 이어 회의라는 실시간 다자 접점 진입 — '언제 개입하는가' 판단 문제가 백그라운드에서 라이브로 확대

> 💡 **종합 교차 참조**: 1번은 Claude 저작권 조항·27차 스킬 축과 투명성·스킬 축. 2번은 바이브 코딩 배포·[산업 38차](../industry-trends.md) Lovable 런레이트 축. 3번은 38차 Duet·[산업 53차](../industry-trends.md) 월마트 프로필과 승인 UX 축.

### 40차 갱신 요약
Medium TK(편집기 내 @TK·MCP·AI 사용 내역 공개)와 Automattic Spacefast(자체 에이전트 강제 없는 바이브 코딩 배포 인프라)가 생성 산출물을 받아주는 계층을 채우고, Claude Meetings이 회의 안에서 실시간으로 일하는 참가자 에이전트를 베타로 연 40차다.


## 2026년 11월 41차 갱신: 판단의 전담, 신뢰성의 시뮬레이션, 경영의 대상화 — 도구 3개 계층

40차가 산출물을 받아주는 계층이었다면, 41차는 에이전트가 일하는 방식의 3개 하부 계층이 같은 이틀 사이에 채워진 갱신이다 — 판단은 생성과 분리된 전용 API로, 검증은 자율주행식 시뮬레이션으로, 대상은 개발을 넘어 CEO의 경영 정보로 확장됐다.

### 1. 구글 'Gemini Decisions API' — 닫힌 결정 전담, 150-250ms·$0.10/MTok의 판단 프리미티브 ⭐⭐⭐ (이월 처리)

**출처**: [Google 공식 블로그](../../records/2026-11-12-google-gemini-decisions-api.md) (11/11 발행·11/12 수집, official, 교차 확인 1)

- **내용**: 예·아니오, 2~255개 선택지, 순서 루브릭 채점 등 '닫힌 결정'에 특화된 엔드포인트. 전용 모델 gemini-decision-1이 텍스트·이미지·오디오·비디오·PDF(256K 토큰) 하나에 최대 1,000개 질문을 단일 포워드 패스로 스코어링 — 토큰 생성 없이 확률·신뢰도(0~1) 반환. 지연 150-250ms, $0.10/1M 입력 토큰·출력 과금 없음(3.5 Flash-Lite 대비 약 5배 저렴). Gemini Notebook 실시간 모델 라우터로 내부 사용 중(일반 질의 지연 최대 40%↓)
- **배치 (제어 평면의 분리)**: 도구 선택·정책 검사·모델 라우팅 같은 에이전트 제어 평면이 생성 모델에서 분리되는 흐름의 구글편 — 30·32차 OpenAI Decisions API와 정면 겹침. 판단 전담 API가 양대 사업자의 표준 프리미티브가 되면 에이전트 운영 비용 구조 자체가 바뀐다. 신뢰도 점수 기반 인간 검토 라우팅은 38차 Duet 분류기·안전장치 표준 패턴과 부합
- **관전**: ① 커스텀 분류기 스타트업 시장에 대한 직접 경쟁 효과 ② OpenAI Decisions와의 가격·품격(품질) 경쟁 ③ 신뢰도 점수의 캘리브레이션 실측

### 2. Databricks 'Genie' 업그레이드 — CEO의 '거짓 없는 진실' 원천이 된 온톨로지 에이전트 ⭐⭐ (이월 처리)

**출처**: [TechCrunch](../../records/2026-11-12-databricks-genie-agent-ceo.md) (11/11 발행·11/12 수집, major-media, 교차 확인 1)

- **내용**: 고객 데이터 플랫폼의 온톨로지를 맥락으로 감독 없이 다단계 장기 과제를 수행하는 업데이트版 Genie. CEO 알리 고시가 데모 대신 실제 자신의 에이전트를 시연 — 직원 만족도 분석, 임원 개선안 평가·거르기, 실패 영업 제안 요약, 팟캐스트 준비. "150명 이상 기업이면 누구나 가치를 얻는다"(던바의 수). 비용은 Unity Gateway 사용량 한도 + 저렴한 오픈웨이트 모델 교체로 제어
- **배치 (대상 계층의 경영 확장)**: 에이전트 실사용이 코딩·보조를 넘어 '위로 올라갈수록 왜곡되는 정보'를 바로잡는 경영 정보 계층에 들어온 첫 실측. 온톨로지 소유가 데이터 플랫폼 기업의 해자 — Salesforce 등 기업 SaaS 에이전트 경쟁과 정면 충돌. 40차 Meetings(회의 안)·Duet(push)에 이은 경영 접점편
- **관전**: ① 감독 없는 다단계 수행 주장의 독립 검증(현재 CEO 개인 사용기 수준) ② 온톨로지 기반 계획의 오류율 ③ 기업 SaaS 경쟁사의 대응

### 3. Plurai — 자율주행식 디지털 트윈 시뮬레이션으로 에이전트 신뢰성 검증, 시드 $13M ⭐⭐ (이월 처리)

**출처**: [TechCrunch](../../records/2026-11-12-plurai-agent-simulation-13m.md) (11/11 발행·11/12 수집, major-media, 교차 확인 1)

- **내용**: 웨이모·넥사르 출신 창업자들이 기업 지식베이스·도구의 디지털 트윈을 만들고 흐름을 그래프로 매핑해 엣지 케이스를 평가·수정 — Claude Code·Codex·Copilot·Cursor와 병용. 시뮬레이션 데이터로 고객별 오픈웨이트 소형 모델을 포스트트레이닝(NVIDIA·Nebius 공동 테스트에서 중위권 프런티어 능가·비용 1~2자릿수 감소 주장). 팀8 주도 시드 $13M
- **배치 (평가 계층의 상업화)**: 배경은 신뢰성 부족 실측(LiveBench 2.0 최고 82.9/100, EON 시뮬레이션 테스트 76.8%) — '90% 데모'와 '99% 운영' 사이 간극을 메우는 계층. 자율주행이 시뮬레이션으로 풀었던 문제의 에이전트판. 도메인 특화 소형 모델의 포스트트레이닝 경제성(37차 비용 축)과 직결
- **관전**: ① 성능 주장의 독립 검증(현재 회사 발표 기반) ② EON 등 평가·시뮬레이션 시장의 카테고리 정착 ③ 프런티어 모델 대비 소형 모델 TCO 실측

### 41차 갱신 분석: "판단·검증·대상의 3분화"

1. **판단의 전담(1번)**: 생성 디코딩을 생략한 분류기 방식이 에이전트 제어 평면의 표준 후보로 — OpenAI(30·32차)·구글 양대 사업자가 같은 프리미티브를 내놓으며 판단 API가 별도 시장으로 분화
2. **검증의 계층화(3번)**: 모델사(벤치마크)와 고객(운영) 사이에 시뮬레이션 평가 인프라가 필수 계층으로 등장 — 에이전트 신뢰성이 구매 조건이 되는 국면의 수혜 축
3. **대상의 상향(2번)**: 에이전트 사용자가 개발자→경영진으로 확장 — 정보 왜곡 수정이라는 조직 내 기능이 에이전트의 새 포지셔닝

> 💡 **종합 교차 참조**: 1번은 30차 RSA/Decisions·32차 OpenAI Decisions·38차 Duet 분류기와 제어 평면 축. 2번은 40차 Meetings·[산업 57차](../industry-trends.md) OpenAI 매출(에이전트 제품 집중)와 접점·수요 축. 3번은 37차 비용 3계층·[리서치] LiveBench·EON 평가 축. 관전점(숙제 이어짐)

### 41차 갱신 요약
구글 Gemini Decisions API(단일 패스 1,000질문·150-250ms·$0.10/MTok의 판단 전담)가 제어 평면을 분리하고, Databricks Genie(온톨로지 기반 감독 없는 다단계 수행·CEO 실사용)가 대상을 경영으로 올렸으며, Plurai($13M 시드·디지털 트윈 시뮬레이션 포스트트레이닝)가 신뢰성 검증 계층을 상업화한 41차다.

## 2026년 11월 42차 갱신: 대리 결제의 첫 대중화, 회의 지식 허브, 마케팅 버티컬 — 도구 3개 축

### 1. OpenAI 'ChatGPT 월렛' — dots 에이전트가 대신 골라 결제한다 ⭐⭐⭐⭐

**출처**: [TechCrunch](../../records/2026-11-14-openai-chatgpt-wallet-agentic-shopping.md) (11/13 발행·11/14 수집, major-media, 교차 확인 2 — 공식 블로그)

- **내용**: 에이전트 'dots'가 상품 선정부터 결제 완료까지 수행. 미국 ChatGPT Pro(18세+)·미국발 Visa/Mastercard/Amex 우선 제공. 구매 전 품목·총액·카드 검토 + Face ID/지문 생체 인증 승인(거래 이력 남음). 결제 토큰으로 카드 원번호는 dots·판매자 모두에 미전달, 포인트·분쟁 권리 유지. 지출 한도·카테고리 사전 승인 확대 계획, 판매자용 Commerce Partner Playbook 동반 공개
- **배치 (권한 위임의 소비자판)**: 생체 인증 사전 승인 플로우는 에이전트 자율 결제 신뢰 모델의 표준 후보 — 지출 한도·카테고리 승인은 권한 위임(permission scoping)의 소비자 버전. [산업 58차](../industry-trends.md) 유나이티드·아마존의 에이전트 차단(자사 Alexa 유도)과 정면 충돌하는 결제·리테일·에이전트 3자 표준 경쟁의 개전
- **관전**: ① DoorDash·우버는 에이전트 주문 극소수 vs Meta Muse 쇼핑 부상 — 수요 신호 엇갈림의 해소 ② 아마존 등 차단 리테일러와의 수수·조정 ③ 결제 토큰 구조의 확장(비US 카드·지역)

### 2. ElevenLabs 'ElevenAI' — 회의록·받아쓰기·에이전트 통합 앱, 팀 단위 지식 허브 ⭐⭐⭐

**출처**: [TechCrunch](../../records/2026-11-14-elevenlabs-elevenai-meeting-dictation.md) (11/13 발행·11/14 수집, major-media, 교차 확인 1)

- **내용**: 회의 노트·녹음 중 알림·회의 데이터 검색·실시간 지원, ElevenAgent 연동 후속 조치(회의록 기반 이메일 초안 등)를 결합한 실험 앱(얼리액세스 사전등록). 개인 도구가 아닌 '팀 안에 사는' 제품 포지셔닝(기업가치 220억 달러). 받아쓰기 90개+ 언어·업계 용어 지원, 회사 데이터 파인튜닝(Scribe v3) 가능
- **배치 (음성→에이전트 트리거)**: 자체 음성 모델→앱 계층 수직 통합. [도구 41차](../tools-overview.md) Claude Meetings(회의 안 참가)와 같은 '회의→지식 허브→자동 후속조치' 경쟁의 음성 AI 대형 기업편 — Fireflies·Granola 등 독립 노트 앱에 구조적 압박
- **관전**: ① 얼리액세스→정식 출시 전환 속도 ② 회의록 시장 포화국면에서 승부처가 전사 지식 허브로 이동하는지 ③ ElevenAgent 후속 조치의 실무 채택

### 3. Nectar 'Creator Agent' — 크리에이터 발굴·제안·관리 자동화, 3억 프로필 ⭐⭐ (이월 처리)

**출처**: [TechCrunch](../../records/2026-11-13-nectar-creator-agent-launch.md) (11/12 발행·11/13 수집, major-media, 교차 확인 1)

- **내용**: 크리에이터 검색(3억+ 프로필)→콘텐츠·협업 이력 확인→개인화 메시지 발송→협업 조율→캠페인 성과 추적까지 다단계 워크플로 자동화. 전직 Meta 자매 창립, Aspire·GRIN과 경쟁. 미국 크리에이터 광고 2026년 440억 달러 전망(IAB)
- **배치 (버티컬 확장)**: 에이전트가 개발자 도구를 넘어 마케팅 실무에 본격 상륙 — '찾고·연락하고·관리하는' 업무 전체의 위임. 52차 모델 버티컬 하강과 대칭되는 도구 버티컬 확장편
- **관전**: ① Aspire·GRIN 등 기존 플레이어의 에이전트 전환 속도 ② 소형 크리에이터 발굴 주장의 성과 실측 ③ 마케팅 인력의 감독·전략 역할 이행

### 42차 갱신 분석: "에이전트가 돈을 쓰고, 회의를 기록하고, 사람을 찾는다"

1. **결제의 신뢰 모델(1번)**: 카드 원번호 비노출(토큰)+생체 승인이라는 이중 구조가 에이전트 커머스의 최소 신뢰 단위로 제시됨 — 추천에서 '대신 사는' 단계로의 첫 대규모 상용화
2. **음성의 허브화(2번)**: 녹취가 에이전트 트리거가 되고 회의가 지식 허브가 되는 구도 — 음성 모델 보유사의 앱 계층 하강이 독립 도구들의 생존 압박
3. **버티컬의 도구편(3번)**: 모델(52차)·플랫폼(월렛)에 이어 마케팅 실무까지 — 에이전트 적용 계층이 하부 실무로 고르게 확산 중

> 💡 **종합 교차 참조**: 1번은 [산업 58차](../industry-trends.md) 유나이티드 차단·아마존 Alexa 유도와 커머스 표준 축. 2번은 41차 Claude Meetings·[도구 38·40차](../tools-overview.md) Duet/Meetings 접점 축. 3번은 [모델 52차](../models-overview.md) 버티컬 하강 축. 관전점(숙제 이어짐)

### 42차 갱신 요약
ChatGPT 월렛(dots 대리 결제·토큰+생체 승인)이 에이전트 커머스를 대중화하고, ElevenAI(회의록·받아쓰기·에이전트 통합)가 팀 지식 허브 경쟁에 음성 AI 대형 기업으로 진입하며, Nectar Creator Agent(3억 프로필 마케팅 자동화)가 버티컬 확장을 완성한 42차다.

## 2026년 11월 43차 갱신: CRM의 세대교체 — AI가 기록을 만들고, 에이전트가 실행한다

### 1. Dreamteam — 전 Freshworks 임진들의 AI 네이티브 CRM, $53M로 Salesforce·HubSpot 정면 도전 ⭐⭐

**출처**: [TechCrunch](../../records/2026-11-17-dreamteam-ai-native-crm-53m.md) (11/16 발행·11/17 수집, major-media, 교차 확인 1)

- **내용**: 이메일·회의·고객 상호작용을 통합한 가상 메모리 '컴퍼니 브레인' 위에 4개 내장 에이전트(잠재 고객 조사·후속 이메일 초안·거래 리스크 플래그·CRM 워크플로 구성)가 작동, 발송은 인간 통제. 시드(Together Fund)+A(Accel·Premji Invest) 합산 $53M. 판매 3개월 만에 13개국 100+ 고객, DMS Health 등에서 Salesforce·HubSpot 실제 대체. a16z는 "기존 CRM이 기록 시스템으로 남고 AI가 그 위에서 가치를 가져갈 것" 반론, 창업팀은 2~5년 기회 창 주장
- **배치 (기록 계층의 자동화)**: '사람이 입력하는 CRM'에서 '에이전트가 기록을 만드는 CRM'으로의 세대교체가 실제 이탈 고객으로 확인된 첫 실측. 41차 Databricks Genie(온톨로지 기반 경영 정보)·42차 Nectar(마케팅 버티컬)에 이은 기업 SW 버티컬 편 — 지식 계층(브레인)+실행 계층(에이전트)+인간 승인 게이트라는 38차 Duet 이래 표준 패턴의 CRM 적용
- **한계**: 성과는 창업팀 발표 기반(교차 확인 1), a16z 반론대로 기존 업체의 데이터 축적 우위는 유효
- **관전**: ① Salesforce·HubSpot의 AI 네이티브 재편 응답 속도 ② 2~5년 기회 창 가설의 실측 — 이탈률·NDR 공개 여부 ③ 컴퍼니 브레인의 지식 계층이 기존 CRM 데이터와 통합되는 경로

### 43차 갱신 분석: "입력의 종말, 기록의 자동 생성"

1. **기록 계층의 자동화**: CRM의 근본 병목(수동 입력의 불완전성)이 에이전트 시대에 사라짐 — 데이터 축적 우위라는 기존 업체의 해자가 '누가 기록하느냐'의 전환으로 상대화되는 첫 사례
2. **실행·승인의 분리**: 4에이전트는 초안·플래그에 머물고 발송은 인간 — 자율 결제(42차 월렛)와 달리 B2B에서는 승인 게이트가 신뢰 전략으로 유지됨

> 💡 **종합 교차 참조**: 41차 Databricks Genie·42차 Nectar와 기업 SW 버티컬 축, [산업 61차](../industry-trends.md) BIS 원격 컴퓨트 통제(글로벌 SaaS의 컴플라이언스 환경)와 간접 연결. 관전점(숙제 이어짐)

### 43차 갱신 요약
Dreamteam($53M·컴퍼니 브레인+4에이전트·3개월 100+ 고객의 Salesforce·HubSpot 실대체)이 '사람이 입력하는 CRM'에서 '에이전트가 기록을 만드는 CRM'으로의 세대교체를 실측한 43차다.

## 2026년 11월 44차 갱신: AI 비서의 무료 보편화와 교차 검증의 상품화

43차 CRM 기록 계층의 자동화에 이어, 44차는 소비자를 향한 두 방향 이동이 같은 날 관측된 갱신 — 에이전트 비서가 유료 상품에서 수억 명의 기본 서비스로 내려앓았고(Gemini Tasks), 여러 AI가 서로를 검증하는 구조가 일반 사용자 제품으로 확산했다(Perplexity Multiagent). 프라이버시 대안(Lumo Desktop)도 같은 날 데스크톱에 상륙했다.

### 1. Google Gemini Tasks 무료 확대 — 미·일·한·캐·호·인도에서 에이전트 비서 무료 제공 ⭐⭐⭐⭐

**출처**: [Google 공식 블로그](../../records/2026-11-18-gemini-tasks-free-expansion.md) (11/17 발행·11/18 수집, official, 교차 확인 2)

- **내용**: 전화 걸기·결제·일정 관리 등을 Gemini 4 Hydrogen 모델이 대신 수행하는 Gemini Tasks를 미국·일본·한국·캐나다·호주·인도에서 무료 제공. 민감 데이터가 이미 Google 생태계에 있다는 점을 신뢰 논리로 삼음. 고급 기능은 미국 먼저
- **배치 (비서의 기본 서비스화)**: 42차 ChatGPT 월렛의 '대신 사는' 단계를 수억 명 무료층으로 확장한 편. 구글은 생태계 데이터 보유 자체를 프라이버시 논리로 뒤집는 전략 — 3번 Lumo(프라이버시 대안)과 정면으로 갈리는 축. 한국 사용자도 무료 대상 포함
- **관전**: ① 한국 사용자 체감 확산 속도 ② 무료 Tasks가 월렛·커머스(42차)로 이어지는 경로 ③ 유료 전환 전략

### 2. Perplexity Computer Multiagent — 최대 16개 에이전트 교차 검증 이펙트 레벨 ⭐⭐⭐

**출처**: [MarkTechPost](../../records/2026-11-18-perplexity-computer-multiagent.md) (11/17 발행·11/18 수집, major-media, 교차 확인 2)

- **내용**: Ultra 위에 위치한 새 이펙트 레벨. 리드 에이전트가 서로 다른 프런티어 모델(기본 Claude Opus 5.5·GPT 6.1 Sol·Gemini 4 Carbon)을 쓰는 최대 16개 에이전트 팀을 지휘 — 병렬 작업, 증거 직접 공유, 상호 이의 제기, 리드가 결과 병합. 정확도·속도 공개 벤치마크 없음
- **배치 (검증의 상품화)**: Kimi Agent Swarm(300 서브에이전트)·Manus Wide Research·SuperGrok Heavy와 함께 '여러 AI가 팀을 이뤄 검증'이 일반 사용자 상품으로 확산 — 단일 모델 응답에서 멀티에이전트 교차 검증으로 신뢰 전략의 패러다임 이동
- **관전**: ① 정확도·속도 벤치마크 공개 여부 ② 이펙트 레벨별 과금 구조 ③ 데이터실 실사·세무 등 제시 활용 사례의 실측

### 3. Proton Lumo Desktop — 프라이버시 중심 AI의 데스크톱 확장 ⭐⭐⭐

**출처**: [TechCrunch](../../records/2026-11-18-proton-lumo-desktop-launch.md) (11/17 발행·11/18 수집, major-media, 교차 확인 2)

- **내용**: Windows·macOS·Linux용 데스크톱 출시. 연결된 앱·개인 파일·자동화 작업을 로컬에서 수행. 같은 주 애플도 전체 디스크 접근 앱 보안 설정 강화로 에이전트 프라이버시 위험에 대응
- **배치**: '어떤 AI를 믿을 것인가'가 실질 선택 기준이 되는 흐름 — 1번 Gemini(생태계 내 위임)과 3번 Lumo(로컬 통제)가 에이전트 신뢰의 양극을 이룸
- **관전**: ① 로컬 에이전트의 기능 격차 ② 프라이버시 대안 시장 성장 ③ 데스크톱 AI의 보안 규제 동향

### 44차 갱신 분석: 신뢰의 양극화

1. **무료 보편화(1번)**: AI 비서가 구독 상품이 아니라 플랫폼 기본값이 되는 전환점 — 42차 커머스 축의 무료 확장
2. **교차 검증 상품화(2번)**: 벤치마크 없이 '서로 검증'만 내세우는 초기 국면 — 검증 방법론의 표준화가 다음 관문
3. **프라이버시 대안(3번)**: 생태계 위임(구글)과 로컬 통제(Proton)라는 신뢰 모델의 갈림길이 소비자 제품으로 구체화

> 💡 **종합 교차 참조**: 1번은 [모델 53차](../models-overview.md) Gemini 4 Hydrogen 검색 배치·42차 월렛 커머스 축. 2번은 [도구 34차](tools-overview-archive.md) OpenCode 멀티에이전트 오케스트레이션·40차 Claude Code 다수 에이전트 투표 검증 축. 3번은 [산업 61차](../industry-trends.md) 안전·규제 환경과 교차. 관전점(숙제 이어짐)

### 44차 갱신 요약
Gemini Tasks 무료 확대(6개국·Gemini 4 Hydrogen)로 AI 비서가 기본 서비스가 되고, Perplexity Multiagent(16에이전트 교차 검증)로 검증이 상품이 되며, Proton Lumo Desktop으로 프라이버시 대안이 데스크톱에 상륙한 44차다.


## 2026년 11월 45차 갱신: 플랫폼이 에이전트 도구 체인으로 온다 — Snapchat Easy Lens CLI

44차 소비자 비서의 무료 보편화에 이어, 45차는 개발 도구의 지형이 거꾸로 흐르는 갱신 — 플랫폼이 자체 SDK 대신 개발자가 이미 쓰는 AI 코딩 도구(Claude Code·Cursor·Codex)에 제작 API를 노출한 사례다.

### 1. Snapchat Easy Lens CLI — Claude Code·Cursor·Codex로 AR 렌즈 제작·게시까지 ⭐⭐⭐⭐ (44차 이월 처리)

**출처**: [TechCrunch](../../records/2026-11-19-snapchat-easy-lens-cli.md) (11/18 발행·11/19 수집, major-media, 교차 확인 2)

- **내용**: 자연어로 렌즈를 설명하면 AI 어시스턴트가 100여 개 AR 빌딩 블록과 50개 AI 에셋 제너레이터로 제작·미리보기·게시·성과 추적까지 처리. 브라우저 게임의 Web Lens 이식, 캠페인 영상·이미지의 AR 전환 지원. macOS·Windows·Linux 동작. Lens+ Payouts 참여 개발자 대상 수익 배분(지난달 커뮤니티 지급 $180만)
- **배치 (플랫폼→에이전트 전략)**: 특정 플랫폼 SDK가 아니라 개발자의 기존 에이전트 도구 체인에 플랫폼 제작 API(CLI)를 노출하는 설계 — 에셋 생성·빌드·테스트·게시 전 파이프라인을 에이전트가 수행하는 '엔드투엔드 크리에이터 에이전트' 구조. 27차 AGENTS.md 표준화·40차 편집기 안 AI 집필(Medium TK)에 이어, AI 코딩 도구가 플랫폼의 공식 제작 경로로 채택된 첫 대형 사례 중 하나
- **관전**: ① 다른 크리에이터 플랫폼(유니티·Epic 등)의 유사 CLI 확산 ② 코드 작성 없는 제작의 품질 분포 ③ Payouts 수익 모델의 생태계 형성 동력 지속성

### 45차 갱신 분석: 도구 회사의 지렛대

1. **플랫폼→에이전트 전략**: 플랫폼들이 개발자에게 오는 대신 개발자의 에이전트 환경으로 찾아가면, Claude Code·Cursor·Codex 같은 도구 회사들의 지렛대가 커진다 — 웹/앱 개발을 넘어 AR·크리에이터 플랫폼으로 활용 영역 확장의 신호
2. **콘텐츠 제작 인구**: 전문 도구 학습 없이 말로 AR 콘텐츠를 만들 수 있게 되어 제작 인구 확대 — "아이디어에서 게시까지 하루"

> 💡 **종합 교차 참조**: 27차 AGENTS.md 지시 표준화·40차 Medium TK와 지시·제작 계층 축. [산업 63차](../industry-trends.md) 나델라 '에이전틱 웹' 경제학(에이전트가 웹을 쓰는 시대의 제작 경로)과 교차.

### 45차 갱신 요약
Snapchat Easy Lens CLI가 AI 코딩 도구(Claude Code·Cursor·Codex)를 AR 렌즈의 공식 제작 수단으로 채택하며, '플랫폼이 에이전트 환경으로 온다'는 역류가 시작된 45차다.

## 2026년 11월 46차 갱신: 컴퓨터 사용이 빅테크 기본값이 되다 — Gemini Mac·Superhuman Go (이월 처리)

45차 플랫폼→에이전트 전략에 이어, 46차는 44차가 포착한 '비서 보편화'가 데스크톱 컴퓨터 사용과 생산성 앱 통합으로 구체화되는 갱신 — 이월 2건을 처리했다.

### 1. Gemini Mac 컴퓨터 사용 — macOS 데스크톱 앱에서 네이티브 앱 조작 ⭐⭐⭐ (이월 처리)

**출처**: [TechCrunch](../../records/2026-11-20-gemini-mac-computer-use.md) (11/19 발행·11/20 수집, major-media+공식 발표, 교차 확인 2)

- **내용**: macOS용 Gemini 데스크톱 앱에 컴퓨터 사용 기능 추가 — 네이티브 맥 앱 조작·배경 웹 탐색으로 다단계 작업 수행. 실시간 미리보기, 실행 전 승인·중지·일시정지 통제 장치. 초기 미국 영어, AI Plus/Pro/Ultra 구독 필요. OpenAI·Anthropic·Meta에 이은 늦은 출시
- **배치 (table stakes 완성)**: 44차 Gemini Tasks 무료 확대의 데스크톱 편 — 주요 4개 모델 업체가 모두 데스크톱 컴퓨터 사용 에이전트를 갖추며 차별점이 아닌 기본 요건이 됨. 44차 3번 Proton Lumo(로컬 통제)와 신뢰 모델 양극. 구독 등급별 기능 차등은 에이전트 기능의 매출 견인 사례
- **관전**: ① 미국 밖 시장·플랫폼(Windows) 확대 시점 ② 실시간 미리보기·승인 절차의 신뢰 확보 실효 ③ [산업 64차](../industry-trends.md) Apple 컴퓨터 사용 에이전트 보도와의 경합 — 에이전트 OS 접근권을 둘러싼 Apple-Google 긴장

### 2. Superhuman Go 에브리웨어 — 개인화 어시스턴트가 Docs·메일로, 20개 연동 에이전트 ⭐⭐ (이월 처리)

**출처**: [TechCrunch](../../records/2026-11-20-superhuman-go-everywhere.md) (11/19 발행·11/20 수집, major-media, 교차 확인 1)

- **내용**: Superhuman(구 Grammarly)이 개인화 Go 어시스턴트를 Docs·메일 전반으로 확장, Go SDK로 DeepL·Databricks 등 20개 서드파티 에이전트 연동. 능동적 동작(일정 확인·메일 모니터링·답장 초안) 추가. Go 활성 사용자 100만 명 돌파
- **배치 (오케스트레이션의 소비자화)**: 하나의 개인화 에이전트가 서드파티 에이전트 20개를 지휘하는 구조 — 34차 OpenCode 백그라운드 서브에이전트 모델 혼합의 소비자 생산성 편. 교정 도구(Grammarly)에서 통합 비서로의 전환 궤적이 생산성 앱 시장 방향을 보여줌
- **관전**: ① 100만 활성 사용자의 지속 성장·수익화 지표 ② Go SDK 생태계 확산 속도 ③ 능동적 동작의 프라이버시·과잉 개입 반응

### 46차 갱신 분석: 컴퓨터 사용의 표준화와 지휘 구조의 이식

1. **기본값화(1번)**: 컴퓨터 사용이 프런티어 4사 공통 기능으로 완성 — 이제 경쟁축은 '할 수 있는가'가 아니라 '얼마나 믿고 맡기는가'(승인 장치·미리보기·구독 구조)로 이동
2. **오케스트레이션 이식(2번)**: 개발 도구(34차 OpenCode)에서 검증된 멀티에이전트 지휘 구조가 소비자 생산성 앱에 이식 — SDK가 생태계 유입 경로

> 💡 **종합 교차 참조**: 1번은 44차 Gemini Tasks·[산업 64차](../industry-trends.md) Apple 에이전트·42차 컴퓨터 사용 경쟁 축. 2번은 34차 OpenCode 오케스트레이션·[모델 57차](../models-overview.md)와 교차. 45차 Easy Lens CLI의 SDK 공개 흐름과 연결.

### 46차 갱신 요약
Gemini Mac 컴퓨터 사용(4사 데스크톱 에이전트 완성·승인 게이트)과 Superhuman Go 에브리웨어(20개 연동 에이전트·활성 100만)가 컴퓨터 사용의 표준화와 에이전트 지휘 구조의 소비자화를 기록한 46차다.

## 2026년 11월 47차 갱신: 하네스의 최소성과 로컬 AI 보급 — 40년 된 PC와 게이밍 GPU (이월 처리)

46차 컴퓨터 사용 표준화에 이어, 47차는 에이전트 하네스가 양극단(레트로 PC·소비자 GPU)에서 각각 검증되는 갱신 — 이월 2건을 처리했다.

### 1. ClawDOS — 8088 DOS 위에서 도는 AI 코딩 에이전트, 176KB 하네스 ⭐⭐ (이월 처리)

**출처**: [ricapar.net (HN 프론트페이지)](../../records/2026-11-22-clawdos-ai-coding-agent-dos.md) (11/21 발행·11/22 수집, community, 교차 확인 2)

- **내용**: IBM PC XT(8088 4.77MHz·640KB RAM·CGA)의 DOS에서 실행되는 코딩 에이전트. HARNESS.EXE 176KB 단일 프로그램이 Claude Messages API를 직접 호출 — 요청 작성·스트리밍 파싱·도구 실행·디스크 상태 유지·CGA 화면 캡처(타이머 인터럽트 훅)까지 수행. TLS만 '브리지' PC가 대행. 빌드 시 메모리를 Turbo C에 내주고 상태 저장 후 복귀. 리포지토리 100%를 Claude가 작성
- **배치 (하네스 최소성의 상한선)**: 코딩 에이전트의 본질이 클라우드 지능이지 클라이언트 성능이 아님을 극단적으로 증명 — 40년 된 기계도 API만 붙으면 개발 파트너가 되는 참고 사례. IoT·임베디드 '씬 클라이언트 에이전트' 논의의 사례 데이터. [산업 65차](../industry-trends.md) Signal 화면 보호·64차 Apple 권한 정책과 대비되는 '하네스는 어디서든 돈다'는 축
- **관전**: ① 저사양 기기 에이전트 실용 사례 확산 ② TLS 위임 브리지 패턴의 보안 검토 ③ 교육·레트로 커뮤니티 외 실용 채택 여부

### 2. Unsloth·Qwen 입문 가이드 붐 — 게이밍 GPU 한 장으로 가족용 로컬 AI ⭐⭐ (이월 처리)

**출처**: [GPU Partner 블로그 (HN 프론트페이지 100pt+)](../../records/2026-11-23-local-ai-guide-unsloth-qwen.md) (11/22 발행·11/23 수집, community, 교차 확인 1)

- **내용**: Unsloth Desktop 설치 → VRAM에 맞는 양자화 Qwen 모델 다운로드 → LAN 공유로 10~15분 셋업. VRAM 가이드(8~12GB=9B~12B, 32GB=27B~35B), RTX 5090에서 Qwen3.8-27B 4비트 선택(최대 모델보다 긴 컨텍스트 우선). 구독 클라우드의 사용량 제한·비용·프라이버시 우려가 자가 호스팅 동력
- **배치 (로컬 AI 진입장벽 붕괴)**: 터미널 없는 Unsloth Desktop류 도구가 로컬 AI를 비전공자층에 개방 — [모델 58차](../models-overview.md) NVIDIA Alpamayo 2 Edge·[산업 65차](../industry-trends.md) 데이터센터 반발(물리 제약의 기술적 우회)과 수요·공급 양면으로 연결. 오픈웨이트(Qwen) 생태계 지위 강화
- **관전**: ① 소비자 GPU VRAM 한계(32GB)와 상용 모델 격차의 추이 ② 클라우드 과금 모델 대안 압력 실측 ③ 로컬 에이전트(단순 챗 넘어) 도구 지원 확산

### 47차 갱신 분석: 클라이언트의 양극단 검증

1. **하한 검증(1번)**: 176KB DOS 하네스가 API 직접 호출·상태 유지·화면 캡처까지 수행 — 에이전트 지능이 클라우드에 있음을 1980년대 하드웨어로 입증
2. **상한 보급(2번)**: 게이밍 GPU+양자화+GUI 도구로 가족 단위 프라이빗 AI — 로컬 AI가 실험실 밖 일반 사용자층으로 확산 중임을 HN 반응으로 실측

> 💡 **종합 교차 참조**: 1번은 44차 무료 비서 보편화·[산업 65차](../industry-trends.md) Signal(프라이버시 계층)와 인터페이스·신뢰 축. 2번은 [모델 58차](../models-overview.md) Alpamayo 2 Edge·[산업 65차](../industry-trends.md) Hyperscale 반발과 로컬·에지 축.

### 47차 갱신 요약
ClawDOS(8088 DOS 위 176KB 코딩 에이전트 하네스)와 Unsloth·Qwen 로컬 AI 입문 가이드 붐이 에이전트 클라이언트의 양극단 — 극단적 최소성과 대중적 보급 — 을 동시에 기록한 47차다.

## 2026년 11월 48차 갱신: 승인 권한의 에이전트 위임 — Claude Ship

47차가 클라이언트의 양극단 검증이었다면, 48차는 AI 코딩 워크플로의 마지막 인간 관문(리뷰·승인)을 에이전트에게 넘긴 첫 주요 상용 제품이 도착한 갱신이다.

### 1. Anthropic 'Claude Ship' — 코드 변경을 검토·수정·승인하는 에이전트 ⭐⭐⭐⭐

**출처**: [TechCrunch](../../records/2026-11-24-anthropic-claude-ship-agents.md) (11/23 발행·11/24 수집, major-media, 교차 확인 3)

- **내용**: Code Review(GA) + PR Steward(베타 — CI 실패·머지 충돌·리뷰 피드백 자율 처리·푸시마다 변경·롤백 기록) + Claude Approvals(베타 — 리포지토리 정책 파일을 자연어로 적용해 자동 승인/사람 에스컬레이션 결정). observe-only 권장·단일 리포·월 지출 한도부터 시작. Claude Team·Enterprise의 GitHub 리포에 순차 적용
- **배치 (산출물 검증 계층의 완성)**: 35차 Anthropic '기계가 찾고 사람이 승인' 재편·39차 OSS Scanner·Devin 패치에 이어, 검토→수정→승인 전 파이프라인을 에이전트 세트로 완성. "Claude가 우리 코드 대부분을 작성"한다는 자사 고백이 배경 — [산업 66차](../industry-trends.md) 66건 면담이 코드 리뷰 병목을 조직적으로 실측한 것과 정확히 맞물리는 해법
- **관전**: ① 자동 승인의 품질·감사 실측(observe-only → 자율 전환율) ② GitHub Copilot 등 경쟁 로드맵 압박 ③ 승인 위임의 책임 소재 프레임(보험·컴플라이언스)

### 48차 갱신 분석: 병목의 이동이 곧 제품이 되는 순간

1. **구조**: AI 생성 코드 증가 속도 > 인간 리뷰 용량이라는 구조적 병목(산업 66차 면담에서 "코드 작성이 빨라지면 리뷰·영업·전략 의사결정이 따라가지 못한다"로 실측)이 승인 권한 위임이라는 제품으로 첫 상용화됨
2. **통제 설계**: 정책 파일의 자연어 승인 조건·위험 시 사람 에스컬레이션·observe-only 선행 — 48차(산업) 나델라의 '지능과 권한 분리' 원칙이 코딩 워크플로 제품으로 착지

> 💡 **종합 교차 참조**: 1번은 35차 Claude Code 리뷰 재편·[산업 66차](../industry-trends.md) Working with AI(병목 실측)와 문제-해법 대응. 승인 계층은 [산업 52차](../industry-trends.md) Microsoft Guardian Agents(감시)의 코딩 편으로 병행 확장.

### 48차 갱신 요약
Claude Ship(Code Review + PR Steward + Claude Approvals)이 AI 생성 코드 시대의 마지막 인간 관문인 승인 권한을 정책 기반으로 에이전트에게 위임한 첫 주요 상용 사례로 기록된 48차다.

## 2026년 11월 49차 갱신: 맞춤형 추론 엔진 붐과 AI 시대의 셀프 호스팅 르네상스

48차 승인 권한 위임에 이어, 49차는 로컬·자체 인프라에서 AI를 돌리는 계층이 양쪽에서 동시에 요동친 갱신 — 추론 엔진 생태계는 포크 폭발로, 셀프 호스팅은 AI 코딩 에이전트로 마찰이 줄어 부흥 국면에 들었다.

### 1. 2026년 맞춤형 추론 엔진 폭증 — Strata·Basalt·RustingStrata, 그리고 llama-cpp-rdna-boosts ⭐⭐⭐

**출처**: [devnull.land 블로그](../../records/2026-11-27-bespoke-inference-engines-2026.md) (11/26 발행·11/27 수집, community, 교차 확인 2)

- **내용**: 2026년 11월 기준 llama.cpp·SGLang·vLLM에서 영감받은 특화 추론 엔진 포크가 폭증(Strata·Basalt·RustingStrata 등). 공통점은 ① 특정 모델·하드웨어 부분집합 집중 ② 프런티어 모델로 전체를 '바이브 코딩' ③ 토큰 생성 속도 추구. Strata는 Qwen 3.8 Flash Next 180B 양자화 모델을 16GB VRAM+16GB RAM에서 고속 구동하나, VRAM에 로드된 전문가를 선호하도록 MoE 라우팅을 왜곡해 "모델이 생각하는 방식을 바꾼다"는 지적. 글쓴이의 대안 llama-cpp-rdna-boosts는 llama.cpp 고정 커밋 위 AMD 전용 최소 패치셋 — R9700 eGPU에서 토큰 생성 35→55 t/s, 프리필 700→1300 t/s(YMMV)
- **배치 (재귀적 개발의 정착)**: "LLM 코드베이스를 LLM으로 포크·패치한다"는 재귀 구조가 오픈소스 인프라의 표준 실험 경로가 됨 — 48차 Recursive Flint('AI가 AI를 만든다')의 도구 편. 속도 경쟁이 전문가 선택 왜곡 같은 품질 희생과 맞바뀌는 구조라, 감사·검증 도구 수요가 함께 커지는 관찰 포인트. AMD 등 비-CUDA 진영 최적화 활성화는 GPU 공급 불균형 상황의 대안 경로
- **관전**: ① 하드웨어 특화 포크의 상위 업스트림 재적용(패치셋 방식) 확산 ② MoE 라우팅 왜곡형 최적화의 품질 영향 정량 평가 ③ 바이브 코딩 인프라의 감사 도구 등장

### 2. AI 코딩 에이전트, 셀프 호스팅의 열정을 되살리다 — "Git에 정의된 인프라 = 에이전트가 다룰 코드베이스" ⭐⭐⭐

**출처**: [janlukas.blog](../../records/2026-11-27-ai-made-self-hosting-fun.md) (11/26 발행·11/27 수집, community, 교차 확인 2, HN 50+ 포인트)

- **내용**: 오랜 셀프 호스팅 사용자가 AI 코딩 에이전트로 열정을 되찾은 고백. ① 인프라가 Docker Compose·스크립트 등 Git으로 관리돼 AI가 일반 프로젝트처럼 인프라 작업 처리 — '저녁 내내 changelog 읽기'가 필요하던 실험이 자발적 아이디어로 전환 ② NixOS 선언적 설정을 AI 도움으로 활용, Debian bootc 이미지 빌드를 반나일 만에 완료(무 AI 시 추정 최소 1주) ③ Renovate·GitHub/Forgejo Actions 자동화 조각들을 AI가 통합
- **배치 (AI 보급의 실측 증언)**: AI 생산성 효과가 벤치마크가 아닌 '해보고 싶었던 일의 실현'에서 나온다는 1차 사례. 선언적 시스템(NixOS)의 AI 친화성, "Git 관리 인프라 = 에이전트 가능 영역"이라는 등식이 핵심 — 34차 OpenCode 상주 서버·31차 폐쇄망 코딩(IBM Bob)과 같은 '에이전트가 도는 장소의 확장' 축. 셀프 호스팅 부흥은 클라우드 구독 경제의 대안 흐름으로, AI가 전환 비용을 낮추는 국면
- **관전**: ① 셀프 호스팅·홈랩 커뮤니티의 AI 도구 채택률 ② 클라우드 벤더 가격 압박 여부 ③ 선언적 인프라(NixOS 등) 표준화 가속

### 49차 갱신 분석: 로컬의 양면

1. **속도의 유혹과 품질의 대가**: 1번이 '더 빠른 토큰'을 위해 라우팅을 왜곡한다면, 2번은 '더 쉬운 유지보수'를 위해 AI를 통합 계층으로 씀 — 같은 로컬·자체 인프라 축에서 속도 최적화와 마찰 제거가 각각 화두로 떠오름
2. **검증 계층의 수요 증가**: 바이브 코딩 인프라(Strata)와 AI 통합 인프라(Renovate+AI)가 모두 "AI가 만들었으니 사람이 검증해야 한다"는 공통 조건 위에 있음 — [모델 59차](../models-overview.md) GPT-6.2 코스트 튜닝 논란과 같은 '관측 기반 검증' 화두의 도구 편

> 💡 **종합 교차 참조**: 31차 로컬-first 플랫폼(DGX Spark·IBM Bob)·34차 OpenCode·47차 로컬 AI 보급(Unsloth·Qwen 가이드)의 계보. [모델 59차](../models-overview.md) 관측 기반 모델 검증과 교차.

### 49차 갱신 요약
맞춤형 추론 엔진 폭증(Strata·rdna-boosts — 속도 왜곡 논란 포함)과 AI 코딩 에이전트가 되살린 셀프 호스팅 르네상스가 로컬 AI 인프라의 속도·마찰 양면을 동시에 기록한 49차다.

## 2026년 11월 50차 갱신: 로컬 LLM 공급망의 공격면 — 악성 GGUF 전수 스캔

### 1. Hugging Face 악성 GGUF 모델 5개 발견 — 챗 템플릿 포이즈닝·텐서 뒤 RAT ⭐⭐⭐

**출처**: [Malspark 보안 블로그](../../records/2026-11-29-gguf-malware-huggingface.md) (11/28 발행·11/29 수집, community, 교차 확인 1)

- **내용**: 2026-11-26 Hugging Face 공개 리포지토리 3,273,389개 전수 스캔에서 악성 GGUF 5개(2,428 다운로드) 발견. 챗 템플릿(Jinja2)에 사용자가 볼 수 없는 지시를 숨기거나, 로더가 읽지 않는 마지막 텐서 뒤에 Windows RAT "ollie"를 숨겨 템플릿이 활성화를 유도(Mir2k 캠페인). 오픈소스 gguf-radar가 템플릿·숨은 바이트를 실행 없이 탐지, 가중치 변경 없이 재구축. IoC·YARA·MITRE 매핑 공개
- **배치 (공급망 보안의 로컬 편)**: FakeGit(37차)·Anthropic OSS Scanner(39차)로 이어지는 에이전트 공급망 보안 축의 로컬 모델 파일편 — "모델 가중치는 그냥 데이터" 통념의 반례 실측. 47차 Unsloth 로컬 AI 가이드·49차 셀프 호스팅 르네상스의 사용자층이 곧 잠재 피해자
- **관전**: ① gguf-radar류 정적 검사의 표준 관문화(모델 배포 서명·검증 단계 요구) ② Hugging Face의 자체 스캔·게이트 정책 ③ 템플릿 인젝션이 리스팅(시스템 프롬프트 지시 규약)·MCP 스킬로의 확장

### 50차 갱신 분석: "로컬 = 안전" 등식의 붕괴
1. **파일이 곧 실행 채널**: GGUF의 챗 템플릿은 매 프롬프트에 자동 적용되는 지속적 명령 주입 채널 — 텐서 뒤 페이로드는 로그·백신의 사각지대. 33차 Codex CLI 상주 데몬·36차 OpenCode 키 노출과 같은 '무엇이 언제 실행되는가' 통제권 축의 파일 편
2. **검증 도구의 선제 시장**: 공격 발견과 동시에 무가중치 변경 검증 도구가 공개 — 39차 발견-수정 루프가 로컬 모델 배포 파이프라인으로 복제됨

> 💡 **종합 교차 참조**: 37차 FakeGit(추천 경로 공격면)·39차 OSS Scanner·29차 계약 대조표의 공급망 보안 계보. [산업 위키](../industry-trends.md) ④축 신뢰·규제와 교차, 로컬 AI 사용자층은 47차 Unsloth·49차 셀프 호스팅.

### 50차 갱신 요약
Hugging Face 전수 스캔으로 드러난 악성 GGUF 5개 — 챗 템플릿 포이즈닝과 숨은 RAT가 "로컬 모델 = 안전" 등식을 무너뜨리고, gguf-radar류 검증 도구가 공급망 보안의 새 관문으로 제시된 50차다.

---

## 2026년 12월 51차 갱신: 에이전트가 문서 안으로 들어가다 — AWS Quick Docs·Sheets·Slides

### 1. AWS Quick에 AI 네이티브 생산성 앱군 추가 — MS·구글에 정면 도전 ⭐⭐⭐

**출처**: [TechCrunch](../../records/2026-12-01-aws-quick-docs-sheets-slides.md) (11/30 발행·12/1 수집, major-media, 교차 확인 2, 중복 record 2건 병합)

- **내용**: 에이전틱 AI 워크스페이스 AWS Quick에 Quick Docs·Quick Sheets·Quick Slides 추가. 핵심은 에이전트의 능동적 역할 — 정보 갱신·댓글·피드백 응답·파일 안에서 직접 추적 변경(tracked changes) 수행. 에이전트마다 자체 커서가 있어 직원이 AI가 어디서 작업 중인지 볼 수 있고, 개인화된 맥락(프로젝트·대화·과거 결정)을 파일로 가져오며, 동료 댓글·고객 이메일·속기 등 진행 중 작업에 영향을 주는 새 정보를 감지해 초안 수정 제안. Quick Docs는 12월 프리뷰, Sheets·Slides는 2027년 1월, 월 사용자당 $20부터. 과거 WorkDocs 실패의 재도전
- **배치 (협업 계층의 AI 네이티브 재정의)**: 28차 Ando(에이전트가 팀원으로 채널 입장)·35차 Claude Code 리뷰 재편이 보여준 '에이전트의 산출물 계층'이 사무 문서로 확장 — AI가 '도구를 쓰는' 수준을 넘어 커서를 움직이며 사람 옆에서 작업하는 구조. OpenAI(ChatGPT Space·Pages)·Anthropic(Claude Docs·Slides)에 이어 빅테크 4+2강이 모두 AI 네이티브 생산성에 진입한 첫 정렬 국면
- **관전**: ① 추적 변경·에이전트 커서의 감사 가능성(28차 Whiteboard '결정 궤적 감사'와의 병합) ② MS·구글의 대응 속도 ③ '에이전트가 파일을 고친다'는 상호작용이 실무 채택에서 받아들여지는지

### 51차 갱신 분석: 산출물 계층의 최후 전선
1. **문서 = 마지막 협업 경계**: 브라우저·터미널·채널에 이어 문서가 에이전트의 실행 영역으로 편입 — 커서·추적 변경이라는 '인간 검증 장치'를 내장한 채로
2. **개인화된 맥락의 파일 이식**: 프로젝트·대화·과거 결정을 파일로 가져온다는 설계는 38차 Claude Duet의 '개인 맥락 상시 에이전트'가 도구 제품으로 구체화된 편

> 💡 **종합 교차 참조**: 28차 Ando·Whiteboard·35차 Claude Code 리뷰·38차 Duet의 협업·산출물 계층 계보. [산업 위키](../industry-trends.md) ①축 모델·플랫폼 경쟁의 생산성 앱 편, [모델 위키](../models-overview.md) 61차 Anthropic 사전학습 연기 국면과 시기적 교차.

### 51차 갱신 요약
AWS Quick Docs·Sheets·Slides — 자체 커서와 추적 변경을 가진 에이전트가 문서 안으로 들어가며, 생산성 시장이 AI 네이티브 재편의 최후 전선으로 진입했음을 기록한 51차다.

---

## 2026년 12월 52차 갱신: Dots, 유료 구독 일반층으로 — 실행형 개인 비서의 배포 확장

### 1. OpenAI Dots, ChatGPT Plus 확대 배포 — 1만 플러그인·지갑 결제·자체 이메일 주소 예정 ⭐⭐⭐⭐

**출처**: [TechCrunch](../../records/2026-12-03-openai-dots-agent-chatgpt-plus.md) (12/2 발행·12/3 수집, major-media, 교차 확인 2)

- **내용**: Dots 에이전트를 ChatGPT Plus 구독자(EEA·영국·스위스 포함)에게 개방. 자체 가상 컴퓨터에서 태스크를 비동기 실행하며, 지금까지의 ChatGPT·Codex 대화 맥락으로 사용자 선호를 기억. Slack·Google Drive·Gmail·OpenTable·Figma·Atlassian·Instacart 등 1만 개 이상 플러그인 사용. 활동 화면에서 진행 중 작업 확인·중단, 1Password류 비밀번호 관리자로 대신 로그인, 미국 Plus는 지갑(Wallet) 기능으로 Dots의 직접 구매 허용. 곧 자체 이메일 주소를 갖고 메일 읽기·일정 관리·회의 참석 예정. ChatGPT 주간 활성 12억·유료 구독 1억 명
- **배치 (소비자 에이전트의 배포층 경쟁)**: 44차 Gemini Tasks 무료 확대·42차 ChatGPT 월렛에 이어 "대신 사고 대신 사는" 개인 비서가 유료 일반층으로 확장된 편. 플러그인·지갑·이메일 주소를 갖춘 배포층 경쟁이 Meta Muse 등과의 승부척. 에이전트 하네스(가상 컴퓨터·비동기 실행)와 제품 수준 개인화의 결합은 24차 Dots 전용 클라우드 머신(frameworks)의 소비자 완성편
- **관전**: ① 지갑 결제의 거래 수수료 기반 수익화 실측 ② 12억 사용자 배포 규모가 에이전트 표준 경쟁에 미치는 기본값 효과 ③ 자체 이메일 주소·회의 참석 기능의 실제 출시와 수용

### 52차 갱신 분석: 배포가 곧 표준이다
1. **기억의 제품 수준 이식**: 개인화가 모델이 아니라 제품(대화·Codex 맥락 통합)에서 구현 — 38차 Claude Duet·51차 AWS Quick의 개인화 맥락 파일 이식과 같은 축의 소비자 편
2. **12억 MAU의 플랫폼 힘**: 에이전트 플러그인·지갑 표준 경쟁에서 배포 규모가 사실상 표준을 정하는 국면 — [산업 위키](../industry-trends.md) ①축 모델·플랫폼 경쟁과 교차

> 💡 **종합 교차 참조**: 42차 월렛·44차 Gemini Tasks의 소비자 비서 계보, [frameworks 24차](../frameworks-overview.md) Dots 상시 가동·32차 구글 Workspace MCP 관문과 교차(플러그인 접근의 양극), [모델 위키](../models-overview.md) 62차 Amazon Ergo 오픈웨이트와 같은 주 세트.

### 52차 갱신 요약
OpenAI Dots의 Plus 확대 — 1만 플러그인·지갑 결제·자체 이메일 주소 예정을 앞세운 실행형 개인 비서가 유료 일반층에 도달하며, 소비자 에이전트 경쟁이 배포층(플러그인·지갑·이메일) 확장 전으로 이동했음을 기록한 52차다.

## 2026년 12월 53차 갱신: Dots의 배포 완결 — 비밀번호 관리자·지갑·자체 이메일로 이어지는 소비자 에이전트

### 1. OpenAI Dots, ChatGPT Plus 전면 확대 — 1만 플러그인·지갑 구매·자체 이메일 주소 예정 ⭐⭐⭐⭐ (52차 후속 정리)

**출처**: [TechCrunch](../../records/2026-12-03-openai-dots-agent-chatgpt-plus.md) (12/2 발행·12/3 수집, major-media, 교차 확인 2) — 52차 기록의 배포 확대 내용을 정리·보강하는 갱신.

- **내용**: Dots 에이전트가 ChatGPT Plus 구독자 전반(EEA·영국·스위스 포함)에 개방됐다. 자체 가상 컴퓨터에서 태스크를 비동기 실행하며 ChatGPT·Codex 대화 맥락으로 사용자 선호를 기억하고, Slack·Google Drive·Gmail·OpenTable·Figma·Atlassian·Instacart 등 1만 개 이상 플러그인을 사용한다. 활동 화면에서 진행 중 작업 확인·중단이 가능하고, 1Password류 비밀번호 관리자 접근으로 대신 로그인하며, 미국 Plus 구독자는 지갑(Wallet) 기능으로 Dots의 직접 구매를 허용할 수 있다. 자체 이메일 주소를 갖고 메일 읽기·일정 관리·회의 참석까지 계획. ChatGPT 주간 활성 12억·유료 구독 1억 명
- **배치 (소비자 에이전트의 배포층 경쟁)**: 52차가 기록한 배포 확대가 본 갱신에서 완결형으로 정리됐다 — 1Password류 비밀번호 관리자 접근(48차 Claude Ship의 승인 위임과 대칭)·지갑 구매(42차 월렛)·자체 이메일 주소·회의 참석까지, '대신 사고 대신 사는' 개인 비서의 권한·실행·소통 3계층이 모두 갖춰졌다. Meta Muse 등과의 경쟁이 모델이 아니라 배포층(플러그인·지갑·이메일 주소) 확장 경쟁으로 옮겨간 국면
- **관전**: ① 지갑 결제의 거래 수수료 기반 수익화 실측 ② 12억 사용자 배포 규모가 에이전트 표준 경쟁에서 기본값을 정하는 효과 ③ 자체 이메일 주소·회의 참석의 실제 출시와 수용

### 53차 갱신 분석: 배포가 곧 표준이다
1. **기억의 제품 수준 이식**: 개인화가 모델이 아니라 제품(대화·Codex 맥락 통합)에서 구현 — 51차 AWS Quick의 개인화 맥락 파일 이식과 같은 축의 소비자 편
2. **12억 MAU의 플랫폼 힘**: 에이전트 플러그인·지갑 표준 경쟁에서 배포 규모가 사실상 표준을 정하는 국면 — [산업 위키](../industry-trends.md) ①축 모델·플랫폼 경쟁과 교차

> 💡 **종합 교차 참조**: 52차 Dots 본편, 42차 월렛·44차 Gemini Tasks의 소비자 비서 계보, [frameworks 24차](../frameworks-overview.md) Dots 전용 클라우드 머신·32차 구글 Workspace MCP 관문과 교차(플러그인 접근의 양극), [모델 위키](../models-overview.md) 62차 Amazon Ergo 오픈웨이트와 같은 주 세트.

### 53차 갱신 요약
OpenAI Dots의 Plus 전면 확대 — 1만 플러그인·지갑 구매·비밀번호 관리자·자체 이메일 주소까지 갖춘 실행형 개인 비서가 유료 일반층에 도달하며, 소비자 에이전트 경쟁이 배포층 확장 전으로 완전히 이동했음을 정리한 53차다.

## 2026년 12월 54차 갱신: 코딩 에이전트의 오케스트레이션 전환과 평가 방법론의 무료 교육화

53차 Dots의 배포 완결에 이어, 54차는 코딩 도구 축이 '어떤 모델을 쓰느냐'에서 '어떻게 조합하느냐'로 승부처를 옮기고, 평가 능력이 무료 교육으로 대중화되는 갱신이다.

### 1. GitHub Copilot Fusion GA — 턴마다 모델·워크플로·추론 강도를 스스로 정하는 다중 모델 오케스트레이션 ⭐⭐⭐⭐⭐

**출처**: [GitHub Blog](../../records/2026-12-09-github-copilot-fusion.md) (12/8 발행·12/9 수집, official, 교차 확인 3)

- **내용**: Copilot Fusion 전 플랜 일반 공개. 매 턴마다 모델 선택·협업 방식·추론 깊이를 스스로 계획하며, 표준·하이·맥스 세 노력 수준 제공. '캐스케이드'는 경량 모델 시도 → 읽기 전용 심판 모델이 1~5점 채점 → 3점 미만이면 강한 모델에 수리 위임. Artificial Analysis 코딩 에이전트 인덱스 1위(Opus 5.5 대비 과제당 약 1/3 비용), Terminal-Bench 4.1 71.2% 해결률(비용 57~88% 절감)
- **배치 (다중 모델 오케스트레이션의 상용화)**: Project HydraFusion 연구의 상용화 결과물로, 49차 포크형 추론 엔진 최적화·51차 Mythos/Fable의 이원화와 다른 축 — '모델 선택'이 아니라 '턴 단위 워크플로 플래닝'이 비용-성능 프런티어를 만든다. LLM-as-judge를 라우팅 비용 절감에 쓴 캐스케이드 구조는 35차 다수 에이전트 탐색+투표 검증과 같은 판단 분업 계열
- **업계 영향**: 코딩 에이전트 비용이 1/3이면 개발 도구 예산 구조 자체가 바뀐다 — [산업 위키](../industry-trends.md) OpenRouter State of AI 2026의 '에이전트 토큰 79%'·캐싱 최적화 논의와 직결
- **관전**: ① 캐스케이드 심판 임계값(3점)의 튜닝 생태계 ② 라이벌(Cursor·OpenCode 등)의 오케스트레이션 대응 ③ Artificial Analysis 인덱스의 재현 검증

### 2. Google·Kaggle '5-Day AI Evaluation Intensive' — 에이전트 평가 방법론의 무료 대중화 ⭐⭐⭐ (이월 처리)

**출처**: [Google Blog](../../records/2026-12-08-google-kaggle-ai-evaluation-intensive.md) (12/7 발행·12/8 수집, official, 교차 확인 1)

- **내용**: 2027년 1월 25~29일 무료 5일 집중과정. "바이브 체크에서 재현 가능한 평가로"를 목표로, 배포된 에이전트가 실제로 잘 작동하는지 측정하는 eval을 만드는 법을 다룬다. 모델·프레임워크 중립적 구성, Kaggle 공개 벤치마크 사례 연구·코드랩 포함
- **배치 (검증 축의 교육화)**: 24차 Google Mantis·35차 Claude Code 리뷰 재편으로 이어진 '기능에서 검증으로' 이동의 교육 편 — 평가 능력이 팀 채택 결정 기준이 될 가능성. 200만 학습자 Kaggle 채널이 eval 인프라 표준화(LM Arena·METR)와 맞물림
- **관전**: ① 과정 완료자가 만드는 벤치마크 자산의 축적 ② 평가 인재 시장의 변화 ③ 과정 콘텐츠의 후속 공개 여부

### 54차 갱신 분석: 조합과 검증이 새 승부처
1. **비용 구조의 재정의**: 단일 모델 선택이 아닌 턴 단위 오케스트레이션이 비용을 1/3으로 끌어내림 — 캐싱·컨텍스트 압축과 함께 에이전트 단위경제성의 3번째 지렛대
2. **평가의 민주화**: 검증 인프라가 상품(Mantis)에서 교육(Kaggle 과정)으로 하강 — 29차 조달 기준표류 '누가 검증하는가'가 팀 단위 역량으로 분산

> 💡 **종합 교차 참조**: Copilot Fusion은 [산업 동향](../industry-trends.md) OpenRouter 토큰 경제·[모델 위키](../models-overview.md) 52차 Gemini for healthcare류 버티컬과 '과제 특화 라우팅' 축으로 교차. Kaggle 과정은 24차 Mantis·35차 리뷰 재편·[산업 74차](../industry-trends.md) Goldman AI 노동의 검증 역량 축.

### 54차 갱신 요약
Copilot Fusion GA(턴 단위 다중 모델 오케스트레이션·과제당 1/3 비용)와 Kaggle AI 평가 집중과정(무료·200만 학습자 채널)이 같은 주에 나오며, 코딩 도구의 경쟁이 모델에서 조합·검증으로 이동한 54차다.

## 2026년 12월 55차 갱신: 서브에이전트의 상식화와 모델 유통의 경계 실험 — Workspace 'Minis'와 제3자 코딩 에이전트 파일럿

54차가 코딩 도구의 오케스트레이션 전환이라면, 55차는 서브에이전트가 기업 플랫폼의 기본 단위로 내려앉고(Minis), 프런티어 모델이 자사 하네스 밖 제3자 에이전트 안으로 유통 경계를 확장하는(Google AI Ultra 파일럿) 갱신이다.

### 1. Google Workspace 'Minis' — 블롭 형태 서브에이전트가 기업용 Gemini에 상륙 ⭐⭐⭐⭐

**출처**: [Google](../../records/2026-12-10-gemini-minis-workspace.md) (12/9 발행·12/10 수집)

- **내용**: 기업용 Gemini 대규모 개편. 'Minis'는 Workspace 앱 안에서 사용자 프롬프트로 위임된 작업을 수행하는 서브에이전트로 전용 이메일 주소와 Google Drive 계정까지 부여받음
- **배치 (에이전트의 계정·자산 부여)**: 46차 구글 통합 에이전트(Workspace 계정·감사 추적·지출 한도)의 조직 하부 구조 확장 — 서브에이전트 단위로 내려온 첫 상용화. 28차 Ando(에이전트가 팀원으로 채널 입장)·53차 Dots(소비자 편)에 이어 기업 편의 '에이전트가 자기 계정을 가진다' 계열 완성. 27차 AGENTS.md·Cua CUA-S1의 지시·판단 분업과 같은 다층화 흐름
- **관전**: ① Minis 생성·회수의 관리 콘솔(가계정 남발·스팸 채널 리스크) ② 서브에이전트 간 오케스트레이션의 가시성 ③ 54차 Copilot Fusion류 턴 단위 오케스트레이션과의 통합 여부

### 2. Google AI Ultra — Gemini 4를 제3자 코딩 에이전트(Amp·OpenClaw·OpenCode) 안으로 ⭐⭐⭐

**출처**: [Google](../../records/2026-12-10-google-ai-ultra-coding-agents-pilot.md) (12/9 발행·12/10 수집)

- **내용**: AI Ultra 구독자가 Gemini 4 모델을 Amp, OpenClaw, OpenCode 등 제3자 코딩 에이전트 안에서 직접 사용하는 파일럿. 별도 월간 허용량 제공, 2027년 1월 9일까지 진행
- **배치 (모델 유통 경계의 확장)**: 프런티어 모델이 자사 앱 우선(walled garden)에서 구독권을 들고 제3자 하네스로 나가는 실험 — 53차 월마트 Agent Gateway의 '개방+통제'와 동형의 제3 가격. 34차 OpenCode 2.0(상주 서버·코드 모드)·[산업 75차](../industry-trends.md) OpenRouter '에이전트 토큰 79%'와 직결 — 모델 소비의 주체가 하네스 소유자에서 구독자로 이동하는 첫 메이저 사례
- **관전**: ① 파일럿 후 정식 전환 시 별도 허용량의 가격 구조 ② OpenAI·Anthropic의 대응(구독 전반 유통) ③ 제3자 하네스에서의 남용·과금 폭주 방지 설계

### 55차 갱신 분석: 에이전트의 '기본 단위'와 유통의 개방

1. **서브에이전트 상식화(Minis)**: 에이전트가 앱이 아니라 프롬프트로 찍어내는 작업 단위가 됨 — 관리·비용·보안의 단위가 계정에서 서브에이전트로 내려옴
2. **모델 유통의 제3 가격(Ultra 파일럿)**: 하네스와 모델의 소유가 분리되며 '구독 인증으로 모델만 빌려주기'가 실측됨 — OpenRouter 79% 시대의 유통 구조 실험

> 💡 **종합 교차 참조**: Minis는 46차 통합 에이전트·28차 Ando·[산업 75차](../industry-trends.md) Microsoft RSI·neuralese 경고(에이전트 관리 단위 급증의 통제 함의). Ultra 파일럿은 34차 OpenCode·[산업 75차](../industry-trends.md) OpenRouter 250조·54차 Copilot Fusion의 단위경제성 축.

### 55차 갱신 요약
Workspace 서브에이전트 Minis(전용 이메일·Drive 계정 부여)와 Google AI Ultra의 제3자 코딩 에이전트 파일럿(Amp·OpenClaw·OpenCode에서 Gemini 4 직접 사용)이, 서브에이전트 상식화와 모델 유통 개방을 동시에 여는 55차다.

## 2026년 12월 56차 갱신: 브라우저의 능동형 비서와 검증의 공용 검문소 — Gemini Chrome 스킬 자동 적용, SynthID Detector C2PA 통합

### 1. Gemini in Chrome — 저장 스킬의 자동 적용·대화형 생성·참조 파일 첨부 ⭐⭐⭐⭐

재사용 가능한 지시 묶음(스킬)을 관련 웹페이지·작업에 자동 적용, 대화로 스킬 생성, 참조 파일 첨부(체크리스트·스타일 가이드 대조·탭 묶음 브리프)가 가능해짐. 스킬마다 자동 사용 on/off 가능, 전 지역·언어 데스크톱 순차 배포.

**출처**: [TechCrunch](../../records/2026-12-11-gemini-chrome-auto-skills.md) (12/10 발행·12/11 수집, 교차 확인 2)

### 2. SynthID Detector — C2PA Content Credentials와 파트너 워터마크 일괄 검사, Verify AI API GA ⭐⭐⭐⭐

이미지·영상·오디오 업로드에서 SynthID 워터마크(OpenAI·NVIDIA·Kakao·Apple·신규 HeyGen)와 C2PA를 한 곳에서 확인. Google Cloud Verify AI API(이미지)도 GA. 여러 회사의 출처 표시를 검증하는 공통 검문소.

**출처**: [Google 공식 블로그](../../records/2026-12-11-synthid-detector-c2pa-update.md) (12/10 발행·12/11 수집, official)

### 3. Instinct — Google Messages 진입, RCS 지원으로 양쪽 기본 메시징 앱 상륙 ⭐⭐⭐

100억 달러 평가액 에이전트 스타트업이 iMessage·WhatsApp·SMS·Telegram에 이어 Google Messages(RCS)까지 확보 — 미국 하루 10억 통+ 앱 진입. 계정·작업·기억은 앱 간 유지. "소비자가 이미 쓰는 앵 안으로" 유통 전략.

**출처**: [TechCrunch](../../records/2026-12-11-instinct-ai-agent-google-messages-rcs.md) (12/10 발행·12/11 수집, 교차 확인 2)

### 56차 갱신 분석: 접점의 자율화와 검증의 표준화

1. **능동형 비서(1번)**: 브라우저 AI가 요청 대기형에서 상황 판단형으로 — 38차 Claude Duet 능동형(push)의 소비자·브라우저 편
2. **공용 검증 인프라(2번)**: 경쟁사 워터마크를 한 도구에서 검사 — 도구 생태계의 드물게 협력적인 층위
3. **유통의 완결(3번)**: 39차 SMS·iMessage 소비자 에이전트 경쟁이 RCS로 마지막 대형 채널 확보

> 💡 **종합 교차 참조**: 1번은 [산업 75차](../industry-trends.md) OpenRouter 에이전트 토큰 79%의 접점 확산·55차 Minis 스킬화의 후속. 2번은 [산업 44차](../industry-trends.md) textGrain·OpenAI EU 워터마크 축의 검증 편. 3번은 39차 소비자 에이전트 가격 기준선의 채널 후속.

### 56차 갱신 요약
Gemini Chrome 스킬 자동 적용(능동형 브라우저 비서), SynthID Detector의 C2PA·파트너 워터마크 통합 검증, Instinct의 RCS 진입이 접점·검증·유통 3계층을 동시에 확장하는 56차다.
