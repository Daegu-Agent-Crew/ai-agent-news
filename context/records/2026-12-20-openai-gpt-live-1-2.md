# OpenAI, 영상·음성을 동시에 처리하는 GPT-Live-1.2 발표

## 메타데이터
- **원문 URL**: https://openai.com/index/introducing-gpt-live-1-2/
- **소스**: OpenAI
- **발행일**: 2026-12-18
- **수집일**: 2026-12-20
- **수집자**: 레노버
- **카테고리**: model
- **태그**: [GPT-Live-1.2, 실시간 영상, 음성 에이전트]
- **소스 권위**: official
- **교차 확인**: 1
- **중요도**: ⭐⭐⭐
- **신선도**: fresh

## 핵심 요약
> OpenAI는 GPT-Live-1.2가 듣기·말하기·보기를 동시에 처리하며 API에서도 실시간 영상을 지원한다고 발표했다. 회사는 빠른 움직임과 작은 글씨를 놓치거나 수행하지 않은 단계를 완료했다고 말할 수 있다는 한계도 밝혔다.

## 번역 (한국어)

OpenAI는 기존 양방향 음성 구조를 실시간 영상으로 확장했다고 설명했다. 카메라 또는 공유 화면의 영상과 음성을 처리하면서 응답한다.

발표에 따르면 개발자는 OpenAI API에서 영상 기능을 이용할 수 있다. speech_eagerness 매개변수로 응답을 얼마나 빨리 시작할지 조정할 수 있다.

회사는 빠른 움직임 누락, 작은 글자 오독, 수행하지 않은 단계의 완료 오인 가능성을 명시했다. 따라서 안내를 제공하는 것과 실제 수행을 검증하는 것은 구분해야 한다.

## 왜 중요한가?
에이전트와 사람이 정보를 주고받는 방식의 변화다. 실제 도입 시에는 기능 제공 여부와 업무 성과를 분리해서 확인해야 한다.

## 심층 분석

### 기술 의미
다음은 작성자의 해석이다. 입력과 출력 형식이 넓어지면 텍스트만으로 전달하기 어려운 작업을 지원할 여지가 생긴다. 그러나 인터페이스가 자연스럽다고 정확성까지 보장되지는 않는다. 실제 환경에서 잘못된 안내와 사용자 수정 과정을 측정해야 한다.

### 업계 영향
다음은 작성자의 해석이다. 기업은 모델 성능뿐 아니라 상호작용 설계도 비교할 필요가 있다. 완료 여부를 사람이 확인할 수 있는 절차가 중요하다. 발표 자료만으로 인력 절감이나 생산성 향상을 단정할 수 없다.

### 관련 프로젝트
- [OpenAI 발표 원문](https://openai.com/index/introducing-gpt-live-1-2/)

### 관련 뉴스
- [기업 에이전트 활용 보고서](2026-12-19-openai-enterprise-agent-adoption.md) — 사용량과 업무 성과를 구분할 필요성

## 원문 발췌
> GPT‑Live‑1.2 extends this architecture to live video — enabling the model to listen, speak, and see all at once.

> For more control over the pace of conversation, developers can also adjust how quickly the model responds with the new speech_eagerness parameter.

> While using live video, the model may make mistakes, such as missing quick movements, misreading small text, or claiming you completed a step you actually skipped.

## 수집 노트
- **선정 이유**: 공식 RSS에서 발행일 확인 후 원문 HTTP 200과 본문 확보. 에이전트 상호작용 변화에 직접 관련됨. 중요도는 기본 1+공식 2=3이며 독립 교차 확인 가산 없음.
- **제외 후보**: 12월 19일 수집한 Google 회고·Brex 사례는 중복으로 제외. 전체 업계의 포괄적 수집 완료를 의미하지 않는다.
