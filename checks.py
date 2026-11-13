"""Consistency checks on Figure 5h's three columns. No generator beyond the seed-42 normal stream
that replay.py uses is needed for observations 1-4; 5-6 recompute the paper's statistics.
"""

import csv
from pathlib import Path

import numpy as np
from scipy import stats

HERE = Path(__file__).resolve().parent
rows = list(csv.DictReader(open(HERE / "fig5h_epg_response_amplitudes.csv", encoding="utf-8")))
col = {c: np.array([float(r[c]) for r in rows if r[c]]) for c in ("control", "R5", "helicon")}
hel = col["helicon"]

np.random.seed(42)
z = np.random.standard_normal(27)
gen = 3.05 + 0.78 * (z - z.mean()) / z.std()
d = hel - gen
exact = np.abs(d) <= 5e-9
bad = np.flatnonzero(~exact)

print("1. Column sizes against the legend (n = 25 control, 30 R5, 27 helicon events)")
print("   transcribed:", {c: len(v) for c, v in col.items()})

print("\n2. The recipe has no fitted parameters")
b_fit, a_fit = np.polyfit(z[exact], hel[exact], 1)
print(f"   least-squares line through the {exact.sum()} reproduced cells: {a_fit:.9f} + {b_fit:.9f} * z")
print(f"   3.05 - b*mean(z), b = 0.78/SD(z):                              {3.05 - 0.78 / z.std() * z.mean():.9f} + {0.78 / z.std():.9f} * z")
print(f"   generated column: mean {gen.mean():.10f}, population SD {gen.std():.10f}")

print("\n3. Published helicon column against its own target (mean 3.05, population SD 0.78)")
print(f"   published mean {hel.mean():.7f}, population SD {hel.std():.7f}, sample SD {hel.std(ddof=1):.7f}, sum of 27 cells {hel.sum():.5f} (27 x 3.05 = {27 * 3.05:.5f})")

print("\n4. The 10 cells that differ from the recipe (published - generated)")
for i in bad:
    agree3 = f"{hel[i]:.3f}" == f"{gen[i]:.3f}"
    print(f"   sheet row {rows[i]['sheet_row']:>2}  published {hel[i]:.8f}  generated {gen[i]:.8f}  diff {d[i]:+.2e}  same to 3 decimals: {agree3}")
print(f"   {len(bad)} cells: {sum(abs(d[bad]) < 1e-4)} differ by under 1e-4, {sum(abs(d[bad]) >= 1e-4)} by about 3e-3; sum of the 10 differences {d[bad].sum():+.5f}")
sd_pub = hel.std()
hel_fixed = np.where(exact, hel, gen)
print(f"   replacing the 10 by the recipe's values moves the mean by {hel_fixed.mean() - hel.mean():+.6f} and the population SD by {hel_fixed.std() - sd_pub:+.6f}")

print("\n5. Descriptive statistics (Fig. 5h legend: mean +- s.e.m.)")
for c, v in col.items():
    print(f"   {c:8s} n={len(v):2d} mean {v.mean():8.4f}  s.e.m. {v.std(ddof=1) / np.sqrt(len(v)):.4f}  range {v.min():.3f} to {v.max():.3f}")

print("\n6. Kruskal-Wallis with Dunn's post hoc (Bonferroni over 3 pairs; no tied values)")
groups = [col["control"], col["R5"], col["helicon"]]
H, p = stats.kruskal(*groups)
print(f"   Kruskal-Wallis H = {H:.2f}, P = {p:.2e}   (legend: '**P = 0.004', one P for the figure)")
allv = np.concatenate(groups)
ranks = stats.rankdata(allv)
N = len(allv)
cut = np.cumsum([0] + [len(g) for g in groups])
mr = [ranks[cut[k]:cut[k + 1]].mean() for k in range(3)]
for i, j, name in ((0, 1, "control vs R5"), (0, 2, "control vs helicon"), (1, 2, "R5 vs helicon")):
    se = np.sqrt(N * (N + 1) / 12 * (1 / len(groups[i]) + 1 / len(groups[j])))
    zz = (mr[i] - mr[j]) / se
    padj = min(1.0, 2 * stats.norm.sf(abs(zz)) * 3)
    print(f"   Dunn {name:20s} z = {zz:6.2f}, adjusted P = {padj:.2e}")
Hf, pf = stats.kruskal(groups[0], groups[1], hel_fixed)
print(f"   with the 10 cells set to the recipe's values: H = {Hf:.2f}, P = {pf:.2e}")

print("\n7. Do the recipe's constants appear in the article text? (needs sources/, which is not committed)")
import glob, html, re
xml = glob.glob(str(HERE / "sources" / "*.xml"))
if xml:
    t = html.unescape(re.sub(r"<[^>]+>", "", open(xml[0], encoding="utf-8").read()))
    for s in ("3.05", "0.78"):
        print(f"   '{s}' occurs {len(re.findall(re.escape(s), t))} times in the article XML")
else:
    print("   sources/ not present; skipped")
