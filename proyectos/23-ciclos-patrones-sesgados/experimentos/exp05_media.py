"""¿g (derivada de Win en p = 1/2 dentro de una clase) es proporcional a la
derivada de E[W]? E[W] = sum_{b en bordes U {L}} 1/P(prefijo de largo b)."""
import sys, itertools
import numpy as np
from collections import defaultdict
from exp04_orden1 import perfil, win_y_derivada

def dmedia(s):
    L = len(s)
    tot = 0.0
    for b in list(range(1, L)) + [L]:
        if b == L or s[:b] == s[L - b:]:
            m = sum(s[:b])
            tot += 2.0 ** (b + 1) * (b - 2 * m)
    return tot

for L in range(3, int(sys.argv[1]) + 1):
    clases = defaultdict(dict)
    for s in itertools.product((0, 1), repeat=L):
        pf = perfil(s)
        clases[pf[1]].setdefault(pf, s)
    peor = 0.0
    for bs, perf in clases.items():
        reps = list(perf.values())
        if len(reps) < 3:
            continue
        Y = reps[0]
        g = np.array([win_y_derivada(X, Y)[1] for X in reps])
        d = np.array([dmedia(X) - dmedia(Y) for X in reps])
        # ajuste g = c d
        c = (g @ d) / (d @ d)
        res = np.abs(g - c * d).max() / max(1e-300, np.abs(g).max())
        peor = max(peor, res)
    print(f"L={L}: residuo relativo maximo de g ~ c*dE[W] = {peor:.2e}", flush=True)
