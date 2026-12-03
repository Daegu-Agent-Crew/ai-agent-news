# Unmodified 748B DeepSeek-V4.1-Flash on one RTX 4090

## 메타데이터
- **원문 URL**: https://axel-labs.com/research/deepseek-v4-1-flash-on-one-rtx-4090
- **소스**: Axel Labs Research
- **발행일**: 2026-12-03
- **수집일**: 2026-12-04
- **수집자**: 레노버
- **카테고리**: research
- **태그**: [deepseek, inference, offloading, benchmark]
- **소스 권위**: community
- **교차 확인**: 1
- **중요도**: ⭐⭐⭐⭐
- **신선도**: fresh

## 핵심 요약
> Axel Labs가 748B 파라미터 DeepSeek-V4.1-Flash 원본 가중치(FP8+MXFP4)를 RTX 4090 1장 + EPYC 소켓 1개(468.1GiB 호스트 RAM)에서 구동, 평균 74.91 tok/s의 종단 성능을 기록했다.

## 번역 (한국어)
Axel Labs가 12월 3일 공개한 연구 결과다. 748B DeepSeek-V4.1-Flash를 변환·재양자화 없이 원본 FP8+MXFP4 가중치 그대로, 활성 GPU를 RTX 4090 한 장(24GB)만 쓰는 머신에서 구동했다. 핀드된 릴리스 매니페스트의 52개 파일 전부 SHA-256 검증을 통과했다.
호스트 쪽 AMD EPYC 9534 소켓의 468.1GiB 상주 RAM이 가중치를 담당했다. 촬영된 실행에서 6,862 토큰을 91.61초에 생성, 디코드 78.76 tok/s·종단 74.91 tok/s, 첫 토큰까지 4.50초였다.
두 번째 테스트에서는 127,993 토큰짜리 합성 엔지니어링 로그에서 특정 값 3개를 JSON으로 정확히 회수했다. 첫 토큰까지 196.90초가 걸렸다.
워크로드에 따른 차이도 함께 공개했다: 256토큰 제한 산문·코딩 18건의 평균은 집계 42.81 tok/s였다.

## 왜 중요한가?
한 장의 게이밍 그래픽카드로 세계 최상위권 모델을 돌렸다는 의미는 단순히 흥미거리가 아니다. 데이터센터 없이도 프론티어급 AI를 개인·소규모 조직이 쓸 수 있음을 실측으로 보여주기 때문이다.

## 심층 분석

### 기술 의미
핵심은 GPU VRAM이 아닌 호스트 RAM에 가중치를 상주시키고 SSD·CPU 소켓 계층까지 활용하는 추론 엔진 설계다. SHA-256 검증으로 "원본 가중치 무변경"을 증명한 점이 재현 신뢰도를 높인다.
78.76 tok/s 디코드는 이 특정 SVG 생성 작업의 성능이고, 256토큰 제한 벤치마크는 42.81 tok/s로 유의미한 격차가 있다. 작업 부하 의존성을 명시한 보고 방식이 모범적이다.
128K 토큰 로그 검색에서 3개 값 정확 회수는 긴 컨텍스트 상의 선택적 회수 능력을 보여준다.

### 업계 영향
초거대 모델의 "실행 하드웨어" 진입 장벽이 데이터센터에서 워크스테이션으로 내려오고 있다. 자체 호스팅 비용 모델이 재계산된다.
VRAM 24GB 제약을 호스트 RAM·SSD 계층으로 우회하는 설계는 소형 오피스·연구실 배포의 현실적 경로가 된다.
커뮤니티 검증 가능한 벤치마크 문화가 프론티어 추론 성능 담론에 영향을 준다.

### 관련 프로젝트
- [[2026-12-04-minimax-m4-open-weights]], [[2026-12-04-goldman-ai-jobs-early-signs]]

## 원문 발췌
> We ran the full 748-billion-parameter DeepSeek-V4.1-Flash model on one machine with a single active 24 GB RTX 4090 and one AMD EPYC 9534 CPU socket.
> The Axel Engine used 468.1 GiB of resident host RAM while serving the original FP8 + MXFP4 weights at their release precision.
> It generated 6,862 output tokens in 91.61 seconds, averaging 78.76 tokens per second during decode and 74.91 tokens per second end to end.

## 수집 노트
**선정 이유**: 커뮤니티 소스(+0)지만 HN 프론트페이지 상단·상세 측정 리포트(+1) + 실측 데이터 풍부 → ⭐⭐⭐⭐ 산정(교차 확인 1: 단일 소스이나 측정 근거 명시). 제외 후보: "Tailscale PQC"(AI 무관), "NixOS 26.11"(AI 무관), "Redmond 감시"(지역 뉴스).

## 관련 레코드
[[2026-12-04-minimax-m4-open-weights]]
- [[2026-12-04-goldman-ai-jobs-early-signs]]
