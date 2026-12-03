"""exp09 (S sólo se exige en R = {λ(x+2+λ) > x(x+1)}, lo que la Prop. 2 no cubre): (1) ¿r_x >= L_x := 2λ/(d + sqrt(d² + 4λ)), d = x+1−λ (tipo Birnbaum)? ¿L es subsolución,
L_x <= λ(1 + L_{x+1})/(x+1)? (2) condición suficiente para H' < 0 con cotas explícitas:
S := −2 − cδ/λ + 2/s_lo + x/(s_lo r_lo) + x/r_lo² < 0, s_lo = max(1 + x/λ, λ sqrt(π/(2x))), r_lo = L_x."""
from mpmath import mp, mpf, sqrt, pi
mp.dps = 40
from exp06_derivada_H import rs

def L(l, x):
    d = x + 1 - l
    return 2 * l / (d + sqrt(d * d + 4 * l))

f1 = f2 = f3 = 0; n = 0; nR = 0; malosR = []; peorS = (mpf(-10) ** 9, None); peorR = (mpf(10) ** 9, None)
for x in list(range(1, 80)) + list(range(80, 2001, 37)):
    for i in range(1, 301):
        l = mpf(x) * i / 300
        r, s, *_ = rs(l, x)
        Lx = L(l, x); n += 1
        if r < Lx: f1 += 1
        if Lx > l * (1 + L(l, x + 1)) / (x + 1): f2 += 1
        c = x * (x + 1) - l * l; d = (x - l) / l
        slo = max(1 + x / l, l * sqrt(pi / (2 * x)))
        S = -2 - c * d / l + 2 / slo + x / (slo * Lx) + x / Lx ** 2
        enR = l * (x + 2 + l) > x * (x + 1)   # región que la Prop. 2 no cubre
        if enR:
            nR += 1
            if S >= 0: f3 += 1; malosR.append((x, float(l)))
            if S > peorS[0]: peorS = (S, (x, float(l)))
        if r / Lx < peorR[0]: peorR = (r / Lx, (x, float(l)))
print(f"{n} puntos (x ≤ 2000, λ ∈ (0, x]): r < L en {f1}; L no subsolución en {f2}; en la región R de la Prop. 2 ({nR} puntos): S >= 0 en {f3}; ejemplos {malosR[:6]}")
print(f"min r/L = {mp.nstr(peorR[0], 6)} en {peorR[1]}; max S = {mp.nstr(peorS[0], 6)} en {peorS[1]}")
