# Anthropic, 프론티어 페이싱 지표로서 사전학습 손실(loss)의 한계 분석 — OpenAI 제안에 응답

## 메타데이터
- **원문 URL**: https://www.anthropic.com/research/measuring-capabilities-pacing-frontier
- **소스**: Anthropic 공식 블로그 (Jared Kaplan 공동창업자·CSO)
- **발행일**: 2026-12-04
- **수집일**: 2026-12-05
- **수집자**: 레노버
- **카테고리**: research
- **태그**: [Anthropic, OpenAI, 프론티어, 사전학습손실, AI거버넌스, 능력측정]
- **소스 권위**: official
- **교차 확인**: 2
- **중요도**: ⭐⭐⭐⭐⭐
- **신선도**: fresh

## 핵심 요약
> Anthropic 공동창업자 Jared Kaplan은 OpenAI의 '사전학습 손실(loss) 기반 프론티어 페이싱' 제안에 응답하며 Anthropic의 손실 곡선을 공개하고, loss 단독 지표의 세 가지 결함을 지적했다. loss는 RL 단계의 능력 향상을 포착하지 못한다는 것이 핵심 논지다.

## 번역 (한국어)
지난달 OpenAI 수석과학자 Jakub Pachocki가 GPT-3.5 이래의 사전학습 손실(loss) 추이를 공개하며, 각 랩이 loss 기반 '공통 한계'를 채택해 모델 행동 이해·감시 능력이 특정 마일스톤에 도달하기 전까지는 한계를 넘지 않겠다고 약속할 수 있다고 제안했다. Anthropic의 Jared Kaplan은 이에 화답하며 Anthropic의 사전학습 손실 곡선을 공개했다.

Kaplan은 loss가 페이싱 지표의 기준이 되기엔 세 결함이 있다고 지적한다. 첫째, loss는 모델 능력의 많은 부분을 놓친다. 대규모 RL은 Epoch Capabilities Index(ECI) 같은 능력 지표에서 큰 향상을 가져왔지만 loss는 거의 변하지 않았다. 둘째, 게임(Goodhart)이 쉽다. 손실을 나빠 보이게 하면서도 실제 모델은 약화시키지 않는 방법이 존재한다. 셋째, 사전학습만 제한하면 랩들은 대신 RL을 확장할 유인이 생기며, 이는 더 위험한 경로일 수 있다는 것.

흥미로운 데이터포인트도 있다. Anthropic이 올해 출시한 대부분의 Claude 모델은 1e26 FLOPs 미만으로 학습됐으며, 그 중엔 능력 프론티어를 밀어올린 모델도 포함된다. GPT-4o와 o1은 사실상 같은 loss(약 0.904/0.902)를 갖지만 AECI 점수는 127에서 142.5로 벌어졌고, o3는 149다. loss가 같아도 능력은 크게 다를 수 있다는 실증이다.

Kaplan은 그럼에도 loss가 총 학습 컴퓨트보다 훨씬 나은 연구 도구이며, 프론티어 속도 조절의 공유 측정치를 만드는 협업에 참여하겠다고 밝혔다. 재귀적 자기개선은 인간 감독 없이는 피해야 한다는 것이 그의 전제다.

## 왜 중요한가?
AI가 너무 빨리 발전하지 않게 '속도 제한'을 어떻게 정할지에 대한 최상위 기술 논쟁이다. 측정 지표가 잘못되면 제한은 무용해진다 — 엔진 출력계가 아닌 연비계로 제한을 걸면 아무도 안 늦추는 식이다. 경쟁하는 두 최상위 랩이 서로 데이터를 공개하며 협의한다는 자체가 드문 진전이다.

## 심층 분석

### 기술 의미
loss(퍼플렉시티)는 사전학습 단계의 정보 압축 능력을 측정하며 RL 단계와 무관하다. 반면 AECI는 사전학습·RL 및 기후 모든 진행을 통합한 능력 지표다. Claude 3.5/3.6/3.7 Sonnet이 사실상 동일한 사전학습 loss를 갖고도 AECI가 130/133/140으로 차이 나는 사례는 능력 격차가 RL에서 온다는 논지의 근거다. 대규모 RL이 최근 몇 년 AI 연구의 가장 중요한 변화라는 점에서, 이를 포착 못 하는 지표로 제한을 걸면 정책은 실효성을 잃는다(→ 분석).

### 업계 영향
OpenAI가 제안하고 Anthropic이 응답하는 구조는 랩 간 '공유 측정치' 협의의 시동에 해당한다. Anthropic이 자사 손실 곡선과 컴퓨트 수치(1e26 FLOPs 미만)를 공개한 것은 희소한 투명성 사례다. ECI/AECI 같은 통합 능력 지표가 페이싱 체제의 실제 기준으로 채택될지, loss가 보조 예측 도구로 남을지가 향후 몇 달 간의 쟁점이다.

### 관련 프로젝트
- OpenAI 원 제안: https://openai.com/index/perplexity-and-intelligence/
- Epoch Capabilities Index: https://epoch.ai/eci

### 관련 뉴스
- [OpenAI 독립 평가기관 접근 제한 논란](../records/2026-12-05-openai-restricting-apollo-evaluators.md) — 프론티어 랩 자율 안전 체제의 또 다른 압박 테스트

## 원문 발췌
> He proposed that labs could individually use this measure to help pace the frontier: they could each adopt "common limits" based on loss and other measurements, and commit not to cross each limit until their ability to understand and monitor AI behavior has reached a particular milestone.
> The arrival of large-scale RL brought large gains in capability, as measured on metrics like the Epoch Capabilities Index (ECI), but almost no change in loss.
> If only pretraining is limited, labs will scale up RL instead. That may be a more dangerous path.

## 수집 노트
- **선정 이유**: official 소스 + OpenAI 원제안과의 교차(2) + HN 프론트페이지 유의미 반응으로 최고 신호. 프론티어 거버넌스의 핵심 기술 논쟁.
- **제외 후보**: MarkTechPost Crashtral 기사 — 본문 fetch 403으로 발췌 확보 불가해 증거 규칙 미충족, 제외.
