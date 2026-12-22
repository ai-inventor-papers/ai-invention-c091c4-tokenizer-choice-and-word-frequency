#!/usr/bin/env python3
"""Tokenizer gap experiment.

Does the choice of sub-word tokenizer (BPE or unigram, HuggingFace tokenizers 0.21.1,
Whitespace pre-tokenization) change how well a character-level interpolated Kneser-Ney
model predicts held-out word frequency? Each word type is scored by its per-word
log-probability (total score) and per-symbol log-probability, and the Spearman rank
correlation with log held-out tail count is compared between the two tokenizers.

Stages:
  smoke      small-slice checks (tokenizer, KN sum-to-one, partial correlation, bootstrap)
  draws      build the three disjoint article draws (results/draws.json)
  draw K     run both vocabularies and both tokenizers on draw K (K in 0,1,2)
  pilot      1 MB and 5 MB pilots on draw 0 (results/pilot.json)
  placebo    permuted-count placebo on draw 0 at 16k (results/placebo.json)
  aggregate  summary across draws (results/summary.csv, results/aggregate.json)
"""
import argparse
import csv
import json
import os
import pickle
import random
import re
import resource
import sys
import time
import unicodedata
from collections import Counter

import numpy as np
from numpy.lib.stride_tricks import sliding_window_view
from scipy.stats import rankdata, spearmanr

HERE = os.path.dirname(os.path.abspath(__file__))
RES = os.path.join(HERE, "results")
SCR = os.path.join(HERE, "scratch")
RUN_LOG = os.path.join(HERE, "run_log.txt")

DATASET = "Salesforce/wikitext"
CONFIG = "wikitext-103-raw-v1"
REVISION = "b08601e04326c79dfdd32d625aee71d232d685c3"
WORD_RE = re.compile(r"[^\W_]+(?:'[^\W_]+)*")
TITLE_RE = re.compile(r"^ = [^=].* = \s*$")
UNK_PIECE = "<unk>"
UNK_CHAR = ""
LM_CHARS = 20_000_000
TAIL_WORDS = 5_000_000
N_DRAWS = 3
VOCABS = (8000, 16000)
TOKS = ("bpe", "unigram")
PRIMARY_GRID = (0.5, 0.6, 0.7, 0.8, 0.9)
WIDE_GRID = tuple(float(round(x, 2)) for x in list(np.arange(0.10, 0.951, 0.05)) + [0.99])
# Planned value is 2000. BOOT_B can be lowered with the environment variable BOOT_B when the
# shared guest is overloaded; the count used is recorded in every results file.
BOOT_B = int(os.environ.get("BOOT_B", "2000"))
BOOT_SEED = 20260101
MEM_LIMIT_MB = 4096
REPRO_REF = {8000: -0.0139, 16000: -0.0281}
REPRO_TOL = 0.005
PILOT_SIZES = (1_000_000, 5_000_000)
BOOT_NAMES = ("o3_total", "o3_persym", "o5_total", "o5_persym")


# ----------------------------------------------------------------------------- utilities

def log(msg):
    line = f"{time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())} {msg}"
    print(line, flush=True)
    with open(RUN_LOG, "a") as f:
        f.write(line + "\n")


def peak_mb():
    # ru_maxrss is in kilobytes on Linux
    return resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 1024.0


def guard(tag):
    p = peak_mb()
    log(f"memory {tag}: peak_rss_mb={p:.0f}")
    if p > MEM_LIMIT_MB:
        log("STOP: peak memory above 4 GB guard")
        sys.exit(3)
    return p


def fast_rank(x):
    """Average-tie ranks (same as scipy.stats.rankdata default), via argsort."""
    o = np.argsort(x, kind="quicksort")
    xs = x[o]
    n = x.shape[0]
    flag = np.empty(n, dtype=bool)
    flag[0] = True
    np.not_equal(xs[1:], xs[:-1], out=flag[1:])
    starts = np.flatnonzero(flag)
    ends = np.empty_like(starts)
    ends[:-1] = starts[1:]
    ends[-1] = n
    avg = (starts + ends + 1) / 2.0
    grp = np.cumsum(flag) - 1
    r = np.empty(n)
    r[o] = avg[grp]
    return r


def pearson(a, b):
    a = a - a.mean()
    b = b - b.mean()
    den = np.sqrt((a @ a) * (b @ b))
    return float((a @ b) / den) if den > 0 else float("nan")


# ----------------------------------------------------------------------------- data

def load_articles():
    # No pickle cache is written: the article texts (about 500 MB) exceed the per-file size
    # limit of the published repository. The Hugging Face dataset cache is reused instead.
    from datasets import load_dataset
    os.makedirs(SCR, exist_ok=True)
    ds = load_dataset(DATASET, CONFIG, revision=REVISION)
    articles, cur = [], []
    for raw in ds["train"]["text"]:
        t = unicodedata.normalize("NFKC", raw)
        if TITLE_RE.match(t.rstrip("\n")):
            if cur:
                articles.append("\n".join(cur))
            cur = [t.strip()]
        else:
            s = t.strip()
            if s:
                cur.append(s)
    if cur:
        articles.append("\n".join(cur))
    val_lines = []
    for raw in ds["validation"]["text"]:
        s = unicodedata.normalize("NFKC", raw).strip()
        if s:
            val_lines.append(s)
    data = {
        "articles": articles,
        "val_text": "\n".join(val_lines),
        "n_train_rows": len(ds["train"]),
        "n_val_rows": len(ds["validation"]),
    }
    log(f"articles: {len(articles)} train articles, validation chars={len(data['val_text'])}")
    return data


