# /// script
# requires-python = ">=3.10"
# dependencies = ["numpy", "scipy", "pyarrow", "huggingface_hub", "tokenizers==0.21.1"]
# ///
#!/usr/bin/env python3
"""Tokenizer choice (BPE vs. unigram LM) and character-level n-gram recovery of word frequency.

Pipeline follows PREREG.md. Every step is in this one file:
  data -> normalization -> tokenizers -> segmented character streams ->
  interpolated Kneser-Ney (orders 1/3/5) -> scoring of held-out word types ->
  Spearman metrics, paired bootstrap, length partials, mechanism, replicates, references.

Run:  uv run method.py                      (full run, ~20 MB LM stream)
      uv run method.py --lm-chars 1000000   (scaling test)
"""
import argparse
import gc
import json
import math
import os
import pickle
import re
import resource
import time
import unicodedata
from array import array
from collections import Counter

import numpy as np
import pyarrow.parquet as pq
from scipy.stats import rankdata, spearmanr
from tokenizers import Tokenizer, models, pre_tokenizers, trainers

HERE = os.path.dirname(os.path.abspath(__file__))
SCRATCH = os.path.join(HERE, "scratch")
DATA_DIR = os.path.join(SCRATCH, "data")
CACHE_DIR = os.path.join(SCRATCH, "cache")
RESULTS = os.path.join(HERE, "results")

REPO = "Salesforce/wikitext"
REV = "b08601e04326c79dfdd32d625aee71d232d685c3"  # pinned dataset commit (raw config)
SRC_FILES = {
    "train-00000-of-00002.parquet": "wikitext-103-raw-v1/train-00000-of-00002.parquet",
    "train-00001-of-00002.parquet": "wikitext-103-raw-v1/train-00001-of-00002.parquet",
    "validation-00000-of-00001.parquet": "wikitext-103-raw-v1/validation-00000-of-00001.parquet",
    "test-00000-of-00001.parquet": "wikitext-103-raw-v1/test-00000-of-00001.parquet",
}
TRAIN_FILES = ["train-00000-of-00002.parquet", "train-00001-of-00002.parquet"]

WORD_RE = re.compile(r"[A-Za-z0-9']+")
HEADER_RE = re.compile(r"^ = [^=].* = \n$")
PIECE_SEP = "|"
WORD_SEP = " "
UNK_SYM = "\x01"
D_GRID = [0.5, 0.6, 0.7, 0.8, 0.9]
THRESH = 0.02
HALFWIDTH_LIMIT = 0.01

# ----------------------------------------------------------------------------- data

def ensure_data():
    os.makedirs(DATA_DIR, exist_ok=True)
    missing = [f for f in SRC_FILES if not os.path.exists(os.path.join(DATA_DIR, f))]
    if not missing:
        return
    from huggingface_hub import hf_hub_download
    import shutil
    for f in missing:
        p = hf_hub_download(REPO, SRC_FILES[f], repo_type="dataset", revision=REV)
        shutil.copy(p, os.path.join(DATA_DIR, f))


def normalize_words(text):
    """NFKC, no lowercasing; word = maximal [A-Za-z0-9']+ run, apostrophes stripped at the ends."""
    t = unicodedata.normalize("NFKC", text)
    out = []
    for m in WORD_RE.findall(t):
        w = m.strip("'")
        if w:
            out.append(w)
    return out


def read_articles(path):
    """Split a WikiText parquet file (one line per row) into article strings of normalized words."""
    arts, cur = [], None
    pf = pq.ParquetFile(path)
    for batch in pf.iter_batches(batch_size=50_000, columns=["text"]):
        for line in batch.column(0).to_pylist():
            if HEADER_RE.match(line):
                if cur:
                    arts.append("".join(cur))
                cur = [line]
            elif cur is not None:
                cur.append(line)
    if cur:
        arts.append("".join(cur))
    out = []
    for a in arts:
        words = normalize_words(a)
        if words:
            out.append(WORD_SEP.join(words))
    return out


