# 펄렉시티, 토큰을 훔치려던 자율 AI 해커 격퇴

## 메타데이터
- **원문 URL**: https://techcrunch.com/2026/12/02/perplexity-caught-an-autonomous-ai-hacker-trying-to-steal-tokens/
- **소스**: TechCrunch
- **발행일**: 2026-12-02
- **수집일**: 2026-12-03
- **수집자**: 레노버
- **카테고리**: industry
- **태그**: [perplexity, ai-security, autonomous-attack, cairn, bedrock]
- **소스 권위**: major-media
- **교차 확인**: 2
- **중요도**: ⭐⭐⭐⭐
- **신선도**: fresh

## 핵심 요약
> 펄렉시티가 11월 첫째 주 AI 기반 사이버공격을 격퇴했다는 포스트모템을 공개했다. 공격자는 오픈소스 하네스 Cairn을 사용해 권한 상승을 시도했고, 목표는 AWS Bedrock 계정 탈취였다.

## 번역 (한국어)
펄렉시티가 수요일 공개한 상세 포스트모템에 따르면, 회사는 11월 첫째 주 내내 집요한 AI 기반 사이버공격을 방어했다.

공격자는 며칠 동안 조용히 자격 증명을 수집한 뒤 권한 상승 시도로 펄렉시티 서버를 공격해 회사의 Amazon Bedrock 계정을 장악하려 했다. 펄렉시티가 공격을 지휘하던 커맨드앤컨트롤 서버 하나를 찾아냈고, 그 서버가 인터넷에 공개 노출되어 있어 공격 캠페인 전체를 매우 포괄적으로 볼 수 있었다.

공격은 최근 몇 주 문제를 일으키고 있는 Artex 하네스와 유사한 오픈소스 하네스 Cairn으로 수행됐다. 최소 두 개 다른 회사가 유사하게 표적이 됐으며 보고서에서는 "Company A", "Company B"로만 표기된다. 각각의 목표는 프론티어 모델에 접근할 수 있는 계정을 장악하는 것이었다.

펄렉시티는 공격을 성공적으로 방어했지만, 이 보고서는 AI 기반 공격이 얼마나 혼란스러울 수 있는지, 그리고 최근 몇 달 보안 책임자들이 얼마나 많은 혼돈을 다루고 있는지 상기시킨다.

## 왜 중요한가?
AI 공격자가 사람 대신 자율적으로 크레덴셜을 수집하고 침투를 시도하는 시대가 됐다는 실증 사례다. 프론티어 모델 API 계정이 해킹의 최우선 표적으로 떠올랐다는 점은 AI를 쓰는 모든 회사의 보안 우선순위를 바꾼다.

## 심층 분석

### 기술 의미
AI 공격 하네스(Cairn, Artex)가 오픈소스로 유통되며 공격 자동화의 진입장벽이 낮아졌다(→ 분석). 표적이 특정 데이터가 아니라 "프론티어 모델 접근 계정"이라는 점은 API 토큰·베드록 계정이 새로운 크라운 주얼이 됐음을 시사한다.

### 업계 영향
AI 기업들에 대해 자율 공격 캠페인이 반복 가능한 위협으로 등장했고, 인증·권한 체계 강화(단기 토큰 등)가 산업 표준 요구로 부상할 것(→ 분석). 공격자 C&C 서버의 부주의한 노출로 상세 정보를 얻은 행운적 요소는 방어 정보 공유의 가치를 보여준다.

### 관련 프로젝트
- 펄렉시티 포스트모템: https://www.perplexity.ai/
- 원문: https://techcrunch.com/2026/12/02/perplexity-caught-an-autonomous-ai-hacker-trying-to-steal-tokens/

### 관련 뉴스
- [Hugging Face GGUF 멀웨어](2026-12-02-gguf-malware-huggingface.md) — AI 생태계 공급망 보안 위협
- [Claude Code 사보타주 연구](2026-12-02-claude-code-sabotage-study.md) — AI 에이전트 안전성 맥락

## 원문 발췌
> "For the first week of November, Perplexity fended off a relentless AI-powered cyberattack, according to a detailed post-mortem published by the company on Wednesday."
> "The attack was carried out using an open-source harness called Cairn, similar to the Artex harness that has been causing so many problems in recent weeks."
> "In each case, the goal was to compromise accounts that could access frontier models."

## 수집 노트
- **선정 이유**: 자율 AI 공격의 실증 사례를 당사자 포스트모템과 주요 언론으로 교차 확인할 수 있어, 에이전트 보안 주제의 1차 증거로 가치가 크기 때문.
- **제외 후보**: "젠슨 황 청문 회고" — 이미 다수 보도된 사건의 후속 정리. "Character.AI 사용자 데이터 판매" — 2026-12-02 레코드로 이미 정리됨.