def make_draws(articles):
    used = set()
    draws = []
    for k in range(N_DRAWS):
        pool = [i for i in range(len(articles)) if i not in used]
        random.Random(k).shuffle(pool)
        pos, s_ids, chars = 0, [], 0
        while chars < LM_CHARS:
            a = pool[pos]
            pos += 1
            s_ids.append(a)
            chars += len(articles[a]) + 1
        t_ids, tw = [], 0
        while tw < TAIL_WORDS:
            a = pool[pos]
            pos += 1
            t_ids.append(a)
            tw += len(WORD_RE.findall(articles[a]))
        assert chars >= LM_CHARS and tw >= TAIL_WORDS, "size floor not met"
        draws.append({"draw": k, "seed": k, "stream_ids": s_ids, "tail_ids": t_ids,
                      "stream_chars": chars, "tail_word_tokens": tw,
                      "stream_articles": len(s_ids), "tail_articles": len(t_ids)})
        used |= set(s_ids) | set(t_ids)
    all_sets = []
    for d in draws:
        all_sets += [set(d["stream_ids"]), set(d["tail_ids"])]
    total = sum(len(s) for s in all_sets)
    assert len(set().union(*all_sets)) == total, "article sets are not pairwise disjoint"
    log("draws: disjointness assertion passed; sizes " +
        ", ".join(f"draw{d['draw']} stream_chars={d['stream_chars']} tail_word_tokens={d['tail_word_tokens']}"
                  for d in draws))
    return draws


def save_draws(draws):
    os.makedirs(RES, exist_ok=True)
    with open(os.path.join(RES, "draws.json"), "w") as f:
        json.dump(draws, f)


def load_draws():
    with open(os.path.join(RES, "draws.json")) as f:
        return json.load(f)


# ----------------------------------------------------------------------------- tokenizers

def train_tokenizer(kind, vocab, texts):
    from tokenizers import Tokenizer, models, pre_tokenizers, trainers
    if kind == "bpe":
        tok = Tokenizer(models.BPE(unk_token=UNK_PIECE))
        trainer = trainers.BpeTrainer(vocab_size=vocab, special_tokens=[UNK_PIECE])
    else:
        tok = Tokenizer(models.Unigram())
        trainer = trainers.UnigramTrainer(vocab_size=vocab, special_tokens=[UNK_PIECE],
                                          unk_token=UNK_PIECE)
    tok.pre_tokenizer = pre_tokenizers.Whitespace()
    tok.train_from_iterator(texts, trainer=trainer)
    return tok


def encode_words(tok, words):
    out = []
    for i in range(0, len(words), 50_000):
        out.extend(e.tokens for e in tok.encode_batch(words[i:i + 50_000]))
    for w, p in zip(words, out):
        assert len(p) >= 1, w
        if UNK_PIECE not in p:
            assert "".join(p) == w, (w, p)  # pieces must concatenate back to the word
    return out


def piece_string(pieces):
    return "|".join(UNK_CHAR if p == UNK_PIECE else p for p in pieces)


# ----------------------------------------------------------------------------- character KN

def build_alphabet(strings):
    chars = sorted(set("".join(strings)))
    cid = {c: i + 1 for i, c in enumerate(chars)}
    unk = len(chars) + 1
    eos = len(chars) + 2
    S = eos            # predicted symbols are ids 1..S (chars, UNK, EOS)
    B = S + 1          # key base; ids are < B
    return cid, unk, eos, S, B


def to_seqs(strings, cid, unk, eos):
    out = []
    for s in strings:
        ids = [cid.get(c, unk) for c in s]
        ids.append(eos)
        out.append(np.array(ids, dtype=np.int64))
    return out


def events(seqs):
    """Predicted events: for each symbol (incl. end symbol) its 5-symbol window, BOS padded."""
    Ws, counts = [], np.empty(len(seqs), dtype=np.int64)
    for i, s in enumerate(seqs):
        arr = np.concatenate((np.zeros(4, dtype=np.int64), s))
        w = sliding_window_view(arr, 5)
        Ws.append(w)
        counts[i] = w.shape[0]
    W = np.concatenate(Ws)
    tix = np.repeat(np.arange(len(seqs)), counts)
    return W, tix, counts


def keys(W, m, B):
    k = np.zeros(W.shape[0], dtype=np.int64)
    for col in range(5 - m, 5):
        k = k * B + W[:, col]
    return k


def tables_for(W, w_e, N, B):
    """Interpolated KN count tables for orders 1..N. Top order uses raw weighted counts,
    lower orders use continuation counts (distinct left extensions)."""
    T = {}
    for m in range(1, N + 1):
        if m == N:
            g = keys(W, m, B)
            uk, inv = np.unique(g, return_inverse=True)
            cnt = np.bincount(inv, weights=w_e).astype(np.float64)
        else:
            u1 = np.unique(keys(W, m + 1, B))
            suf = u1 % (B ** m)
            uk, cnt = np.unique(suf, return_counts=True)
            cnt = cnt.astype(np.float64)
        pref = uk // B
        ukc, inv2 = np.unique(pref, return_inverse=True)
        tot = np.bincount(inv2, weights=cnt).astype(np.float64)
        nf = np.bincount(inv2).astype(np.float64)
        T[m] = (uk, cnt, ukc, tot, nf)
    return T


