"""Shuffled-key control.  python3 src/control.py   (needs: pip install wordfreq)

The values of the key are shuffled among the signs 1000 times (seed 0). For the real key and for
each shuffle we count how many decoded words (3 letters or more) occur in the wordfreq lists for
German, English, Italian and Spanish. wordfreq has no Latin list, so Latin forms are only caught
when a Romance language shares them; this lowers the real score, not the shuffles' chance.
U and V are one sign, so both spellings are tried."""
import random, itertools
from wordfreq import zipf_frequency
from decode import load_key, lines, dec
LANGS = ('de', 'en', 'it', 'es')

def known(w):
    w = w.lower()
    if len(w) < 3:
        return False
    cands = {w}; idx = [i for i, c in enumerate(w) if c == 'u']
    for r in range(1, min(len(idx), 2) + 1):
        for comb in itertools.combinations(idx, r):
            t = list(w)
            for i in comb:
                t[i] = 'v'
            cands.add(''.join(t))
    return any(zipf_frequency(c, l) > 0 for c in cands for l in LANGS)

KEY = load_key(); L = list(lines())

def score(key):
    ws = [w for _, _, wl in L for w in dec(wl, key).split()]
    return sum(known(w) for w in ws), ws

if __name__ == '__main__':
    s, ws = score(KEY); print('real key:', s, 'of', len(ws), 'words found in the lists')
    names = [k for k in KEY if k != 'brkR']; vals = [KEY[k] for k in names]; rnd = random.Random(0); res = []
    for _ in range(1000):
        v = vals[:]; rnd.shuffle(v); k = dict(zip(names, v)); k['brkR'] = k['z']; res.append(score(k)[0])
    print('1000 shuffles: max', max(res), 'mean %.2f' % (sum(res) / len(res)), '| shuffles >= real:', sum(r >= s for r in res))
