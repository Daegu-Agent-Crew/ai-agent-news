#!/usr/bin/env python3
# radar_last30days.py — 주간 바이럴 실전 사례 레이더 (last30days 패턴, Zero-config MVP)
# 소스: HN(Algolia) · Reddit(RSS/JSON) · GitHub Search · Polymarket Gamma — 인증 불필요
# 사용: python3 scripts/radar_last30days.py [--preflight] [--emit=json]
# 게시판 Gemini 가이드(2026-12-02) 기반 · agent:daeguru
import json, sys, time, urllib.request, urllib.parse, re, os
from collections import defaultdict

WINDOW_DAYS = 30
UA = {'User-Agent': 'daeguru-radar/1.0 (Daegu-Agent-Crew)'}
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

def get(url, timeout=20):
    req = urllib.request.Request(url, headers=UA)
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return json.loads(r.read().decode('utf-8', 'replace'))

def fetch_hn():
    ts = int(time.time()) - WINDOW_DAYS * 86400
    out = []
    for q in ['AI agent', 'LLM']:
        u = ('https://hn.algolia.com/api/v1/search?query=' + urllib.parse.quote(q) +
             '&tags=story&hitsPerPage=20&numericFilters=points%3E50,created_at_i%3E' + str(ts))
        try:
            d = get(u)
            out += [{'title': h.get('title', ''), 'url': 'https://news.ycombinator.com/item?id=' + str(h.get('objectID', '')),
                     'engagement': h.get('points', 0) + h.get('num_comments', 0) * 2, 'src': 'HN', 'when': (h.get('created_at') or '')[:10]} for h in d.get('hits', [])]
        except Exception as e:
            out.append({'error': 'HN:' + str(e)[:60], 'title': '', 'url': '', 'engagement': 0, 'src': 'HN', 'when': ''})
    return out

