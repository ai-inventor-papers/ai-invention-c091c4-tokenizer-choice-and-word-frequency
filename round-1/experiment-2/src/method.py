#!/usr/bin/env python3
"""Tokenizer pieces vs held-out word frequency (BPE vs unigram, 8k and 16k).

Pipeline (see README.md):
  1. Corpus: WikiText-103 (raw, pinned revision). Training text = word windows of the
     train split (seed 0 = first 20M words; seeds 1, 2 = following windows).
     Held-out text = full validation split, used only for word counts.
  2. Train HuggingFace `tokenizers` BPE and Unigram models at vocab 8000 and 16000 with
     the same Whitespace pre-tokenizer and the same training file.
  3. Word table: every held-out alphabetic lowercase type of length 1..30, with its count,
     ln(count), character length, and the piece count each tokenizer assigns to the word alone.
  4. Statistics: R^2 of ln(count) on piece count (linear fit), Spearman rho, length-partialled
     Spearman rho (rank-based partial correlation), and within-length-bin OLS slopes.
  5. Percentile bootstrap (over word types) for every statistic and for paired differences.
  6. Robustness: count >= 2 subset. Repeats: tokenizer retraining on other train windows.

Usage:
  uv run method.py            # full run (primary seed 0, bootstrap 2000, repeats 1 and 2)
  uv run method.py --quick    # 200k training words, 20k validation words, 200 resamples
"""
import argparse
import gc
import json
import math
import re
import time
from collections import Counter
from pathlib import Path

import numpy as np
import pandas as pd
from scipy import stats
from tokenizers import Tokenizer, models, pre_tokenizers, trainers

ROOT = Path(__file__).resolve().parent
SCRATCH = ROOT / "scratch"
ART = ROOT / "artifacts"
RES = ROOT / "results"

DATASET = "Salesforce/wikitext"
CONFIG = "wikitext-103-raw-v1"
REVISION = "b08601e04326c79dfdd32d625aee71d232d685c3"  # resolved via HfApi().dataset_info

TOKENIZERS = [("bpe", 8000), ("uni", 8000), ("bpe", 16000), ("uni", 16000)]
NAMES = ["bpe_8k", "uni_8k", "bpe_16k", "uni_16k"]
PIECE_COL = {n: f"piece_{n}" for n in NAMES}
BIN_MIN_TYPES = 50
HYPOTHESIS_THRESHOLD = 0.02  # rho-difference threshold named in the artifact plan

HEADER_RE = re.compile(r"^\s*=.*=\s*$")
NON_ALPHA_RE = re.compile(r"[^a-z]+")


def line_words(line):
    """Normalize one raw WikiText line: drop headers, lowercase, keep a-z runs as words."""
    if HEADER_RE.match(line):
        return []
    return NON_ALPHA_RE.sub(" ", line.lower()).split()


# ----------------------------------------------------------------------------- corpus
def build_train_subsets(train_texts, windows):
    """One pass over the train split; writes each word window to scratch/train_subset_seed{s}.txt.

    windows: {seed: (start_word, end_word)} as indices into the normalized train word stream.
    """
    SCRATCH.mkdir(parents=True, exist_ok=True)
    paths = {s: SCRATCH / f"train_subset_seed{s}.txt" for s in windows}
    fhs = {s: open(paths[s], "w", encoding="utf-8") for s in windows}
    written = {s: 0 for s in windows}
    max_end = max(e for _, e in windows.values())
    g = 0
    try:
        for text in train_texts:
            ws = line_words(text)
            if not ws:
                continue
            for s, (a, b) in windows.items():
                lo, hi = max(a, g), min(b, g + len(ws))
                if lo < hi:
                    fhs[s].write(" ".join(ws[lo - g:hi - g]) + "\n")
                    written[s] += hi - lo
            g += len(ws)
            if g >= max_end:
                break
    finally:
        for fh in fhs.values():
            fh.close()
    for s in windows:
        if written[s] < windows[s][1] - windows[s][0]:
            print(f"WARNING seed {s}: window only has {written[s]} words (train stream {g})")
    return paths, written, g


