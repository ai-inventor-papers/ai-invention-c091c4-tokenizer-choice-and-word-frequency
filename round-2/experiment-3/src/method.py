#!/usr/bin/env python
"""Tokenizer gap under piece-count control: BPE vs unigram tokenization and a character
Kneser-Ney model's fit to English word frequencies (WikiText-103 raw).

Stages
  build  : per (LM draw, vocabulary size): train BPE and Unigram, segment types, fit interpolated
           Kneser-Ney (orders 3 and 5) on the LM stream, select the discount on validation
           cross-entropy, score every tail type. Writes results/derived/*.npz.
  stats  : statistics, paired bootstrap (2000 resamples over word types), label-permutation placebo,
           descriptive checks, verdict. Writes results/method_out.json and related files.

Specification: preregistration.md (its SHA-256 is checked against results/preregistration_sha256.txt
before anything is computed).
"""
import argparse, gc, hashlib, json, math, re, sys, time
from collections import Counter
from multiprocessing import Pool
from pathlib import Path

import numpy as np
from scipy.stats import rankdata
from tokenizers import Tokenizer, models, pre_tokenizers, trainers

ROOT = Path(__file__).resolve().parent
DATA = ROOT / "data"
RES = ROOT / "results"
WORD = re.compile(r"[^\W_]+(?:'[^\W_]+)*")
UNK = "[UNK]"
GRID = np.round(np.arange(0.30, 0.9801, 0.02), 2)        # 35 values, preregistered
GRID_EXT = np.round(np.arange(0.02, 0.9801, 0.02), 2)    # extension used once if an edge optimum occurs
DRAWS = [("lm_A", "tail_A"), ("lm_B", "tail_A"), ("lm_A", "tail_B")]   # first is primary
PRIMARY = DRAWS[0]
VOCABS = [8000, 16000]
ORDERS = [3, 5]
DELTA_MIN = 0.02
N_BOOT = 2000
N_PLACEBO = 200
COMMIT = "b08601e04326c79dfdd32d625aee71d232d685c3"

SMOKE_LM = 20      # articles, smoke test only
SMOKE_TAIL = 50    # articles, smoke test only


def log(msg):
    line = f"[{time.strftime('%H:%M:%S')}] {msg}"
    print(line, flush=True)


# ----------------------------------------------------------------------------- text and words
def read_text(name, smoke_articles=None):
    txt = (DATA / f"{name}.txt").read_text(encoding="utf-8")
    if smoke_articles is not None:
        arts, cur = [], []
        for ln in txt.split("\n"):
            if re.match(r"^ = [^=].* = $", ln) and cur:
                arts.append(cur); cur = []
                if len(arts) >= smoke_articles + 1:
                    break
            cur.append(ln)
        if cur and len(arts) < smoke_articles + 1:
            arts.append(cur)
        txt = "\n".join("\n".join(a) for a in arts[:smoke_articles]) + "\n"
    return txt


def alphabet_from(texts):
    chars = set()
    for t in texts:
        chars |= set(c for c in set(t) if re.fullmatch(r"[^\W_]|'", c))
    chars |= {"|", " ", "#"}
    return sorted(chars)


def make_lut(alph):
    cps = [ord(c) for c in alph]
    lut = np.full(max(cps) + 1, -1, dtype=np.int64)
    for i, c in enumerate(alph):
        lut[ord(c)] = i
    return lut


def to_ids(s, lut):
    arr = np.frombuffer(s.encode("utf-32-le"), dtype=np.uint32)
    ids = lut[arr]
    assert (ids >= 0).all(), "character outside alphabet"
    return ids


# ----------------------------------------------------------------------------- tokenizers
def train_tokenizer(kind, vocab, lm_path):
    if kind == "bpe":
        tok = Tokenizer(models.BPE(unk_token=UNK))
        tr = trainers.BpeTrainer(vocab_size=vocab, special_tokens=[UNK], show_progress=False)
    else:
        tok = Tokenizer(models.Unigram())
        tr = trainers.UnigramTrainer(vocab_size=vocab, special_tokens=[UNK], unk_token=UNK, show_progress=False)
    tok.pre_tokenizer = pre_tokenizers.Whitespace()
    tok.train([str(lm_path)], tr)
    return tok


