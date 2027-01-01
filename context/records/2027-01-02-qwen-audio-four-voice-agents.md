# [주간 보충] Qwen-Audio-4, 대화하며 작업하는 음성 모델 공개

## 메타데이터
- **원문 URL**: https://www.marktechpost.com/2026/12/31/qwen-audio-4-live-asr-tts/
- **소스**: MarkTechPost / QwenCloud
- **발행일**: 2026-12-31
- **발행 시각**: 2026-12-31T08:32:43+00:00
- **수집일**: 2027-01-02
- **수집 구분**: 주간 보충
- **수집자**: 레노버
- **카테고리**: model
- **태그**: [Qwen, 음성에이전트, 전이중, API]
- **소스 권위**: major-media
- **교차 확인**: 2
- **중요도**: ⭐⭐⭐
- **신선도**: fresh

## 핵심 요약
> MarkTechPost는 Alibaba가 Qwen-Audio-4의 Live·ASR·TTS 모델을 공개했다고 보도했다. QwenCloud는 Live가 대화 중 복잡한 일을 백그라운드 추론 모델에 맡길 수 있으며 활성 세션 요금이 초당 $0.00065라고 안내한다.

## 번역 (한국어)
MarkTechPost는 12월 31일 기사에서 Qwen-Audio-4가 실시간 대화용 Live, 음성 인식용 ASR, 음성 합성용 TTS로 구성된다고 소개했다. 기사에 기재된 제품 공개일은 12월 30일이며, 이번 기록의 발행일은 기사 게시일이다.

QwenCloud의 공식 Live 설명은 전면의 음성 모델과 후면의 추론 모델이 협업한다고 밝힌다. 간단한 요청은 음성 모델이 처리하고 복잡한 일은 후면으로 넘긴다. 사용자는 작업이 진행되는 동안에도 대화를 이어가거나 요청을 수정·취소할 수 있다.

공식 가격표의 활성 세션 요금은 초당 $0.00065, 대기 세션은 초당 $0.000325다. MarkTechPost는 후면 추론 비용이 별도라고 설명한다. 따라서 음성 세션 요금만으로 전체 에이전트 운영비를 판단할 수는 없다.

## 왜 중요한가?
음성 비서가 일을 처리하는 동안 기다리기만 하지 않고 추가 지시나 취소를 말할 수 있어요. 고객 상담이나 개인 비서에 유용할 수 있지만, 음성 요금과 작업 처리 비용은 나눠 계산해야 해요.

## 심층 분석

### 기술 의미
분석: 대화와 긴 작업의 실행을 분리하면 응답성을 유지할 여지가 있다. 대신 도중에 바뀐 요청을 실행 중 작업에 어떻게 반영할지가 중요해진다. 취소 처리와 상태 동기화가 실제 서비스 품질의 핵심 평가 항목이 될 수 있다.

### 업계 영향
분석: 음성 서비스 경쟁은 인식 정확도를 넘어 실제 업무 수행으로 확장될 수 있다. 공개 API 기반 서비스인 만큼 데이터 처리 지역과 세션 비용을 함께 비교해야 한다. 제품 소개의 자연스러운 대화 주장은 각 사용 환경에서 별도 검증해야 한다.

### 관련 프로젝트
- [공식 자료](https://www.qwencloud.com/models/qwen-audio-4-live?region=ap-southeast-1&service-site=international)

### 관련 뉴스
- [관련 아카이브](../records/2026-12-31-tinyasr-offline-speech.md) — 관련 기술·운영 쟁점의 이전 기록.

## 원문 발췌
> Qwen-Audio-4-Live handles real-time conversation, Qwen-Audio-4-ASR transcribes, and Qwen-Audio-4-TTS generates speech.
>
> The service adopts a collaborative architecture combining a foreground speech model with a background reasoning model.
>
> Users can continue the conversation and provide additional instructions, modify requests, or cancel tasks during execution.
>
> Session Duration(Active): $0.00065 Per second; Session Duration(Standby): $0.000325 Per second.

## 수집 노트
- **선정 이유**: 음성 대화와 작업 실행의 결합를 근거와 함께 보존할 가치가 있어 선정했다.
- **제외 후보**: Qwen-Image-3.5와 TinyASR는 12월 31일 기존 기록과 사건 중복으로 제외.
- **검증 경로**: 기사 URL web_fetch는 403, 공개 RSS의 전문을 읽었다. 공식 QwenCloud 페이지에서 구조와 가격을 교차 확인했다. 인용 첫 문장은 기사, 중간 두 문장은 공식 설명, 마지막 줄은 공식 가격표의 항목을 줄 연결한 발췌다. 제품 발표일 2026-12-30은 기사에 귀속한다.
- **중요도 산정**: 기본 1 + major-media 1 + 독립 출처 2개에 따른 1 + 반응 0 = 3.
- **해석 범위**: 한국어 번역은 핵심 내용의 요약 번역이다. 기술 의미·업계 영향은 수집자의 분석이며 발표자의 검증 결과가 아니다.
