"""Certificado EXACTO (racional) de que NO existe mínimo en orden convexo.

Idea. Si S0 fuera mínimo, para cada k y cada acoplamiento pi_k: E(S0-k)_+ <= E_{pi_k}(S-k)_+.
Con pesos w_k >= 0 y potenciales u_i que cumplan  sum_i u_i(x_i) <= g(x) := sum_k w_k (x1+...+xn-k)_+
en toda la grilla, para CUALQUIER acoplamiento pi vale  E_pi g >= L := sum_i sum_v u_i(v) F_i(v).
Si además  U := sum_k w_k E_{pi_k}(S-k)_+ < L, ningún S0 puede ser mínimo (tendría E g(S0) <= U < L).
Todo se verifica con Fraction: es un chequeo finito, apto para reproducir en Lean.
"""
import itertools
from fractions import Fraction as Fr
import numpy as np
from scipy import optimize
from lp_comun import armar, gap


def _rac(x, den=10**6):
    return Fr(x).limit_denominator(den)


def _resolver_exacto(puntos, margs, sop, x_float):
    """Acoplamiento exacto con soporte en `sop` (índices), lo más cerca posible de x_float.
    Gauss-Jordan en Fraction sobre las ecuaciones de marginales; las variables libres toman el
    valor float racionalizado."""
    filas = []
    for i, m in enumerate(margs):
        for v in range(len(m)):
            filas.append(([1 if puntos[j][i] == v else 0 for j in sop], Fr(m[v])))
    nv = len(sop)
    M = [list(map(Fr, a)) + [b] for a, b in filas]
    piv_cols, r = [], 0
    for c in range(nv):
        p = next((i for i in range(r, len(M)) if M[i][c] != 0), None)
        if p is None:
            continue
        M[r], M[p] = M[p], M[r]
        inv = 1 / M[r][c]
        M[r] = [e * inv for e in M[r]]
        for i in range(len(M)):
            if i != r and M[i][c] != 0:
                f = M[i][c]
                M[i] = [a - f * b for a, b in zip(M[i], M[r])]
        piv_cols.append(c); r += 1
    for i in range(r, len(M)):
        if M[i][-1] != 0:
            return None  # inconsistente
    libres = [c for c in range(nv) if c not in piv_cols]
    sol = [Fr(0)] * nv
    for c in libres:
        sol[c] = _rac(x_float[sop[c]])
    for i, c in enumerate(piv_cols):
        sol[c] = M[i][-1] - sum(M[i][l] * sol[l] for l in libres)
    if any(s < 0 for s in sol):
        return None
    return sol


def acoplamiento_k(margs, k):
    """Acoplamiento exacto (racional) que minimiza E(S-k)_+ (vértice de HiGHS hecho exacto)."""
    puntos, S, A, b = armar(margs)
    c = np.maximum(S - k, 0).astype(float)
    r = optimize.linprog(c, A_eq=A, b_eq=b, bounds=(0, None), method="highs")
    sop = [j for j, x in enumerate(r.x) if x > 1e-13]
    sol = _resolver_exacto(puntos, margs, sop, r.x)
    if sol is None:
        raise RuntimeError(f"no pude hacer exacto el acoplamiento para k={k}")
    pi = {puntos[j]: s for j, s in zip(sop, sol)}
    val = sum(p * max(sum(x) - k, 0) for x, p in pi.items())
    return pi, val


def certificar(margs, w_float=None, den=10**6):
    margs = [[Fr(v) for v in m] for m in margs]
    if w_float is None:
        _, _, w_float, _ = gap(margs)
    w = {k: _rac(v, 1000) for k, v in w_float.items() if v > 1e-6}
    puntos, S, A, b = armar(margs)
    g = np.array([sum(float(wk) * max(s - k, 0) for k, wk in w.items()) for s in S])
    r = optimize.linprog(g, A_eq=A, b_eq=b, bounds=(0, None), method="highs")
    y = r.eqlin.marginals
    # potenciales racionales u_i(v)
    u, j = [], 0
    for m in margs:
        u.append([_rac(y[j + v], den) for v in range(len(m))]); j += len(m)
    gex = lambda x: sum(wk * max(sum(x) - k, 0) for k, wk in w.items())
    viol = max(sum(u[i][xi] for i, xi in enumerate(x)) - gex(x) for x in puntos)
    if viol > 0:
        u[0] = [a - viol for a in u[0]]
    L = sum(u[i][v] * margs[i][v] for i in range(len(margs)) for v in range(len(margs[i])))
    pis, U = {}, Fr(0)
    for k, wk in w.items():
        pis[k], val = acoplamiento_k(margs, k)
        U += wk * val
    ok = L > U
    return {"valido": ok, "L": L, "U": U, "margen": L - U, "w": w, "u": u, "pis": pis}


def verificar(margs, cert):
    """Re-chequeo independiente, todo en Fraction."""
    margs = [[Fr(v) for v in m] for m in margs]
    w, u, pis = cert["w"], cert["u"], cert["pis"]
    n = len(margs)
    grid = list(itertools.product(*[range(len(m)) for m in margs]))
    gex = lambda x: sum(wk * max(sum(x) - k, 0) for k, wk in w.items())
    assert all(wk >= 0 for wk in w.values())
    assert all(sum(u[i][x[i]] for i in range(n)) <= gex(x) for x in grid), "dual no factible"
    for k, pi in pis.items():
        assert all(p >= 0 for p in pi.values())
        for i in range(n):
            for v in range(len(margs[i])):
                assert sum(p for x, p in pi.items() if x[i] == v) == margs[i][v], "marginal mal"
    L = sum(u[i][v] * margs[i][v] for i in range(n) for v in range(len(margs[i])))
    U = sum(w[k] * sum(p * max(sum(x) - k, 0) for x, p in pis[k].items()) for k in w)
    assert L > U, "no separa"
    return L - U


if __name__ == "__main__":
    # control: contraejemplo de formal-mathfin, uniformes en {0,0,4}, {0,2,5}, {0,4,6}
    t = Fr(1, 3)
    F1 = [2 * t, 0, 0, 0, t]
    F2 = [t, 0, t, 0, 0, t]
    F3 = [t, 0, 0, 0, t, 0, t]
    c = certificar([F1, F2, F3])
    print("valido:", c["valido"], "margen:", c["margen"], "pesos:", c["w"])
    print("verificacion independiente, margen =", verificar([F1, F2, F3], c))
