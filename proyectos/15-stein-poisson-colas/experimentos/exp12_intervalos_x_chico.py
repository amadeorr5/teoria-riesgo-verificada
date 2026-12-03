"""exp12: verificación rigurosa (mpmath.iv) de la Conjetura 4.2 corregida para 1 <= x <= 95 (k = x+1) y
λ ∈ [λ0(x), x], con λ0(x) = [−(x+2) + sqrt(5x²+8x+4)]/2 (para λ <= λ0 vale la Prop. 2).
Se verifica Fm := r(λ² + c s) − λ x s > 0 (forma (⋆), Lema 1; c > 0 en todo el rango), con
  s(λ) = Σ_{j=0}^{x} x!/((x−j)! λ^j)  (decreciente en λ),   r(λ) = Σ_{j>=1} λ^j x!/(x+j)! = e^λ x!/λ^x − s (creciente),
  c = x(x+1) − λ² (decreciente).
En una caja [u, v]: Fm >= r(u)(u² + c(v) s(v)) − v x s(u). Los valores en los extremos se calculan con intervalos
(cotas rigurosas). Bisección adaptativa."""
import sys
from mpmath import iv, mpf, mp, nstr
from math import factorial
iv.dps = 60; mp.dps = 60

def s_r(l, x):
    L = iv.mpf(l)
    s = iv.mpf(0); term = iv.mpf(1)
    for j in range(0, x + 1):
        if j > 0: term = term * (x - j + 1) / L
        s = s + term
    r = iv.exp(L) * factorial(x) / L ** x - s
    return s, r

def verifica(x):
    l0 = (-(x + 2) + mp.sqrt(5 * x * x + 8 * x + 4)) / 2
    a = mpf(l0) * (1 - mpf(10) ** -30)
    cache = {}
    def SR(l):
        if l not in cache: cache[l] = s_r(l, x)
        return cache[l]
    pila = [(a, mpf(x))]; cajas = 0; minf = mpf(10) ** 30
    while pila:
        u, v = pila.pop(); cajas += 1
        su, ru = SR(u); sv, rv = SR(v)
        cv = x * (x + 1) - iv.mpf(v) ** 2
        assert cv.a > 0 and ru.a > 0
        low = ru.a * (iv.mpf(u) ** 2 + cv * sv.a) - iv.mpf(v) * x * su.b
        if low.a > 0:
            minf = min(minf, mpf(low.a)); continue
        if v - u < mpf(10) ** -15:
            return False, cajas, (u, v, low)
        m = (u + v) / 2; pila += [(u, m), (m, v)]
    return True, cajas, minf

if __name__ == "__main__":
    xs = range(int(sys.argv[1]), int(sys.argv[2]) + 1) if len(sys.argv) > 2 else range(1, 96)
    tot = 0
    for x in xs:
        ok, cajas, info = verifica(x); tot += cajas
        print(f"x={x}: {'OK' if ok else 'FALLA ' + str(info)} ({cajas} cajas); mínima cota inferior de Fm {nstr(info, 4) if ok else ''}", flush=True)
        if not ok: break
    print("total cajas", tot)
