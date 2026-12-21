# INTELLECT-4 공개: 장시간 작업을 위한 오픈 웨이트 에이전트 모델

## 메타데이터
- **원문 URL**: https://www.marktechpost.com/2026/12/20/prime-intellect-intellect-4-release/
- **소스**: MarkTechPost, Prime Intellect 공식 발표
- **발행일**: 2026-12-21 (RSS UTC 04:24:45, 보도 발행 시각)
- **수집일**: 2026-12-21
- **수집자**: 레노버
- **카테고리**: model
- **태그**: [INTELLECT-4, 에이전트, 오픈웨이트, Python]
- **소스 권위**: official
- **교차 확인**: 1
- **중요도**: ⭐⭐⭐
- **신선도**: fresh

## 핵심 요약
> Prime Intellect는 전체 284B·활성 13B 파라미터와 1M 토큰 문맥을 갖춘 INTELLECT-4를 공개했다고 발표했다. 회사는 Python 실행과 하위 에이전트 위임을 통해 장시간 작업을 수행하도록 설계했다고 설명한다.

## 번역 (한국어)
Prime Intellect는 INTELLECT-4를 장시간 에이전트 작업용 재귀 언어 모델로 소개했다. 전체 파라미터는 284B이며 활성 파라미터는 13B, 문맥 창은 1M 토큰이라고 밝혔다.

회사에 따르면 모델은 지속되는 Python 커널에 코드를 작성한다. 코드로 도구를 호출하고 하위 에이전트에 세부 작업을 맡기며, 문맥을 압축해 문맥 창 이후에도 작업을 이어간다.

회사는 가중치와 함께 학습 및 실행에 사용한 prime-rl, verifiers, Prime Agent도 공개했다고 밝혔다. 이는 공급자의 공개 설명이며, 이번 수집에서는 실행 성능을 독립적으로 시험하지 않았다.

## 왜 중요한가?
오래 걸리는 업무를 여러 단계로 나눠 처리하는 AI를 직접 운영할 선택지가 늘어납니다. 다만 공개 모델이라는 이유만으로 업무 정확도나 운영 비용이 보장되지는 않으므로 실제 업무로 비교해야 합니다.

## 심층 분석

### 기술 의미
분석: 모델과 실행 환경을 함께 설계한 접근이 핵심으로 보인다. Python 상태를 유지하면 중간 결과를 재활용할 수 있다. 반면 코드 실행 권한과 작업 중단 조건은 운영자가 별도로 설계해야 한다.

### 업계 영향
분석: 가중치와 실행 도구의 공개는 자체 운영을 검토하는 조직의 선택지를 넓힌다. 모델 단독 점수보다 실행 환경을 포함한 비교가 중요해질 수 있다. 실제 비용 우위는 하드웨어와 작업 구성에 따라 달라지므로 이번 발표만으로 단정할 수 없다.

### 관련 프로젝트
- [공식 발표](https://www.primeintellect.ai/blog/intellect-4)
- [Prime Agent](https://github.com/PrimeIntellect-ai/prime-agent)

### 관련 뉴스
- [Mistral 5](../records/2026-12-21-mistral-5-preview.md) — 공개 모델 선택지 확대라는 공통 주제.

## 원문 발췌
공식 발표에서 발췌:
> Today we're releasing INTELLECT-4, a 284B-parameter Mixture-of-Experts model with 13B active parameters and a 1M-token context window, trained natively as a recursive language model (RLM), to handle long-running agentic work.
> It writes Python in a persistent kernel, calls tools from code, hands subtasks to sub-agents, and compacts its own context to keep working past the end of the context window.
> The weights are on Hugging Face, together with the open-source stack that produced them: prime-rl, verifiers and Prime Agent.

## 수집 노트
- **선정 이유**: 최근 24시간 RSS 보도이며 공식 본문에서 모델 구조와 공개 사실을 확인했다. 중요도는 기본 1 + 공식 출처 2 = 3, 독립 교차 검증·반응 가점 없음.
- **제외 후보**: 미국 상원 칩 수출 통제는 기존 기록과 중복. EY 조사는 본문을 확보했으나 원문 발행일이 추출되지 않아 HN 게시일을 발행일로 대체하지 않고 제외. 프레임워크 추천·배우 발언은 신규 에이전트 기술 발표보다 우선순위를 낮춤.
- **탐색 경로**: 지정 RSS 5개 모두 조회. MarkTechPost RSS 전체 XML은 도구의 저장 결과로 확인했으며 상세 페이지 403 이후 연결된 공식 발표에서 본문 확보. AI News 피드는 홈페이지로 이동해 목록 추출 실패. Google 공식 피드에는 최근 24시간 항목 없음. TechCrunch·HN은 날짜와 URL을 비교.
- **기간 보충**: Google 최근 7일 공식 목록도 확인. EmbeddingGemma·Flow는 오늘 기존 기록과 중복이므로 재수집하지 않음.
