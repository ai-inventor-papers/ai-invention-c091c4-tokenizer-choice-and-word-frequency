"""Emit every table of iteration 1 from the artifacts' own JSON outputs (no hand-typed numbers)."""
import json

E1 = "/work/work/run_srLRfPZ5WjA9/3_invention_loop/iter_1/gen_art/gen_art_experiment_1"
E2 = "/work/work/run_srLRfPZ5WjA9/3_invention_loop/iter_1/gen_art/gen_art_experiment_2/results"
e1 = json.load(open(E1 + "/method_out.json"))
rd = json.load(open(E1 + "/results/rederive_check_out.json"))
e2 = json.load(open(E2 + "/method_out.json"))
au = json.load(open(E2 + "/audit_rederive.json"))
out = []
def f4(x): return "n/a" if x is None else f"{x:+.4f}"
def r4(x): return "n/a" if x is None else f"{x:.4f}"
def ci(c, fmt=f4): return "n/a" if c is None else f"[{fmt(c[0])}, {fmt(c[1])}]"
def T(title, header, rows):
    out.append(f"**{title}**\n")
    out.append("| " + " | ".join(header) + " |")
    out.append("|" + "|".join(["---"] * len(header)) + "|")
    for r in rows: out.append("| " + " | ".join(str(c) for c in r) + " |")
    out.append("")

BV = e1["by_V"]
# T1 order-5 headline
rows = []
names = {"all": "all types", "ge2": "count at least 2", "low": "count at or below median (2)", "high": "count above median (2)"}
for V in ["8000", "16000"]:
    for s in ["all", "ge2", "low", "high"]:
        x = BV[V]["orders"]["5"]["subsets"][s]
        rows.append([f"{int(V)//1000}k", names[s], f"{x['n_types']:,}", r4(x["rho_bpe"]), r4(x["rho_unigram"]),
                     f4(x["d"]), ci(x["ci95"]), x["verdict"]])
T("Table 1. Order-5 character model, Spearman rho against held-out tail count, by vocabulary and frequency subset (2,000 paired bootstrap resamples).",
  ["Vocab", "Subset", "Types", "rho BPE", "rho unigram", "d (BPE minus unigram)", "95% CI", "Verdict at 0.02"], rows)

# T2 orders
rows = []
for V in ["8000", "16000"]:
    for o in ["1", "3", "5"]:
        x = BV[V]["orders"][o]["subsets"]["all"]
        rows.append([f"{int(V)//1000}k", o, r4(x["rho_bpe"]), r4(x["rho_unigram"]), f4(x["d"]), ci(x["ci95"]), x["verdict"]])
T("Table 2. All word types at each Kneser-Ney order (1, 3, 5): rho, d and its bootstrap interval.",
  ["Vocab", "Order", "rho BPE", "rho unigram", "d", "95% CI", "Verdict at 0.02"], rows)

# T3 count bins order 5
rows = []
bins = [("count_1", "1"), ("count_2_3", "2 to 3"), ("count_4_9", "4 to 9"), ("count_10_plus", "10 or more")]
for key, lab in bins:
    a = BV["8000"]["orders"]["5"]["count_bin"][key]
    b = BV["16000"]["orders"]["5"]["count_bin"][key]
    rows.append([lab, f"{a['n_types']:,}", r4(a["rho_bpe"]), r4(a["rho_unigram"]), f"{a['mean_logp_diff_bpe_minus_unigram']:+.4f}",
                 r4(b["rho_bpe"]), r4(b["rho_unigram"]), f"{b['mean_logp_diff_bpe_minus_unigram']:+.4f}"])
T("Table 3. Order 5 by held-out count bin. rho is undefined where the count is constant (count 1). The last column of each vocabulary is the mean per-type log-probability, BPE minus unigram.",
  ["Count", "Types", "8k rho BPE", "8k rho unigram", "8k mean log-prob diff", "16k rho BPE", "16k rho unigram", "16k mean log-prob diff"], rows)

# T4 robustness
rows = []
for V in ["8000", "16000"]:
    rep = e1["replicates"][V][V]
    rows.append([f"{int(V)//1000}k", ", ".join(f4(x) for x in rep["d_per_replicate"]), f"{rep['sd_across_replicates']:.4f}"])
T("Table 4a. Tokenizer retraining only: order 5, d per tokenizer replicate (three resampled corpora) and its standard deviation.",
  ["Vocab", "d per replicate", "SD"], rows)
rows = []
for V in ["8000", "16000"]:
    p = rd[V]
    rows.append([f"{int(V)//1000}k", f4(p["published_d"]), f4(p["real_d"]), f4(p["placebo_d"]), ci(p["placebo_ci_200"]),
                 str(p["placebo_ci_excludes_0"])])