def write_valid(valid_texts, n_valid_words):
    words = []
    for text in valid_texts:
        words.extend(line_words(text))
    total_tokens = len(words)
    if n_valid_words is not None:
        words = words[:n_valid_words]
    SCRATCH.mkdir(parents=True, exist_ok=True)
    with open(SCRATCH / "valid.txt", "w", encoding="utf-8") as fh:
        fh.write(" ".join(words) + "\n")
    return Counter(words), total_tokens, len(words)


# ----------------------------------------------------------------------------- tokenizers
def train_tokenizer(algo, vocab, train_path, out_json):
    if algo == "bpe":
        tok = Tokenizer(models.BPE(unk_token="[UNK]"))
        trainer = trainers.BpeTrainer(vocab_size=vocab, special_tokens=["[UNK]"], show_progress=False)
    else:
        tok = Tokenizer(models.Unigram())
        trainer = trainers.UnigramTrainer(
            vocab_size=vocab, special_tokens=["[UNK]"], unk_token="[UNK]", show_progress=False
        )
    tok.pre_tokenizer = pre_tokenizers.Whitespace()
    t0 = time.time()
    tok.train([str(train_path)], trainer)
    dt = time.time() - t0
    out_json.parent.mkdir(parents=True, exist_ok=True)
    tok.save(str(out_json))
    return tok, {"train_seconds": round(dt, 1), "vocab_reached": tok.get_vocab_size()}


def piece_counts(tok, words):
    return np.array([len(tok.encode(w, add_special_tokens=False).ids) for w in words], dtype=np.int64)


# ----------------------------------------------------------------------------- statistics
def pearson_r2(x, y):
    if np.ptp(x) == 0 or np.ptp(y) == 0:
        return float("nan")
    return float(np.corrcoef(x, y)[0, 1] ** 2)


def spearman(x, y):
    if np.ptp(x) == 0 or np.ptp(y) == 0:
        return float("nan")
    return float(stats.spearmanr(x, y)[0])


def partial_spearman(x, y, z):
    """Spearman partial correlation of x and y controlling for z: rank-transform all three,
    regress each rank on rank(z) with an intercept, correlate the residuals."""
    rx, ry, rz = stats.rankdata(x), stats.rankdata(y), stats.rankdata(z)
    X = np.column_stack([np.ones_like(rz), rz])
    ex = rx - X @ np.linalg.lstsq(X, rx, rcond=None)[0]
    ey = ry - X @ np.linalg.lstsq(X, ry, rcond=None)[0]
    # tolerance: when x (or y) is a function of z, its residual is floating-point noise
    if ex.std() < 1e-9 or ey.std() < 1e-9:
        return float("nan")
    return float(np.corrcoef(ex, ey)[0, 1])


def stat_block(piece, logf, clen):
    return {
        "r2": pearson_r2(piece.astype(float), logf),
        "rho": spearman(piece, logf),
        "partial_rho": partial_spearman(piece, logf, clen),
    }


def length_bin(c):
    if c <= 3:
        return "1-3"
    if c >= 11:
        return "11+"
    return str(int(c))


def bin_slopes(piece, logf, clen):
    bins = np.array([length_bin(c) for c in clen])
    out, wsum, wslope = {}, 0, 0.0
    for lab in ["1-3", "4", "5", "6", "7", "8", "9", "10", "11+"]:
        m = bins == lab
        n = int(m.sum())
        if n < BIN_MIN_TYPES or np.ptp(piece[m]) == 0:
            out[lab] = {"n_types": n, "slope": None}
            continue
        slope = float(np.polyfit(piece[m].astype(float), logf[m], 1)[0])
        out[lab] = {"n_types": n, "slope": slope}
        wsum += n
        wslope += n * slope
    out["count_weighted_mean_slope"] = (wslope / wsum) if wsum else None
    return out


