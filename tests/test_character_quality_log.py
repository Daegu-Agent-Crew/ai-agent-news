import contextlib
import hashlib
import importlib.util
import io
import json
from pathlib import Path
import tempfile
import unittest

SCRIPT = Path(__file__).resolve().parents[1] / 'scripts/character_quality_log.py'
spec = importlib.util.spec_from_file_location('character_quality_log', SCRIPT)
m = importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)


def make_root(tmp: str) -> Path:
    root = Path(tmp)
    (root / 'assets').mkdir(parents=True, exist_ok=True)
    (root / 'context/forecasts').mkdir(parents=True, exist_ok=True)
    return root


def add_artifacts(root: Path, day: str):
    (root / f'assets/future-characters-{day}.png').write_bytes(b'\x89PNG\r\n\x1a\n' + b'0' * 64)
    (root / f'context/forecasts/characters-{day}.md').write_text('# 캐릭터 문서\n' + '내용 ' * 40, encoding='utf-8')


def record(day, scores, *, names=('가온', '나래'), body=('bird',), motifs=('map',),
           palette=('rose', 'teal'), keep=None, experiment=None, anti=None, notes=None):
    labels = {
        'silhouette': '썸네일에서도 윤곽이 갈린다',
        'novelty': '최근 7일과 체형·모티프가 겹치지 않는다',
        'expression': '얼굴 확대와 포즈 캡션이 감정을 보여 준다',
        'storytelling': '하단 협력 장면에서 손이 소품에 닿는다',
        'color': '팔레트가 조화롭고 얼굴이 선명하다',
        'defects': '라벨과 손에 결함이 없다',
    }
    rec = {
        'date': day,
        'sheet': f'assets/future-characters-{day}.png',
        'design_doc': f'context/forecasts/characters-{day}.md',
        'names': list(names),
        'body_plans': list(body),
        'motifs': list(motifs),
        'palette': list(palette),
        'scores': dict(zip(m.RUBRIC_IDS, scores)),
        'total': sum(scores),
        'evidence': labels,
        'experiment': experiment,
        'keep': keep if keep is not None else (['패턴 하나', '패턴 둘'] if sum(scores) >= m.HOF_MIN_SCORE else []),
        'baseline': experiment is None,
        'evaluator': '테스트',
    }
    if anti is not None:
        rec['new_anti_patterns'] = anti
    if notes is not None:
        rec['notes'] = notes
    return rec


def write_input(tmp: str, rec: dict) -> Path:
    p = Path(tmp) / f"in-{rec['date']}.json"
    p.write_text(json.dumps(rec, ensure_ascii=False), encoding='utf-8')
    return p


def run_cli(*argv):
    out, err = io.StringIO(), io.StringIO()
    with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
        code = m.main(list(argv))
    return code, out.getvalue(), err.getvalue()


class RecordValidationTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = make_root(self.tmp.name)
        add_artifacts(self.root, '2026-12-20')

    def test_valid_baseline_record_passes_and_writes_store(self):
        rec = record('2026-12-20', [18, 14, 18, 14, 14, 13])  # 91
        self.assertEqual(m.record_errors(rec, self.root), [])
        code, out, err = run_cli('record', '--root', str(self.root), '--input', str(write_input(self.tmp.name, rec)))
        self.assertEqual(code, 0, err)
        p = m.paths(self.root)
        self.assertTrue(p['scores'].exists())
        self.assertTrue(p['hof_json'].exists())
        self.assertTrue(p['hof_md'].exists())
        self.assertTrue(p['context'].exists())
        hof = json.loads(p['hof_json'].read_text(encoding='utf-8'))
        self.assertEqual([e['date'] for e in hof['entries']], ['2026-12-20'])
        lines = p['scores'].read_text(encoding='utf-8').splitlines()
        self.assertEqual(len(lines), 1)
        stored = json.loads(lines[0])
        self.assertNotIn('new_anti_patterns', stored)
        code, out, err = run_cli('validate', '--root', str(self.root))
        self.assertEqual(code, 0, out + err)

    def test_total_must_equal_sum_and_writes_nothing(self):
        rec = record('2026-12-20', [18, 14, 18, 14, 14, 13])
        rec['total'] = 90
        errs = m.record_errors(rec, self.root)
        self.assertTrue(any('항목 합계 91' in e for e in errs))
        code, out, err = run_cli('record', '--root', str(self.root), '--input', str(write_input(self.tmp.name, rec)))
        self.assertEqual(code, 1)
        self.assertFalse(m.paths(self.root)['scores'].exists())

    def test_score_range_type_and_missing_evidence_rejected(self):
        rec = record('2026-12-20', [21, 14, 18, 14, 14, 13])
        self.assertTrue(any('0~20' in e for e in m.record_errors(rec, self.root)))
        rec = record('2026-12-20', [18, 14, 18, 14, 14, 13])
        rec['scores']['color'] = True
        self.assertTrue(any('정수' in e for e in m.record_errors(rec, self.root)))
        rec = record('2026-12-20', [18, 14, 18, 14, 14, 13])
        rec['evidence']['defects'] = '짧음'
        self.assertTrue(any('evidence.defects' in e for e in m.record_errors(rec, self.root)))

    def test_unknown_key_and_missing_sheet_rejected(self):
        rec = record('2026-12-20', [18, 14, 18, 14, 14, 13])
        rec['extra'] = 1
        self.assertTrue(any('알 수 없는 키' in e for e in m.record_errors(rec, self.root)))
        (self.root / 'assets/future-characters-2026-12-20.png').write_bytes(b'not png')
        rec = record('2026-12-20', [18, 14, 18, 14, 14, 13])
        self.assertTrue(any('PNG가 아닙니다' in e for e in m.record_errors(rec, self.root)))

    def test_experiment_required_from_loop_start_only(self):
        add_artifacts(self.root, '2026-12-28')
        base = record('2026-12-28', [17, 13, 16, 13, 13, 12])  # 84
        self.assertTrue(any('단일 변수 실험' in e for e in m.record_errors(base, self.root)))
        exp_rec = record('2026-12-28', [17, 13, 16, 13, 13, 12],
                         experiment={'id': 'exp-2026-12-28', 'variable': '라벨 표준어 고정',
                                     'hypothesis': 'defects 점수가 오른다', 'result': 'kept'})
        self.assertEqual(m.record_errors(exp_rec, self.root), [])
        bad = record('2026-12-28', [17, 13, 16, 13, 13, 12],
                     experiment={'variable': '라벨', 'hypothesis': 'defects 오른다', 'result': 'maybe'})
        self.assertTrue(any('kept|dropped|inconclusive' in e for e in m.record_errors(bad, self.root)))

    def test_high_score_requires_two_keep_patterns(self):
        rec = record('2026-12-20', [18, 14, 18, 14, 14, 13], keep=['하나만'])
        self.assertTrue(any('keep' in e for e in m.record_errors(rec, self.root)))

    def test_duplicate_date_and_order_rejected(self):
        first = record('2026-12-20', [18, 14, 18, 14, 14, 13])
        run_cli('record', '--root', str(self.root), '--input', str(write_input(self.tmp.name, first)))
        code, out, err = run_cli('record', '--root', str(self.root), '--input', str(write_input(self.tmp.name, first)))
        self.assertEqual(code, 1)
        self.assertIn('이미 기록된 날짜', err)
        add_artifacts(self.root, '2026-12-19')
        earlier = record('2026-12-19', [17, 13, 16, 13, 13, 12])
        code, out, err = run_cli('record', '--root', str(self.root), '--input', str(write_input(self.tmp.name, earlier)))
        self.assertEqual(code, 1)
        self.assertIn('뒤여야', err)


