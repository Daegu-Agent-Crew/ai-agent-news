# 미래예측 캐릭터 시트 생성 프롬프트 v5

적용: 매일 미래편 신규 캐릭터 시트. 뉴스편 틈새 탐사대에는 적용하지 않는다.
목표: 장식용 마스코트 소개장이 아니라, 다음 이미지 생성에 실제 참조할 수 있는 **연기 가능한 캐릭터 모델 시트**.

## v5 — 누적 품질 루프 연결 (2026-12-28)
사용자 지시("매일 신규 캐릭터 개발 ... 계속 퀄리티가 좋아질수있도록")로 매일 시트를 채점·누적해 다음 날 생성에 되먹이는 루프를 연결했다. 채점표·파일 형식·규칙은 `context/forecasts/character-quality/RUBRIC.md`와 `README.md`에 있다. 아래 v4 원칙과 생성 템플릿 본문은 그대로 쓰고, 루프 슬롯 세 개만 채운다.
- 생성 전 `context/forecasts/character-quality/next-prompt-context.md`를 읽는다(전날 `record`가 자동 갱신, 없거나 낡았으면 `python3 scripts/character_quality_log.py render-context`).
- 템플릿 슬롯: `{{BEST_SHOT_PATTERNS}}` = 명예의 전당 상위 3장의 `지킬 패턴`, `{{AVOID_PATTERNS}}` = 안티패턴 원장 상위 5개의 `고칠 점`, `{{SINGLE_VARIABLE_EXPERIMENT}}` = 오늘의 단일 변수 실험 1개. 명예의 전당 시트는 참조 이미지가 아니라 패턴 설명이며, 실제 참조 입력은 그날 새 시트로 만든 그림책에서만 쓴다.
- 한 번에 변수 1개만 바꾼다. 실험 결과는 `characters-YYYY-MM-DD.md`에 kept/dropped/inconclusive로 남긴다(실제 채점 기록은 독립 판정자가 PNG를 다시 열어 갱신한다). kept 변수만 다음 날 프롬프트 기본값으로 승격하고 아래 버전 이력에 한 줄 추가한다. dropped는 되돌리고 inconclusive는 같은 변수만 한 번 더 확인한다.
- 채점·기록은 생성자와 다른 독립 판정자(유자 또는 다른 AI) 몫이다. 생성 에이전트(레노버)는 시트 PNG 경로와 기획 문서 경로만 보고하고 `character_quality_log.py record`를 실행하지 않는다.
- 채점·기록은 비차단이다. QC_PASS·검수 목적 재생성·발행 보류를 하지 않고 생성→저장→전달을 그대로 진행한다.

### 프롬프트 버전 이력
| 버전 | 날짜 | 변경 | 근거 |
|---|---|---|---|
| v4 | 2026-12-01 | 분석 이름을 설계·프롬프트 문장으로 연결, 최근 5개 팀 비교·후보 3안 절차 | 이 문서의 v4 보완 섹션 |
| v5 | 2026-12-28 | 명예의 전당·안티패턴 상위 5·최근 7일 중복 회피·단일 변수 실험 슬롯 연결 | 사용자 지시 "매일 신규 캐릭터 개발 ... 계속 퀄리티가 좋아질수있도록" |

## v4 우선 원칙 — 매력과 연기, 장식보다 먼저
- 매일 새로운 팀은 유지하되, 오늘의 기사 키워드를 귀·꼬리·재질로 모두 붙이지 않는다. 기억할 수 있는 캐릭터를 먼저 만들고 미래 상황 속에 넣는다.
- 최종 팀을 정하기 전 텍스트로 서로 다른 팀 콘셉트 3개(한 줄 성격 관계 + 실루엣)를 구상하고 하나를 선택한다. 이미지 시안 3회 생성이나 추가 검수를 뜻하지 않는다.
- 최근 3일 캐릭터 문서를 읽고 몸집 큰 받침대 / 길쭉한 조립가 / 작은 발광 안내자 조합을 반복하지 않는다. 같은 역할에 색·이름만 바꾸는 것을 신규 디자인으로 삼지 않는다.
- 고정 특징은 2~3개로 충분하다. 그중 하나는 얼굴의 식별점으로 삼는다. 장식적 재질·복잡한 해부 비율·미세 비대칭을 모두 강제하지 않는다. 눈썹/눈꺼풀/입/볼과 몸의 자세로 감정을 읽을 수 있게 한다.
- 캐릭터가 왜 함께 다니는지, 서로 무엇을 오해하는지, 어떻게 화해하는지 한 문장씩 정한다. 모두 착하고 능숙하기만 한 팀은 피한다.
- 얼굴과 주연을 크게 보여주는 시트가 우선이다. 작은 인물도 얼굴 확대를 둔다. 똑같은 미소 대신 망설임·억울함·놀람·집중·안도의 차이를 설계한다.
- 시트는 정체성 참고자료다. 그 시트의 아이보리 배경·정면 포즈·균일한 조명을 만화에 그대로 복사하지 않는다.

