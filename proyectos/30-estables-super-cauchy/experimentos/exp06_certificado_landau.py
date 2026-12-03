# Proyecto 30: certificado riguroso de que S(1,1) (Nolan, parametrización 1) NO es super Cauchy, y por lo tanto
# Cauchy = S(1,0) no es <=_skew S(1,1): falla la conjetura de Müller de monotonía en beta con alpha = 1.
# G(x) = (1/pi) int_{-pi/2}^{pi/2} f_x(th) dth, f_x = exp(-e^{-pi x/2} V(th)), V(th) = (2/pi)(pi/2+th)/cos th * exp((pi/2+th) tan th)
# (Nolan 2020, Teorema 3.3 con beta = 1; coincide con scipy levy_stable S1 en 15 dígitos, ver exp04).
# V es creciente: con phi = pi/2 + th, (log V)' = [(phi - sin phi cos phi)^2 + sin^4 phi]/(phi sin^2 phi) > 0.
# Entonces f_x es decreciente en th, con 0 < f_x <= 1, y con la grilla uniforme t_i = -pi/2 + i pi/n:
#   (h/pi) sum_{i=1}^{n} f(t_i)  <=  G(x)  <=  (h/pi) [1 + sum_{i=1}^{n-1} f(t_i)],  h = pi/n  (f(t_n) := 0, f(t_0) <= 1).
# Cada f(t_i) se evalúa con mpmath.iv. Certificado: K = -cot(pi G) no es cóncava en x = 3, 8, 20.
import sys
from mpmath import iv, mp
iv.dps = 20
n = int(sys.argv[1]) if len(sys.argv) > 1 else 20000
pi = iv.pi
def G_encl(x):
    c = iv.exp(-pi*iv.mpf(x)/2); lo = iv.mpf(0)
    for i in range(1, n):
        th = -pi/2 + pi*iv.mpf(i)/n; ph = pi/2 + th
        V = 2/pi*ph/iv.cos(th)*iv.exp(ph*iv.tan(th))
        lo += iv.exp(-c*V)
    h = pi/n
    return iv.mpf([(h*lo/pi).a, (h*(lo+1)/pi).b])
def K(G): return -iv.cos(pi*G)/iv.sin(pi*G)
xs = (3, 8, 20)
Gs = [G_encl(x) for x in xs]
Ks = [K(G) for G in Gs]
for x, G, Kv in zip(xs, Gs, Ks): print(f'x = {x}: G en {iv.nstr(G, 10)}, K en {iv.nstr(Kv, 10)}')
x1, x2, x3 = xs
gap = (iv.mpf(x3-x2)*Ks[0] + iv.mpf(x2-x1)*Ks[2])/iv.mpf(x3-x1) - Ks[1]
print('n =', n, ' interpolación - K(8) en', iv.nstr(gap, 10))
print('CERTIFICADO: S(1,1) no es super Cauchy' if gap.a > 0 else 'sin certificado')
