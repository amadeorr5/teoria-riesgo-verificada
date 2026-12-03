"""exp13: frontera de la conjetura original en k = ceil(λ): para k fijo y λ ∈ (k−1, k), G(λ,k) cambia de signo una
sola vez en λ*(k), y c_k := k − λ*(k). Predicción asintótica: c_k → c_∞ = (3π − 4)/(6π − 12) ≈ 0.79199
(no 3/4). (1) unicidad del cambio de signo en grilla; (2) c_k para k grande; (3) ajuste c_k ≈ c_∞ + A/sqrt(k)."""
from mpmath import mp, mpf, gammainc, exp, log, loggamma, findroot, pi, sqrt, nstr
mp.dps = 40

def G(l, k):
    x = k - 1
    a = gammainc(x + 1, l, mp.inf, regularized=True); b = gammainc(x + 1, 0, l, regularized=True)
    m = exp(-l + x * log(l) - loggamma(x + 1))
    return ((x - l) * (x + l) + x) * a * b - l * m * (x * a - l * b)

def lam_star(k):
    lo, hi = mpf(k - 1), mpf(k) - mpf(10) ** -30
    assert G(lo, k) > 0 and G(hi, k) < 0
    for _ in range(120):
        mid = (lo + hi) / 2
        if G(mid, k) > 0: lo = mid
        else: hi = mid
    return (lo + hi) / 2

cinf = (3 * pi - 4) / (6 * pi - 12)

if __name__ == "__main__":
    print("c_inf =", nstr(cinf, 12))
    # (1) unicidad del cambio de signo
    multi = 0
    for k in range(2, 151):
        sg = [G(mpf(k - 1) + mpf(i) / 400, k) > 0 for i in range(1, 400)]
        cambios = sum(1 for i in range(len(sg) - 1) if sg[i] != sg[i + 1])
        if cambios != 1 or not sg[0] or sg[-1]: multi += 1
    print("k en 2..150 sin exactamente un cambio de signo (+ a −) en (k−1, k):", multi)
    # (2) c_k
    for k in [2, 3, 5, 10, 20, 40, 100, 300, 1000, 3000, 10000, 100000, 1000000]:
        ck = k - lam_star(k)
        print(f"k={k}: c_k = {nstr(ck, 10)};  sqrt(k)(c_inf − c_k) = {nstr(sqrt(k) * (cinf - ck), 6)}", flush=True)
