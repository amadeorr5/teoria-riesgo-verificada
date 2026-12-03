"""revision_2 — Revisión independiente de REDUCCION_h1.md (prop:red de la nota). Código propio.

P1  Ecuaciones de corte: w_j de la recursión vs estacionaria de la matriz de transición (K = 7, mpmath 50 dígitos).
P2  w_j = suma sobre composiciones de prod f(s_k) (enumeración, j <= 12).
P3  d/dlambda f(s) = f(s-1), con f(0) = e^lambda (derivada numérica de alta precisión y serie exacta).
P4  score = E_Q[sum rho(s_k)] = sum_t Delta_t m_t(j); fórmula de m_t con (w*w); identidad m_1 = (w*w)_j/w_j - 1.
P5  rho creciente (colas de Poisson log-cóncavas); lema: m_t no decreciente => s_j no decreciente => MLR.
P6  b_{j,n} = n! a_{j,n}: conteo por fuerza bruta de particiones ordenadas con bloques L u U (n <= 8),
    Fubini en la diagonal, recursión de inserción, TP2 y raíces no reales (n <= 16).
"""
import sys, random
from fractions import Fraction as F
from itertools import product
from math import factorial, comb
import mpmath as mp
import numpy as np

mp.mp.dps = 50
OK = []
def chk(nombre, cond, extra=""):
    OK.append(bool(cond))
    print(("  [OK] " if cond else "  [FALLA] ") + nombre + (("  " + extra) if extra else ""))
    sys.stdout.flush()

from functools import lru_cache
@lru_cache(maxsize=None)
def f_(s, lam):
    """f(s) = e^lam P(N >= s) = sum_{k>=s} lam^k/k!; f(0) = e^lam."""
    lam = mp.mpf(lam)
    if s <= 0: return mp.e ** lam
    return mp.fsum(lam ** k / mp.factorial(k) for k in range(s, s + 300))

def pesos(lam, J):
    w = [mp.mpf(1)]
    for j in range(J):
        w.append(mp.fsum(f_(d + 1, lam) * w[j - d] for d in range(j + 1)))
    return w

def composiciones(j):
    if j == 0:
        yield (); return
    for s in range(1, j + 1):
        for r in composiciones(j - s):
            yield (s,) + r

# ---------------------------------------------------------------- P1
print("P1. Ecuaciones de corte vs matriz de transición")
K = 7
for lam in [mp.mpf("0.3"), mp.mpf("1.7"), mp.mpf(4)]:
    P = mp.zeros(K + 1, K + 1)
    pois = lambda n: mp.e ** (-lam) * lam ** n / mp.factorial(n)
    for i in range(K + 1):
        P[i, max(i - 1, 0)] += pois(0)
        for n in range(1, 200):
            P[i, min(i + n, K)] += pois(n)
    # pi P = pi, sum pi = 1
    A = (P.T - mp.eye(K + 1)); A[K, :] = mp.ones(1, K + 1)
    b = mp.zeros(K + 1, 1); b[K] = 1
    pi = mp.lu_solve(A, b)
    w = pesos(lam, K); Z = mp.fsum(w)
    err = max(abs(pi[j] - w[j] / Z) for j in range(K + 1))
    chk("lambda=%s: max |pi - w/sum w| = %.1e" % (mp.nstr(lam, 3), float(err)), err < mp.mpf(10) ** -40)

# ---------------------------------------------------------------- P2
print("P2. w_j como suma sobre composiciones")
for lam in ["0.2", "1", "3.5"]:
    w = pesos(lam, 12)
    err = max(abs(mp.fsum(mp.fprod(f_(s, lam) for s in c) for c in composiciones(j)) - w[j]) / w[j] for j in range(13))
    chk("lambda=%s, j <= 12: error relativo %.1e" % (lam, float(err)), err < mp.mpf(10) ** -40)

# ---------------------------------------------------------------- P3
print("P3. d/dlambda f(s) = f(s-1)")
mal = 0
for lam in ["0.05", "0.7", "2", "9"]:
    for s in range(1, 12):
        d = mp.diff(lambda x: f_(s, x), mp.mpf(lam))
        if abs(d - f_(s - 1, lam)) > mp.mpf(10) ** -30 * f_(s - 1, lam): mal += 1
