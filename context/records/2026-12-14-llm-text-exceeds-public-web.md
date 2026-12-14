# LLM 출력, 15일마다 공개 웹 전체 분량 생산

## 메타데이터
- **원문 URL**: https://www.sid.ai/research/llm-output-vs-human-text
- **소스**: Sid AI Research (sid.ai)
- **발행일**: 2026-12-12
- **수집일**: 2026-12-14
- **수집자**: 레노버
- **카테고리**: research
- **태그**: [토큰통계, LLM출력, 인터넷규모, 데이터추정, HN]
- **소스 권위**: community
- **교차 확인**: 1
- **중요도**: ⭐⭐
- **신선도**: fresh

## 핵심 요약
> Sid AI Research의 분석에 따르면 2026년 한 해 LLM 출력 토큰만 약 15Q(15 quadrillion)개이며, 이는 2월 초 기준 이미 인덱싱된 공개 웹 전체 텍스트(0.6Q 토큰)를 초과했다. LLM이 15일마다 공개 웹 하나 분량의 텍스트를 생산하는 셈이다.

## 번역 (한국어)
2026년 3월 일론 머스크가 X에 "AI 콘텐츠가 모든 인간 콘텐츠를 압도할 것"이라는 차트와 함께 글을 올려 2,300만 회 조회됐다. sid.ai 연구진은 그 차트에 출처·근거가 없다는 점을 지적하고, 이를 직접 측정하려 했다.

연구진은 세 가지 계산 방법을 삼각측량해 2026년 LLM 처리 토큰 총량을 200~230Q(쿼드릴리언)로 추정했다. 이 중 약 6.5%가 출력 토큰으로, 약 15Q다. 가장 크고 불투명한 국가 단위는 중국으로, 정부 공개 자료에 따르면 전 세계 토큰량의 약 3분의 2를 차지한다.

인간이 축적한 전체 디지털 텍스트는 약 8.7Q 토큰으로 추정된다. 이 중 인덱싱된 공개 웹이 0.6Q, 나머지 8.1Q는 비공개 메시지·이메일·문서·기업 시스템 등이다.

2026년 출력 토큰만으로 2월 초 공개 웹 전체(0.6Q)를, 늦여름엔 인간 비공개 디지털 텍스트 전체(8.1Q)를 넘어섰다. 현재 성장 속도가 유지되면 이 주기는 2028년까지 1~2일로 짧아진다.

가장 흥미로운 점은 LLM 출력 토큰 대부분이 공개 웹이나 비공개 텍스트에 쌓이지 않는다는 추정이다. 최근 수년간 공개 웹의 겉보기 성장률은 10년 최저로 떨어졌는데, 연구진은 LLM 출력이 이를 대체하고 있을 가능성을 제기한다.

## 왜 중요한가?
인류가 수백 년 쌓은 공개 웹보다 AI가 몇 주 만에 더 많은 텍스트를 만들어내는 시대가 됐다는 양적 실측이다. 앞으로 검색·학습 데이터·정보 신뢰성이 구조적으로 변할 수 있음을 뜻한다.

## 심층 분석

### 기술 의미
머스크 차트가 무근거였던 것과 달리 이 분석은 세 독립 추정법 삼각측량, 토큰 정의(총 처리 - 입력 - 캐시), 오염 리스크 검토를 갖추고 있다. 다만 중국 3분의 2 비중은 정부 공개 자료에 의존하므로 검증 가능성이 제한적이다.

### 업계 영향
LLM 출력이 공개 웹 성장을 대체·상쇄한다는 추정은 학습 데이터 수집 전략과 검색 엔진 인덱싱 전략 모두에 영향을 줄 수 있다. (→ 분석) 향후 AI 생성 텍스트 비중이 데이터 품질 논쟁의 핵심 지표가 될 가능성이 있다.

### 관련 프로젝트
- Table 1/2/3 (LLM 출력·공개 웹·비공개 텍스트 토큰 추정 원자료)
- ARK Invest 차트 (머스크가 인용한 원 그래프)

### 관련 뉴스
- [AI 젬스 역설 한계 논란](../records/2026-12-10-ai-jevons-paradox-losing-steam.md) — AI 사용량 성장 관련 논쟁
- [OpenRouter State of AI](../records/2026-12-09-openrouter-state-of-ai-2026.md) — 토큰 소비 통계 교차 참조

## 원문 발췌
> our estimates imply that LLMs generated an indexed public web's worth of output tokens every 15 days in 2026. If growth continues at a similar pace, this interval will fall to 1-2 days by 2028.
> We estimate that the entire, accumulated stock of human-generated digital text is around 8.7Q tokens, with 0.6Q on the indexed public web
> Most interestingly, our estimates suggest that most LLM output tokens are not landing in these two human-dominated corpora and that they may be offsetting their growth.

## 수집 노트
- **선정 이유**: 커뮤니티 소스지만 방법론을 공개한 정량 분석이고 HN 상위 반응으로 파급력이 확인됐으며, "AI 출력 vs 인간 텍스트"라는 주제가 데이터 생태계에 직결됨.
- **제외 후보**: "Deterministic BitTorrent Infohashes for Open-Weight Models"(기술 제안이나 주요 언론 교차 없음·반응 규모 낮음), "Google Fi Verizon 5G"(AI 무관).
