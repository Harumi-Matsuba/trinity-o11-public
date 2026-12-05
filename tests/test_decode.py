import os, sys, unittest
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'src'))
from decode import load_key, lines, dec
from agreement import agreement
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')

class T(unittest.TestCase):
    def setUp(self):
        self.key = load_key(); self.L = {lid: (f, ws) for lid, f, ws in lines()}

    def test_counts(self):
        self.assertEqual(len(self.L), 46)
        self.assertEqual(sum(len(w) for _, ws in self.L.values() for w in ws), 422)
        self.assertEqual(sum(len(dec(ws, self.key).split()) for _, ws in self.L.values()), 66)

    def test_every_sign_in_key(self):
        for _, ws in self.L.values():
            self.assertNotIn('?', dec(ws, self.key))

    def test_key_one_to_one(self):
        vals = [v for k, v in self.key.items() if k not in ('brkR', 's')]
        self.assertEqual(len(vals), len(set(vals)))

    def test_words(self):
        want = {'L12': 'AUGEN', 'L13': 'CALAMINARIS', 'L15': 'TUCIA', 'L10': 'BERBERIS', 'L36': 'TARTARI CRUDI',
                'L34': 'PREPARTZIO LINGNO GAIAKO', 'L17': 'HIRSTZUNGE', 'L07': 'PREPARCIO SPIRITUS UINI'}
        for k, v in want.items():
            self.assertEqual(dec(self.L[k][1], self.key), v)

    def test_plain_gloss_f48r(self):
        # f.48r: plain letters TARTARI / TARTARI CRUDI written above the cipher in another ink
        self.assertEqual(dec(self.L['L35'][1], self.key) + ' ' + dec(self.L['L36'][1], self.key), 'TARTARI TARTARI CRUDI')

    def test_agreement_figures(self):
        for fn, (m, d) in {'codex_after_review.txt': (421, 423), 'sonnet_after_review.txt': (400, 426),
                           'sonnet_before_review_run2.txt': (390, 424), 'sonnet_before_review_run1.txt': (376, 425)}.items():
            t = agreement(os.path.join(ROOT, 'second', fn))['all']
            self.assertEqual((t[0], t[2]), (m, d))

    def test_broken_input_fails(self):
        bad = dict(self.key); bad['lam'], bad['vee'] = bad['vee'], bad['lam']
        self.assertNotEqual(dec(self.L['L12'][1], bad), 'AUGEN')

if __name__ == '__main__':
    unittest.main()
