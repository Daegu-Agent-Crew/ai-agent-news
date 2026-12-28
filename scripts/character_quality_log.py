#!/usr/bin/env python3
"""미래예측 캐릭터 시트 누적 품질 루프 (표준 라이브러리만 사용).

  validate        scores.jsonl / anti-patterns.jsonl / hall-of-fame.json / 생성 md 검사
  record           오늘 채점 JSON을 검증·추가하고 명예의 전당·안티패턴·다음 컨텍스트 갱신
  render-context   next-prompt-context.md / hall-of-fame.md 다시 생성
  status           최근 7일 요약 출력

기존 '검수 제외'(2026-11-16)를 바꾸지 않는다. 이 스크립트는 생성·전달을 막지 않는 기록 도구이며
QC_PASS·검수 목적 재생성·발행 보류를 하지 않는다. 규칙 문서:
context/forecasts/character-quality/README.md, RUBRIC.md
"""
from __future__ import annotations

import argparse
from datetime import date, timedelta
import hashlib
import json
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
STORE_REL = Path("context/forecasts/character-quality")

RUBRIC = (
    ("silhouette", "실루엣 식별력 (작은 썸네일)", 20),
    ("novelty", "최근 7일 캐릭터와 중복 회피", 15),
    ("expression", "표정·포즈 다양성", 20),
    ("storytelling", "의상·소품 스토리텔링", 15),
    ("color", "색감 조화", 15),
    ("defects", "글자·손·기형 결함 없음", 15),
)
RUBRIC_IDS = tuple(x[0] for x in RUBRIC)
RUBRIC_MAX = {x[0]: x[2] for x in RUBRIC}
RUBRIC_LABEL = {x[0]: x[1] for x in RUBRIC}
TOTAL_MAX = sum(RUBRIC_MAX.values())
assert TOTAL_MAX == 100

HOF_MIN_SCORE = 85
HOF_SIZE = 3
WINDOW_DAYS = 7
ANTI_TOP_N = 5
LOOP_START = date(2026, 12, 28)
EXPERIMENT_RESULTS = ("kept", "dropped", "inconclusive")
REVIEW_INDEPENDENT = "independent_verified"
REVIEW_PENDING = "needs_independent_review"
REVIEW_STATUSES = (REVIEW_INDEPENDENT, REVIEW_PENDING)
GENERATOR_MARKERS = ("레노버", "lenovo", "생성 에이전트", "생성에이전트", "generator")
TIERS = ((90, "기준점"), (85, "좋음"), (75, "보통"), (60, "개선 필요"), (0, "재설계"))

FOCUS_HINT = {
    "silhouette": "고유 윤곽 1개(갓·꼬리·부리 등)를 더 크고 단순한 기본형으로 고정해 작은 크기에서도 남게 한다.",
    "novelty": "최근 7일에서 겹치는 체형·모티프 축 1개를 다른 계열로 바꾼다.",
    "expression": "인물마다 큰 얼굴 확대에 감정 이름을 붙이고, 전신 연기 3종에서 같은 미소를 금지한다.",
    "storytelling": "하단 협력 장면에 접촉·반응 캡션 한 줄과 사건 소품 1개를 더한다.",
    "color": "주인공 주색을 최근 7일 팔레트에 없는 계열 하나로 바꾼다.",
    "defects": "시트에 넣을 한글 라벨을 짧은 표준어 목록으로 프롬프트에 고정하고 비단어·오철자를 금지한다.",
}

DATE_RE = re.compile(r"^\d{4}-\d{2}-\d{2}$")
ID_RE = re.compile(r"^[a-z][a-z0-9_]*$")
SHA256_RE = re.compile(r"^[0-9a-f]{64}$")
PNG_MAGIC = b"\x89PNG\r\n\x1a\n"

RECORD_KEYS = ("date", "sheet", "design_doc", "names", "body_plans", "motifs",
               "palette", "scores", "total", "evidence", "experiment", "keep",
               "baseline", "evaluator", "review_status", "sheet_sha256", "notes")
INPUT_KEYS = RECORD_KEYS + ("new_anti_patterns",)
ANTI_KEYS = ("date", "id", "title", "evidence", "fix")
EXPERIMENT_KEYS = ("id", "variable", "hypothesis", "result", "note")
HOF_KEYS = ("schema_version", "min_score", "size", "entries")
HOF_ENTRY_KEYS = ("date", "names", "total", "sheet", "design_doc", "keep")


class QualityError(Exception):
    pass


def parse_date(text) -> date:
    if not isinstance(text, str) or not DATE_RE.match(text):
        raise QualityError(f"날짜 형식이 아닙니다(YYYY-MM-DD): {text!r}")
    try:
        return date.fromisoformat(text)
    except ValueError as exc:
        raise QualityError(f"존재하지 않는 날짜입니다: {text!r}") from exc


def tier(total: int) -> str:
    for floor, name in TIERS:
        if total >= floor:
            return name
    return TIERS[-1][1]


def is_generator_evaluator(evaluator) -> bool:
    """평가자 이름이 시트를 만든 생성 에이전트를 가리키는지."""
    if not isinstance(evaluator, str):
        return False
    low = evaluator.lower()
    return any(marker in low for marker in GENERATOR_MARKERS)


def pending_review(rec: dict) -> bool:
    """생성 에이전트의 자기 가채점이라 독립 판정 대기 중인 기록."""
    return rec.get("review_status") == REVIEW_PENDING


def pending_review_records(records: list) -> list:
    return [r for r in sorted(records, key=lambda r: r["date"]) if pending_review(r)]


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def store_dir(root: Path) -> Path:
    return Path(root) / STORE_REL


def paths(root: Path) -> dict:
    d = store_dir(root)
    return {
        "dir": d,
        "scores": d / "scores.jsonl",
        "anti": d / "anti-patterns.jsonl",
        "hof_json": d / "hall-of-fame.json",
        "hof_md": d / "hall-of-fame.md",
        "context": d / "next-prompt-context.md",
    }


