"""Cerca de p = 1/2: empates de orden 0 y 1.

Clase de orden 0: misma longitud L y mismo conjunto de bordes (en p = 1/2 la
ley de W depende solo de eso). Perfil: bordes + cantidad de unos en el patron
y en cada borde (determina la ley para todo p). Dentro de una clase, la
derivada de Win(X > Y) en p = 1/2 es g(X) - g(Y) (potencial). Se calcula
g(X) - g(Y_ref) resolviendo la cadena producto y su derivada (float64).
Si dos perfiles distintos de una clase tienen el mismo g, hay empate de orden 1.
"""
import sys, itertools
import numpy as np
from collections import defaultdict
from carrera import kmp_table


def bordes(s):
    L = len(s)
    return tuple(b for b in range(1, L) if s[:b] == s[L - b:])


def perfil(s):
    bs = bordes(s)
    return (len(s), bs, sum(s), tuple(sum(s[:b]) for b in bs))


def win_y_derivada(X, Y, p=0.5):
    LX, LY = len(X), len(Y)
    nx, ny = kmp_table(X), kmp_table(Y)
    n = LX * LY
    Q = np.zeros((n, n)); dQ = np.zeros((n, n))
    r = np.zeros(n); dr = np.zeros(n)
    pr = {0: 1 - p, 1: p}; dpr = {0: -1.0, 1: 1.0}
    for i in range(LX):
        for j in range(LY):
            s = i * LY + j
            for c1 in (0, 1):
                for c2 in (0, 1):
                    w = pr[c1] * pr[c2]
                    dw = dpr[c1] * pr[c2] + pr[c1] * dpr[c2]
                    a, b = nx[i, c1], ny[j, c2]
                    if a == LX and b == LY:
                        r[s] += 0.5 * w; dr[s] += 0.5 * dw
                    elif a == LX:
                        r[s] += w; dr[s] += dw
                    elif b == LY:
                        pass
                    else:
                        t = a * LY + b
                        Q[s, t] += w; dQ[s, t] += dw
    I = np.eye(n)
    x = np.linalg.solve(I - Q, r)
    dx = np.linalg.solve(I - Q, dQ @ x + dr)
    return x[0], dx[0]


if __name__ == "__main__":
    Lmax = int(sys.argv[1])
    tot_clases = tot_empates = 0
    minrel = np.inf
    for L in range(2, Lmax + 1):
        clases = defaultdict(dict)
        for s in itertools.product((0, 1), repeat=L):
            pf = perfil(s)
            clases[pf[1]].setdefault(pf, s)
        for bs, perf in clases.items():
            reps = list(perf.values())
            if len(reps) < 2:
                continue
            tot_clases += 1
            Y = reps[0]
            gs = []
            for X in reps:
                w, dw = win_y_derivada(X, Y)
                assert abs(w - 0.5) < 1e-9, (X, Y, w)
                gs.append(dw)
            gs = np.array(gs)
            orden = np.sort(gs)
            dif = np.diff(orden)
            escala = max(1e-300, np.abs(gs).max())
            m = dif.min() if len(dif) else np.inf
            minrel = min(minrel, m)
            empates = int((dif < 1e-9).sum())
            tot_empates += empates
            if empates:
                print(f"L={L} bordes={bs} perfiles={len(reps)} EMPATES={empates}")
                for i in np.nonzero(dif < 1e-9)[0]:
                    a = np.nonzero(gs == orden[i])[0][0]; b = np.nonzero(gs == orden[i + 1])[0][0]
                    print("   ", "".join(map(str, reps[a])), "".join(map(str, reps[b])), orden[i], orden[i + 1])
        print(f"L={L}: clases con >=2 perfiles hasta ahora {tot_clases}, empates {tot_empates}, min |dg| {minrel:.3e}", flush=True)
