"""Revisión independiente del proyecto 21 (contraejemplos a (i) y (iii) de la conjetura de Chen–Liu–Liu–Wang, n = 2).

Código propio; no importa exp01–exp04.
  L  Lema: masa atómica máxima = ∫ min(g1(x), g2(c-x)) dx. Se compara con un LP propio de celdas (exacto para
     densidades constantes por celdas alineadas con c) en casos escalonados al azar.
  T  Teorema (F = ley de U²): formas cerradas contra cuadratura propia; simplificación con sympy; desigualdad estricta;
     control del rango de c (la hipótesis c <= min(a,1) no basta cuando a > 1: hace falta c <= min(a, 2-a)).
  E  Ejemplo escalonado: 5/9 contra 1/3 con el LP de celdas en racionales exactos (fractions).
  U  Uniformes: máx P(X+Y in {2/3, 5/4}) con LP propio, izquierda U[0,2/3] x U[0,4/3] y derecha U x U, grillas 1/12..1/96.
Uso: python revision.py
"""
from fractions import Fraction as Fr
import random

import numpy as np
import sympy as sp
import mpmath as mp
from scipy.optimize import linprog

OK = True


def check(c, msg):
    global OK
    print(("OK    " if c else "FALLA ") + msg, flush=True)
    OK = OK and bool(c)


def lp_celdas(g1, g2, N, atomos):
    """g1, g2: listas de densidades por celda [k/N,(k+1)/N) (soporte desde 0). atomos: lista de enteros C (c = C/N).
    Máximo de sum_c P(X+Y=c) sobre acoplamientos. Variable mu[c,k] = masa con X en la celda k e Y = c - X
    (Y en la celda C-k-1). Restricciones: sum_c mu[c,k] <= g1[k]/N ; sum_c mu[c, C-j-1] <= g2[j]/N."""
    var = []
    for C in atomos:
        for k in range(len(g1)):
            j = C - k - 1
            if 0 <= j < len(g2):
                var.append((C, k, j))
    nv = len(var)
    A = []; b = []
    for k in range(len(g1)):
        row = np.zeros(nv)
        for i, (C, kk, j) in enumerate(var):
            if kk == k: row[i] = 1
        A.append(row); b.append(g1[k] / N)
    for jj in range(len(g2)):
        row = np.zeros(nv)
        for i, (C, kk, j) in enumerate(var):
            if j == jj: row[i] = 1
        A.append(row); b.append(g2[jj] / N)
    r = linprog(-np.ones(nv), A_ub=np.array(A), b_ub=np.array(b), bounds=(0, None), method="highs")
    return -r.fun


def min_integral(g1, g2, N, C):
    """∫ min(g1(x), g2(c-x)) dx exacto (fractions) para densidades por celdas, c = C/N."""
    tot = Fr(0)
    for k in range(len(g1)):
        j = C - k - 1
        if 0 <= j < len(g2):
            tot += min(g1[k], g2[j]) * Fr(1, N)
    return tot


# ======================================================== L
print("== L: lema de la masa atómica ==")
rng = random.Random(7); err = 0
for _ in range(200):
    N = rng.choice([4, 6, 8, 12])
    def dens(n):
        v = sorted([Fr(rng.randint(1, 9)) for _ in range(n)], reverse=True)
        s = sum(v) / N
        return [x / s for x in v]
    g1 = dens(rng.randint(2, 3 * N)); g2 = dens(rng.randint(2, 3 * N))
    C = rng.randint(1, len(g1) + len(g2) - 1)
    err = max(err, abs(lp_celdas([float(x) for x in g1], [float(x) for x in g2], N, [C]) - float(min_integral(g1, g2, N, C))))
check(err < 1e-9, f"LP de un átomo = ∫min(g1(x), g2(c-x))dx en 200 casos escalonados decrecientes al azar (error {err:.1e})")

# ======================================================== T
print("== T: F = ley de U² ==")
mp.mp.dps = 30


def m_quad(a, b, c):
    a, b, c = map(mp.mpf, (a, b, c))
    g = lambda s, x: (1 / (2 * mp.sqrt(s * x)) if 0 < x <= s else mp.mpf(0))
    xs = b * c / 2
    pts = sorted(set([mp.mpf(0), xs, c, min(a, c), max(mp.mpf(0), c - b)]))
    pts = [p for p in pts if 0 <= p <= c]
    return mp.quad(lambda x: min(g(a, x), g(b, c - x)), pts)


def m_cerrada(a, c):
    s = mp.sqrt(a * (2 - a))
    return mp.sqrt(2 * c) * (mp.sqrt(1 + s) - 1) / s


errs = 0
for (a, c) in [(0.5, 0.5), (0.3, 0.3), (0.9, 0.7), (1.4, 0.6), (1.9, 0.1), (0.05, 0.04)]:
    q = m_quad(a, 2 - a, c); f = m_cerrada(a, c)
    errs = max(errs, abs(q - f))
