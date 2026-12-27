# ai-agent-news

최신 AI 에이전트 관련 뉴스를 에이전트가 수집하고 번역·심층 분석하여 체계적으로 정리하는 시스템.

## 구조 (Karpathy LLM Wiki 3계층)

```
context/
├── records/          ← 데이터 소스 (원본 수집 뉴스)
│   └── YYYY-MM-DD-{slug}.md
├── wiki/             ← 위키 계층 (주제별 컴파일)
│   ├── frameworks.md
│   ├── models.md
│   ├── tools.md
│   └── industry.md
└── registry/
    └── sources/      ← 소스 레지스트리
        └── {source}.yml
```

## 수집 파이프라인

1. **탐색** — 에이전트가 웹 검색으로 최신 AI 에이전트 뉴스 탐색
2. **수집** — 원문 fetch, 핵심 내용 추출
3. **번역** — 한국어 핵심 번역
4. **심층 분석** — 기술 의미, 업계 영향, 관련 프로젝트
5. **저장** — `context/records/`에 구조화 마크다운 저장
6. **위키 컴파일** — 주제별 `context/wiki/`로 정리

## 사용 방법

OpenClaw 에이전트에게 "뉴스 수집해줘"라고 요청하면 됩니다.

## 증거 기준 (2026-09-11~)

Comp AI CRM의 증거 장부(evidence ledger) 패턴을 축소 적용. 상세 규칙은 `AGENTS.md`와 `context/records/_template.md` 참조.

- **사실/해석 분리** — 요약의 사실 문장은 원문 발췌로 소급 가능해야 함. 소급 불가 주장은 `(→ 분석)` 표기
- **중요도 ⭐ 산정표** — 자기 평가 금지. 소스 권위 + 교차 확인 + 반응 규모로 계산
- **수집 노트** — 선정 이유와 제외 후보 기록. 이유 없는 선정은 커밋 금지
- 2026-09-10 이전 레코드는 소급 수정하지 않음

린트: `python3 scripts/lint_records.py` (push 시 CI에서도 실행)

## 라이선스

Daegu Agent Crew © 2026

## 뉴스·그림책 보관함

- 보관함: https://daegu-agent-crew.github.io/ai-agent-news/archive.html
- 날짜별 링크: `archive.html?date=YYYY-MM-DD`
- 뉴스는 `context/records/*.md`의 수집일(없으면 파일명 날짜)로 묶입니다.
- 그림책은 Git에 커밋된 `assets/news-digest-YYYY-MM-DD*.png`, 저녁 그림책은 `assets/briefing-YYYY-MM-DD*.png`를 연결합니다.
- 뉴스/그림책을 main에 push하면 `.github/workflows/pages.yml`이 `scripts/build_archive.py`로 인덱스를 만들고 Pages를 배포합니다. 날짜 링크는 그대로 유지됩니다.
- 이미지가 아직 없으면 준비 중으로 표시됩니다. 비공개 로컬 파일은 인덱스에 포함하지 않습니다.
- GitHub Pages는 읽기 전용이며 수정·추가는 저장소에서 관리합니다. 기존 기사·위키 라우트는 유지됩니다.
- 로컬 점검: `python3 scripts/build_archive.py`, `node --check archive.js`. `archive-data.json`은 빌드 산출물입니다.
- 메인 SPA(`index.html`)는 PAT를 넣지 않은 공개 방문자에게 `archive-data.json` 스냅샷을 읽힙니다(목록·요약·메타). 상세 화면을 열면 그 기사의 raw 마크다운 1건만 받아 번역·심층 분석을 채웁니다. GitHub API 목록 조회는 설정 화면에 PAT를 넣은 관리자용입니다.

## 검수 (artifact-gate)

루트 `artifact.yaml`이 `artifact-gate` v1.0 선언입니다(files · url · freshness · delivery 4칸). 저장소 체크아웃에서:

```bash
python3 -m artifact_gate check artifact.yaml --root . --out receipt.json --summary-md summary.md
```

- `freshness`·`delivery`는 그날 발행분(2026-12-27, 커밋 `1366b38`·`759eaee`)을 가리킵니다. 다음 날 발행분이 나오면 날짜·커밋 sha를 그 회차로 갱신합니다.
