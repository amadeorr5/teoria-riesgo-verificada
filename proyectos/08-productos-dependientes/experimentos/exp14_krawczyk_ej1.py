"""exp14 — Certificado por intervalos del camino de patas del ejemplo θ = (0,99; -0,99; 0) (Teorema 5.2, forma corregida).
Con la simetría (x1,x2,x3) -> (-x2,-x1,x3): B = C, n2 = -p1, p2 = -n1, y el camino es UNA ecuación
   h(A,B) = Q1(1-A-B)(1-2A) + Q1(B)(1-4B) = 0,   B en [0, Bc],  Bc = 49/198, A(Bc) = 49/99,
donde termina en el cruce |n1| = p1 = |n3| = p3 = β = 1/99 (exacto). Después: bloque [-β,β]^3 con módulos comonótonos.
Se certifica: (a) Newton por intervalos para A(B) en cajas; (b) h_A < 0 y h_B > 0 (A' > 0: todas las monotonías);
(c) razón |n1|/p1 < 1 en (0, Bc) (el cuarto patrón no es crítico arriba del bloque); (d) g(-1,1,-1) = 2 I_2 > 0;
(e) el cruce exacto en racionales."""
import numpy as np
from fractions import Fraction as Fr
from scipy.optimize import brentq
from mpmath import iv
iv.dps = 30
T = iv.mpf('0.99'); Tf = 0.99
def Q1(u): return (-1 + iv.sqrt(1 - T * (2 - T - 4 * u))) / T
def dQ1(u): return 2 / iv.sqrt(1 - T * (2 - T - 4 * u))
def Q1f(u): return (-1 + np.sqrt(max(0.0, 1 - Tf * (2 - Tf - 4 * u)))) / Tf
def h(A, B): return Q1(1 - A - B) * (1 - 2 * A) + Q1(B) * (1 - 4 * B)
def hA(A, B): return -dQ1(1 - A - B) * (1 - 2 * A) - 2 * Q1(1 - A - B)
def hB(A, B): return -dQ1(1 - A - B) * (1 - 2 * A) + dQ1(B) * (1 - 4 * B) - 4 * Q1(B)
def Af(B): return brentq(lambda A: Q1f(1 - A - B) * (1 - 2 * A) + Q1f(B) * (1 - 4 * B), 0, 1 - (0.5 - Tf / 4) - B, xtol=1e-16) if B > 0 else 0.0
# (e) cruce exacto
Bc = Fr(49, 198); Ac = Fr(49, 99); th = Fr(99, 100)
F1 = lambda x: (x + 1) / 2 + th * (x * x - 1) / 4
assert F1(Fr(-1, 99)) == Bc and F1(Fr(1, 99)) == 1 - Ac - Bc and 2 * Ac - 1 == Fr(-1, 99) and 1 - 4 * Bc == Fr(1, 99)
print("(e) cruce exacto: F1(-1/99) = 49/198 = B_c, F1(1/99) = 1 - A_c - B_c, n3 = 2A_c - 1 = -1/99, p3 = 1 - 4B_c = 1/99")
Bcf = 49 / 198
# cajas
cajas = []; b = 0.0; w = 1e-3; I2 = 0; peor_hB = None; peor_rat = None
while b < Bcf - 1e-15:
    b2 = min(b + w, Bcf); Bb = iv.mpf([b, b2]) if b2 < Bcf else iv.mpf([b, iv.mpf(49) / 198])
    a1, a2 = Af(b), Af(b2); m = (a1 + a2) / 2; rad = 3 * abs(a2 - a1) + 1e-12
    Ab = iv.mpf([m - rad, m + rad])
    # Newton por intervalos: N = m - h(m, Bb)/hA(Ab, Bb) ⊂ Ab
    N = iv.mpf(m) - h(iv.mpf(m), Bb) / hA(Ab, Bb)
    ok = N.a > Ab.a and N.b < Ab.b
    if ok:
        Ab = N; ha = hA(Ab, Bb); hb = hB(Ab, Bb)
        rat = -Q1(Bb) - Q1(1 - Ab - Bb)  # |n1| - p1 (debe ser < 0 salvo en los extremos)
        ok = ha.b < 0 and hb.a > 0
        if ok and 1e-3 <= b and b2 <= Bcf - 1e-3:
            ok = rat.b < 0
    if not ok:
        w /= 2; assert w > 1e-12, ("no cierra en B =", b); continue
    # integrando de I_2 en la caja
    Ap = -hb / ha; n1 = Q1(Bb); p1 = Q1(1 - Ab - Bb); p3 = 1 - 4 * Bb
    integ = n1 * p3 * dQ1(1 - Ab - Bb) * (Ap + 1) + p1 * p3 * dQ1(Bb)
    I2 += (integ * (Bb.b - Bb.a)).a
    peor_hB = hb.a if peor_hB is None else min(peor_hB, hb.a)
    cajas.append((b, b2, Bb, Ab)); b = b2; w = min(w * 1.5, 2e-3)
print("(a,b) camino certificado en B ∈ [0, 49/198] con %d cajas; min h_B >= %s > 0, h_A < 0  => A' > 0" % (len(cajas), peor_hB))
# (c) en los tramos extremos [0, 1e-3] y [Bc - 1e-3, Bc]: r(0) = r(Bc) = 0 y signo de r' en cada caja
def rp(Ab, Bb):
    Ap = -hB(Ab, Bb) / hA(Ab, Bb); return -dQ1(Bb) + dQ1(1 - Ab - Bb) * (Ap + 1)
ini = [c for c in cajas if c[1] <= 1e-3 + 1e-12]; fin = [c for c in cajas if c[0] >= Bcf - 1e-3 - 1e-12]
def encl(b, b2, Bb):
    a1, a2 = Af(b), Af(b2); m = (a1 + a2) / 2; rad = 3 * abs(a2 - a1) + 1e-12
    Ab = iv.mpf([m - rad, m + rad]); N = iv.mpf(m) - h(iv.mpf(m), Bb) / hA(Ab, Bb)
    return N if (N.a > Ab.a and N.b < Ab.b) else None
def signo_rp(b, b2, sg, prof=0):
    """r' tiene signo sg en [b, b2] (bisección con Newton por intervalos para A)."""
    Bb = iv.mpf([b, b2]) if b2 < Bcf else iv.mpf([b, iv.mpf(49) / 198])
    Ab = encl(b, b2, Bb)
    if Ab is not None:
        v = rp(Ab, Bb)
        if (sg < 0 and v.b < 0) or (sg > 0 and v.a > 0): return 1
    assert prof < 40, ("r' sin signo en", b, b2)
    mm = (b + b2) / 2
    return signo_rp(b, mm, sg, prof + 1) + signo_rp(mm, b2, sg, prof + 1)
nini = sum(signo_rp(c[0], c[1], -1) for c in ini); nfin = sum(signo_rp(c[0], c[1], +1) for c in fin)
ini, fin = [0] * nini, [0] * nfin
print("(c) r = |n1| - p1: r < 0 por intervalos en [1e-3, Bc - 1e-3]; r' < 0 en las %d cajas iniciales y r' > 0 en las %d finales;"
      " con r(0) = r(Bc) = 0 queda r < 0 en (0, Bc)" % (len(ini), len(fin)))
print("(d) I_2 >= %s ; g(-1,1,-1) = 2 I_2 >= %s > 0" % (I2, 2 * I2)); assert I2 > 0
