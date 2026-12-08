"""Build site/roots.json: every Arabic root in the Quran -> the verses it appears in.

Source: Quranic Arabic Corpus morphology v0.4 (corpus.quran.com, GNU GPL), in the
Arabic-script edition at github.com/mustafa0x/quran-morphology. The source file is
read as is and is not published; only counts and verse lists derived from it are.

Output (one root per line):
  {"صبر": {"b": "Sbr", "n": 103, "v": [verse indexes 0-6235], "l": [[lemma, count], ...]}, ...}
"""
import json, os, re, sys, urllib.request
from collections import Counter, defaultdict

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
SRC_URL = 'https://raw.githubusercontent.com/mustafa0x/quran-morphology/master/quran-morphology.txt'
SRC = os.path.join(ROOT, 'data', 'quran-morphology.txt')

if not os.path.exists(SRC):
    print('downloading', SRC_URL)
    urllib.request.urlretrieve(SRC_URL, SRC)

# verse index = row position in site/verses.json
verses = json.load(open(os.path.join(ROOT, 'site', 'verses.json'), encoding='utf-8'))
vidx = {(v[0], v[1]): i for i, v in enumerate(verses)}
assert len(vidx) == 6236

# Buckwalter spelling, so "Sbr" also finds صبر
AR2BW = {'ء': "'", 'آ': '|', 'أ': '>', 'ؤ': '&', 'إ': '<', 'ئ': '}', 'ا': 'A', 'ب': 'b', 'ة': 'p', 'ت': 't',
         'ث': 'v', 'ج': 'j', 'ح': 'H', 'خ': 'x', 'د': 'd', 'ذ': '*', 'ر': 'r', 'ز': 'z', 'س': 's', 'ش': '$',
         'ص': 'S', 'ض': 'D', 'ط': 'T', 'ظ': 'Z', 'ع': 'E', 'غ': 'g', 'ف': 'f', 'ق': 'q', 'ك': 'k', 'ل': 'l',
         'م': 'm', 'ن': 'n', 'ه': 'h', 'و': 'w', 'ى': 'Y', 'ي': 'y'}

occ = Counter()                 # root -> number of words
rverses = defaultdict(set)      # root -> verse indexes
lemmas = defaultdict(Counter)   # root -> lemma -> count
for line in open(SRC, encoding='utf-8'):
    parts = line.rstrip('\n').split('\t')
    if len(parts) < 4 or not parts[0][:1].isdigit():
        continue
    m = re.search(r'ROOT:([^|]+)', parts[3])
    if not m:
        continue
    s, a = map(int, parts[0].split(':')[:2])
    r = m.group(1)
    occ[r] += 1
    rverses[r].add(vidx[(s, a)])
    lm = re.search(r'LEM:([^|]+)', parts[3])
    if lm:
        lemmas[r][lm.group(1)] += 1

out = {}
for r in sorted(occ, key=lambda r: -occ[r]):
    out[r] = {'b': ''.join(AR2BW.get(c, c) for c in r), 'n': occ[r], 'v': sorted(rverses[r]),
              'l': lemmas[r].most_common(8)}

dst = os.path.join(ROOT, 'site', 'roots.json')
with open(dst, 'w', encoding='utf-8') as f:
    f.write('{\n' + ',\n'.join(json.dumps(k, ensure_ascii=False) + ':' + json.dumps(v, ensure_ascii=False, separators=(',', ':'))
                               for k, v in out.items()) + '\n}\n')
print(f'{len(out)} roots -> {dst} ({os.path.getsize(dst)//1024} KB)')
print('check: صبر =', out['صبر']['n'], 'words in', len(out['صبر']['v']), 'verses;', out['صبر']['b'])