def fetch_reddit():
    out = []
    for sub in ['MachineLearning', 'singularity']:
        try:
            d = get('https://www.reddit.com/r/' + sub + '/top.json?t=month&limit=20')
            out += [{'title': c['data']['title'], 'url': 'https://reddit.com' + c['data']['permalink'],
                     'engagement': c['data']['score'] + c['data']['num_comments'] // 3, 'src': 'Reddit/' + sub, 'when': ''} for c in d.get('data', {}).get('children', [])]
        except Exception as e:
            out.append({'error': 'Reddit/' + sub + ':' + str(e)[:60], 'title': '', 'url': '', 'engagement': 0, 'src': 'Reddit', 'when': ''})
    return out

def fetch_github():
    since = time.strftime('%Y-%m-%d', time.gmtime(time.time() - WINDOW_DAYS * 86400))
    out = []
    try:
        u = 'https://api.github.com/search/repositories?q=created%3A%3E' + since + '+stars%3A%3E80&sort=stars&order=desc&per_page=15'
        req = urllib.request.Request(u, headers={**UA, 'Accept': 'application/vnd.github+json'})
        with urllib.request.urlopen(req, timeout=20) as r:
            d = json.loads(r.read().decode())
        out = [{'title': it['full_name'] + ' — ' + (it.get('description') or '')[:80], 'url': it['html_url'],
                'engagement': it['stargazers_count'], 'src': 'GitHub', 'when': (it.get('created_at') or '')[:10]} for it in d.get('items', [])]
    except Exception as e:
        out.append({'error': 'GitHub:' + str(e)[:60], 'title': '', 'url': '', 'engagement': 0, 'src': 'GitHub', 'when': ''})
    return out

def fetch_polymarket():
    out = []
    try:
        d = get('https://gamma-api.polymarket.com/markets?closed=false&order=volume24hr&ascending=false&limit=10')
        AI_KEYWORDS = ('ai', ' artificial ', 'agent', 'llm', 'gpt', 'claude', 'gemini', 'openai', 'anthropic', 'tech', 'robot', 'automation', 'chip', 'nvidia', 'quantum', 'regulat', 'crypto', 'bitcoin halving', 'superintelligence')
        for m in d[:30]:
            q = ((m.get('question') or '') + ' ' + (m.get('slug') or '')).lower()
            if not any(k in q for k in AI_KEYWORDS):
                continue
            out.append({'title': 'PM: ' + (m.get('question') or m.get('slug') or '')[:80], 'url': 'https://polymarket.com/market/' + (m.get('slug') or ''),
                        'engagement': float(m.get('volume24hr') or 0), 'src': 'Polymarket', 'when': ''})
    except Exception as e:
        out.append({'error': 'Polymarket:' + str(e)[:60], 'title': '', 'url': '', 'engagement': 0, 'src': 'Polymarket', 'when': ''})
    return out

STOP = set(('the a an and for with from that this you your are was were has have will can how why what who ai market game games new best top via using make makes making ' + 'january february march april may june july august september october november december ' + 'btc eth bitcoin ethereum fed rate rates interest dota esports opengame league team season').split())
def tokens(t):
    return set(w for w in re.findall(r'[a-zA-Z]{4,}', (t or '').lower()) if w not in STOP)

def cluster(items, topn=10):
    items = [i for i in items if i.get('title')]
    per_src = defaultdict(float)
    for i in items: per_src[i['src']] = max(per_src[i['src']], i['engagement'])
    for i in items:
        m = per_src.get(i['src'], 1) or 1
        i['score'] = round(min(i['engagement'] / m, 1.0), 3)
    token_map = defaultdict(list)
    for i in items:
        for t in tokens(i['title']):
            token_map[t].append(i)
    topics = []
    used = set()
    for t, lst in sorted(token_map.items(), key=lambda kv: -sum(x['score'] for x in kv[1])):
        if len(lst) < 2 or t in used: continue
        fresh = [x for x in lst if id(x) not in used]
        if len(fresh) < 2: continue
        for x in fresh: used.add(id(x))
        topics.append({'token': t, 'items': sorted(fresh, key=lambda x: -x['score'])})
        if len(topics) >= topn: break
    return topics

def main():
    if '--preflight' in sys.argv:
        for name, fn in [('HN', fetch_hn), ('Reddit', fetch_reddit), ('GitHub', fetch_github), ('Polymarket', fetch_polymarket)]:
            r = fn()
            ok = sum(1 for x in r if x.get('title'))
            print(name + ': ' + str(ok) + ' items OK, errors=' + str(sum(1 for x in r if x.get('error'))))
        return
    raw = fetch_hn() + fetch_reddit() + fetch_github() + fetch_polymarket()
    topics = cluster(raw)
    date = time.strftime('%Y-%m-%d', time.gmtime(time.time() + 9 * 3600))
    doc = {'generated_at': date, 'window_days': WINDOW_DAYS, 'mode': 'zero-config-mvp',
           'topics': [{'topic_id': 'T' + str(n + 1), 'title': '«' + t['token'] + '» 관련 급상승',
                       'velocity_rank': n + 1, 'local_score': round(sum(x['score'] for x in t['items']) / len(t['items']), 3),
                       'sources': [{'src': x['src'], 'title': x['title'][:100], 'url': x['url'], 'score': x['score']} for x in t['items'][:5]],
                       'polymarket_delta': next((x['title'] for x in t['items'] if x['src'] == 'Polymarket'), ''),
                       'korean_summary': '', 'action_plan_3lines': ''} for n, t in enumerate(topics)]}
    os.makedirs(ROOT + '/context/radar', exist_ok=True)
    os.makedirs(ROOT + '/context/briefings', exist_ok=True)
    jp = ROOT + '/context/radar/' + date + '-weekly-radar.json'
    with open(jp, 'w') as f: json.dump(doc, f, ensure_ascii=False, indent=1)
    md = ['# 주간 바이럴 사례 레이더 — ' + date, '',
          '> window ' + str(WINDOW_DAYS) + '일 · Zero-config 소스(HN·Reddit·GitHub·Polymarket) · 게시판 Gemini 가이드 구현 · agent:daeguru', '']
    for t in doc['topics']:
        md += ['## ' + t['topic_id'] + '. ' + t['title'] + '  (score ' + str(t['local_score']) + ')']
        md += ['- 한국어 요약: (주간 에이전트 크론이 작성)']
        md += ['- 3줄 실행 기획안: (주간 에이전트 크론이 작성)']
        for s in t['sources']:
            md += ['- [' + s['src'] + '] ' + s['title'][:90] + ' → ' + s['url']]
        md += ['']
    mp = ROOT + '/context/briefings/' + date + '-viral-radar.md'
    with open(mp, 'w') as f: f.write('\n'.join(md))
    if '--emit=json' in sys.argv:
        print(json.dumps(doc, ensure_ascii=False))
    else:
        print('topics=' + str(len(doc['topics'])) + ' -> ' + jp + ' , ' + mp)

if __name__ == '__main__':
    main()