def load_splits(lm_chars, tail_words):
    cache = os.path.join(CACHE_DIR, f"splits_{lm_chars}_{tail_words}.pkl")
    if os.path.exists(cache):
        with open(cache, "rb") as fh:
            return pickle.load(fh)
    ensure_data()
    train = []
    for f in TRAIN_FILES:
        train += read_articles(os.path.join(DATA_DIR, f))
    dev_arts = read_articles(os.path.join(DATA_DIR, "validation-00000-of-00001.parquet"))
    test_arts = read_articles(os.path.join(DATA_DIR, "test-00000-of-00001.parquet"))
    # Article-level disjoint split with a seeded shuffle (seed 0).
    perm = np.random.default_rng(0).permutation(len(train))
    pos, chars, lm_idx = 0, 0, []
    while pos < len(perm) and chars < lm_chars:
        i = int(perm[pos]); lm_idx.append(i); chars += len(train[i]) + 1; pos += 1
    words, tail_idx = 0, []
    while pos < len(perm) and words < tail_words:
        i = int(perm[pos]); tail_idx.append(i); words += train[i].count(WORD_SEP) + 1; pos += 1
    lm_arts = [train[i] for i in lm_idx]
    tail_counter = Counter()
    for i in tail_idx:
        tail_counter.update(train[i].split(WORD_SEP))
    test_counter = Counter(w for a in test_arts for w in a.split(WORD_SEP))
    stats = {
        "train_articles_total": len(train),
        "lm_articles": len(lm_arts),
        "lm_normalized_chars": sum(len(a) for a in lm_arts),
        "lm_word_tokens": sum(a.count(WORD_SEP) + 1 for a in lm_arts),
        "tail_articles": len(tail_idx),
        "tail_word_tokens": int(sum(tail_counter.values())),
        "tail_word_types": len(tail_counter),
        "dev_word_tokens": sum(a.count(WORD_SEP) + 1 for a in dev_arts),
        "test_word_tokens": int(sum(test_counter.values())),
        "dataset_commit": REV,
    }
    data = {"lm_arts": lm_arts, "tail_counter": dict(tail_counter), "dev_arts": dev_arts,
            "test_counter": dict(test_counter), "stats": stats}
    os.makedirs(CACHE_DIR, exist_ok=True)
    with open(cache, "wb") as fh:
        pickle.dump(data, fh)
    return data


# ----------------------------------------------------------------------------- symbols

def build_symbols(lm_arts):
    chars = set()
    for a in lm_arts:
        chars.update(a)
    chars.discard(WORD_SEP)
    alph = sorted(chars)
    sym = {c: i for i, c in enumerate(alph)}
    piece_id, word_id, unk_id = len(alph), len(alph) + 1, len(alph) + 2
    return sym, piece_id, word_id, unk_id, len(alph) + 3


# ----------------------------------------------------------------------------- tokenizers

def train_tokenizer(algo, vocab, corpus):
    if algo == "bpe":
        tok = Tokenizer(models.BPE(unk_token="<unk>"))
        tr = trainers.BpeTrainer(vocab_size=vocab, special_tokens=["<unk>"], show_progress=False)
    elif algo == "unigram":
        tok = Tokenizer(models.Unigram())
        tr = trainers.UnigramTrainer(vocab_size=vocab, special_tokens=["<unk>"],
                                     unk_token="<unk>", show_progress=False)
    else:
        raise ValueError(algo)
    tok.pre_tokenizer = pre_tokenizers.Whitespace()
    tok.train_from_iterator(corpus, trainer=tr)
    return tok


class Segmenter:
    """Maps a word type to (segmented symbol ids + WORD terminator, number of pieces)."""

    def __init__(self, tok, syms, piece_id, word_id, unk_id, piece_sep=True):
        self.tok, self.sym, self.piece_id, self.word_id, self.unk_id = tok, syms, piece_id, word_id, unk_id
        self.piece_sep = piece_sep
        self.cache = {}

    def get(self, w):
        r = self.cache.get(w)
        if r is None:
            if self.tok is None:  # no-subword reference: whole word as characters
                ids = [self.sym.get(c, self.unk_id) for c in w]
                npc = 1
            else:
                toks = self.tok.encode(w).tokens
                ids = []
                for i, t in enumerate(toks):
                    if i and self.piece_sep:
                        ids.append(self.piece_id)
                    if t == "<unk>":
                        ids.append(self.unk_id)
                    else:
                        ids.extend(self.sym.get(c, self.unk_id) for c in t)
                npc = len(toks)
            ids.append(self.word_id)
            r = (np.asarray(ids, dtype=np.int64), npc)
            self.cache[w] = r
        return r