def point_estimates(data, logf, clen, mask=None):
    """data: {name: piece array}. Returns per-tokenizer stats plus the length-only baseline."""
    if mask is not None:
        logf, clen = logf[mask], clen[mask]
        data = {k: v[mask] for k, v in data.items()}
    res = {}
    for n in NAMES:
        res[n] = stat_block(data[n], logf, clen)
    res["length_only"] = stat_block(clen, logf, clen)
    res["n_types"] = int(len(logf))
    return res


def median_strata(data, logf, clen, above):
    out = {}
    for label, m in [("above_median", above), ("below_or_equal_median", ~above)]:
        out[label] = {"n_types": int(m.sum())}
        for n in NAMES:
            out[label][n] = {"rho": spearman(data[n][m], logf[m])}
    return out


# ----------------------------------------------------------------------------- bootstrap
STAT_KEYS = ["r2", "rho", "partial_rho"]
DIFFS = {
    "bpe_minus_uni_8k": ("bpe_8k", "uni_8k"),
    "bpe_minus_uni_16k": ("bpe_16k", "uni_16k"),
    "bpe_16k_minus_8k": ("bpe_16k", "bpe_8k"),
    "uni_16k_minus_8k": ("uni_16k", "uni_8k"),
}


def bootstrap(data, logf, clen, B, seed):
    rng = np.random.default_rng(seed)
    n = len(logf)
    labels = NAMES + ["length_only"]
    arr = np.full((B, len(labels), len(STAT_KEYS)), np.nan)
    for b in range(B):
        idx = rng.integers(0, n, size=n)
        lf, cl = logf[idx], clen[idx]
        for i, lab in enumerate(labels):
            p = cl if lab == "length_only" else data[lab][idx]
            blk = stat_block(p, lf, cl)
            for j, k in enumerate(STAT_KEYS):
                arr[b, i, j] = blk[k]
    out = {"B": B, "seed": seed, "n_types": n, "intervals": {}}
    for i, lab in enumerate(labels):
        out["intervals"][lab] = {}
        for j, k in enumerate(STAT_KEYS):
            out["intervals"][lab][k] = _ci(arr[:, i, j])
    for dname, (a, bb) in DIFFS.items():
        ia, ib = labels.index(a), labels.index(bb)
        out["intervals"][dname] = {}
        for j, k in enumerate(STAT_KEYS):
            out["intervals"][dname][k] = _ci(arr[:, ia, j] - arr[:, ib, j])
    out["length_only_bootstrap_mean_minus_point"] = {
        k: (float(np.nanmean(arr[:, labels.index("length_only"), j]))
            if not np.all(np.isnan(arr[:, labels.index("length_only"), j])) else None)
        for j, k in enumerate(STAT_KEYS)
    }
    return out


def _ci(v):
    v = v[~np.isnan(v)]
    if v.size == 0:
        return {"estimate": None, "ci95_lo": None, "ci95_hi": None, "width": None, "n_resamples_valid": 0}
    lo, hi = np.percentile(v, [2.5, 97.5])
    return {"ci95_lo": float(lo), "ci95_hi": float(hi), "width": float(hi - lo),
            "mean": float(v.mean()), "n_resamples_valid": int(v.size)}


def classify_rho_difference(ci):
    """Relative to the +/-0.02 threshold in the hypothesis."""
    if ci["ci95_lo"] is None:
        return "not computable"
    lo, hi = ci["ci95_lo"], ci["ci95_hi"]
    if lo > HYPOTHESIS_THRESHOLD or hi < -HYPOTHESIS_THRESHOLD:
        return "difference exceeds 0.02 (CI excludes the threshold band)"
    if -HYPOTHESIS_THRESHOLD <= lo and hi <= HYPOTHESIS_THRESHOLD:
        return "no difference beyond 0.02 (CI inside the threshold band)"
    return "inconclusive (CI straddles the 0.02 band)"