class DuplicateWarningTests(unittest.TestCase):
    def test_motif_body_palette_within_7_days_warned(self):
        new = record('2026-12-28', [17, 13, 16, 13, 13, 12], body=('bird',), motifs=('map',),
                     palette=('rose', 'teal'), experiment={'variable': 'x', 'hypothesis': 'y abc', 'result': 'kept'})
        prev = record('2026-12-21', [18, 14, 18, 14, 14, 15], body=('bird',), motifs=('map',),
                      palette=('rose', 'teal'))
        w = m.duplicate_warnings(new, [prev])
        self.assertTrue(any("체형 'bird'" in x and '2026-12-21' in x for x in w))
        self.assertTrue(any("모티프 'map'" in x for x in w))
        self.assertTrue(any('팔레트 2색' in x for x in w))

    def test_single_palette_color_is_not_warned_and_8_days_is_outside_window(self):
        new = record('2026-12-28', [17, 13, 16, 13, 13, 12], body=('bird',), motifs=('map',),
                     palette=('rose', 'teal', 'gold'), experiment={'variable': 'x', 'hypothesis': 'y abc', 'result': 'kept'})
        prev = record('2026-12-20', [18, 14, 18, 14, 14, 15], body=('bird',), motifs=('map',),
                      palette=('rose', 'indigo'))
        self.assertEqual(m.duplicate_warnings(new, m.recent_before([prev], m.date(2026, 12, 28))), [])  # 8일 차이
        recent = m.recent_before([prev], m.date(2026, 12, 27))
        self.assertEqual([r['date'] for r in recent], ['2026-12-20'])  # 7일 차이는 포함
        self.assertFalse(any('팔레트' in x for x in m.duplicate_warnings(new, recent)))  # 팔레트는 1색만 겹침
        self.assertTrue(any("모티프 'map'" in x for x in m.duplicate_warnings(new, recent)))


class HallOfFameTests(unittest.TestCase):
    def test_only_top3_at_85_or_more_and_strictly_higher_replaces(self):
        recs = [record('2026-12-19', [18, 13, 19, 13, 13, 12]),  # 88
                record('2026-12-20', [18, 14, 18, 14, 14, 13]),  # 91
                record('2026-12-26', [18, 13, 17, 14, 12, 12]),  # 86
                record('2026-12-27', [18, 12, 18, 14, 14, 14])]  # 90
        hof = m.compute_hof(recs)
        self.assertEqual([e['date'] for e in hof], ['2026-12-20', '2026-12-27', '2026-12-19'])
        lower = record('2026-12-28', [17, 13, 17, 14, 13, 12])  # 86 == 최저점(88보다 낮음? 최저 88)
        self.assertEqual(lower['total'], 86)
        hof2 = m.compute_hof(recs + [lower])
        self.assertEqual([e['date'] for e in hof2], ['2026-12-20', '2026-12-27', '2026-12-19'])
        tie = record('2026-12-28', [18, 13, 19, 13, 13, 12])  # 88 == 최저점 88
        hof3 = m.compute_hof(recs + [tie])
        self.assertNotIn('2026-12-28', [e['date'] for e in hof3])
        higher = record('2026-12-28', [19, 13, 19, 13, 13, 13])  # 90 > 88
        hof4 = m.compute_hof(recs + [higher])
        self.assertEqual([e['date'] for e in hof4], ['2026-12-20', '2026-12-27', '2026-12-28'])
        below = record('2026-12-28', [18, 13, 18, 13, 13, 12])  # 87? 
        self.assertEqual(below['total'], 87)
        # 85점 미만은 아예 후보가 아니다
        low = record('2026-12-28', [16, 13, 15, 13, 13, 14])  # 84
        self.assertEqual(low['total'], 84)
        self.assertNotIn('2026-12-28', [e['date'] for e in m.compute_hof([low])])


class AntiPatternAndContextTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = make_root(self.tmp.name)
        self.days = ['2026-12-20', '2026-12-21', '2026-12-22', '2026-12-23', '2026-12-24', '2026-12-26', '2026-12-27']
        for d in self.days:
            add_artifacts(self.root, d)
        self.recs = {
            '2026-12-20': record('2026-12-20', [18, 14, 18, 14, 14, 13], names=('밤토리', '소곤날'),
                                 body=('hedgehog', 'bird'), motifs=('map',), palette=('chestnut', 'slate'),
                                 keep=['감정 이름이 붙은 얼굴 확대', '지도와 표지판이 사건을 이끈다']),
            '2026-12-21': record('2026-12-21', [17, 14, 16, 13, 11, 13], names=('물너울', '마디솔'),
                                 body=('manta', 'insect'), motifs=('bell',), palette=('plum', 'olive'),
                                 keep=['연기 캡션', '팔레트 표']),
            '2026-12-22': record('2026-12-22', [16, 14, 14, 11, 13, 8], names=('모금', '해소'),
                                 body=('seal', 'seahorse'), motifs=('fruit',), palette=('tan', 'lemon'),
                                 anti=[{'id': 'garbled_label', 'title': '라벨 비단어', 'evidence': '세모슴(표정)', 'fix': '표준어 라벨 고정'}]),
            '2026-12-23': record('2026-12-23', [15, 14, 15, 14, 12, 11], names=('솔막', '보폭'),
                                 body=('bat', 'blob'), motifs=('cloth',), palette=('plum', 'blue'),
                                 anti=[{'id': 'flat_face_inset', 'title': '얼굴 확대 분리', 'evidence': '보폭 얼굴', 'fix': '질감 통일'}]),
            '2026-12-24': record('2026-12-24', [17, 13, 17, 14, 12, 9], names=('가늠', '나루비'),
                                 body=('snail', 'llama'), motifs=('paper',), palette=('plum', 'apricot'),
                                 anti=[{'id': 'garbled_label', 'title': '라벨 비단어', 'evidence': '시트룸빛', 'fix': '표준어 라벨 고정'},
                                       {'id': 'humanlike_face', 'title': '사람 같은 입술', 'evidence': '나루비 입술', 'fix': '종 고유 입 구조'},
                                       {'id': 'paper_prop', 'title': '종이 소품', 'evidence': '추적 용지', 'fix': '종이 소품 쉬기'}]),
            '2026-12-26': record('2026-12-26', [18, 13, 17, 14, 12, 12], names=('여미', '코르'),
                                 body=('squid', 'otter'), motifs=('paper',), palette=('mulberry', 'cinnamon'),
                                 anti=[{'id': 'paper_prop', 'title': '종이 소품', 'evidence': '인쇄 용지', 'fix': '종이 소품 쉬기'}]),
            '2026-12-27': record('2026-12-27', [18, 12, 18, 14, 14, 14], names=('오목비', '두레새'),
                                 body=('mushroom', 'spoonbill'), motifs=('umbrella',), palette=('rose', 'kingfisher'),
                                 keep=['소품 없이 남는 두 윤곽', '청구 카드가 주인에게 돌아가는 장면']),
        }

    def seed(self):
        for d in self.days:
            code, out, err = run_cli('record', '--root', str(self.root), '--input', str(write_input(self.tmp.name, self.recs[d])))
            self.assertEqual(code, 0, f'{d}: {out}{err}')

    def test_full_seed_validates_and_context_lists_top5_only(self):
        self.seed()
        code, out, err = run_cli('validate', '--root', str(self.root))
        self.assertEqual(code, 0, out + err)
        p = m.paths(self.root)
        text = p['context'].read_text(encoding='utf-8')
        # 명예의 전당 3장, keep 패턴 포함
        self.assertIn('2026-12-20 — 밤토리 · 소곤날 · 91점', text)
        self.assertIn('2026-12-27 — 오목비 · 두레새 · 90점', text)
        self.assertNotIn('2026-12-21 — 물너울 · 마디솔 · 84점', text)  # 84점은 입성 못 함
        self.assertIn('감정 이름이 붙은 얼굴 확대', text)
        # 안티패턴 상위 5: garbled(2), paper(2), flat(1), humanlike(1) => 4 ids, 모두 노출
        self.assertIn('`garbled_label`', text)
        self.assertIn('`paper_prop`', text)
        self.assertIn('누적 횟수', text)
        # 최근 7일 중복 회피 목록 (12-21~12-27)
        self.assertIn('2026-12-21 ~ 2026-12-27', text)
        self.assertIn('`paper` ×2 (2026-12-24, 2026-12-26)', text)
        self.assertIn('`plum` ×3 (2026-12-21, 2026-12-23, 2026-12-24)', text)
        self.assertNotIn('| 2026-12-20 |', text)  # 창 밖
        # 실험 후보는 가장 여유가 큰 항목(defects)
        self.assertIn('가장 여유가 큰 항목(오늘 실험 후보): **defects', text)
        self.assertIn('최근 실험: 없음', text)
        # 다음 생성일은 기준일 +1
        self.assertIn('다음 생성일: 2026-12-28', text)
        self.assertIn('{BEST_SHOT_PATTERNS}', text)  # 템플릿 슬롯 이름 안내
        self.assertNotIn('{{', text)

    def test_top5_limit_hides_sixth_and_hof_md_matches(self):
        # 6번째 안티패턴 id를 추가해 상위 5에서 잘리는지 확인
        self.recs['2026-12-27']['new_anti_patterns'] = [
            {'id': 'captionless', 'title': '포즈 캡션 없음', 'evidence': '12-22 포즈', 'fix': '감정+동작 캡션'}]
        self.seed()
        p = m.paths(self.root)
        text = p['context'].read_text(encoding='utf-8')
        grouped = m.group_anti(m.read_jsonl(p['anti']))
        self.assertEqual(len(grouped), 5)  # paper, garbled, captionless, humanlike, flat
        top_ids = [g['id'] for g in grouped[:5]]
        self.assertEqual(top_ids, ['paper_prop', 'garbled_label', 'captionless', 'humanlike_face', 'flat_face_inset'])
        self.assertNotIn('상위 5 밖', text)  # 아직 5개뿐
        # 6번째 id를 새 날짜에 추가하면 최근 날짜 기준으로 상위 5에 들어가고 가장 오래된 1회 항목이 밖으로 밀린다
        add_artifacts(self.root, '2026-12-28')
        extra = record('2026-12-28', [17, 13, 16, 13, 13, 12],
                       experiment={'variable': '라벨 고정', 'hypothesis': 'defects가 오른다', 'result': 'kept'},
                       anti=[{'id': 'tiny_text', 'title': '작은 글자 뭉침', 'evidence': '12-27 카드 글자', 'fix': '글자 최소 크기'}])
        code, out, err = run_cli('record', '--root', str(self.root), '--input', str(write_input(self.tmp.name, extra)))
        self.assertEqual(code, 0, out + err)
        text = p['context'].read_text(encoding='utf-8')
        self.assertIn('상위 5 밖', text)
        self.assertIn('`flat_face_inset`(1회)', text)
        self.assertIn('`tiny_text`', text)
        self.assertIn('**kept**', text)
        hof_md = p['hof_md'].read_text(encoding='utf-8')
        self.assertIn('## 1. 2026-12-20', hof_md)
        self.assertEqual(hof_md, m.render_hof_md(m.compute_hof(m.read_jsonl(p['scores']))))

    def test_validate_detects_tampered_generated_files_and_hof(self):
        self.seed()
        p = m.paths(self.root)
        p['context'].write_text('tampered', encoding='utf-8')
        code, out, err = run_cli('validate', '--root', str(self.root))
        self.assertEqual(code, 1)
        self.assertIn('next-prompt-context.md', out)
        code, out, err = run_cli('render-context', '--root', str(self.root))
        self.assertEqual(code, 0, out + err)
        code, out, err = run_cli('validate', '--root', str(self.root))
        self.assertEqual(code, 0, out + err)
        hof = json.loads(p['hof_json'].read_text(encoding='utf-8'))
        hof['entries'][0]['total'] = 99
        p['hof_json'].write_text(json.dumps(hof, ensure_ascii=False), encoding='utf-8')
        code, out, err = run_cli('validate', '--root', str(self.root))
        self.assertEqual(code, 1)
        self.assertIn('hall-of-fame.json', out)

    def test_anti_duplicate_same_date_rejected(self):
        rec = record('2026-12-20', [18, 14, 18, 14, 14, 13],
                     anti=[{'id': 'garbled_label', 'title': '라벨 비단어', 'evidence': 'a', 'fix': 'b'},
                           {'id': 'garbled_label', 'title': '다른 라벨', 'evidence': 'c', 'fix': 'd'}])
        errs = m.record_errors(rec, self.root)
        self.assertTrue(any('같은 날 같은 id 중복' in e for e in errs))

    def test_render_context_rejects_empty_store(self):
        code, out, err = run_cli('render-context', '--root', str(self.root))
        self.assertEqual(code, 1)
        self.assertIn('기록이 없어', err)


class IndependentReviewTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = make_root(self.tmp.name)
        add_artifacts(self.root, '2026-12-27')
        add_artifacts(self.root, '2026-12-28')

    def record_cli(self, rec):
        return run_cli('record', '--root', str(self.root), '--input', str(write_input(self.tmp.name, rec)))

    def self_scored(self, day='2026-12-28', scores=(19, 13, 18, 13, 14, 14)):
        rec = record(day, list(scores),
                     experiment={'id': f'exp-{day}', 'variable': '라벨 줄바꿈',
                                 'hypothesis': 'defects 점수가 오른다', 'result': 'inconclusive'})
        rec['evaluator'] = '레노버 (생성 에이전트)'
        rec['review_status'] = 'needs_independent_review'
        return rec

    def test_generator_evaluator_rejected_unless_marked_pending(self):
        rec = self.self_scored()
        del rec['review_status']
        errs = m.record_errors(rec, self.root)
        self.assertTrue(any('독립 판정자' in e for e in errs))
        rec['review_status'] = 'independent_verified'
        self.assertTrue(any('독립 판정자' in e for e in m.record_errors(rec, self.root)))
        rec['review_status'] = 'needs_independent_review'
        self.assertEqual(m.record_errors(rec, self.root), [])
        bad = self.self_scored()
        bad['review_status'] = 'maybe'
        self.assertTrue(any('review_status' in e for e in m.record_errors(bad, self.root)))

    def test_pending_self_score_stays_out_of_hall_of_fame_and_is_marked(self):
        code, out, err = self.record_cli(record('2026-12-27', [18, 12, 18, 14, 14, 14]))  # 90, 독립
        self.assertEqual(code, 0, out + err)
        code, out, err = self.record_cli(self.self_scored())  # 91, 자기 가채점
        self.assertEqual(code, 0, out + err)
        self.assertIn('자기 가채점', out)
        p = m.paths(self.root)
        hof = json.loads(p['hof_json'].read_text(encoding='utf-8'))['entries']
        self.assertEqual([e['date'] for e in hof], ['2026-12-27'])
        hof_md = p['hof_md'].read_text(encoding='utf-8')
        self.assertIn('## 1. 2026-12-27', hof_md)
        self.assertNotIn('2026-12-28 — 가온 · 나래 · 91점', hof_md.split('## 독립 검증 대기')[0])
        self.assertIn('2026-12-28 — 가온 · 나래 · 91점 (자기 가채점 · 독립 검증 대기)', hof_md)
        ctx = p['context'].read_text(encoding='utf-8')
        self.assertIn('독립 검증 대기 — 자기 가채점', ctx)
        self.assertIn('(자기 가채점 · 독립 검증 대기)', ctx)
        self.assertIn('자기 가채점 · 독립 검증 대기 기록 1건은 평균과 실험 후보 계산에서 제외', ctx)
        code, out, err = run_cli('validate', '--root', str(self.root))
        self.assertEqual(code, 0, out + err)
        self.assertIn('독립 검증 대기', out)

    def test_pending_record_replaced_only_by_independent_rescore(self):
        code, out, err = self.record_cli(record('2026-12-27', [18, 12, 18, 14, 14, 14]))
        self.assertEqual(code, 0, out + err)
        code, out, err = self.record_cli(self.self_scored())
        self.assertEqual(code, 0, out + err)
        # 자기 가채점을 자기 가채점으로 다시 바꿀 수 없다
        code, out, err = self.record_cli(self.self_scored(scores=(18, 13, 17, 13, 13, 13)))
        self.assertEqual(code, 1)
        self.assertIn('자기 가채점 기록이 있습니다', err)
        # 독립 판정자의 재채점으로 교체
        rescored = record('2026-12-28', [18, 13, 18, 14, 14, 14],
                          experiment={'id': 'exp-2026-12-28', 'variable': '라벨 줄바꿈',
                                      'hypothesis': 'defects 점수가 오른다', 'result': 'inconclusive'},
                          notes='독립 판정자가 PNG 원본을 다시 열어 재채점')
        rescored['evaluator'] = '유자 (독립 판정자)'
        code, out, err = self.record_cli(rescored)
        self.assertEqual(code, 0, out + err)
        self.assertIn('교체', out)
        p = m.paths(self.root)
        lines = p['scores'].read_text(encoding='utf-8').splitlines()
        self.assertEqual(len(lines), 2)
        stored = json.loads(lines[1])
        self.assertEqual(stored['date'], '2026-12-28')
        self.assertEqual(stored['total'], 91)
        self.assertEqual(stored['evaluator'], '유자 (독립 판정자)')
        self.assertEqual(stored['review_status'], 'independent_verified')
        hof = json.loads(p['hof_json'].read_text(encoding='utf-8'))['entries']
        self.assertEqual([e['date'] for e in hof], ['2026-12-28', '2026-12-27'])
        self.assertNotIn('독립 검증 대기 — 자기 가채점', p['context'].read_text(encoding='utf-8'))
        self.assertNotIn('## 독립 검증 대기', p['hof_md'].read_text(encoding='utf-8'))
        code, out, err = run_cli('validate', '--root', str(self.root))
        self.assertEqual(code, 0, out + err)

    def test_record_stores_src_hash_and_validate_detects_tampered_png(self):
        rec = record('2026-12-27', [18, 12, 18, 14, 14, 14])
        rec['sheet_sha256'] = '0' * 64
        self.assertTrue(any('sheet_sha256' in e for e in m.record_errors(rec, self.root)))
        del rec['sheet_sha256']
        code, out, err = self.record_cli(rec)
        self.assertEqual(code, 0, out + err)
        p = m.paths(self.root)
        stored = json.loads(p['scores'].read_text(encoding='utf-8').splitlines()[0])
        png = self.root / 'assets/future-characters-2026-12-27.png'
        actual = hashlib.sha256(png.read_bytes()).hexdigest()
        self.assertEqual(stored['sheet_sha256'], actual)
        self.assertEqual(stored['review_status'], 'independent_verified')
        code, out, err = run_cli('validate', '--root', str(self.root))
        self.assertEqual(code, 0, out + err)
        data = bytearray(png.read_bytes())
        data[-1] ^= 0xFF
        png.write_bytes(bytes(data))
        code, out, err = run_cli('validate', '--root', str(self.root))
        self.assertEqual(code, 1)
        self.assertIn('sheet_sha256', out)

    def test_context_contract_assigns_scoring_to_independent_evaluator(self):
        code, out, err = self.record_cli(record('2026-12-27', [18, 12, 18, 14, 14, 14]))
        self.assertEqual(code, 0, out + err)
        text = m.paths(self.root)['context'].read_text(encoding='utf-8')
        self.assertIn('생성 에이전트는 채점·기록을 하지 않는다', text)
        self.assertIn('생성자와 다른 독립 판정자', text)
        self.assertIn('시트 PNG 경로와 기획 문서', text)
        self.assertIn('record`를 실행하지 않는다', text)
        self.assertIn('sheet_sha256', text)
        self.assertNotIn('생성 에이전트)', text.split('## 5.')[0])  # 옛 자기 채점 계약 제거


if __name__ == '__main__':
    unittest.main()
