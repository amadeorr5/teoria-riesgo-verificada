"""Revisión independiente del Proyecto 14 (MLR en bonus-malus, Ágoston–Papp 2025). No importa código del autor.
  1. Contraejemplo K = 4: estacionaria exacta (sympy, matriz de transición completa) contra el vector w de TEOREMA/Lean;
     serie de π(4)/π(3) en λ; valores en λ = 1/20 y 1/10 (mpmath 50 dígitos); rango de λ donde w4/w3 decrece.
  2. Ecuaciones de corte: contra álgebra lineal en reglas al azar con varios siniestros (y un caso con T(i,n) < i,
     donde dejan de valer: hipótesis implícita).
  3. Teorema A: cadenas al azar (K <= 10, T monótona con T(j) > j), leyes Poisson, binomial y binomial negativa,
     estacionaria por álgebra lineal a 50 dígitos; cociente monótono.
  4. Ej. 6 y Ej. 7 del paper (convención reflejada): Tabla 1 del Ej. 6 y falla de la MLR en el Ej. 7; y la regla del
     contraejemplo con la ley Bin(2, q) del Ej. 6.
Uso: python revision.py"""
import itertools
import numpy as np, sympy as sp, mpmath as mp

ok_all = True
def check(c, msg):
    global ok_all
    print(("OK   " if c else "FALLA") + "  " + msg, flush=True); ok_all &= bool(c)


def P_matrix(K, T, pk):
    """K+1 clases; pk = [P(N=0), P(N=1), ..., P(N>=nmax)]; T(i, n) para n >= 1. Sin siniestros baja una clase."""
    M = [[0] * (K + 1) for _ in range(K + 1)]
    for i in range(K + 1):
        M[i][max(i - 1, 0)] += pk[0]
        for n in range(1, len(pk)):
            M[i][T(i, n)] += pk[n]
    return M


def estacionaria(M, mpm=True):
    K1 = len(M)
    if mpm:
        A = mp.matrix(K1, K1)
        for i in range(K1):
            for j in range(K1): A[i, j] = M[j][i] - (1 if i == j else 0)
        for j in range(K1): A[K1 - 1, j] = 1
        b = mp.matrix(K1, 1); b[K1 - 1] = 1
        return mp.lu_solve(A, b)
    A = sp.Matrix(K1, K1, lambda i, j: M[j][i] - (1 if i == j else 0))
    A[K1 - 1, :] = sp.ones(1, K1)
    return A.LUsolve(sp.Matrix([0] * (K1 - 1) + [1]))


# ---------- 1. contraejemplo ----------
lam, Es = sp.symbols("lambda E", positive=True)
T4 = lambda i, n: min(i + 1, 4) if n == 1 else 4
# E = e^λ como símbolo independiente: p0 = 1/E, p1 = λ/E (racional en (λ, E), resolución exacta rápida)
pi = estacionaria(P_matrix(4, T4, [1 / Es, lam / Es, 1 - 1 / Es - lam / Es]), mpm=False)
wE = [1, Es - 1, Es**2 - Es - lam, Es**3 - Es**2 - 2*Es*lam + lam, Es**4 - Es**3 - 3*Es**2*lam + 2*Es*lam + lam**2]
check(all(sp.cancel(pi[j] / pi[0] - wE[j]) == 0 for j in range(5)),
      "estacionaria exacta (matriz completa, sympy, E simbólico) ∝ w = (1, E−1, E²−E−λ, E³−E²−2Eλ+λ, E⁴−E³−3E²λ+2Eλ+λ²)")
E = sp.exp(lam); w = [x.subs(Es, E) if x != 1 else sp.Integer(1) for x in wE]
ser = sp.series(w[4] / w[3], lam, 0, 3).removeO()
print("   w4/w3 =", sp.expand(ser), "+ O(λ³);  w3 =", sp.series(w[3], lam, 0, 4))
check(sp.expand(ser).coeff(lam, 0) == 1 and sp.expand(ser).coeff(lam, 1) == -2, "π(4)/π(3) = 1 − 2λ + O(λ²)")
mp.mp.dps = 50
wf = [sp.lambdify(lam, x, "mpmath") for x in w]
ra = [wf[j](mp.mpf(1) / 10) / wf[j](mp.mpf(1) / 20) for j in range(5)]
check(ra[4] < ra[3], f"λ=1/20 → 1/10: π'(j)/π(j) = {[mp.nstr(x, 6) for x in ra]} (baja de 3 a 4: {mp.nstr(ra[3],5)} > {mp.nstr(ra[4],5)})")
d = sp.lambdify(lam, sp.diff(w[4] / w[3], lam), "mpmath")
xs = [mp.mpf(k) / 1000 for k in range(1, 3001)]
neg = [x for x in xs if d(x) < 0]
print(f"   d/dλ (w4/w3) < 0 en λ ∈ ({mp.nstr(neg[0],3)}, {mp.nstr(neg[-1],4)}] (grilla 0.001..3); fuera de eso ≥ 0")
check(neg and neg[0] == xs[0], "la falla vale para todo par 0 < λ < λ' en un intervalo inicial")

# ---------- 2. ecuaciones de corte ----------
rng = np.random.default_rng(7)
def cortes(K, T, pk):
    wv = [mp.mpf(1)]
    for j in range(K):
        s = sum(wv[i] * sum(pk[n] for n in range(1, len(pk)) if T(i, n) > j) for i in range(j + 1))
        wv.append(s / pk[0])
    Z = sum(wv); return [x / Z for x in wv]
