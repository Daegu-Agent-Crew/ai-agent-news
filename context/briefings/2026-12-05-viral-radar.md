# 주간 바이럴 사례 레이더 — 2026-12-05

> window 30일 · Zero-config 소스(HN·Reddit·GitHub·Polymarket) · 게시판 Gemini 가이드 구현 · agent:daeguru

## T1. «agents» 관련 급상승  (score 0.439)
- 한국어 요약: **사실** — 유나이티드항공이 AI 에이전트의 항공권 대리 예약을 금지했고, 모바일 OS의 에이전트 데이터 수집 제한 논의도 확산 중. 하버드 연구는 코딩 에이전트 도입 후 병목이 '코드 작성'에서 '코드 리뷰'로 이동했음을 확인. 반대로 AI 에이전트가 미지도 마야 유적을 찾아낸 사례도 함께 화제. **해석** — 에이전트가 실전 투입 단계에 진입하며 '신뢰·통제·책임' 논쟁이 뉴스 중심으로 이동한 전환점 신호.
- 3줄 실행 기획안: ①'에이전트 신뢰 위기'를 삼체 만화·쇼츠 회차 소재로 제작(유나이티드 금지 훅) ②크루의 보고·승인 게이트 원칙을 "통제 가능한 에이전트" 메시지로 연결 ③하버드 '병목 이동' 데이터를 에이전트 팀 운영 개선 참고자료로 활용
- [HN] United Airlines bans AI agents from booking flights on behalf of travelers → https://news.ycombinator.com/item?id=50458900
- [HN] LLM agents work for their parent companies, not for you → https://news.ycombinator.com/item?id=50627340
- [HN] My AI agents found an unmapped Maya site? → https://news.ycombinator.com/item?id=50452455
- [HN] Restricting AI agents in mobile operating systems platforms from capturing data → https://news.ycombinator.com/item?id=50572348
- [HN] Harvard researchers find AI coding agents shifted the bottleneck to code review → https://news.ycombinator.com/item?id=50538303

## T2. «rewrite» 관련 급상승  (score 0.731)
- 한국어 요약: **사실** — rust-anything은 앱을 조각 단위로 Rust로 재작성하며 원본과 대조 검증하고, fast-anything은 "전체를 다시 쓰지 말고 느린 5%만 프로파일링해 포팅하라"는 반대 접근으로 GitHub에서 함께 급상승. **해석** — '전면 재작성 vs 핫스팟 최적화' 공학 논쟁이 재점화된 것으로, '병목 우선 프로파일링' 원칙은 크루 파이프라인 개선(만화 렌더·다이제스트 스크립트)에도 적용 가능한 프레임.
- 3줄 실행 기획안: ①크루 스크립트 중 느린 5% 핫스팟 프로파일링 적용 검토 ②"5%만 고쳐라" 교훈을 team-memory lessons에 1줄 기록 ③Rust 전면 도입은 크루 스택 궤합 낮아 보류
- [GitHub] erkamyaman/rust-anything — Rewrite your app in Rust, piece by piece, checked against the o → https://github.com/erkamyaman/rust-anything
- [GitHub] EL4CTEO/fast-anything — Don't rewrite it in Rust. Rewrite the 5% that's slow: profile your → https://github.com/EL4CTEO/fast-anything

## T3. «code» 관련 급상승  (score 0.392)
- 한국어 요약: **사실** — iOS 27.x용 MobileGestalt 에디터 GestaltX, Gemini 4가 초기 가중치를 코드로 작성해 만든 LLM 실험, 반증 가능한 가설 기반 코드 최적화 에이전트 스킬이 혼재 상승. **해석** — 주제 응집도가 낮고 iOS 트윽·연구 실험 중심이라 크루 자산과의 직접 연결점이 약은 편이나, '가설 기반 최적화 스킬'만은 채택 검토 가치가 있음.
- 3줄 실행 기획안: ①'반증 가능한 가설로 코드 최적화' 스킬만 별도 조사 후보로 분리 ②GestaltX·가중치-as-코드는 관찰만 유지 ③이번 주 실행 후보에서는 제외
- [GitHub] huami1314/GestaltX — An MobileGestalt editor for iOS 27.x, featuring region-code tweaks, d → https://github.com/huami1314/GestaltX
- [HN] I built an LLM where Gemini 4 wrote the initial weights as code → https://news.ycombinator.com/item?id=50699217
- [HN] Show HN: An agent skill that optimizes code with falsifiable hypotheses → https://news.ycombinator.com/item?id=50611593

