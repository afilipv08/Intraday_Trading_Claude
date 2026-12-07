"""Build data/index.json (list of analyses, newest first) from data/*.json. Run by GitHub Actions before publishing."""
import json
from pathlib import Path

DATA = Path(__file__).resolve().parent / 'data'
index = []
items = []
for f in DATA.glob('*.json'):
    if f.name in ('index.json', 'results.json'):
        continue
    try:
        a = json.loads(f.read_text(encoding='utf-8'))
    except ValueError as exc:
        print(f'skip {f.name}: {exc}')
        continue
    items.append((f, a))
# newest first by analysis date/time (file names start with Trading_Swing_ / Trading_Intraday_)
items.sort(key=lambda fa: (str(fa[1].get('date', '')), str(fa[1].get('time', '')), fa[0].name), reverse=True)
for f, a in items:
    index.append({'file': f.name, 'date': a.get('date'),
                  'type': a.get('type'), 'model': a.get('model'),
                  'label': f"{a.get('date', '')} {a.get('time', '')} · {a.get('type', '')}" + (f" · {a['model']}" if a.get('model') else ''),
                  'positions': [{k: p.get(k) for k in ('ticker', 'direction', 'entry_limit', 'sl', 't1', 'tp', 'rr', 'score', 'status')}
                                for p in a.get('positions', [])]})
(DATA / 'index.json').write_text(json.dumps(index, ensure_ascii=False), encoding='utf-8')
print(f'{len(index)} analyses')