def read_jsonl(path: Path) -> list:
    items = []
    if not path.exists():
        return items
    for n, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
        if not line.strip():
            continue
        try:
            obj = json.loads(line)
        except json.JSONDecodeError as exc:
            raise QualityError(f"{path.name}:{n}: JSON 파싱 실패 — {exc}") from exc
        if not isinstance(obj, dict):
            raise QualityError(f"{path.name}:{n}: JSON 객체가 아닙니다")
        items.append(obj)
    return items


def write_text_atomic(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_name(path.name + ".tmp")
    tmp.write_text(text, encoding="utf-8", newline="\n")
    tmp.replace(path)


def write_jsonl_atomic(path: Path, items: list) -> None:
    text = "".join(json.dumps(x, ensure_ascii=False) + "\n" for x in items)
    write_text_atomic(path, text)


def write_json_atomic(path: Path, obj) -> None:
    write_text_atomic(path, json.dumps(obj, ensure_ascii=False, indent=2) + "\n")


def _id_list_errors(name: str, value, lo: int, hi: int) -> list:
    errs = []
    if not isinstance(value, list) or not (lo <= len(value) <= hi):
        return [f"{name}: 문자열 목록 {lo}~{hi}개여야 합니다"]
    for v in value:
        if not isinstance(v, str) or not ID_RE.match(v):
            errs.append(f"{name}: 소문자 snake_case id가 아닙니다 — {v!r}")
    if len(set(value)) != len(value):
        errs.append(f"{name}: 중복 id가 있습니다")
    return errs


def experiment_errors(exp) -> list:
    if exp is None:
        return []
    if not isinstance(exp, dict):
        return ["experiment: 객체 또는 null이어야 합니다"]
    errs = []
    for key in exp:
        if key not in EXPERIMENT_KEYS:
            errs.append(f"experiment: 알 수 없는 키 — {key}")
    for key in ("variable", "hypothesis", "result"):
        if key not in exp:
            errs.append(f"experiment.{key}: 필수")
    if "variable" in exp and (not isinstance(exp["variable"], str) or len(exp["variable"].strip()) < 2):
        errs.append("experiment.variable: 2자 이상 문자열")
    if "hypothesis" in exp and (not isinstance(exp["hypothesis"], str) or len(exp["hypothesis"].strip()) < 5):
        errs.append("experiment.hypothesis: 5자 이상 문자열")
    if "result" in exp and exp["result"] not in EXPERIMENT_RESULTS:
        errs.append(f"experiment.result: {'|'.join(EXPERIMENT_RESULTS)} 중 하나")
    for key in ("id", "note"):
        if key in exp and not isinstance(exp[key], str):
            errs.append(f"experiment.{key}: 문자열")
    return errs


def anti_item_errors(item, day: str) -> list:
    if not isinstance(item, dict):
        return ["new_anti_patterns 항목: 객체여야 합니다"]
    errs = []
    for key in item:
        if key not in ANTI_KEYS:
            errs.append(f"new_anti_patterns: 알 수 없는 키 — {key}")
    for key in ("id", "title", "evidence", "fix"):
        if key not in item:
            errs.append(f"new_anti_patterns.{key}: 필수")
    if "id" in item and (not isinstance(item["id"], str) or not ID_RE.match(item["id"])):
        errs.append(f"new_anti_patterns.id: snake_case id가 아닙니다 — {item['id']!r}")
    for key in ("title", "evidence", "fix"):
        if key in item and (not isinstance(item[key], str) or not item[key].strip()):
            errs.append(f"new_anti_patterns.{key}: 비어 있지 않은 문자열")
    if "date" in item and item["date"] != day:
        errs.append(f"new_anti_patterns.date: 기록 날짜({day})와 달라야 하면 안 됩니다 — {item['date']}")
    return errs


def _check_sheet_and_doc(rec: dict, root: Path) -> list:
    errs = []
    day = rec.get("date", "")
    sheet = rec.get("sheet")
    expected_sheet = re.compile(rf"^assets/future-characters-{re.escape(str(day))}(?:-[a-z0-9-]+)?\.png$")
    if not isinstance(sheet, str) or not expected_sheet.match(sheet):
        errs.append(f"sheet: assets/future-characters-{day}.png 형식이어야 합니다 — {sheet!r}")
    else:
        p = root / sheet
        if not p.is_file():
            errs.append(f"sheet: 파일이 없습니다 — {sheet}")
        else:
            with p.open("rb") as fh:
                if fh.read(8) != PNG_MAGIC:
                    errs.append(f"sheet: PNG가 아닙니다 — {sheet}")
    doc = rec.get("design_doc")
    expected_doc = re.compile(rf"^context/forecasts/characters-{re.escape(str(day))}(?:-[a-z0-9-]+)?\.md$")
    if not isinstance(doc, str) or not expected_doc.match(doc):
        errs.append(f"design_doc: context/forecasts/characters-{day}.md 형식이어야 합니다 — {doc!r}")
    elif not (root / doc).is_file():
        errs.append(f"design_doc: 파일이 없습니다 — {doc}")
    return errs


def record_errors(rec, root: Path, allowed_keys=INPUT_KEYS) -> list:
    if not isinstance(rec, dict):
        return ["기록: JSON 객체여야 합니다"]
    errs = []
    for key in rec:
        if key not in allowed_keys:
            errs.append(f"알 수 없는 키 — {key}")
    for key in ("date", "sheet", "design_doc", "names", "body_plans", "motifs",
                "palette", "scores", "total", "evidence", "evaluator"):
        if key not in rec:
            errs.append(f"{key}: 필수")
    if "date" in rec:
        try:
            parse_date(rec["date"])
        except QualityError as exc:
            errs.append(str(exc))
    if errs and any(e.startswith(("date", "날짜")) for e in errs):
        return errs
    if "date" in rec and "sheet" in rec:
        errs += _check_sheet_and_doc(rec, root)

    names = rec.get("names")
    if "names" in rec:
        if not isinstance(names, list) or not (1 <= len(names) <= 4) or any(
                not isinstance(x, str) or not x.strip() for x in names):
            errs.append("names: 1~4개의 비어 있지 않은 이름")
        elif len(set(names)) != len(names):
            errs.append("names: 이름이 중복됩니다")

    if "body_plans" in rec:
        errs += _id_list_errors("body_plans", rec["body_plans"], 1, 8)
    if "motifs" in rec:
        errs += _id_list_errors("motifs", rec["motifs"], 1, 8)
    if "palette" in rec:
        errs += _id_list_errors("palette", rec["palette"], 1, 8)

    scores = rec.get("scores")
    total_ok = False
    if "scores" in rec:
        if not isinstance(scores, dict):
            errs.append("scores: 객체여야 합니다")
        else:
            if set(scores) != set(RUBRIC_IDS):
                errs.append(f"scores: 항목은 {', '.join(RUBRIC_IDS)} 여섯 개여야 합니다 — {sorted(scores)}")
            for key in RUBRIC_IDS:
                if key not in scores:
                    continue
                v = scores[key]
                if isinstance(v, bool) or not isinstance(v, int):
                    errs.append(f"scores.{key}: 정수여야 합니다 — {v!r}")
                elif not (0 <= v <= RUBRIC_MAX[key]):
                    errs.append(f"scores.{key}: 0~{RUBRIC_MAX[key]} 범위 — {v}")
            if all(k in scores and isinstance(scores[k], int) and not isinstance(scores[k], bool) for k in RUBRIC_IDS):
                expected = sum(scores[k] for k in RUBRIC_IDS)
                if rec.get("total") != expected:
                    errs.append(f"total: 항목 합계 {expected}와 다릅니다 — {rec.get('total')!r}")
                else:
                    total_ok = True

    evidence = rec.get("evidence")
    if "evidence" in rec:
        if not isinstance(evidence, dict):
            errs.append("evidence: 객체여야 합니다")
        else:
            if set(evidence) != set(RUBRIC_IDS):
                errs.append(f"evidence: 항목별 근거는 {', '.join(RUBRIC_IDS)} 여섯 개여야 합니다")
            for key in RUBRIC_IDS:
                if key in evidence:
                    v = evidence[key]
                    if not isinstance(v, str) or len(v.strip()) < 8:
                        errs.append(f"evidence.{key}: 실제로 본 근거를 8자 이상 적어야 합니다")

    if "evaluator" in rec and (not isinstance(rec["evaluator"], str) or not rec["evaluator"].strip()):
        errs.append("evaluator: 비어 있지 않은 문자열")

    review_status = rec.get("review_status")
    if "review_status" in rec and review_status not in REVIEW_STATUSES:
        errs.append(f"review_status: {'|'.join(REVIEW_STATUSES)} 중 하나여야 합니다 — {review_status!r}")
    evaluator = rec.get("evaluator")
    if isinstance(evaluator, str) and is_generator_evaluator(evaluator) and review_status != REVIEW_PENDING:
        errs.append("evaluator: 생성 에이전트는 채점자가 아닙니다 — 생성자와 다른 독립 판정자(유자 또는 다른 AI)가 채점해야 하며, 자기 가채점을 남기려면 review_status를 needs_independent_review로 표시하세요")

    if "sheet_sha256" in rec:
        digest = rec.get("sheet_sha256")
        if not isinstance(digest, str) or not SHA256_RE.match(digest):
            errs.append("sheet_sha256: 소문자 16진수 64자여야 합니다")
        else:
            sheet_name = rec.get("sheet")
            sheet_path = root / sheet_name if isinstance(sheet_name, str) else None
            if sheet_path is not None and sheet_path.is_file():
                actual = sha256_file(sheet_path)
                if actual != digest:
                    errs.append(f"sheet_sha256: 원본 시트 PNG 해시와 다릅니다 — 기록 {digest[:12]}… ≠ 실제 {actual[:12]}…")

    day = rec.get("date")
    try:
        day_date = parse_date(day) if isinstance(day, str) else None
    except QualityError:
        day_date = None
    exp = rec.get("experiment")
    errs += experiment_errors(exp)
    if day_date is not None:
        if day_date >= LOOP_START:
            if exp is None:
                errs.append(f"experiment: {LOOP_START.isoformat()} 이후 기록에는 단일 변수 실험이 필수입니다")
            elif isinstance(exp, dict) and exp.get("result") not in EXPERIMENT_RESULTS:
                errs.append("experiment.result: 생성 후 kept|dropped|inconclusive로 남겨야 합니다")
        elif exp is not None and isinstance(exp, dict):
            if exp.get("result") not in EXPERIMENT_RESULTS:
                errs.append("experiment.result: kept|dropped|inconclusive 중 하나")

    keep = rec.get("keep")
    if "keep" in rec:
        if not isinstance(keep, list) or any(not isinstance(x, str) or not x.strip() for x in keep):
            errs.append("keep: 비어 있지 않은 문자열 목록")
        elif total_ok and rec.get("total", 0) >= HOF_MIN_SCORE and len(keep) < 2:
            errs.append(f"keep: {HOF_MIN_SCORE}점 이상 기록은 지킬 패턴을 2개 이상 적어야 합니다")
        elif len(keep) > 6:
            errs.append("keep: 6개 이하")
    elif total_ok and rec.get("total", 0) >= HOF_MIN_SCORE:
        errs.append(f"keep: {HOF_MIN_SCORE}점 이상 기록은 지킬 패턴 2개 이상이 필수입니다")

    if "baseline" in rec and not isinstance(rec["baseline"], bool):
        errs.append("baseline: true/false")
    if "notes" in rec and not isinstance(rec["notes"], str):
        errs.append("notes: 문자열")

    anti = rec.get("new_anti_patterns")
    if anti is not None:
        if not isinstance(anti, list):
            errs.append("new_anti_patterns: 목록이어야 합니다")
        else:
            seen = set()
            for item in anti:
                errs += anti_item_errors(item, str(day))
                if isinstance(item, dict) and isinstance(item.get("id"), str):
                    if item["id"] in seen:
                        errs.append(f"new_anti_patterns: 같은 날 같은 id 중복 — {item['id']}")
                    seen.add(item["id"])
    return errs


def anti_line_errors(line: dict, known_dates: set) -> list:
    errs = []
    if set(line) != set(ANTI_KEYS):
        errs.append(f"키가 {', '.join(ANTI_KEYS)}와 달라야 합니다 — 실제 {sorted(line)}")
    for key in ("id", "title", "evidence", "fix"):
        if key in line and (not isinstance(line[key], str) or not line[key].strip()):
            errs.append(f"{key}: 비어 있지 않은 문자열")
    if "id" in line and (not isinstance(line["id"], str) or not ID_RE.match(line["id"])):
        errs.append(f"id: snake_case가 아닙니다 — {line['id']!r}")
    if "date" in line:
        try:
            parse_date(line["date"])
        except QualityError as exc:
            errs.append(str(exc))
        if line["date"] not in known_dates:
            errs.append(f"date: scores.jsonl에 없는 날짜 — {line['date']}")
    return errs


def recent_before(records: list, day: date, days: int = WINDOW_DAYS) -> list:
    out = []
    for r in records:
        d = date.fromisoformat(r["date"])
        if 1 <= (day - d).days <= days:
            out.append(r)
    return out


def duplicate_warnings(rec: dict, previous: list) -> list:
    warnings = []
    for prev in previous:
        for kind, label in (("body_plans", "체형"), ("motifs", "모티프")):
            shared = sorted(set(rec.get(kind, [])) & set(prev.get(kind, [])))
            for item in shared:
                warnings.append(f"{label} '{item}'이(가) {prev['date']} 기록과 7일 내 겹침")
        shared_pal = sorted(set(rec.get("palette", [])) & set(prev.get("palette", [])))
        if len(shared_pal) >= 2:
            warnings.append(f"팔레트 {len(shared_pal)}색이 {prev['date']}와 겹침: {', '.join(shared_pal)}")
    # 같은 메시지가 여러 번 나오지 않게 순서를 유지한 채 중복 제거
    return list(dict.fromkeys(warnings))


def compute_hof(records: list) -> list:
    entries = []
    for rec in sorted(records, key=lambda r: r["date"]):
        total = rec["total"]
        if total < HOF_MIN_SCORE or pending_review(rec):
            continue
        if len(entries) < HOF_SIZE:
            entries.append(_hof_entry(rec))
        else:
            lowest = min(entries, key=lambda e: (e["total"], e["date"]))
            if total > lowest["total"]:
                entries.remove(lowest)
                entries.append(_hof_entry(rec))
    entries.sort(key=lambda e: (-e["total"], e["date"]))
    return entries


def _hof_entry(rec: dict) -> dict:
    return {
        "date": rec["date"],
        "names": list(rec["names"]),
        "total": rec["total"],
        "sheet": rec["sheet"],
        "design_doc": rec["design_doc"],
        "keep": list(rec.get("keep", [])),
    }


def group_anti(anti: list) -> list:
    groups = {}
    for line in anti:
        g = groups.setdefault(line["id"], {"id": line["id"], "count": 0, "dates": [],
                                           "first_date": line["date"], "last_date": line["date"],
                                           "title": line["title"], "evidence": line["evidence"],
                                           "fix": line["fix"], "history": []})
        g["count"] += 1
        g["dates"].append(line["date"])
        g["history"].append((line["date"], line["evidence"]))
        if line["date"] < g["first_date"]:
            g["first_date"] = line["date"]
        if line["date"] >= g["last_date"]:
            g["last_date"] = line["date"]
            g["title"] = line["title"]
            g["evidence"] = line["evidence"]
            g["fix"] = line["fix"]
    out = list(groups.values())
    out.sort(key=lambda g: (-g["count"], -date.fromisoformat(g["last_date"]).toordinal(), g["id"]))
    for g in out:
        g["dates"] = sorted(g["dates"])
        g["history"] = sorted(g["history"])
    return out


def render_hof_md(hof: list, pending=()) -> str:
    lines = [
        "# 캐릭터 시트 명예의 전당 (자동 생성)",
        "",
        f"`scores.jsonl`에서 100점 만점 중 **{HOF_MIN_SCORE}점 이상** 상위 {HOF_SIZE}장만 남긴다. 생성자와 다른 독립 판정자가 시트를 직접 열어 매긴 기록의 기준점이며 인기·품질 보증이 아니다.",
        f"생성 에이전트의 자기 가채점(`review_status: {REVIEW_PENDING}`)은 명예의 전당에서 제외하고 아래 '독립 검증 대기'에 따로 표시한다.",
        "이 파일은 `python3 scripts/character_quality_log.py render-context`가 `hall-of-fame.json`에서 다시 만든다. 직접 편집하지 않는다. 채점표는 [RUBRIC.md](RUBRIC.md).",
        "",
    ]
    if not hof:
        lines.append(f"아직 {HOF_MIN_SCORE}점 이상 독립 판정 기록이 없다.")
    for i, e in enumerate(hof, 1):
        lines.append(f"## {i}. {e['date']} — {' · '.join(e['names'])} · {e['total']}점")
        lines.append("")
        lines.append(f"- 시트: [assets/future-characters-{e['date']}.png](../../../{e['sheet']}) · 설계: [characters-{e['date']}.md](../characters-{e['date']}.md)")
        lines.append("- 지킬 패턴:")
        for k in e["keep"]:
            lines.append(f"  - {k}")
        lines.append("")
    pending = sorted(pending, key=lambda r: r["date"])
    if pending:
        lines.append("## 독립 검증 대기 — 자기 가채점 (명예의 전당 제외)")
        lines.append("")
        lines.append("생성 에이전트가 스스로 매긴 점수다. 독립 판정자가 PNG 원본을 직접 열어 다시 채점하기 전까지 명예의 전당·따라할 패턴으로 쓰지 않는다.")
        lines.append("")
        for r in pending:
            lines.append(f"- {r['date']} — {' · '.join(r['names'])} · {r['total']}점 (자기 가채점 · 독립 검증 대기) · 시트: [assets/future-characters-{r['date']}.png](../../../{r['sheet']}) · 설계: [characters-{r['date']}.md](../characters-{r['date']}.md)")
    return "\n".join(lines).rstrip() + "\n"


def render_context_md(records: list, anti: list, as_of: str) -> str:
    records = sorted([r for r in records if r["date"] <= as_of], key=lambda r: r["date"])
    if not records:
        raise QualityError("기준일 이전에 기록된 점수가 없어 컨텍스트를 만들 수 없습니다")
    as_of_d = date.fromisoformat(as_of)
    next_d = as_of_d + timedelta(days=1)
    win_start = (as_of_d - timedelta(days=WINDOW_DAYS - 1)).isoformat()
    window = [r for r in records if r["date"] >= win_start]
    hof = compute_hof(records)
    pending = [r for r in records if pending_review(r)]
    grouped = group_anti(anti)
    top = grouped[:ANTI_TOP_N]
    rest = grouped[ANTI_TOP_N:]
    last_tag = " · 자기 가채점(독립 검증 대기)" if pending_review(records[-1]) else ""

    lines = [
        "# 다음 캐릭터 시트 프롬프트 컨텍스트 (자동 생성)",
        "",
        f"기준일: {as_of} (마지막 기록{last_tag}) · 다음 생성일: {next_d.isoformat()}",
        "이 파일은 `python3 scripts/character_quality_log.py`가 `scores.jsonl`·`anti-patterns.jsonl`·`hall-of-fame.json`에서 만든다. 직접 편집하지 않는다. "
        "매일 미래예측 캐릭터 시트 생성 전에 생성 에이전트가 읽고 `context/forecasts/CHARACTER_SHEET_PROMPT.md` v5의 `{BEST_SHOT_PATTERNS}`·`{AVOID_PATTERNS}`·`{SINGLE_VARIABLE_EXPERIMENT}`를 이 내용으로 채운다. 참조 이미지를 첨부하지 않는 텍스트 대체가 아니다. "
        "생성 에이전트는 채점·기록을 하지 않는다 — 채점은 생성자와 다른 독립 판정자(유자 또는 다른 AI)가 PNG 원본을 직접 열어 한다.",
        "",
        f"## 1. 명예의 전당 — 따라할 기준점 (100점 중 {HOF_MIN_SCORE}점 이상, 상위 {HOF_SIZE}, 독립 판정 기록만)",
        "",
    ]
    if not hof:
        lines.append(f"아직 {HOF_MIN_SCORE}점 이상 독립 판정 기록이 없다.")
    for i, e in enumerate(hof, 1):
        lines.append(f"### {i}. {e['date']} — {' · '.join(e['names'])} · {e['total']}점")
        lines.append(f"- 시트: [assets/future-characters-{e['date']}.png](../../../{e['sheet']}) · 설계: [characters-{e['date']}.md](../characters-{e['date']}.md)")
        for k in e["keep"]:
            lines.append(f"- 지킬 패턴: {k}")
        lines.append("")
    lines.append(f"읽기용 문서: [hall-of-fame.md](hall-of-fame.md)")
    lines.append("")
    if pending:
        lines.append("### 독립 검증 대기 — 자기 가채점 (명예의 전당 제외 · 따라할 패턴으로 쓰지 않음)")
        lines.append("")
        for r in pending:
            lines.append(f"- {r['date']} — {' · '.join(r['names'])} · {r['total']}점 (자기 가채점 · 독립 검증 대기) · 시트: [assets/future-characters-{r['date']}.png](../../../{r['sheet']}) · 설계: [characters-{r['date']}.md](../characters-{r['date']}.md)")
        lines.append("독립 판정자가 PNG 원본을 직접 열어 다시 채점하기 전까지 이 기록의 점수·지킬 패턴을 다음 프롬프트의 근거로 쓰지 않는다.")
        lines.append("")

    lines += [
        f"## 2. 피할 패턴 — 최근 상위 {ANTI_TOP_N} (안티패턴 원장)",
        "",
        "원장 전체: [anti-patterns.jsonl](anti-patterns.jsonl) · 누적 횟수 → 최근 날짜 순. 각 `고칠 점`을 오늘 최종 프롬프트의 `{AVOID_PATTERNS}`에 넣는다.",
        "",
    ]
    if not top:
        lines.append("기록된 안티패턴이 없다.")
        lines.append("")
    else:
        lines.append("| 순위 | id | 패턴 | 누적 | 마지막 | 고칠 점 |")
        lines.append("|---:|---|---|---:|---|---|")
        for i, g in enumerate(top, 1):
            lines.append(f"| {i} | `{g['id']}` | {g['title']} | {g['count']}회 | {g['last_date']} | {g['fix']} |")
        lines.append("")
        for i, g in enumerate(top, 1):
            lines.append(f"### {i}. `{g['id']}` — {g['title']} ({g['count']}회, 마지막 {g['last_date']})")
            lines.append(f"- 고칠 점: {g['fix']}")
            lines.append("- 실제 근거(최근 3건):")
            for d, ev in g["history"][-3:]:
                lines.append(f"  - {d}: {ev}")
            lines.append(f"- 발생 날짜: {', '.join(g['dates'])}")
            lines.append("")
        if rest:
            lines.append("상위 5 밖(원장에만 기록, 오늘 프롬프트 강제 아님): " + ", ".join(f"`{g['id']}`({g['count']}회)" for g in rest))
            lines.append("")

    lines += [
        f"## 3. 최근 {WINDOW_DAYS}일 중복 회피 목록 ({win_start} ~ {as_of})",
        "",
        "| 날짜 | 이름 | 체형 | 모티프 | 팔레트 | 점수 |",
        "|---|---|---|---|---|---|",
    ]
    for r in window:
        score_cell = f"{r['total']} (자기 가채점 · 독립 검증 대기)" if pending_review(r) else str(r["total"])
        lines.append("| {date} | {names} | {bp} | {mo} | {pa} | {total} |".format(
            date=r["date"], names=" · ".join(r["names"]),
            bp=", ".join(r["body_plans"]), mo=", ".join(r["motifs"]),
            pa=", ".join(r["palette"]), total=score_cell))
    lines.append("")
    if pending:
        lines.append("- 점수 열에 '자기 가채점 · 독립 검증 대기'로 표시된 행의 점수는 참고하지 않는다. 체형·모티프·팔레트는 실제 시트의 사실이므로 중복 회피에 그대로 쓴다.")
    counts = {}
    for r in window:
        for kind in ("body_plans", "motifs", "palette"):
            for item in r[kind]:
                c = counts.setdefault((kind, item), {"dates": [], "kind": kind, "item": item})
                c["dates"].append(r["date"])
    multi = sorted([c for c in counts.values() if len(c["dates"]) >= 2],
                   key=lambda c: (-len(c["dates"]), c["kind"], c["item"]))
    single = sorted([c for c in counts.values() if len(c["dates"]) == 1],
                    key=lambda c: (c["kind"], c["item"]))
    kind_label = {"body_plans": "체형", "motifs": "모티프", "palette": "팔레트"}
    if multi:
        lines.append("- 2회 이상 사용(이번 주 금지): " + "; ".join(
            f"{kind_label[c['kind']]} `{c['item']}` ×{len(c['dates'])} ({', '.join(c['dates'])})" for c in multi))
    else:
        lines.append("- 2회 이상 사용: 없음")
    if single:
        lines.append("- 1회 사용(가급적 다른 계열): " + "; ".join(
            f"{kind_label[c['kind']]} `{c['item']}` ({c['dates'][0]})" for c in single))
    lines.append("- 7일 내 한 번 쓴 id는 다른 계열로 바꾸고, 두 번 이상 쓴 id는 이번 주 금지한다.")
    lines.append("")

    lines += [
        "## 4. 점수 추이와 오늘의 단일 변수 실험",
        "",
        "| 날짜 | 이름 | 총점 | 등급 | " + " | ".join(RUBRIC_IDS) + " |",
        "|---|---|---:|---|" + "---:|" * len(RUBRIC_IDS),
    ]
    for r in window:
        total_cell = f"{r['total']} (자기 가채점)" if pending_review(r) else str(r["total"])
        tier_cell = "독립 검증 대기" if pending_review(r) else tier(r["total"])
        lines.append("| {date} | {names} | {total} | {tier} | ".format(
            date=r["date"], names=" · ".join(r["names"]), total=total_cell, tier=tier_cell)
            + " | ".join(str(r["scores"][k]) for k in RUBRIC_IDS) + " |")
    lines.append("")
    scored = [r for r in window if not pending_review(r)]
    avg_note = ""
    if not scored:
        scored = window
        avg_note = " (독립 판정 기록이 아직 없어 자기 가채점 값을 참고로만 계산)"
    avg = {}
    for k in RUBRIC_IDS:
        avg[k] = sum(r["scores"][k] for r in scored) / len(scored)
    lines.append("- 최근 7일 평균(독립 판정 기록 기준): " + " · ".join(
        f"{k} {avg[k]:.1f}/{RUBRIC_MAX[k]}" for k in RUBRIC_IDS) + avg_note)
    pending_in_window = len(window) - len(scored)
    if pending_in_window > 0 and scored is not window:
        lines.append(f"- 자기 가채점 · 독립 검증 대기 기록 {pending_in_window}건은 평균과 실험 후보 계산에서 제외했다.")
    focus = max(RUBRIC_IDS, key=lambda k: ((RUBRIC_MAX[k] - avg[k]) / RUBRIC_MAX[k], RUBRIC_IDS.index(k)))
    gap = RUBRIC_MAX[focus] - avg[focus]
    lines.append(f"- 가장 여유가 큰 항목(오늘 실험 후보): **{focus} — {RUBRIC_LABEL[focus]}** (평균 {avg[focus]:.1f}/{RUBRIC_MAX[focus]}, 여유 {gap:.1f}점)")
    lines.append(f"- 실험 후보 한 줄: {FOCUS_HINT[focus]}")
    latest = records[-1]
    exp = latest.get("experiment")
    if isinstance(exp, dict):
        note = f" — {exp['note']}" if exp.get("note") else ""
        latest_tag = " · 자기 가채점 · 독립 검증 대기" if pending_review(latest) else ""
        lines.append(f"- 최근 실험({latest['date']}{latest_tag}): `{exp.get('id', '')}` {exp['variable']} → **{exp['result']}**{note}")
        if pending_review(latest):
            lines.append("  → 자기 가채점 결과다. 독립 판정자가 다시 채점하기 전에는 이 결과를 근거로 프롬프트 기본값을 승격하지 않는다.")
        if exp["result"] == "kept":
            lines.append("  → 어제 채택된 변수는 오늘 프롬프트 기본값으로 유지하고, 새 변수는 하나만 더한다.")
        elif exp["result"] == "dropped":
            lines.append("  → 어제 변수는 되돌리고 다음 변수 하나만 시도한다.")
        else:
            lines.append("  → 판정 보류: 같은 변수만 한 번 더 확인한다.")
    else:
        lines.append("- 최근 실험: 없음(기준선 기록만 있음). 오늘부터 매일 1개 필수.")
    lines += [
        f"- 실험 선언(생성 전 `characters-{next_d.isoformat()}.md`에 적는다):",
        "```text",
        "- variable:",
        "- hypothesis:",
        "- prompt_change:",
        "- result: (생성 후 kept | dropped | inconclusive)",
        "```",
        "",
        "## 5. 생성 후 계약 — 생성 에이전트와 독립 판정자 분리",
        "",
        f"1. **생성 에이전트(레노버)**는 시트를 `assets/future-characters-{next_d.isoformat()}.png`에 저장하고 그림책까지 마친 뒤 **시트 PNG 경로와 기획 문서(`context/forecasts/characters-{next_d.isoformat()}.md`) 경로만 보고**한다. 스스로 채점하지 않고 `python3 scripts/character_quality_log.py record`를 실행하지 않는다.",
        "2. **생성자와 다른 독립 판정자**(유자 또는 다른 AI)가 PNG 원본과 기획 문서를 직접 열어 [RUBRIC.md](RUBRIC.md)의 6항목을 정수로 채점하고 항목별 근거를 적는다. `evaluator`에는 독립 판정자 이름을 적는다.",
        f"3. 독립 판정자가 채점 JSON을 만들어 `python3 scripts/character_quality_log.py record --input <JSON>`을 실행한다. 스크립트는 시트 PNG 원본의 sha256 해시(`sheet_sha256`)를 기록에 붙이고 `validate`가 해시를 대조한다. 85점 이상이고 기존 상위 {HOF_SIZE}보다 높을 때만 명예의 전당이 바뀐다.",
        "4. 생성·저장·전달은 점수와 무관하게 그대로 진행한다(비차단 기록 · QC_PASS 없음 · 검수 목적 재생성 없음).",
        "",
    ]
    return "\n".join(lines).rstrip() + "\n"


def load_store(root: Path):
    p = paths(root)
    scores = read_jsonl(p["scores"])
    anti = read_jsonl(p["anti"])
    return p, scores, anti


def validate_all(root: Path) -> tuple:
    errors, warnings = [], []
    p, scores, anti = load_store(root)
    if not p["scores"].exists():
        errors.append("scores.jsonl: 파일이 없습니다 — record로 먼저 기록하세요")
    seen_dates = []
    for i, rec in enumerate(scores, 1):
        errs = record_errors(rec, root, allowed_keys=RECORD_KEYS)
        for e in errs:
            errors.append(f"scores.jsonl:{i} ({rec.get('date', '?')}): {e}")
        d = rec.get("date")
        if isinstance(d, str) and DATE_RE.match(d):
            if d in seen_dates:
                errors.append(f"scores.jsonl:{i}: 날짜 중복 — {d}")
            elif seen_dates and d < seen_dates[-1]:
                errors.append(f"scores.jsonl:{i}: 날짜가 오름차순이 아닙니다 — {d} < {seen_dates[-1]}")
            seen_dates.append(d)
    known = set(seen_dates)
    seen_anti = set()
    for i, line in enumerate(anti, 1):
        errs = anti_line_errors(line, known)
        for e in errs:
            errors.append(f"anti-patterns.jsonl:{i}: {e}")
        key = (line.get("date"), line.get("id"))
        if key in seen_anti:
            errors.append(f"anti-patterns.jsonl:{i}: 같은 날짜·id 중복 — {key}")
        seen_anti.add(key)

    if not errors and scores:
        for rec in scores:
            try:
                prev = recent_before([r for r in scores if r["date"] < rec["date"]],
                                     date.fromisoformat(rec["date"]))
                warnings += duplicate_warnings(rec, prev)
            except Exception:  # noqa: BLE001 - 경고 계산은 검증 실패를 막지 않는다
                pass
        expected_hof = compute_hof(scores)
        hof_path = p["hof_json"]
        if not hof_path.exists():
            errors.append("hall-of-fame.json: 파일이 없습니다 — render-context를 실행하세요")
        else:
            try:
                hof_obj = json.loads(hof_path.read_text(encoding="utf-8"))
            except json.JSONDecodeError as exc:
                errors.append(f"hall-of-fame.json: JSON 파싱 실패 — {exc}")
                hof_obj = None
            if isinstance(hof_obj, dict):
                if tuple(hof_obj.keys()) != HOF_KEYS:
                    errors.append(f"hall-of-fame.json: 키는 {', '.join(HOF_KEYS)}여야 합니다 — {list(hof_obj)}")
                if hof_obj.get("min_score") != HOF_MIN_SCORE or hof_obj.get("size") != HOF_SIZE:
                    errors.append("hall-of-fame.json: min_score/size가 스크립트 상수와 다릅니다")
                if hof_obj.get("entries") != expected_hof:
                    errors.append("hall-of-fame.json: scores.jsonl에서 계산한 상위 3과 다릅니다 — render-context를 실행하세요")
        expected_hof_md = render_hof_md(expected_hof, pending_review_records(scores))
        for key, expected in (("hof_md", expected_hof_md),
                              ("context", render_context_md(scores, anti, seen_dates[-1]))):
            fp = p[key]
            if not fp.exists():
                errors.append(f"{fp.name}: 파일이 없습니다 — render-context를 실행하세요")
            elif fp.read_text(encoding="utf-8") != expected:
                errors.append(f"{fp.name}: 최신 데이터와 다릅니다 — render-context를 실행하세요")
    return errors, warnings, scores, anti


def _summary_line(rec: dict) -> str:
    return (f"{rec['date']} {rec['total']}점 ({tier(rec['total'])}) — "
            f"{' · '.join(rec['names'])}")


def cmd_validate(args) -> int:
    root = Path(args.root)
    errors, warnings, scores, anti = validate_all(root)
    print(f"캐릭터 품질 기록 검사: {len(scores)}일 · 안티패턴 {len(anti)}줄 · 중복 경고 {len(warnings)}건")
    for w in warnings:
        print(f"  [warn] {w}")
    if errors:
        print("검증 실패:")
        for e in errors:
            print(f"  [ERROR] {e}")
        return 1
    hof_dates = [e["date"] for e in compute_hof(scores)]
    print(f"  [OK] 명예의 전당: {', '.join(hof_dates) if hof_dates else '없음'}")
    pending = pending_review_records(scores)
    if pending:
        print("  [대기] 독립 검증 대기(자기 가채점 · 명예의 전당 제외): " +
              ", ".join(f"{r['date']}({r['total']}점)" for r in pending))
    print("검증 통과")
    return 0


def cmd_record(args) -> int:
    root = Path(args.root)
    inp = Path(args.input)
    if not inp.is_file():
        print(f"입력 파일이 없습니다: {inp}", file=sys.stderr)
        return 1
    try:
        rec = json.loads(inp.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        print(f"입력 JSON 파싱 실패: {exc}", file=sys.stderr)
        return 1
    if isinstance(rec, dict) and "new_anti_patterns" in rec:
        new_anti = rec.get("new_anti_patterns") or []
    else:
        new_anti = []
    errs = record_errors(rec, root, allowed_keys=INPUT_KEYS)
    if not errs and not isinstance(new_anti, list):
        errs.append("new_anti_patterns: 목록이어야 합니다")
    p, scores, anti = load_store(root)
    replacing = None
    if not errs:
        existing_rec = next((r for r in scores if r.get("date") == rec["date"]), None)
        if existing_rec is not None:
            if not pending_review(existing_rec):
                errs.append(f"이미 기록된 날짜입니다: {rec['date']} (원장은 append-only)")
            elif pending_review(rec):
                errs.append(f"{rec['date']}에는 이미 자기 가채점 기록이 있습니다 — 독립 판정자가 다시 채점한 기록(evaluator 독립 판정자, review_status {REVIEW_INDEPENDENT})으로 교체하세요")
            else:
                replacing = existing_rec
        elif scores and rec["date"] <= max(r["date"] for r in scores):
            errs.append(f"날짜는 기존 최신 기록({max(r['date'] for r in scores)})보다 뒤여야 합니다")
        existing = {(a.get("date"), a.get("id")) for a in anti
                    if not (replacing and a.get("date") == rec["date"])}
        for item in new_anti:
            if not isinstance(item, dict):
                continue
            if (rec["date"], item.get("id")) in existing:
                errs.append(f"같은 날짜·id의 안티패턴이 이미 있습니다: {rec['date']} {item.get('id')}")
    if errs:
        print("기록 실패:", file=sys.stderr)
        for e in errs:
            print(f"  [ERROR] {e}", file=sys.stderr)
        return 1

    canonical = {k: rec[k] for k in RECORD_KEYS if k in rec}
    canonical.setdefault("experiment", rec.get("experiment"))
    canonical.setdefault("keep", list(rec.get("keep", [])))
    canonical.setdefault("baseline", bool(rec.get("baseline", False)))
    if "review_status" not in canonical:
        canonical["review_status"] = (REVIEW_PENDING if is_generator_evaluator(rec.get("evaluator"))
                                      else REVIEW_INDEPENDENT)
    if "notes" not in canonical and "notes" in rec:
        canonical["notes"] = rec["notes"]
    canonical["sheet_sha256"] = sha256_file(root / rec["sheet"])

    prev = recent_before(scores, date.fromisoformat(rec["date"]))
    warnings = duplicate_warnings(canonical, prev)

    all_scores = [r for r in scores if r.get("date") != rec["date"]] + [canonical]
    all_scores.sort(key=lambda r: r["date"])
    new_lines = [{"date": rec["date"], "id": it["id"], "title": it["title"],
                  "evidence": it["evidence"], "fix": it["fix"]} for it in new_anti]
    kept_anti = [a for a in anti if not (replacing and a.get("date") == rec["date"])]
    all_anti = kept_anti + new_lines
    hof = compute_hof(all_scores)
    pending = pending_review_records(all_scores)

    write_jsonl_atomic(p["scores"], all_scores)
    if new_lines or replacing:
        write_jsonl_atomic(p["anti"], all_anti)
    write_json_atomic(p["hof_json"], {
        "schema_version": 1,
        "min_score": HOF_MIN_SCORE,
        "size": HOF_SIZE,
        "entries": hof,
    })
    write_text_atomic(p["hof_md"], render_hof_md(hof, pending))
    write_text_atomic(p["context"], render_context_md(all_scores, all_anti, rec["date"]))

    if replacing:
        print(f"자기 가채점 기록을 독립 판정 기록으로 교체: {_summary_line(canonical)}")
    else:
        print(f"기록 완료: {_summary_line(canonical)}")
    if pending_review(canonical):
        print("상태: 자기 가채점 · 독립 검증 대기 (명예의 전당 제외)")
    hof_text = " · ".join("{}({})".format(e["date"], e["total"]) for e in hof) if hof else "없음"
    print(f"명예의 전당: {hof_text}")
    print(f"안티패턴 추가: {len(new_lines)}줄 (원장 {len(all_anti)}줄)")
    if warnings:
        print("7일 중복 경고:")
        for w in warnings:
            print(f"  [warn] {w}")
    else:
        print("7일 중복 경고: 없음")
    print("next-prompt-context.md · hall-of-fame.md 갱신")
    return 0


def cmd_render(args) -> int:
    root = Path(args.root)
    p, scores, anti = load_store(root)
    if not scores:
        print("기록이 없어 컨텍스트를 만들 수 없습니다", file=sys.stderr)
        return 1
    as_of = args.date or max(r["date"] for r in scores)
    parse_date(as_of)
    hof = compute_hof(scores)
    write_json_atomic(p["hof_json"], {
        "schema_version": 1, "min_score": HOF_MIN_SCORE, "size": HOF_SIZE, "entries": hof})
    write_text_atomic(p["hof_md"], render_hof_md(hof, pending_review_records(scores)))
    write_text_atomic(p["context"], render_context_md(scores, anti, as_of))
    print(f"갱신: {p['hof_md'].name}, {p['context'].name} (기준일 {as_of})")
    return 0


def cmd_status(args) -> int:
    root = Path(args.root)
    p, scores, anti = load_store(root)
    if not scores:
        print("기록 없음")
        return 0
    latest = max(r["date"] for r in scores)
    latest_d = date.fromisoformat(latest)
    window = [r for r in scores if (latest_d - date.fromisoformat(r["date"])).days < WINDOW_DAYS]
    print(f"최근 기록(기준 {latest}): {len(scores)}일 누적")
    for r in window:
        print(f"  {_summary_line(r)}")
    hof = compute_hof(scores)
    print("명예의 전당: " + (" · ".join("{}({})".format(e["date"], e["total"]) for e in hof) if hof else "없음"))
    top = group_anti(anti)[:ANTI_TOP_N]
    if top:
        print("안티패턴 상위: " + ", ".join(f"{g['id']}×{g['count']}" for g in top))
    return 0


def build_parser() -> argparse.ArgumentParser:
    ap = argparse.ArgumentParser(description="미래예측 캐릭터 시트 누적 품질 루프")
    sub = ap.add_subparsers(dest="cmd", required=True)

    def add_root(sp):
        sp.add_argument("--root", default=str(ROOT), help="저장소 루트")
        return sp

    add_root(sub.add_parser("validate", help="원장·명예의 전당·생성 md 검사"))
    sp = add_root(sub.add_parser("record", help="오늘 채점 JSON 기록"))
    sp.add_argument("--input", required=True, help="채점 JSON 파일")
    sp = add_root(sub.add_parser("render-context", help="next-prompt-context.md · hall-of-fame.md 재생성"))
    sp.add_argument("--date", help="기준일(YYYY-MM-DD), 기본값은 마지막 채점일")
    add_root(sub.add_parser("status", help="최근 7일 요약"))
    return ap


def main(argv=None) -> int:
    args = build_parser().parse_args(argv)
    try:
        if args.cmd == "validate":
            return cmd_validate(args)
        if args.cmd == "record":
            return cmd_record(args)
        if args.cmd == "render-context":
            return cmd_render(args)
        if args.cmd == "status":
            return cmd_status(args)
    except QualityError as exc:
        print(f"오류: {exc}", file=sys.stderr)
        return 1
    return 1


if __name__ == "__main__":
    sys.exit(main())
