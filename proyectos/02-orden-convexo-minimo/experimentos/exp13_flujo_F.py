"""Experimento 13: F_i en orden circular consecutivo (B = #{X_i>=1} en {b,b+1}); los G_i se reparten por flujo
dentro de cada F_i con S = B + C en {c, c+1}. ¿Existe orden + rotación factible? (marginales decrecientes en {0,1,2})
"""
import itertools, random, sys
from fractions import Fraction as Fr
import numpy as np
from scipy import optimize

def factible(pq, orden, s):
    n = len(pq)
    al = [p + q for p, q in pq]
    T = sum(al); mu = T + sum(q for _, q in pq); c = int(mu)  # c = floor mu
    F, pos = {}, s
    for i in orden:
        F[i] = (pos, pos + al[i]); pos += al[i]
    cortes = sorted({Fr(0)} | {a % 1 for a, _ in F.values()} | {b % 1 for _, b in F.values()}) + [Fr(1)]
    segs = [(cortes[j], cortes[j+1]) for j in range(len(cortes)-1) if cortes[j+1] > cortes[j]]
    var, A_ub, b_ub, A_eq, b_eq = [], [], [], [], []
    filas = []
    for (x0, x1) in segs:
        mid = (x0 + x1) / 2; w = x1 - x0
        R = [i for i in range(n) if (mid - F[i][0]) % 1 < al[i]]
        B = len(R)
        lo, hi = max(c - B, 0), min(c + 1 - B, B)
        if lo > hi:
            return False
        idx = list(range(len(var), len(var) + len(R)))
        var += [(i, w) for i in R]
        filas.append((idx, lo * w, hi * w))
    nv = len(var)
    if nv == 0:
        return False
    for idx, lo, hi in filas:
        row = np.zeros(nv); row[idx] = 1
        A_ub.append(row); b_ub.append(float(hi))
        A_ub.append(-row); b_ub.append(-float(lo))
    for i in range(n):
        row = np.zeros(nv)
        for j, (ii, w) in enumerate(var):
            if ii == i: row[j] = 1
        A_eq.append(row); b_eq.append(float(pq[i][1]))
    r = optimize.linprog(np.zeros(nv), A_ub=np.array(A_ub), b_ub=np.array(b_ub), A_eq=np.array(A_eq), b_eq=np.array(b_eq),
                         bounds=[(0, float(w)) for _, w in var], method="highs")
    return r.status == 0

def busca(pq, grilla=24):
    n = len(pq)
    for o in itertools.permutations(range(n)):
        for k in range(grilla):
            if factible(pq, o, Fr(k, grilla)):
                return o, Fr(k, grilla)
    return None

if __name__ == "__main__":
    rng = random.Random(int(sys.argv[1]) if len(sys.argv) > 1 else 6)
    for n in (2, 3, 4, 5):
        sin = prob = 0
        N = 150 if n <= 4 else 60
        while prob < N:
            pq = []
            for _ in range(n):
                w = sorted([rng.randint(0, 20) for _ in range(3)], reverse=True)
                if sum(w) == 0: w[0] = 1
                t = sum(w); pq.append((Fr(w[1], t), Fr(w[2], t)))
            if sum(p + q for p, q in pq) <= 1:
                continue
            prob += 1
            if busca(pq) is None:
                sin += 1
                if sin <= 3: print("SIN", [(str(p), str(q)) for p, q in pq], flush=True)
        print(f"n={n}: {sin}/{N} sin orden+rotación factible", flush=True)
