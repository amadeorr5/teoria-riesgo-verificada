# Proyecto 26: la hipótesis MLR no se puede sacar sin más. Lognormal(0, sigma = theta), que no es MLR en sigma.
# Grupos (0,1,2,4), ventana [0.5, 3.5]; g calculada con 40 dígitos (mpmath).
import mpmath as mp
mp.mp.dps = 40
def F(x, s): return mp.mpf(0) if x <= 0 else mp.ncdf(mp.log(x)/s)
def g(c, t, T, s):
    W = M = mp.mpf(0)
    for i in range(1, len(c)):
        lo, hi = max(c[i-1], t), min(c[i], T)
        if hi <= lo: continue
        w = mp.mpf(hi-lo)/(c[i]-c[i-1])*(F(c[i], s)-F(c[i-1], s)); W += w; M += w*(mp.mpf(lo)+hi)/2
    return M/W
c, t, T = (0, 1, 2, 4), mp.mpf('0.5'), mp.mpf('3.5')
for s in ['0.1', '0.5', '1', '2', '4', '8']:
    print('sigma =', s, ' g =', mp.nstr(g(c, t, T, mp.mpf(s)), 12))
