"""Experimento 11: construcción por arcos para marginales decrecientes en {0,1,2} con sum P(X>=1) > 1.

Recta [0, mu) = F_1 F_2 ... F_n (contiguos, |F_i| = alpha_i = p_i + q_i)  seguido de la zona G = [T, mu), |G| = sum q_i.
Se pliega módulo 1. Hay que repartir G entre los riesgos: G_i de medida q_i con pliegue(G_i) dentro de pliegue(F_i) y
sin repetir punto plegado dentro del mismo riesgo. Flujo por segmentos elementales del círculo. Si es factible,
X_i = 1{F_i} + 1{G_i} plegados tiene la ley pedida y S queda en {floor mu, ceil mu}.
"""
import random, sys
from fractions import Fraction as Fr
import numpy as np
from scipy import optimize

def plegado_cubre(a, b, x):
    """¿el punto x del círculo está en el pliegue de [a, b) (b - a <= 1)?"""
    return (x - a) % 1 < (b - a)

def factible(pq, orden):
    alpha = [p + q for p, q in pq]
    T = sum(alpha); mu = T + sum(q for _, q in pq)
    pos, F = Fr(0), {}
    for i in orden:
        F[i] = (pos, pos + alpha[i]); pos += alpha[i]
    cortes = {Fr(0)}
    for a, b in F.values():
        cortes |= {a % 1, b % 1}
    cortes |= {T % 1, mu % 1}
    cortes = sorted(cortes) + [Fr(1)]
    segs = [(cortes[j], cortes[j + 1]) for j in range(len(cortes) - 1) if cortes[j + 1] > cortes[j]]
    n = len(pq)
    var, filas_seg, cap = [], [], []
    for s, (x0, x1) in enumerate(segs):
        mid = (x0 + x1) / 2
        m = sum(1 for k in range(int(T) - 1, int(mu) + 2) if T <= k + mid < mu)  # capas de G sobre el segmento
        R = [i for i in range(n) if plegado_cubre(*F[i], mid)]
        filas_seg.append((s, m * (x1 - x0), [len(var) + t for t in range(len(R))]))
        for i in R:
            var.append((s, i, x1 - x0))
    if not var:
        return all(q == 0 for _, q in pq)
    nv = len(var)
    A, b = [], []
    for s, tot, idx in filas_seg:
        row = np.zeros(nv); row[idx] = 1
        if not idx and tot > 0:
            return False
        if idx:
            A.append(row); b.append(float(tot))
    for i in range(n):
        row = np.zeros(nv)
        for j, (s, ii, w) in enumerate(var):
            if ii == i: row[j] = 1
        A.append(row); b.append(float(pq[i][1]))
    ub = [float(w) for _, _, w in var]
    r = optimize.linprog(np.zeros(nv), A_eq=np.array(A), b_eq=np.array(b), bounds=list(zip([0]*nv, ub)), method="highs")
    return r.status == 0

if __name__ == "__main__":
    rng = random.Random(int(sys.argv[1]) if len(sys.argv) > 1 else 3)
    for n in (2, 3, 4, 6, 8):
        res = {"natural": 0, "alpha_desc": 0, "alpha_asc": 0, "q_desc": 0}
        prob = 0
        while prob < 300:
            pq = []
            for _ in range(n):
                w = sorted([rng.randint(0, 20) for _ in range(3)], reverse=True)
                if sum(w) == 0: w[0] = 1
                s = sum(w); pq.append((Fr(w[1], s), Fr(w[2], s)))
            if sum(p + q for p, q in pq) <= 1:
                continue
            prob += 1
            al = [p + q for p, q in pq]
            ordenes = {"natural": list(range(n)),
                       "alpha_desc": sorted(range(n), key=lambda i: -al[i]),
                       "alpha_asc": sorted(range(n), key=lambda i: al[i]),
                       "q_desc": sorted(range(n), key=lambda i: -pq[i][1])}
            for k, o in ordenes.items():
                res[k] += not factible(pq, o)
        print(f"n={n}: fallas por orden {res} (de 300)", flush=True)
