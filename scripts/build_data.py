import json, re, math
from collections import defaultdict, Counter

import os
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'data') + '/'
ar = json.load(open(D + 'ara-quransimple.json'))['quran']
en = json.load(open(D + 'eng-ummmuhammad.json'))['quran']
info = json.load(open(D + 'info.json'))
order = json.load(open(D + 'order.json'))
assert len(ar) == len(en) == 6236
BASM = ar[0]['text'].strip()
for a in ar:
    if a['verse'] == 1 and a['chapter'] not in (1, 9) and a['text'].startswith(BASM):
        a['text'] = a['text'][len(BASM):].strip()
assert not any(a['text'].startswith(BASM) for a in ar if a['chapter'] != 1 and a['verse']==1)

# ---- surah meta
surahs = []
for c, o in zip(info['chapters'], order):
    assert c['chapter'] == o['s']
    surahs.append({
        'n': c['chapter'], 'name': c['name'], 'en': c['englishname'], 'ar': c['arabicname'],
        'ayahs': o['ayahs'], 'order': o['order'], 'mk': 1 if o['meccan'] else 0,
    })
assert sum(s['ayahs'] for s in surahs) == 6236

juz = []
for c in info['chapters']:
    for v in c['verses']:
        juz.append(v['juz'])
assert len(juz) == 6236

# ---- Arabic normalisation for wording similarity
DIAC = re.compile(r'[ؐ-ًؚ-ٰٟۖ-ۭـ]')
def norm(t):
    t = DIAC.sub('', t)
    t = re.sub('[إأآٱ]', 'ا', t)
    t = t.replace('ى', 'ي').replace('ة', 'ه').replace('ؤ', 'و').replace('ئ', 'ي')
    t = re.sub(r'[^ء-ي ]', ' ', t)
    return t.split()

toks = [norm(a['text']) for a in ar]

def grams(w):
    g = set()
    for n in (2, 3, 4):
        for i in range(len(w) - n + 1):
            g.add(' '.join(w[i:i + n]))
    return g

G = [grams(w) for w in toks]
df = Counter()
for g in G:
    df.update(g)
N = 6236
idf = {k: math.log(N / v) for k, v in df.items()}
index = defaultdict(list)
for i, g in enumerate(G):
    for k in g:
        if 2 <= df[k] <= 60:
            index[k].append(i)

similar = []
for i, g in enumerate(G):
    score = defaultdict(float)
    for k in g:
        if k in index:
            for j in index[k]:
                if j != i:
                    score[j] += idf[k] * (len(k.split()) - 1)
    tot = sum(idf[k] * (len(k.split()) - 1) for k in g) or 1
    cand = sorted(((s / tot, j) for j, s in score.items()), reverse=True)
    picked = []; same = 0
    for sc, j in cand:
        if sc < 0.12 or len(picked) >= 6: break
        if ar[j]['chapter'] == ar[i]['chapter']:
            if same >= 2: continue
            same += 1
        picked.append((j, round(sc, 3)))
    similar.append(picked)

linked = sum(1 for s in similar if s)
print('verses with similar links:', linked, 'avg links', sum(len(s) for s in similar) / N)

