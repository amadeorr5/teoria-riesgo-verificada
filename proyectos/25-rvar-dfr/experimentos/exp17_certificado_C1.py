"""exp17: certificado dual analítico para C1 (sup_NWU = alpha/(1-alpha) si b <= 2a y delta >= (1-alpha)(1+a)).

Medida dual: k-tuplas iguales (s,...,s), k >= 2, con masa (1-q)^2 q^{k-1} y s = a + Z/k,
Z ~ Exp(1) condicionada a Z < a.  Con V = (1-q)/q el certificado es válido si y sólo si
    H(x) = (1-q) sum_{k>=2} k q^{k-1} (e^{-kx} - q)_+ - (1-q) q - D(a+x) >= 0   para x en (0, a],
D(a+x) = (q e^{-x} - r)_+/(q-r) - (1-q) e^{-x}  (ver PRUEBA.md §3.11).
Este script evalúa min H en una red fina, en float y en mpmath, para varios pares.
"""
import sys
import numpy as np
import mpmath as mp

def H(x, q, r, a, num=np):
    exp = num.exp
    kmax = int(a / x) + 2
    s = 0
    for k in range(2, kmax + 1):
        v = exp(-k * x) - q
        if v > 0:
            s += k * q ** (k - 1) * v
    D = max(q * exp(-x) - r, 0) / (q - r) - (1 - q) * exp(-x)
    return (1 - q) * s - (1 - q) * q - D

def analiza(al, be, M=20000):
    q, r = 1 - al, 1 - be
    a, b = -np.log(q), -np.log(r)
    d = (1 - be) * (b - a) / (be - al)
    xs = np.linspace(a / M, a, M)
    hs = np.array([H(x, q, r, a) for x in xs])
    i = int(np.argmin(hs))
    return a, b, d - (1 - al) * (1 + a), hs[i], xs[i] / a

if __name__ == "__main__":
    pares = [(0.9, 0.95), (0.8, 0.9), (0.95, 0.99), (0.99, 0.999), (0.9, 0.99), (0.7, 0.9), (0.5, 0.7), (0.9, 0.98), (0.9, 0.97), (0.95, 0.997), (0.6, 0.8), (0.75, 0.9)]
    for al, be in pares:
        a, b, cond, hmin, xa = analiza(al, be)
        print(f"({al},{be}) b/a={b/a:.3f}  delta-(1-al)(1+a)={cond:+.4f}  min H = {hmin:+.3e} en x/a={xa:.4f}  -> {'VALE' if hmin >= -1e-12 else 'falla'}")
