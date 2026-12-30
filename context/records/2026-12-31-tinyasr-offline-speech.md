# [주간 보충] Telegram TinyASR, 오프라인 음성인식 공개

## 메타데이터
- **원문 URL**: https://www.marktechpost.com/2026/12/29/telegram-tinyasr-apache-2-on-device-speech-recognition/
- **소스**: MarkTechPost
- **발행일**: 2026-12-29
- **수집일**: 2026-12-31
- **수집 구분**: 주간 보충
- **수집자**: 레노버
- **카테고리**: model
- **태그**: [AI, 에이전트, model]
- **소스 권위**: major-media
- **교차 확인**: 1
- **중요도**: ⭐⭐
- **신선도**: fresh

## 핵심 요약
> MarkTechPost는 Telegram의 TinyASR가 Apache 2.0으로 전환됐다고 보도했어요. 언어 팩은 30~38 MiB이며 휴대전화·노트북·브라우저에서 오프라인으로 작동한다고 설명해요.

## 번역 (한국어)

MarkTechPost에 따르면 Telegram은 TinyASR의 라이선스를 Apache 2.0으로 전환했다. 이 도구는 기기에서 음성을 문자로 바꾸는 라이브러리와 모델 모음이다.


보도는 75개 언어 및 문자 체계 변형을 지원한다고 설명한다. 언어 팩 다운로드 크기는 30~38 MiB로 제시됐다.


매체에 따르면 휴대전화와 노트북뿐 아니라 브라우저에서도 오프라인으로 실행할 수 있다. 원격 서버로 음성을 보내는 방식과 구별되는 배포 형태다.


## 왜 중요한가?
인터넷 연결 없이 음성을 문자로 바꾸는 앱을 만드는 데 도움이 될 수 있어요. 작은 언어 팩은 기기의 저장 공간 부담을 줄이는 선택지가 돼요.

## 심층 분석
아래는 수집자의 해석이며 성능 검증 결과가 아니다.

### 기술 의미
기기 내 음성인식은 네트워크 의존성을 줄이는 접근이다. 작은 다운로드 크기와 실제 메모리 사용량은 구분해야 한다. 언어별 인식 품질은 실제 녹음으로 검증할 필요가 있다.

### 업계 영향
음성 인터페이스를 갖춘 로컬 에이전트에 선택지가 늘어날 수 있다. 오프라인 실행은 연결이 불안정한 환경에서 유용할 가능성이 있다. 도입 시 배포 패키지의 라이선스와 지원 언어를 직접 확인해야 한다.

### 관련 프로젝트
- [원문 및 프로젝트 링크](https://www.marktechpost.com/2026/12/29/telegram-tinyasr-apache-2-on-device-speech-recognition/)

### 관련 뉴스
- [AI 추론 비용과 인프라](../records/2026-12-30-ai-inference-infrastructure-economics.md)

## 원문 발췌
> Telegram has moved TinyASR to Apache 2.0. TinyASR is an on-device speech recognition library and model collection from Telegram covering 75 languages and script variants. Each language pack is a 30 to 38 MiB download that runs offline on phones, laptops and browsers.

## 수집 노트
- **선정 이유**: 날짜가 확인된 전문 매체 RSS의 전체 본문으로 신규 도구·모델의 구체적 변화를 확인했다.
- **제외 후보**: Agent Harness·MCP 해설은 신규 발표보다 교육 성격이 강해 제외. Google 연말 회고는 기존 발표 재정리로 제외. XPeng 전망은 기존 기록과 중복.
- 중요도 산정: 기본 1 + major-media 1 = 2. 독립 원문 교차검증 및 반응 가산은 적용하지 않음.
- 본문 접근: 기사 web_fetch는 403. 동일 매체의 공개 RSS content:encoded 본문으로 확인했다.
