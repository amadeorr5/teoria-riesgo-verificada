"""Ventanas de ciclos en la familia (C corto, 1^n, 1^a 0 1^b) hacia p -> 1.
Grilla fina de p; en cada p se marca si hay algun ciclo con A = 1^n,
B = 1^a 0 1^b (a + b = n - 1) y C de longitud <= LC (cualquier orientacion).
"""
import sys, time
import numpy as np
from carrera import Familia, todos

nmax = int(sys.argv[1]); LC = int(sys.argv[2]); T0 = int(sys.argv[3])
p0, p1, dp = (float(x) for x in sys.argv[4].split(","))
cortos = todos(LC)
largos = []
idx = {}
for n in range(2, nmax + 1):
    A = (1,) * n
    Bs = [(1,) * a + (0,) + (1,) * (n - 1 - a) for a in range(n)]
    largos.append((n, A, Bs))
pats = list(dict.fromkeys(cortos + [A for _, A, _ in largos] + [b for _, _, Bs in largos for b in Bs]))
pos = {t: i for i, t in enumerate(pats)}
F = Familia(pats)
s = lambda t: "".join(map(str, t))
ic = np.array([pos[c] for c in cortos])
t0 = time.time()
for p in np.arange(p0, p1, dp):
    M = F.win(p, T0)
    W = M > 0.5 + 1e-11
    hits = []
    for n, A, Bs in largos:
        ia = pos[A]
        for B in Bs:
            ib = pos[B]
            # A->B->C->A  o  B->A->C->B
            if W[ia, ib]:
                ok = W[ib, ic] & W[ic, ia]
            elif W[ib, ia]:
                ok = W[ia, ic] & W[ic, ib]
            else:
                continue
            for k in np.nonzero(ok)[0]:
                c = cortos[k]
                orden = (A, B, c) if W[ia, ib] else (B, A, c)
                hits.append(">".join(s(x) for x in orden))
    print(f"p={p:.5f} n_ciclos={len(hits)} {' ; '.join(hits[:4])}", flush=True)
print("tiempo", time.time() - t0)
