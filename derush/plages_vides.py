#!/usr/bin/env python3
"""Plages gardées sans mot : les plages de keep.json où aucun mot de aligned.json ne tombe.

Ne coupe RIEN : dans le doute on garde (une pause de phrase entre deux mots est légitime). Le rapport
cuts.md les liste, bornes SOURCE, pour que Cynthia tranche. Mesuré le 2026-12-01 sur C141 : 31 éclats
de bruit (0,24 à 1 s, 13 s au total) gardés dans de longs silences, sans que cuts.md n'en dise rien.

Usage : plages_vides.py aligned.json keep.json
        imprime la section Markdown pour cuts.md (rien s'il n'y en a pas), le nombre sur stderr."""
import json
import sys


def plages_vides(aligned, keep):
    mots = [(w["start"], w["end"]) for s in aligned["segments"] for w in s.get("words", []) if w["end"] > w["start"]]
    return [(k["start"], k["end"]) for k in keep
            if not any(s < k["end"] and e > k["start"] for s, e in mots)]


def section(aligned, keep):
    v = plages_vides(aligned, keep)
    if not v:
        return []
    return ["", "## Plages gardées sans mot (à relire : rien n'est coupé d'office)"] + \
        [f"- {s:.1f} -> {e:.1f} s ({e - s:.1f} s)" for s, e in v] + \
        [f"- Total : {len(v)} plage{'s' if len(v) > 1 else ''}, {sum(e - s for s, e in v):.1f} s"]


if __name__ == "__main__":
    a, k = json.load(open(sys.argv[1])), json.load(open(sys.argv[2]))
    print("\n".join(section(a, k)))
    print(len(plages_vides(a, k)), file=sys.stderr)