T("Table 4b. Independent re-derivation from the saved per-type table (scipy, 200 resamples) and permuted-label placebo (target permuted across types, same permutation for both tokenizers).",
  ["Vocab", "d published", "d re-derived", "d placebo", "placebo 95% CI", "placebo CI excludes 0"], rows)
ref = e1["references"]
rows = [["Length-only predictor (characters), all types", r4(ref["length_only_rho_all"]), "n/a"],
        ["Whole-word character model, order 5, no subword markers", r4(ref["no_subword_order5_rho_all"]), "n/a"],
        ["Boundary marker removed, both tokenizers, order 5", r4(e1["sensitivity"]["8000"]["5"]["rho_bpe"]), f4(e1["sensitivity"]["8000"]["5"]["d"])]]
T("Table 4c. Reference predictors and the boundary-marker control (all types).",
  ["Predictor or control", "rho", "d"], rows)
rows = []
for V in ["8000", "16000"]:
    o5 = e1["test_check"]
    rows.append([f"{int(V)//1000}k", r4(o5[f"bpe_{V[:-3] if False else V}_o5"]) if False else r4(o5[f"bpe_{V}_o5"]), r4(o5[f"unigram_{V}_o5"])])
T("Table 4d. Descriptive check on the official WikiText-103 test split, order 5 (not used for any decision).",
  ["Vocab", "rho BPE (test)", "rho unigram (test)"], rows)

# T5 concentration
rows = []
for V in ["8000", "16000"]:
    c = BV[V]["orders"]["5"]["concentration"]
    lo, hi = BV[V]["orders"]["5"]["subsets"]["low"]["d"], BV[V]["orders"]["5"]["subsets"]["high"]["d"]
    rows.append([f"{int(V)//1000}k", f4(lo), f4(hi), f4(c["d_low_minus_d_high"]), ci(c["ci95"])])
T("Table 5. Pre-registered concentration statistic, d(low) minus d(high), order 5. The sign is the literal test; the components show where the difference lies.",
  ["Vocab", "d low", "d high", "d(low) minus d(high)", "95% CI"], rows)

# T6 model fit
rows = []
for V in ["8000", "16000"]:
    for o in ["1", "3", "5"]:
        for t, tl in [("bpe", "BPE"), ("unigram", "unigram")]:
            m = e1["by_V"][V]["models"][t][o]
            best = m["dev_bits_per_symbol"][str(m["D"])]
            rows.append([f"{int(V)//1000}k", o, tl, m["D"], f"{best:.4f}", f"{m['dev_symbols']:,}"])
T("Table 6. Chosen absolute discount D (from the validation split) and dev-set bits per symbol at that D. Bits per symbol are not comparable across tokenizers: the two streams have different symbol counts, shown in the last column.",
  ["Vocab", "Order", "Tokenizer", "D", "Dev bits per symbol", "Dev symbols"], rows)

# T7 piece-count mechanism
rows = []
for V in ["8000", "16000"]:
    for t, tl in [("bpe", "BPE"), ("unigram", "unigram")]:
        p = BV[V]["piece_count"][t]
        rows.append([f"{int(V)//1000}k", tl, f"{p['mean_pieces_per_type']:.3f}", f"{p['median_pieces_per_type']:.0f}", f4(p["mechanism_spearman_pieces_vs_logfreq"])])
T("Table 7. Piece counts of the tail word types under each tokenizer, and their Spearman correlation with log tail count.",
  ["Vocab", "Tokenizer", "Mean pieces per type", "Median pieces", "Spearman, pieces vs log count"], rows)

# T8 exp2 primary
P = e2["primary_point"]; I = e2["primary_bootstrap"]["intervals"]
rows = []
for k, lab in [("bpe_8k", "BPE 8k"), ("uni_8k", "Unigram 8k"), ("bpe_16k", "BPE 16k"), ("uni_16k", "Unigram 16k")]:
    r2, rho, pr = I[k]["r2"], I[k]["rho"], I[k]["partial_rho"]
    rows.append([lab, f"{P[k]['r2']:.3f} {ci((r2['ci95_lo'], r2['ci95_hi']), lambda v: f'{v:.3f}')}",
                 f"{P[k]['rho']:.3f} {ci((rho['ci95_lo'], rho['ci95_hi']), lambda v: f'{v:.3f}')}",
                 f"{P[k]['partial_rho']:.3f} {ci((pr['ci95_lo'], pr['ci95_hi']), lambda v: f'{v:.3f}')}"])
L = I["length_only"]
rows.append(["Length only (piece = character)", f"{P['length_only']['r2']:.3f} {ci((L['r2']['ci95_lo'], L['r2']['ci95_hi']), lambda v: f'{v:.3f}')}",
             f"{P['length_only']['rho']:.3f} {ci((L['rho']['ci95_lo'], L['rho']['ci95_hi']), lambda v: f'{v:.3f}')}", "undefined"])
