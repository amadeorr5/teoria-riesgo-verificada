"""exp07: tendencia del margen de H' < 0 para x grande, en escala z = (x−λ)/√λ. Normalización: H'/(λ s)
(el término −2λ s domina en la ventana central). Si el máximo tiende a 0 por debajo, la monotonía es delicada."""
from mpmath import mp, mpf, gammainc, exp, log, loggamma, sqrt
mp.dps = 50
from exp06_derivada_H import rs, Hp
for x in [30, 100, 300, 1000, 3000, 10000, 30000]:
    best = (mpf(-10) ** 9, None)
    for i in range(0, 161):
        z = mpf(i) / 40  # z en [0, 4]
        # λ con (x − λ)/√λ = z  ->  λ = ((−z + sqrt(z² + 4x))/2)²
        l = ((-z + sqrt(z * z + 4 * x)) / 2) ** 2
        if l <= 0 or l > x: continue
        r, s, *_ = rs(l, x)
        q = Hp(l, x) / (l * s)
        if q > best[0]: best = (q, float(z))
    print(f"x={x}: max_z H'/(λ s) = {mp.nstr(best[0], 6)} en z = {best[1]}", flush=True)
