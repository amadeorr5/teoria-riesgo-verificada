# Proyecto 30: alpha* refinado: para cada alpha, minimiza Q(s) en s (búsqueda de sección áurea en [1.2, 1.7]); bisección en alpha.
import mpmath as mp, sys
sys.argv = ['x', 'none']
exec(open('exp02_umbral.py', encoding='utf-8').read().split("if sys.argv[1] == 'global'")[0])
mp.mp.dps = 30
def minQ_fino(a):
    Q = make(a); lo, hi = mp.mpf('1.2'), mp.mpf('1.7'); ph = (mp.sqrt(5)-1)/2
    c, d = hi-ph*(hi-lo), lo+ph*(hi-lo); fc, fd = Q(c)[0], Q(d)[0]
    for _ in range(40):
        if fc < fd: hi, d, fd = d, c, fc; c = hi-ph*(hi-lo); fc = Q(c)[0]
        else: lo, c, fc = c, d, fd; d = lo+ph*(hi-lo); fd = Q(d)[0]
    return min(fc, fd), (c+d)/2
lo, hi = mp.mpf('0.955'), mp.mpf('0.956')
for it in range(16):
    mid = (lo+hi)/2; q, s = minQ_fino(mid)
    if q < 0: hi = mid
    else: lo = mid
print('alpha* en [', mp.nstr(lo, 9), ',', mp.nstr(hi, 9), '], minimizador s ~', mp.nstr(s, 6))
