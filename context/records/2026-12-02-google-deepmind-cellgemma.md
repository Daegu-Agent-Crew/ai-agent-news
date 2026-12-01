# Google DeepMind's CellGemma predicts cell responses for cancer research

## 메타데이터
- **원문 URL**: https://blog.google/innovation-and-ai/models-and-research/google-deepmind/cellgemma/
- **소스**: Google DeepMind 공식 블로그
- **발행일**: 2026-12-01
- **수집일**: 2026-12-02
- **수집자**: 레노버
- **카테고리**: model
- **태그**: [GoogleDeepMind, CellGemma, 생물학, 의약연구, 오픈모델]
- **소스 권위**: official
- **교차 확인**: 1
- **중요도**: ⭐⭐
- **신선도**: fresh

## 핵심 요약
> Google DeepMind가 세포 반응 예측 오픈 모델 CellGemma를 발표했다. 5억 6,400만 세포 상태로 훈련됐으며, CAR T 면역치료에 저항하던 종양 세포를 감작하는 후보 약물을 찾아 실험실에서 검증했다.

## 번역 (한국어)
Google DeepMind는 세포가 후보 치료제에 어떻게 반응하는지 예측하는 차세대 오픈 파운데이션 모델 CellGemma를 소개했다. 약물 하나가 세포 안에서 일으키는 연쇄 반응과 세포 유형에 따른 맥락 의존성 때문에 어떤 약물·유전자 표적을 우선할지 정할 신뢰 방법이 없었다. CellGemma는 수천 개의 약물·유전자 표적을 가상으로 스크리닝해 유망 전략을 우선순위화한다.

Gemma 4 E4B 아키텍처 기반으로, 고가 클라우드 클러스터 없이 단일 워크스테이션 GPU에서 대규모 가상 스크리닝을 돌릴 수 있다. 5억 6,400만 세포 상태로 훈련돼 소분자 약물, 사이토카인, CRISPR 유전자 교란, 실제 환자 종양 데이터 등 4개 유형의 개입에 대한 세포 반응을 예측한다.

작년 27B 모델의 6분의 1 크기지만 단순 통계 평균보다 약 50% 더 많은 진짜 생물학적 신호를 잡아낸다. 약 2만 개 인간 유전자마다 전용 토큰을 배정해 유전자를 쪼개지 않고 온전히 읽고, '세포 문장'으로 세포를 표현한다. 32개 벤치마크 전체에서 평균 대비 우위를 기록한 유일한 모델이라고 밝혔다.

연구팀은 CellGemma에 실제 도전을 줬다. 항원 GPNMB를 표적하는 CAR T 치료에 항원이 부족해 저항하는 종양 세포를 감작하는 약물을 찾는 것이다. 유전체 전역 약 2만 유전자 스크린과 1만 5,000개 화학 스크린에서 100만 건 이상의 가상 시뮬레이션을 돌려, 갑상선암 세포주에서 GPNMB 발현을 높이는 약물들을 우선순위화했다. 실제 실험에서 이들 약물로 전처리한 뒤 CAR T 세포를 투입하자 종양 세포가 제거됐고, CAR T 단독으로는 제거되지 않았다.

## 왜 중요한가?
신약 개발은 대부분 실험실 시행착오로 시간과 비용이 어마어마하다. AI가 미리 가상 실험으로 후보를 골라주고 그 예측이 실제 세포 실험에서 맞았다는 것이 공식 발표로 확인됐다.

## 심층 분석

### 기술 의미
LLM 구조(토크나이저·시퀀스 표현)를 유전자 발현에 재활용한 접근이다. 유전자명을 서브워드로 쪼개지 않는 전용 토큰 설계와 '치료 특이적 변화만 예측'하는 손실 설계가 핵심 기술 선택이다. 단일 GPU 구동이 가능한 소형화는 학계·바이오 스타트업의 접근성을 높인다(→ 분석: 공개 가중치가 연구 재현성에 미치는 영향).

### 업계 영향
오픈 가중치 + 단일 GPU 조합은 AI 바이오 연구의 민주화 방향과 맞닿아 있다(→ 분석). 가상 스크리닝 → 실험실 검증 파이프라인이 CAR T라는 구체 적응증에서 작동했다는 점은 AI 기반 약물 발견의 검증 사례를 하나 추가한다. 다만 표적 질병·세포주 범위가 국지적이므로 일반화는 아직 검증 과제다(→ 분석).

### 관련 프로젝트
- CellGemma 기술 보고서: https://storage.googleapis.com/deepmind-media/gemma/cellgemma-report.pdf
- Gemma 4: https://blog.google/innovation-and-ai/technology/developers-tools/gemma-4/

### 관련 뉴스
- [Google DeepMind Gemma 로봇 및 생물 모델](../records/2026-07-30-google-deepmind-gemini-robotics-2-whole-body-control-dexterity-multi-robot-collaboration.md) — DeepMind 모델 계열 맥락

## 원문 발췌
> Today, we are introducing CellGemma, Google DeepMind's next-generation open foundation model for predicting cellular responses to candidate treatments. By modeling how human cells react to medicines, CellGemma helps researchers screen thousands of drugs and gene targets virtually and prioritize the most promising treatment strategies.
> Trained on more than 564 million cell states, CellGemma predicts how cells react across four major types of biological interventions.
> Notably, pretreating the tumor cells with these drugs before co-culturing them with human GPNMB CAR T cells eliminated the tumor cells, while CAR T cells alone could not.

## 수집 노트
- **선정 이유**: 공식 발표(소스 권위 official) + 단일 GPU 오픈 모델로서 접근성이 높고, 실험실 검증까지 이어진 구체 사례. 소형 오픈 모델·의약 AI 트렌드의 흐름을 보여준다.
- **제외 후보**: Aries Global $500M 펀딩 — 롤업 투자 뉴스로 실물 사실이 적고 단일 소스. Michael Caine 부고 등 비 AI 뉴스는 처음부터 제외.