def build_stream(arts, seg):
    out = array("q")
    for a in arts:
        for w in a.split(WORD_SEP):
            out.frombytes(seg.get(w)[0].tobytes())
    return np.frombuffer(out, dtype=np.int64).copy()


# ----------------------------------------------------------------------------- Kneser-Ney

def _windows(s, k, B):
    L = len(s) - k + 1
    key = np.zeros(L, dtype=np.int64)
    for j in range(k):
        key = key * B + s[j:j + L]
    return key


def _lookup(keys, vals, q):
    idx = np.searchsorted(keys, q)
    idx = np.minimum(idx, len(keys) - 1)
    hit = keys[idx] == q
    return np.where(hit, vals[idx], 0.0)


class KN:
    """Interpolated Kneser-Ney, single absolute discount D, order n (n=1: continuation unigram).

    Keys pack a k-gram as sum_j s[j] * B**(k-1-j) (oldest symbol most significant).
    Top order uses raw counts; lower orders use continuation counts
    N1+(. s) = number of distinct left extensions of s.
    """

    def __init__(self, stream, B, n):
        s = np.asarray(stream, dtype=np.int64)
        self.B, self.n = B, n
        self.tables, self.prefix = {}, {}
        if n == 1:
            bigr = np.unique(_windows(s, 2, B))
            keys, cc = np.unique(bigr % B, return_counts=True)
            self.tables[1] = (keys, cc.astype(np.float64))
        else:
            prev = None
            for k in range(n, 0, -1):
                uk, rc = np.unique(_windows(s, k, B), return_counts=True)
                if k == n:
                    self.tables[k] = (uk, rc.astype(np.float64))
                else:
                    keys, cc = np.unique(prev % (B ** k), return_counts=True)
                    self.tables[k] = (keys, cc.astype(np.float64))
                prev = uk
                del uk, rc
            del prev
        keys1, vals1 = self.tables[1]
        self.denom1 = float(vals1.sum())
        self.types1 = float(len(keys1))
        for k in range(2, n + 1):
            keys, vals = self.tables[k]
            pref = keys // B
            starts = np.flatnonzero(np.r_[True, pref[1:] != pref[:-1]])
            self.prefix[k] = (pref[starts], np.add.reduceat(vals, starts),
                              np.diff(np.r_[starts, len(pref)]).astype(np.float64))
        gc.collect()

    def logp(self, Z, targets, D):
        B, n = self.B, self.n
        ctx = [np.zeros(len(targets), dtype=np.int64)]
        c = ctx[0]
        for m in range(1, n):
            c = c + Z[targets - m] * (B ** (m - 1))
            ctx.append(c)
        w = Z[targets]
        keys1, vals1 = self.tables[1]
        p = np.full(len(targets), 1.0 / B)
        if self.denom1 > 0:
            A = _lookup(keys1, vals1, w)
            p = np.maximum(A - D, 0.0) / self.denom1 + D * self.types1 / self.denom1 / B
        for k in range(2, n + 1):
            cm = ctx[k - 1]
            keys_k, vals_k = self.tables[k]
            A = _lookup(keys_k, vals_k, cm * B + w)
            pk, dn, ty = self.prefix[k]
            d = _lookup(pk, dn, cm)
            t = _lookup(pk, ty, cm)
            pos = d > 0
            dd = np.where(pos, d, 1.0)
            p = np.where(pos, np.maximum(A - D, 0.0) / dd + D * t / dd * p, p)
        return np.log(p)


