"""Experimento 08: conjetura C3 (pmf decrecientes heterogéneas) y su forma explícita.

Para pmf no crecientes f_i en {0..L_i} se prueba:
 (a) m_k = psi(k) := max{ sum_i E(X_i - k)_+ , (mu - k)_+ } para todo k entero   (cota del Lema, sin cola inferior)
 (b) existe UN acoplamiento que alcanza psi en todo k (o sea, el mínimo existe y su ley es explícita)
 (c) forma estructurada: con t* = min{k : sum_i E min(X_i, k) <= k},
       - en {X_i > t*} las demás valen 0  (colas superiores excluyentes)
       - si todas son <= t*, la suma está en {t*-1, t*}
     ¿hay un acoplamiento factible con esa forma?
Todo en aritmética exacta para (a),(b): se compara contra el LP y se certifica con certificado_existencia.

Uso: ../../../.venv/Scripts/python exp08_decrecientes.py [N] [n] [Lmax] [semilla]
"""
import itertools, json, random, sys, time
from fractions import Fraction as Fr
import numpy as np
from scipy import optimize
from lp_comun import armar, gap
from certificado_existencia import certificar_existencia
import os
CERT = os.environ.get('CERT', '1') == '1'

N = int(sys.argv[1]) if len(sys.argv) > 1 else 200
n = int(sys.argv[2]) if len(sys.argv) > 2 else 3
LMAX = int(sys.argv[3]) if len(sys.argv) > 3 else 6
rng = random.Random(int(sys.argv[4]) if len(sys.argv) > 4 else 8)


def norm(w):
    s = sum(w)
    return [Fr(x, s) for x in w]


def decreciente(L):
    tipo = rng.choice(["azar", "geom", "pico0", "plana"])
    if tipo == "azar":
        w = sorted((rng.randint(1, 40) for _ in range(L + 1)), reverse=True)
    elif tipo == "geom":
        r = rng.choice([1, 2, 3, 5])
        q = rng.choice([1, 2, 3])
        w = [(r + q) ** (L - j) * r ** j for j in range(L + 1)]  # razon r/(r+q)
    elif tipo == "pico0":
        w = [rng.choice([5, 20, 100])] + [1] * L
    else:
        m = rng.randint(1, L)
        w = [2] * m + [1] * (L + 1 - m)
    return norm(w)


def sl(f, k):
    return sum(p * max(v - k, 0) for v, p in enumerate(f))


def psi(margs, k):
    mu = sum(sl(f, 0) for f in margs)
    return max(sum(sl(f, k) for f in margs), max(mu - k, 0))


def tstar(margs):
    k = 1
    while sum(sum(p * min(v, k) for v, p in enumerate(f)) for f in margs) > k:
        k += 1
    return k


def estructurado(margs):
    """LP de factibilidad con la forma (c)."""
    t = tstar(margs)
    puntos, S, A, b = armar(margs)
    ok = []
    for x in puntos:
        grandes = [i for i, xi in enumerate(x) if xi > t]
        if grandes:
            ok.append(len(grandes) == 1 and all(xj == 0 for j, xj in enumerate(x) if j != grandes[0]))
        else:
            ok.append(sum(x) in (t - 1, t))
    ok = np.array(ok)
    A2 = A[:, ok]
    if A2.shape[1] == 0:
        return t, False
    r = optimize.linprog(np.zeros(A2.shape[1]), A_eq=A2, b_eq=b, bounds=(0, None), method="highs")
    return t, r.status == 0


if __name__ == "__main__":
    t0 = time.time()
    res = {"a_falla": [], "b_falla": [], "c_falla": [], "probados": 0}
    for it in range(N):
        Ls = [rng.randint(2, LMAX) for _ in range(n)]
        margs = [decreciente(L) for L in Ls]
        res["probados"] += 1
        tg, mk, w, x = gap(margs)
        puntos, S, A, bb = armar(margs)
        Kmax = sum(Ls)
        a_ok = True
        for k in mk:
            if abs(mk[k] - float(psi(margs, k))) > 1e-8:
                a_ok = False
                break
        if not a_ok:
            res["a_falla"].append([[str(p) for p in f] for f in margs])
        if tg > 1e-8:
            res["b_falla"].append([[str(p) for p in f] for f in margs])
        t, c_ok = estructurado(margs)
        if CERT and tg <= 1e-8:
            try:
                certificar_existencia(margs)
                res["certificados_exactos"] = res.get("certificados_exactos", 0) + 1
            except Exception as e:
                res.setdefault("cert_falla", []).append(str(e)[:80])
        if not c_ok:
            res["c_falla"].append({"t": t, "margs": [[str(p) for p in f] for f in margs]})
        if (it + 1) % 50 == 0:
            print(f"{it+1}: fallas a={len(res['a_falla'])} b={len(res['b_falla'])} c={len(res['c_falla'])} ({time.time()-t0:.0f}s)", flush=True)
    print("FIN", {k: (len(v) if isinstance(v, list) else v) for k, v in res.items()}, flush=True)
    with open(f"exp08_resultados_n{n}.json", "w", encoding="utf-8") as fh:
        json.dump(res, fh, indent=1)
