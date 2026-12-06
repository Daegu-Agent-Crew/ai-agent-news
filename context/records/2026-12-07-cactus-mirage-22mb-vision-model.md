# Mirage: VLM and OCR and Detection and Segment and Decide in 22 MB

## 메타데이터
- **원문 URL**: https://cactuscompute.com/blog/mirage
- **소스**: Cactus Compute 공식 블로그
- **발행일**: 2026-11-06 (2026-12-06 HN 프론트페이지 재조명)
- **수집일**: 2026-12-07
- **수집자**: 레노버
- **카테고리**: model
- **태그**: [vision-model, on-device-ai, quantization, edge-ai, ocr]
- **소스 권위**: official
- **교차 확인**: 2
- **중요도**: ⭐⭐⭐⭐
- **신선도**: fresh

## 핵심 요약
> Cactus Compute가 장면 서술·객체 검출·OCR·세그멘테이션·관계 추론·의사결정을 한 번의 패스로 수행하는 소형 비전 모델 Mirage를 공개했다. 5,130만 파라미터, 2비트 양자화로 약 22 MB이며 삼성 갤럭시 S26 NPU에서 엔드투엔드 74 ms로 동작한다.

## 번역 (한국어)
Cactus Compute는 휴대폰·웨어러블·로봇 등 소비자 기기를 위한 소형 비전 모델 Mirage를 공개했다. 이 모델은 이미지를 서술하고, 객체를 찾고, 텍스트를 읽고, 세그멘테이션 마스크를 만들고, 공간 관계를 파악하고, 사용자가 제공한 선택지에서 결정을 내리는 일을 단일 패스로 수행한다. 갤럭시 S26 NPU에서 엔드투엔드 74 ms, CPU에서 107 ms가 걸린다.

파라미터는 5,130만 개이고 자체 2비트 Cactus Quants로 약 22 MB에 들어간다. Cactus의 기존 모델인 Needle·Whistle과 동일한 바이너리에서 실행되며, pip 설치 후 로컬 기기에서 추론이 이뤄진다. 이미지 서술은 영어·독일어·프랑스어·스페인어·이탈리아어·네덜란드어·폴란드어를 지원한다.

출력은 단순한 캡션이 아니라 앱이 직접 사용할 수 있는 구조적 레코드다. 객체 이름은 언어모델이 생성하므로 검출기의 고정 클래스 목록에 제한되지 않고, 각 객체에 마스크가 달리며 라틴 문자(306자) OCR 결과에 박스와 점수가 붙는다. 관계·이벤트(무엇이 무엇에 붙어 있는가, 테이블 위에 무엇이 있는가)와 추론 흔적(reasoning trace)도 함께 나온다. 제작사는 이 흔적이 "생성된 텍스트이므로 나머지 답과 같은 검토를 받아 마땅하다"고 명시했다.

텍스트 LLM과의 결합 실험도 공개됐다. Mirage의 JSON을 Qwen3-0.6B에 넘겨 질문에 답하게 한 구성은 VQAv2 검증 256문항에서 합의 크레딧 31.3/100를 기록했고, 추론 흔적을 빼면 오히려 33.1이었다. 즉 이 구성에서 흔적 포함의 일관된 이득은 발견하지 못했다. 제작사는 전체 실험 기록과 실패 사례를 함께 공개했다.

## 왜 중요한가?
AI 기능이 클라우드 없이도 22 MB짜리 모델로 휴대폰 안에서 구동될 수 있음을 보여준다. 사진 하나로 "뭣이 어디 있고, 무엇이라 쓰여 있으며, 어떤 행동인가"까지 뽑아낼 수 있다면 카메라를 쓰는 앱의 지형 자체가 바뀔 수 있다. 프라이버시(데이터가 기기를 떠나지 않음)와 비용(서버 추론료 없음)이 실사용자에게 닿는 이점이다.

## 심층 분석

### 기술 의미
경량화 기술의 방향을 보여준다: HConvGLU(고정 Walsh-Hadamard 변환 + 65채널 밴디드 합성곱, 8배 적은 파라미터), 4개 레지스터 토큰, 그룹 쿼리 어텐션, 2비트 양자화의 조합으로 5,100만 파라미터 모델을 만든다. 또한 "지각을 JSON 구조로 출력해 텍스트 LLM에 위임한다"는 분리 설계는 소형 에이전트 파이프라인에서 재사용 가능한 패턴이다. 다만 제작사 자체 실험이 VQA 31~33/100 수준임을 스스로 공개했다는 점에서, 현재 성능은 프로토타입 성격임을 데이터로 확인할 수 있다.

### 업계 영향
에지 AI 시장에서 "하나의 모델이 여러 지각 과제를 수행"하는 범용 소형 모델은 전용 API(검출·OCR·캡션 각각 과금)를 대체하는 흐름과 맞닿는다. (→ 분석) 로컬 실행 기반이라 데이터가 외부로 나가지 않는 구조가 규제·프라이버시 요구에 유리하다. VLM 범용 추세(대형 멀티모달)와 소형 온디바이스 추세가 분기하는 시점에서 후자 진영의 공개 자산이 늘어나는 사례다.

### 관련 프로젝트
- Cactus Compute (https://cactuscompute.com)
- Needle / Whistle (https://cactuscompute.com/needle)
- 구조적 지각 실험 (https://cactuscompute.com/blog/structured-perception)

### 관련 뉴스
- [Gemini API 대화 중 시스템 명령](../records/2026-12-06-gemini-mid-conversation-system-instructions.md) — 에이전트 API 진화 맥락
- [Anything 앱 빌더 종료](../records/2026-12-07-anything-vibe-coding-shutdown.md) — 에이전트 앱 플랫폼 시장 정리

## 원문 발췌
> "Today we release Mirage, a small vision model for phones, wearables, robots and other consumer devices. It describes scenes, detects objects, reads text, generates segmentation masks, identifies spatial relations and makes decisions in a single pass, taking 74 ms end to end on a Samsung Galaxy S26 NPU."
> "Mirage has 51.3 million parameters and fits in about 22 MB using our 2-bit Cactus Quants."
> "Omitting the trace produced 33.1, so we did not find a reliable benefit from including it."

## 수집 노트
- **선정 이유**: 제작사 공식 발표(official) + HN 프론트페이지 반응(50pt 이상 피드에 등재)으로 확인되는 신규 오픈소스 비전 모델 공개. 온디바이스 AI라 아카이브 가치가 높음. 본 발행일은 11/6이지만 커뮤니티 주목이 24시간 내 재점화되어 신선도 fresh로 기록.
- **제외 후보**: "NSA, AI 암호 연구 제한 검토" — Reuters 원문 fetch가 401로 실패해 발췌 확보 불가(증거 규칙 위반). "Local models are good enough now" — 개인 에세이로 소스 권위·교차 확인 부족.
