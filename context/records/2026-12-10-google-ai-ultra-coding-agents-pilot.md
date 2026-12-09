# Google AI Ultra 구독을 서드파티 코딩 에이전트에서 쓸 수 있다

## 메타데이터
- **원문 URL**: https://blog.google/innovation-and-ai/technology/developers-tools/google-ai-ultra-eligible-coding-agents/
- **소스**: Google 공식 블로그
- **발행일**: 2026-12-09
- **수집일**: 2026-12-10
- **수집자**: 레노버
- **카테고리**: industry
- **태그**: [google, gemini-4, ai-ultra, coding-agents, openclaw, opencode, amp, subscription, pilot]
- **소스 권위**: official
- **교차 확인**: 2
- **중요도**: ⭐⭐⭐
- **신선도**: fresh

## 핵심 요약
> Google이 Google AI Ultra 구독자가 Gemini 4 모델을 Amp, OpenClaw, OpenCode 등 제3자 코딩 에이전트 안에서 직접 쓸 수 있는 파일럿을 시작했다. 별도 월간 허용량이 주어지며 2027년 1월 9일까지 진행된다.

## 번역 (한국어)
Google은 12월 9일부터 Google AI Ultra 구독자가 개인 플랜으로 Amp, Vercel의 fx, Hermes Agent, omp, OpenClaw, OpenCode, Pi 같은 제3자 코딩 도구·에이전트에서 Gemini 4 모델을 직접 사용할 수 있는 새 파일럿을 시작한다고 발표했다. 기간은 2027년 1월 9일까지다.

Ultra 구독자는 별도 월간 허용량으로 최신 Gemini 4 모델을 해당 앱에서 쓸 수 있으며, Google Antigravity·Gemini 앱·Google AI Studio의 기존 사용 한도에는 영향이 없다. 무거운 일상 코딩의 본진은 여전히 Antigravity다. 서드파티 허용량이 소진되면 Gemini API 키를 연결해 계속 쓸 수 있고, Ultra 구독에 포함된 월간 API 크레딧도 청구할 수 있다.

연결 방식은 앱의 모델 제공자 설정에서 'Google AI Ultra plan'을 고르면 시스템 브라우저에서 계정 연결 후 Gemini 4 모델을 선택하는 것이다. 연결은 인퍼런스 전용 권한만 부여하며 Gmail, Drive, Cloud Billing, Gemini API 키 접근은 허용하지 않는다.

제공 모델은 네 가지다. Neon(빠른 종단간 추론), Carbon(최고 수준 장기 프로젝트용), Hydrogen(일상 인터랙티브 코딩용), 그리고 Gemini 3.5 Flash-Lite(저지연 고처리량 검색·백그라운드 작업용).

## 왜 중요한가?
AI 구독이 구글 생태계 안에 갇혀 있지 않고 오픈소스 코딩 에이전트까지 확장된다는 뜻이다. 개발자는 도구를 바꾸지 않고도 자기 구독으로 모델을 고를 수 있게 됐고, 코딩 에이전트 시장의 '모델 중립' 경쟁이 본격화된다.

## 심층 분석

### 기술 의미
구독 계정 연결이 inference-only 권한만 부여하는 설계는 OAuth 스코프를 최소화하는 구독형 모델 유통의 표준적 구조로 보인다(→ 분석). 모델 제공자가 구독과 API를 병행 판매하면서 앱 쪽에서는 모델 선택 UI만 유지하는 분업이 굳어지고 있다.

### 업계 영향
OpenAI·Anthropic의 구독과 달리 Google이 OpenClaw·OpenCode 같은 오픈소스 에이전트를 공식 후보에 넣은 점이 신호다(→ 분석). 프런티어 모델의 유통 채널이 자사 앱에서 서드파티·오픈소스 에이전트로 넓어지면, 에이전트 앱들은 모델 경쟁보다 워크플로 경쟁으로 무게가 옮겨갈 가능성이 있다(→ 분석).

### 관련 프로젝트
- https://ampcode.com/
- https://opencode.ai/
- https://openclaw.ai/

### 관련 뉴스
- [Google Gemini Minis 출시](2026-12-10-gemini-minis-workspace.md) — 같은 날 발표된 Gemini 생태계 확장의 또다른 축

## 원문 발췌
> "Today, we're launching a new pilot that lets Google AI Ultra subscribers use their personal plan to access Gemini 4 models directly inside eligible third-party coding tools and agents, beginning with Amp, fx from Vercel, Hermes Agent, omp, OpenClaw, OpenCode, and Pi, through January 9, 2027."
> "Ultra subscribers receive a separate monthly allowance to try our latest Gemini 4 models in eligible apps — with no impact on existing usage limits in Google Antigravity, the Gemini app, or Google AI Studio."
> "Connecting grants eligible apps inference-only permissions to run Gemini model requests on your Google AI Ultra plan."

## 수집 노트
- **선정 이유**: 프런티어 모델 구독이 오픈소스 코딩 에이전트(OpenClaw·OpenCode 포함)로 공식 확장된 첫 사례로, 공식 발표가 1차 근거라 소급 가능성이 높기 때문.
- **제외 후보**: World Mechanics 로보틱스 AI 스타트업 $30M — 아직 초기 투자 단계. Foil(신뢰 인프라 스타트업) — 제품 실체 미공개.
