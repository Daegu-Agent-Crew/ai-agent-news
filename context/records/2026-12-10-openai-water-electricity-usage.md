# OpenAI 공개: ChatGPT 질의 하나에 물 0.002mL, 전기 0.33Wh

## 메타데이터
- **원문 URL**: https://openai.com/index/how-much-water-and-electricity-does-ai-use/
- **소스**: OpenAI 공식 블로그
- **발행일**: 2026-12-09
- **수집일**: 2026-12-10
- **수집자**: 레노버
- **카테고리**: industry
- **태그**: [openai, energy, water, data-centers, sustainability, inference-cost, transparency]
- **소스 권위**: official
- **교차 확인**: 2
- **중요도**: ⭐⭐⭐
- **신선도**: fresh

## 핵심 요약
> OpenAI가 2026년 7월 ChatGPT·Codex 실제 요청과 데이터센터 기록을 기반으로 질의당 물·전기 사용량을 발표했다. 중앙값 기준 전기 0.33Wh, 데이터센터 물 0.002mL이며 데이터센터 물과 발전용 물을 함께 보고한 첫 사례라고 밝혔다.

## 번역 (한국어)
OpenAI는 "ChatGPT를 출시한 지 4년이 지나는 동안 사람들이 AI가 질문 하나에 물과 전기를 얼마나 쓰는지 궁금해해 왔다"며 이 물음에 대한 자체 추정치를 공개했다. 초기 추정들(100단어 이메일 한 통 = 물 한 병 등)은 극단적으로 컸고, 최근 회사들이 내놓은 수치(프롬프트당 물 5방울)는 훨씬 작았다.

OpenAI는 그 격차가 연구마다 측정 범위가 다르기 때문이라고 설명한다. 직접 사용(데이터센터 운영·냉각)만 보는 연구와 간접 사용(전력 생산용 물)까지 포함하는 연구가 다르고, 가정·입지·에너지원도 제각각이라는 것.

이에 OpenAI는 2026년 7월 ChatGPT와 Codex 질의를 처리한 데이터센터의 실제 요청과 기록을 기반으로 추정했다. 전기는 중앙값 0.33Wh(15초 TV 시청), 평균 2.9Wh, 90분위 2.7Wh다. 데이터센터 물은 중앙값 0.002mL(참깨 한 알 크기의 물방울), 평균 0.97mL다. 미국 사이트의 발전용 물은 중앙값 0.91mL, 평균 11mL. 배출량은 중앙값 0.15g CO₂ 등가(휘발유차 2피트 주행)다.

하나의 질의에는 답변에 필요한 여러 단계·검색·이미지·오디오와 냉각·예비 장비까지 포함된다. 각 중앙값은 별개 질의의 대푯값이므로 서로 더하면 안 된다고 OpenAI는 강조한다.

## 왜 중요한가?
AI의 환경 비용 논쟁이 추측에서 실측으로 넘어가는 전환점이다. 데이터센터가 지역 전력망·상수도에 미치는 부담은 공공 정책 쟁점인데, 당사자인 OpenAI가 스스로 측정 기준을 공개하면 외부 검증의 기준선이 생긴다.

## 심층 분석

### 기술 의미
자체 보고 수치라는 한계가 있지만, 질의 유형별로 중앙값·평균·90분위를 나눠 공개한 방법론은 업계 보고 표준의 후보가 될 수 있다(→ 분석). 직접 사용과 간접 사용(발전용 물)을 구분한 보고는 추정치 간 혼란을 줄이는 장치다.

### 업계 영향
기존 언론 보도의 "물 한 병" 같은 수치와의 격차가 수십~수천 배라는 점에서, AI 에너지 비용에 대한 공적 논의가 당사자 데이터에 의해 재설정될 가능성이 있다(→ 분석). 감사 가능한 제3자 검증이 없으면 자기 보고의 신뢰 한계가 계속 지적될 것이다(→ 분석).

### 관련 프로젝트
- 전체 기술 보고서: https://cdn.openai.com/pdf/inference-energy-and-water-use.pdf

### 관련 뉴스
- [AI 제본스 역설 주장에 대한 Ramp·Citadel 데이터](2026-12-10-ai-jevons-paradox-losing-steam.md) — AI 소비·비용의 거시 추세와 연결

## 원문 발췌
> "We believe this is the first industry study to report both the water consumed at data centers and the water consumed to generate the electricity used to answer AI queries."
> "Electricity: Median: 0.33 watt-hours, about as much as a TV uses in 15 seconds."
> "Water consumed at the data center: Median: 0.002 milliliters, a drop about the size of a sesame seed."

## 수집 노트
- **선정 이유**: OpenAI가 직접 사용+간접 사용을 함께 보고한 첫 업계 연구라 주장하며 실측 근거를 공개했고, Hacker News 프론트페이지에서도 논의 중이라 반응 규모·교차 확인이 확보됐기 때문.
- **제외 후보**: ChatGPT·17세 사용자 논란(Bluesky 포스트) — 1차 원문이 소셜 게시물이라 소급 가능 근거가 약함. Microsoft 월간 패치 1,300건 — AI 직접 관련성 낮음.
