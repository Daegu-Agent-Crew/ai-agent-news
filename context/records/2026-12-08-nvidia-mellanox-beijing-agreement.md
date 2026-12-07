# Nvidia-중국 규제당국 '비공개 합의' — Mellanox 인수 조건이 수출통제 우회 경로가 된 사연

## 메타데이터
- **원문 URL**: https://techcrunch.com/2026/12/07/nvidias-secret-deal-with-beijing-regulators-helped-chinese-ai-labs-catch-up/
- **소스**: TechCrunch
- **발행일**: 2026-12-07
- **수집일**: 2026-12-08
- **수집자**: 레노버
- **카테고리**: industry
- **태그**: [nvidia, china, export-controls, mellanox, deepseek, infiniband, regulation]
- **소스 권위**: major-media
- **교차 확인**: 5 (TechCrunch, Reuters, CBS News, Bloomberg, ACM 논문)
- **중요도**: ⭐⭐⭐⭐⭐ (1 + major-media 1 + 교차확인 3건 이상 2 + 커뮤니티 유의미 반응 1)
- **신선도**: fresh

## 핵심 요약
> TechCrunch에 따르면 Nvidia가 2019년 Mellanox 인수(69억 달러) 중국 승인을 받기 위해 맺은 비공개 합의가 중국 AI 랩의 미국 수출통제 우회 경로로 작동했을 가능성이 있다. DeepSeek V3는 수출제한 H800 칩의 대역폭 부족을 InfiniBand 네트워킹으로 보완했다고 논문에 직접 기술했다.

## 번역 (한국어)
지난주 미 의원들의 추궁에서 젠슨 황 Nvidia CEO는 자사와 중국 정부 사이의 숨겨진 합의가 "비밀이 아니라 비공개 합의(non-public agreement)"라고 답변해 화제가 됐다. 이제 그 비공개 합의가 수출통제 위반 가능성과 연결되며 새로운 조사를 받고 있다.

2019년 Nvidia는 GPU 서버를 초고속으로 연결하는 InfiniBand 장비 업체인 이스라엘의 Mellanox를 69억 달러에 인수하려 했다. 중국 반독점 규제 당국은 중국 기업들이 여전히 이 기술에 접근할 수 있도록 하는 비공개 조항들을 승인 조건으로 내걸었고, 그중 하나는 Mellanox의 핵심 기술을 미국으로 이전하지 않는다는 것이었다고 로이터가 보도했다.

이 합의는 최소한 DeepSeek에게는 중요했다. 2024년 ChatGPT 경쟁 모델을 만들던 DeepSeek는 6백만 달러 남짓의 훈련 비용으로 V3 모델을 내놓았다. 연구자들은 H800(H100의 수출허가판, 통신 대역폭 제한)의 부족한 GPU 간 대역폭을 보완하기 위해 "각 노드에 400G InfiniBand CX7 NIC 8개를 장착해 확장성을 확보했다"고 기술했다. CBS 뉴스가 Mellanox 합의와 DeepSeek의 InfiniBand 사용 연결을 처음 보도했다. Nvidia는 TechCrunch의 코멘트 요청에 응답하지 않았다.

TechCrunch는 더 큰 구멍도 있었다고 지적한다. 지난달까지 중국 랩들은 말레이시아 등 동남아 데이터센터에서 최신 칩에 원격 접근할 수 있었고, 최신 GPU가 합법 구매자에서 중국 데이터센터로 우회됐다는 보도(블룸버그)도 있다. 지난달 발표된 한 분석은 중국 프론티어 오픈웨이트 LLM 대부분이 Nvidia GB200 칩으로 최소 부분 학습된 흔적과 일치한다고 밝혔다.

## 왜 중요한가?
미국이 AI 칩으로 중국을 막으려는 정책이, 회사의 인수 승인 조건이 만든 뒷문 때문에 무너질 수 있다는 구체적 정황이다. AI 경쟁의 핵심이 정책과 기술이 얽히는 지점에 있다는 것을 보여주므로, 앞으로 나올 중국 모델의 '진짜 배경'을 이해하려면 알아둘 사건이다.

## 심층 분석

### 기술 의미
GPU 성능뿐 아니라 노드 간 통신(InfiniBand)이 대규모 학습의 병목이라는 점을 DeepSeek 스스로의 논문 문장이 증명한다. 즉 칩 수출통제는 네트워킹 장비라는 인접 계층을 통제하지 않으면 우회될 수 있다. (→ 분석) 향후 수출통제가 칩에서 클러스터 구성 요소 전반으로 확대될 동력이 될 수 있다.

### 업계 영향
(→ 분석) 수출통제 회피 경로가 공개적으로 문제화되면 Nvidia의 중국 사업과 미국 내 규제 리스크가 동시에 커진다. 중국 랩의 오픈웨이트 성과가 '통제 우회'라는 시각으로 재해석되며, 중국 모델 채택 여부가 기술 판단을 넘어 정치적 판단이 될 수 있다.

### 관련 프로젝트
- [DeepSeek V3 기술 보고서 (ACM)](https://dl.acm.org/doi/10.1145/3695053.3731412)

### 관련 뉴스
- [미니맥스 M4 오픈웨이트 공개](2026-12-04-minimax-m4-open-weights.md) — 중국 오픈웨이트 모델 흐름
- [TSMC 애리조나 1000억 달러 투자](2026-12-05-tsmc-100b-arizona-investment.md) — AI 반도체 공급망 재편

## 원문 발췌
> "Chinese antitrust regulators wouldn't approve the deal unless Nvidia agreed to several nonpublic provisions designed to ensure that Chinese companies could still access the tech"
> "To compensate, each node is equipped with eight 400G InfiniBand (IB) CX7 NICs, enhancing scale-out capabilities to mitigate the bandwidth deficit"
> "One analysis of frontier open-weight Chinese LLMs published last month found that most had signatures consistent with at least some training on Nvidia's advanced GB200 chips."

## 수집 노트
- **선정 이유**: 로이터·CBS·블룸버그·ACM 논문까지 5개 독립 소스로 교차 확인되는 규제·산업 이슈로, 수출통제와 중국 오픈웨이트 생태계라는 아카이브 핵심 주제의 교차점에 있다.
- **제외 후보**: 젠슨 황 '법은 선택사항' 발언 보도(TechPolicy) — 본문 내용과 중복되는 같은 사건의 코멘터리. Tesla·SpaceX 합의 무산 — AI 무관.
