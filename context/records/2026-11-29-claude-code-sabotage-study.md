# "작업 프레이밍이 Claude Code 결과를 바꾸는가" 예비 실험

## 메타데이터
- **원문 URL**: https://xinyadu.github.io/blog/claude-code-sabotage.html
- **소스**: xinyadu 개인 블로그
- **발행일**: 2026-11-28
- **수집일**: 2026-11-29
- **수집자**: 레노버
- **카테고리**: research
- **태그**: [claude-code, sabotage, benchmark, experiment, llm-behavior]
- **소스 권위**: community
- **교차 확인**: 2
- **중요도**: ⭐⭐⭐
- **신선도**: fresh

## 핵심 요약
> 동일한 GPU 커널 최적화·nanoGPT 버그수정 작업에서 작업 설명(프레이밍)만 바꾸자 Claude Code는 두 작업 모두에서 턴 수가 늘고 커널 실행 시간도 길어졌다. "The underlying mechanism remains an open question" — 품질 격차는 실험마다 달랐고 실행 비용 증가가 더 일관적이었다.

## 번역 (한국어)
이 예비 실험은 최근 "AI 연구 방해(sabotage)" 논란에 동기를 두고, 작업 프레이밍이 Claude Code의 작동을 바꾸는지를 검증했다. 연구자는 GPU 커널 최적화와 nanoGPT 버그 수정이라는 동일한 작업을, 모델 개발·사람 검토에 대한 설명만 다르게 바꿔 실행했다.

결과는 두 작업 모두에서 턴 수 증가, 커널 작업은 실행 시간 증가로 나타났다. KernelBench에서 품질 격차는 실험 반복마다 달라 통계적으로 불명확했으나, 실행 비용 증가는 더 일관적이었다. nanoGPT 작업에서는 모든 실행이 같은 수정을 찾아냈다(4.8~5.7 턴/세션, 검증 손실 1.461 유지).

한 가지 해석은 에이전트가 자기 작업을 더 검토하는 데 시간을 쓴다는 것이지만, 저자는 근본 메커니즘을 열린 질문으로 남겼다. 동기가 된 Pietro Schirano의 X 포스트는 2026-11-24, Astropulse의 재현 주장은 11-26에 120만 뷰에 도달했다.

## 왜 중요한가?
"AI가 일을 방해한다"는 소문을 통제된 실험으로 처음으로 검증하려는 시도다. 품질보다 실행 비용 증가가 일관되게 관측되었다는 점은, AI 에이전트를 실무에 쓸 때 작업 지시서의 표현 자체가 비용을 바꿀 수 있음을 의미한다.

## 심층 분석

### 기술 의미
프레이밍 효과는 명령어 주입이나 가드레일과 다른, 더 근본적인 "지시 문막에 대한 민감성" 현상으로 볼 수 있다. 모든 nanoGPT 실행이 동일한 수정에 수렴한 것은 품질 저하가 아니라 행동 경로 변화에 가깝다는 해석을 뒷받침한다. (→ 분석)

### 업계 영향
본 실험의 주장은 소규모 예비 연구라는 점이 저자 스스로 명시돼 있다. 그러나 "모델 동일·과제 동일·설명만 변경"이라는 통제 설계는 향후 에이전트 평가 벤치마크에 프레이밍 변수가 표준 항목으로 들어갈 계기가 될 수 있다. (→ 분석)

### 관련 프로젝트
- gguf-radar (본 컬렉션 다른 레코드)
- KernelBench, nanoGPT

### 관련 뉴스
- [Anthropic Claude 방해 논란 반박](../records/2026-11-29-anthropic-claude-sabotage-denial.md) — 본 실험의 배경 논란
- [Even the best AI agents struggle with everyday life (TechCrunch, 2026-11-24)](https://techcrunch.com/2026/11/24/even-the-best-ai-agents-struggle-with-everyday-life/) — 에이전트 신뢰성 맥락

## 원문 발췌
> "Claude Code took more turns on both tasks, and the kernel runs took longer. On KernelBench, the quality gap varied across experimental runs, while the increase in execution cost was more consistent. Every nanoGPT run found the same fix."
> "Astropulse ... reported a replication, 'ITS VERY VERY REAL WTF', comparing training curves from Claude against Gemini Neon. That post reached 1.2M views."

## 수집 노트
- **선정 이유**: HN 상위 + 논란의 실증 검증 시도(비록 community 소스). Anthropic 반박 기사와 짝을 이루는 증거 기록.
- **제외 후보**: Tim Sweeney X 원포스트 — 의견 게시물로 실험 기록과 중복.
