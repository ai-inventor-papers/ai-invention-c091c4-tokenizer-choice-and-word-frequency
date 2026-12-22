#!/usr/bin/env python3
"""Step-1 unit checks on a toy corpus (run: uv run tests_toy.py)."""
import numpy as np
from scipy.stats import spearmanr, rankdata

import method as M


def toy_corpus(n_lines=200, seed=0):
    rng = np.random.default_rng(seed)
    letters = list("abcdeist")
    words = ["".join(rng.choice(letters, size=rng.integers(2, 7))) for _ in range(60)]
    lines = [" ".join(rng.choice(words, size=rng.integers(3, 12))) for _ in range(n_lines)]
    return lines


def check_kn_normalization():
    lines = toy_corpus()
    sym, piece_id, word_id, unk_id, B = M.build_symbols(lines)
    # tokenizers are not needed for this check: use the character segmentation
    seg = M.Segmenter(None, sym, piece_id, word_id, unk_id)
    stream = M.build_stream(lines, seg)
    max_err = 0.0
    for n in [1, 3, 5]:
        model = M.KN(stream, B, n)
        for ctx_word in ["ab", "ist", "de", "xx"]:
            ctx = [sym.get(c, unk_id) for c in ctx_word]
            ctx = [word_id] * (n - 1) + ctx
            ctx = ctx[-(n - 1):] if n > 1 else []
            # probability of every symbol given the context: build Z = ctx + w for each w
            Zs, Ts = [], []
            base = np.array(ctx + [0], dtype=np.int64) if n > 1 else np.array([0], dtype=np.int64)
            Z = np.concatenate([np.array(ctx, dtype=np.int64), np.zeros(1, dtype=np.int64)]) if n > 1 else np.zeros(1, dtype=np.int64)
            probs = []
            for w in range(B):
                Zw = Z.copy()
                Zw[-1] = w
                probs.append(np.exp(model.logp(Zw, np.array([len(Zw) - 1]), 0.7)[0]))
            s = float(np.sum(probs))
            max_err = max(max_err, abs(s - 1.0))
    print(f"KN normalization: max |sum_w P(w|ctx) - 1| = {max_err:.2e}")
    assert max_err < 1e-6, max_err


def check_piece_removal():
    # piece separator removal must reproduce the word exactly (character segmentation with pieces)
    toks_words = ["abc", "de", "ist"]
    sym, piece_id, word_id, unk_id, B = M.build_symbols(toy_corpus())
    inv = {v: k for k, v in sym.items()}
    for w in toks_words:
        pieces = [w[:1], w[1:]]  # a fake two-piece segmentation
        ids = []
        for i, p in enumerate(pieces):
            if i:
                ids.append(piece_id)
            ids.extend(sym[c] for c in p)
        without = [x for x in ids if x != piece_id]
        assert "".join(inv[x] for x in without) == w
    print("piece-separator removal reproduces words: OK")


def check_spearman_ties():
    x = np.array([1.0, 2, 2, 3, 5, 5, 5, 8])
    y = np.array([2.0, 1, 3, 3, 4, 6, 5, 7])
    # hand computation with average ranks
    rx = rankdata(x)  # [1, 2.5, 2.5, 4, 6, 6, 6, 8]
    ry = rankdata(y)  # [2, 1, 3.5, 3.5, 5, 7, 6, 8]... computed by scipy but checked below
    assert np.allclose(rx, [1, 2.5, 2.5, 4, 6, 6, 6, 8])
    assert np.allclose(ry, [2, 1, 3.5, 3.5, 5, 7, 6, 8])
    rxc, ryc = rx - rx.mean(), ry - ry.mean()
    hand = (rxc * ryc).sum() / np.sqrt((rxc ** 2).sum() * (ryc ** 2).sum())
    ours = M.rho_rows(x[None, :], y[None, :])[0]
    sci = spearmanr(x, y)[0]
    assert abs(hand - sci) < 1e-12 and abs(ours - sci) < 1e-12, (hand, ours, sci)
    print(f"spearman with ties: hand={hand:.6f} rho_rows={ours:.6f} scipy={sci:.6f}: OK")


if __name__ == "__main__":
    check_kn_normalization()
    check_piece_removal()
    check_spearman_ties()
    print("ALL TOY CHECKS PASSED")