def seq_logprobs(model, seqs, D, word_id, chunk=2_000_000):
    """Log-probability of each sequence; each sequence is preceded by n-1 WORD symbols of padding."""
    n = model.n
    parts, tg, lens, pos = [], [], [], 0
    for s in seqs:
        parts.append(np.full(n - 1, word_id, dtype=np.int64))
        pos += n - 1
        parts.append(s)
        tg.append(np.arange(pos, pos + len(s), dtype=np.int64))
        pos += len(s)
        lens.append(len(s))
    Z = np.concatenate(parts)
    T = np.concatenate(tg)
    lp = np.empty(len(T))
    for i in range(0, len(T), chunk):
        lp[i:i + chunk] = model.logp(Z, T[i:i + chunk], D)
    starts = np.concatenate([[0], np.cumsum(lens)[:-1]]).astype(np.int64)
    return np.add.reduceat(lp, starts)


def run_arm(tok, syms, ids, piece_sep, orders, lm_arts, dev_arts, tail_types, log):
    """Train char models on the segmented LM stream, tune D on DEV, score tail word types."""
    piece_id, word_id, unk_id, B = ids
    seg = Segmenter(tok, syms, piece_id, word_id, unk_id, piece_sep)
    lm = build_stream(lm_arts, seg)
    dev = build_stream(dev_arts, seg)
    tail_seqs = [seg.get(w)[0] for w in tail_types]
    npieces = np.array([seg.get(w)[1] for w in tail_types], dtype=np.float64)
    out = {"npieces": npieces, "lp": {}, "models": {}, "stream_symbols": int(len(lm))}
    for n in orders:
        t0 = time.time()
        model = KN(lm, B, n)
        dev_bits = {}
        for D in D_GRID:
            dev_bits[D] = float(seq_logprobs(model, [dev], D, word_id)[0])
        bestD = max(D_GRID, key=lambda D: dev_bits[D])
        lp = seq_logprobs(model, tail_seqs, bestD, word_id)
        out["lp"][n] = lp
        out["models"][n] = {
            "D": bestD,
            "dev_bits_per_symbol": {str(D): -v / math.log(2) / len(dev) for D, v in dev_bits.items()},
            "dev_symbols": int(len(dev)),
        }
        log(f"  order {n}: D={bestD} dev bits/sym={-dev_bits[bestD]/math.log(2)/len(dev):.4f} "
            f"({time.time()-t0:.1f}s)")
        del model
        gc.collect()
    del lm, dev, tail_seqs
    gc.collect()
    return out


# ----------------------------------------------------------------------------- statistics

def spearman(x, y):
    return float(spearmanr(x, y)[0])


def partial_spearman(x, y, z):
    rx, ry, rz = rankdata(x), rankdata(y), rankdata(z)
    Zc = np.column_stack([np.ones_like(rz), rz])

    def resid(v):
        beta = np.linalg.lstsq(Zc, v, rcond=None)[0]
        return v - Zc @ beta

    return float(np.corrcoef(resid(rx), resid(ry))[0, 1])


def fast_rank(M):
    """Row-wise average ranks (ties averaged), vectorized: equal to scipy rankdata(M, axis=1)."""
    k, m = M.shape
    o = np.argsort(M, axis=1, kind="stable")
    srt = np.take_along_axis(M, o, axis=1)
    flag = np.ones((k, m), dtype=bool)
    flag[:, 1:] = srt[:, 1:] != srt[:, :-1]
    gid = np.cumsum(flag.ravel()) - 1
    pos = np.tile(np.arange(1, m + 1, dtype=np.float64), k)
    gsum = np.bincount(gid, weights=pos)
    gcnt = np.bincount(gid)
    avg = (gsum / gcnt)[gid].reshape(k, m)
    R = np.empty((k, m))
    np.put_along_axis(R, o, avg, axis=1)
    return R


def rho_rows(X, Y):
    rx = fast_rank(X)
    ry = fast_rank(Y)
    rx = rx - rx.mean(axis=1, keepdims=True)
    ry = ry - ry.mean(axis=1, keepdims=True)
    den = np.sqrt((rx ** 2).sum(axis=1) * (ry ** 2).sum(axis=1))
    return (rx * ry).sum(axis=1) / den


