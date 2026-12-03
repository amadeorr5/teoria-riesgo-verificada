"""exp11: verificación con aritmética de intervalos (mpmath.iv) de Φ(w, ε) < 0 en [0, 8] × [0, 0.13] (ε ≤ 0.13 ⇔ λ ≥ 59.2, garantizado si x ≥ 97).
Φ es S2 (Cor. 10, con s_lo = λ sqrt(π/(2x))) escrito en ε = 1/sqrt(λ), w = (x−λ)/sqrt(λ), ρ = x/λ = 1 + wε,
v = w + ε, ℓ(v) = (sqrt(v²+4) − v)/2 (L = sqrt(λ) ℓ(v)):
 Φ = −2 − w²(ρ+1) − wρε + sqrt(2ρ/π)·max(0, (2−ρ)ε − w(ρ+1) + ρ/ℓ(v)) + ρ/ℓ(v)² − ρε/ℓ(v).
(1) chequeo de la identidad Φ = S2 en puntos al azar; (2) bisección adaptativa con intervalos."""
import random
from mpmath import mp, mpf, iv, sqrt, pi, nstr

def ell(v, M=mp):
    return (M.sqrt(v * v + 4) - v) / 2

def Phi(w, e, M=mp):
    rho = 1 + w * e; v = w + e; l = ell(v, M)
    inner = (2 - rho) * e - w * (rho + 1) + rho / l
    if M is iv:
        inner = iv.mpf([max(0, inner.a), max(0, inner.b)])
    else:
        inner = max(0, inner)
    return -2 - w * w * (rho + 1) - w * rho * e + M.sqrt(2 * rho / M.pi) * inner + rho / l ** 2 - rho * e / l

def S2_gauss(l, x):
    c = x * (x + 1) - l * l; d = (x - l) / l
    L = (sqrt((x + 1 - l) ** 2 + 4 * l) - (x + 1 - l)) / 2
    slo = l * sqrt(pi / (2 * x))
    return -2 - c * d / l + max(0, (2 * l - c) / l + x / L) / slo + (x / L ** 2) * (1 - L / l)

if __name__ == "__main__":
    mp.dps = 30
    rnd = random.Random(0); err = 0
    for _ in range(2000):
        x = rnd.randint(38, 5000); l = mpf(rnd.uniform(0.62 * x, x))  # identidad algebraica: vale en cualquier punto
        w = (x - l) / sqrt(l); e = 1 / sqrt(l)
        err = max(err, abs(Phi(w, e) - S2_gauss(l, x)))
    print("identidad Φ = S2 (s_lo gaussiana): error máximo", nstr(err, 3))
    iv.dps = 30
    pila = [((mpf(0), mpf(8)), (mpf(0), mpf("0.13")))]; cajas = 0; maxsup = mpf(-100)
    while pila:
        (w0, w1), (e0, e1) = pila.pop(); cajas += 1
        val = Phi(iv.mpf([w0, w1]), iv.mpf([e0, e1]), iv)
        if val.b < 0:
            maxsup = max(maxsup, mpf(val.b)); continue
        if w1 - w0 < mpf(10) ** -6:
            print("NO VERIFICADA", w0, w1, e0, e1, val); break
        if (w1 - w0) >= (e1 - e0):
            wm = (w0 + w1) / 2; pila += [((w0, wm), (e0, e1)), ((wm, w1), (e0, e1))]
        else:
            em = (e0 + e1) / 2; pila += [((w0, w1), (e0, em)), ((w0, w1), (em, e1))]
    else:
        print(f"Φ < 0 verificada con intervalos en [0,8]×[0,0.13]: {cajas} cajas; máximo de las cotas superiores = {nstr(maxsup, 5)}")
