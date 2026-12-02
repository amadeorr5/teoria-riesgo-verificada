"""Certificado EXACTO de que SÍ existe la suma mínima en orden convexo.

Datos: un acoplamiento racional pi* y, para cada k = 0..N, potenciales u^k con
  sum_i u^k_i(x_i) <= (x_1+...+x_n - k)_+   en toda la grilla           (factibilidad dual)
  E_{pi*}(S - k)_+ <= sum_i sum_v u^k_i(v) F_i(v)                          (optimalidad)
Por dualidad débil, E_pi(S-k)_+ >= sum f u^k >= E_{pi*}(S-k)_+ para todo acoplamiento pi y todo k.
Para sumas enteras con igual media, eso da pi* <=cx pi (lema de las stop-loss).

Los potenciales se obtienen exactos por holgura complementaria: igualdad en el soporte de pi*.
"""
import itertools
from fractions import Fraction as Fr
import numpy as np
from scipy import optimize
from lp_comun import armar, gap
from certificado import _resolver_exacto, _rac


def acople_minimo_exacto(margs):
    margs = [[Fr(v) for v in m] for m in margs]
    t, mk, w, x = gap(margs)
    assert t < 1e-9, f"no parece existir el mínimo (gap {t})"
    puntos, S, A, b = armar(margs)
    sop = [j for j, v in enumerate(x) if v > 1e-12]
    sol = _resolver_exacto(puntos, margs, sop, x)
    assert sol is not None
    return margs, {puntos[j]: s for j, s in zip(sop, sol) if s}


def potenciales_exactos(margs, pi, k):
    """u_i exactos, tight en el soporte de pi, factibles en toda la grilla."""
    puntos, S, A, b = armar(margs)
    c = np.maximum(S - k, 0).astype(float)
    r = optimize.linprog(c, A_eq=A, b_eq=b, bounds=(0, None), method="highs")
    y = r.eqlin.marginals
    sizes = [len(m) for m in margs]
    off = np.cumsum([0] + sizes[:-1])
    nv = sum(sizes)
    # ecuaciones: para x en soporte de pi, sum_i u_i(x_i) = (s-k)_+
    filas = []
    for xx in pi:
        fila = [Fr(0)] * nv
        for i, xi in enumerate(xx):
            fila[off[i] + xi] = Fr(1)
        filas.append(fila + [Fr(max(sum(xx) - k, 0))])
    M = [f[:] for f in filas]
    piv, r_ = [], 0
    for col in range(nv):
        p = next((i for i in range(r_, len(M)) if M[i][col] != 0), None)
        if p is None:
            continue
        M[r_], M[p] = M[p], M[r_]
        inv = 1 / M[r_][col]
        M[r_] = [e * inv for e in M[r_]]
        for i in range(len(M)):
            if i != r_ and M[i][col] != 0:
                f = M[i][col]
                M[i] = [a - f * bb for a, bb in zip(M[i], M[r_])]
        piv.append(col); r_ += 1
    assert all(M[i][-1] == 0 for i in range(r_, len(M))), "sistema inconsistente"
    libres = [cc for cc in range(nv) if cc not in piv]
    u = [Fr(0)] * nv
    for cc in libres:
        u[cc] = _rac(y[cc], 10**4)
    for i, cc in enumerate(piv):
        u[cc] = M[i][-1] - sum(M[i][l] * u[l] for l in libres)
    U = [u[off[i]:off[i] + sizes[i]] for i in range(len(margs))]
    grid = itertools.product(*[range(s) for s in sizes])
    viol = max(sum(U[i][xi] for i, xi in enumerate(xx)) - max(sum(xx) - k, 0) for xx in grid)
    return U, viol


def certificar_existencia(margs):
    margs, pi = acople_minimo_exacto(margs)
    N = sum(len(m) - 1 for m in margs)
    pots = {}
    for k in range(N + 1):
        U, viol = potenciales_exactos(margs, pi, k)
        if viol > 0:
            raise RuntimeError(f"k={k}: potenciales con violación {viol}")
        val = sum(p * max(sum(x) - k, 0) for x, p in pi.items())
        dual = sum(U[i][v] * margs[i][v] for i in range(len(margs)) for v in range(len(margs[i])))
        assert val <= dual, (k, val, dual)
        pots[k] = U
    ley = {}
    for x, p in pi.items():
        ley[sum(x)] = ley.get(sum(x), 0) + p
    return margs, pi, pots, dict(sorted(ley.items()))


if __name__ == "__main__":
    from lp_comun import binom_pmf_frac
    margs = [binom_pmf_frac(m, Fr(p)) for m, p in [(2, "3/10"), (3, "1/2"), (4, "1/5")]]
    margs, pi, pots, ley = certificar_existencia(margs)
    print("acoplamiento con", len(pi), "átomos; ley de la suma mínima:", {k: str(v) for k, v in ley.items()})
    print("potenciales exactos para k = 0..", max(pots))
