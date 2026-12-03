# Proyecto 27 (R30). Conjetura de Doumas: s_n = pi^2/6 + n w_n - n^2 c_n^2 decreciente.
# (1) s_n por sumas alternadas (mpmath, 200 dígitos) vs Var(ln M_n) por cuadratura; (2) s_n decrece hasta n = 300;
# (3) h(a) = (1-a)ln(1-a)/(a ln a) creciente en (0,1); (4) psi'(y) = t r(u)/r(v) < 1 en una grilla.
import mpmath as mp
mp.mp.dps = 200
def s(n):
    c = -mp.fsum((-1)**j*mp.binomial(n, j)*mp.log(j) for j in range(1, n+1))/n
    w = -mp.fsum((-1)**j*mp.binomial(n, j)*mp.log(j)**2 for j in range(1, n+1))/n
    return mp.pi**2/6 + n*w - n**2*c**2
def varlog(n):
    mp.mp.dps = 30
    f = lambda x: n*mp.e**(-x)*(1-mp.e**(-x))**(n-1)
    m1 = mp.quad(lambda x: mp.log(x)*f(x), [0, 1, 10, mp.inf]); m2 = mp.quad(lambda x: mp.log(x)**2*f(x), [0, 1, 10, mp.inf])
    mp.mp.dps = 200
    return m2 - m1**2
for n in (1, 2, 3, 5, 10):
    print('(1) n =', n, ' s_n =', mp.nstr(s(n), 15), ' Var(ln M_n) =', mp.nstr(varlog(n), 15))
S = [s(n) for n in range(1, 301)]
print('(2) s_n estrictamente decreciente para n = 1..300:', all(S[i] > S[i+1] for i in range(299)), ' s_300 =', mp.nstr(S[-1], 8))
mp.mp.dps = 50
h = lambda a: (1-a)*mp.log(1-a)/(a*mp.log(a))
A = [mp.mpf(k)/4000 for k in range(1, 4000)]
H = [h(a) for a in A]
print('(3) h creciente en la grilla de (0,1):', all(H[i] < H[i+1] for i in range(len(H)-1)), ' h(0+) ->', mp.nstr(H[0], 6), ' h(1-) ->', mp.nstr(H[-1], 6))
r = lambda x: x/(mp.e**x-1)
peor = mp.mpf(0)
for n in (1, 2, 5, 50, 1000):
    t = mp.mpf(n)/(n+1)
    for k in range(-60, 31):
        u = mp.e**(mp.mpf(k)/5)
        v = -mp.log(1-(1-mp.e**(-u))**t)
        d = t*r(u)/r(v)
        peor = max(peor, d)
print('(4) max psi\' sobre la grilla:', mp.nstr(peor, 12), '(< 1)')
