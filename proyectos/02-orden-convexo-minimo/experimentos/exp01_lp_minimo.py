"""Experimento 01: ¿existe un mínimo en orden convexo para S = X1+X2+X3 con marginales enteras dadas?

Para sumas enteras con media fija, S0 <=cx S  <=>  E(S0-k)+ <= E(S-k)+ para todo k entero.
Existe mínimo  <=>  un mismo acoplamiento alcanza a la vez m_k = min E(S-k)+ para todo k.
Procedimiento:
  1. para cada k, LP: m_k = min sum_x pi(x) (x1+x2+x3-k)+  s.a. marginales;
  2. LP de factibilidad: existe pi con marginales y E(S-k)+ <= m_k + tol para todo k.
Marginales con soporte finito (binomial) son exactas; Poisson y BN se truncan (la masa
truncada se agrega al último átomo), así que esos casos son EXPLORATORIOS.

Uso: ../../../.venv/Scripts/python exp01_lp_minimo.py
"""
import itertools, json, pathlib
import numpy as np
from scipy import optimize, stats

TOL = 1e-9


def trunc(pmf, K):
    p = np.array([pmf(k) for k in range(K + 1)], float)
    p[-1] += max(0.0, 1.0 - p.sum())
    return p / p.sum()


def minimo_convexo(margs):
    sops = [range(len(m)) for m in margs]
    puntos = list(itertools.product(*sops))
    S = np.array([sum(x) for x in puntos])
    nvar = len(puntos)
    # restricciones de marginales
    filas, b = [], []
    for i, m in enumerate(margs):
        for v in range(len(m)):
            filas.append([1.0 if x[i] == v else 0.0 for x in puntos])
            b.append(m[v])
    A = np.array(filas); b = np.array(b)
    kmax = int(S.max())
    mk = {}
    for k in range(kmax + 1):
        c = np.maximum(S - k, 0).astype(float)
        r = optimize.linprog(c, A_eq=A, b_eq=b, bounds=(0, None), method="highs")
        mk[k] = r.fun
    # factibilidad conjunta: minimizamos la suma de excesos sobre m_k
    Aub = np.array([np.maximum(S - k, 0).astype(float) for k in mk])
    bub = np.array([mk[k] + TOL for k in mk])
    r = optimize.linprog(np.zeros(nvar), A_ub=Aub, b_ub=bub, A_eq=A, b_eq=b, bounds=(0, None), method="highs")
    existe = r.status == 0
    out = {"existe_minimo": bool(existe), "media": float(sum(np.dot(np.arange(len(m)), m) for m in margs))}
    if existe:
        pS = {}
        for x, w in zip(puntos, r.x):
            if w > 1e-12:
                pS[sum(x)] = pS.get(sum(x), 0) + w
        out["ley_suma_minima"] = {int(s): round(w, 6) for s, w in sorted(pS.items())}
    else:
        # cuánto se pierde: menor exceso total alcanzable
        r2 = optimize.linprog(np.concatenate([np.zeros(nvar), np.ones(len(mk))]), A_ub=np.hstack([Aub, -np.eye(len(mk))]), b_ub=np.array([mk[k] for k in mk]),
                              A_eq=np.hstack([A, np.zeros((A.shape[0], len(mk)))]), b_eq=b,
                              bounds=[(0, None)] * (nvar + len(mk)), method="highs")
        out["exceso_minimo_total"] = float(r2.fun)
    return out


casos = {}
# 1) control: tres Bernoulli(1/2) -> debe existir (soporte {1,2})
casos["3 x Bernoulli(0.5)"] = [stats.bernoulli(0.5).pmf(range(2))] * 3
# 2) binomiales homogéneas y heterogéneas (exactas)
for m, p in [(2, 0.3), (3, 0.5), (4, 0.2)]:
    casos[f"3 x Bin({m},{p})"] = [stats.binom(m, p).pmf(range(m + 1))] * 3
casos["Bin(2,0.3)+Bin(3,0.5)+Bin(4,0.2)"] = [stats.binom(m, p).pmf(range(m + 1)) for m, p in [(2, .3), (3, .5), (4, .2)]]
casos["Bin(1,0.9)+Bin(3,0.1)+Bin(5,0.5)"] = [stats.binom(m, p).pmf(range(m + 1)) for m, p in [(1, .9), (3, .1), (5, .5)]]
# 3) Poisson y BN truncadas (exploratorio)
K = 9
for lams in [(0.5, 0.5, 0.5), (1, 1, 1), (0.3, 1.2, 2.0), (2, 2, 2)]:
    casos[f"Poisson{lams} trunc K={K}"] = [trunc(stats.poisson(l).pmf, K) for l in lams]
for (r, q) in [(1, 0.5), (2, 0.6)]:
    casos[f"3 x BN(r={r},p={q}) trunc K={K}"] = [trunc(stats.nbinom(r, q).pmf, K)] * 3

res = {}
for nombre, margs in casos.items():
    res[nombre] = minimo_convexo(margs)
    print(f"{nombre:42s} -> {res[nombre]}")
pathlib.Path("exp01_resultados.json").write_text(json.dumps(res, indent=2), encoding="utf-8")
