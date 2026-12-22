# /// script
# requires-python = "==3.12.*"
# dependencies = [
#   "numpy==2.2.6",
#   "pandas==2.3.3",
#   "scipy==1.16.3",
#   "tokenizers==0.23.1",
#   "huggingface_hub==1.1.4",
#   "pyarrow==25.0.0",
# ]
# ///
#!/usr/bin/env python3
"""BPE vs unigram tokenizer: does the choice change how a character-level
interpolated Kneser-Ney model ranks English word types by frequency?

Discount D per (tokenizer, vocabulary size, n-gram order) is chosen on the
official WikiText-103 validation split only. The frequency tail is never used
for selection. Reported: Spearman rho between a type's character log-probability
and log(tail count), d = rho_BPE - rho_unigram, paired word-type bootstrap intervals.
Usage:  python method.py            (full run)
        python method.py --smoke    (tiny end-to-end check, writes scratch/smoke)
"""
import argparse, gc, glob, json, math, os, random, re, time, unicodedata
from collections import Counter

import numpy as np
import pandas as pd
from scipy.stats import rankdata, spearmanr
from tokenizers import Tokenizer, models, pre_tokenizers, trainers
from huggingface_hub import snapshot_download

REPO = "Salesforce/wikitext"
COMMIT = "b08601e04326c79dfdd32d625aee71d232d685c3"   # pinned dataset revision
WORD = re.compile(r"[^\W_]+(?:'[^\W_]+)*")
ART_RE = re.compile(r"^ = [^=].* = \n?$")
PRIOR_D = {8000: -0.0139, 16000: -0.0281}   # prior run's order-5 d (fixed grid)
TOL = 0.002
GRID_FIX = [0.5, 0.6, 0.7, 0.8, 0.9]
GRID_EXT = [round(x, 2) for x in np.arange(0.30, 0.951, 0.05)] + [0.995]
LN2 = math.log(2.0)
MAXN = 5


def read_split(root, split):
    files = sorted(glob.glob(os.path.join(root, "wikitext-103-raw-v1", f"{split}-*.parquet")))
    return pd.concat([pd.read_parquet(f, columns=["text"]) for f in files])["text"].tolist()


def split_articles(lines):
    arts, cur = [], []
    for ln in lines:
        if ART_RE.match(ln):
            if cur:
                arts.append("".join(cur))
            cur = [ln]
        else:
            cur.append(ln)
    if cur:
        arts.append("".join(cur))
    return [unicodedata.normalize("NFKC", a) for a in arts if a.strip()]


def words_of(arts):
    return [w for a in arts for w in WORD.findall(a)]


def train_tokenizer(kind, V, words):
    tok = Tokenizer(models.BPE(unk_token="<unk>") if kind == "bpe" else models.Unigram())
    tok.pre_tokenizer = pre_tokenizers.Whitespace()
    if kind == "bpe":
        tr = trainers.BpeTrainer(vocab_size=V, special_tokens=["<unk>"], show_progress=False)
    else:
        tr = trainers.UnigramTrainer(vocab_size=V, special_tokens=["<unk>"], unk_token="<unk>",
                                     show_progress=False)
    tok.train_from_iterator(words, trainer=tr)
    return tok


# ---------- packed n-gram tables over a symbol (character) stream ----------
def window_keys(x, m, Vc):
    N = len(x) - m + 1
    key = np.zeros(N, np.int64)
    for j in range(m):
        key = key * Vc + x[j:j + N]
    return key


def make_table(K, C, Vc):
    ctx = K // Vc
    cu, start = np.unique(ctx, return_index=True)
    return dict(K=K, C=C, cu=cu, tot=np.add.reduceat(C, start).astype(np.float64),
                typ=np.diff(np.append(start, len(C))).astype(np.float64))


