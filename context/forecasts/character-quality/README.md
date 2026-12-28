# 캐릭터 시트 누적 품질 루프

2026-12-28 사용자 지시: "뉴스 제작물쪽 보면, 매일 신규 캐릭터 개발 있음, 계속 퀄리티가 좋아질수있도록 해줘".
매일 새로 만드는 미래예측 캐릭터 시트를 한 번 채점·기록하고, 그 기록을 **다음 날 생성 입력**으로 되먹이는 루프다. 문서만 쌓지 않고 `context/forecasts/WORKFLOW.md`의 실제 생성 단계와 `scripts/character_quality_log.py`가 연결한다.

## 루프 한눈에

```text
어제까지의 기록
  → next-prompt-context.md (스크립트가 자동 생성)
      · 명예의 전당 상위 3장의 '지킬 패턴'
      · 안티패턴 원장 상위 5개의 '고칠 점'
      · 최근 7일 체형·모티프·팔레트 중복 회피 목록
      · 어제 실험 결과 + 오늘의 단일 변수 실험 후보
  → [생성 에이전트] 오늘 기획·최종 프롬프트에 반영하고 실험 1개를 characters-YYYY-MM-DD.md에 먼저 선언
  → [생성 에이전트] 시트 PNG·그림책 생성·저장 후 **시트 PNG 경로와 기획 문서 경로만 보고** (채점·record 실행 안 함)
  → [독립 판정자 — 생성자와 다른 AI] PNG와 기획 문서를 직접 열고 6항목 100점 채점 (근거 필수)
  → [독립 판정자] python3 scripts/character_quality_log.py record --input <JSON>
      · scores.jsonl에 하루 1줄 누적 + 시트 PNG 원본 sha256 해시(sheet_sha256) 기록
      · 85점 이상이고 기존 상위 3보다 높을 때만 명예의 전당 교체
      · 반복 결함은 anti-patterns.jsonl에 1줄 누적
      · next-prompt-context.md·hall-of-fame.md 자동 재생성
  → 내일의 입력으로 반복
```

## 채점 주체 분리 — 생성자와 독립 판정자

7회 전략 회의 결론 "원본 근거 해시 + 독립 판정자 분리"에 따라, 시트를 만든 생성 에이전트와 채점자를 나눈다. 2026-12-28 레노버가 자기 시트를 91점으로 매겨 명예의 전당 2위에 오른 일이 있어(자기 가채점) 이 규칙을 추가했다.

| 역할 | 하는 일 | 하지 않는 일 |
|---|---|---|
| 생성 에이전트(레노버) | `next-prompt-context.md` 반영 · 단일 변수 실험 선언 · 시트/그림책 생성·저장 · **시트 PNG 경로와 기획 문서 경로 보고** | 채점, 채점 JSON 작성, `record` 실행, character-quality 파일 수정 |
| 독립 판정자(유자 또는 다른 AI) | PNG 원본과 기획 문서를 직접 열어 6항목 채점 · 항목별 근거 · `evaluator`에 자기 이름 · `record`/`validate` 실행 | 생성자가 매긴 점수를 그대로 옮겨 적기 |

- `record`는 채점 기록에 시트 PNG 원본의 sha256 해시(`sheet_sha256`)를 붙이고, `validate`가 파일 해시와 대조한다. 근거가 어느 PNG 원본에 붙은 것인지 고정한다.
- `evaluator`가 생성 에이전트(레노버)이면 `review_status`가 `needs_independent_review`여야 기록이 통과한다. 이런 자기 가채점 기록은 **명예의 전당 후보에서 제외**하고 `hall-of-fame.md`·`next-prompt-context.md`에 `(자기 가채점 · 독립 검증 대기)`로 표시하며, 따라할 패턴·평균·실험 후보 계산에 쓰지 않는다.
- 독립 판정자가 같은 날짜를 PNG 재확인으로 다시 채점하면 `record --input`을 같은 날짜로 실행해 `needs_independent_review` 기록을 교체할 수 있다(교체는 자기 가채점 대기 기록에만 허용).

## 파일