def lookup(arr, vals, q):
    i = np.searchsorted(arr, q)
    i = np.minimum(i, arr.size - 1)
    ok = arr[i] == q
    return np.where(ok, vals[i], 0.0)


def logprob(T, N, D, W, S, B):
    P = np.full(W.shape[0], 1.0 / S)
    for m in range(1, N + 1):
        uk, cnt, ukc, tot, nf = T[m]
        g = keys(W, m, B)
        h = g // B
        c = lookup(uk, cnt, g)
        t = lookup(ukc, tot, h)
        f = lookup(ukc, nf, h)
        v = t > 0
        Pn = P.copy()
        Pn[v] = np.maximum(c[v] - D, 0.0) / t[v] + D * f[v] / t[v] * P[v]
        P = Pn
    return np.log(P)


def sum_check(T, N, D, S, B, W, rng):
    worst = 0.0
    for j in range(20):
        if j < 15:
            ctx = W[rng.integers(W.shape[0]), :4]
        else:
            ctx = rng.integers(0, S + 1, size=4)
        blk = np.empty((S, 5), dtype=np.int64)
        blk[:, :4] = ctx
        blk[:, 4] = np.arange(1, S + 1)
        p = np.exp(logprob(T, N, D, blk, S, B))
        worst = max(worst, abs(float(p.sum()) - 1.0))
    assert worst < 1e-6, f"KN probabilities do not sum to 1 (order {N}, D={D}): {worst}"
    return worst


# ----------------------------------------------------------------------------- one fit

def fit_tokenizer(kind, vocab, lm_texts, lm_counter, tail_types, tail_cnt, val_counter, tag):
    t0 = time.time()
    tok = train_tokenizer(kind, vocab, lm_texts)
    lm_types = sorted(lm_counter)
    lm_freq = np.array([lm_counter[w] for w in lm_types], dtype=np.float64)
    val_types = sorted(val_counter)
    val_cnt = np.array([val_counter[w] for w in val_types], dtype=np.float64)

    p_lm = encode_words(tok, lm_types)
    p_tail = encode_words(tok, tail_types)
    p_val = encode_words(tok, val_types)

    s_lm = [piece_string(p) for p in p_lm]
    s_tail = [piece_string(p) for p in p_tail]
    s_val = [piece_string(p) for p in p_val]
    pieces = np.array([len(p) for p in p_tail], dtype=np.int64)
    for p, s in zip(p_tail, s_tail):
        assert s.count("|") == len(p) - 1, "pipe count must equal piece count minus one"

    cid, unk, eos, S, B = build_alphabet(s_lm)
    W_lm, tix_lm, _ = events(to_seqs(s_lm, cid, unk, eos))
    w_lm = lm_freq[tix_lm]
    W_tail, tix_tail, nsym = events(to_seqs(s_tail, cid, unk, eos))
    W_val, tix_val, _ = events(to_seqs(s_val, cid, unk, eos))
    w_val = val_cnt[tix_val]

    strlen = np.array([len(s) for s in s_tail], dtype=np.int64)
    assert np.array_equal(nsym, strlen + 1), "scored symbols must equal string length plus one"

    n_tail = len(tail_types)
    rng = np.random.default_rng(BOOT_SEED)
    out = {
        "vocab_size": int(tok.get_vocab_size()), "alphabet_chars": len(cid), "S": S,
        "lm_types": len(lm_types), "lm_word_tokens": int(lm_freq.sum()),
        "unk_piece_tail_types": int(sum(UNK_PIECE in p for p in p_tail)),
        "pieces": pieces, "strlen": strlen, "nsym": nsym.astype(np.float64),
        "tot": {}, "tot_wide5": None, "fit": {},
    }
    for N in (1, 3, 5):
        T = tables_for(W_lm, w_lm, N, B)
        ce_primary = {}
        for D in PRIMARY_GRID:
            lpv = logprob(T, N, D, W_val, S, B)
            ce_primary[D] = float(-(w_val * lpv).sum() / w_val.sum())
        D_sel = min(PRIMARY_GRID, key=lambda d: ce_primary[d])
        sc = sum_check(T, N, D_sel, S, B, W_lm, rng)
        lp_tail = logprob(T, N, D_sel, W_tail, S, B)
        out["tot"][N] = np.bincount(tix_tail, weights=lp_tail, minlength=n_tail).astype(np.float64)
        rec = {"D": D_sel, "boundary": D_sel in (PRIMARY_GRID[0], PRIMARY_GRID[-1]),
               "ce_primary": ce_primary, "sum_check_max_abs_err": sc}
        if N == 5:
            ce_wide = {}
            for D in WIDE_GRID:
                lpv = logprob(T, N, D, W_val, S, B)
                ce_wide[D] = float(-(w_val * lpv).sum() / w_val.sum())
            D_w = min(WIDE_GRID, key=lambda d: ce_wide[d])
            lp_w = logprob(T, N, D_w, W_tail, S, B)
            out["tot_wide5"] = np.bincount(tix_tail, weights=lp_w, minlength=n_tail).astype(np.float64)
            rec["wide"] = {"D": D_w, "differs_from_primary": D_w != D_sel, "ce": ce_wide}
        out["fit"][N] = rec
        del T
    out["seconds"] = time.time() - t0
    log(f"{tag} {kind} V={vocab}: vocab={out['vocab_size']} alphabet={len(cid)} "
        f"lm_types={len(lm_types)} D5={out['fit'][5]['D']} D3={out['fit'][3]['D']} "
        f"unk_tail={out['unk_piece_tail_types']} {out['seconds']:.0f}s")
    return out


