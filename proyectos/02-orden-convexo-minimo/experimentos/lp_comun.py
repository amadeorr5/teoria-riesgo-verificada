"""Funciones comunes de los experimentos del Proyecto 02 (orden convexo mínimo).

Notación:
  margs  lista de pmf (listas de float o Fraction) con soporte {0, ..., len-1}
  puntos grilla producto de los soportes
  m_k    min E(S-k)_+ sobre todos los acoplamientos con esas marginales
  gap    t* = min_pi max_k [E_pi(S-k)_+ - m_k] >= 0; existe mínimo en orden convexo <=> t* = 0
"""
import itertools
from fractions import Fraction
import numpy as np
from scipy import optimize


def binom_pmf_frac(m, p):
    """pmf exacta de Bin(m, p) con p Fraction."""
    from math import comb
    return [comb(m, j) * p**j * (1 - p) ** (m - j) for j in range(m + 1)]


def armar(margs):
    sops = [range(len(m)) for m in margs]
    puntos = list(itertools.product(*sops))
    S = np.array([sum(x) for x in puntos])
    filas, b = [], []
    for i, m in enumerate(margs):
        for v in range(len(m)):
            filas.append([1.0 if x[i] == v else 0.0 for x in puntos])
            b.append(float(m[v]))
    return puntos, S, np.array(filas), np.array(b)


def mk_todos(margs, A=None, b=None, S=None):
    if A is None:
        _, S, A, b = armar(margs)
    out = {}
    for k in range(int(S.max()) + 1):
        c = np.maximum(S - k, 0).astype(float)
        r = optimize.linprog(c, A_eq=A, b_eq=b, bounds=(0, None), method="highs")
        assert r.status == 0, r.message
        out[k] = r.fun
    return out


def gap(margs):
    """Devuelve (t*, m_k, pesos w_k del dual, acoplamiento que alcanza t*)."""
    puntos, S, A, b = armar(margs)
    mk = mk_todos(margs, A, b, S)
    ks = list(mk)
    nvar = len(puntos)
    # variables: pi (nvar), t (1, libre)
    c = np.zeros(nvar + 1); c[-1] = 1.0
    Aub = np.array([np.append(np.maximum(S - k, 0).astype(float), -1.0) for k in ks])
    bub = np.array([mk[k] for k in ks])
    Aeq = np.hstack([A, np.zeros((A.shape[0], 1))])
    bounds = [(0, None)] * nvar + [(None, None)]
    r = optimize.linprog(c, A_ub=Aub, b_ub=bub, A_eq=Aeq, b_eq=b, bounds=bounds, method="highs")
    assert r.status == 0, r.message
    w = -np.array(r.ineqlin.marginals)  # >= 0, suman 1
    return r.fun, mk, dict(zip(ks, w)), r.x[:nvar]