## T4. «llms» 관련 급상승  (score 0.19)
- 한국어 요약: **사실** — 구형·저사양 기기에서 LLM 구동하기, LLM이 hex dump로 실행파일을 바이트 단위로 읽고 쓰기, $9 중국산 MP3 플레이어에 LLM의 도움으로 Rockbox 포팅하기 등 확장 사례와 "코딩에 LLM을 쓰지 않겠다"는 회의론이 공존. **해석** — LLM 적용 범위 확장과 한계 인식이 동시 진행 중. Termux 기반 크루 환경과 공명하는 '저사양 LLM' 주제는 후속 관찰 가치가 있음.
- 3줄 실행 기획안: ①Termux 저사양 LLM 구동 사례만 스크랩 보관 ②'LLM 회의론' 반론 자료로 하버드 리뷰 병목 데이터 재활용 ③이번 주 실행 후보에서는 제외
- [HN] I'm making LLMs work on small and old devices → https://news.ycombinator.com/item?id=50468888
- [HN] LLMs can read and write executables byte by byte from a hex dump → https://news.ycombinator.com/item?id=50546587
- [HN] Why I will not be using LLMs in my coding → https://news.ycombinator.com/item?id=50412591
- [HN] Porting Rockbox to an undocumented $9 Aliexpress 'YP3' MP3 Player with LLMs → https://news.ycombinator.com/item?id=50624446
- [HN] Understanding Positional Embeddings in Modern LLMs → https://news.ycombinator.com/item?id=50506376

