"""Revisión 2 del proyecto 31 (Teorema D). Revisión asistida por IA, hecha por un agente independiente.
Cálculo propio a 50 dígitos (mpmath), sin cuadratura: por Arquímedes, <v, xi> ~ Unif[-|v|, |v|] y
E f(s + h<v,xi>) tiene forma cerrada para f = e^x, x^4, x^2. Vectores construidos en mpmath (no en float).
Para cada (n, k, f, a, b): centros p' = b/k, p = a - (k-1) b/k, F = (1/n)[Unif(p +- h) + (n-1) Unif(p' +- h)].
  V(r) = valor exacto del acoplamiento esférico con |sum_{j>=2} u_j| = r, u_1 = -w/r  (r = 1: JM).
  Para k = n-1 toda JM vale E_F f(c - X) (exacto); se compara también contra eso.
  Predicción de segundo orden: V(r) - V(1) ~ h^2/(3 C(n,k)) (Q(r) - Q(1)), Q(r) = -W1 r + W2 (r^2-(n-1))/2."""
import itertools
from math import comb
from mpmath import mp, mpf, sqrt, exp, sinh, acos, cos, sin, matrix
mp.dps = 50

def Ef(fam, s, rho):            # E f(s + W), W ~ Unif[-rho, rho]
    if fam == 'exp': return exp(s) if rho == 0 else exp(s) * sinh(rho) / rho
    if fam == 'x4': return s**4 + 2 * s**2 * rho**2 + rho**4 / 5
    if fam == 'x2': return s**2 + rho**2 / 3

def g2(fam, y):                 # f''
    return {'exp': exp(y), 'x4': 12 * y**2, 'x2': mpf(2)}[fam]

def vectores(n, r):
    m = n - 1; r = mpf(r)
    if m == 2:
        c = r / 2; us = [(c, sqrt(1 - c * c)), (c, -sqrt(1 - c * c))]
    elif m == 3:
        c = (r - 1) / 2; us = [(mpf(1), mpf(0)), (c, sqrt(1 - c * c)), (c, -sqrt(1 - c * c))]
    else: raise ValueError
    w = (sum(u[0] for u in us), sum(u[1] for u in us)); nw = sqrt(w[0]**2 + w[1]**2)
    assert abs(nw - r) < mpf(10)**-40 and all(abs(u[0]**2 + u[1]**2 - 1) < mpf(10)**-40 for u in us)
    return [(-w[0] / nw, -w[1] / nw)] + us

def V(fam, n, k, a, b, h, r):
    p2 = mpf(b) / k; p1 = mpf(a) - (k - 1) * mpf(b) / k
    x = [p1] + [p2] * (n - 1); U = vectores(n, r); tot = 0; cnt = 0
    for L in itertools.combinations(range(n), k):
        v = (sum(U[i][0] for i in L), sum(U[i][1] for i in L))
        tot += Ef(fam, sum(x[i] for i in L), h * sqrt(v[0]**2 + v[1]**2)); cnt += 1
    return tot / cnt

def JM_k_n1(fam, n, a, b, h):   # k = n-1: toda JM da E_F f(c - X); c - p = b, c - p' = a
    return (Ef(fam, mpf(b), h) + (n - 1) * Ef(fam, mpf(a), h)) / n

def Q(fam, n, k, a, b, r):
    A, B = g2(fam, mpf(a)), g2(fam, mpf(b))
    W1 = comb(n - 2, k - 2) * A; W2 = (comb(n - 3, k - 3) if k >= 3 else 0) * A + comb(n - 3, k - 2) * B
    return -W1 * r + W2 * (r * r - (n - 1)) / 2, W1, W2

print("### Parte N: brecha V(r*) - V(1) y escala h^2 (r* = argmin Q en (0, n-1], o r = 1 +- 0.3 si Q es lineal)")
for fam, a, b in (('exp', 0, 1), ('x4', 1, 2), ('x2', 0, 1)):
    for n in (3, 4):
        for k in range(2, n):
            _, W1, W2 = Q(fam, n, k, a, b, 1)
            if W2 > 0: rs = min(max(W1 / W2, mpf('0.05')), mpf(n - 1))
            else: rs = mpf('1.3') if W1 > 0 else mpf('0.7')
            if abs(rs - 1) < mpf(10)**-30: rs = mpf('1.3')       # x^2: Q minimo en r = 1; se prueba r = 1.3
            pred = (Q(fam, n, k, a, b, rs)[0] - Q(fam, n, k, a, b, 1)[0]) / (3 * comb(n, k))
            print(f"== f={fam} n={n} k={k} a={a} b={b}: A=g(a)={mp.nstr(g2(fam, mpf(a)), 6)} B={mp.nstr(g2(fam, mpf(b)), 6)} r*={mp.nstr(rs, 6)}  prediccion (V(r*)-V(1))/h^2 -> {mp.nstr(pred, 12)}")
            for h in ('0.1', '0.03', '0.01', '0.003', '0.001'):
                h = mpf(h)
                if not h < abs(mpf(a) - b) / (2 * n): continue
                d = V(fam, n, k, a, b, h, rs) - V(fam, n, k, a, b, h, 1)
                extra = ''
                if k == n - 1:
                    dj = V(fam, n, k, a, b, h, 1) - JM_k_n1(fam, n, a, b, h)
                    extra = f"  | V(1) - E_F f(c-X) = {mp.nstr(dj, 3)}  V(r*) - (todas las JM) = {mp.nstr(d + dj, 10)}"
                print(f"   h={mp.nstr(h, 3):6s} V(r*)-V(1) = {mp.nstr(d, 12):>22s}  /h^2 = {mp.nstr(d / h**2, 12)}{extra}")

print("### Parte G: algebra de Paso 3/4 sobre G aleatorias (G1 = 0, PSD; identidades de fila y de 1^T G 1)")
import random
random.seed(2)
for n in (3, 4, 5, 6):
    for _ in range(3):
        # G = 3 Cov(U) para U = M Z proyectado: tomar vectores y_l en R^d con sum 0 y |y_l| = 1
        d = n; Y = [[mpf(random.gauss(0, 1)) for _ in range(d)] for _ in range(n)]
        mu = [sum(Y[l][j] for l in range(n)) / n for j in range(d)]
        Y = [[Y[l][j] - mu[j] for j in range(d)] for l in range(n)]
        # G = Gram de vectores centrados (G1 = 0, PSD); se verifica la identidad lineal que usa el Paso 3:
        # R1 = -G11 (fila 1) y 2 R2 = -tr G + 2 G11 (de 1^T G 1 = 0), sin suponer diagonal 1.
        G = [[sum(Y[i][t] * Y[j][t] for t in range(d)) for j in range(n)] for i in range(n)]
        one = [sum(G[i][j] for j in range(n)) for i in range(n)]
        R1 = sum(G[0][j] for j in range(1, n)); R2 = sum(G[i][j] for i in range(1, n) for j in range(i + 1, n))
        tr = sum(G[i][i] for i in range(n))
        ok = abs(R1 + G[0][0]) < mpf(10)**-40 and abs(2 * R2 + tr - 2 * G[0][0]) < mpf(10)**-40 and max(abs(o) for o in one) < mpf(10)**-40
        print(f"   n={n}: G1=0 -> R1 = -G11 y 2R2 = -(tr G) + 2 G11: {'ok' if ok else 'FALLA'}  (con G11 = 1, tr G = n: R1 = -1, R2 = -(n-2)/2)")
