"""Intento 64: ¿las mínimas en orden convexo tienen la forma cola + cuerpo de Jakobsons–Han–Wang (2016)?

Forma JHW discreta, con c = mín del soporte de la ley mínima S* (única) y umbrales enteros b_i <= a_i:
  cuerpo: puntos con S en {c, c+1} y b_i <= x_i <= a_i para todo i;
  cola:   puntos con S >= c+2, con exactamente un i "grande" (x_i >= a_i) y los demás "chicos" (x_j <= b_j).
Se pregunta si hay un acoplamiento MÍNIMO (E(S-k)_+ = φ_k para todo k) soportado en cuerpo ∪ cola, para
algún vector de umbrales (búsqueda exhaustiva).  LP HiGHS en flotante; tolerancia 1e-9 en las igualdades φ_k.
Uso: exp91_jhw_forma.py L n N semilla [D]   (familias al azar no crecientes con denominador D, adelgazadas hacia 0 con peso j/4; región T > 1)"""
import sys, random, itertools
import numpy as np
from fractions import Fraction as Fr
from scipy import optimize
from lp_comun import armar, mk_todos
from exp85_L4_lp import pmf_dec, media, T

def minimo(margs):
    pts, S, A, b = armar(margs); mk = mk_todos(margs, A, b, S)
    return pts, S, A, b, mk

def factible(pts, S, A, b, mk, ok):
    idx = [j for j in range(len(pts)) if ok[j]]
    if not idx: return False
    Aeq = [A[:, idx]]; beq = [b]
    for k, v in mk.items():
        Aeq.append(np.maximum(S[idx] - k, 0).astype(float)[None, :]); beq.append(np.array([v]))
    r = optimize.linprog(np.zeros(len(idx)), A_eq=np.vstack(Aeq), b_eq=np.concatenate(beq), bounds=(0, None), method="highs")
    return r.status == 0

def forma_jhw(margs, L):
    pts, S, A, b, mk = minimo(margs)
    # ley mínima: un acoplamiento mínimo cualquiera (si no existe, devolver None)
    if not factible(pts, S, A, b, mk, [True] * len(pts)): return None, None
    # c = mínimo valor de S posible entre acoplamientos mínimos = el de la ley (única)
    for c in range(int(S.max()) + 1):
        if not factible(pts, S, A, b, mk, [s >= c + 1 for s in S]): break
    n = len(margs); M = [len(m) - 1 for m in margs]
    pares = [[(bb, aa) for bb in range(M[i] + 1) for aa in range(bb, M[i] + 1)] for i in range(n)]
    for th in itertools.product(*pares):
        ok = []
        for x, s in zip(pts, S):
            if s in (c, c + 1): ok.append(all(th[i][0] <= x[i] <= th[i][1] for i in range(n)))
            elif s >= c + 2:
                gr = [i for i in range(n) if x[i] >= th[i][1]]
                ok.append(len(gr) == 1 and all(x[j] <= th[j][0] for j in range(n) if j != gr[0]))
            else: ok.append(False)
        if factible(pts, S, A, b, mk, ok): return c, th
    return c, False

if __name__ == "__main__":
    L, n, N, sem = map(int, sys.argv[1:5]); D = int(sys.argv[5]) if len(sys.argv) > 5 else 12
    rnd = random.Random(sem); cnt = {"sin_cola": 0, "jhw": 0, "NO": 0, "sin_minimo": 0}; vistos = 0
    while vistos < N:
        margs = []
        for _ in range(n):           # adelgazar hacia 0 (mezcla con δ_0, sigue no creciente) para que aparezca la cola
            m = pmf_dec(rnd, L, D); lam = Fr(rnd.randint(1, 4), 4)
            margs.append([lam * x + (1 - lam) * (1 if v == 0 else 0) for v, x in enumerate(m)])
        if not T(margs) > 1: continue
        vistos += 1
        c, th = forma_jhw(margs, L)
        if th is None: cnt["sin_minimo"] += 1; print("SIN MINIMO", [[str(p) for p in m] for m in margs], flush=True); continue
        pts, S, A, b, mk = minimo(margs)
        sin_cola = factible(pts, S, A, b, mk, [s in (c, c + 1) for s in S])
        if sin_cola: cnt["sin_cola"] += 1
        elif th: cnt["jhw"] += 1
        else:
            cnt["NO"] += 1
            print("NO JHW c=%d mu=%.3f" % (c, float(media(margs))), [[str(p) for p in m] for m in margs], flush=True)
    print("L=%d n=%d: %d familias con T>1: %s" % (L, n, vistos, cnt), flush=True)