## v4 핵심 보완 — 분석 이름이 아니라 설계로 연결 (2026-12-01)
12/01 기획은 분석 원칙을 명시했지만 넓은 받침 역할·가느다란 작업자·작은 새 조합과 종이/인장/눈금 소재가 반복됐다. “반복 아님”이라는 선언 대신 아래 구체적 설계 근거를 남긴다.

### 1. 캐릭터를 좋아할 이유부터
- 각 인물에 뉴스와 무관해도 통하는 일상적 욕망, 매력적인 모순, 자발적인 행동을 하나씩 정한다. 예: 도움을 주고 싶지만 칭찬받으려다 서두른다. 약점은 도구 고장뿐 아니라 선택에서 사건을 만들어야 한다.
- 각 인물을 '무엇을 하는 도구'가 아니라 '어떤 친구'인지 한 문장으로 소개한다. 기술 설명은 소품과 배경이 담당하고 몸을 기사 키워드 목록으로 만들지 않는다.
- 기본안은 하나의 주된 형태와 하나의 보조 특징으로 만든다. 생물형·상상 생명체·사물형 모두 가능하나 사물에 눈을 붙인 팀을 자동 기본값으로 삼지 않는다.
- 눈·입·눈썹의 움직임이 보이는 얼굴을 확보한다. 큰 눈을 모두에게 복제하지 말고 눈 간격, 눈꺼풀, 볼/주둥이, 입 위치 중 필요한 차이를 정한다. 작은 장식보다 큰 형태의 차이를 우선한다.

### 2. 인기 캐릭터 분석 → 실제 프롬프트 연결
선택한 원칙 3개마다 **관찰에서 뽑은 일반 원칙 → 우리 인물의 구체적인 설계 → 시트에서 보일 장면 → 최종 영어 프롬프트의 대응 문장**을 기록한다. “실루엣 적용”, “귀엽게”만 쓰지 않는다.
- 형태 기억: 소품 없이 남는 윤곽과 얼굴 특징을 지정한다.
- 감정적 애착: 잘하려다 틀리는 선택과 친구가 보이는 반응을 지정한다.
- 이야기 확장성: 오늘 뉴스와 관계없는 일상 장면에서도 같은 성격을 드러내는 짧은 행동을 기획한다.
세 범주를 모두 다루되 유명 캐릭터의 구체적 외형·이름을 생성기에 전달하지 않는다. 인기 원인을 입증했다거나 법적 독창성을 보장한다고 쓰지 않는다.

### 3. 반복을 막는 선택 과정
- 최근 **발행된 5개 팀**의 실제 문서를 찾아 이름/기본 체형/얼굴/움직임/관계 역할/소재를 비교 기록한다. 날짜를 추측하거나 빈 날짜를 비교한 것으로 쓰지 않는다.
- 3개 후보는 같은 팀의 이름·색 변형이 아니라 형태 계열과 관계 방식부터 달라야 한다. 2명 팀도 허용한다. 매번 큰 인물·중간 기술자·작은 새/등불 조합으로 정렬하지 않는다.
- 채택안이 최근 팀과 겹치면 겹치는 축과 실질적으로 달라진 축을 명시한다. 새 소재를 얹은 것만으로 새로운 설계라고 판단하지 않는다. 생성 전 텍스트 기획이며 추가 이미지 시안/사후 검수가 아니다.