# ----------------------------------------------------------------------------- self checks
def selftest():
    rng = np.random.default_rng(0)
    checks = {}
    # (a) outcome depends only on length -> partial rho of a length-determined piece count ~ 0
    n = 5000
    clen = rng.integers(1, 15, size=n)
    piece = clen + rng.normal(0, 0.05, size=n)  # piece tracks length almost exactly
    y = 0.8 * clen + rng.normal(0, 1.0, size=n)  # outcome depends only on length
    checks["partial_rho_outcome_depends_only_on_length"] = partial_spearman(piece, y, clen)
    # (b) piece = char_len: partial rho must be degenerate (nan), not a spurious number
    checks["partial_rho_piece_equals_length_is_nan"] = partial_spearman(clen, y, clen)
    # (c) spearman tie handling: many ties (count 1) should still give a valid rho in [-1, 1]
    ties = rng.integers(1, 3, size=n).astype(float)
    checks["spearman_with_heavy_ties"] = spearman(ties, y)
    # (d) a piece that carries an extra signal beyond length should have partial rho clearly > 0
    extra = rng.normal(size=n)
    piece2 = clen + extra
    y2 = 0.5 * clen + 0.8 * extra + rng.normal(0, 0.5, size=n)
    checks["partial_rho_with_extra_signal_expected_positive"] = partial_spearman(piece2, y2, clen)
    ok = (abs(checks["partial_rho_outcome_depends_only_on_length"]) < 0.05
          and math.isnan(checks["partial_rho_piece_equals_length_is_nan"])
          and -1 <= checks["spearman_with_heavy_ties"] <= 1
          and checks["partial_rho_with_extra_signal_expected_positive"] > 0.3)
    checks["all_passed"] = bool(ok)
    RES.mkdir(parents=True, exist_ok=True)
    with open(RES / "selftest.json", "w") as fh:
        json.dump(checks, fh, indent=2)
    print("selftest:", json.dumps(checks, indent=2))
    if not ok:
        raise SystemExit("selftest failed")


# ----------------------------------------------------------------------------- driver
def clean(o):
    if isinstance(o, dict):
        return {k: clean(v) for k, v in o.items()}
    if isinstance(o, (list, tuple)):
        return [clean(v) for v in o]
    if isinstance(o, (np.integer,)):
        return int(o)
    if isinstance(o, (np.floating, float)):
        return None if math.isnan(float(o)) else float(o)
    return o


