# [주간 보충] Agensh 1.5, 에이전트 교체로 협업 효율 개선

## 메타데이터
- **원문 URL**: https://www.marktechpost.com/2026/12/24/microsoft-agensh-1-5-multi-agent-harness/
- **소스**: MarkTechPost
- **발행일**: 2026-12-24
- **수집일**: 2026-12-28
- **수집 구분**: 주간 보충
- **수집자**: 레노버
- **카테고리**: framework
- **태그**: [AI, 에이전트, 동향]
- **소스 권위**: major-media
- **교차 확인**: 1
- **중요도**: ⭐⭐
- **신선도**: fresh

## 핵심 요약
> MarkTechPost는 Microsoft Research의 다중 에이전트 실행 틀 Agensh 1.5 공개를 보도했어요. 공식 프로젝트 설명은 중앙 지휘자 없이 협업하는 구조를 설명해요.

## 번역 (한국어)
MarkTechPost는 Microsoft Research의 다중 에이전트 실행 틀 Agensh 1.5 공개를 보도했어요. 공식 프로젝트 설명은 중앙 지휘자 없이 협업하는 구조를 설명해요.

공식 설명에 따르면 새 버전에서는 에이전트가 작업을 마치고 코드와 발견을 공유한 뒤 종료해요. 새 문맥의 에이전트가 그 자리를 이어받아 동시 실행 수를 유지해요.

연구팀은 ProgramBench의 어려운 다섯 과제로 단일 에이전트와 16개 팀을 비교했어요. 양쪽에 총 96 에이전트·시간을 주었고, 개발팀은 비용 대비 성능 개선을 보고했어요. 이는 제한된 과제의 자체 실험이며 모든 업무에서 비용이 줄어든다는 보장은 아니에요.

## 왜 중요한가?
AI 여러 개를 쓰는 것보다 작업과 지식을 어떻게 인계하는지가 중요하다는 사례예요. 긴 개발 작업의 비용을 줄일 가능성이 있지만, 짧은 업무에도 같은 효과가 나는지는 따로 확인해야 해요.

## 심층 분석

### 기술 의미
분석: 대화 문맥을 무한히 늘리는 대신 조직의 공유 상태에 지식을 남기는 접근이에요. 재시작이 유용하려면 인계 기록과 코드 통합이 정확해야 해요. 종료 판단이 잘못되면 필요한 맥락이 사라질 수 있어요.

### 업계 영향
분석: 협업 도구 경쟁은 모델 성능뿐 아니라 실행 구조로 확대될 수 있어요. 운영자는 팀 크기와 토큰 비용을 함께 비교해야 해요. 다섯 과제의 결과를 모든 개발 프로젝트에 일반화하기는 어려워요.

### 관련 프로젝트
- https://agens-harness.github.io/project/v1-5/

### 관련 뉴스
- [관련 선행 기록](../records/2026-10-26-microsoft-agensh-1024-agent-harness.md)

## 원문 발췌
> Agensh 1.0 [1] is a self-organized multi-agent organization harness without a central orchestrator. Once it has completed its claimed work or explicitly handed it over to a peer, it commits its code, publishes its durable findings to the shared context, and retires. A new agent with a fresh context then takes its place and starts from the organization’s current state.

## 수집 노트
- **선정 이유**: 공개 모델·협업 실행 구조·반도체 정책을 함께 검토해 새 정보가 있는 기사를 선정. 중요도는 기본 1 + 주요 매체 1 = 2. 원출처 대조는 독립 재현으로 세지 않음.
- **제외 후보**: Google AI 팁·Claude 5.6은 기존 사건 중복. Orion은 비LLM 최적화 소프트웨어로 직접 관련성이 낮아 제외.
- 본문 경로: 기사 web_fetch는 403, 공개 RSS content:encoded 전체 본문을 읽고 공식 프로젝트와 대조.
- 발췌 출처: 공식 프로젝트 페이지. 발행일은 보도 RSS pubDate 기준.
