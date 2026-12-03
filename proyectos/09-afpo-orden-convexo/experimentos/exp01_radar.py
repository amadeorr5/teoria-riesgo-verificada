"""exp01: reconstruye el ejemplo del radar (gamma1=1, gamma2=3) con 50 digitos.
Regla de Borch con v_i(x)=x^{1+g_i}/(1+g_i): lam*h1^{g1} = h2^{g2}, h1+h2=s.
lam se fija por justicia actuarial E h2(S) = E X2."""
import mpmath as mp
mp.mp.dps = 50
g1, g2 = 1, 3
def bisect(f, lo, hi, it=200):
    # f creciente, f(lo)<0<f(hi)
    lo, hi = mp.mpf(lo), mp.mpf(hi)
    for _ in range(it):
        mid = (lo+hi)/2
        if f(mid) < 0: lo = mid
        else: hi = mid
    return (lo+hi)/2
def h2(s, lam):
    # resolver lam*(s-h)^g1 = h^g2 en (0,s): h^g2 - lam(s-h)^g1 es creciente en h
    return bisect(lambda h: h**g2 - lam*(s-h)**g1, 0, s)
def solve_lam(sup, pr, EX2):
    f = lambda L: sum(p*h2(s, mp.e**L) for s, p in zip(sup, pr)) - EX2
    return mp.e**bisect(f, -30, 30, 120)
EX1 = mp.mpf('3.476')
S, pS = [3, 19], [mp.mpf('0.34'), mp.mpf('0.66')]
T, pT = [3, 10, 28], [mp.mpf('0.34'), mp.mpf('0.33'), mp.mpf('0.33')]
ES = sum(s*p for s, p in zip(S, pS)); ET = sum(s*p for s, p in zip(T, pT))
print('E S =', ES, ' E S~ =', ET)
EX2 = ES - EX1
lam = solve_lam(S, pS, EX2); lt = solve_lam(T, pT, EX2)
print('lam =', mp.nstr(lam, 12), ' lam~ =', mp.nstr(lt, 12))
print('min h2(S)  =', mp.nstr(h2(3, lam), 12))
print('min h2~(S~)=', mp.nstr(h2(3, lt), 12))
print('max h1(S)  =', mp.nstr(19 - h2(19, lam), 12), ' max h1~(S~)=', mp.nstr(28 - h2(28, lt), 12))
