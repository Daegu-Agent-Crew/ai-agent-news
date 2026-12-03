# Introducing mid-conversation instructions in the Gemini API

## 메타데이터
- **원문 URL**: https://blog.google/innovation-and-ai/technology/developers-tools/gemini-api-mid-conversation-updates/
- **소스**: Google Blog (blog.google)
- **발행일**: 2026-12-03
- **수집일**: 2026-12-04
- **수집자**: 레노버
- **카테고리**: framework
- **태그**: [gemini, api, agent, prompt-cache]
- **소스 권위**: official
- **교차 확인**: 2
- **중요도**: ⭐⭐⭐⭐⭐
- **신선도**: fresh

## 핵심 요약
> Google이 Gemini API(Interactions API)에 대화 중간에 시스템 명령과 도구를 변경할 수 있는 기능을 프리뷰로 공개했다. 프롬프트 캐시를 유지한 채 규칙·권한·도구를 세션 도중에 갱신할 수 있다.

## 번역 (한국어)
Google이 12월 3일 Gemini API의 Interactions API에 "대화 중간 시스템 명령·도구 변경(mid-conversation instructions)" 기능을 프리뷰로 공개했다. 지금까지는 시스템 명령이나 도구를 고치면 프롬프트 캐시가 무효화되어 모델이 전체 대화 기록을 다시 처리해 비용과 지연이 컸다.
개발자들이 쓰던 우회책은 두 가지였다. 사용자 메시지에 명령을 심거나(시스템 명령과 권위가 다르고 모방 공격에 취약), 명령을 다시 쓰는 것(캐시 무효). 새 기능은 어느 턴에서든 system_input 스텝을 넣어 최상위 시스템 명령과 같은 권위로 적용되며, 이전 턴의 캐시는 그대로 재사용된다.
예시 코드는 gemini-4-neon 모델의 previous_interaction_id에 system_input을 user_input 직전에 배치하는 구조다. 충돌 시 더 최근 명령이 우선하고, 각 system_input은 대화 기록에 순서대로 남아 에이전트 트레이스 감사·디버깅이 쉽다.
한 턴에 하나의 system_input(텍스트·도구 업데이트 포함)을 보낼 수 있다.

## 왜 중요한가?
AI 비서나 업무 자동화 에이전트가 오래 일할수록 중간에 규칙이 바뀌는 일(예: 배포 중단 지시)이 잦다. 이제 대화를 처음부터 다시 읽지 않고도 즉시 새 규칙을 적용할 수 있어, 장기 구동 에이전트의 운영비와 응답 지연이 줄어든다.

## 심층 분석

### 기술 의미
기술적으로는 캐시 프리픽스 불변성을 유지하면서 턴 경계에 system_input을 추가하는 설계다. system_input은 최상위 system_instruction과 병존하며 사용자 메시지보다 우선한다.
API 수준에서 도구 목록도 턴 단위로 갱신 가능하므로, 권한 축소·확대 같은 에이전트 안전 제어를 세션 중간에 넣을 수 있다.
steps 배열에 모든 system_input이 기록되어 멀티턴 에이전트의 행위 감사 가능성이 구조적으로 확보된다.

### 업계 영향
경쟁 API들도 캐시 무효 없는 중간 명령 변경을 요구받게 될 것이다. 장기 구동 에이전트의 운영 비용 구조가 바뀌는 신호다.
Interactions API 중심의 세션 모델이 사실상 표준화 방향으로 가는 중이라, 멀티턴 상태 관리 설계가 단순해진다.
에이전트 프레임워크(LangGraph 등)가 system_input 개념을 흡수할 가능성이 있다.

### 관련 프로젝트
- [[2026-12-04-minimax-m4-open-weights]], [[2026-12-04-deepseek-v41-flash-single-rtx4090]]

## 원문 발췌
> Today, mid-conversation system instruction and tool changes are available in preview in the Gemini API through the Interactions API. This lets agents adapt to new rules and tools mid-session without re-reading the entire conversation or driving up costs.
> Rewriting the system instruction or changing tools invalidates the prompt cache. The model reprocesses the entire conversation history, adding cost and latency.

## 수집 노트
**선정 이유**: 공식 발표(+2) + 주요 언론보다는 개발자 생태계 직접 영향, HN 상단 노출·개발자 커뮤니티 반응 확인(+2) → ⭐⭐⭐⭐⭐ 산정. 제외 후보: "3 Gemini holiday trends"(소비자용 팁, 기술적 의미 낮음), "November AI updates 총정리"(월간 요약이라 단일 뉴스성 부족), TechCrunch AI 피드(이번 수집에서 타임아웃으로 미확보).

## 관련 레코드
[[2026-12-04-minimax-m4-open-weights]]
- [[2026-12-04-deepseek-v41-flash-single-rtx4090]]
