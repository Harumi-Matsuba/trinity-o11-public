"""Agreement between the transcription and a second reading.  python3 src/agreement.py second/<file>

Per line, the two sign sequences are aligned (difflib) and the matching signs counted; the
denominator is the longer of the two sequences. Where the second reader gave two candidates
(a/b) the first is used. Agreement is given by sign name and by key value, overall and for the
three groups of leaves A = L01-L15, B = L16-L32, C = L33-L46."""
import sys, re, difflib
from decode import load_key, lines

def load_second(fn):
    d = {}
    for l in open(fn, encoding='utf8'):
        m = re.match(r'(L\d\d):(.*)', l)
        if m:
            d[m.group(1)] = [s.lstrip('^').split('/')[0].strip('"').replace('x', 'X') for s in m.group(2).split() if s != '/']
    return d

def match(x, y):
    return sum(b.size for b in difflib.SequenceMatcher(None, x, y, autojunk=False).get_matching_blocks())

def agreement(fn):
    key = load_key(); b = load_second(fn); tot = {}
    for lid, _, ws in lines():
        x = [s.lstrip('^') for w in ws for s in w]; y = b.get(lid, [])
        n = int(lid[1:]); g = 'A' if n <= 15 else 'B' if n <= 32 else 'C'
        mn = match(x, y); mv = match([key.get(s, s) for s in x], [key.get(s, s) for s in y]); d = max(len(x), len(y))
        for k in (g, 'all'):
            t = tot.setdefault(k, [0, 0, 0]); t[0] += mn; t[1] += mv; t[2] += d
    return tot

if __name__ == '__main__':
    for fn in sys.argv[1:]:
        tot = agreement(fn); print(fn)
        for k in ('A', 'B', 'C', 'all'):
            mn, mv, d = tot[k]; print('  %-3s by name %d/%d = %.1f%%   by value %d/%d = %.1f%%' % (k, mn, d, 100 * mn / d, mv, d, 100 * mv / d))
