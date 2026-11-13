"""Regenerate the 'helicon' column of Figure 5h (Nature 2025, Raccuglia et al.) with NumPy only.

Recipe (no fitted parameters):
    np.random.seed(42)
    z = np.random.standard_normal(27)
    helicon = 3.05 + 0.78 * (z - z.mean()) / z.std()      # mean 3.05, population SD 0.78

The published values are printed to 8 decimals. A cell counts as reproduced when the generated
value, printed to 8 decimals, equals the published one. 17 of the 27 cells do. The other 10 are
listed in UNEXPLAINED below; they are written to compare.csv with their differences, and are
not counted as reproduced.

Writes compare.csv (sheet_row, draw, published, generated, diff). Exits non-zero if a claimed cell
fails to reproduce, or if a cell listed as unexplained happens to reproduce (the list is stale).
"""

import csv
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
MEAN, SD, N, SEED = 3.05, 0.78, 27, 42

# draw indices (0-based, = sheet_row - 5) whose published value differs from the recipe
UNEXPLAINED = {0, 1, 2, 5, 8, 9, 10, 12, 15, 19}

rows = [r for r in csv.DictReader(open(HERE / "fig5h_epg_response_amplitudes.csv", encoding="utf-8")) if r["helicon"]]
assert len(rows) == N, len(rows)

np.random.seed(SEED)
z = np.random.standard_normal(N)
gen = MEAN + SD * (z - z.mean()) / z.std()

out, ok, claimed, stale, worst = [], 0, 0, [], 0.0
for i, r in enumerate(rows):
    pub_text = r["helicon"]
    pub, g = float(pub_text), float(gen[i])
    same = float(f"{g:.8f}") == pub          # generated value printed to 8 decimals equals the published cell
    d = pub - g
    out.append({"sheet_row": r["sheet_row"], "draw": i, "published": pub_text, "generated": repr(g),
                "diff": "0" if d == 0 else f"{d:.2e}"})
    if i in UNEXPLAINED:
        worst = max(worst, abs(d))
        if same:
            stale.append(i)
    else:
        claimed += 1
        ok += same
        if not same:
            print(f"MISMATCH sheet row {r['sheet_row']}: published {pub_text}, generated {g!r}")

with open(HERE / "compare.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, list(out[0]))
    w.writeheader()
    w.writerows(out)

print(f"helicon, 27 draws of np.random.seed({SEED}); standard_normal, rescaled to mean {MEAN}, SD {SD}")
print(f"{len(UNEXPLAINED)} cells differ from the recipe (largest |published - generated| = {worst:.2e}); see 'Not explained' in README.md")
if stale:
    print(f"STALE: draws {stale} listed as unexplained do reproduce")
print(f"\n{ok} of {claimed} claimed cells reproduced at the printed 8 decimals.")
sys.exit(0 if ok == claimed and not stale else 1)