# ----------------------------------------------------------------------------- metrics

def rhos_on(ylog, lenw, pcs, scores, names, idx=None):
    """Spearman rho (raw) and partial rho (controlling piece count and word length)
    for each score name and tokenizer, on the rows selected by idx (or all rows)."""
    if idx is None:
        def take(a):
            return a
    else:
        def take(a):
            return a[idx]
    y = fast_rank(take(ylog))
    rl = fast_rank(take(lenw))
    n = y.shape[0]
    out = {}
    for tk in TOKS:
        rp = fast_rank(take(pcs[tk]))
        Z = np.column_stack([np.ones(n), rp, rl])
        Ginv = np.linalg.inv(Z.T @ Z)

        def res(v, Z=Z, Ginv=Ginv):
            return v - Z @ (Ginv @ (Z.T @ v))
        ry = res(y)
        for nm in names:
            rs = fast_rank(take(scores[tk][nm]))
            out[(tk, nm)] = pearson(rs, y)
            out[(tk, nm + "_partial")] = pearson(res(rs), ry)
    return out


class WRank:
    """Average-tie ranks under integer multiplicities m (a bootstrap resample or a subset
    indicator). The full-data argsort is done once; each call is O(n) cumulative sums."""

    def __init__(self, v):
        n = v.shape[0]
        o = np.argsort(v, kind="quicksort")
        vs = v[o]
        flag = np.empty(n, dtype=bool)
        flag[0] = True
        np.not_equal(vs[1:], vs[:-1], out=flag[1:])
        starts = np.flatnonzero(flag)
        ends = np.empty_like(starts)
        ends[:-1] = starts[1:]
        ends[-1] = n
        gid = np.empty(n, dtype=np.int64)
        gid[o] = np.cumsum(flag) - 1
        self.o, self.starts, self.ends, self.gid = o, starts, ends, gid

    def ranks(self, m):
        mo = m[self.o]
        cum = np.cumsum(mo)
        cb = cum[self.starts] - mo[self.starts]
        Mg = cum[self.ends - 1] - cb
        avg = cb + (Mg + 1.0) / 2.0
        return avg[self.gid]


def wpearson(a, b, m):
    n = m.sum()
    da = a - (m @ a) / n
    db = b - (m @ b) / n
    return float((m * da * db).sum() / np.sqrt((m * da * da).sum() * (m * db * db).sum()))


def build_rankers(ylog, lenw, pcs, scores, names):
    R = {"y": WRank(ylog), "len": WRank(lenw), "tok": {}}
    for tk in TOKS:
        R["tok"][tk] = {"piece": WRank(pcs[tk]),
                        "score": {nm: WRank(scores[tk][nm]) for nm in names}}
    return R


def rhos_weighted(R, m, names):
    ry = R["y"].ranks(m)
    rl = R["len"].ranks(m)
    out = {}
    for tk in TOKS:
        rp = R["tok"][tk]["piece"].ranks(m)
        Z = np.column_stack([np.ones_like(ry), rp, rl])
        Ginv = np.linalg.inv((Z * m[:, None]).T @ Z)

        def res(v, Z=Z, Ginv=Ginv, m=m):
            return v - Z @ (Ginv @ (Z.T @ (m * v)))
        ryr = res(ry)
        for nm in names:
            rs = R["tok"][tk]["score"][nm].ranks(m)
            out[(tk, nm)] = wpearson(rs, ry, m)
            out[(tk, nm + "_partial")] = wpearson(res(rs), ryr, m)
    return out


def bootstrap(ylog, lenw, pcs, scores, names, B, seed):
    rng = np.random.default_rng(seed)
    n = ylog.shape[0]
    R = build_rankers(ylog, lenw, pcs, scores, names)
    allnames = [nm for nm in names] + [nm + "_partial" for nm in names]
    ds = {nm: np.empty(B) for nm in allnames}
    for b in range(B):
        idx = rng.integers(0, n, n)
        m = np.bincount(idx, minlength=n).astype(np.float64)
        o = rhos_weighted(R, m, names)
        for nm in allnames:
            ds[nm][b] = o[("bpe", nm)] - o[("unigram", nm)]
        if b and b % 250 == 0:
            log(f"  bootstrap {b}/{B}")
    return ds


def partial_check(score, ylog, lenw, pieces):
    """Direct residual computation with np.linalg.lstsq, for the smoke test."""
    rs = rankdata(score)
    ry = rankdata(ylog)
    rp = rankdata(pieces)
    rl = rankdata(lenw)
    Z = np.column_stack([np.ones(len(rs)), rp, rl])
    bs = np.linalg.lstsq(Z, rs, rcond=None)[0]
    by = np.linalg.lstsq(Z, ry, rcond=None)[0]
    return pearson(rs - Z @ bs, ry - Z @ by)


def summarize_d(point_d, ds):
    lo, hi = np.percentile(ds, [2.5, 97.5])
    return {"d": float(point_d), "ci95": [float(lo), float(hi)],
            "excludes_zero": bool(lo > 0 or hi < 0), "boot_sd": float(np.std(ds, ddof=1))}