T("Table 8. Piece count as a predictor of ln(validation count), all 16,432 word types. Point estimate and 95% bootstrap interval (2,000 resamples).",
  ["Tokenizer", "R squared", "Spearman rho", "Partial rho (length controlled)"], rows)

# T9 paired differences (point differences from the point estimates; intervals from the paired bootstrap)
rows = []
pairs = [("bpe_minus_uni_8k", "BPE minus unigram, 8k", "bpe_8k", "uni_8k"),
         ("bpe_minus_uni_16k", "BPE minus unigram, 16k", "bpe_16k", "uni_16k"),
         ("bpe_16k_minus_8k", "BPE, 16k minus 8k", "bpe_16k", "bpe_8k"),
         ("uni_16k_minus_8k", "Unigram, 16k minus 8k", "uni_16k", "uni_8k")]
for k, lab, a, b in pairs:
    x = I[k]
    dr2 = P[a]["r2"] - P[b]["r2"]; drho = P[a]["rho"] - P[b]["rho"]; dpr = P[a]["partial_rho"] - P[b]["partial_rho"]
    rows.append([lab, f"{dr2:+.3f} {ci((x['r2']['ci95_lo'], x['r2']['ci95_hi']), lambda v: f'{v:+.3f}')}",
                 f"{drho:+.3f} {ci((x['rho']['ci95_lo'], x['rho']['ci95_hi']), lambda v: f'{v:+.3f}')}",
                 f"{dpr:+.3f} {ci((x['partial_rho']['ci95_lo'], x['partial_rho']['ci95_hi']), lambda v: f'{v:+.3f}')}"])
T("Table 9. Paired differences on the same bootstrap resamples: R squared, rho and partial rho, with 95% intervals.",
  ["Contrast", "Delta R squared", "Delta rho", "Delta partial rho"], rows)

# T10 robustness count>=2
R = e2["robustness_count_ge2"]
rows = []
for k, lab in [("bpe_8k", "BPE 8k"), ("uni_8k", "Unigram 8k"), ("bpe_16k", "BPE 16k"), ("uni_16k", "Unigram 16k"), ("length_only", "Length only")]:
    x = R[k]
    rows.append([lab, f"{x['r2']:.3f}", f"{x['rho']:.3f}", "undefined" if x["partial_rho"] is None else f"{x['partial_rho']:.3f}"])
T(f"Table 10. Robustness: word types with count at least 2 ({R['n_types']:,} types), point estimates.",
  ["Tokenizer", "R squared", "Spearman rho", "Partial rho"], rows)

# T11 median strata
M = e2["primary_median_strata_rho"]
rows = []
for k, lab in [("bpe_8k", "BPE 8k"), ("uni_8k", "Unigram 8k"), ("bpe_16k", "BPE 16k"), ("uni_16k", "Unigram 16k")]:
    rows.append([lab, f"{M['above_median'][k]['rho']:.3f}", f"{M['below_or_equal_median'][k]['rho']:.3f}"])
T(f"Table 11. Spearman rho by stratum split at the median count (2): above median ({M['above_median']['n_types']:,} types) and at or below median ({M['below_or_equal_median']['n_types']:,} types).",
  ["Tokenizer", "rho, count above median", "rho, count at or below median"], rows)

# T12 repeats
rows = []
for lab, src in [("seed 0 (primary)", None), ("seed 1", e2["repeats"]["seed1"]["point"]), ("seed 2", e2["repeats"]["seed2"]["point"])]:
    p = P if src is None else src
    rows.append([lab] + [f"{p[k]['r2']:.3f} / {p[k]['rho']:.3f}" for k in ["bpe_8k", "uni_8k", "bpe_16k", "uni_16k"]])
T("Table 12. Tokenizer retraining on three training windows (seeds 0, 1, 2): R squared / Spearman rho for each tokenizer.",
  ["Window", "BPE 8k", "Unigram 8k", "BPE 16k", "Unigram 16k"], rows)

# T13 within-length slopes
S = e2["primary_bin_slopes"]
rows = []
for k, lab in [("bpe_8k", "BPE 8k"), ("uni_8k", "Unigram 8k"), ("bpe_16k", "BPE 16k"), ("uni_16k", "Unigram 16k")]:
    rows.append([lab, f"{S[k]['count_weighted_mean_slope']:.3f}"])
T("Table 13. Count-weighted mean within-length-bin OLS slope of ln(count) on piece count (length bins with at least 50 types).",
  ["Tokenizer", "Count-weighted mean slope"], rows)

open("scripts/tables_iter1.md", "w").write("\n".join(out))
print("\n".join(out))