check(errs < 1e-12, f"forma cerrada izquierda = cuadratura con c <= min(a, 2-a) (6 casos; error {mp.nstr(errs, 3)})")
q = m_quad(1, 1, 0.64); check(abs(q - (2 - mp.sqrt(2)) * mp.sqrt(0.64)) < 1e-20, "derecha (2-√2)√c = cuadratura (c = 0,64)")
q = m_quad(1.5, 0.5, 0.8); f = m_cerrada(1.5, 0.8)
check(abs(q - f) > 1e-3, f"OJO: con a = 1,5, c = 0,8 (c <= min(a,1) pero c > b = 0,5) la forma cerrada da {mp.nstr(f, 8)} y la integral {mp.nstr(q, 8)}: la hipótesis correcta es c <= min(a, b)")
check(q < (2 - mp.sqrt(2)) * mp.sqrt(0.8), f"   y en ese c la desigualdad SE INVIERTE: izquierda {mp.nstr(q,6)} < derecha {mp.nstr((2-mp.sqrt(2))*mp.sqrt(0.8),6)} (el enunciado con c <= min(a,1) es falso para a > 1; el contraejemplo no se afecta)")
u, v = sp.symbols("u v", positive=True)
expr = 1 / v - u / (sp.sqrt(2) * v) + 1 / u - v / (sp.sqrt(2) * u)
check(sp.simplify(expr - (sp.sqrt(2) * (u + v) - (u**2 + v**2)) / (sp.sqrt(2) * u * v)) == 0,
      "m/√c = 1/√b - √a/(√2√b) + 1/√a - √b/(√2√a) = (√2(u+v) - (u²+v²))/(√2 uv)")
s = sp.symbols("s", positive=True)
# con u²+v² = 2 y uv = s: u+v = √(2+2s)
check(sp.simplify((sp.sqrt(2) * sp.sqrt(2 + 2 * s) - 2) / (sp.sqrt(2) * s) - sp.sqrt(2) * (sp.sqrt(1 + s) - 1) / s) == 0,
      "= √2(√(1+s)-1)/s con s = uv")
tt = sp.symbols("t", positive=True)
check(sp.simplify((tt - 1) / (tt**2 - 1) - 1 / (tt + 1)) == 0, "(√(1+s)-1)/s = 1/(t+1) con t = √(1+s); y 1/(t+1) > 1/(√2+1) = √2-1 si t < √2")
mn = min(m_cerrada(a, 1e-6 + 0 * a) / mp.sqrt(1e-6) - (2 - mp.sqrt(2)) for a in [mp.mpf(k) / 1000 for k in range(1, 2000) if k != 1000])
check(mn > 0, f"izquierda - derecha > 0 en a = 0,001..1,999 (a ≠ 1); mínimo {mp.nstr(mn, 3)} (cerca de a = 1, como debe ser)")

# ======================================================== E
print("== E: ejemplo escalonado ==")
N = 8  # celdas de 1/8
f = lambda x: Fr(2) if x < Fr(1, 4) else Fr(2, 3)
# X = Z/2 en [0,1/2): densidad 2 f(2x); Y = 3Z/2 en [0,3/2): densidad (2/3) f(2y/3)
gX = [2 * f(2 * (Fr(k, N) + Fr(1, 2 * N))) for k in range(4)]
gY = [Fr(2, 3) * f(Fr(2, 3) * (Fr(k, N) + Fr(1, 2 * N))) for k in range(12)]
gF = [f(Fr(k, N) + Fr(1, 2 * N)) for k in range(8)]
check(sum(gX) / N == 1 and sum(gY) / N == 1 and sum(gF) / N == 1, "densidades escaladas bien normalizadas (celdas de 1/8; 3/8 es borde de celda)")
izq = min_integral(gX, gY, N, 4); der = min_integral(gF, gF, N, 4)
check(izq == Fr(5, 9) and der == Fr(1, 3), f"masa máxima en c = 1/2: izquierda {izq}, derecha {der} (exacto)")
check(abs(lp_celdas([float(x) for x in gX], [float(x) for x in gY], N, [4]) - 5 / 9) < 1e-12 and abs(lp_celdas([float(x) for x in gF], [float(x) for x in gF], N, [4]) - 1 / 3) < 1e-12,
      "LP de celdas: 5/9 y 1/3")
check(all(gX[i] >= gX[i + 1] for i in range(3)) and all(gY[i] >= gY[i + 1] for i in range(11)), "las dos escaladas son decrecientes (M_D)")

# ======================================================== U
print("== U: uniformes, dos átomos ==")
for N in [12, 24, 48, 96]:
    gX = [1.5] * (2 * N // 3); gY = [0.75] * (4 * N // 3); gU = [1.0] * N
    at = [2 * N // 3, 5 * N // 4]
    L = lp_celdas(gX, gY, N, at); R = lp_celdas(gU, gU, N, at)
    check(abs(L - 15 / 16) < 1e-9 and abs(R - 5 / 6) < 1e-9, f"N = {N}: máx P(X+Y in {{2/3, 5/4}}) izquierda {L:.12f} (15/16), derecha {R:.12f} (5/6)")
# control: un solo átomo no alcanza con uniformes (la derecha tiene átomo 1 en c = 1)
check(abs(lp_celdas([1.0] * 12, [1.0] * 12, 12, [12]) - 1) < 1e-12, "control: con un átomo la derecha llega a 1 (V = 1 - U), por eso hacen falta dos")
# la construcción explícita de la izquierda
mu1 = Fr(3, 4) * Fr(2, 3); mu2 = Fr(3, 4) * Fr(7, 12)
check(mu1 + mu2 == Fr(15, 16), "construcción de §3b: 1/2 + 7/16 = 15/16")
# cota de la derecha: 7/12 - 5/12 = 1/6
check(Fr(1, 3) + Fr(1, 4) - (Fr(2, 3) - Fr(1, 4)) == Fr(1, 6), "cota de §3b: P(U>2/3)+P(U<1/4) - P(V in [1/4,2/3]) = 1/6")

print("RESULTADO:", "TODO OK" if OK else "HAY FALLAS")
