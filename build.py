"""Compile monthly event studies without network calls, API keys or models."""
import csv
from datetime import date
import json
import math
from pathlib import Path
import re
from urllib.parse import urlparse

ROOT = Path(__file__).resolve().parent

def month(d, offset=0):
    y, m = divmod(d.year * 12 + d.month - 1 + offset, 12)
    return f'{y:04d}-{m+1:02d}'

def url(s):
    p = urlparse(s)
    if p.scheme != 'https' or not p.hostname:
        raise ValueError('必须使用 HTTPS 来源链接')
    return s

def result(a, b, cut):
    pct = 100 * (a - b) / b if b else None
    return dict(current=a, prior=b, pct=pct, hit=None if pct is None else pct >= cut)

def study(c, rows):
    for key in ('title','industry','region','event','hypothesis','unit','limits','next'):
        if not isinstance(c[key],str) or not c[key].strip():
            raise ValueError(key)
    if not isinstance(c['keywords'],list) or not c['keywords'] or not c['metrics']:
        raise ValueError('缺少关键词或指标')
    url(c['event_url'])
    ann = date.fromisoformat(c['announced'])
    eff = date.fromisoformat(c['effective'])
    if ann > eff:
        raise ValueError('此版仅支持先公告后生效的事件')
    cut = c['threshold_pct']
    if not math.isfinite(cut):
        raise ValueError('无效阈值')
    selected = {}
    for row in rows:
        if not all(row[k] == v for k,v in c['where'].items()):
            continue
        k = row['month']
        if k in selected:
            raise ValueError(f'{k} 重复，请细化 where')
        selected[k] = row
    periods = [month(eff,i) for i in (-13,-12,-11,-1,0,1)]
    missing = set(periods)-selected.keys()
    if missing:
        raise ValueError(f'缺少月份 {sorted(missing)}')
    sources = {(selected[k]['snapshot_published_at'],url(selected[k]['source_url'])) for k in periods}
    if len(sources)!=1:
        raise ValueError('该示例要求使用同一期结果快照')
    released, source = sources.pop()
    if date.fromisoformat(released).isoformat()[:7] <= periods[-1]:
        raise ValueError('结果快照必须在观察月结束后发布')
    series=[]
    for key,label in c['metrics'].items():
        vals = [int(selected[k][key]) for k in periods]
        if min(vals)<0:
            raise ValueError('计数必须非负')
        prior, cur = vals[:3], vals[3:]
        points = [result(a,b,cut) for a,b in zip(cur,prior)]
        points.append(result(sum(cur[1:]),sum(prior[1:]),cut))
        series.append(dict(label=label, points=points))
    return dict(**c, months=periods[3:], released=released, source=source, series=series)

def load(path):
    c=json.loads(path.read_text(encoding='utf-8'))
    if not re.fullmatch(r'[a-zA-Z0-9_-]+\.csv',c['data']):
        raise ValueError('请使用 data 下的 CSV 文件名')
    with (ROOT/'data'/c['data']).open(encoding='utf-8-sig',newline='') as f:
        return study(c,csv.DictReader(f))

if __name__=='__main__':
    studies=[load(p) for p in sorted((ROOT/'cases').glob('*.json'))]
    if not studies:
        raise ValueError('至少需要一个案例')
    # Inert JSON, never evaluate contributed text as HTML or script.
    payload=json.dumps(studies,ensure_ascii=False,allow_nan=False).replace('<',r'\u003c')
    html=(ROOT/'template.html').read_text(encoding='utf-8').replace('__STUDIES__',payload)
    (ROOT/'index.html').write_text(html,encoding='utf-8')
    print('生成 index.html，案例数',len(studies))