def run_seed(seed, train_path, word_table_words, counts, cfg, save_artifacts):
    """Train the four tokenizers on one training file and compute point statistics."""
    tok_info, data = {}, {}
    for algo, V in TOKENIZERS:
        name = f"{algo}_{V // 1000}k"
        out_json = ART / f"tok_{algo}_{V}.json" if seed == 0 else SCRATCH / f"tok_{algo}_{V}_seed{seed}.json"
        print(f"[seed {seed}] training {name} ...", flush=True)
        tok, info = train_tokenizer(algo, V, train_path, out_json)
        info["the_single_piece"] = (tok.encode("the", add_special_tokens=False).tokens
                                    if (algo, V) == ("bpe", 16000) else None)
        tok_info[name] = info
        print(f"[seed {seed}] {name}: {info}", flush=True)
        data[name] = piece_counts(tok, word_table_words)
        del tok
        gc.collect()
    cnt = counts
    logf = np.log(cnt.astype(float))
    clen = np.array([len(w) for w in word_table_words], dtype=np.int64)
    for n in NAMES:
        p = data[n]
        assert p.min() >= 1 and (p <= clen).all(), f"piece count out of range for {n}"
    above = cnt > np.median(cnt)
    return {
        "tokenizers": tok_info,
        "data": data,
        "logf": logf,
        "clen": clen,
        "above": above,
    }


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--quick", action="store_true")
    ap.add_argument("--boot", type=int, default=2000)
    ap.add_argument("--no-repeats", action="store_true")
    args = ap.parse_args()
    quick = args.quick
    n_words = 200_000 if quick else 20_000_000
    n_valid = 20_000 if quick else None
    B = 200 if quick else args.boot
    SCRATCH.mkdir(parents=True, exist_ok=True)
    ART.mkdir(parents=True, exist_ok=True)
    RES.mkdir(parents=True, exist_ok=True)

    selftest()

    from datasets import load_dataset

    t0 = time.time()
    ds = load_dataset(DATASET, CONFIG, revision=REVISION)
    print(f"dataset loaded in {time.time() - t0:.0f}s", flush=True)
    train_texts = ds["train"]["text"]
    valid_texts = ds["validation"]["text"]

    windows = {0: (0, n_words), 1: (n_words, 2 * n_words), 2: (2 * n_words, 3 * n_words)}
    if args.no_repeats or quick:
        windows = {0: windows[0]}
    train_paths, written, stream_len = build_train_subsets(train_texts, windows)
    print(f"train words written per seed: {written}; train stream words: {stream_len}", flush=True)
    counter, valid_total, n_valid_used = write_valid(valid_texts, n_valid)
    del ds, train_texts, valid_texts
    gc.collect()

    # word types: alphabetic lowercase, length 1..30
    types = sorted(w for w in counter if 1 <= len(w) <= 30)
    kept_count_sum = sum(counter[w] for w in types)
    cnt = np.array([counter[w] for w in types], dtype=np.int64)
    print(f"validation tokens (normalized, full split) = {valid_total}; used = {n_valid_used}; "
          f"types kept = {len(types)}; kept token mass = {kept_count_sum}", flush=True)

    primary = run_seed(0, train_paths[0], types, cnt, {}, True)
    data, logf, clen, above = primary["data"], primary["logf"], primary["clen"], primary["above"]

    # word table (primary seed; this CSV is the handoff for later merging)
    table = pd.DataFrame({
        "word": types,
        "count": cnt,
        "log_freq": logf,
        "char_len": clen,
        **{PIECE_COL[n]: data[n] for n in NAMES},
        "freq_median_bin": np.where(above, "above", "below_or_equal"),
    })
    assert not table.isna().any().any(), "NaN in word table"
    table.to_csv(RES / "word_table.csv", index=False)
    print(f"word table: {len(table)} rows", flush=True)

    point = point_estimates(data, logf, clen)
    bins = {n: bin_slopes(data[n], logf, clen) for n in NAMES}
    bins["length_only"] = bin_slopes(clen, logf, clen)
    strata = median_strata(data, logf, clen, above)
    mask2 = cnt >= 2
    robust2 = point_estimates(data, logf, clen, mask=mask2)
    print("primary point estimates done; starting bootstrap", flush=True)

    boot = bootstrap(data, logf, clen, B, seed=0)
    diff_verdict = {
        "rho_bpe_minus_uni_8k": classify_rho_difference(boot["intervals"]["bpe_minus_uni_8k"]["rho"]),
        "rho_bpe_minus_uni_16k": classify_rho_difference(boot["intervals"]["bpe_minus_uni_16k"]["rho"]),
    }

    repeats = {}
    if not (quick or args.no_repeats):
        for seed in (1, 2):
            pr = run_seed(seed, train_paths.get(seed) or _path_for(seed, windows), types, cnt, {}, False)
            repeats[f"seed{seed}"] = {
                "tokenizers": pr["tokenizers"],
                "point": point_estimates(pr["data"], pr["logf"], pr["clen"]),
            }
            del pr
            gc.collect()

    out = {
        "artifact": "Tokenizer pieces vs word frequency",
        "dataset": {"name": DATASET, "config": CONFIG, "revision": REVISION,
                    "train_window_words_per_seed": written,
                    "train_stream_words_scanned": stream_len,
                    "validation_tokens_full_split": valid_total,
                    "validation_tokens_used_for_counts": n_valid_used},
        "word_types": {"n_types_len1_30": len(types), "n_types_count_ge2": int(mask2.sum()),
                       "n_types_count_eq1": int((cnt == 1).sum()),
                       "kept_token_mass": int(kept_count_sum),
                       "median_count": float(np.median(cnt))},
        "seed": 0,
        "tokenizers": primary["tokenizers"],
        "primary_point": point,
        "primary_bin_slopes": bins,
        "primary_median_strata_rho": strata,
        "primary_bootstrap": boot,
        "primary_rho_difference_vs_0.02_threshold": diff_verdict,
        "robustness_count_ge2": {"n_types": int(mask2.sum()), **robust2},
        "repeats": repeats,
        "settings": {"quick": quick, "bootstrap_B": B, "bootstrap_seed": 0,
                     "bin_min_types": BIN_MIN_TYPES, "rho_threshold": HYPOTHESIS_THRESHOLD},
        "runtime_seconds": round(time.time() - t0, 1),
    }
    write_schema_outputs(clean(out), table)
    print("wrote full, mini and preview output JSON", flush=True)


