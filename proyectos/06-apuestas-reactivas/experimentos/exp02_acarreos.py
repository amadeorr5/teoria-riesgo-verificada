"""exp02: g(t) = lim_k N(2^k) por la cadena de acarreos (de arriba hacia abajo).
N(m) = sum_{alpha: sum alpha_j 2^j = m} t^{sum alpha} prod_{j>=1} C(alpha_{j-1}+alpha_j, alpha_j)   (paper, (5.7)).
Para m = 2^r: acarreos e_0 = 1, e_1, ..., (e_{i+1} en [1, 2 e_i]) y luego cero; alpha = 2 e_i - e_{i+1}.
W(e, a) = C(2e + a, a) + sum_{e'=1}^{2e} t^{e'} C(2e - e' + a, a) W(e', 2e - e');  g = t + t^2 W(1, 0).
(1) coeficientes c_n de g por DP exacta en grado; (2) cotas inferiores de g(t) con acarreo <= E."""
import sys
from math import comb
from functools import lru_cache

def coefs(M):
    # P[e][a] = polinomio (lista hasta grado M) de W(e,a), grado contado por sum e' (sin el t^2 inicial)
    # se calcula por grado: W(e,a)_n = [n==0]C(2e+a,a) + sum_{e'} C(..) W(e', 2e-e')_{n-e'}
    import collections
    memo = {}
    def W(e, a, n):
        if n < 0: return 0
        key = (e, a, n)
        if key in memo: return memo[key]
        s = comb(2 * e + a, a) if n == 0 else 0
        for e2 in range(1, min(2 * e, n) + 1):
            s += comb(2 * e - e2 + a, a) * W(e2, 2 * e - e2, n - e2)
        memo[key] = s
        return s
    sys.setrecursionlimit(100000)
    c = [0, 1] + [W(1, 0, n - 2) for n in range(2, M + 1)]
    return c

if __name__ == "__main__":
    M = int(sys.argv[1]) if len(sys.argv) > 1 else 40
    c = coefs(M)
    print("c_n =", c)
    for n in range(10, M + 1, 10):
        print(n, c[n], "c_n/4^n * n^1.5 =", c[n] / 4 ** n * n ** 1.5)