def build_tables(x, Vc, maxn=MAXN):
    raw = {}
    for m in range(1, maxn + 1):
        raw[m] = np.unique(window_keys(x, m, Vc), return_counts=True)
    tabs = {}
    for m in range(1, maxn + 1):
        K, C = raw[m]
        tabs[("raw", m)] = make_table(K, C.astype(np.float64), Vc)
    for m in range(1, maxn):
        # continuation count of an m-gram = number of distinct left extensions
        # = number of distinct (m+1)-grams whose last m symbols equal it
        K, C = np.unique(raw[m + 1][0] % (Vc ** m), return_counts=True)
        tabs[("cont", m)] = make_table(K, C.astype(np.float64), Vc)
    del raw
    return tabs


def _lookup(t, q, ctx):
    K = t["K"]
    pos = np.minimum(np.searchsorted(K, q), len(K) - 1)
    cnt = np.where(K[pos] == q, t["C"][pos], 0.0)
    cu = t["cu"]
    pc = np.minimum(np.searchsorted(cu, ctx), len(cu) - 1)
    fc = cu[pc] == ctx
    return cnt, np.where(fc, t["tot"][pc], 0.0), np.where(fc, t["typ"][pc], 0.0)


def lookups(tabs, x, Vc, maxn=MAXN):
    """D-independent counts for every position: for each level m, the n-gram count,
    the context total and the number of distinct continuations."""
    N = len(x)
    pad = np.concatenate([np.zeros(maxn, np.int64), x])
    out = {}
    for m in range(1, maxn + 1):
        ctx = np.zeros(N, np.int64)
        for j in range(m - 1):
            ctx = ctx * Vc + pad[maxn - (m - 1) + j: maxn - (m - 1) + j + N]
        q = ctx * Vc + x
        names = ["raw"] + (["cont"] if m < maxn else [])
        for name in names:
            out[(name, m)] = _lookup(tabs[(name, m)], q, ctx)
    return out


def model_prob(lk, avail, n, D, Vc):
    """Interpolated Kneser-Ney probability of every position under an order-n model.
    Positions with fewer than m-1 in-unit history symbols use the level-(i+1) model."""
    P = np.full(len(avail), 1.0 / Vc)
    for m in range(1, n + 1):
        cnt, tot, typ = lk[("raw", m)] if m == n else lk[("cont", m)]
        valid = (avail >= m - 1) & (tot > 0)
        ts = np.where(tot > 0, tot, 1.0)
        newP = np.maximum(cnt - D, 0.0) / ts + D * typ / ts * P
        P = np.where(valid, newP, P)
    return P


def encode_units(unit_strs, lut):
    lens = np.fromiter((len(u) for u in unit_strs), np.int64, len(unit_strs))
    s = "".join(unit_strs)
    cps = np.frombuffer(s.encode("utf-32-le"), dtype=np.uint32).astype(np.int64)
    x = lut[cps]
    starts = np.concatenate([[0], np.cumsum(lens)[:-1]])
    avail = np.arange(len(x), dtype=np.int64) - np.repeat(starts, lens)
    unit_id = np.repeat(np.arange(len(unit_strs)), lens)
    return x, avail, unit_id


def unit_logprob(lk, avail, unit_id, n, D, Vc, nunits):
    P = model_prob(lk, avail, n, D, Vc)
    lnP = np.log(P)
    sc = avail >= 1          # the leading space is the given history; every other symbol is scored
    per_unit = np.bincount(unit_id[sc], weights=lnP[sc], minlength=nunits)
    return per_unit, lnP, sc


def bits_per_symbol(lnP, sc):
    return float(-lnP[sc].sum() / (LN2 * sc.sum()))


def rho(score, lc):
    return float(np.corrcoef(rankdata(score), rankdata(lc))[0, 1])


def boot_d(sB, sU, lc, B, seed):
    rng = np.random.default_rng(seed)
    n = len(lc)
    out = np.empty(B)
    for b in range(B):
        i = rng.integers(0, n, n)
        rl = rankdata(lc[i])
        out[b] = np.corrcoef(rankdata(sB[i]), rl)[0, 1] - np.corrcoef(rankdata(sU[i]), rl)[0, 1]
    lo, hi = np.percentile(out, [2.5, 97.5])
    return float(lo), float(hi)


