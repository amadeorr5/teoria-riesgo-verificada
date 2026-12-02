"""exp04: N(z) para z < 2^K en punto flotante (FFT) y prueba de conjeturas:
 (a) max_{z < 2^K} N(z) se alcanza en una potencia de 2;
 (b) N(z) <= N(2^K)^{b(z)} para 1 <= z < 2^K (b = popcount), lo que con g >= N(2^K) daría N(z) <= g^{b(z)}."""
import sys
import numpy as np
from scipy.signal import fftconvolve

def mul(a, b, n):
    return fftconvolve(a[:n], b[:n])[:n]

def inv(a, n):
    # inversa de serie con a[0] = 1, Newton
    r = np.array([1.0 / a[0]])
    m = 1
    while m < n:
        m = min(2 * m, n)
        e = mul(a, r, m)
        e = -e
        e[0] += 2.0
        r = mul(r, e, m)
    return r[:n]

def Vser(t, n):
    V = np.zeros(1); V[0] = 1.0
    m = 1
    while m < n:
        m = min(2 * m, n)
        V2 = np.zeros(m)
        idx = np.arange(0, m, 2)
        V2[idx] = np.concatenate([V, np.zeros(m)])[: len(idx)]
        den = np.zeros(m); den[0] = 1.0
        den[1:] -= t * V2[: m - 1]
        V = inv(den, m)
    return V[:n]

def Nser(t, K):
    n = 2 ** K
    V = Vser(t, n)
    P = V.copy()
    for j in range(1, K):
        s = 2 ** j
        Vs = np.zeros(n); Vs[::s] = V[: (n + s - 1) // s]
        P = mul(P, Vs, n)
    return P  # exacto para z < 2^K

if __name__ == "__main__":
    K = int(sys.argv[1]) if len(sys.argv) > 1 else 16
    for t in [0.15, 0.2, 0.24, 0.249, 0.25]:
        N = Nser(t, K + 1)  # z < 2^{K+1}, incluye 2^K
        z = np.arange(2 ** K)
        b = np.array([bin(x).count("1") for x in z])
        gK = N[2 ** K]
        arg = int(np.argmax(N[1: 2 ** K + 1])) + 1
        rat = np.max(N[1: 2 ** K] / gK ** b[1:])
        zr = int(np.argmax(N[1: 2 ** K] / gK ** b[1:])) + 1
        print(f"t={t}: N(2^K)={gK:.6f}, argmax_(1..2^K) N = {arg} (2^{np.log2(arg):.2f}); max N(z)/N(2^K)^b(z) = {rat:.6f} en z={zr} (b={b[zr]})")
