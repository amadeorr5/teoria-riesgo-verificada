"""Ventanas de ciclos cerca de p = 1/2 (longitudes <= L), grilla fina en
p in (1/2, pmax]. Para cada ventana (corrida de puntos con ciclo) informa el
rango de p, la cantidad de ciclos y un ejemplo con la menor longitud maxima."""
import sys
import numpy as np
from carrera import Familia, todos

L = int(sys.argv[1]); T0 = int(sys.argv[2]); pmax = float(sys.argv[3]); dp = float(sys.argv[4])
pats = todos(L)
F = Familia(pats)
print(f"L<={L}: ventanas con ciclo en (0.5, {pmax}], paso {dp}", flush=True)
lens = np.array([len(s) for s in pats])
s = lambda t: "".join(map(str, t))
ventanas = []; actual = None
for p in np.arange(0.5 + dp, pmax, dp):
    M = F.win(p, T0)
    W = (M > 0.5 + 1e-12).astype(np.int64)
    W2 = W @ W
    C = (W2 * W.T)              # C[i,j] = # k con i->k->j y j->i
    idx = np.argwhere(C > 0)
    if len(idx):
        mejor = None
        for i, j in idx:
            ks = np.nonzero(W[i] & W[:, j])[0]
            for k in ks:
                m = max(lens[i], lens[j], lens[k])
                if mejor is None or m < mejor[0]:
                    mejor = (m, f"{s(pats[i])}>{s(pats[k])}>{s(pats[j])}>{s(pats[i])}")
        n = int(np.trace(W2 @ W)) // 3
        if actual is None:
            actual = [p, p, n, mejor]
        else:
            actual[1] = p; actual[2] = max(actual[2], n)
            if mejor[0] < actual[3][0]: actual[3] = mejor
    elif actual is not None:
        ventanas.append(actual)
        a_, b_, n_, (m_, ej_) = actual
        print(f"  p in [{a_:.6f}, {b_:.6f}]  eps_min = {a_ - 0.5:.2e}  ciclos<= {n_}  long. max min = {m_}  ej: {ej_}", flush=True)
        actual = None
if actual is not None:
    ventanas.append(actual)
    print(f"  (ventana abierta al final) p desde {actual[0]:.6f}", flush=True)
print(f"L<={L}, p in (0.5, {pmax}], paso {dp}: {len(ventanas)} ventanas")