| 파일 | 역할 | 쓰는 주체 |
|---|---|---|
| `RUBRIC.md` | 100점 채점표·앵커·기록 규칙 | 사람(정적 문서) |
| `scores.jsonl` | 하루 1줄 채점 원장(append-only) | 독립 판정자의 `record` 스크립트 |
| `anti-patterns.jsonl` | 반복 결함 원장(발생 1건당 1줄) | 독립 판정자의 `record` 스크립트 |
| `hall-of-fame.json` | 명예의 전당 상태(85점 이상 상위 3) | `record`가 `scores.jsonl`에서 계산 |
| `hall-of-fame.md` | 명예의 전당 읽기용(자동 생성) | `render-context` |
| `next-prompt-context.md` | **다음 날 생성 전에 읽는 입력**(자동 생성) | `render-context` / `record` |

`hall-of-fame.md`와 `next-prompt-context.md`는 직접 편집하지 않는다. 데이터를 고친 뒤 `python3 scripts/character_quality_log.py render-context`로 다시 만든다.

## 매일 하는 일

### 1) 생성 전 — 읽고 선언한다

1. `context/forecasts/character-quality/next-prompt-context.md`를 읽는다. 전날 `record`가 자동으로 갱신해 두었고, 없거나 낡았으면 먼저 실행한다.
   ```bash
   python3 scripts/character_quality_log.py render-context
   ```
2. 명예의 전당 `keep` 패턴과 안티패턴 상위 5의 `fix`를 그날 기획과 최종 영어 프롬프트의 `{{BEST_SHOT_PATTERNS}}`, `{{AVOID_PATTERNS}}`에 반영한다. 최근 7일 중복 회피 목록도 확인한다.
3. **단일 변수 실험 1개**를 정해 `characters-YYYY-MM-DD.md`에 먼저 적는다. 한 번에 두 가지 이상 바꾸지 않는다.
   ```text
   - variable: (바꾸는 한 가지)
   - hypothesis: (이 변수가 어느 항목 점수를 올릴 것으로 보는지)
   - prompt_change: (최종 프롬프트에서 바뀌는 문장)
   - result: (생성 후 kept | dropped | inconclusive)
   ```

### 2) 생성 후 — 생성 에이전트는 경로만 보고한다

생성 에이전트(레노버)는 시트 PNG(`assets/future-characters-YYYY-MM-DD.png`)와 그림책 생성·저장을 마친 뒤 **시트 PNG 경로와 기획 문서(`context/forecasts/characters-YYYY-MM-DD.md`) 경로만 보고**한다. 채점하지 않고 `character_quality_log.py record`를 실행하지 않는다. `context/forecasts/character-quality/` 파일도 수정·커밋하지 않는다.

### 3) 독립 판정자 — 채점하고 기록한다

생성자와 다른 독립 판정자(유자 또는 다른 AI)가 시트 PNG 원본과 기획 문서를 직접 열어 확인한 뒤 임시 JSON(예: `$PREFIX/tmp/character-score-YYYY-MM-DD.json`)을 만들어 기록한다.

```bash
python3 scripts/character_quality_log.py record --input "$PREFIX/tmp/character-score-2026-12-28.json"
python3 scripts/character_quality_log.py validate
```

`record`는 검증에 실패하면 아무것도 쓰지 않는다. 성공하면 `scores.jsonl` 추가 → `anti-patterns.jsonl` 추가 → 명예의 전당 재계산 → `hall-of-fame.md`·`next-prompt-context.md` 재생성까지 한 번에 한다. 같은 날짜는 다시 추가할 수 없다(원장은 날짜 오름차순 append-only). 단, `needs_independent_review`(자기 가채점) 기록은 독립 판정자가 다시 채점해 같은 날짜로 교체할 수 있다.

기록 후 `character-quality/` 갱신 파일은 독립 판정자(또는 유자) 쪽 커밋에 포함한다. 생성 에이전트의 발행 커밋에는 섞지 않는다.

## 채점 JSON 형식