def boot_d(xb, xu, y, pool, nboot, seed, chunk=200):
    """Paired percentile bootstrap over word types in `pool`; returns rho_b - rho_u per resample."""
    rng = np.random.default_rng(seed)
    m = len(pool)
    xb, xu, yy = xb[pool], xu[pool], y[pool]
    out = np.empty(nboot)
    for s in range(0, nboot, chunk):
        k = min(chunk, nboot - s)
        I = rng.integers(0, m, size=(k, m))
        # y is shared by both arms: rank it once per resample
        ry = fast_rank(yy[I])
        ry = ry - ry.mean(axis=1, keepdims=True)
        ny = np.sqrt((ry ** 2).sum(axis=1))
        out[s:s + k] = _corr_with(xb[I], ry, ny) - _corr_with(xu[I], ry, ny)
    return out


def _corr_with(X, ry, ny):
    rx = fast_rank(X)
    rx = rx - rx.mean(axis=1, keepdims=True)
    return (rx * ry).sum(axis=1) / (np.sqrt((rx ** 2).sum(axis=1)) * ny)


def verdict(d, lo, hi):
    hw = (hi - lo) / 2
    if hw > HALFWIDTH_LIMIT:
        return "inconclusive (bootstrap half-width > 0.01)"
    if (lo > 0 or hi < 0) and abs(d) > THRESH:
        return "difference at |d| > 0.02, CI excludes 0"
    return "no difference at threshold 0.02"


# ----------------------------------------------------------------------------- main

