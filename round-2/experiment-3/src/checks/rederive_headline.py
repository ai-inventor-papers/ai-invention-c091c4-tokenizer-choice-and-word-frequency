"""Independent re-derivation of the headline total d (16k, order 5, primary draw) from the raw word table.
Uses scipy.stats.spearmanr on the CSV columns, not the pipeline's rank/Pearson code path.
Also runs the same statistic on permuted frequency labels, which should give d near zero."""
import csv, math
import numpy as np
from scipy.stats import spearmanr
from pathlib import Path

path = Path(__file__).resolve().parent.parent / "results" / "word_table.csv"
with open(path, encoding="utf-8") as f:
    rows = list(csv.DictReader(f))
y = np.log(np.array([float(r["tail_A_count"]) for r in rows]))
sb = np.array([float(r["bpe_v16000_o5_S"]) for r in rows])
su = np.array([float(r["uni_v16000_o5_S"]) for r in rows])
rb = spearmanr(sb, y).statistic
ru = spearmanr(su, y).statistic
print(f"types={len(rows)}  rho_bpe={rb:.5f}  rho_uni={ru:.5f}  d_total={rb - ru:+.5f}")
print("pipeline value: d_total = -0.02712 (rho_bpe-rho_uni)")
rng = np.random.default_rng(1)
pd = []
for _ in range(200):
    yp = rng.permutation(y)
    pd.append(spearmanr(sb, yp).statistic - spearmanr(su, yp).statistic)
pd = np.array(pd)
print(f"placebo (200 label permutations): mean={pd.mean():+.5f} 2.5%={np.percentile(pd,2.5):+.5f} 97.5%={np.percentile(pd,97.5):+.5f}")
