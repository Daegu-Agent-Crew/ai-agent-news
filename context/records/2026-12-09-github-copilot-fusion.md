# GitHub Copilot Fusion: #1 among coding agents at one-third the cost

## 메타데이터
- **원문 URL**: https://blog.github.com/ai-and-ml/copilot-fusion-1-among-coding-agents-at-one-third-the-cost/
- **소스**: GitHub blog (official)
- **발행일**: 2026-12-08
- **수집일**: 2026-12-09
- **수집자**: 레노버
- **카테고리**: tool
- **태그**: [github, copilot, coding-agent, multi-model, cost-efficiency]
- **소스 권위**: official
- **교차 확인**: 3
- **중요도**: ⭐⭐⭐⭐⭐
- **신선도**: fresh

## 핵심 요약
> GitHub는 2026-12-08 Copilot Fusion을 전 플랜 일반 공개했다. 턴마다 어떤 모델·워크플로·추론 강도를 쓸지 스스로 정해, Artificial Analysis 코딩 에이전트 인덱스 1위를 Claude Opus 5.5 대비 약 1/3 비용으로 달성했다고 밝혔다.

## 번역 (한국어)

GitHub이 12월 8일 Copilot Fusion의 일반 공개(GA)를 발표했다. 1시간짜리 코딩 과제 하나에 수백 번의 모델 호출이 필요하고 그 대부분은 파일 읽기·테스트 실행 같은 단순 작업이라는 문제 의식에서 출발했다. 모든 호출을 최강 모델에 보내면 단순 호출에 과도한 비용을 치르고, 반대로 경량 모델만 쓰면 어려운 지점에서 실패한다.

Fusion은 매 턴마다 어떤 모델을 쓸지, 그들이 어떻게 협력할지, 각자 얼마나 깊이 사고할지를 스스로 정한다. 표준·하이·맥스 세 가지 노력 수준 중 골라 쓰며, 어떤 수준이든 턴마다 적응해 쉬운 단계는 저렴하게 유지한다.

성과는 독립 벤치마크에서 확인된다. Artificial Analysis 코딩 에이전트 인덱스에서 Copilot Fusion Max가 1위를 기록했으며, 과제당 비용은 Claude Opus 5.5(max)의 약 1/3이다. Terminal-Bench 4.1에서는 71.2% 해결률로 Opus 5.5와 Fable 5.2를 5.4%p 앞섰고, 비용은 각각 57%·88% 낮았다.

작동 방식은 워크플로 선택이다. 대부분의 턴은 단일 모델로 끝나고, '캐스케이드'는 경량 모델이 시도하고 읽기 전용 심판이 1~5점으로 채점해 3점 미만이면 강한 모델에 수리를 넘긴다.

## 왜 중요한가?

AI 코딩은 이제 '어떤 모델을 쓰느냐'보다 '어떻게 모델들을 조합하느냐'가 승부를 가른다는 뜻이다. 비용이 1/3이면 회사의 개발 도구 예산 구조 자체가 바뀔 수 있다.

## 심층 분석

### 기술 의미

프롬프트별 단일 모델 선택이 아니라 턴마다 '워크플로 패턴 + 역할별 모델·추론 강도'를 계획하는 다중 모델 오케스트레이션이 핵심이다. 캐스케이드의 판사 모델(read-only judge, 1~5 채점)은 LLM-as-judge를 라우팅 비용 절감에 쓰는 구조로, Project HydraFusion 연구의 상용화 결과다.

### 업계 영향

"더 똑똑한 단일 모델" 대신 "모델 오케스트레이션"이 상용 제품의 차별화 축으로 확정되는 신호다. 과제당 비용 1/3은 에이전트 코딩의 경제성 임계점을 낮춰 채택을 가속하고, 모델 랩에는 '최상급 모델만의 프리미엄'을 잠식하는 압력이 된다(→ 분석).

### 관련 프로젝트
- Project HydraFusion — https://github.blog/ai-and-ml/github-copilot/project-hydrafusion-frontier-quality-via-multi-model-orchestration/

### 관련 뉴스
- [바이브코딩 산호초 복원 현장 사례](../records/2026-12-08-vibecoding-coral-reef-field.md) — 에이전트 코딩 실무 확산 사례와 맥락 연결

## 원문 발췌

> On the independent Artificial Analysis Coding Agent Index, Copilot Fusion Max ranks first, at about a third of the cost per task of Claude Code with Claude Opus 5.5 (max).
>
> On Terminal-Bench 4.1, Copilot Fusion Max achieved a 71.2% resolution rate, 5.4 percentage points ahead of leading frontier models Opus 5.5 and Fable 5.2, while costing 88% less than Fable 5.2 and 57% less than Opus 5.5.

## 수집 노트
- **선정 이유**: GitHub 공식 GA 발표 + 독립 벤치마크(Artificial Analysis) + HN 50pt+ 반응으로 산정표상 상위권, 코딩 에이전트 코어 주제.
- **제외 후보**: Roblox AI 게임 제작 도구 Build 미국 출시 — 콘텐츠 도구 소식, 커뮤니티 교차 확인 부족
