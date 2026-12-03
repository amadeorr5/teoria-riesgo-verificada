r"""Intento 65c: enunciado del CUERPO de la ruta JHW discreta, probado por LP (HiGHS) en familias al azar y por ascenso.

Cuerpo (B): pmf q_1..q_n con soporte {a_i..b_i}, NO crecientes en {a_i+1..b_i} (el primer átomo q_i(a_i) es libre: es
el átomo cortado por el cuantil), s entero.  Hipótesis:
  (M)  s <= Σ E q_i <= s+1;
  (S)  b_i + Σ_{j != i} a_j <= s+1  y  a_i + Σ_{j != i} b_j >= s   para todo i   (necesarias: cada valor se completa).
  (W)  Σ E q_i - Σ a_i >= max_i (b_i - a_i)   (condición de media de Wang–Wang; con a_i = 0 es la de D_L).
Conclusión: hay un acoplamiento con S en {s, s+1}.
Uso: exp94_cuerpo.py azar n lmax N semilla [monotona [S|W]]   (monotona=1: exigir también q_i(a_i) >= q_i(a_i+1), control D_L)"""
import sys, random, itertools
from fractions import Fraction as Fr
import numpy as np
from scipy import optimize

def mezcla_ok(qs, s):
    pts = list(itertools.product(*[range(len(q)) for q in qs])); S = np.array([sum(x) for x in pts])
    ok = [j for j in range(len(pts)) if S[j] in (s, s + 1)]
    if not ok: return False
    filas, rhs = [], []
    for i, q in enumerate(qs):
        for v in range(len(q)):
            filas.append([1.0 if pts[j][i] == v else 0.0 for j in ok]); rhs.append(float(q[v]))
    r = optimize.linprog(np.zeros(len(ok)), A_eq=np.array(filas), b_eq=np.array(rhs), bounds=(0, None), method="highs")
    return r.status == 0

def familia(rnd, n, lmax, mono):
    qs = []
    for _ in range(n):
        a = rnd.choice([0, 0, 1]); b = rnd.randint(a, a + lmax)
        cola = sorted([rnd.randint(1, 12) for _ in range(b - a)], reverse=True)   # no creciente en a+1..b
        cab = rnd.randint(1, 12)
        if mono and cola: cab = max(cab, cola[0])
        w = [0] * a + [cab] + cola; tot = sum(w)
        qs.append([Fr(x, tot) for x in w])
    return qs

COND = "S"
def hipotesis(qs):
    a = [next(v for v, w in enumerate(q) if w > 0) for q in qs]; b = [len(q) - 1 for q in qs]
    mu = sum(sum(v * w for v, w in enumerate(q)) for q in qs)
    out = []
    for s in range(int(mu) - 1, int(mu) + 1):
        if not (s <= mu <= s + 1): continue
        n = len(qs)
        if COND == "S" and all(b[i] + sum(a) - a[i] <= s + 1 and a[i] + sum(b) - b[i] >= s for i in range(n)): out.append(s)
        if COND == "W" and mu - sum(a) >= max(b[i] - a[i] for i in range(n)): out.append(s)   # Wang–Wang: media >= Σa + max ancho
    return out

if __name__ == "__main__":
    n, lmax, N, sem = map(int, sys.argv[2:6]); mono = len(sys.argv) > 6 and sys.argv[6] == "1"
    if len(sys.argv) > 7: COND = sys.argv[7]
    rnd = random.Random(sem); vistos = fallas = 0
    while vistos < N:
        qs = familia(rnd, n, lmax, mono)
        for s in hipotesis(qs):
            vistos += 1
            if not mezcla_ok(qs, s):
                fallas += 1
                if fallas <= 10: print("FALLA s=%d" % s, [[str(x) for x in q] for q in qs], flush=True)
    print("n=%d lmax=%d monotona=%s hipotesis=(M)+(%s): %d pares (familia, s); fallas %d" % (n, lmax, mono, COND, vistos, fallas), flush=True)
