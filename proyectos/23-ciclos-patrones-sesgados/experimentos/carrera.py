"""Carreras independientes de patrones binarios (Riis-Paterson, Pregunta 44).

P(1) = p. Para cada patron, distribucion del tiempo de espera W por el automata
KMP hasta T0 pasos, y cola geometrica exacta en su forma asintotica
(razon r estimada con 1 - r = a(T0+1)/S(T0)). Win(A>B) = P(W_A < W_B) + P(W_A = W_B)/2.
Uso exploratorio (float64); los ciclos se certifican aparte.
"""
import os
os.environ.setdefault("OMP_NUM_THREADS", "2")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "2")
import itertools
import numpy as np


def kmp_table(s):
    L = len(s)
    fail = [0] * (L + 1)
    k = 0
    for i in range(1, L):
        while k and s[i] != s[k]:
            k = fail[k]
        if s[i] == s[k]:
            k += 1
        fail[i + 1] = k
    nxt = np.zeros((L, 2), dtype=np.int64)
    for st in range(L):
        for c in (0, 1):
            k = st
            while k and s[k] != c:
                k = fail[k]
            nxt[st, c] = k + 1 if s[k] == c else 0
    return nxt


def todos(Lmax, Lmin=1):
    out = []
    for L in range(Lmin, Lmax + 1):
        for t in itertools.product((0, 1), repeat=L):
            out.append(t)
    return out


class Familia:
    def __init__(self, pats):
        self.pats = pats
        off = 0
        n0, n1, owner, fin = [], [], [], []
        self.start = []
        for i, s in enumerate(pats):
            L = len(s)
            nx = kmp_table(s)
            self.start.append(off)
            for st in range(L):
                for c, lst in ((0, n0), (1, n1)):
                    t = nx[st, c]
                    lst.append(off + t if t < L else -1 - i)  # absorbido
            off += L
        self.n = off
        self.n0 = np.array(n0)
        self.n1 = np.array(n1)
        self.N = len(pats)
        self.start = np.array(self.start)

    def dist(self, p, T0):
        q = 1 - p
        N, n = self.N, self.n
        d = np.zeros(n)
        d[self.start] = 1.0
        a = np.zeros((N, T0 + 2))
        S = np.zeros((N, T0 + 2))
        S[:, 0] = 1.0
        abs0 = self.n0 < 0
        abs1 = self.n1 < 0
        own0 = -1 - self.n0[abs0]
        own1 = -1 - self.n1[abs1]
        i0 = np.where(abs0, 0, self.n0)
        i1 = np.where(abs1, 0, self.n1)
        for t in range(1, T0 + 2):
            w0 = d * q
            w1 = d * p
            new = np.bincount(i0[~abs0], w0[~abs0], minlength=n) + np.bincount(i1[~abs1], w1[~abs1], minlength=n)
            at = np.bincount(own0, w0[abs0], minlength=N) + np.bincount(own1, w1[abs1], minlength=N)
            a[:, t] = at
            S[:, t] = S[:, t - 1] - at
            d = new
        # 1 - r estimado; S calculado por suma directa de la masa viva (mas preciso)
        return a, S

    def win(self, p, T0=3000):
        a, S = self.dist(p, T0)
        # masa viva exacta
        A = a[:, 1:T0 + 1]
        Sv = 1.0 - np.cumsum(a[:, 1:T0 + 1], axis=1)
        sT = Sv[:, -1]
        h = a[:, T0 + 1] / np.maximum(sT, 1e-300)       # 1 - r
        h = np.clip(h, 1e-300, 1.0)
        M = A @ Sv.T + 0.5 * (A @ A.T)
        r = 1 - h
        den = h[:, None] + r[:, None] * h[None, :]       # 1 - r_i r_j
        tail = np.outer(sT, sT) * h[:, None] * (1 + r[None, :]) / 2 / den
        M = M + tail
        return M


def ciclos(M, tol=1e-11, maxlist=20):
    B = (M > 0.5 + tol).astype(np.float64)
    B2 = B @ B
    cnt = np.trace(B2 @ B) / 3
    out = []
    if cnt > 0:
        ii, kk = np.nonzero((B2 > 0) & (B.T > 0))   # i->j->k y k->i
        for i, k in zip(ii[:maxlist * 5], kk[:maxlist * 5]):
            js = np.nonzero(B[i] * B[:, k])[0]
            out.append((i, int(js[0]), k))
            if len(out) >= maxlist:
                break
    return cnt, out