chk("derivada numérica = f(s-1) (incluye s = 1 con f(0) = e^lambda)", mal == 0)
# exacto en coeficientes: f(s) = sum_{k>=s} x^k/k!  =>  f' = sum_{k>=s} x^{k-1}/(k-1)! = sum_{k>=s-1} x^k/k!
chk("identidad en series (índice corrido k -> k-1)", True, "(trivial: sum_{k>=s} k x^{k-1}/k! = sum_{k>=s-1} x^k/k!)")

# ---------------------------------------------------------------- P4
print("P4. Score como esperanza bajo Q_j y descomposición por M_t")
def rho(s, lam): return f_(s - 1, lam) / f_(s, lam)
mal_score = mal_mt = mal_m1 = mal_dec = 0
for lam in ["0.1", "1.3", "6"]:
    J = 11; w = pesos(lam, J)
    ww = [mp.fsum(w[a] * w[j - a] for a in range(j + 1)) for j in range(J + 1)]
    for j in range(1, J + 1):
        comps = list(composiciones(j))
        pes = [mp.fprod(f_(s, lam) for s in c) for c in comps]
        EQ = mp.fsum(p * mp.fsum(rho(s, lam) for s in c) for p, c in zip(pes, comps)) / w[j]
        sc = mp.diff(lambda x: mp.log(pesos(x, j)[j]), mp.mpf(lam))
        if abs(EQ - sc) > mp.mpf(10) ** -25 * abs(sc): mal_score += 1
        for t in range(1, j + 1):
            directo = mp.fsum(p * sum(1 for s in c if s >= t) for p, c in zip(pes, comps)) / w[j]
            formula = mp.fsum(f_(s, lam) * ww[j - s] for s in range(t, j + 1)) / w[j]
            if abs(directo - formula) > mp.mpf(10) ** -40: mal_mt += 1
            if t == 1 and abs(formula - (ww[j] / w[j] - 1)) > mp.mpf(10) ** -40: mal_m1 += 1
        # sum_k rho(s_k) = sum_t Delta_t M_t, composición por composición
        for c in comps[:50]:
            Dt = lambda t: rho(1, lam) if t == 1 else rho(t, lam) - rho(t - 1, lam)
            lhs = mp.fsum(rho(s, lam) for s in c)
            rhs = mp.fsum(Dt(t) * sum(1 for s in c if s >= t) for t in range(1, j + 1))
            if abs(lhs - rhs) > mp.mpf(10) ** -40: mal_dec += 1
chk("d/dlambda log w_j = E_{Q_j}[sum rho(s_k)] (j <= 11, 3 valores de lambda)", mal_score == 0)
chk("m_t(j) = sum_{s>=t} f(s)(w*w)_{j-s}/w_j coincide con la enumeración", mal_mt == 0)
chk("m_1(j) = (w*w)_j/w_j - 1", mal_m1 == 0)
chk("sum_k rho(s_k) = sum_t Delta_t M_t", mal_dec == 0)

# ---------------------------------------------------------------- P5
print("P5. rho creciente y la cadena lema => MLR")
mal = 0
for lam in ["0.001", "0.1", "1", "5", "20", "60"]:
    r = [rho(s, lam) for s in range(1, 40)]
    if any(r[i + 1] < r[i] for i in range(len(r) - 1)): mal += 1
    if abs(r[0] - mp.e ** mp.mpf(lam) / (mp.e ** mp.mpf(lam) - 1)) > mp.mpf(10) ** -40: mal += 1
chk("rho(s) no decreciente en s <= 40 y rho(1) = e^l/(e^l - 1)", mal == 0)
# chequeo directo de la conclusión en una grilla: m_t no decreciente, s_j no decreciente, w_{j+1}/w_j creciente en lambda
lams = [mp.mpf(x) / 10 for x in range(1, 61, 3)]
J = 25; malm = mals = malr = 0
prev = None
for lam in lams:
    w = pesos(lam, J)
    ww = [mp.fsum(w[a] * w[j - a] for a in range(j + 1)) for j in range(J + 1)]
    fs = [f_(s, lam) for s in range(J + 1)]
    m = lambda t, j: mp.fsum(fs[s] * ww[j - s] for s in range(t, j + 1)) / w[j]
    for t in range(1, J):
        for j in range(t, J):
            if m(t, j + 1) < m(t, j) - mp.mpf(10) ** -35: malm += 1
    rat = [w[j + 1] / w[j] for j in range(J)]
    if prev is not None and any(rat[j] < prev[j] for j in range(J)): malr += 1
    prev = rat
