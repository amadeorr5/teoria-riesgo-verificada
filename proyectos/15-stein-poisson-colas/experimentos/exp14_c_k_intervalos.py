"""exp14: encierro riguroso de la frontera en k = ceil(λ), para 2 <= k <= K. Sea x = k − 1 y λ ∈ [x, k].
Con G/m² = s(c r − λ x) + λ² r (Lema 1), s = Σ_{j<=x} x!/((x−j)!λ^j) decreciente, r = e^λ x!/λ^x − s creciente,
c = x(x+1) − λ² decreciente: en una caja [u, v] se encierra G/m² combinando los intervalos [s(v), s(u)],
[r(u), r(v)], [c(v), c(u)] y [u, v] (todo riguroso). Para la derivada se usa
  d(G/m²)/dλ = s'(c r − λx) + s(c' r + c r' − x) + 2λ r + λ² r',  con  s' = −1 − sδ,  r' = 1 − rδ,  δ = (x−λ)/λ,
encerrada igual. Se verifica: G > 0 en [x, λ_lo], G < 0 en [λ_hi, k] y d(G/m²)/dλ < 0 en [λ_lo, λ_hi]
(raíz única). Resultado: c_k ∈ [k − λ_hi, k − λ_lo]."""
import sys
from mpmath import iv, mpf, mp, nstr
from math import factorial
iv.dps = 60; mp.dps = 60
from exp13_c_k import lam_star

def s_r(l, x):
    L = iv.mpf(l); s = iv.mpf(0); term = iv.mpf(1)
    for j in range(0, x + 1):
        if j > 0: term = term * (x - j + 1) / L
        s = s + term
    return s, iv.exp(L) * factorial(x) / L ** x - s

def caja(u, v, x, SR):
    su, ru = SR(u); sv, rv = SR(v)
    S = iv.mpf([sv.a, su.b]); R = iv.mpf([ru.a, rv.b]); Lm = iv.mpf([u, v])
    C = x * (x + 1) - Lm * Lm
    val = S * (C * R - Lm * x) + Lm * Lm * R
    d = (x - Lm) / Lm
    der = (-1 - S * d) * (C * R - Lm * x) + S * (-2 * Lm * R + C * (1 - R * d) - x) + 2 * Lm * R + Lm * Lm * (1 - R * d)
    return val, der

def verifica(k, tol=mpf(10) ** -25):
    x = k - 1
    cache = {}
    def SR(l):
        if l not in cache: cache[l] = s_r(l, x)
        return cache[l]
    ls = lam_star(k)
    lo, hi = ls - tol, ls + tol
    def signo(a, b, quiero, campo):
        pila = [(a, b)]; n = 0
        while pila:
            u, v = pila.pop(); n += 1
            val, der = caja(u, v, x, SR)
            z = val if campo == "val" else der
            if (quiero > 0 and z.a > 0) or (quiero < 0 and z.b < 0): continue
            if v - u < mpf(10) ** -40: return False, n
            m = (u + v) / 2; pila += [(u, m), (m, v)]
        return True, n
    ok1, n1 = signo(mpf(x), lo, +1, "val")
    ok2, n2 = signo(hi, mpf(k), -1, "val")
    ok3, n3 = signo(lo, hi, -1, "der")
    return ok1 and ok2 and ok3, n1 + n2 + n3, (k - hi, k - lo)

if __name__ == "__main__":
    K = int(sys.argv[1]) if len(sys.argv) > 1 else 200
    for k in range(2, K + 1):
        ok, n, (c0, c1) = verifica(k)
        print(f"k={k}: {'OK' if ok else 'NO'} ({n} cajas); c_k ∈ [{nstr(c0, 22)}, {nstr(c1, 22)}]", flush=True)
        if not ok: break