def analyze_fits(k, V, fits, tail_types, tail_cnt, wordlen, do_boot=True, names_boot=BOOT_NAMES):
    ylog = np.log(tail_cnt.astype(np.float64))
    lenw = wordlen.astype(np.float64)
    pcs = {tk: fits[tk]["pieces"].astype(np.float64) for tk in TOKS}
    scores = {}
    for tk in TOKS:
        f = fits[tk]
        d = {"o1_total": f["tot"][1], "o3_total": f["tot"][3], "o3_persym": f["tot"][3] / f["nsym"],
             "o5_total": f["tot"][5], "o5_persym": f["tot"][5] / f["nsym"],
             "o5_total_wide": f["tot_wide5"]}
        scores[tk] = d
    names_point = ["o1_total", "o3_total", "o3_persym", "o5_total", "o5_persym", "o5_total_wide"]
    R = build_rankers(ylog, lenw, pcs, scores, names_point)
    point = rhos_weighted(R, np.ones(ylog.shape[0]), names_point)
    res = {"metrics": {}, "rho": {}, "count_ge2": {}}
    for nm in names_point + [x + "_partial" for x in names_point if x != "o5_total_wide"]:
        res["rho"][nm] = {"bpe": point[("bpe", nm)], "unigram": point[("unigram", nm)]}
    res["metrics"]["o1_total"] = {"d": point[("bpe", "o1_total")] - point[("unigram", "o1_total")]}
    res["metrics"]["o5_total_wide_sensitivity"] = {
        "d": point[("bpe", "o5_total_wide")] - point[("unigram", "o5_total_wide")],
        "D_bpe": fits["bpe"]["fit"][5]["wide"]["D"], "D_unigram": fits["unigram"]["fit"][5]["wide"]["D"]}
    if do_boot:
        ds = bootstrap(ylog, lenw, pcs, scores, names_boot, BOOT_B, BOOT_SEED)
        for nm in names_boot:
            res["metrics"][nm] = summarize_d(point[("bpe", nm)] - point[("unigram", nm)], ds[nm])
            res["metrics"][nm + "_partial"] = summarize_d(
                point[("bpe", nm + "_partial")] - point[("unigram", nm + "_partial")], ds[nm + "_partial"])
    m2 = (tail_cnt >= 2).astype(np.float64)
    p2 = rhos_weighted(R, m2, names_boot)
    for nm in names_boot:
        res["count_ge2"][nm] = p2[("bpe", nm)] - p2[("unigram", nm)]
        res["count_ge2"][nm + "_partial"] = p2[("bpe", nm + "_partial")] - p2[("unigram", nm + "_partial")]
    return res, scores, point


def write_pertype_csv(path, tail_types, tail_cnt, wordlen, fits, scores):
    cols = ["word", "tail_count", "word_length"]
    for tk in TOKS:
        cols += [f"{tk}_pieces", f"{tk}_string_length", f"{tk}_o3_total", f"{tk}_o5_total",
                 f"{tk}_o3_persym", f"{tk}_o5_persym"]
    with open(path, "w", newline="") as f:
        wr = csv.writer(f)
        wr.writerow(cols)
        for i, w in enumerate(tail_types):
            row = [w, int(tail_cnt[i]), int(wordlen[i])]
            for tk in TOKS:
                fx = fits[tk]
                row += [int(fx["pieces"][i]), int(fx["strlen"][i]),
                        f"{scores[tk]['o3_total'][i]:.10g}", f"{scores[tk]['o5_total'][i]:.10g}",
                        f"{scores[tk]['o3_persym'][i]:.10g}", f"{scores[tk]['o5_persym'][i]:.10g}"]
            wr.writerow(row)


# ----------------------------------------------------------------------------- stages