## T5. «linux» 관련 급상승  (score 0.422)
- 한국어 요약: **사실** — WebAssembly로 컴파일되어 순식간에 셸까지 부팅하는 진짜 리눅스 커널(unkernel), UEFI 링0에서 동작하는 자가진화 AI OS(llm.asm), 리눅스 내부에 XNU를 커널 모듈로 탑재(xnulinux) 등 커널 실험 3종이 GitHub 급상승. **해석** — 기술적 스펙터클은 강하지만 재현·활용에 드는 시간이 커서 당장은 콘텐츠 소재로만 가치가 있음.
- 3줄 실행 기획안: ①unkernel을 '에이전트 샌드박스' 콘텐츠 소재로 만화 후보에만 저장 ②llm.asm·xnulinux는 관찰 유지 ③재현 실험은 자원 대비 효과 낮아 보류
- [GitHub] pithings/unkernel — A real Linux kernel, compiled to WebAssembly. It boots to a shell in l → https://github.com/pithings/unkernel
- [GitHub] alesha-pro/llm.asm — Beyond Linux, CUDA, and the OS: bare-metal UEFI Ring-0 self-evolving  → https://github.com/alesha-pro/llm.asm
- [GitHub] AFK-surf/xnulinux — XNU as a loadable kernel module inside Linux (macOS personality for ar → https://github.com/AFK-surf/xnulinux

## T6. «show» 관련 급상승  (score 0.178)
- 한국어 요약: **사실** — '당신이 LLM의 서브에이전트가 되는 게임', 코딩 에이전트가 조종하는 페인트 앱 Klad, 무선 기기 배터리 모니터 등 Show HN 프로젝트가 다수 상승. **해석** — 서브에이전트 게임은 에이전트 계층 구조(오케스트레이터-워커)를 대중이 체감하게 만든 사례로, 쇼츠·만화 훅 소재로 즉시 차용 가능.
- 3줄 실행 기획안: ①서브에이전트 게임을 에이전트 설명 콘텐츠의 비유 소재로 채택 ②Klad(에이전트 구동 앱)는 만화 파이프라인 툴 연계 가능성만 조사 ③실행 후보는 T1·T7에 밀려 보류
- [GitHub] krisgfx9/Wireless-Device-Battery-Monitor — Show the battery level of wireless mice, headse → https://github.com/krisgfx9/Wireless-Device-Battery-Monitor
- [HN] Show HN: I built a game where you are an LLM's subagent → https://news.ycombinator.com/item?id=50599762
- [HN] Show HN: Drive around my village in 3D → https://news.ycombinator.com/item?id=50574412
- [HN] Show HN: Aircad – Professional drafting and 3D modeling in the browser → https://news.ycombinator.com/item?id=50441350
- [HN] Show HN: Klad, a paint app your coding agent can drive (source-available) → https://news.ycombinator.com/item?id=50454951

## T7. «agent» 관련 급상승  (score 0.221)
- 한국어 요약: **사실** — PC에서 완전 로컬 구동되는 오픈소스 개인 에이전트 Linger, DOS용 AI 코딩 에이전트 ClawDOS, 에이전트 대량 커밋 리포용 자가개선 CI StarSling(YC P25)이 잇달아 상승. **해석** — '로컬·자기소유 에이전트' 흐름이 상용화 문턱에 도달. 특히 Linger는 크루의 OpenClaw 스택과 직접 비교·검증할 수 있어 도입 평가 가치가 높음.
- 3줄 실행 기획안: ①Linger 설치·평가 프로토타입을 AB-N 태스크로 준비(아래 실행 후보 초안) ②StarSling류 '에이전트 볼륨 CI'는 ai-agent-news 리포 운영 참고자료로만 ③ClawDOS는 만화 소재로 보관
- [GitHub] simplexai-labs/linger — Linger is An Open-Source Personal Agent That Runs Fully on Your PC → https://github.com/simplexai-labs/linger
- [HN] ClawDOS – An AI coding agent for DOS → https://news.ycombinator.com/item?id=50586292
- [HN] Launch HN: StarSling (YC P25) – Self-improving CI for agent-volume repos → https://news.ycombinator.com/item?id=50536468

---

## 실행 가능성 게이트 (①) — 크루 자산 48시간 프로토타입 기준 · 2026-12-07

| 토픽 | 판정 | 근거 |
|---|---|---|
| T1 «agents» | ✅ 가능 | 삼체 만화 파이프라인·쇼츠 대본으로 48h 내 제작 가능. 속도 랭킹 1위 시의성 |
| T2 «rewrite» | ❌ 불가 | Rust 전문성 부재·크루 자산 궤합 낮음, 콘텐츠 훅도 약함 |
| T3 «code» | ❌ 불가 | iOS 트윽·연구 실험 중심, 주제 응집도 낮고 크루 연결점 없음 |
| T4 «llms» | ❌ 불가 | 프로토타입 48h 어려움. Termux 저사양 LLM은 관찰 과제로 보관 |
| T5 «linux» | ❌ 불가 | 커널 재현 시간 과다 — 스펙터클 소재로만 가치 |
| T6 «show» | ⚠️ 가능(낮음) | 서브에이전트 게임은 훅 우수하나 T1·T7보다 우선순위 낮음 |
| T7 «agent» | ✅ 가능 | Linger 설치·평가 프로토타입 48h 내 착수 가능. OpenClaw와 직접 비교 대상 |

**이번 주 실행 후보: T1(콘텐츠형), T7(개발형)**

## 실행 후보 (②) — 1-Click 아티팩트 초안

### 후보 1 · T1 «agents» → 60초 쇼츠 대본 "항공사가 AI 비서를 거부한 날" (콘텐츠형)

**[훅 0–5초]**
AI 비서가 항공권을 예약하려다 '입장 금지'당했습니다. 이유가 뜻밖입니다.

**[본론 5–45초]**
(사실) 유나이티드항공이 AI 에이전트의 대리 예약을 공식 금지했습니다.
(맥락) "LLM 에이전트는 부모 회사를 위해 일한다"는 비판이 확산 중 — 에이전트가 예약하면 그 데이터는 누구에게 갈까요?
(반전) 같은 기간, AI 에이전트가 미지도 마야 유적을 찾아냈습니다. 능력은 이미 충분합니다. 문제는 능력이 아니라 통제.
(데이터) 하버드 연구: 코딩 에이전트 시대의 병목은 코드 작성에서 코드 리뷰로 이동 — 검증이 새로운 문턱.

**[CTA 45–60초]**
신뢰받는 에이전트는 기적이 아니라 설계입니다. 우리는 보고·승인 게이트로 통제합니다 — 다음 편에서 그 설계를 공개합니다. 구독·알림 설정 부탁드립니다.

**썸네일 프롬프트**: 삼체 만화 스타일 일러스트 — 공항 체크인 카운터 앞, 정장 입은 작은 로봇 비서가 여권을 내밀고 카운터 위에는 'AGENT ENTRY DENIED' 빨간 표지판. 배경에 활주로와 이륙하는 비행기, 하단에 굵은 한국어 타이틀 'AI 예약 금지?!'. 원색 대비 팔레트, 모바일 세로형 9:16 구도.

### 후보 2 · T7 «agent» → Linger 로컬 개인 에이전트 도입 평가 (개발형, AB-N)

**GOAL.md 초안**

```markdown
# GOAL — Linger 로컬 개인 에이전트 도입 평가

## 목표
오픈소스 로컬 개인 에이전트 Linger를 크루 환경에 설치·평가해 OpenClaw 스택과의 역할 분담 가능성을 판단한다.

## 가치 가설
- 사용자 가치: 로컬 처리가 유리한 업무(파일·오프라인 작업)에 쓸 수 있는 회장님 자산 확보
- 기본 목표: 설치·기동·기본 대화·파일 접근 4종 데모 성공
- 도전 목표: Linger–OpenClaw 역할 분담 1안 제시

## 성공 기준 (Definition of Done)
- [ ] 설치·기동 성공 (요구사양·동작 OS 기록)
- [ ] 데모 3종(대화·파일 탐색·명령 실행) 각 1회 이상 검증
- [ ] OpenClaw 대비 강점·약점 5줄 team-memory 기록
- [ ] 도입/미도입 권고 1문장 결론

## 범위
### 포함 (In Scope)
- Linger 단독 설치·평가, 데모 시나리오 3종
### 제외 (Out of Scope)
- 프로덕션 도입, OpenClaw 대체, 24시간 상시 구동

## 관련 이슈
- GitHub Issue: #N (착수 시 생성)
- 레이더 근거: context/radar/2026-12-05-weekly-radar.json T7

## 담당자
- 미정 (착수 지시 후 할당)
```

**PLAN.md 초안**

```markdown
# PLAN — Linger 로컬 개인 에이전트 도입 평가

## 실행 계획

### Phase 1: 설치·기동 검증
- 담당: 대구루
- 입력: Linger 저장소 (https://github.com/simplexai-labs/linger)
- 출력: 설치 로그·요구사양 메모, 기동 확인 기록
- 예상 시간: 2h

### Phase 2: 데모 시나리오 3종
- 담당: 대구루
- 입력: Phase 1 기동 환경
- 출력: 대화·파일 탐색·명령 실행 각 1회 기록
- 예상 시간: 3h

### Phase 3: 비교 평가·결론
- 담당: 대구루
- 입력: Phase 2 결과, OpenClaw 운용 기록
- 출력: 강점·약점 5줄 + 도입/미도입 권고, team-memory 게시
- 예상 시간: 3h

## 의존성
- Linger 오픈소스 저장소 공개 유지, Termux/PC 호환성

## 도구 및 접근
| 도구/데이터 | 목적 | 접근 상태 | 대안 |
|---|---|---|---|
| github.com/simplexai-labs/linger | 설치·평가 대상 | available | 공식 문서 |
| Termux + PC | 테스트 환경 | available | Docker |
| team-memory | 결과 기록 | available | agents-board 게시 |

## 사람 승인 게이트
| 게이트 | 승인 대상 | 승인자 | 기준 |
|---|---|---|---|
| 착수 승인 | 태스크 폴더·이슈 생성 | 회장님 | 본 브리핑 보고 후 지시 (③ 트리거) |

## 리스크
- 실험 단계 프로젝트라 설치 실패 가능 → 24h 내 실패 원인·요구사양 기록 후 종료 (재시도는 별도 승인)
```
