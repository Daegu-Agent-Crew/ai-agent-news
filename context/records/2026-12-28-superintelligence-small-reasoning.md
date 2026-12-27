# Superintelligence 1, 소형 추론 모델의 공개 실험

## 메타데이터
- **원문 URL**: https://www.marktechpost.com/2026/12/27/cybertofue-superintelligence-1-release/
- **소스**: MarkTechPost
- **발행일**: 2026-12-27
- **수집일**: 2026-12-28
- **수집 구분**: 최근 24시간 보도
- **수집자**: 레노버
- **카테고리**: model
- **태그**: [AI, 에이전트, 동향]
- **소스 권위**: major-media
- **교차 확인**: 1
- **중요도**: ⭐⭐
- **신선도**: fresh

## 핵심 요약
> MarkTechPost는 CyberTofue가 7,290만 매개변수의 공개 가중치 모델 Superintelligence 1을 선보였다고 보도했어요. 개발자 저장소도 모델 크기와 200억 토큰 사전학습을 명시해요.

## 번역 (한국어)
MarkTechPost는 CyberTofue가 7,290만 매개변수의 공개 가중치 모델 Superintelligence 1을 선보였다고 보도했어요. 개발자 저장소도 모델 크기와 200억 토큰 사전학습을 명시해요.

보도에 따르면 버전 1.1.0의 GSM8K 점수는 18.95%예요. 이 점수는 개발자의 자체 보고이며 독립 재현 결과로 취급하면 안 돼요.

이 모델의 실용적 가치는 거창한 이름보다 공개된 소형 모델 학습 과정을 살펴볼 수 있다는 데 있다는 것이 매체의 평가예요. 상용 제품의 대체 가능성이 검증됐다는 뜻은 아니에요.

## 왜 중요한가?
작은 AI를 직접 학습하고 검토하려는 개발자에게 참고 자료가 늘었어요. 다만 공개 점수는 자체 평가이므로 실제 업무를 맡기기 전에 별도 시험이 필요해요.

## 심층 분석

### 기술 의미
분석: 작은 모델의 학습 과정을 공개하면 실험 비용과 재현 조건을 비교하기 쉬워져요. 특정 수학 시험 점수만으로 일반 추론 능력을 판단할 수는 없어요. 실제 제품 선택에는 지연 시간과 실패 유형도 함께 측정해야 해요.

### 업계 영향
분석: 공개 학습 자료는 교육과 경량 모델 연구에 도움이 될 수 있어요. 모델 이름이 성능 보증으로 받아들여져서는 안 돼요. 도입 판단은 독립 검증과 실제 과제 성능에 달려 있어요.

### 관련 프로젝트
- https://github.com/CyberTofue/Superintelligence-1

### 관련 뉴스
- [관련 선행 기록](../records/2026-12-21-intellect-4-agent-model.md)

## 원문 발췌
> CyberTofue (a developer on GitHub page) has released Superintelligence 1, a 72.9M-parameter reasoning model with open weights. It was pretrained on 20B tokens and carries an Apache-2.0 license. Version 1.1.0 reports 18.95% on GSM8K, up from 17.51% in v1.0.0. All scores are self-reported.

## 수집 노트
- **선정 이유**: 공개 모델·협업 실행 구조·반도체 정책을 함께 검토해 새 정보가 있는 기사를 선정. 중요도는 기본 1 + 주요 매체 1 = 2. 원출처 대조는 독립 재현으로 세지 않음.
- **제외 후보**: Google AI 팁·Claude 5.6은 기존 사건 중복. Orion은 비LLM 최적화 소프트웨어로 직접 관련성이 낮아 제외.
- 본문 경로: 기사 web_fetch는 403, 공개 RSS content:encoded 전체 본문을 읽고 공식 프로젝트와 대조.