```json
{
  "date": "2026-12-28",
  "sheet": "assets/future-characters-2026-12-28.png",
  "design_doc": "context/forecasts/characters-2026-12-28.md",
  "names": ["이름1", "이름2"],
  "body_plans": ["bird", "mushroom_creature"],
  "motifs": ["umbrella", "rain"],
  "palette": ["rose", "kingfisher_blue"],
  "scores": {
    "silhouette": 17,
    "novelty": 13,
    "expression": 16,
    "storytelling": 13,
    "color": 13,
    "defects": 12
  },
  "total": 84,
  "evidence": {
    "silhouette": "실제로 본 그림의 어느 부분이 ...",
    "novelty": "...",
    "expression": "...",
    "storytelling": "...",
    "color": "...",
    "defects": "..."
  },
  "experiment": {
    "id": "exp-2026-12-28",
    "variable": "한글 라벨을 표준어 목록으로 고정",
    "hypothesis": "defects 항목이 14점 이상으로 오른다",
    "result": "kept",
    "note": "라벨 12개 모두 정상"
  },
  "keep": ["다음 날도 지킬 구체적 패턴", "두 번째 패턴"],
  "new_anti_patterns": [
    {
      "id": "garbled_label",
      "title": "시트 라벨에 비단어·오철자",
      "evidence": "assets/future-characters-2026-12-28.png — '...'",
      "fix": "라벨을 표준어 목록에서만 고른다"
    }
  ],
  "evaluator": "유자 (독립 판정자)",
  "notes": "선택 기록"
}
```

- `evaluator`에는 시트를 만들지 않은 독립 판정자 이름을 적는다. 생성 에이전트(레노버) 이름을 적으면 `review_status`가 `needs_independent_review`여야 하며, 그런 기록은 명예의 전당에서 빠진다.
- `review_status`는 선택 항목이다. 독립 판정 기록은 `independent_verified`(생략해도 독립 판정자 `evaluator`면 이 값으로 기록), 자기 가채점만 `needs_independent_review`.
- `sheet_sha256`은 입력에 없어도 `record`가 시트 PNG 파일에서 직접 계산해 기록한다. 입력에 적었다면 실제 파일 해시와 같아야 한다.

- `body_plans`·`motifs`·`palette`는 짧은 영문 snake_case id로 적는다. 같은 개념은 반드시 같은 id를 쓴다(예: 종이는 `paper`).
- `total`은 여섯 점수의 합과 같아야 한다.
- `keep`은 85점 이상일 때 **2개 이상** 필수다(명예의 전당에 들어갈 때 "지킬 패턴"이 된다).
- `experiment`는 2026-12-28 이후 기록에 필수다. `result`는 `kept`(채택) / `dropped`(폐기) / `inconclusive`(판정 보류) 중 하나.
- `new_anti_patterns`에는 오늘 새로 보인 반복 결함만 적는다. 같은 결함이 다시 나오면 같은 `id`로 그날 한 줄 더 적는다(누적 횟수 증가). 없으면 빈 배열이나 생략.

## 명예의 전당 규칙

- 100점 중 **85점 이상**만 후보. **상위 3장**만 유지.
- 후보는 독립 판정 기록만이다. 자기 가채점(`review_status: needs_independent_review`)은 점수가 높아도 명예의 전당에서 제외한다.
- 새 기록이 85점 이상이고 (자리가 남았거나) 현재 최저점보다 **높을 때만** 교체한다. 동점이면 새 기록으로 바꾸지 않는다. 교체 시 최저점(동점이면 오래된 날짜)이 빠진다.
- 명예의 전당 시트는 다음 날 **참조 이미지로 첨부하는 것이 아니라** `keep` 패턴 문장으로 참고한다. 참조 이미지는 그날 새 시트로 만든 그림책에서만 쓴다.
- 기준선(2026-12-28): 2026-12-19~12-27 최근 시트 8장(12-25 미발행)을 유자 보조가 직접 열어 본 채점 결과로 채웠다. 출발점이며 인기·품질 보증이 아니다.

## 안티패턴 원장 규칙

- 결함이 보일 때마다 `anti-patterns.jsonl`에 `{date, id, title, evidence, fix}` 1줄을 누적한다. `evidence`에는 파일과 실제로 본 라벨/부위를 적는다.
- `next-prompt-context.md`에는 `id`별로 묶어 **누적 횟수 → 최근 날짜** 순 **상위 5개**만 싣는다. 6개 이상이면 나머지는 원장에만 남는다.
- 상위 5에 든 `fix`는 그날 최종 프롬프트의 `{{AVOID_PATTERNS}}`에 넣는다.
- 한 번 나온 것도 원장에는 남기지만, 다음 날 프롬프트에 강제로 넣는 것은 상위 5개뿐이다.

