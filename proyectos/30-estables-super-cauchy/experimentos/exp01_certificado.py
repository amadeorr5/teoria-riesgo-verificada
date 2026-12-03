# Proyecto 30: certificado riguroso (aritmética de intervalos, mpmath.iv) de que la estable positiva con
# E e^{-tS} = e^{-t^alpha} NO es super Cauchy para alpha = 24/25 (y otros alpha racionales dados por línea de comandos).
# Super Cauchy <=> phi = G^{-1} o F_C convexa <=> K = F_C^{-1} o G = -cot(pi G) cóncava en (0, inf).
# Certificado: tres puntos s1 < s2 < s3 con K(s2) < [(s3-s2) K(s1) + (s2-s1) K(s3)]/(s3-s1)  (K no es cóncava).
# G se acota con la serie convergente (Feller II, XVII.6; Zolotarev):
#   1 - G(s) = (1/pi) sum_{n>=1} (-1)^{n+1} Gamma(n alpha)/n! sin(n pi alpha) s^{-n alpha},
# truncada en N términos, con cola |sum_{n>N}| <= x^{N+1} / (pi (N+1) (1-x)), x = s^{-alpha} < 1
# (válida porque Gamma(n alpha) <= Gamma(n) = (n-1)! cuando 1.4617 <= n alpha <= n, es decir n >= 2/alpha, y N lo cumple).
import sys
from mpmath import iv, mp, mpf
from fractions import Fraction
iv.dps = 40; mp.dps = 40
al = Fraction(sys.argv[1]) if len(sys.argv) > 1 else Fraction(24, 25)
pts = [Fraction(p) for p in (sys.argv[2:5] if len(sys.argv) > 4 else ('5/4', '7/5', '31/20'))]
N = 400
A = iv.mpf(al.numerator) / al.denominator
def frac(q): return iv.mpf(q.numerator) / q.denominator
def Sbar(s):
    s = frac(s); x = s ** (-A)
    assert x.b < 1 and N * float(al) >= 2
    tot = iv.mpf(0)
    for n in range(1, N + 1):
        tot += (-1) ** (n + 1) * iv.gamma(n * A) / iv.factorial(n) * iv.sin(n * iv.pi * A) * x ** n
    cola = x ** (N + 1) / ((N + 1) * (1 - x))
    tot = tot + iv.mpf([-cola.b, cola.b])
    return tot / iv.pi
def K(s):
    G = 1 - Sbar(s)
    return -iv.cos(iv.pi * G) / iv.sin(iv.pi * G), G
s1, s2, s3 = pts
(K1, G1), (K2, G2), (K3, G3) = K(s1), K(s2), K(s3)
interp = (frac(s3 - s2) * K1 + frac(s2 - s1) * K3) / frac(s3 - s1)
gap = interp - K2
print('alpha =', al, ' puntos', [str(p) for p in pts])
for s, G, Kv in ((s1, G1, K1), (s2, G2, K2), (s3, G3, K3)):
    print(f'  s = {s}: G en {iv.nstr(G, 18)}, K en {iv.nstr(Kv, 18)}')
print('  interpolación - K(s2) en', iv.nstr(gap, 15))
print('  CERTIFICADO: K no es cóncava (no super Cauchy)' if gap.a > 0 else '  sin certificado con estos puntos')