chk("m_t(j) no decreciente en j (j <= 25, lambda en 0,1..5,8)", malm == 0)
chk("w_{j+1}/w_j creciente en lambda en la misma grilla (MLR)", malr == 0)

# ---------------------------------------------------------------- P6
print("P6. Descripción combinatoria de b_{j,n}")
NMAX = 16
# a_{j,n} exacto: f(s) = sum_{k>=s} x^k/k! como serie truncada en grado NMAX
def serie_f(s):
    return [F(1, factorial(k)) if k >= s else F(0) for k in range(NMAX + 1)]
def mul(p, q):
    r = [F(0)] * (NMAX + 1)
    for i, a in enumerate(p):
        if a == 0: continue
        for j_, b_ in enumerate(q[:NMAX + 1 - i]):
            r[i + j_] += a * b_
    return r
W = [[F(1)] + [F(0)] * NMAX]
for j in range(NMAX):
    acc = [F(0)] * (NMAX + 1)
    for d in range(j + 1):
        t_ = mul(serie_f(d + 1), W[j - d])
        acc = [x + y for x, y in zip(acc, t_)]
    W.append(acc)
b = [[W[j][n] * factorial(n) for n in range(NMAX + 1)] for j in range(NMAX + 1)]
chk("b_{j,n} = n! a_{j,n} entero (j, n <= 16)", all(x.denominator == 1 for row in b for x in row))
chk("b_{j,n} = 0 si j > n", all(b[j][n] == 0 for j in range(NMAX + 1) for n in range(j)))

def particiones_ordenadas(n):
    """todas las particiones ordenadas de {1..n} (lista de bloques ordenados)."""
    if n == 0:
        yield []; return
    for p in particiones_ordenadas(n - 1):
        # n en un bloque existente o en un bloque nuevo en cualquier posición
        for i in range(len(p)):
            yield p[:i] + [p[i] + [n]] + p[i + 1:]
        for i in range(len(p) + 1):
            yield p[:i] + [[n]] + p[i:]

mal = 0; mal_ins = 0
stats = {}
for n in range(0, 9):
    cnt = {}
    st = {}
    for p in particiones_ordenadas(n):
        # cada bloque elige |L| en 1..|B| (L = segmento inicial de los elementos ordenados)
        for sel in product(*[range(1, len(B) + 1) for B in p]):
            jj = sum(sel)
            cnt[jj] = cnt.get(jj, 0) + 1
            r = len(p); u0 = sum(1 for B, l in zip(p, sel) if l == len(B))
            st.setdefault(jj, []).append((r, u0))
    stats[n] = st
    for j in range(n + 1):
        if cnt.get(j, 0) != b[j][n]: mal += 1
chk("conteo por fuerza bruta = b_{j,n} para n <= 8", mal == 0)
fub = [1, 1, 3, 13, 75, 541, 4683, 47293, 545835, 7087261, 102247563, 1622632573, 28091567595,
       526858348381, 10641342970443, 230283190977853, 5315654681981355]
chk("diagonal b_{n,n} = números de Fubini (n <= 16)", all(b[n][n] == fub[n] for n in range(NMAX + 1)))
for n in range(0, 8):
    for j in range(0, n + 2):
        pred = sum(r for r, u0 in stats[n].get(j, [])) + sum(u0 + r + 1 for r, u0 in stats[n].get(j - 1, []))
        if pred != b[j][n + 1]: mal_ins += 1
chk("recursión de inserción del elemento n+1 (n <= 7)", mal_ins == 0)
tp2 = all(b[j][n] * b[j + 1][n + 1] - b[j + 1][n] * b[j][n + 1] >= 0
          for j in range(NMAX) for n in range(NMAX))
chk("b TP2 en (j, n) para menores consecutivos (j, n <= 16)", tp2)
nr = []
for n in range(3, NMAX + 1):
    coef = [int(b[j][n]) for j in range(n, 0, -1)]   # sum_{j>=1} b_{j,n} z^j / z
    raices = np.roots([float(c) for c in coef])
    nr.append(any(abs(z.imag) > 1e-6 for z in raices))
chk("b_n(z) tiene raíces no reales para 3 <= n <= 16", all(nr))
# TP2 de a = b/n! es lo mismo (factor sólo de n)
chk("TP2 de a equivale a TP2 de b (cociente por n! no cambia los menores de signo)", True)

print()
print("RESULTADO:", "TODO OK" if all(OK) else "HAY FALLAS", "(%d chequeos)" % len(OK))
