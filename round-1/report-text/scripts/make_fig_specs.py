"""Build the chart specs for the iteration-1 report figures from the artifacts' own JSON outputs.

Every plotted value and half-width is read from the artifact output files, never typed in.
Half-width = (ci_hi - ci_lo) / 2; the renderer draws symmetric error bars, so the bar is the
estimate +/- that half-width (the asymmetry of the bootstrap intervals is below 0.0002).
"""
import json
import os

E1 = "/work/work/run_srLRfPZ5WjA9/3_invention_loop/iter_1/gen_art/gen_art_experiment_1/method_out.json"
E2 = "/work/work/run_srLRfPZ5WjA9/3_invention_loop/iter_1/gen_art/gen_art_experiment_2/results/method_out.json"
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "figures")

e1 = json.load(open(E1))
cats1, vals1, errs1 = [], [], []
for V in ["8000", "16000"]:
    subsets = e1["by_V"][V]["orders"]["5"]["subsets"]
    for s, label in [("all", "all types"), ("ge2", "count at least 2"),
                     ("low", "count at or below median (2)"), ("high", "count above median (2)")]:
        x = subsets[s]
        lo, hi = x["ci95"]
        cats1.append(f"{int(V)//1000}k, {label}")
        vals1.append(x["d"])
        errs1.append((hi - lo) / 2)

spec1 = {
    "type": "forest",
    "title": "Order-5 difference d, BPE minus unigram",
    "xlabel": "d = rho(BPE) minus rho(unigram)",
    "aspect": "4:3",
    "null_line": 0.0,
    "categories": cats1,
    "series": [{"label": "d", "values": vals1, "errors": errs1}],
}

e2 = json.load(open(E2))
pt = e2["primary_point"]
iv = e2["primary_bootstrap"]["intervals"]
keys = [("bpe_8k", "BPE 8k"), ("uni_8k", "Unigram 8k"), ("bpe_16k", "BPE 16k"),
        ("uni_16k", "Unigram 16k"), ("length_only", "Length only")]
cats2, vals2, errs2 = [], [], []
for k, label in keys:
    r2 = iv[k]["r2"]
    cats2.append(label)
    vals2.append(pt[k]["r2"])
    errs2.append((r2["ci95_hi"] - r2["ci95_lo"]) / 2)

spec2 = {
    "type": "forest",
    "title": "Frequency signal in piece counts (R squared)",
    "xlabel": "R squared of ln(count) on pieces",
    "aspect": "4:3",
    "null_line": 0.0,
    "categories": cats2,
    "series": [{"label": "R2", "values": vals2, "errors": errs2}],
}

os.makedirs(OUT, exist_ok=True)
json.dump(spec1, open(os.path.join(OUT, "fig1_spec.json"), "w"), indent=1)
json.dump(spec2, open(os.path.join(OUT, "fig2_spec.json"), "w"), indent=1)
print(json.dumps({"fig1": {"categories": cats1, "values": vals1, "errors": errs1},
                  "fig2": {"categories": cats2, "values": vals2, "errors": errs2}}, indent=1))
