"""Experimento 34 (intento 12b): Lema P para CUALQUIER beta.
beta = conjunto aleatorio {i : X_i = 2} con |beta| en {g, g+1} y P(i in beta) = q_i (no necesariamente arcos).
Se busca pi subset de beta^c con P(i in pi) = p_i y |pi| + 2|beta| in {c, c+1}.
Para beta fijo, por Hoffman/Gale es factible sii para todo J:
  (U) P_J <= E min(|J minus beta|, c + 1 - 2|beta|)      (L) P_J >= E (c - 2|beta| - |J^c minus beta|)_+
Para que valga para TODO beta: peor caso de cada lado por LP sobre las leyes de beta."""
import itertools, random, sys, math
import numpy as np
from scipy import optimize
rng = random.Random(int(sys.argv[1]) if len(sys.argv) > 1 else 5)
def dec():
    t = rng.random()
    if t < 0.5: w = sorted((rng.randint(1, 40) for _ in range(3)), reverse=True)
    else:
        a = rng.randint(1, 10); b = rng.randint(1, a); cc = rng.randint(1, b); w = [a, b, cc]
    s = sum(w); return [x / s for x in w]
def peor(ms):
    n = len(ms); p = [m[1] for m in ms]; q = [m[2] for m in ms]
    Q = sum(q); P = sum(p); g = math.floor(Q); c = math.floor(P + 2 * Q)
    subs = [b for k in (g, g + 1) for b in itertools.combinations(range(n), k)]
    Aeq = [[1.0 if i in b else 0 for b in subs] for i in range(n)] + [[1.0] * len(subs)]
    beq = q + [1.0]
    peor_holgura = 1e9; donde = None
    for mJ in range(1, n + 1):
        for J in itertools.combinations(range(n), mJ):
            Js = set(J); PJ = sum(p[i] for i in J)
            fU = [min(len(Js - set(b)), c + 1 - 2 * len(b)) for b in subs]
            r = optimize.linprog(fU, A_eq=Aeq, b_eq=beq, bounds=(0, None), method="highs")
            if r.status != 0: return None
            h = r.fun - PJ
            if h < peor_holgura: peor_holgura, donde = h, ("U", J)
            fL = [-max(c - 2 * len(b) - len(set(range(n)) - Js - set(b)), 0) for b in subs]
            r = optimize.linprog(fL, A_eq=Aeq, b_eq=beq, bounds=(0, None), method="highs")
            h = PJ + r.fun
            if h < peor_holgura: peor_holgura, donde = h, ("L", J)
    return peor_holgura, donde
tab = {"ok": 0, "falla": 0}; ej = []
for it in range(int(sys.argv[2]) if len(sys.argv) > 2 else 150):
    n = rng.randint(2, 7); ms = [dec() for _ in range(n)]
    if sum(1 - m[0] for m in ms) <= 1: continue
    res = peor(ms)
    if res is None: continue
    if res[0] < -1e-9:
        tab["falla"] += 1
        if len(ej) < 3: ej.append(([[round(v, 3) for v in m] for m in ms], res))
    else: tab["ok"] += 1
print(tab, ej)