okc = True
for _ in range(200):
    K = int(rng.integers(2, 9)); nmax = int(rng.integers(1, 4))
    tab = {}
    for n in range(1, nmax + 1):
        prev = 0
        for i in range(K + 1):
            prev = max(prev, i, int(rng.integers(i, K + 1)))   # T(i,n) >= i, monótona en i
            tab[(i, n)] = min(max(prev, tab.get((i, n - 1), 0)), K)
    T = lambda i, n: tab[(i, n)]
    l = mp.mpf(rng.uniform(0.05, 2))
    pk = [mp.exp(-l) * l**n / mp.factorial(n) for n in range(nmax)] ; pk.append(1 - sum(pk))
    a = estacionaria(P_matrix(K, T, pk)); b = cortes(K, T, pk)
    okc &= max(abs(a[i] - b[i]) for i in range(K + 1)) < mp.mpf(10) ** -40
check(okc, "ecuaciones de corte = álgebra lineal en 200 reglas al azar con varios siniestros (T(i,n) ≥ i)")
Tbad = lambda i, n: 0 if i == 3 else min(i + 1, 3)   # un siniestro en la clase 3 lleva a 0 (T(3,1) < 3)
pk = [mp.mpf("0.6"), mp.mpf("0.4")]
a = estacionaria(P_matrix(3, Tbad, pk)); b = cortes(3, Tbad, pk)
check(max(abs(a[i] - b[i]) for i in range(4)) > 1e-3, "con T(i,n) < i las ecuaciones de corte fallan: hace falta T(i,n) ≥ i (implícito)")

# ---------- 3. Teorema A ----------
okA = True; peor = mp.inf; casos = 0
for _ in range(300):
    K = int(rng.integers(1, 11))
    Tv = []; prev = 0
    for j in range(K + 1):
        prev = max(prev, j + 1 if j < K else K, int(rng.integers(j + 1, K + 2)) if j < K else K)
        Tv.append(min(prev, K))
    fam = rng.choice(["pois", "bin", "nb"])
    def a0(lv):
        if fam == "pois": return mp.exp(-lv)
        if fam == "bin": return (1 - lv / 3) ** 3          # Bin(3, λ/3), λ < 3
        return (1 / (1 + lv)) ** 2                           # BN(2, ·): P(N=0) = (1+λ)^-2
    l1 = mp.mpf(rng.uniform(0.05, 2.5)); l2 = l1 + mp.mpf(rng.uniform(0.01, 0.4))
    pis = []
    for lv in (l1, l2):
        A0 = a0(lv)
        pis.append(estacionaria(P_matrix(K, lambda i, n: Tv[i], [A0, 1 - A0])))
    rat = [pis[1][j] / pis[0][j] for j in range(K + 1)]
    for j in range(K):
        peor = min(peor, rat[j + 1] / rat[j] - 1)
    okA &= all(rat[j + 1] >= rat[j] * (1 - mp.mpf(10) ** -40) for j in range(K)); casos += 1
check(okA, f"Teorema A: {casos} cadenas al azar (Poisson/binomial/BN), cociente no decreciente; min variación relativa {mp.nstr(peor, 3)}")

# ---------- 4. Ej. 6 y Ej. 7 del paper ----------
# Convención del paper: clases 1..4, la 4 es la mejor; sin siniestro sube una, cada siniestro baja una.
def paper(q, law):
    pN = law(q)  # [P0, P1, P2]
    M = [[0] * 4 for _ in range(4)]
    for i in range(4):          # índice 0 = clase 1 (peor), 3 = clase 4 (mejor)
        M[i][min(i + 1, 3)] += pN[0]
        M[i][max(i - 1, 0)] += pN[1]
        M[i][max(i - 2, 0)] += pN[2]
    return estacionaria(M)
ej6 = lambda q: [(1 - q) ** 2, 2 * q * (1 - q), q ** 2]
ej7 = lambda q: [mp.mpf("0.9") * (1 - q), q, mp.mpf("0.1") * (1 - q)]
c = paper(mp.mpf("0.1"), ej6)
check([round(float(x), 4) for x in c] == [0.0142, 0.0510, 0.1776, 0.7572], f"Ej. 6, q = 0,1: c = {[round(float(x),4) for x in c]} (Tabla 1)")
def mlr_ok(law, qs):
    for q1, q2 in zip(qs, qs[1:]):
        a, b = paper(q1, law), paper(q2, law)
        r = [b[j] / a[j] for j in range(4)]   # en el paper: c_{K-i}/c_{K-(i+1)} decreciente; equivale a r no creciente hacia la clase mejor
        if any(r[j + 1] > r[j] * (1 + mp.mpf(10) ** -30) for j in range(3)): return False
    return True
qs = [mp.mpf(k) / 100 for k in range(1, 100)]
check(mlr_ok(ej6, qs), "Ej. 6: la MLR vale en q = 0,01..0,99 (paso 0,01)")
check(not mlr_ok(ej7, qs), "Ej. 7: la MLR falla (ley de siniestros no MLR: P(N=2)/P(N=1) = 0,1(1−q)/q decrece)")
# la regla del contraejemplo con la ley Bin(2,q) del Ej. 6 (en nuestra convención)
def nuestra(q):
    pk = [(1 - q) ** 2, 2 * q * (1 - q), q ** 2]
    return estacionaria(P_matrix(4, T4, pk))
fall = []
for q1, q2 in zip(qs, qs[1:]):
    a, b = nuestra(q1), nuestra(q2); r = [b[j] / a[j] for j in range(5)]
    if any(r[j + 1] < r[j] * (1 - mp.mpf(10) ** -30) for j in range(4)): fall.append(float(q1))
print(f"   regla del contraejemplo con ley Bin(2, q): la MLR falla en {len(fall)} de 98 pares consecutivos" + (f", desde q = {fall[0]}" if fall else ""))
print("\nRESULTADO:", "TODO OK" if ok_all else "HAY FALLAS")
