"""Intento 59: L = 4 (pmf no crecientes en {0..4}), chequeos baratos por LP antes de generalizar el motor.
 dos  : ¿hay acoplamiento con S en {floor(mu), floor(mu)+1}?  (LP de factibilidad sobre los puntos con esas sumas)
 forma: para T > 1, ¿existe la mínima (gap t* = 0, lp_comun.gap) y qué soporte tiene su suma?
 Marginales racionales con denominador D (pesos enteros no crecientes), así que los casos son exactos;
 el LP es HiGHS en punto flotante, y los fallos se confirman con un LP de holgura (máxima masa en {c, c+1}).
Uso: exp85_L4_lp.py modo n_min n_max casos semilla [L]   (modo: dos | forma | forma2 = forma con marginales adelgazadas hacia 0)"""
import sys, random, itertools
from fractions import Fraction as Fr
import numpy as np
from scipy import optimize
from lp_comun import armar, gap

def pmf_dec(rnd, L, D=60):
    """pmf no creciente en {0..L} con denominador D: incrementos no negativos al azar."""
    while True:
        inc = [rnd.random() ** rnd.choice([0.5, 1, 2, 4]) for _ in range(L + 1)]
        w = [sum(inc[j:]) for j in range(L + 1)]          # no creciente
        tot = sum(w); p = [int(round(D * v / tot)) for v in w]
        p[0] += D - sum(p)
        if all(p[j] >= p[j + 1] for j in range(L)) and min(p) >= 0 and p[0] < D:
            return [Fr(v, D) for v in p]

def media(margs): return sum(v * p for m in margs for v, p in enumerate(m))
def T(margs): return sum(1 - m[0] for m in margs)

def masa_dos_puntos(margs, c):
    """max P(S in {c, c+1}) sobre acoplamientos: = 1 sii existe acoplamiento de dos puntos."""
    puntos, S, A, b = armar(margs)
    cost = -np.array([1.0 if s in (c, c + 1) else 0.0 for s in S])
    r = optimize.linprog(cost, A_eq=A, b_eq=b, bounds=(0, None), method="highs")
    return -r.fun

def ley_minima(margs):
    t, mk, w, x = gap(margs)
    puntos, S, A, b = armar(margs)
    ley = {}
    for s, v in zip(S, x):
        if v > 1e-10: ley[int(s)] = ley.get(int(s), 0) + v
    return t, dict(sorted(ley.items()))

if __name__ == "__main__":
    modo = sys.argv[1]; n0, n1, casos, sem = map(int, sys.argv[2:6]); L = int(sys.argv[6]) if len(sys.argv) > 6 else 4
    rnd = random.Random(sem)
    for i in range(casos):
        n = rnd.randint(n0, n1)
        margs = [pmf_dec(rnd, L) for _ in range(n)]
        if modo == "forma2":   # adelgazadas hacia 0 (mu chico con T > 1): p' = s p + (1 - s) delta_0, s = j/6
            margs = [[(Fr(j, 6) * v + (1 - Fr(j, 6)) * (k == 0)) for k, v in enumerate(m)] for m, j in zip(margs, [rnd.randint(2, 6) for _ in margs])]
        mu = media(margs); c = int(mu // 1)
        if modo == "dos":
            if mu < 2: continue
            m2 = masa_dos_puntos(margs, c)
            print("n=%d mu=%.4f c=%d T=%.3f masa2=%.9f %s" % (n, mu, c, T(margs), m2, "OK" if m2 > 1 - 1e-9 else "FALLA " + str([[str(v) for v in m] for m in margs])), flush=True)
        else:
            if T(margs) <= 1: continue
            t, ley = ley_minima(margs)
            print("n=%d mu=%.4f T=%.3f gap=%.2e soporte=%s %s" % (n, mu, T(margs), t, sorted(ley), "" if t < 1e-9 else "SIN MINIMO " + str([[str(v) for v in m] for m in margs])), flush=True)