def smoke():
    t0 = time.time()
    data = load_articles()
    draws = make_draws(data["articles"])
    d0 = draws[0]
    texts, chars = [], 0
    for a in d0["stream_ids"]:
        if chars >= 50_000:
            break
        texts.append(data["articles"][a])
        chars += len(data["articles"][a]) + 1
    lm_counter = Counter(WORD_RE.findall("\n".join(texts)))
    tail_counter = Counter(WORD_RE.findall("\n".join(data["articles"][a] for a in d0["tail_ids"])))
    tail_types = sorted(tail_counter)[:200]
    tail_cnt = np.array([tail_counter[w] for w in tail_types], dtype=np.int64)
    val_counter = Counter(WORD_RE.findall(data["val_text"]))
    checks = {}
    fits = {}
    for tk in TOKS:
        fits[tk] = fit_tokenizer(tk, 8000, texts, lm_counter, tail_types, tail_cnt, val_counter, "smoke")
    wordlen = np.array([len(w) for w in tail_types], dtype=np.int64)
    checks["pieces_concatenate_and_pipe_count"] = "passed (asserted in fit_tokenizer)"
    checks["kn_sum_to_one_max_abs_err"] = {tk: {str(N): fits[tk]["fit"][N]["sum_check_max_abs_err"]
                                                  for N in (1, 3, 5)} for tk in TOKS}
    checks["persym_equals_total_over_nsym"] = "asserted by construction via nsym == strlen+1"
    res, scores, point = analyze_fits(0, 8000, fits, tail_types, tail_cnt, wordlen,
                                      do_boot=True, names_boot=("o5_total",))
    # bootstrap run with a smaller B for the smoke test
    ylog = np.log(tail_cnt.astype(np.float64))
    lenw = wordlen.astype(np.float64)
    pcs = {tk: fits[tk]["pieces"].astype(np.float64) for tk in TOKS}
    ds = bootstrap(ylog, lenw, pcs, scores, ("o5_total",), 50, BOOT_SEED)
    checks["bootstrap_50_resamples_len"] = int(ds["o5_total"].shape[0])
    for tk in TOKS:
        direct = partial_check(scores[tk]["o5_total"], ylog, lenw, pcs[tk])
        mine = point[(tk, "o5_total_partial")]
        assert abs(direct - mine) < 1e-9, (tk, direct, mine)
        raw = spearmanr(scores[tk]["o5_total"], ylog).correlation
        assert abs(raw - point[(tk, "o5_total")]) < 1e-9, (tk, raw, point[(tk, "o5_total")])
        mism = np.max(np.abs(scores[tk]["o5_persym"] * fits[tk]["nsym"] - fits[tk]["tot"][5]))
        assert mism < 1e-9
    # weighted-rank bootstrap engine must equal re-ranking the expanded resample exactly
    rng_eq = np.random.default_rng(7)
    names_eq = ("o3_total", "o5_total", "o5_persym")
    R_eq = build_rankers(ylog, lenw, pcs, scores, names_eq)
    max_gap = 0.0
    for _ in range(5):
        idx = rng_eq.integers(0, ylog.shape[0], ylog.shape[0])
        m = np.bincount(idx, minlength=ylog.shape[0]).astype(np.float64)
        w = rhos_weighted(R_eq, m, names_eq)
        ref = rhos_on(ylog, lenw, pcs, scores, names_eq, idx)
        for key in ref:
            max_gap = max(max_gap, abs(w[key] - ref[key]))
    assert max_gap < 1e-9, f"weighted engine differs from expanded resample: {max_gap}"
    checks["weighted_rank_engine_max_gap_vs_expanded"] = max_gap
    checks["partial_rho_matches_direct_residuals"] = "passed"
    checks["spearman_matches_scipy"] = "passed"
    checks["persym_times_nsym_equals_total"] = "passed"
    checks["fit_discount_and_boundary"] = {tk: {str(N): {"D": fits[tk]["fit"][N]["D"],
                                                         "boundary": fits[tk]["fit"][N]["boundary"]}
                                                 for N in (1, 3, 5)} for tk in TOKS}
    checks["lm_chars_used"] = chars
    checks["peak_rss_mb"] = peak_mb()
    checks["seconds"] = time.time() - t0
    os.makedirs(RES, exist_ok=True)
    with open(os.path.join(RES, "smoke.json"), "w") as f:
        json.dump(checks, f, indent=2, default=str)
    log("smoke passed: " + json.dumps({k: checks[k] for k in ("kn_sum_to_one_max_abs_err",)}, default=str))


def run_draw(k):
    data = load_articles()
    draws = load_draws()
    d = draws[k]
    arts = data["articles"]
    texts = [arts[a] for a in d["stream_ids"]]
    lm_counter = Counter(WORD_RE.findall("\n".join(texts)))
    tail_counter = Counter(WORD_RE.findall("\n".join(arts[a] for a in d["tail_ids"])))
    assert sum(tail_counter.values()) >= TAIL_WORDS, "tail below word floor"
    assert sum(lm_counter.values()) > 0
    tail_types = sorted(tail_counter)
    tail_cnt = np.array([tail_counter[w] for w in tail_types], dtype=np.int64)
    wordlen = np.array([len(w) for w in tail_types], dtype=np.int64)
    val_counter = Counter(WORD_RE.findall(data["val_text"]))
    log(f"draw{k}: stream_chars={d['stream_chars']} lm_word_tokens={sum(lm_counter.values())} "
        f"tail_word_tokens={sum(tail_counter.values())} tail_types={len(tail_types)}")
    for V in VOCABS:
        t0 = time.time()
        fits = {tk: fit_tokenizer(tk, V, texts, lm_counter, tail_types, tail_cnt, val_counter, f"draw{k}")
                for tk in TOKS}
        res, scores, point = analyze_fits(k, V, fits, tail_types, tail_cnt, wordlen, do_boot=True)
        stem = f"draw{k}_V{V}"
        write_pertype_csv(os.path.join(RES, stem + "_pertype.csv"), tail_types, tail_cnt, wordlen, fits, scores)
        np.savez(os.path.join(SCR, stem + "_scores.npz"), ylog=np.log(tail_cnt.astype(np.float64)),
                 lenw=wordlen.astype(np.float64),
                 bpe_pieces=fits["bpe"]["pieces"], uni_pieces=fits["unigram"]["pieces"],
                 bpe_o5=scores["bpe"]["o5_total"], uni_o5=scores["unigram"]["o5_total"])
        meta = {"draw": k, "V": V, "stream_chars": d["stream_chars"], "stream_articles": d["stream_articles"],
                "tail_articles": d["tail_articles"], "lm_word_tokens": int(sum(lm_counter.values())),
                "tail_word_tokens": int(sum(tail_counter.values())), "tail_types": len(tail_types),
                "lm_types": len(lm_counter), "validation_word_tokens": int(sum(val_counter.values())),
                "primary_grid": list(PRIMARY_GRID), "wide_grid": list(WIDE_GRID),
                "bootstrap": {"B": BOOT_B, "seed": BOOT_SEED, "interval": "percentile 2.5-97.5"}}
        fit_info = {}
        for tk in TOKS:
            f = fits[tk]
            fit_info[tk] = {"vocab_size": f["vocab_size"], "alphabet_chars": f["alphabet_chars"],
                            "unk_piece_tail_types": f["unk_piece_tail_types"],
                            "discount": {str(N): f["fit"][N]["D"] for N in (1, 3, 5)},
                            "boundary": {str(N): f["fit"][N]["boundary"] for N in (1, 3, 5)},
                            "ce_primary": {str(N): {str(D): v for D, v in f["fit"][N]["ce_primary"].items()}
                                           for N in (1, 3, 5)},
                            "sum_check_max_abs_err": {str(N): f["fit"][N]["sum_check_max_abs_err"]
                                                      for N in (1, 3, 5)},
                            "wide_grid_order5": {"D": f["fit"][5]["wide"]["D"],
                                                 "differs_from_primary": f["fit"][5]["wide"]["differs_from_primary"],
                                                 "ce": {str(D): v for D, v in f["fit"][5]["wide"]["ce"].items()}},
                            "seconds": f["seconds"]}
        out = {"meta": meta, "fits": fit_info, **res}
        if k == 0:
            dd = res["metrics"]["o5_total"]["d"]
            out["reproduction_check"] = {"reference_d": REPRO_REF[V], "observed_d": dd,
                                         "tolerance": REPRO_TOL,
                                         "within_tolerance": bool(abs(dd - REPRO_REF[V]) <= REPRO_TOL)}
        out["peak_rss_mb"] = peak_mb()
        out["seconds"] = time.time() - t0
        with open(os.path.join(RES, stem + ".json"), "w") as f:
            json.dump(out, f, indent=2, default=float)
        m5 = res["metrics"]["o5_total"]
        log(f"draw{k} V={V} d_o5_total={m5['d']:.4f} CI=[{m5['ci95'][0]:.4f},{m5['ci95'][1]:.4f}] "
            f"excl0={m5['excludes_zero']} seconds={out['seconds']:.0f}")
        guard(f"draw{k} V={V}")
        del fits, scores, point
    del texts, lm_counter, tail_counter


