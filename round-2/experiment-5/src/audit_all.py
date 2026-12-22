#!/usr/bin/env python3
"""Independent re-derivation of every draw x vocabulary order-5 and order-3 total-score d
from the saved per-type CSV tables (scipy.stats.spearmanr, no code from method.py), plus a
placebo: the same statistic on permuted tail counts must be near zero."""
import csv, json, os
import numpy as np
from scipy.stats import spearmanr

HERE = os.path.dirname(os.path.abspath(__file__))
RES = os.path.join(HERE, "results")


def load(path):
    cols = {}
    with open(path, newline="") as f:
        for row in csv.DictReader(f):
            for k, v in row.items():
                cols.setdefault(k, []).append(v)
    return cols


def d_from_table(cols, order):
    cnt = np.log(np.array(cols["tail_count"], dtype=float))
    b = np.array(cols[f"bpe_o{order}_total"], dtype=float)
    u = np.array(cols[f"unigram_o{order}_total"], dtype=float)
    return spearmanr(b, cnt).correlation - spearmanr(u, cnt).correlation


out = {"fits": {}, "placebo_d_o5": None}
max_gap = 0.0
for k in range(3):
    for V in (8000, 16000):
        cols = load(os.path.join(RES, f"draw{k}_V{V}_pertype.csv"))
        stored = json.load(open(os.path.join(RES, f"draw{k}_V{V}.json")))["metrics"]
        rec = {}
        for order in (3, 5):
            re_d = d_from_table(cols, order)
            st = stored[f"o{order}_total"]["d"]
            rec[f"o{order}_total"] = {"rederived": re_d, "stored": st, "abs_diff": abs(re_d - st)}
            max_gap = max(max_gap, abs(re_d - st))
        out["fits"][f"draw{k}_V{V}"] = rec
cols = load(os.path.join(RES, "draw0_V16000_pertype.csv"))
rng = np.random.default_rng(20260101)
cnt = np.log(np.array(cols["tail_count"], dtype=float))
perm = rng.permutation(cnt.shape[0])
b = np.array(cols["bpe_o5_total"], dtype=float)
u = np.array(cols["unigram_o5_total"], dtype=float)
out["placebo_d_o5"] = float(spearmanr(b, cnt[perm]).correlation - spearmanr(u, cnt[perm]).correlation)
out["max_abs_gap_point_estimates"] = max_gap
out["note"] = "Bootstrap intervals were not independently re-derived in this audit; the placebo here is a single permutation point estimate. The placebo interval in results/placebo.json is from the pipeline."
with open(os.path.join(RES, "audit_all.json"), "w") as f:
    json.dump(out, f, indent=2)
print(json.dumps({"max_abs_gap": max_gap, "placebo_d_o5": out["placebo_d_o5"]}, indent=2))
assert max_gap < 1e-6, max_gap
