"""exp10: condición suficiente refinada para H' < 0 (ver PRUEBA §6):
  Q = −2 − cδ/λ + [(2λ − c)/λ + x/r]/s + (x/r²)(1 − r/λ)   (identidad exacta),
y como r ≤ λ, los términos en r decrecen en r:
  S2 := −2 − cδ/λ + max(0, (2λ − c)/λ + x/L)/s_lo + (x/L²)(1 − L/λ)  >=  Q.
Se chequea S2 < 0 en R = {λ ≤ x, λ(x+2+λ) > x(x+1)} y se compara con Q."""
from mpmath import mp, mpf, sqrt, pi, nstr
mp.dps = 30
from exp06_derivada_H import rs, Hp

def L(l, x):
    d = x + 1 - l
    return 2 * l / (d + sqrt(d * d + 4 * l))

def S2(l, x):
    c = x * (x + 1) - l * l; d = (x - l) / l; Lx = L(l, x)
    slo = max(1 + x / l, l * sqrt(pi / (2 * x)))
    return -2 - c * d / l + max(0, (2 * l - c) / l + x / Lx) / slo + (x / Lx ** 2) * (1 - Lx / l)

if __name__ == "__main__":
    nR = malos = 0; peor = (mpf(-10) ** 9, None); err = 0
    for x in list(range(1, 100)) + list(range(100, 3001, 29)):
        for i in range(1, 401):
            l = mpf(x) * i / 400
            if not (l * (x + 2 + l) > x * (x + 1)): continue
            nR += 1
            v = S2(l, x)
            if v >= 0: malos += 1
            if v > peor[0]: peor = (v, (x, float(l)))
            if i % 37 == 0:
                r, s, *_ = rs(l, x)
                Q = Hp(l, x) / (l * s)
                c = x * (x + 1) - l * l; dd = (x - l) / l
                Qf = -2 - c * dd / l + ((2 * l - c) / l + x / r) / s + (x / r ** 2) * (1 - r / l)
                err = max(err, abs(Q - Qf))
    print(f"identidad de Q (muestras): error {nstr(err, 3)}")
    print(f"R: {nR} puntos; S2 >= 0 en {malos}; max S2 = {nstr(peor[0], 5)} en {peor[1]}")
