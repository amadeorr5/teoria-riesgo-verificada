# Proyecto 30: Q(s) = s*(2 pi g cot(pi G) - g'/g); r = sin^2(pi G)/(pi g) es no decreciente en s <=> Q >= 0.
# G, g, g' por la serie (s^{-alpha} < 1.3) o por la integral de Zolotarev-Kanter (s chico). Numérico [N], no riguroso.
import sys, mpmath as mp
mp.mp.dps = 30
def make(a):
    a = mp.mpf(a); k = a/(1-a)
    A = lambda u: (mp.sin(a*u)/mp.sin(u))**(1/(1-a))*mp.sin((1-a)*u)/mp.sin(a*u)
    PTS = [mp.pi*j/32 for j in range(33)]
    def serie(s):
        x = s**(-a); S = g = gp = mp.mpf(0); n = 1
        while True:
            m = mp.gamma(n*a+1)/mp.factorial(n)
            c = (-1)**(n+1)*m*mp.sin(n*mp.pi*a)/mp.pi
            S += c/(n*a)*x**n; g += c*x**n/s; gp += -c*(n*a+1)*x**n/s**2
            if n > 5 and m*x**n < mp.mpf(10)**-28: break
            n += 1
        return 1-S, g, gp
    def integral(s):
        t = s**(-k)
        I0 = mp.quad(lambda u: mp.exp(-t*A(u)), PTS)/mp.pi
        I1 = mp.quad(lambda u: A(u)*mp.exp(-t*A(u)), PTS)/mp.pi
        I2 = mp.quad(lambda u: A(u)**2*mp.exp(-t*A(u)), PTS)/mp.pi
        g = k*t/s*I1
        return I0, g, -g/s-(k**2*t/s**2)*(I1-t*I2)
    def Q(s):
        G, g, gp = serie(s) if s**(-a) < 1.3 else integral(s)
        return s*(2*mp.pi*g*mp.cot(mp.pi*G)-gp/g), G
    return Q
def minQ(a, X0, X1, N):
    Q = make(a); best = (mp.inf, None, None)
    for j in range(N):
        s = mp.mpf(10)**(X0+(X1-X0)*mp.mpf(j)/(N-1)); q, G = Q(s)
        if q < best[0]: best = (q, s, G)
    return best
if sys.argv[1] == 'global':
    for a in sys.argv[2:]:
        q, s, G = minQ(mp.mpf(a), -3, 6, 181)
        print(f'alpha {a}: min Q en s en [1e-3,1e6] = {mp.nstr(q,8)} (s = {mp.nstr(s,5)}, G = {mp.nstr(G,5)})', flush=True)
else:
    lo, hi = mp.mpf('0.95'), mp.mpf('0.96')
    for it in range(14):
        mid = (lo+hi)/2; q, s, G = minQ(mid, 0, 0.5, 61)
        print(f'alpha {mp.nstr(mid,10)}: min Q en s en [1, 3.16] = {mp.nstr(q,6)} (s = {mp.nstr(s,5)}, G = {mp.nstr(G,5)})', flush=True)
        if q < 0: hi = mid
        else: lo = mid
    print('alpha* en [', mp.nstr(lo,8), ',', mp.nstr(hi,8), ']  (grilla en s de 61 puntos)')
