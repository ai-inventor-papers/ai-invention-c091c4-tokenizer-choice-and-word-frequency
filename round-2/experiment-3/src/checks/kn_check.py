import sys, math, random
import os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import numpy as np
from collections import Counter, defaultdict
import method as M

random.seed(1)
alph = list("abcdefgh |#")
V = len(alph); lut = M.make_lut(alph)
# random stream with structure
s = " ".join("".join(random.choice("abcdefgh") for _ in range(random.randint(1,6))) for _ in range(3000))
a = M.to_ids(s, lut)
n = 5
uniq, cnt = M.build_uniq(a, V, n)
tabs = M.kn_tables(uniq, cnt, V, n)
D = 0.7
# naive KN
def naive_counts(s, n):
    raw = {k: Counter() for k in range(1, n+1)}
    for k in range(1, n+1):
        for i in range(len(s)-k+1):
            raw[k][s[i:i+k]] += 1
    # continuation counts for lower orders
    cont = {n: raw[n]}
    for k in range(1, n):
        c = Counter()
        for g in raw[k+1]:
            c[g[1:]] += 1
        cont[k] = c
    return cont
cont = naive_counts(s, n)
def p_naive(w, h):  # h is string of previous chars (may be shorter)
    k = len(h)+1
    if k == 1:
        Z = sum(cont[1].values()); T = len(cont[1])
        return max(cont[1][w]-D,0)/Z + D*T/Z/V
    hh = h
    lower = p_naive(w, h[1:]) if len(h)>0 else None
    # use order len(h)+1 model with interpolation
    cdict = cont[k]
    den = sum(v for g,v in cdict.items() if g[:-1]==hh)
    ty = sum(1 for g,v in cdict.items() if g[:-1]==hh and v>0)
    if den == 0:
        return p_naive(w, h[1:])
    return max(cdict.get(hh+w,0)-D,0)/den + D*ty/den * p_naive(w, h[1:])
# Vectorized scores for a few test strings
tests = ["abc", "ba|de", "hgf"]
qks, grp, counts = M.score_strings(tests, n, lut, V)
lp = M.kn_logprob(tabs, qks, V, D, n)
vec = np.bincount(grp, weights=lp, minlength=len(tests))
for t, vs in zip(tests, vec):
    pad = " "*(n-1)
    X = pad + t + " "
    ns = 0.0
    for j in range(len(pad), len(X)):
        # history = up to n-1 previous chars in X
        h = X[max(0,j-(n-1)):j]
        ns += math.log(p_naive(X[j], h))
    print(t, round(vs,8), round(ns,8), abs(vs-ns) < 1e-9)
