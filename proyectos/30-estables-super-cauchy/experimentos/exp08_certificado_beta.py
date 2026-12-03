# Proyecto 30, pregunta (3): certificado riguroso de que S(1,beta) NO es super Cauchy (beta racional dado), Nolan parametrización 1.
# G(x) = (1/pi) int_{-pi/2}^{pi/2} exp(-c V(th)) dth, c = e^{-pi x/(2 beta)},
# V(th) = (2/pi)(pi/2 + beta th)/cos th * exp((1/beta)(pi/2 + beta th) tan th)   (Nolan 2020, Teorema 3.3).
# V es creciente: (log V)' = beta/ph + 2 tan th + ph/(beta cos^2 th), ph = pi/2 + beta th > 0; si th < 0, por AM-GM
# beta/ph + ph/(beta cos^2 th) >= 2/|cos th| > 2|tan th|. Entonces el integrando es decreciente en (0,1] y las sumas de Riemann
# izquierda/derecha en grilla uniforme de n puntos encierran G con ancho <= 1/n. Certificado: K = -cot(pi G) no cóncava en x1<x2<x3.
import sys
from fractions import Fraction
from mpmath import iv
iv.dps = 20
b = Fraction(sys.argv[1]); xs = [Fraction(v) for v in sys.argv[2:5]]; n = int(sys.argv[5])
pi = iv.pi; B = iv.mpf(b.numerator)/b.denominator
def fr(q): return iv.mpf(q.numerator)/q.denominator
def G_encl(x):
    c = iv.exp(-pi*fr(x)/(2*B)); lo = iv.mpf(0)
    for i in range(1, n):
        th = -pi/2 + pi*iv.mpf(i)/n; ph = pi/2 + B*th
        V = 2/pi*ph/iv.cos(th)*iv.exp(ph*iv.tan(th)/B)
        lo += iv.exp(-c*V)
    h = pi/n
    return iv.mpf([(h*lo/pi).a, (h*(lo+1)/pi).b])
Gs = [G_encl(x) for x in xs]; Ks = [-iv.cos(pi*G)/iv.sin(pi*G) for G in Gs]
for x, G, Kv in zip(xs, Gs, Ks): print(f'beta = {b}, x = {x}: G en {iv.nstr(G, 10)}, K en {iv.nstr(Kv, 10)}')
x1, x2, x3 = xs
gap = (fr(x3-x2)*Ks[0] + fr(x2-x1)*Ks[2])/fr(x3-x1) - Ks[1]
print('n =', n, ' interpolación - K(x2) en', iv.nstr(gap, 10))
print(f'CERTIFICADO: S(1,{b}) no es super Cauchy' if gap.a > 0 else 'sin certificado')
