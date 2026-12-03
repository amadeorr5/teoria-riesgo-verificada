"""exp05: certificados exactos con soporte arbitrario (racional) y conjunto KS de cardinales (M = probabilidades sobre los K con
|K| en KS; KS = {1..n} es M = todo 2^[n]).
min_X max_{k in KS} E c_k(X) = max_{lambda en el simplex de KS} min_X E sum_k lambda_k c_k(X) (minimax de LP).
Certificado de cota inferior: lambda y phi con sum_i phi(x_i) <= sum_k lambda_k c_k(x) en la grilla (o sólo en sum x = c, para las JM).
Certificado de cota superior: un acoplamiento intercambiable explícito (pesos por órbita) y su valor max_k E c_k, exacto."""
import itertools
from fractions import Fraction as Fr
from math import comb
import numpy as np
from scipy.optimize import linprog

def ck(x, k, f):
    return sum(f(sum(x[i] for i in K)) for K in itertools.combinations(range(len(x)), k)) / comb(len(x), k)

def caso(n, vals, p, f, KS, solo_jm, den=5040):
    vals = [Fr(v) for v in vals]; p = [Fr(v) for v in p]; m = len(vals)
    c = n * sum(a * b for a, b in zip(vals, p))
    orbs = [o for o in itertools.combinations_with_replacement(range(m), n) if (not solo_jm) or sum(vals[i] for i in o) == c]
    C = {(o, k): ck([vals[i] for i in o], k, f) for o in orbs for k in KS}
    N = len(orbs)
    A_eq = [[float(Fr(o.count(a), n)) for o in orbs] + [0] for a in range(m)]
    A_ub = [[float(C[o, k]) for o in orbs] + [-1] for k in KS]
    r = linprog([0] * N + [1], A_ub=A_ub, b_ub=[0] * len(KS), A_eq=A_eq, b_eq=[float(x) for x in p],
                bounds=[(0, None)] * N + [(None, None)], method='highs')
    # primal exacto: soporte de la solución, resolver el sistema exacto (mínimos cuadrados no hace falta: se redondea y se verifica)
    w = {o: Fr(x).limit_denominator(den) for o, x in zip(orbs, r.x[:N]) if x > 1e-10}
    tot = sum(w.values())
    margs_ok = all(sum(wo * Fr(o.count(a), n) for o, wo in w.items()) == p[a] for a in range(m))
    vP = max(sum(wo * C[o, k] for o, wo in w.items()) for k in KS)
    lam = [Fr(-x).limit_denominator(den) for x in r.ineqlin.marginals]
    s = sum(lam); lam = [l / s for l in lam]
    # potencial: max n sum p phi s.a. sum phi(x_i) <= sum lam_k c_k(x) en la grilla (o las JM)
    pts = [x for x in itertools.product(range(m), repeat=n) if (not solo_jm) or sum(vals[i] for i in x) == c]
    A = np.zeros((len(pts), m)); b = np.zeros(len(pts)); cost = {}
    for t, x in enumerate(pts):
        for a in x: A[t, a] += 1
        cost[x] = sum(l * ck([vals[i] for i in x], k, f) for l, k in zip(lam, KS)); b[t] = float(cost[x])
    rr = linprog([-float(n * q) for q in p], A_ub=A, b_ub=b, bounds=[(None, None)] * m, method='highs')
    phi = [Fr(v).limit_denominator(den) for v in rr.x]
    hol = min(cost[x] - sum(phi[a] for a in x) for x in pts)
    vD = n * sum(q * ph for q, ph in zip(p, phi))
    return dict(vP=vP, w=w, margs_ok=margs_ok and tot == 1, lam=lam, phi=phi, hol=hol, vD=vD, ok=(margs_ok and hol >= 0 and vD == vP))

def informe(nombre, n, vals, p, f, KS):
    A = caso(n, vals, p, f, KS, False); J = caso(n, vals, p, f, KS, True)
    print(f"== {nombre}: n={n}, soporte={vals}, p={[str(Fr(x)) for x in p]}, KS={KS}")
    for tag, R in (("todos", A), ("JM", J)):
        print(f"  [{tag}] valor {R['vP']} ({float(R['vP']):.6f}); acoplamiento {{{', '.join(f'{o}:{x}' for o, x in R['w'].items())}}} marginales_ok={R['margs_ok']}")
        print(f"        dual: lambda={[str(x) for x in R['lam']]}, phi={[str(x) for x in R['phi']]}, holgura min={R['hol']}, n E phi={R['vD']} -> {'CERTIFICADO' if R['ok'] else 'FALLA'}")
    print(f"  {'BRECHA ' + str(J['vP'] - A['vP']) + ': ninguna JM es optima' if A['ok'] and J['ok'] and A['vP'] < J['vP'] else 'sin brecha o sin certificar'}", flush=True)

if __name__ == "__main__":
    informe("f = 3^x (estrictamente convexa, suave)", 4, [0, 1, 2, 3], [Fr(1, 4)] * 4, lambda x: Fr(3) ** int(x), [3])
    informe("f = 2^x", 3, [-2, -1, 0, 1, 2], [Fr(1, 5)] * 5, lambda x: Fr(2) ** int(x), [2])
    informe("f = 3^x", 3, [-2, -1, 0, 1, 2], [Fr(1, 5)] * 5, lambda x: Fr(3) ** int(x), [2])
    informe("f = |x|, M = todo 2^[n]", 3, [-1, 0, 2], [Fr(1, 3)] * 3, lambda x: abs(x), [1, 2, 3])
    informe("f = (x-1/2)_+, M = todo 2^[n]", 3, [-1, 0, 2], [Fr(1, 3)] * 3, lambda x: max(Fr(0), x - Fr(1, 2)), [1, 2, 3])
    informe("f = (x-3/2)_+, M = todo 2^[n]", 4, [Fr(-3, 2), Fr(-1, 2), Fr(1, 2), Fr(3, 2)], [Fr(1, 4)] * 4, lambda x: max(Fr(0), x - Fr(3, 2)), [1, 2, 3, 4])
    informe("f = x^2, M = todo 2^[n] (control, Teorema 5)", 3, [-1, 0, 2], [Fr(1, 3)] * 3, lambda x: x * x, [1, 2, 3])
