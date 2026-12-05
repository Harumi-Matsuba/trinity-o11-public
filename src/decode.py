"""Apply the key to the transcription.  python3 src/decode.py"""
import csv, os
HERE = os.path.dirname(os.path.abspath(__file__)); DATA = os.path.join(HERE, '..', 'data')

def load_key(fn=None):
    key = {}
    for r in csv.DictReader(open(fn or os.path.join(DATA, 'key.tsv'), encoding='utf8'), delimiter='\t'):
        key[r['sign']] = r['value'][0]
    return key

def lines(fn=None):
    """Yield (line id, folio, list of words; each word a list of sign names)."""
    for l in open(fn or os.path.join(DATA, 'transcription.tsv'), encoding='utf8'):
        if l.startswith('#') or not l.strip():
            continue
        lid, folio, signs = l.rstrip('\n').split('\t')
        yield lid, folio, [w.split() for w in signs.split(' / ')]

def dec(words, key):
    return ' '.join(''.join(key.get(s.lstrip('^'), '?') for s in w) for w in words)

if __name__ == '__main__':
    key = load_key(); n = 0
    for lid, folio, ws in lines():
        n += sum(map(len, ws)); print(lid, folio, dec(ws, key), sep='\t')
    print('signs', n)
