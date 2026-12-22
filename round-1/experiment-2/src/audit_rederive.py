"""Independent re-derivation of headline numbers from results/word_table.csv only.

Different code path from method.py: pandas corr for Pearson/Spearman, residuals from
numpy.polyfit (not lstsq), a separate bootstrap seed (1), and a placebo run with
log-frequency shuffled, which must NOT show a BPE-minus-unigram difference.
"""
import json
from pathlib import Path

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parent
t = pd.read_csv(ROOT / "results" / "word_table.csv")
assert not t.isna().any().any()
COLS = {"bpe_8k": "piece_bpe_8k", "uni_8k": "piece_uni_8k",
        "bpe_16k": "piece_bpe_16k", "uni_16k": "piece_uni_16k"}


def partial(piece, logf, clen):
    rk = lambda s: s.rank(method="average").to_numpy(float)
    rp, rl, rc = rk(piece), rk(logf), rk(clen)
    def resid(y):
        b = np.polyfit(rc, y, 1)
        return y - np.polyval(b, rc)
    return float(np.corrcoef(resid(rp), resid(rl))[0, 1])


def stats_of(df, col):
    p = df[col].astype(float)
    return {
        "r2": float(df["log_freq"].corr(p, method="pearson") ** 2),
        "rho": float(p.corr(df["log_freq"], method="spearman")),
        "partial_rho": partial(p, df["log_freq"], df["char_len"].astype(float)),
    }


def diff_ci(df, a, b, B, seed):
    rng = np.random.default_rng(seed)
    n = len(df)
    out = {"r2": [], "rho": []}
    for _ in range(B):
        s = df.iloc[rng.integers(0, n, n)]
        sa, sb = stats_of(s, COLS[a]), stats_of(s, COLS[b])
        out["r2"].append(sa["r2"] - sb["r2"])
        out["rho"].append(sa["rho"] - sb["rho"])
    return {k: [float(np.percentile(v, 2.5)), float(np.percentile(v, 97.5))] for k, v in out.items()}


result = {"point": {k: stats_of(t, c) for k, c in COLS.items()}}
result["point"]["length_only_r2"] = float(t["char_len"].corr(t["log_freq"]) ** 2)
result["n_types"] = len(t)
result["sum_counts"] = int(t["count"].sum())

B = 200
result["bootstrap_bpe_minus_uni_8k_seed1"] = diff_ci(t, "bpe_8k", "uni_8k", B, 1)
result["bootstrap_bpe_minus_uni_16k_seed1"] = diff_ci(t, "bpe_16k", "uni_16k", B, 1)

# placebo: shuffle the outcome; the paired difference must be near zero and its CI must straddle 0
shuf = t.copy()
shuf["log_freq"] = np.random.default_rng(7).permutation(t["log_freq"].to_numpy())
result["placebo_shuffled_outcome"] = {
    "point_bpe_minus_uni_8k_rho": stats_of(shuf, COLS["bpe_8k"])["rho"] - stats_of(shuf, COLS["uni_8k"])["rho"],
    "point_bpe_minus_uni_8k_r2": stats_of(shuf, COLS["bpe_8k"])["r2"] - stats_of(shuf, COLS["uni_8k"])["r2"],
    "bootstrap_bpe_minus_uni_8k_rho_ci": diff_ci(shuf, "bpe_8k", "uni_8k", 200, 1)["rho"],
}
with open(ROOT / "results" / "audit_rederive.json", "w") as fh:
    json.dump(result, fh, indent=2)
print(json.dumps(result, indent=2))