## 단일 변수 실험과 프롬프트 진화 규칙

- 하루에 **변수 1개**만 바꾼다. 무엇을 바꿨는지(프롬프트 문장)와 어느 항목이 오를 것인지(가설)를 미리 적는다.
- `kept`: 그 변수를 다음 날 프롬프트 기본값으로 유지하고 `CHARACTER_SHEET_PROMPT.md`의 프롬프트 버전 이력에 한 줄 추가한다.
- `dropped`: 되돌리고 다음 실험으로 간다. 실패한 변수도 원장에 남긴다.
- `inconclusive`: 같은 변수만 한 번 더 확인한다.
- `next-prompt-context.md`는 최근 7일 평균에서 **가장 여유가 큰(가장 낮은) 항목**을 계산해 오늘 실험 후보를 제시한다. 최종 선택은 그날 기획자가 한다.
- 총점 하나가 아니라 **항목별 점수 변화**로 판정한다. 다른 항목이 크게 내려 총점이 오르지 않았으면 채택하지 않는다.

## 기존 '검수 제외'와의 관계

2026-11-16 사용자 지시("그림책의 별도 육안·비전·OCR 품질 검수와 QC_PASS 판정, 검수 목적 재생성을 생략")는 유지한다. 이 루프는 생성·저장·전달이 끝난 시트에 대해 **하루 1회 비차단 기록**만 남긴다.

- 점수가 낮거나 결함이 보여도 **재생성하지 않는다. 발행을 보류하지 않는다. QC_PASS 문구를 쓰지 않는다.**
- 별도 비전 모델·OCR 스크립트를 새로 돌리지 않는다. 생성자와 다른 독립 판정자(유자 또는 다른 AI)가 이미 만들어진 시트 PNG를 직접 열어 본 결과를 한 번 적는다.
- 품질 기록은 독립 판정자가 `record`로 남긴 뒤 별도 커밋으로 포함한다(생성 에이전트의 발행 커밋에는 섞지 않는다).

## 기준선 진단 요약 (2026-12-28 · 12-19~12-27 8장)

- 평균 **84.8점** (88·91·84·76·81·82·86·90). 85점 이상 4장 중 명예의 전당은 12-20(91)·12-27(90)·12-19(88).
- 2026-12-28 91점 기록(딸깍·비늘잠)은 생성 에이전트 레노버의 **자기 가채점**으로 `review_status: needs_independent_review`가 붙어 있다. 독립 판정자가 PNG 원본을 다시 열어 채점할 때까지 명예의 전당·평균·따라할 패턴에서 제외한다.
- 강점: 실루엣 대비와 하단 협력 장면은 대체로 좋다(12-19·12-20·12-27).
- 약점 1 — `defects`: 최근 7일 평균 11.2/15로 가장 낮다. 12-22 라벨 `세모슴(표정)`, 12-24 팔레트 라벨 `시트룸빛(뿔)` 같은 비단어가 실제로 나왔다.
- 약점 2 — `color` 계열 반복: 12-19·12-21·12-23·12-24·12-26 다섯 장의 주인공 주색이 보라·자주·오디 계열이었다(`purple_palette_repeat`).
- 약점 3 — `expression`·`storytelling`: 12-22처럼 포즈 캡션·장면 설명이 빠지면 급격히 떨어진다.
- 12-24 나루비의 사람 같은 입술·눈썹(`humanlike_face`), 12-23 보폭 얼굴 확대의 납작한 분리(`flat_face_inset`), 12-24→12-26 종이 소품 연속(`paper_prop_repeat`)이 원장에 남았다.

## 명령 요약

```bash
python3 scripts/character_quality_log.py validate        # 원장·명예의 전당·생성 md 일관성 검사
python3 scripts/character_quality_log.py record --input <record.json>
python3 scripts/character_quality_log.py render-context  # md 두 개 다시 생성
python3 scripts/character_quality_log.py status          # 최근 7일 요약
python3 -m unittest tests/test_character_quality_log.py
```