def validate_datasets(path):
    """Minimal check of the datasets-grouped layout: required keys and string fields."""
    doc = json.load(open(path))
    assert isinstance(doc.get("datasets"), list) and doc["datasets"], "missing datasets"
    for d in doc["datasets"]:
        assert isinstance(d.get("dataset"), str) and isinstance(d.get("examples"), list)
        for e in d["examples"]:
            assert isinstance(e["input"], str) and isinstance(e["output"], str)
            assert all(isinstance(v, (str, int)) for v in e.values())
            assert not ({"split", "context"} & set(e))
    return True


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--smoke", action="store_true")
    args = ap.parse_args()
    smoke = args.smoke
    W = os.path.dirname(os.path.abspath(__file__))
    out_dir = os.path.join(W, "scratch", "smoke") if smoke else os.path.join(W, "results")
    os.makedirs(out_dir, exist_ok=True)
    t0 = time.time()

    def log(msg):
        print(f"[{time.time() - t0:7.1f}s] {msg}", flush=True)

    # ---- STEP 0-1: pinned data, article split ----
    root = snapshot_download(REPO, repo_type="dataset", revision=COMMIT,
                             allow_patterns=["wikitext-103-raw-v1/*"])
    train_arts = split_articles(read_split(root, "train"))
    val_arts = split_articles(read_split(root, "validation"))
    test_arts = split_articles(read_split(root, "test"))
    log(f"articles: train={len(train_arts)} val={len(val_arts)} test={len(test_arts)}")
    rng = random.Random(0)
    order = list(range(len(train_arts)))
    rng.shuffle(order)
    n_lm, n_tail = (50, 50) if smoke else (1164, 1740)
    lm_idx, tail_idx = order[:n_lm], order[n_lm:n_lm + n_tail]
    val_use = val_arts[:1] if smoke else val_arts
    lm_tok = words_of([train_arts[i] for i in lm_idx])
    tail_tok = words_of([train_arts[i] for i in tail_idx])
    val_tok = words_of(val_use)
    test_tok = words_of(test_arts) if not smoke else words_of(test_arts[:1])
    tail_cnt = Counter(tail_tok)
    test_cnt = Counter(test_tok)
    tail_types = sorted(tail_cnt)
    test_types = sorted(test_cnt)
    all_types = set(lm_tok) | set(val_tok) | set(tail_types) | set(test_types)
    with open(os.path.join(out_dir, "split_indices.json"), "w") as f:
        json.dump({"seed": 0, "lm_article_indices": lm_idx, "tail_article_indices": tail_idx,
                   "n_train_articles": len(train_arts)}, f)
    log(f"LM words={len(lm_tok)} tail tokens={len(tail_tok)} tail types={len(tail_types)} "
        f"val words={len(val_tok)} test types={len(test_types)}")

    sizes = [1000] if smoke else [8000, 16000]
    kinds = ["bpe", "unigram"]
    orders = [1, 3] if smoke else [1, 3, 5]
    dev_grid = [0.3, 0.5, 0.995] if smoke else GRID_EXT
    fix_grid = [d for d in GRID_FIX if d in dev_grid]
    B = 50 if smoke else 2000
    B_side = 50 if smoke else 1000

    rec = {"pins": {"dataset": REPO, "revision": COMMIT, "word_regex": WORD.pattern,
                    "normalization": "NFKC, no lowercasing", "lm_seed": 0,
                    "lm_articles": n_lm, "tail_articles": n_tail, "bootstrap_resamples": B,
                    "discount_grid_ext": dev_grid, "discount_grid_fixed": fix_grid,
                    "tokenizers_version": __import__("tokenizers").__version__},
           "tokenizer_stats": {}, "dev": [], "sanity_kn_sum_max_err": {}, "per_tokenizer": {},
           "pairs": {}}
    dev_rows = []
    scores = {}   # (kind, V, n, dtype) -> per-type tail log-prob; ("test", kind, V, n) -> test score

    for V in sizes:
        for kind in kinds:
            tok = train_tokenizer(kind, V, lm_tok)
            ps = {w: "|".join(tok.encode(w).tokens) for w in all_types}
            cache = {w: " " + ps[w] + " " for w in all_types}
            n_unk = sum(1 for w in set(tail_types) if "<unk>" in ps[w])
            lm_str = "".join(cache[w] for w in lm_tok)
            cps = np.frombuffer(lm_str.encode("utf-32-le"), dtype=np.uint32)
            uniq = np.unique(cps)
            lut = np.full(0x110000, len(uniq), np.int64)
            lut[uniq] = np.arange(len(uniq))
            Vc = len(uniq) + 1            # LM character alphabet + one out-of-alphabet symbol
            x_lm = lut[cps.astype(np.int64)]
            n_lm_sym = len(x_lm)
            del lm_str, cps
            log(f"{kind} V={V}: LM symbols={n_lm_sym} alphabet={Vc}; building tables")
            tabs = build_tables(x_lm, Vc)
            # KN sanity: conditional distribution sums to 1 for sample contexts
            srng = np.random.default_rng(1)
            sanity = {}
            for n in orders:
                errs = []
                for _ in range(3):
                    p0 = int(srng.integers(0, len(x_lm) - 5))
                    h = x_lm[p0:p0 + 4]
                    xs = np.concatenate([np.concatenate([h, [c]]) for c in range(Vc)]).astype(np.int64)
                    av = np.tile(np.arange(5, dtype=np.int64), Vc)
                    P = model_prob(lookups(tabs, xs, Vc), av, n, 0.7, Vc)
                    errs.append(abs(P[4::5].sum() - 1.0))
                sanity[n] = float(max(errs))
            rec["sanity_kn_sum_max_err"][f"{kind}_{V}"] = sanity
            del x_lm
            gc.collect()

            # validation (dev) and tail / test units
            val_units = [cache[w] for w in val_tok]
            xv, av_v, uv = encode_units(val_units, lut)
            lk_v = lookups(tabs, xv, Vc)
            nval_sym = int(np.sum(av_v >= 1))
            tail_units = [cache[w] for w in tail_types]
            xt, av_t, ut = encode_units(tail_units, lut)
            lk_t = lookups(tabs, xt, Vc)
            test_units = [cache[w] for w in test_types]
            xs_, av_s, us_ = encode_units(test_units, lut)
            lk_s = lookups(tabs, xs_, Vc)
            rec["tokenizer_stats"][f"{kind}_{V}"] = {
                "alphabet": Vc, "lm_symbols": n_lm_sym, "val_symbols": nval_sym,
                "val_words": len(val_tok), "tail_types": len(tail_types),
                "tail_types_with_unk": n_unk,
                "mean_pieces_per_tail_type": float(np.mean([len(ps[w].split("|")) for w in tail_types]))}
            log(f"{kind} V={V}: dev grid over {len(dev_grid)} discounts")
            for n in orders:
                curve = []
                for D in dev_grid:
                    P = model_prob(lk_v, av_v, n, D, Vc)
                    b = bits_per_symbol(np.log(P), av_v >= 1)
                    curve.append((D, b))
                    dev_rows.append({"tokenizer": kind, "V": V, "order": n, "D": D, "bits_per_symbol": b})
                curve_sorted = sorted(curve, key=lambda t: t[1])
                D_ext, best_b = curve_sorted[0]
                second_b = curve_sorted[1][1]
                fix_curve = [(D, b) for D, b in curve if D in fix_grid]
                D_fix = min(fix_curve, key=lambda t: t[1])[0]
                per_unit_t, lnP_t, sc_t = unit_logprob(lk_t, av_t, ut, n, D_ext, Vc, len(tail_types))
                per_unit_tf, _, _ = unit_logprob(lk_t, av_t, ut, n, D_fix, Vc, len(tail_types))
                per_unit_s, _, _ = unit_logprob(lk_s, av_s, us_, n, D_ext, Vc, len(test_types))
                scores[(kind, V, n, "ext")] = per_unit_t
                scores[(kind, V, n, "fix")] = per_unit_tf
                scores[("test", kind, V, n)] = per_unit_s
                rec["per_tokenizer"][f"{kind}_{V}_n{n}"] = {
                    "D_ext": D_ext, "D_ext_interior": bool(0.30 < D_ext < 0.995),
                    "D_ext_margin_to_second_best_bits": float(second_b - best_b),
                    "D_fix": D_fix, "dev_bits_at_D_ext": best_b}
                log(f"{kind} V={V} n={n}: D*={D_ext} (margin {second_b - best_b:.5f} bits), fixed-grid D={D_fix}")
                del lnP_t, sc_t
            del lk_v, lk_t, lk_s, tabs
            gc.collect()

        # ----- paired comparisons for this vocabulary size -----
        lc_all = np.log(np.array([tail_cnt[w] for w in tail_types], float))
        cnt_arr = np.array([tail_cnt[w] for w in tail_types])
        lc_test = np.log(np.array([test_cnt[w] for w in test_types], float))
        mask2 = cnt_arr >= 2
        for n in orders:
            for dtype in ("ext", "fix"):
                sB = scores[("bpe", V, n, dtype)]
                sU = scores[("unigram", V, n, dtype)]
                key = f"V{V}_n{n}_{dtype}"
                r_all = (rho(sB, lc_all), rho(sU, lc_all))
                lo, hi = boot_d(sB, sU, lc_all, B, seed=0)
                d_all = r_all[0] - r_all[1]
                pair = {"rho_bpe": r_all[0], "rho_unigram": r_all[1], "d": d_all,
                        "ci95": [lo, hi], "ci_excludes_zero": bool(lo > 0 or hi < 0),
                        "n_types": len(lc_all)}
                if dtype == "ext" or n == orders[-1]:
                    m = mask2
                    r2 = (rho(sB[m], lc_all[m]), rho(sU[m], lc_all[m]))
                    lo2, hi2 = boot_d(sB[m], sU[m], lc_all[m], B, seed=0)
                    pair["count_ge2"] = {"rho_bpe": r2[0], "rho_unigram": r2[1], "d": r2[0] - r2[1],
                                         "ci95": [lo2, hi2], "n_types": int(m.sum())}
                rec["pairs"][key] = pair
                log(f"{key}: d={d_all:.4f} CI=[{lo:.4f},{hi:.4f}]")
            # descriptive test split, D* from validation
            sBt = scores[("test", "bpe", V, n)]
            sUt = scores[("test", "unigram", V, n)]
            lot, hit = boot_d(sBt, sUt, lc_test, B_side, seed=0)
            rb, ru = rho(sBt, lc_test), rho(sUt, lc_test)
            rec.setdefault("test_descriptive", {})[f"V{V}_n{n}"] = {
                "rho_bpe": rb, "rho_unigram": ru, "d": rb - ru, "ci95": [lot, hit],
                "n_types": len(lc_test), "D_bpe": rec["per_tokenizer"][f"bpe_{V}_n{n}"]["D_ext"],
                "D_unigram": rec["per_tokenizer"][f"unigram_{V}_n{n}"]["D_ext"]}
        # placebo: permute tail counts across types, order 5 (or the top order run), D*
        nP = orders[-1]
        pr = np.random.default_rng(12345)
        lc_perm = lc_all[pr.permutation(len(lc_all))]
        sB = scores[("bpe", V, nP, "ext")]
        sU = scores[("unigram", V, nP, "ext")]
        dpl = rho(sB, lc_perm) - rho(sU, lc_perm)
        lop, hip = boot_d(sB, sU, lc_perm, B_side, seed=0)
        rec.setdefault("placebo", {})[f"V{V}_n{nP}"] = {"d_permuted": dpl, "ci95": [lop, hip],
                                                        "abs_d_gt_0_005": bool(abs(dpl) > 0.005)}
        log(f"placebo V={V} n={nP}: d={dpl:.5f}")
        del sB, sU
        gc.collect()

    # ----- calibration vs prior fixed-grid values (order 5) -----
    calib = {}
    for V in sizes:
        nC = orders[-1]
        d_fix = rec["pairs"][f"V{V}_n{nC}_fix"]["d"]
        prior = PRIOR_D.get(V)
        diff = None if prior is None else abs(d_fix - prior)
        calib[f"V{V}"] = {"d_fixed_grid_order5": d_fix, "prior_d": prior,
                          "abs_diff": diff,
                          "comparable": None if diff is None else bool(diff <= TOL)}
    rec["calibration"] = calib

    # ----- verdict (pre-registered rules) -----
    Vh = sizes[-1]
    nh = orders[-1]
    h = rec["pairs"][f"V{Vh}_n{nh}_ext"]
    hD = rec["per_tokenizer"][f"bpe_{Vh}_n{nh}"]["D_ext"], rec["per_tokenizer"][f"unigram_{Vh}_n{nh}"]["D_ext"]
    if abs(h["d"]) < 0.02 or not h["ci_excludes_zero"]:
        verdict = "grid-dependent"
    else:
        verdict = "effect-present"
    if 0.995 in hD:
        verdict = "edge-bound; not resolved in this round"
    rec["verdict"] = {"headline": f"V={Vh} order {nh} d under D*", "label": verdict,
                      "d": h["d"], "ci95": h["ci95"], "D_bpe_unigram": list(hD)}
    rec["elapsed_seconds"] = time.time() - t0

    # ----- datasets-grouped output (exp_gen_sol_out layout): one example per word type -----
    pred_keys = [("bpe", 8000), ("unigram", 8000), ("bpe", 16000), ("unigram", 16000)]
    def build_dataset(name, types, cnt, prefix):
        examples = []
        for i, w in enumerate(types):
            ex = {"input": w, "output": str(cnt[w]), "metadata_fold": 1}
            for kind, V in pred_keys:
                s = scores[(kind, V, 5, "ext")] if prefix == "tail" else scores[("test", kind, V, 5)]
                ex[f"predict_{kind}_v{V}_n5_ext"] = f"{s[i]:.6f}"
            examples.append(ex)
        return {"dataset": name, "examples": examples}
    full_ds = [build_dataset("wikitext103_tail_word_types", tail_types, tail_cnt, "tail"),
               build_dataset("wikitext103_test_word_types", test_types, test_cnt, "test")]
    def subset(ds, k):
        return [{"dataset": d["dataset"], "examples": d["examples"][:k]} for d in ds]
    for fname, ds in (("full_method_out.json", full_ds), ("mini_method_out.json", subset(full_ds, 200)),
                      ("preview_method_out.json", subset(full_ds, 20))):
        with open(os.path.join(W, fname), "w") as f:
            json.dump({"datasets": ds}, f, ensure_ascii=False)
        validate_datasets(os.path.join(W, fname))
    rec["n_examples"] = {d["dataset"]: len(d["examples"]) for d in full_ds}

    with open(os.path.join(out_dir, "method_out.json"), "w") as f:
        json.dump(rec, f, indent=2)
    with open(os.path.join(out_dir, "dev_curves.csv"), "w") as f:
        f.write("tokenizer,V,order,D,bits_per_symbol\n")
        for r in dev_rows:
            f.write(f"{r['tokenizer']},{r['V']},{r['order']},{r['D']},{r['bits_per_symbol']:.8f}\n")
    log(f"done: verdict={verdict}")


if __name__ == "__main__":
    main()
