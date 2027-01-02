#!/usr/bin/env python3
"""Run the picturebook task with a non-LLM success gate for command cron.

No credentials are stored here. Inference uses the explicitly selected existing
profile. A model's polite final answer is never proof of generated artifacts.
"""
import argparse
from datetime import datetime, timedelta, timezone
import hashlib
import json
import os
from pathlib import Path
import re
import subprocess
import sys
import tempfile
import urllib.request

ROOT = Path(__file__).resolve().parents[1]
RAW = 'https://raw.githubusercontent.com/Daegu-Agent-Crew/ai-agent-news/main/'
PNG = b'\x89PNG\r\n\x1a\n'


def expected_paths(day, news_name=None):
    if not re.fullmatch(r'\d{4}-\d{2}-\d{2}', day):
        raise ValueError('invalid source date')
    datetime.strptime(day, '%Y-%m-%d')
    news_name = news_name or f'news-digest-{day}.png'
    if not re.fullmatch(r'news-digest-' + re.escape(day) + r'(?:-[a-zA-Z0-9-]+)?\.png', news_name):
        raise ValueError('news filename must identify the source date; no paths')
    return [f'assets/{news_name}', f'assets/future-characters-{day}.png',
            f'assets/future-digest-{day}.png', f'context/forecasts/{day}.md',
            f'context/forecasts/characters-{day}.md']


def verify_artifacts(root, paths, fetch):
    evidence = []
    for rel in paths:
        path = root / rel
        if not path.is_file():
            raise ValueError(f'missing required artifact: {rel}')
        data = path.read_bytes()
        if rel.endswith('.png'):
            if len(data) < 10000 or data[:8] != PNG:
                raise ValueError(f'invalid or empty PNG: {rel}')
        elif len(data.strip()) < 100:
            raise ValueError(f'empty document: {rel}')
        digest = hashlib.sha256(data).hexdigest()
        remote = fetch(RAW + rel)
        if hashlib.sha256(remote).hexdigest() != digest:
            raise ValueError(f'remote content mismatch: {rel}')
        evidence.append({'path': rel, 'bytes': len(data), 'sha256': digest, 'url': RAW + rel})
    return evidence


REGISTRY = 'https://raw.githubusercontent.com/Daegu-Agent-Crew/image-pipeline/main/logs/images.jsonl'


def verify_image_registry(day, evidence, data):
    rows = [json.loads(line) for line in data.decode('utf-8').splitlines() if line.strip()]
    checked = []
    for item in evidence:
        if not item['path'].endswith('.png'):
            continue
        matches = [r for r in rows if r.get('url') == item['url']
                   and r.get('date') == day and r.get('agent') == 'lenovo1'
                   and isinstance(r.get('prompt'), str) and r['prompt'].strip()
                   and (not r.get('sha256') or r['sha256'] == item['sha256'])]
        if not matches:
            raise ValueError(f"image registry missing or mismatched: {item['path']}; preserve images, repair log only")
        checked.append(item['url'])
    return checked


def fetch(url):
    req = urllib.request.Request(url, headers={'Cache-Control': 'no-cache'})
    with urllib.request.urlopen(req, timeout=90) as r:
        return r.read()


def require_success(code, envelope):
    if code != 0 or envelope.get('status') != 'ok':
        raise ValueError(f'agent did not complete successfully (exit={code}, status={envelope.get("status")})')


def main():
    p = argparse.ArgumentParser()
    p.add_argument('--date', default=datetime.now(timezone(timedelta(hours=9))).date().isoformat())
    p.add_argument('--news-name', help='Explicit recovery revision; never relabel yesterday as today')
    p.add_argument('--model', default=os.environ.get('PICTUREBOOK_MODEL'))
    p.add_argument('--config', type=Path, default=Path.home()/'.openclaw/picturebook-exec.json')
    p.add_argument('--verify-only', action='store_true', help='Check an already completed run without regenerating')
    a = p.parse_args()
    paths = expected_paths(a.date, a.news_name)
    spec = ROOT / f'assets/.digest-spec-{a.date}.json'
    if not spec.is_file() or json.loads(spec.read_text()).get('date') != a.date:
        raise ValueError(f'missing/mismatched news specification for {a.date}')
    tmpbase = Path(os.environ.get('PREFIX', '/data/data/com.termux/files/usr')) / 'tmp'
    # Persist the exact frozen scope before invocation; never print model/tool logs.
    run = Path(tempfile.mkdtemp(prefix='picturebook-cron-', dir=tmpbase))
    scope = {'date': a.date, 'paths': paths, 'model': a.model,
             'spec_sha256': hashlib.sha256(spec.read_bytes()).hexdigest()}
    (run / 'scope.json').write_text(json.dumps(scope, ensure_ascii=False, indent=2))
    if not a.verify_only:
        if not a.model or '@' not in a.model:
            raise ValueError('explicit model@stored-profile is required; no account fallback')
        if not a.config.is_file():
            raise ValueError('restricted inherited runtime config is required')
        task = (ROOT / 'context/automation/news-picturebook-task.md').read_text()
        task += '\n\n## 이번 실행의 고정 범위 (위 날짜 자리표시자보다 우선)\n'
        task += f'실제 뉴스 기준일: {a.date}. 오늘로 바꾸거나 다른 날짜 자료를 복제하지 않는다.\n'
        task += '필수 산출물 경로: ' + json.dumps(paths, ensure_ascii=False) + '\n'
        task += '이미 생성된 지정 파일은 재생성하지 말고 해당 날짜 입력과 일치하는지 확인 후 업로드·원격 검증을 이어간다. 직접 메시지 발송은 하지 않는다. 최종 요약만 반환하며 크론이 기존 채널에 전달한다.\n'
        prompt = run / 'task.md'
        prompt.write_text(task)
        cmd = ['openclaw', 'agent', 'exec', '--cwd', str(ROOT), '--model', a.model, '--config', str(a.config),
               '--timeout', '6000', '--json', '--message-file', str(prompt)]
        with (run / 'agent.json').open('w') as out, (run / 'agent.stderr').open('w') as err:
            completed = subprocess.run(cmd, stdout=out, stderr=err, timeout=6300)
        try:
            envelope = json.loads((run / 'agent.json').read_text())
        except json.JSONDecodeError:
            raise ValueError(f'invalid agent result; diagnostic files: {run}')
        require_success(completed.returncode, envelope)
    evidence = verify_artifacts(ROOT, paths, fetch)
    logged = verify_image_registry(a.date, evidence, fetch(REGISTRY))
    (run / 'registry-verified.json').write_text(json.dumps(logged, ensure_ascii=False))
    (run / 'verified.json').write_text(json.dumps(evidence, ensure_ascii=False, indent=2))
    print(f'🖼️ AI 뉴스 그림책 ({a.date}) — 필수 산출물 5개·이미지 3장 원격 기록 확인됨')
    for item in evidence:
        print(item['url'])
    print(f'https://daegu-agent-crew.github.io/ai-agent-news/archive.html?date={a.date}')
    print('Pages 배포 상태는 원격 원본 확인과 별개입니다.')


if __name__ == '__main__':
    try:
        main()
    except (ValueError, OSError, subprocess.TimeoutExpired) as exc:
        print(f'그림책 실패: {exc}', file=sys.stderr)
        sys.exit(1)