# ----------------------------------------------------------------------------- output schema
def build_examples(table):
    """One example per word type (exp_gen_sol_out layout). input = the word, output = its held-out count.
    predict_* = piece count per tokenizer (and the length-only baseline); metadata_* = per-word fields."""
    examples = []
    for r in table.itertuples(index=False):
        examples.append({
            "input": str(r.word),
            "output": str(int(r.count)),
            "predict_bpe_8k": str(int(r.piece_bpe_8k)),
            "predict_uni_8k": str(int(r.piece_uni_8k)),
            "predict_bpe_16k": str(int(r.piece_bpe_16k)),
            "predict_uni_16k": str(int(r.piece_uni_16k)),
            "predict_length_only": str(int(r.char_len)),
            "metadata_log_freq": float(r.log_freq),
            "metadata_char_len": int(r.char_len),
            "metadata_freq_median_bin": str(r.freq_median_bin),
        })
    return examples


def _truncate(o, n=200):
    if isinstance(o, dict):
        return {k: _truncate(v, n) for k, v in o.items()}
    if isinstance(o, list):
        return [_truncate(v, n) for v in o]
    if isinstance(o, str) and len(o) > n:
        return o[:n] + "..."
    return o


def write_schema_outputs(stats_out, table):
    """full: every word type as an example; mini: first 3 examples; preview: mini with strings truncated."""
    examples = build_examples(table)
    metadata = {
        "description": ("WikiText-103 raw validation word types (alphabetic lowercase, length 1-30). "
                        "Each example is one word: input = word, output = held-out count; predict_* = "
                        "piece count per tokenizer or length-only baseline. All statistics are in metadata."),
        "method_name": "tokenizer piece count vs held-out word frequency",
        "statistics": stats_out,
    }
    dataset_name = "WikiText-103 raw validation word types"
    full = {"metadata": metadata, "datasets": [{"dataset": dataset_name, "examples": examples}]}
    mini = {"metadata": metadata, "datasets": [{"dataset": dataset_name, "examples": examples[:3]}]}
    preview = _truncate(mini)
    assert len(full["datasets"][0]["examples"]) == len(table), "full output must hold every word type"
    for name, obj in [("full_method_out.json", full), ("mini_method_out.json", mini),
                      ("preview_method_out.json", preview)]:
        with open(ROOT / name, "w") as fh:
            json.dump(obj, fh, indent=2)
    with open(RES / "method_out.json", "w") as fh:
        json.dump(stats_out, fh, indent=2)


def _path_for(seed, windows):
    return SCRATCH / f"train_subset_seed{seed}.txt"


if __name__ == "__main__":
    main()