def run_pilot():
    data = load_articles()
    draws = load_draws()
    d0 = draws[0]
    arts = data["articles"]
    tail_counter = Counter(WORD_RE.findall("\n".join(arts[a] for a in d0["tail_ids"])))
    tail_types = sorted(tail_counter)
    tail_cnt = np.array([tail_counter[w] for w in tail_types], dtype=np.int64)
    wordlen = np.array([len(w) for w in tail_types], dtype=np.int64)
    val_counter = Counter(WORD_RE.findall(data["val_text"]))
    ordered = sorted(d0["stream_ids"])
    out = {"pilots": []}
    for size in PILOT_SIZES:
        texts, chars = [], 0
        for a in ordered:
            if chars >= size:
                break
            texts.append(arts[a])
            chars += len(arts[a]) + 1
        lm_counter = Counter(WORD_RE.findall("\n".join(texts)))
        for V in VOCABS:
            fits = {tk: fit_tokenizer(tk, V, texts, lm_counter, tail_types, tail_cnt, val_counter,
                                      f"pilot{size}") for tk in TOKS}
            res, _, _ = analyze_fits(0, V, fits, tail_types, tail_cnt, wordlen, do_boot=True,
                                     names_boot=("o3_total", "o5_total"))
            rec = {"size_target_chars": size, "stream_chars_actual": chars, "V": V,
                   "d_o5_total": res["metrics"]["o5_total"]["d"],
                   "ci95_o5_total": res["metrics"]["o5_total"]["ci95"],
                   "d_o3_total": res["metrics"]["o3_total"]["d"],
                   "ci95_o3_total": res["metrics"]["o3_total"]["ci95"],
                   "discount_o5": {tk: fits[tk]["fit"][5]["D"] for tk in TOKS}}
            out["pilots"].append(rec)
            log(f"pilot {size} V={V}: d_o5={rec['d_o5_total']:.4f} CI={rec['ci95_o5_total']}")
            guard(f"pilot {size} V={V}")
    with open(os.path.join(RES, "pilot.json"), "w") as f:
        json.dump(out, f, indent=2, default=float)


def run_placebo():
    z = np.load(os.path.join(SCR, "draw0_V16000_scores.npz"))
    ylog = z["ylog"]
    rng = np.random.default_rng(BOOT_SEED)
    perm = rng.permutation(ylog.shape[0])
    ylog_p = ylog[perm]
    lenw = z["lenw"]
    pcs = {"bpe": z["bpe_pieces"].astype(np.float64), "unigram": z["uni_pieces"].astype(np.float64)}
    scores = {"bpe": {"o5_total": z["bpe_o5"]}, "unigram": {"o5_total": z["uni_o5"]}}
    R = build_rankers(ylog_p, lenw, pcs, scores, ["o5_total"])
    point = rhos_weighted(R, np.ones(ylog_p.shape[0]), ["o5_total"])
    d0 = point[("bpe", "o5_total")] - point[("unigram", "o5_total")]
    ds = bootstrap(ylog_p, lenw, pcs, scores, ["o5_total"], BOOT_B, BOOT_SEED)
    out = {"description": "tail counts permuted across word types with a fixed seed; order-5 total d",
           "d": float(d0), "ci95_bootstrap": summarize_d(d0, ds["o5_total"])}
    with open(os.path.join(RES, "placebo.json"), "w") as f:
        json.dump(out, f, indent=2, default=float)
    log(f"placebo d_o5_total={d0:.5f} CI={out['ci95_bootstrap']['ci95']}")


