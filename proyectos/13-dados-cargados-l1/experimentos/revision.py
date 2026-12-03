"""Revisión independiente del Proyecto 13 (cota inferior (4√3−6)/(2n−1), Metya–Mukherjee Conj. 4.7).
No importa código del autor.
  1. Identidades exactas (sympy): κ = 2√3−3 cumple 4(1−κ) = (1+κ)²; 2κ = 4√3−6; la familia (22) del paper da ‖p∗q−u‖₁ = 1/(2n−1).
  2. Cadena de la prueba en instancias al azar: L1 ≥ 2|r_k−u|, L1 = 2·déficit, c ≥ 2√(ab), y L1 ≥ 2κu.
  3. Mínimo numérico (multiarranque, L-BFGS-B sobre softmax): n = 2 con grilla fina; n = 3..7 local.
     Se informa min L1·(2n−1): debe ser ≥ 0,9282 (cota) y, si la conjetura es cierta, ≥ 1 para n ≥ 3.
Uso: python revision.py"""
import numpy as np, sympy as sp
from scipy.optimize import minimize

ok_all = True
def check(c, msg):
    global ok_all
    print(("OK   " if c else "FALLA") + "  " + msg, flush=True); ok_all &= bool(c)

k = 2 * sp.sqrt(3) - 3
check(sp.simplify(4 * (1 - k) - (1 + k) ** 2) == 0 and sp.simplify(2 * k - (4 * sp.sqrt(3) - 6)) == 0 and 0 < k < 1,
      f"κ = 2√3−3 = {float(k):.6f}: 4(1−κ) = (1+κ)², 2κ = 4√3−6 = {float(2*k):.6f}")
t = sp.symbols("t")
okf = True
for n in range(3, 9):
    m = 2 * n - 1
    p = [sp.Rational(1, 2)] + [0] * (n - 2) + [sp.Rational(1, 2)]
    q = [t / m] + [sp.Rational(2, m)] * (n - 2) + [(3 - t) / m]
    r = [sum(p[i] * q[kk - i] for i in range(n) if 0 <= kk - i < n) for kk in range(m)]
    for tv in (1, sp.Rational(3, 2), 2):
        L1 = sum(abs(sp.nsimplify(ri.subs(t, tv)) - sp.Rational(1, m)) for ri in r)
        okf &= (L1 == sp.Rational(1, m)) and sum(qq.subs(t, tv) for qq in q) == 1
check(okf, "familia (22) del paper: ‖p∗q(t) − u‖₁ = 1/(2n−1) exacto para n = 3..8, t ∈ {1, 3/2, 2}")

s2 = (3 - sp.sqrt(3)) / 3   # n = 2, p = q = (s, 1−s): la cota se alcanza
r2 = [s2**2, 2 * s2 * (1 - s2), (1 - s2)**2]
L1_2 = sum(sp.Abs(sp.nsimplify(ri) - sp.Rational(1, 3)) for ri in r2)
check(sp.simplify(L1_2 - (4 * sp.sqrt(3) - 6) / 3) == 0,
      "n = 2: con p = q = (s, 1−s), s = (3−√3)/3, ‖p∗q − u‖₁ = (4√3−6)/3 exacto: la cota es ALCANZADA para n = 2")

rng = np.random.default_rng(1)
kf = float(k); okc = True; peor = np.inf
for _ in range(20000):
    n = int(rng.integers(2, 10)); m = 2 * n - 1; u = 1 / m
    a_ = rng.dirichlet(np.ones(n) * rng.choice([0.2, 1, 5])); b_ = rng.dirichlet(np.ones(n) * rng.choice([0.2, 1, 5]))
    r = np.convolve(a_, b_); L1 = np.abs(r - u).sum()
    okc &= L1 >= 2 * np.abs(r - u).max() - 1e-12 and abs(L1 - 2 * np.maximum(u - r, 0).sum()) < 1e-12
    okc &= r[n - 1] ** 2 >= 4 * r[0] * r[-1] - 1e-15 and L1 >= 2 * kf * u - 1e-12
    peor = min(peor, L1 * m)
check(okc, f"cadena de la prueba en 20000 instancias (n = 2..9); min L1·(2n−1) = {peor:.4f} ≥ {2*kf:.4f}")


def L1f(z, n):
    p = np.exp(z[:n] - z[:n].max()); p /= p.sum(); q = np.exp(z[n:] - z[n:].max()); q /= q.sum()
    return np.abs(np.convolve(p, q) - 1 / (2 * n - 1)).sum()


# n = 2: grilla exacta en (p0, q0)
g = np.linspace(0, 1, 2001); P0, Q0 = np.meshgrid(g, g)
r0 = P0 * Q0; r2 = (1 - P0) * (1 - Q0); r1 = 1 - r0 - r2
m2 = (np.abs(r0 - 1/3) + np.abs(r1 - 1/3) + np.abs(r2 - 1/3)).min() * 3
res = {2: m2}
for n in range(3, 8):
    best = np.inf
    for s in range(300):
        z0 = rng.normal(0, 2, 2 * n)
        rr = minimize(L1f, z0, args=(n,), method="Powell", options={"xtol": 1e-10, "ftol": 1e-13, "maxfev": 40000})
        best = min(best, rr.fun * (2 * n - 1))
    res[n] = best
print("   min L1·(2n−1) hallado:", {n: round(v, 6) for n, v in res.items()})
check(all(v >= 2 * kf - 1e-9 for v in res.values()), "mínimos numéricos ≥ cota 0,928203 para n = 2..7")
check(all(v >= 1 - 1e-6 for n, v in res.items() if n >= 3), "para n = 3..7 el mínimo hallado es ≥ 1 (consistente con la conjetura)")
print(f"   n = 2: mínimo de la grilla L1·3 = {m2:.6f} (la conjetura del paper es para n ≥ 3)")
print("\nRESULTADO:", "TODO OK" if ok_all else "HAY FALLAS")
