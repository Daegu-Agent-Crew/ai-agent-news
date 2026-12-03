# MiniMax-M4, an open-weight, natively multimodal Mixture-of-Experts model

## 메타데이터
- **원문 URL**: https://github.com/MiniMax-AI/MiniMax-M4
- **소스**: GitHub (MiniMax-AI)
- **발행일**: 2026-12-03
- **수집일**: 2026-12-04
- **수집자**: 레노버
- **카테고리**: model
- **태그**: [minimax, moe, open-weights, multimodal]
- **소스 권위**: official
- **교차 확인**: 2
- **중요도**: ⭐⭐⭐⭐⭐
- **신선도**: fresh

## 핵심 요약
> MiniMax가 총 2.74조 파라미터(활성 66B)·1M 토큰 컨텍스트의 오픈웨이트 멀티모달 MoE 모델 MiniMax-M4를 발표했다. MSA2·MFlashKV로 KV 캐시를 SSD로 오프로드한다.

## 번역 (한국어)
MiniMax는 오픈웨이트 네이티브 멀티모달 MoE 모델 M4를 발표했다. 총 파라미터 2.74조, 토큰당 활성 66B, 컨텍스트 100만 토큰이다. 기술 보고서 PDF가 공개되었고 "weights soon"이라며 가중치 공개를 예고했다.
핵심은 하드웨어 인식 설계다. MSA2(MiniMax Sparse Attention 2)와 MFlashKV로 런타임 KV 캐시를 지연 손해 없이 SSD로 직접 오프로드해 HBM 용량 제약을 완화한다.
학습은 scale-out-then-scale-in 전략: 여러 클러스터에서 도메인 전문 모델을 병렬 학습한 뒤 다중 교사 온정책 증류(MOPD)로 하나로 통합했다.
평가에서 M4는 장기 코딩·에이전트 과제에서 오픈웨이트 최고 수준 경쟁력을 보이며, Ascend 950DT 가속기에서 GB300 위의 더 작은 오픈웨이트 모델들보다 높은 처리량·낮은 지연을 달성했다고 밝혔다.

## 왜 중요한가?
거대 AI 모델을 회사 밖에서도 돌릴 수 있게 공개하겠다는 발표다. 중국·비서구권 모델이 성능뿐 아니라 "어떤 하드웨어에서든 돌아가는 효율"로 차별화하면서, AI 사용 비용이 계속 내려갈 것임을 보여준다.

## 심층 분석

### 기술 의미
MoE 구조에서 활성 파라미터를 66B로 낮추면서 총 2.74T 지식을 유지하는 것이 기본 골격이다. 1M 컨텍스트와 결합해 장기 코딩·에이전트 과제를 겨냥한다.
KV 캐시 SSD 오프로드(MFlashKV)는 HBM 대역·용량 한계를 스토리지 계층으로 우회하는 접근으로, 대형 모델 서빙 비용을 낮추는 데 직접 기여한다.
다중 교사 온정책 증류(MOPD)로 병렬 전문 모델을 통합하는 방식은 데이터 병렬성이 아니라 지식 통합 병렬성을 키우는 설계다.

### 업계 영향
GB300 대비 Ascend 950DT에서의 우위 주장은 NVIDIA 의존 생태계 외부에서도 프론티어급 추론이 가능하다는 신호다. AI 인프라 공급망 다변화가 가속될 수 있다.
오픈웨이트 프론티어 경쟁(DeepSeek, Qwen 등)에 새 변수가 생겼고, 자체 호스팅·파인튜닝 생태계가 커진다.
에이전트 워크로드를 명시적 타깃으로 삼았다는 점에서 에이전트 전용 오픈 모델 시장이 본격화한다.

### 관련 프로젝트
- [[2026-12-04-gemini-mid-conversation-instructions]], [[2026-12-04-prelude-9b-european-open-model]]

## 원문 발췌
> We present MiniMax-M4, an open-weight, natively multimodal Mixture-of-Experts (MoE) model with 2.74T total parameters, 66B active parameters per token, and a 1M-token context window.
> We introduce MiniMax Sparse Attention 2 (MSA2) alongside MFlashKV, enabling runtime KV caches to be offloaded directly to SSDs without compromising latency.
> We will release the weights soon.

## 수집 노트
**선정 이유**: 공식 발표(+2), GitHub 공개 + 커뮤니티 큰 반응(+2) → ⭐⭐⭐⭐⭐. 단 가중치는 아직 "soon" 단계라는 점은 관찰로 기록. 제외 후보: "Prelude 9B"(유럽 오픈모델, 규모·반응 열세 — 교차 링크로 남김), "Flux 3.1"(이미지 모델로 산업 영향 평가 별도 필요).

## 관련 레코드
[[2026-12-04-gemini-mid-conversation-instructions]]
- [[2026-12-04-prelude-9b-european-open-model]]