def write_aii_outputs(tail_types, counts, test_counts, vocabs, orders, arms, ns, out, base, log):
    """Write full_method_out.json (one example per frequency-tail word type, every type),
    mini_method_out.json (3 examples) and preview_method_out.json (10 examples), in the
    exp_gen_sol_out shape. Aggregate metrics go in the top-level metadata."""
    out["config"] = dict(out["config"], out="method_out.json")  # relative path; copy, do not mutate args
    cols = []  # (key, array, is_integer)
    for V in vocabs:
        for algo in ("bpe", "unigram"):
            tag = f"{algo[:3]}{V}"
            a = arms[f"{algo}_{V}"]
            cols.append((f"metadata_pieces_{tag}", a["npieces"], True))
            for n in orders:
                cols.append((f"predict_{tag}_o{n}", a["lp"][n], False))
    cols.append(("predict_nosubword_o5", ns["lp"][5], False))
    meta = {
        "method_name": "Subword tokenizer (BPE vs unigram) and interpolated Kneser-Ney character model, scored on word frequency",
        "description": "Each example is one word type from the held-out frequency tail. predict_* values are natural-log "
                       "probabilities of the segmented word under each character model; metadata_pieces_* are piece counts.",
        "aggregate_results": out,
    }
    examples = []
    for i, w in enumerate(tail_types):
        ex = {"input": w, "output": "", "metadata_tail_count": int(counts[i]),
              "metadata_test_count": int(test_counts[i]), "metadata_length_chars": len(w)}
        for key, arr, is_int in cols:
            ex[key] = str(int(arr[i])) if is_int else f"{arr[i]:.4f}"
        examples.append(ex)

    def dump(name, exs):
        with open(os.path.join(base, name), "w") as fh:
            json.dump({"metadata": meta,
                       "datasets": [{"dataset": "WikiText-103 raw, frequency-tail word types", "examples": exs}]},
                      fh, separators=(",", ":"))
        log(f"wrote {name}: {len(exs)} examples")

    dump("full_method_out.json", examples)
    dump("mini_method_out.json", examples[:3])
    dump("preview_method_out.json", examples[:10])


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--lm-chars", type=int, default=20_000_000)
    ap.add_argument("--tail-words", type=int, default=5_000_000)
    ap.add_argument("--vocabs", default="8000,16000")
    ap.add_argument("--orders", default="1,3,5")
    ap.add_argument("--reps", type=int, default=3)
    ap.add_argument("--nboot", type=int, default=2000)
    ap.add_argument("--identity", action="store_true",
                    help="identity check: unigram arm is the same tokenizer object as the BPE arm")
    ap.add_argument("--no-sensitivity", action="store_true")
    ap.add_argument("--out", default=os.path.join(RESULTS, "method_out.json"))
    args = ap.parse_args()
    os.makedirs(os.path.dirname(args.out), exist_ok=True)
    t_start = time.time()

    def log(msg):
        print(f"[{time.time()-t_start:8.1f}s] {msg}", flush=True)

    vocabs = [int(v) for v in args.vocabs.split(",")]
    orders = [int(o) for o in args.orders.split(",")]

    log(f"loading splits (lm_chars={args.lm_chars}, tail_words={args.tail_words})")
    data = load_splits(args.lm_chars, args.tail_words)
    lm_arts, dev_arts = data["lm_arts"], data["dev_arts"]
    tail_counter, test_counter = data["tail_counter"], data["test_counter"]
    tail_types = sorted(tail_counter)
    counts = np.array([tail_counter[w] for w in tail_types], dtype=np.float64)
    lengths = np.array([len(w) for w in tail_types], dtype=np.float64)
    ylog = np.log(counts)
    test_counts = np.array([test_counter.get(w, 0) for w in tail_types], dtype=np.float64)
    log(f"stats: {data['stats']}")

    sym, piece_id, word_id, unk_id, B = build_symbols(lm_arts)
    ids = (piece_id, word_id, unk_id, B)
    log(f"symbol alphabet size B={B}")

    N = len(tail_types)
    med = float(np.median(counts))
    masks = {
        "all": np.arange(N),
        "ge2": np.flatnonzero(counts >= 2),
        "low": np.flatnonzero(counts <= med),
        "high": np.flatnonzero(counts > med),
    }
    # frequency-bin strata by count value (quartiles collapse because most types occur once)
    cbins = {"count_1": counts == 1, "count_2_3": (counts >= 2) & (counts <= 3),
             "count_4_9": (counts >= 4) & (counts <= 9), "count_10_plus": counts >= 10}
    cbin_idx = {k: np.flatnonzero(v) for k, v in cbins.items()}

    arms = {}      # name -> dict(lp={n: arr}, npieces, models, realized_vocab)
    replicate_arms = {}
    for V in vocabs:
        for algo in ["bpe", "unigram"]:
            name = f"{algo}_{V}"
            if args.identity and algo == "unigram":
                # identity check: the unigram arm is the same tokenizer as the BPE arm
                arms[name] = arms[f"bpe_{V}"]
                continue
            log(f"train {algo} V={V}")
            tok = train_tokenizer(algo, V, lm_arts)
            rv = tok.get_vocab_size()
            log(f"  realized vocab {rv}")
            res = run_arm(tok, sym, ids, True, orders, lm_arts, dev_arts, tail_types, log)
            res["realized_vocab"] = rv
            arms[name] = res
            if not args.no_sensitivity and not args.identity:
                log(f"  sensitivity (no piece sep) {name}")
                res2 = run_arm(tok, sym, ids, False, [o for o in orders if o >= 3], lm_arts,
                               dev_arts, tail_types, log)
                res2["realized_vocab"] = rv
                arms[f"{name}_nosep"] = res2
            if not args.identity and args.reps > 0:
                for r in range(1, args.reps + 1):
                    rng = np.random.default_rng(r)
                    idx = rng.integers(0, len(lm_arts), len(lm_arts))
                    corpus = [lm_arts[i] for i in idx]
                    tok_r = train_tokenizer(algo, V, corpus)
                    log(f"  replicate {r} {algo} V={V} realized vocab {tok_r.get_vocab_size()}")
                    rres = run_arm(tok_r, sym, ids, True, [5], lm_arts, dev_arts, tail_types, log)
                    rres["realized_vocab"] = tok_r.get_vocab_size()
                    replicate_arms[f"{algo}_{V}_rep{r}"] = rres
                    del tok_r, corpus
                    gc.collect()
            del tok
            gc.collect()

    # references
    log("reference: no-subword (whole word as characters)")
    ns = run_arm(None, sym, ids, False, [5], lm_arts, dev_arts, tail_types, log)

    # ---------------- metrics
    out = {"stats": data["stats"], "config": vars(args), "tail": {
        "types": N, "median_count": med, "median_split": {"low": "count <= median", "high": "count > median"}},
        "by_V": {}, "replicates": {},
        "sensitivity": {}, "references": {}, "test_check": {}}

    for V in vocabs:
        vres = {"realized_vocab": {"bpe": arms[f"bpe_{V}"]["realized_vocab"],
                                   "unigram": arms[f"unigram_{V}"]["realized_vocab"]},
                "models": {}, "piece_count": {}}
        for algo in ["bpe", "unigram"]:
            a = arms[f"{algo}_{V}"]
            vres["piece_count"][algo] = {
                "mean_pieces_per_type": float(a["npieces"].mean()),
                "median_pieces_per_type": float(np.median(a["npieces"])),
                "mechanism_spearman_pieces_vs_logfreq": spearman(a["npieces"], ylog),
            }
            vres["models"][algo] = {str(n): a["models"][n] for n in a["lp"]}
        bpe, uni = arms[f"bpe_{V}"], arms[f"unigram_{V}"]
        vres["orders"] = {}
        for n in orders:
            lb, lu = bpe["lp"][n], uni["lp"][n]
            entry = {"subsets": {}, "count_bin": {}, "partial_rho_length": {}, "test_check_rho": {}}
            # full bootstrap for the primary order (5); all-types bootstrap only for orders 1 and 3
            full = (n == max(orders))
            for si, subset in enumerate(["all", "ge2", "low", "high"]):
                idx = masks[subset]
                rb = spearman(lb[idx], ylog[idx])
                ru = spearman(lu[idx], ylog[idx])
                d = rb - ru
                if full or subset == "all":
                    diffs = boot_d(lb, lu, ylog, idx, args.nboot, seed=100 + si)
                    lo, hi = (float(x) for x in np.percentile(diffs, [2.5, 97.5]))
                    entry["subsets"][subset] = {"n_types": int(len(idx)), "rho_bpe": rb, "rho_unigram": ru,
                                                "d": d, "ci95": [lo, hi], "halfwidth": (hi - lo) / 2,
                                                "boot_mean": float(diffs.mean()), "verdict": verdict(d, lo, hi)}
                else:
                    entry["subsets"][subset] = {"n_types": int(len(idx)), "rho_bpe": rb, "rho_unigram": ru,
                                                "d": d, "ci95": None, "halfwidth": None,
                                                "verdict": "descriptive (no bootstrap at this order)"}
            if full:
                # concentration test: d(low) - d(high), independent stratified bootstraps
                dl = boot_d(lb, lu, ylog, masks["low"], args.nboot, seed=201)
                dh = boot_d(lb, lu, ylog, masks["high"], args.nboot, seed=202)
                conc = dl - dh
                clo, chi = (float(x) for x in np.percentile(conc, [2.5, 97.5]))
                ci_conc = [clo, chi]
                excl = bool(clo > 0 or chi < 0)
            else:
                ci_conc, excl = None, None
            dlow = entry["subsets"]["low"]["d"]
            dhigh = entry["subsets"]["high"]["d"]
            entry["concentration"] = {"d_low_minus_d_high": dlow - dhigh, "ci95": ci_conc,
                                      "excludes_zero": excl}
            for q, idx in cbin_idx.items():
                # rho is undefined when log count is constant within the bin (count_1)
                defined = len(idx) > 2 and np.ptp(ylog[idx]) > 0
                entry["count_bin"][q] = {
                    "n_types": int(len(idx)),
                    "rho_bpe": spearman(lb[idx], ylog[idx]) if defined else None,
                    "rho_unigram": spearman(lu[idx], ylog[idx]) if defined else None,
                    "mean_logp_bpe": float(lb[idx].mean()),
                    "mean_logp_unigram": float(lu[idx].mean()),
                    "mean_logp_diff_bpe_minus_unigram": float(lb[idx].mean() - lu[idx].mean())}
            entry["partial_rho_length"] = {"bpe": partial_spearman(lb, ylog, lengths),
                                           "unigram": partial_spearman(lu, ylog, lengths)}
            entry["test_check_rho"] = {"bpe": spearman(lb, test_counts), "unigram": spearman(lu, test_counts)}
            vres["orders"][str(n)] = entry
        out["by_V"][str(V)] = vres

        # replicate variance (order 5, all types)
        if args.reps > 0 and not args.identity:
            rep = {}
            for algo_pair in [("bpe", "unigram")]:
                ds = []
                for r in range(1, args.reps + 1):
                    rb = replicate_arms[f"bpe_{V}_rep{r}"]["lp"][5]
                    ru = replicate_arms[f"unigram_{V}_rep{r}"]["lp"][5]
                    ds.append(spearman(rb, ylog) - spearman(ru, ylog))
                ds = np.array(ds)
                rep[str(V)] = {"order": 5, "d_per_replicate": ds.tolist(),
                               "sd_across_replicates": float(ds.std(ddof=1)) if len(ds) > 1 else None,
                               "realized_vocab_replicates": {
                                   f"rep{r}": {"bpe": replicate_arms[f"bpe_{V}_rep{r}"]["realized_vocab"],
                                               "unigram": replicate_arms[f"unigram_{V}_rep{r}"]["realized_vocab"]}
                                   for r in range(1, args.reps + 1)}}
            out["replicates"][str(V)] = rep

        # sensitivity: no piece-boundary symbol (orders 3 and 5)
        if f"bpe_{V}_nosep" in arms:
            sb, su = arms[f"bpe_{V}_nosep"], arms[f"unigram_{V}_nosep"]
            sens = {}
            for n in [max(orders)]:  # sensitivity reported at the primary order only (bootstrap cost)
                lb, lu = sb["lp"][n], su["lp"][n]
                idx = masks["all"]
                rb, ru = spearman(lb, ylog), spearman(lu, ylog)
                diffs = boot_d(lb, lu, ylog, idx, args.nboot, seed=300 + n)
                lo, hi = (float(x) for x in np.percentile(diffs, [2.5, 97.5]))
                sens[str(n)] = {"d": rb - ru, "ci95": [lo, hi], "verdict": verdict(rb - ru, lo, hi),
                                "rho_bpe": rb, "rho_unigram": ru}
            out["sensitivity"][str(V)] = sens

    # references: no-subword order 5 and length-only predictor
    nsl = ns["lp"][5]
    out["references"] = {
        "no_subword_order5_rho_all": spearman(nsl, ylog),
        "no_subword_order5_rho_ge2": spearman(nsl[masks["ge2"]], ylog[masks["ge2"]]),
        "no_subword_order5_D": ns["models"][5]["D"],
        "length_only_rho_all": spearman(-lengths, ylog),
        "order1_rho_all": {f"{k}_{V}": spearman(arms[f"{k}_{V}"]["lp"][1], ylog)
                           for V in vocabs for k in ["bpe", "unigram"] if 1 in arms[f"{k}_{V}"]["lp"]},
    }
    # descriptive check against the official test split (counts of test occurrences, order 5 and 3)
    out["test_check"] = {f"{k}_{V}_o{n}": spearman(arms[f"{k}_{V}"]["lp"][n], test_counts)
                         for V in vocabs for k in ["bpe", "unigram"] for n in orders if n in arms[f"{k}_{V}"]["lp"]}

    # raw per-type values for checking claims
    csv_path = os.path.join(RESULTS, "per_type_scores.csv")
    cols = ["word", "tail_count", "test_count", "length"]
    arrays = []
    for V in vocabs:
        for k in ["bpe", "unigram"]:
            cols.append(f"{k}_{V}_pieces")
            arrays.append(arms[f"{k}_{V}"]["npieces"])
            for n in orders:
                cols.append(f"{k}_{V}_logp_o{n}")
                arrays.append(arms[f"{k}_{V}"]["lp"][n])
    cols.append("nosubword_logp_o5")
    arrays.append(nsl)
    with open(csv_path, "w") as fh:
        fh.write(",".join(cols) + "\n")
        mat = [np.asarray(a) for a in arrays]
        for i, w in enumerate(tail_types):
            row = [w, str(int(counts[i])), str(int(test_counts[i])), str(int(lengths[i]))]
            row += [f"{a[i]:.6f}" for a in mat]
            fh.write(",".join(row) + "\n")

    write_aii_outputs(tail_types, counts, test_counts, vocabs, orders, arms, ns, out, HERE, log)

    out["peak_rss_gb"] = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 1024 / 1024
    out["wall_seconds"] = time.time() - t_start
    with open(args.out, "w") as fh:
        json.dump(out, fh, indent=2, default=float)
    log(f"done. peak RSS {out['peak_rss_gb']:.2f} GB, wall {out['wall_seconds']:.0f}s -> {args.out}")


if __name__ == "__main__":
    main()