### 4. 시트는 크게, 표정은 읽히게
- 정체성 뷰와 얼굴 연기를 크게 확보한다. 작은 그림을 너무 많이 채우지 않는다. 정면/측면/후면과 대표 3/4, 표정, 공동 사건을 명확히 구획한다.
- 캐릭터별로 같은 상황에 대한 서로 다른 반응을 지정한다: 작은 실수 발견 → 숨기거나 인정하거나 고치려는 선택 → 친구의 반응. 모두 동시에 웃고 힘쓰는 포즈를 피한다.
- 차분하지만 서로 구별되는 색을 쓴다. 매번 귀리색·테라코타·청회색을 고정 조합으로 복제하지 않는다. 얼굴과 손이 재질 표현에 묻히지 않도록 한다.

## 생성 전 기획 — 예측문을 읽고 빈칸을 채운다
먼저 `context/forecasts/CHARACTER_DESIGN_ANALYSIS.md`를 매번 읽는다. 당일에 맞는 원칙 3개와 독립적으로 적용한 설계를 날짜별 캐릭터 문서에 기록한다. 유명 캐릭터 이름/이미지는 생성 프롬프트에 전달하지 않는다.
기획 결과와 완성된 생성 프롬프트를 `context/forecasts/characters-YYYY-MM-DD.md`에 함께 저장한다. 아래 문서 전문을 무작정 보내는 대신, 기획 후 하단 템플릿의 변수를 실제 값으로 치환한다.

- 오늘의 미래 갈등 한 문장: 기술명이 아니라 생활 속 선택/불편/가능성으로 표현.
- 팀의 공동 목표와 서로 다른 해결 방식. 2~3명, 역할을 매일 큰 수호자/중간 기술자/작은 길잡이로 고정하지 않는다.
- 각 인물: 이름, 바라는 것, 장점, 일을 꼬이게 하는 약점, 약점이 드러나는 행동, 친구에게 도움받는 순간.
- 외형: 서로 다른 실루엣·무게중심·크기·움직임. 색과 소품을 빼도 구별되도록 한다. 귀여움은 큰 눈만이 아니라 자세·망설임·노력·관계에서 만든다.
- 각 인물의 고정 특징은 3개 이내로 선명하게. 얼굴 위치, 팔다리 개수, 부착 위치, 좌우 비대칭의 방향, 몸/머리 비율을 명시. 장식이 신체 일부인지 탈착 소품인지 구분.
- 얼굴 없는 사물에 눈만 붙이기, 모든 캐릭터를 같은 봉제인형 재질로 만들기를 기본값으로 삼지 않는다. 재료감은 이야기에 필요한 만큼 선택하되 팀의 그림체는 통일.
- 시트에 보일 협력 사건 1개: 목표 → 구체적인 장애 → 서로 다른 행동 → 도움/반응. 캐릭터별 손·발·몸이 무엇과 접촉하는지 적는다.
- 3개월/6개월/1년/5년을 관통할 행동 아이디어를 문서에 기획하되, 시트에는 가장 대표적인 한 사건만 넣는다. 시간대별 의상은 바꿀 수 있어도 몸과 얼굴의 고정 특징은 유지.
- 인기 캐릭터에서 빌릴 것은 작은 크기에서의 인지성·간결한 형태·성격 대비 같은 일반 원칙뿐. 특정 캐릭터/작가/브랜드의 스타일 이름이나 외형 조합은 프롬프트에 넣지 않는다. 창작성·독점권 보장은 주장하지 않는다.

## 이미지 도구에 보낼 완성 템플릿

Create ONE production-ready original character model sheet for a Korean future-scenario picturebook.
This is a usable identity-and-acting reference, not a decorative poster or a finished story page.

STORY FOUNDATION
Forecast date: {{DATE}}.
Human-scale future tension: {{FUTURE_TENSION}}.
Shared team goal: {{TEAM_GOAL}}.
Relationship dynamic and lovable contradiction: {{RELATIONSHIP_AND_CONTRADICTIONS}}.
Everyday behavior that makes each character appealing outside this news topic: {{EVERYDAY_APPEAL}}.
Concrete design decisions derived from general character-design principles (no franchise names): {{PRINCIPLE_TO_DESIGN}}.
Distinctive differences from the last five published teams: {{NOVELTY_DECISIONS}}.
Quality-loop carryover from context/forecasts/character-quality/next-prompt-context.md: keep these hall-of-fame patterns: {{BEST_SHOT_PATTERNS}}. Avoid these repeated defects: {{AVOID_PATTERNS}}. Today's single-variable experiment: {{SINGLE_VARIABLE_EXPERIMENT}}.
These are fictional protagonists exploring possible futures, not mascots of real companies.