# ---- keyword topics on Saheeh translation
TOPICS = {
 'Patience': r'\bpatien|\bsteadfast|\bendur', 'Prayer': r'\bprayer|\bprostrat|\bbow\b|\bbowing',
 'Charity': r'\bcharit|\bzakah|\bspend(s|ing)? .{0,25}(way|cause) of allah|\bgive the poor|\bneedy',
 'Fasting': r'\bfast(ing)?\b|\bramadhan', 'Pilgrimage': r'\bhajj|\bumrah|\bpilgrim|\bka.bah|\bsacred house',
 'Mercy': r'\bmerc', 'Forgiveness': r'\bforgiv|\brepent', 'Gratitude': r'\bgrate|\bthank',
 'Trust in Allah': r'\brely upon allah|\breliance|\btrust in allah|\bdisposer of affairs',
 'Remembrance': r'\bremembrance|\bremember allah|\bexalt', 'Guidance': r'\bguid',
 'Paradise': r'\bparadise|\bgardens? beneath which|\bgardens? of', 'Hellfire': r'\bhell|\bthe fire\b|\bblaze|\bjahannam',
 'Day of Judgement': r'\bday of (resurrection|judgement|recompense)|\bthe hour\b|\bthe last day',
 'Resurrection': r'\bresurrect|\braise(d)? (up|again)|\bbring .{0,10} back to life',
 'Creation': r'\bcreat', 'Heavens and earth': r'\bheavens and (the )?earth',
 'Rain and water': r'\brain\b|\bwater', 'Night and day': r'\bnight and (the )?day|\balternation of',
 'Angels': r'\bangel', 'Jinn and Satan': r'\bjinn|\bsatan|\biblees|\bdevil',
 'Moses': r'\bmoses', 'Abraham': r'\babraham', 'Jesus and Mary': r'\bjesus|\bmary\b|\bson of mary',
 'Noah': r'\bnoah', 'Joseph': r'\bjoseph', 'Adam': r'\badam\b', 'David and Solomon': r'\bdavid\b|\bsolomon',
 'Pharaoh': r'\bpharaoh', 'Children of Israel': r'\bchildren of israel',
 'Muhammad': r'\bmuhammad|\bo prophet\b|\bthe messenger of allah', 'The Quran': r'\bqur.an\b|\bthis book\b|\bthe book\b',
 'Previous scriptures': r'\btorah|\bgospel|\bzabur|\bpeople of the scripture',
 'Justice': r'\bjustice|\bjust\b|\bequit|\bin justice', 'Family': r'\bparents|\bchildren\b|\bwi(fe|ves)|\bhusband|\borphan',
 'Marriage and divorce': r'\bmarr|\bdivorc|\bdowr', 'Wealth': r'\bwealth|\briches|\bmoney|\binterest\b|\busury|\briba',
 'Fighting': r'\bfight|\bbattle|\bstriv', 'Hypocrites': r'\bhypocrit', 'Disbelief': r'\bdisbeliev',
 'Faith': r'\bbelieve(rs)?\b|\bfaith', 'Oneness of Allah': r'\bno deity except|\bassociate .{0,15}with (allah|him)|\bone god',
 'Knowledge': r'\bknowledge|\bwisdom|\breason\b|\bunderstand|\bgive thought',
 'Signs': r'\bsigns?\b', 'Death': r'\bdeath|\bdie(s|d)?\b',
 'Food and provision': r'\bprovision|\beat\b|\bfood|\blawful', 'Animals': r'\bcattle|\bcamel|\bbees?\b|\bant\b|\bbirds?\b|\bspider|\bdog\b',
 'Sea and ships': r'\bsea\b|\bships?\b',
}
topics = {}
ver_topics = [[] for _ in range(N)]
tnames = list(TOPICS)
for ti, (t, rx) in enumerate(TOPICS.items()):
    r = re.compile(rx, re.I)
    ids = [i for i, e in enumerate(en) if r.search(e['text'])]
    topics[t] = len(ids)
    for i in ids:
        ver_topics[i].append(ti)
print({k: v for k, v in sorted(topics.items(), key=lambda x: -x[1])})
print('verses with a topic:', sum(1 for t in ver_topics if t))

out = {
    'surahs': surahs,
    'topics': tnames,
    'v': [[ar[i]['chapter'], ar[i]['verse'], juz[i], ar[i]['text'], en[i]['text'].strip(), ver_topics[i], [s[0] for s in similar[i]]] for i in range(N)],
}
json.dump(out, open(D + 'galaxy.json', 'w'), ensure_ascii=False, separators=(',', ':'))
import os; print('size MB', os.path.getsize(D + 'galaxy.json') / 1e6)
# spot checks
def key(i): return f"{ar[i]['chapter']}:{ar[i]['verse']}"
for k in ['55:13', '2:255', '1:1', '112:1']:
    s, a = map(int, k.split(':'))
    i = next(j for j, x in enumerate(ar) if x['chapter'] == s and x['verse'] == a)
    print(k, '->', [key(j) for j, _ in similar[i]])
