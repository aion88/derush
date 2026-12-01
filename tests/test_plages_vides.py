import json, os, subprocess, sys, tempfile, unittest

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(ROOT, "derush"))
import plages_vides  # noqa: E402

ALIGNED = {"segments": [{"words": [{"word": "bonjour", "start": 1.0, "end": 1.5}, {"word": "toi", "start": 1.6, "end": 2.0}]}]}
KEEP = [{"start": 0.9, "end": 2.1}, {"start": 10.0, "end": 10.5}]  # 1re : 2 mots dedans, 2e : du vide


class PlagesVides(unittest.TestCase):
    def test_seule_la_vide_est_listee(self):
        self.assertEqual(plages_vides.plages_vides(ALIGNED, KEEP), [(10.0, 10.5)])

    def test_aucune_vide_rien_a_ecrire(self):
        self.assertEqual(plages_vides.plages_vides(ALIGNED, KEEP[:1]), [])
        self.assertEqual(plages_vides.section(ALIGNED, KEEP[:1]), [])

    def test_section_bornes_duree_total(self):
        txt = "\n".join(plages_vides.section(ALIGNED, KEEP))
        self.assertIn("## Plages gardées sans mot", txt)
        self.assertIn("10.0 -> 10.5 s (0.5 s)", txt)
        self.assertIn("1 plage, 0.5 s", txt)
        self.assertNotIn("0.9", txt)

    def test_cli_ecrit_section_et_compte_sur_stderr(self):
        with tempfile.TemporaryDirectory() as t:
            a, k = os.path.join(t, "a.json"), os.path.join(t, "k.json")
            json.dump(ALIGNED, open(a, "w")); json.dump(KEEP, open(k, "w"))
            r = subprocess.run([sys.executable, "-I", os.path.join(ROOT, "derush", "plages_vides.py"), a, k],
                               capture_output=True, text=True)
        self.assertEqual(r.returncode, 0)
        self.assertIn("10.0 -> 10.5 s", r.stdout)
        self.assertEqual(r.stderr.strip(), "1")


if __name__ == "__main__":
    unittest.main()