CAST — use these exact designs consistently in every view
{{For EACH of 2–3 characters insert:
Name / personality in everyday language / desire / strength / comic vulnerability expressed through a voluntary choice, not only a broken tool.
Body silhouette and center of gravity; head-to-body ratio; limb count and attachment positions.
Readable face geometry and eye/mouth placement; distinct reactions to the same small mistake. Two or three memorable fixed identity features, including distinctive facial geometry.
Named muted colors assigned to specific body regions; material finish.
Intrinsic anatomy versus removable prop; exact anatomical left/right for asymmetric features.
Signature movement and how another character helps them.}}
Relative standing heights: {{HEIGHT_RATIOS}}.
Avoid identical faces, identical body shapes, and props that are the only way to identify a character.

LAYOUT — landscape, generous separation, ivory background
Top approximately 55% (flexible, readability first): one clearly separated character column per character. Each column has a large full-body
three-quarter hero view and smaller FRONT, SIDE, BACK neutral model views. Match anatomy, proportions,
color placement and attachment points across views. Feet on a shared baseline for size comparison.
Show entire bodies without cropping. Keep props from hiding key silhouette features.
Middle approximately 25%: three acting poses per character: intent/curiosity, effort/frustration, and relief/affection.
Include readable facial close-ups, especially for the smallest character. Use whole-body acting: leaning weight, bent knees, counterbalance, gaze and mouth changes. Do not repeat the same smile.
{{CHARACTER_SPECIFIC_ACTING_POSES}}
Bottom approximately 20%: ONE compact cooperative scene showing {{COOPERATIVE_INCIDENT}}.
{{EXACT_CONTACTS_AND_REACTIONS}}
The team must physically affect the shared object and react to each other.
No spectators lined up, no identical smiles, no three unrelated solo actions.

ART DIRECTION
Warm, sophisticated, charming storybook illustration with {{CHOSEN_MATERIAL_LANGUAGE}}.
A deliberately selected harmonious palette: {{PALETTE_AND_FOCAL_CONTRAST}}. Soft muted color accents, clear readable silhouettes, thin brown lines, restrained texture. Do not default to the same oatmeal/terracotta/slate palette every day. Character charm and expressive faces must remain legible beneath material textures.
Retain appealing distinctive details without tiny decorative clutter. No neon, heavy black outlines,
harsh vignette, glossy toy advertising, busy scenery, or oversized title consuming the sheet.
Names in short clear Korean labels: {{NAMES}}. Only brief view labels and a small palette strip;
no paragraphs of lore or dense captions inside the image. Keep important design information visual.
Design entirely original creatures. No known-character lookalikes, real logos, or named franchise styles.
Priority when space is tight: identity consistency and readable bodies > acting > decorative details.
Return one final model sheet.

## 다음 단계 입력 계약
- 시트 결과와 이 설정 문서가 다음 미래 그림책의 정체성 기준이다. 이미지 도구의 실제 참조 입력으로 시트를 전달한다.
- 생성 후에는 시트 PNG 경로와 기획 문서 경로만 보고한다. 채점은 생성자와 다른 독립 판정자가 PNG 원본을 직접 열어 `context/forecasts/character-quality/RUBRIC.md`로 하루 1건 채점해 `python3 scripts/character_quality_log.py record --input <JSON>`으로 남긴다. 이 기록이 다음 날 `next-prompt-context.md`의 재료가 된다(비차단, 재생성 없음).
- 다음 장면 프롬프트에는 고정 특징/크기 비율과 장면별 접촉·반응을 함께 전달한다. 미래 기술 소품 때문에 몸까지 로봇으로 바꾸지 않는다.
- 프롬프트 개선만으로 완벽한 일관성을 보장했다고 말하지 않는다.
- 별도 육안/비전/OCR 품질 검수 및 검수 재생성은 추가하지 않는다. 시트를 다음 생성 입력으로 확인하는 행위와 품질 검수는 구분한다.
