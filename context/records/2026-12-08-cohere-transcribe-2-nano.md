# Cohere, 오픈소스 전사(轉寫) 모델 'Transcribe 2' 공개 — 4.5억 파라미터 Nano 포함

## 메타데이터
- **원문 URL**: https://techcrunch.com/2026/12/07/cohere-updates-its-open-source-transcription-model-launches-a-nano-version/
- **소스**: TechCrunch
- **발행일**: 2026-12-07
- **수집일**: 2026-12-08
- **수집자**: 레노버
- **카테고리**: model
- **태그**: [cohere, transcribe-2, asr, speech-recognition, open-source, on-device, nano]
- **소스 권위**: official
- **교차 확인**: 3 (Cohere 공식 블로그, TechCrunch, HN 프론트페이지)
- **중요도**: ⭐⭐⭐⭐⭐ (1 + official 2 + 교차확인 3건 2 + HN 유의미 반응 1)
- **신선도**: fresh

## 핵심 요약
> Cohere가 전사(음성→텍스트) 모델 Transcribe 2를 공개했다. 기존과 같은 20억 파라미터 규모에서 단어 오류율(WER)을 낮췄고, 단어 단위 타임스탬프·자동 언어 감지를 추가했으며, 소비자 기기에서 돌아가는 4.5억 파라미터 Nano 버전도 함께 출시했다.

## 번역 (한국어)
캐나다 AI 기업 Cohere가 월요일(12월 7일) 전사 모델의 새 버전인 Transcribe 2를 출시했다. 전작보다 낮은 단어 오류율(WER)을 기록했으며, 4억 5천만 파라미터의 Nano 버전을 함께 내놓아 일반 소비자 기기에서도 구동 가능하다.

Cohere는 3월 14개 언어를 지원하는 첫 전사 모델을, 7월에는 아랍어 버전을 출시한 바 있다. Transcribe 2는 여전히 20억 파라미터 모델이지만 WER이 개선됐고, 단어 단위 타임스탬프와 자동 언어 감지 기능이 더해졌다. 'verbatim'과 'clean' 두 가지 모델 변형을 제공하며, clean 버전은 Superwhisper, Handy, TypeWhisper처럼 사용자가 자체 모델을 쓸 수 있는 받아쓰기 앱에 유용하다.

Cohere는 Transcribe 2가 HuggingFace OpenASR 리더보드에서 최상위 오픈 모델이며 ElevenLabs Scribe v3 같은 폐쇄 모델도 앞선다고 주장했다. 배경 소음, 원거리 음성, 에코 상황에서도 충분히 학습됐다고 밝혔다. 다만 이 수치는 Cohere의 자체 주장이며 독립 재현은 아직 확인되지 않았다.

오픈소스 음성 인식 모델 경쟁이 치열해지는 중이다. Nvidia는 10월 40개 언어를 지원하는 Nemotron Transcribe 3.5를, Google은 11월 Gemma 계열 온디바이스 모델을 AI Edge Gallery에 추가했다. TechCrunch는 오픈 전사 모델이 독점 모델과 경쟁력을 갖추면 개발자가 비용·성능·음성 데이터 처리 방식을 직접 통제할 수 있게 된다고 분석했다.

## 왜 중요한가?
음성 인식은 AI 비서·에이전트의 '귀'에 해당하는 기능이다. 이것이 무료 오픈소스로, 심지어 휴대폰 안에서만으로 쓸 수 있게 되면 음성 녹음·회의록·받아쓰기 앱의 가격이 크게 내려가고 음성 데이터가 회사 서버로 나가지 않아도 된다. 프라이버시와 비용이라는 두 장벽이 동시에 낮아지는 셈이다.

## 심층 분석

### 기술 의미
단어 단위 타임스탬프와 자동 언어 감지는 자막 생성·회의록 정렬 같은 실무 파이프라인에서 필수적인 기능으로, 전사 모델의 '사용성 격차'를 좁힌다. 450M Nano 모델은 온디바이스 실행을 전제로 한 설계로, 에이전트의 로컬 음성 입력 경로를 구성하는 부품이 될 수 있다. (→ 분석) Cohere의 OpenASR 리더보드 최상위 주장과 Scribe v3 비교는 벤치마크 조건에 따라 달라질 수 있어 독립 검증이 필요하다.

### 업계 영향
Nvidia, Google에 이어 Cohere가 오픈 전사 모델을 내놓으면서 음성 인식이 클라우드 API 독점에서 오픈웨이트 경쟁으로 이동하는 구도가 굳어지고 있다. (→ 분석) 받아쓰기·회의록 SaaS는 API 비용이 사라지는 환경에서 차별화 압박을 받을 것이며, 에이전트 프레임워크 입장에서는 음성 입력 채널을 셀프호스팅할 수 있는 선택지가 늘어난다.

### 관련 프로젝트
- [Cohere Transcribe 2 공식 발표](https://cohere.com/blog/transcribe-2)
- [CohereLabs Transcribe HuggingFace](https://huggingface.co/CohereLabs)

### 관련 뉴스
- [Cohere Embed 5 출시](2026-10-01-cohere-embed-5.md) — Cohere의 멀티모달 임베딩 모델
- [Cohere Parse 5 출시](2026-08-27-cohere-releases-parse-5-parse-v50-a-23b-vision-lan.md) — 문서 파싱 비전 언어 모델

## 원문 발췌
> "On Monday, Canadian AI company Cohere launched a new version of its transcription model called Transcribe 2 with a lower word error rate than its predecessor. It also launched a new Nano version of the model with 450 million parameters, which can run on consumer devices."
> "It also has a verbatim and clean model, with the latter being useful for dictation apps like Superwhisper, Handy, and TypeWhisper that allow users to use their own models."
> "Cohere said that the Transcribe 2 model was also adequately trained to handle background noise, far-field speech, and echo."

## 수집 노트
- **선정 이유**: 공식 발표(cohere.com)와 TechCrunch, HN 프론트페이지 3개 독립 소스에서 교차 확인되며, 오픈웨이트 음성 인식이 에이전트 스택의 실구성 요소로 자리 잡는 추세의 대표 사례라 아카이브 가치가 높다.
- **제외 후보**: Nvidia Nemotron Transcribe 3.5 재보도 — 10월 출시분의 후속 보도로 신규성 낮음. Cohere Embed 5 — 10월 1일 이미 아카이브 완료.
