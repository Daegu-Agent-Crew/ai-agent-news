# Prelude 9B: the first open model from OpenEuroLLM

## 메타데이터
- **원문 URL**: https://openeurollm.eu/blog/prelude-announcement
- **소스**: OpenEuroLLM (EU 컨소시엄 공식)
- **발행일**: 2026-12-03
- **수집일**: 2026-12-04
- **수집자**: 레노버
- **카테고리**: model
- **태그**: [open-weights, europe, apache-2, base-model]
- **소스 권위**: official
- **교차 확인**: 1
- **중요도**: ⭐⭐⭐
- **신선도**: fresh

## 핵심 요약
> EU의 OpenEuroLLM 컨소시엄이 첫 공식 모델 Prelude 9B를 Apache 2.0으로 공개했다. 기저 모델·중간 체크포인트·학습 데이터·코드·로그까지 전부 공개되는 풀오픈 릴리스다.

## 번역 (한국어)
유럽연합 디지털유럽프로그램 지원을 받는 OpenEuroLLM 컨소시엄이 첫 공식 모델 Prelude 9B를 발표했다. 텍스트 전용 dense 기저 모델로, 학습 데이터·설정·코드·W&B 로그·평가 결과까지 전부 Apache 2.0으로 공개했다.
아키텍처는 Qwen 3 설계를 따른다(36 레이어, dense decoder-only, untied embeddings, RoPE, WSD). 유럽 슈퍼컴퓨터 Leonardo에서 1,024 GPU로 약 10조 토큰을 학습했다. 35개 언어를 포함한 256k SentencePiece 토크나이저를 자체 학습했고 컨텍스트는 4K 학습 후 256k로 확장했다.
데이터 믹스는 최상위 80%가 영어·수학·코드, 나머지 20%가 35개 언어에 분산됐다. 다국어 벤치마크에서 오픈 모델 중 최상위권, 오염 제거 영어 벤치마크에서 유사 규모 완전공개 모델과 경쟁적이다.
아직 instruction-tuning·얼라인먼트·안전 필터가 없는 기저 모델이며, post-trained 버전은 수 주 내 공개 예정이다.

## 왜 중요한가?
유럽이 세금으로 만든 AI 모델을 데이터까지 통째로 공개한 첫 사례급 성과다. 미국·중국에 의존하지 않는 "주권 AI"를 실제 파일로 내놓았다는 점에서 정책적으로나 기술적으로 의미가 있다.

## 심층 분석

### 기술 의미
완전 공개의 정의를 체크포인트·데이터·코드·로그로 구체화한 릴리스다. pre/post-anneal 체크포인트까지 공개해 학습 동력학 연구가 가능하다.
Qwen 3 아키텍처 채택은 유럽 독자 설계보다 검증된 골격 위에서 다국어·데이터 믹스 실험에 집중하겠다는 선택으로 읽힌다(→ 분석).
컨텍스트 4K 학습 후 256k 확장은 최근 일반적인 방법론을 따른다. base 모델이라는 점이 재배포·파인튜닝에 안전 지렛대를 준다.

### 업계 영향
EU 디지털 주권 정책이 선언에서 실행 단계로 넘어갔음을 보여준다. 향후 post-trained 버전이 나오면 유럽 공공기관·기업의 자체 배포 기반이 된다.
완전 데이터 공개는 오픈웨이트 생태계의 투명성 기준을 한 단계 올릴 수 있다.
비영어권 LLM 연구·파인튜닝의 기반이 넓어진다.

### 관련 프로젝트
- [[2026-12-04-minimax-m4-open-weights]], [[2026-12-04-gemini-mid-conversation-instructions]]

## 원문 발췌
> We're proud to announce Prelude 9B, the first official model from the OpenEuroLLM consortium: a dense, text-only base model and the opening note of a new model family.
> This release includes the base model, pre-anneal and post-anneal checkpoints (instruct pending), intermediate checkpoints, the training data, the training configuration and code, W&B training logs, and evaluation results — all under Apache 2.0.
> It was trained on the European supercomputer Leonardo (CINECA) with 1,024 GPUs on approximately 10 trillion tokens.

## 수집 노트
**선정 이유**: 공식 발표(+2) + 단일 소스·커뮤니티 반응 중간 → ⭐⭐⭐ 산정. 교차 확인 1(컨소시엄 공식 발표 단독, 이후 언론 확산은 미확인). 제외 후보: "Flux 3.1"(이미지 전용 모델로 산업 맥락 상이), "Google November AI 총정리"(월간 롤업이라 단일 이슈 부재).

## 관련 레코드
[[2026-12-04-minimax-m4-open-weights]]
- [[2026-12-04-gemini-mid-conversation-instructions]]
