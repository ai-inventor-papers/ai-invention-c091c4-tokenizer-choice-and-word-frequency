#!/usr/bin/env python3
"""Assemble method_out.json (full), mini and preview versions from results/ and draw the card figure."""
import json, os, shutil
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

HERE = os.path.dirname(os.path.abspath(__file__))
RES = os.path.join(HERE, "results")
ld = lambda p: json.load(open(os.path.join(HERE, p)))
# Figure only. JSON outputs are written by: method.py export

os.makedirs(os.path.join(HERE, "card"), exist_ok=True)
fig, ax = plt.subplots(figsize=(7, 4.6), dpi=150)
from matplotlib.patches import Patch
vals, lo, hi, cols = [], [], [], []
names = {8000: "8,000 vocabulary", 16000: "16,000 vocabulary"}
for V, c in ((8000, "#4C72B0"), (16000, "#DD8452")):
    for k in range(3):
        m = ld(f"results/draw{k}_V{V}.json")["metrics"]["o5_total"]
        vals.append(m["d"]); lo.append(m["ci95"][0]); hi.append(m["ci95"][1]); cols.append(c)
x = list(range(len(vals)))
ax.bar(x, vals, color=cols, width=0.8)
ax.errorbar(x, vals, yerr=[[v - l for v, l in zip(vals, lo)], [h - v for v, h in zip(vals, hi)]], fmt="none", ecolor="black", capsize=4)
ax.axhline(-0.02, color="gray", linestyle="--", linewidth=1)
ax.text(-0.4, -0.0185, "relevance threshold (minus 0.02)", fontsize=11, ha="left", color="dimgray")
ax.set_xticks(x); ax.set_xticklabels(["Draw 1", "Draw 2", "Draw 3"] * 2, fontsize=11)
ax.set_ylabel("Spearman correlation gap,\nbyte-pair encoding minus unigram", fontsize=11)
ax.set_title("Tokenizer effect on character-level word frequency prediction", fontsize=12)
ax.tick_params(axis="y", labelsize=11)
ax.legend(handles=[Patch(color="#4C72B0", label=names[8000]), Patch(color="#DD8452", label=names[16000])], fontsize=11, loc="lower left")
fig.tight_layout()
fig.savefig(os.path.join(HERE, "card", "figure.png"))
print("ok")