# ----------------------------------------------------------------------------- Kneser-Ney (integer n-grams)
def build_uniq(a, V, maxn):
    """Unique n-gram keys (k = 1..maxn) and raw counts of the id stream a (first symbol most significant)."""
    L = len(a)
    uniq, cnt = {}, {}
    for k in range(1, maxn + 1):
        m = L - k + 1
        keys = a[:m].copy()
        for i in range(1, k):
            keys = keys * V + a[i:i + m]
        u, c = np.unique(keys, return_counts=True)
        uniq[k], cnt[k] = u, c.astype(np.float64)
        del keys
        gc.collect()
    return uniq, cnt


def kn_tables(uniq, cnt, V, n):
    """Interpolated KN tables for order n. Lower orders use continuation counts N1+(. g);
    the top order uses raw counts. Each table: sorted keys, values, and prefix-level
    denominators (sum of values) and type counts (number of distinct continuations)."""
    tabs = {}
    for k in range(1, n + 1):
        if k == n:
            keys_k, vals = uniq[n], cnt[n]
        else:
            suffix = uniq[k + 1] % (V ** k)
            keys_k, vals = np.unique(suffix, return_counts=True)
            vals = vals.astype(np.float64)
        pref = keys_k // V
        pu, idx = np.unique(pref, return_index=True)
        denom = np.add.reduceat(vals, idx)
        types = np.diff(np.append(idx, len(keys_k))).astype(np.float64)
        tabs[k] = dict(keys=keys_k, vals=vals, pref=pu, denom=denom, types=types)
    return tabs


def lookup(keys, vals, q):
    pos = np.searchsorted(keys, q)
    pos = np.minimum(pos, len(keys) - 1)
    hit = keys[pos] == q
    return np.where(hit, vals[pos], 0.0)


def window_keys(F, k, V):
    m = len(F) - k + 1
    keys = F[:m].copy()
    for i in range(1, k):
        keys = keys * V + F[i:i + m]
    return keys


def score_strings(strings, n, lut, V):
    """Scored-symbol design: X = ' ' * (n-1) + s + ' '; scored symbols = characters of s (incl. '|')
    plus the terminal space. Returns per-query window keys for each order and group ids."""
    Xs = [" " * (n - 1) + s + " " for s in strings]
    lens = np.array([len(x) for x in Xs], dtype=np.int64)
    X = "".join(Xs)
    F = to_ids(X, lut)
    starts = np.concatenate([[0], np.cumsum(lens)[:-1]])
    counts = np.array([len(s) + 1 for s in strings], dtype=np.int64)
    SP = np.concatenate([np.arange(st + n - 1, st + n - 1 + c) for st, c in zip(starts, counts)])
    grp = np.repeat(np.arange(len(strings)), counts)
    qks = {}
    for k in range(1, n + 1):
        wk = window_keys(F, k, V)
        qks[k] = wk[SP - (k - 1)]
    return qks, grp, counts


def kn_logprob(tabs, qks, V, D, n):
    t1 = tabs[1]
    Z, T = t1["denom"][0], t1["types"][0]
    c1 = lookup(t1["keys"], t1["vals"], qks[1])
    p = np.maximum(c1 - D, 0.0) / Z + D * T / (Z * V)
    for k in range(2, n + 1):
        t = tabs[k]
        c = lookup(t["keys"], t["vals"], qks[k])
        h = qks[k] // V
        den = lookup(t["pref"], t["denom"], h)
        ty = lookup(t["pref"], t["types"], h)
        has = den > 0
        dsafe = np.where(has, den, 1.0)
        p_new = np.maximum(c - D, 0.0) / dsafe + D * ty / dsafe * p
        p = np.where(has, p_new, p)
    return np.log(p)


def strings_scores(tabs, strings, n, lut, V, D):
    qks, grp, counts = score_strings(strings, n, lut, V)
    lp = kn_logprob(tabs, qks, V, D, n)
    S = np.bincount(grp, weights=lp, minlength=len(strings))
    return S, counts


def select_discount(tabs, val_strings, val_w, n, lut, V, grid):
    qks, grp, counts = score_strings(val_strings, n, lut, V)
    res = []
    for D in grid:
        lp = kn_logprob(tabs, qks, V, D, n)
        S = np.bincount(grp, weights=lp, minlength=len(val_strings))
        ce = -(val_w * S).sum() / (val_w * counts).sum()
        res.append(float(ce))
    res = np.array(res)
    best = int(np.argmin(res))
    return float(grid[best]), res


