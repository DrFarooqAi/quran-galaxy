"""Turn data/galaxy.json into site/verses.json (one record per line) and site/index.html (template + inline metadata)."""
import json, os
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
d = json.load(open(os.path.join(ROOT, 'data', 'galaxy.json'), encoding='utf-8'))
with open(os.path.join(ROOT, 'site', 'verses.json'), 'w', encoding='utf-8') as f:
    f.write('[\n' + ',\n'.join(json.dumps(r, ensure_ascii=False, separators=(',', ':')) for r in d['v']) + '\n]\n')
meta = json.dumps({'surahs': d['surahs'], 'topics': d['topics']}, ensure_ascii=False, separators=(',', ':'))
tpl = open(os.path.join(ROOT, 'src', 'index.template.html'), encoding='utf-8').read()
open(os.path.join(ROOT, 'site', 'index.html'), 'w', encoding='utf-8').write(tpl.replace('__META__', meta))
print('site/ rebuilt')