def aggregate():
    rows = []
    agg = {}
    for V in VOCABS:
        per = []
        for k in range(N_DRAWS):
            p = os.path.join(RES, f"draw{k}_V{V}.json")
            if not os.path.exists(p):
                continue
            with open(p) as f:
                r = json.load(f)
            per.append((k, r))
            for nm in ("o3_total", "o3_persym", "o5_total", "o5_persym"):
                for suffix in ("", "_partial"):
                    m = r["metrics"][nm + suffix]
                    rep = ""
                    if V == 16000 and suffix == "" and nm == "o5_total":
                        rep = bool(m["d"] <= -0.02 and m["excludes_zero"])
                    rows.append([k, V, nm.split("_")[0][1:], nm.split("_")[1] + suffix, f"{m['d']:.6f}",
                                 f"{m['ci95'][0]:.6f}", f"{m['ci95'][1]:.6f}", rep])
        agg[str(V)] = {"completed_draws": [k for k, _ in per], "stats": {}}
        for nm in ("o3_total", "o3_persym", "o5_total", "o5_persym"):
            for suffix in ("", "_partial"):
                ds = [r["metrics"][nm + suffix]["d"] for _, r in per]
                if len(ds) == 0:
                    continue
                entry = {"per_draw_d": ds, "mean_d": float(np.mean(ds)),
                         "sd_d": float(np.std(ds, ddof=1)) if len(ds) > 1 else None,
                         "mean_abs_d": float(np.mean(np.abs(ds))),
                         "threshold_0p02_mean_abs_d_at_or_above": bool(np.mean(np.abs(ds)) >= 0.02)}
                if V == 16000 and suffix == "" and nm == "o5_total":
                    entry["draws_replicating"] = int(sum(
                        1 for _, r in per
                        if r["metrics"]["o5_total"]["d"] <= -0.02 and r["metrics"]["o5_total"]["excludes_zero"]))
                agg[str(V)]["stats"][nm + suffix] = entry
    os.makedirs(RES, exist_ok=True)
    with open(os.path.join(RES, "summary.csv"), "w", newline="") as f:
        wr = csv.writer(f)
        wr.writerow(["draw", "vocabulary", "order", "metric", "d", "ci_low", "ci_high", "replicates"])
        wr.writerows(rows)
    with open(os.path.join(RES, "aggregate.json"), "w") as f:
        json.dump(agg, f, indent=2, default=float)
    log("aggregate written")


def export_datasets():
    """Write method_out.json (= full_method_out.json), mini_method_out.json and
    preview_method_out.json in the datasets-grouped schema. One dataset per draw; one example
    per word type of that draw's tail; predictions are the order-5 total-score of each tokenizer and
    vocabulary (per-symbol scores stay in the per-type CSV tables)."""
    def build(limit):
        datasets = []
        for k in range(N_DRAWS):
            rows = []
            files = {V: os.path.join(RES, f"draw{k}_V{V}_pertype.csv") for V in VOCABS}
            readers = {}
            for V in VOCABS:
                with open(files[V], newline="") as f:
                    readers[V] = list(csv.DictReader(f))
            base = readers[VOCABS[0]]
            for i, r in enumerate(base):
                if limit is not None and i >= limit:
                    break
                ex = {"input": r["word"], "output": r["tail_count"],
                      "metadata_fold": k, "metadata_word_length": int(r["word_length"])}
                for V in VOCABS:
                    rv = readers[V][i]
                    assert rv["word"] == r["word"]
                    for tk in TOKS:
                        ex[f"predict_{tk}_{V}"] = rv[f"{tk}_o5_total"]
                rows.append(ex)
            datasets.append({"dataset": f"wikitext103_word_types_draw{k}", "examples": rows})
        return {"datasets": datasets}
    full = build(None)
    for name in ("full_method_out.json", "method_out.json"):
        with open(os.path.join(HERE, name), "w") as f:
            json.dump(full, f, ensure_ascii=False, separators=(",", ":"))
    with open(os.path.join(HERE, "mini_method_out.json"), "w") as f:
        json.dump(build(100), f, ensure_ascii=False, separators=(",", ":"))
    with open(os.path.join(HERE, "preview_method_out.json"), "w") as f:
        json.dump(build(10), f, ensure_ascii=False, separators=(",", ":"))
    log("export: wrote method_out.json, full_method_out.json, mini_method_out.json, preview_method_out.json")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("stage", choices=["smoke", "draws", "draw", "pilot", "placebo", "aggregate", "export"])
    ap.add_argument("k", nargs="?", type=int, default=0)
    a = ap.parse_args()
    os.makedirs(RES, exist_ok=True)
    os.makedirs(SCR, exist_ok=True)
    if a.stage == "smoke":
        smoke()
    elif a.stage == "draws":
        data = load_articles()
        save_draws(make_draws(data["articles"]))
    elif a.stage == "draw":
        run_draw(a.k)
    elif a.stage == "pilot":
        run_pilot()
    elif a.stage == "placebo":
        run_placebo()
    elif a.stage == "aggregate":
        aggregate()
    elif a.stage == "export":
        export_datasets()


if __name__ == "__main__":
    main()
