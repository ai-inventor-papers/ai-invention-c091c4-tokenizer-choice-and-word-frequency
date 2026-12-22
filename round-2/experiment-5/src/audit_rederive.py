#!/usr/bin/env python3
"""Independent re-derivation of the draw 0, 16k, order-5 total-score d from the saved
per-type table, using scipy.stats.spearmanr directly (no code shared with method.py).
Writes results/audit_rederive.json and exits non-zero if the match is worse than 1e-6."""
import csv
import json
import math
import os
import sys

import numpy as np
from scipy.stats import spearmanr

HERE = os.path.dirname(os.path.abspath(__file__))
RES = os.path.join(HERE, "results")
TABLE = os.path.join(RES, "draw0_V16000_pertype.csv")
JSON_IN = os.path.join(RES, "draw0_V16000.json")


def main():
    counts, bpe, uni = [], [], []
    with open(TABLE, newline="") as f:
        for row in csv.DictReader(f):
            counts.append(float(row["tail_count"]))
            bpe.append(float(row["bpe_o5_total"]))
            uni.append(float(row["unigram_o5_total"]))
    counts = np.array(counts)
    log_c = np.log(counts)
    rho_bpe = spearmanr(np.array(bpe), log_c).correlation
    rho_uni = spearmanr(np.array(uni), log_c).correlation
    d = float(rho_bpe - rho_uni)
    with open(JSON_IN) as f:
        stored = json.load(f)["metrics"]["o5_total"]["d"]
    diff = abs(d - stored)
    out = {"rederived_d": d, "stored_d": stored, "abs_diff": diff,
           "rho_bpe": float(rho_bpe), "rho_unigram": float(rho_uni),
           "n_types": int(counts.size), "tolerance": 1e-6, "passed": bool(diff <= 1e-6)}
    with open(os.path.join(RES, "audit_rederive.json"), "w") as f:
        json.dump(out, f, indent=2)
    print(json.dumps(out, indent=2))
    if not out["passed"]:
        sys.exit(1)


if __name__ == "__main__":
    main()
