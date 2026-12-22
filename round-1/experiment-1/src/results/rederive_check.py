#!/usr/bin/env python3
"""Independent re-derivation of the headline numbers from the raw per-type table.

Different code path from method.py: reads per_type_scores.csv with the csv module, uses
scipy.stats.spearmanr for every correlation, and bootstraps with an explicit Python loop.
Also runs a placebo: the tail counts are randomly permuted across word types (same permutation
for both arms), and the same statistic and bootstrap must show no difference.
"""
import csv
import json
import os

import numpy as np
from scipy.stats import spearmanr

HERE = os.path.dirname(os.path.abspath(__file__))
rows = list(csv.DictReader(open(os.path.join(HERE, "per_type_scores.csv"))))
count = np.array([float(r["tail_count"]) for r in rows])
y = np.log(count)
lp = {k: np.array([float(r[k]) for r in rows]) for k in
      ["bpe_8000_logp_o5", "unigram_8000_logp_o5", "bpe_16000_logp_o5", "unigram_16000_logp_o5"]}
published = json.load(open(os.path.join(HERE, "method_out.json")))["by_V"]

NBOOT = 200  # fewer resamples than the 2000 in method.py (time budget); compared loosely
rng = np.random.default_rng(12345)
n = len(y)
idx_boot = [rng.integers(0, n, n) for _ in range(NBOOT)]


def d_and_ci(lb, lu, yy, boot_idx):
    d = spearmanr(lb, yy)[0] - spearmanr(lu, yy)[0]
    bs = np.array([spearmanr(lb[i], yy[i])[0] - spearmanr(lu[i], yy[i])[0] for i in boot_idx])
    return d, np.percentile(bs, 2.5), np.percentile(bs, 97.5)


out = {}
for V in ["8000", "16000"]:
    lb, lu = lp[f"bpe_{V}_logp_o5"], lp[f"unigram_{V}_logp_o5"]
    d, lo, hi = d_and_ci(lb, lu, y, idx_boot)
    pub = published[V]["orders"]["5"]["subsets"]["all"]
    out[V] = {"real_d": d, "real_ci_200": [lo, hi],
              "published_d": pub["d"], "published_ci_2000": pub["ci95"]}

# placebo: permute the target across word types, same permutation for both arms
perm = rng.permutation(n)
yp = y[perm]
for V in ["8000", "16000"]:
    lb, lu = lp[f"bpe_{V}_logp_o5"], lp[f"unigram_{V}_logp_o5"]
    d, lo, hi = d_and_ci(lb, lu, yp, idx_boot)
    out[V]["placebo_d"] = d
    out[V]["placebo_ci_200"] = [lo, hi]
    out[V]["placebo_ci_excludes_0"] = bool(lo > 0 or hi < 0)

print(json.dumps(out, indent=2, default=float))