# ----------------------------------------------------------------------------- build stage
def build_pair(lm_name, tail_name, vocab, outdir, orders, do_whole_word, alph, lut, smoke):
    t0 = time.time()
    lm_lim = SMOKE_LM if smoke else None
    tail_lim = SMOKE_TAIL if smoke else None
    lm_text = read_text(lm_name, lm_lim)
    tail_text = read_text(tail_name, tail_lim)
    valid_text = read_text("valid", tail_lim)
    test_text = read_text("test", tail_lim)
    lm_path = DATA / f"{lm_name}.txt"
    if smoke:
        outdir.mkdir(parents=True, exist_ok=True)
        lm_path = outdir / f"{lm_name}_smoke.txt"
        lm_path.write_text(lm_text, encoding="utf-8")
    lm_words = WORD.findall(lm_text)
    lm_cnt = Counter(lm_words)
    tail_cnt = Counter(WORD.findall(tail_text))
    valid_cnt = Counter(WORD.findall(valid_text))
    test_cnt = Counter(WORD.findall(test_text))
    meta = dict(lm=lm_name, tail=tail_name, vocab=vocab, n_lm_tokens=len(lm_words), n_lm_types=len(lm_cnt),
                n_tail_types_raw=len(tail_cnt), n_tail_tokens=sum(tail_cnt.values()),
                n_valid_types_raw=len(valid_cnt))
    cand = set(tail_cnt) | set(valid_cnt)
    all_words = sorted(set(lm_cnt) | cand)

    tok_seg = {}
    tok_obj = {}
    for kind in ["bpe", "uni"]:
        tok = train_tokenizer(kind, vocab, lm_path)
        tok_obj[kind] = tok
        encs = tok.encode_batch(all_words)
        tok_seg[kind] = {w: e.tokens for w, e in zip(all_words, encs)}
        # sanity: removing '|' from the joined segmentation reconstructs the word, if no UNK
        for w in all_words[:: max(1, len(all_words) // 2000)]:
            toks = tok_seg[kind][w]
            if UNK not in toks:
                assert "".join(toks) == w, (kind, w, toks)
        meta[f"{kind}_vocab_size"] = tok.get_vocab_size()
        log(f"  trained {kind} vocab={vocab} on {lm_name}: size {tok.get_vocab_size()}")

    excl = {w for w in cand if any(UNK in tok_seg[k][w] for k in ["bpe", "uni"])}
    tail_types = sorted(w for w in tail_cnt if w not in excl)
    valid_types = sorted(w for w in valid_cnt if w not in excl)
    meta["excluded_tail_types"] = int(sum(1 for w in tail_cnt if w in excl))
    meta["excluded_tail_tokens"] = int(sum(tail_cnt[w] for w in excl if w in tail_cnt))
    meta["excluded_valid_types"] = int(sum(1 for w in valid_cnt if w in excl))
    meta["analysis_tail_types"] = len(tail_types)
    meta["analysis_valid_types"] = len(valid_types)
    log(f"  exclusions tail types {meta['excluded_tail_types']} (tokens {meta['excluded_tail_tokens']}), "
        f"valid {meta['excluded_valid_types']}; analysis tail types {len(tail_types)}")

    # LM streams: per tokenizer, segmented words (UNK piece -> '#') joined by ' '
    maxn = max(orders)
    stream_ids = {}
    for kind in ["bpe", "uni"]:
        seg = {w: "|".join("#" if t == UNK else t for t in tok_seg[kind][w]) for w in lm_cnt}
        s = " ".join(seg[w] for w in lm_words)
        meta[f"{kind}_lm_unk_pieces_in_stream"] = int(s.count("#"))
        stream_ids[kind] = to_ids(s, lut)
        meta[f"{kind}_lm_stream_symbols"] = int(len(s))
        del s, seg
        gc.collect()

    results = {}
    for kind in ["bpe", "uni"]:
        uniq, cnt = build_uniq(stream_ids[kind], V_GLOBAL, maxn)
        for n in orders:
            tabs = kn_tables(uniq, cnt, V_GLOBAL, n)
            val_strings = ["|".join(tok_seg[kind][w]) for w in valid_types]
            val_w = np.array([valid_cnt[w] for w in valid_types], dtype=np.float64)
            D, ce_curve = select_discount(tabs, val_strings, val_w, n, lut, V_GLOBAL, GRID)
            edge = bool(D <= GRID[0] + 0.04 + 1e-9 or D >= GRID[-1] - 0.04 - 1e-9)
            grid_used = "preregistered"
            if edge:
                D2, ce2 = select_discount(tabs, val_strings, val_w, n, lut, V_GLOBAL, GRID_EXT)
                log(f"  {kind} order {n}: optimum D={D:.2f} at grid edge; extended grid gives D={D2:.2f}")
                D, ce_curve, grid_used = D2, ce2, "extended"
                grid_edge_after = bool(D <= GRID_EXT[0] + 0.04 + 1e-9 or D >= GRID_EXT[-1] - 0.04 - 1e-9)
            else:
                grid_edge_after = False
            tail_strings = ["|".join(tok_seg[kind][w]) for w in tail_types]
            S, counts = strings_scores(tabs, tail_strings, n, lut, V_GLOBAL, D)
            piece = np.array([len(tok_seg[kind][w]) for w in tail_types], dtype=np.float64)
            results[(kind, n)] = dict(S=S, P=S / counts, piece=piece, D=D, edge=edge,
                                      grid_used=grid_used, grid_edge_after=grid_edge_after,
                                      ce_min=float(np.min(ce_curve)))
            # validation grid curve for the record
            meta[f"{kind}_order{n}_D"] = D
            meta[f"{kind}_order{n}_grid_edge_initial"] = edge
            meta[f"{kind}_order{n}_grid_used"] = grid_used
            meta[f"{kind}_order{n}_grid_edge_after"] = grid_edge_after
            meta[f"{kind}_order{n}_valid_ce"] = float(np.min(ce_curve))
            meta[f"{kind}_order{n}_valid_ce_curve"] = [float(x) for x in ce_curve]
            log(f"  {kind} order {n}: D={D:.2f} edge={edge} grid={grid_used} valid CE={np.min(ce_curve):.4f} "
                f"({time.time() - t0:.0f}s)")
            del tabs, tail_strings, val_strings
            gc.collect()
        del uniq, cnt
        gc.collect()
    del stream_ids
    gc.collect()

    # whole-word reference (character 5-gram on unsegmented words, LM draw A, primary 16k only)
    whole = None
    if do_whole_word:
        s = " ".join(lm_words)
        ids = to_ids(s, lut)
        del s
        uniq, cnt = build_uniq(ids, V_GLOBAL, 5)
        tabs = kn_tables(uniq, cnt, V_GLOBAL, 5)
        val_strings = list(valid_types)
        val_w = np.array([valid_cnt[w] for w in valid_types], dtype=np.float64)
        D, ce = select_discount(tabs, val_strings, val_w, 5, lut, V_GLOBAL, GRID)
        S, counts = strings_scores(tabs, list(tail_types), 5, lut, V_GLOBAL, D)
        whole = dict(S=S, D=D)
        meta["whole_word_order5_D"] = D
        log(f"  whole-word reference: D={D:.2f}")
        del ids, uniq, cnt, tabs
        gc.collect()

    y = np.log(np.array([tail_cnt[w] for w in tail_types], dtype=np.float64))
    test_y = np.array([np.log(test_cnt[w]) if test_cnt.get(w, 0) > 0 else np.nan for w in tail_types])
    length = np.array([len(w) for w in tail_types], dtype=np.float64)
    tail_count = np.array([tail_cnt[w] for w in tail_types], dtype=np.float64)
    arrays = dict(y=y, test_y=test_y, length=length, tail_count=tail_count, words=np.array(tail_types))
    for (kind, n), r in results.items():
        pref = f"{kind}_o{n}_"
        arrays[pref + "S"] = r["S"]
        arrays[pref + "P"] = r["P"]
        arrays[pref + "piece"] = r["piece"]
        arrays[pref + "D"] = np.array(r["D"])
    if whole is not None:
        arrays["whole_S"] = whole["S"]
    outdir.mkdir(parents=True, exist_ok=True)
    tag = f"{lm_name}__{tail_name}__v{vocab}"
    np.savez(outdir / f"{tag}.npz", **arrays)
    meta["build_seconds"] = round(time.time() - t0, 1)
    (outdir / f"{tag}.meta.json").write_text(json.dumps(meta, indent=1))
    log(f"  saved {tag} ({time.time() - t0:.0f}s)")
    return meta


V_GLOBAL = None


def run_build(smoke, only=None):
    global V_GLOBAL
    outroot = ROOT / "scratch" / "smoke" if smoke else RES / "derived"
    # alphabet: word characters of the full normalized train, validation and test splits
    alph = json.loads((DATA / "alphabet.json").read_text(encoding="utf-8"))
    V_GLOBAL = len(alph)
    lut = make_lut(alph)
    log(f"alphabet size {V_GLOBAL} (includes '|', ' ', '#')")
    (outroot).mkdir(parents=True, exist_ok=True)
    (outroot / "alphabet.json").write_text(json.dumps(alph, ensure_ascii=False))
    vocabs = [1000] if smoke else VOCABS
    orders = [3] if smoke else ORDERS
    draws = [PRIMARY] if smoke else DRAWS
    metas = {}
    for lm_name, tail_name in draws:
        for vocab in vocabs:
            if only and (lm_name, tail_name, vocab) not in only:
                continue
            log(f"build: LM {lm_name}, tail {tail_name}, vocab {vocab}")
            do_ww = (lm_name, tail_name) == PRIMARY and vocab == vocabs[-1] and not smoke
            if smoke:
                do_ww = False
            m = build_pair(lm_name, tail_name, vocab, outroot, orders, do_ww, alph, lut, smoke)
            metas[f"{lm_name}__{tail_name}__v{vocab}"] = m
            gc.collect()
    (outroot / "build_summary.json").write_text(json.dumps(metas, indent=1))
    return outroot




# ----------------------------------------------------------------------------- statistics
QUANTITIES = ["total", "per", "partial_total", "partial_per", "strat_total", "strat_per"]


def pearson(a, b):
    a = a - a.mean()
    b = b - b.mean()
    den = math.sqrt(float((a * a).sum()) * float((b * b).sum()))
    return float((a * b).sum() / den) if den > 0 else float("nan")


def spearman(a, b):
    return pearson(rankdata(a), rankdata(b))


def make_bins(piece, min_types=200):
    """Piece-count strata: consecutive piece-count values pooled until at least min_types types;
    a trailing bin with fewer types is merged into the previous one. Fixed from the full sample."""
    vals, cnts = np.unique(piece, return_counts=True)
    bin_of_val = {}
    b, acc, cur = 0, 0, []
    for v, c in zip(vals, cnts):
        cur.append(v); acc += c
        if acc >= min_types:
            for u in cur:
                bin_of_val[u] = b
            b += 1; acc = 0; cur = []
    if cur:
        if b == 0:
            for u in cur:
                bin_of_val[u] = 0
            b = 1
        else:
            for u in cur:
                bin_of_val[u] = b - 1
    bins = np.array([bin_of_val[v] for v in piece], dtype=np.int64)
    return bins, b


def tok_stats(S, P, piece, L, y, bins, nb):
    """Six statistics for one tokenizer: Spearman, partial Spearman (controls piece count and
    length) and piece-count-stratified Spearman, each for total and per-symbol score."""
    n = len(y)
    rY = rankdata(y)
    rL = rankdata(L)
    rP = rankdata(piece)
    X = np.column_stack([np.ones(n), rP, rL])
    if np.linalg.matrix_rank(X) < 3:
        X = X[:, :2]
    coefY = np.linalg.lstsq(X, rY, rcond=None)[0]
    resY = rY - X @ coefY
    out = {}
    for name, v in [("total", S), ("per", P)]:
        rv = rankdata(v)
        out["rho_" + name] = pearson(rv, rY)
        coef = np.linalg.lstsq(X, rv, rcond=None)[0]
        out["partial_" + name] = pearson(rv - X @ coef, resY)
        num, den = 0.0, 0
        for bi in range(nb):
            m = bins == bi
            nbk = int(m.sum())
            if nbk < 3:
                continue
            r = pearson(rankdata(v[m]), rankdata(y[m]))
            if math.isfinite(r):
                num += nbk * r
                den += nbk
        out["strat_" + name] = num / den if den > 0 else float("nan")
    return out


def load_config(npz_path, order):
    z = np.load(npz_path)
    cfg = dict(y=z["y"], length=z["length"], test_y=z["test_y"], words=z["words"], tail_count=z["tail_count"])
    for kind in ["bpe", "uni"]:
        cfg[kind] = dict(S=z[f"{kind}_o{order}_S"], P=z[f"{kind}_o{order}_P"],
                         piece=z[f"{kind}_o{order}_piece"], D=float(z[f"{kind}_o{order}_D"]))
        bins, nb = make_bins(cfg[kind]["piece"])
        cfg[kind]["bins"], cfg[kind]["nb"] = bins, nb
    if "whole_S" in z.files:
        cfg["whole_S"] = z["whole_S"]
    return cfg


def stats_both(cfg, idx=None, y=None):
    """Statistics for both tokenizers on the full sample, or on resample idx, with optional permuted y."""
    yy = cfg["y"] if y is None else y
    L = cfg["length"]
    if idx is not None:
        yy = yy[idx]; L = L[idx]
    out = {}
    for kind in ["bpe", "uni"]:
        t = cfg[kind]
        if idx is None:
            out[kind] = tok_stats(t["S"], t["P"], t["piece"], L, yy, t["bins"], t["nb"])
        else:
            out[kind] = tok_stats(t["S"][idx], t["P"][idx], t["piece"][idx], L, yy,
                                  t["bins"][idx], t["nb"])
    return out


def d_vector(st):
    return np.array([st["bpe"][q] - st["uni"][q] for q in [
        "rho_total", "rho_per", "partial_total", "partial_per", "strat_total", "strat_per"]])


DNAMES = ["rho_total", "rho_per", "partial_total", "partial_per", "strat_total", "strat_per"]


def bootstrap_job(args):
    npz_path, order, seed, B = args
    cfg = load_config(npz_path, order)
    rng = np.random.default_rng(seed)
    n = len(cfg["y"])
    boots = np.empty((B, len(DNAMES)))
    for b in range(B):
        idx = rng.integers(0, n, n)
        boots[b] = d_vector(stats_both(cfg, idx=idx))
    return boots


def placebo_job(args):
    npz_path, order, seed, K = args
    cfg = load_config(npz_path, order)
    rng = np.random.default_rng(seed)
    d = np.empty((K, len(DNAMES)))
    for k in range(K):
        yp = rng.permutation(cfg["y"])
        d[k] = d_vector(stats_both(cfg, y=yp))
    return d


def pct_ci(x):
    x = x[np.isfinite(x)]
    return [float(np.percentile(x, 2.5)), float(np.percentile(x, 97.5))]


def ci_excludes_zero(ci):
    return ci[0] > 0 or ci[1] < 0


def descriptive(cfg):
    out = {}
    for kind in ["bpe", "uni"]:
        out[f"{kind}_piece_R2_vs_y"] = pearson(cfg[kind]["piece"], cfg["y"]) ** 2
    yy = cfg["y"]
    med = float(np.median(yy))
    lo = yy <= med
    hi = ~lo
    def d_total(mask, ytarget):
        return (spearman(cfg["bpe"]["S"][mask], ytarget[mask]) - spearman(cfg["uni"]["S"][mask], ytarget[mask]))
    out["median_split_d_total_lower_half"] = float(d_total(lo, yy))
    out["median_split_d_total_upper_half"] = float(d_total(hi, yy))
    tm = np.isfinite(cfg["test_y"])
    out["test_split_n_types"] = int(tm.sum())
    out["test_split_d_total"] = float(d_total(tm, np.where(tm, cfg["test_y"], 0.0)))
    out["length_only_rho_minus_length"] = spearman(-cfg["length"], yy)
    out["length_only_rho_length"] = spearman(cfg["length"], yy)
    if "whole_S" in cfg:
        out["whole_word_rho_total"] = spearman(cfg["whole_S"], yy)
    return out


def config_job(args):
    npz_path, draw, vocab, order, seed, B, K = args
    t0 = time.time()
    cfg = load_config(npz_path, order)
    point = stats_both(cfg)
    d_point = d_vector(point)
    boots = bootstrap_job((npz_path, order, seed, B))
    plac = placebo_job((npz_path, order, seed + 7, K))
    desc = descriptive(cfg)
    res = dict(draw=draw, vocab=vocab, order=order,
               D={"bpe": cfg["bpe"]["D"], "uni": cfg["uni"]["D"]},
               piece_mean={k: float(cfg[k]["piece"].mean()) for k in ["bpe", "uni"]},
               n_types=int(len(cfg["y"])),
               stats={k: point[k] for k in point}, d={}, d_ci={}, d_boot_se={}, placebo={}, placebo_ci={},
               placebo_contains_zero={}, desc=desc, seconds=round(time.time() - t0, 1))
    for i, q in enumerate(DNAMES):
        res["d"][q] = float(d_point[i])
        res["d_ci"][q] = pct_ci(boots[:, i])
        res["d_boot_se"][q] = float(np.std(boots[:, i]))
        res["placebo"][q] = float(np.mean(plac[:, i]))
        pc = pct_ci(plac[:, i])
        res["placebo_ci"][q] = pc
        res["placebo_contains_zero"][q] = not ci_excludes_zero(pc)
    return res


def verdict_for(res_by_key, vocab, order):
    prim = res_by_key[f"{PRIMARY[0]}|{PRIMARY[1]}|v{vocab}|o{order}"]
    reps = [res_by_key[f"{a}|{b}|v{vocab}|o{order}"] for a, b in DRAWS[1:]]
    d_tot = prim["d"]["rho_total"]
    sign = np.sign(d_tot)
    ci_tot = prim["d_ci"]["rho_total"]
    total_holds = abs(d_tot) >= DELTA_MIN and ci_excludes_zero(ci_tot)

    def ctl_ok(q):
        return (abs(prim["d"][q]) >= DELTA_MIN and ci_excludes_zero(prim["d_ci"][q])
                and np.sign(prim["d"][q]) == sign)

    controls_ok = ctl_ok("partial_total") and ctl_ok("partial_per")
    rep_ok = any(abs(r["d"]["rho_total"]) >= DELTA_MIN and np.sign(r["d"]["rho_total"]) == sign for r in reps)
    if controls_ok and rep_ok:
        label = "survives control"
    elif controls_ok and not rep_ok:
        label = "survives control on primary draw only (not replicated)"
    elif total_holds:
        label = "piece-count or symbol-count artifact"
    else:
        label = "not supported (total gap does not reach the threshold with a CI excluding zero)"
    return dict(label=label, total_holds=bool(total_holds), controls_ok=bool(controls_ok),
                replication_ok=bool(rep_ok),
                partial_total_d=prim["d"]["partial_total"], partial_total_ci=prim["d_ci"]["partial_total"],
                partial_per_d=prim["d"]["partial_per"], partial_per_ci=prim["d_ci"]["partial_per"],
                per_d=prim["d"]["rho_per"], per_ci=prim["d_ci"]["rho_per"],
                total_d=d_tot, total_ci=ci_tot,
                replication_total_d=[r["d"]["rho_total"] for r in reps])


def check_prereg():
    expected = (RES / "preregistration_sha256.txt").read_text().split()[0]
    actual = hashlib.sha256((ROOT / "preregistration.md").read_bytes()).hexdigest()
    assert expected == actual, "preregistration hash mismatch"
    return actual


def run_stats(derived, smoke, B, K, workers):
    prereg_hash = check_prereg()
    vocabs = [1000] if smoke else VOCABS
    orders = [3] if smoke else ORDERS
    jobs, keys = [], []
    for draw in ([PRIMARY] if smoke else DRAWS):
        for vocab in vocabs:
            tag = f"{draw[0]}__{draw[1]}__v{vocab}"
            for order in orders:
                key = f"{draw[0]}|{draw[1]}|v{vocab}|o{order}"
                seed = 20260 + 1000 * DRAWS.index(draw) + 10 * vocabs.index(vocab) + order
                jobs.append((str(derived / f"{tag}.npz"), draw, vocab, order, seed, B, K))
                keys.append(key)
    log(f"stats: {len(jobs)} configs, bootstrap B={B}, placebo K={K}, workers={workers}")
    with Pool(workers) as pool:
        results = pool.map(config_job, jobs, chunksize=1)
    by_key = {}
    for key, r in zip(keys, results):
        by_key[key] = r
        log(f"  {key}: d_total={r['d']['rho_total']:+.4f} d_partial={r['d']['partial_total']:+.4f} "
            f"d_per={r['d']['rho_per']:+.4f} ({r['seconds']}s)")
    verdicts = {}
    if not smoke:
        for vocab in vocabs:
            for order in orders:
                verdicts[f"v{vocab}_o{order}"] = verdict_for(by_key, vocab, order)
    # reference check: seed-0 order-5 total d vs prior reference values
    ref = {"v8000": -0.0139, "v16000": -0.0281}
    refcheck = {}
    for vocab in vocabs:
        k = f"lm_A|tail_A|v{vocab}|o5"
        if k in by_key and vocab in (8000, 16000):
            val = by_key[k]["d"]["rho_total"]
            refcheck[f"v{vocab}"] = dict(observed_d_total=val, prior_reference=ref[f"v{vocab}"],
                                         difference=val - ref[f"v{vocab}"], abs_difference=abs(val - ref[f"v{vocab}"]))
    placebo = {k: dict(d_placebo_mean=v["placebo"], d_placebo_ci=v["placebo_ci"],
                       contains_zero=v["placebo_contains_zero"]) for k, v in by_key.items()}
    out = dict(prereg_sha256=prereg_hash, commit=COMMIT, smoke=smoke, bootstrap_resamples=B,
               placebo_permutations=K, configs=by_key, verdicts=verdicts, reference_check=refcheck,
               build_summary=json.loads((derived / "build_summary.json").read_text()))
    (RES / ("smoke_method_out.json" if smoke else "method_out.json")).write_text(json.dumps(out, indent=1, default=float))
    if not smoke:
        (RES / "placebo.json").write_text(json.dumps(placebo, indent=1))
        write_word_table(derived, RES / "word_table.csv")
    return out


def write_word_table(derived, path):
    import csv
    cols = {}
    z = None
    for draw in [PRIMARY]:
        for vocab in VOCABS:
            tag = f"{draw[0]}__{draw[1]}__v{vocab}"
            zz = np.load(derived / f"{tag}.npz")
            if z is None:
                z = zz
                words = zz["words"]
                cols["word"] = words
                cols["tail_A_count"] = zz["tail_count"]
                cols["chars"] = zz["length"]
            for order in ORDERS:
                for kind in ["bpe", "uni"]:
                    cols[f"{kind}_v{vocab}_o{order}_pieces"] = zz[f"{kind}_o{order}_piece"]
                    cols[f"{kind}_v{vocab}_o{order}_S"] = zz[f"{kind}_o{order}_S"]
                    cols[f"{kind}_v{vocab}_o{order}_P"] = zz[f"{kind}_o{order}_P"]
    keys = list(cols)
    n = len(cols["word"])
    with open(path, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(keys)
        for i in range(n):
            w.writerow([cols[k][i] for k in keys])


def export_datasets():
    """Write the datasets-grouped JSON (one example per tail word type, primary draw).
    input = word; output = its tail count; predictions = total log-probability under each
    tokenizer at 16k and 8k, order 5; metadata = piece counts and character length, fold = 1."""
    import csv
    with open(RES / "word_table.csv", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    examples = []
    for r in rows:
        examples.append({
            "input": r["word"],
            "output": str(int(float(r["tail_A_count"]))),
            "metadata_fold": 1,
            "metadata_chars": int(float(r["chars"])),
            "metadata_pieces_bpe_16k": int(float(r["bpe_v16000_o5_pieces"])),
            "metadata_pieces_unigram_16k": int(float(r["uni_v16000_o5_pieces"])),
            "predict_bpe_order5_16k_total_logprob": f"{float(r['bpe_v16000_o5_S']):.6f}",
            "predict_unigram_order5_16k_total_logprob": f"{float(r['uni_v16000_o5_S']):.6f}",
            "predict_bpe_order5_8k_total_logprob": f"{float(r['bpe_v8000_o5_S']):.6f}",
            "predict_unigram_order5_8k_total_logprob": f"{float(r['uni_v8000_o5_S']):.6f}",
        })
    def wrap(exs):
        return {"datasets": [{"dataset": "wikitext103_tail_A_word_types", "examples": exs}]}
    full = wrap(examples)
    # mini: a deterministic 1000-example subset (every 127th type); preview: first 20 types
    mini = wrap(examples[:: max(1, len(examples) // 1000)][:1000])
    preview = wrap(examples[:20])
    for name, obj in [("full_method_out.json", full), ("mini_method_out.json", mini),
                      ("preview_method_out.json", preview), ("method_out.json", full)]:
        (ROOT / name).write_text(json.dumps(obj, ensure_ascii=False), encoding="utf-8")
        log(f"wrote {name}: {len(obj['datasets'][0]['examples'])} examples")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--stage", choices=["build", "stats", "all", "export"], default="all")
    ap.add_argument("--smoke", action="store_true")
    ap.add_argument("--boot", type=int, default=N_BOOT)
    ap.add_argument("--placebo", type=int, default=N_PLACEBO)
    ap.add_argument("--workers", type=int, default=2)
    args = ap.parse_args()
    t0 = time.time()
    check_prereg()
    log(f"preregistration hash verified; stage={args.stage} smoke={args.smoke}")
    derived = None
    if args.stage == "export":
        export_datasets()
        log(f"done in {time.time() - t0:.0f}s")
        return
    if args.stage in ("build", "all"):
        derived = run_build(args.smoke)
    if args.stage in ("stats", "all"):
        if derived is None:
            derived = (ROOT / "scratch" / "smoke") if args.smoke else (RES / "derived")
        out = run_stats(derived, args.smoke, args.boot, args.placebo, args.workers)
        log("verdicts: " + json.dumps({k: v["label"] for k, v in out["verdicts"].items()}))
    log(f"done in {time.time() - t0:.0f}s")


if __name__ == "__main__":
    main()
