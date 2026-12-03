"""exp09 — Patas generales más bloque log-mezclable para marginales lineales DISTINTAS (régimen tipo A).
Estructura (TEOREMA.md, Teorema 5): parámetro ρ de 1 a ρ_T; coordenadas bajas l_i(ρ) < 0 y altas r_i = -ρ l_i, con
  F_i(l_i) + F_j(-ρ l_j) + F_k(-ρ l_k) = 2 (i = 1, 2, 3)   [masa de la pata de tipo i: M_i = 1 - F_i(r_i)],
producto común P(ρ) = -ρ l1 l2 l3 en las tres patas. Bloque: X_i en [l_i(ρ_T), r_i(ρ_T)], con
Σ log|X_i| = log κ, κ = -P(ρ_T), y ρ_T fijado por la condición de media Σ E[log|X_i| | bloque] = log κ.
Calcula el valor, compara con el LP y chequea numéricamente el dual φ_i' = P(x)/x [N].
Uso: python exp09_patas_generales.py θ1 θ2 θ3"""
import sys, numpy as np
from scipy.optimize import fsolve, brentq, minimize
from scipy.integrate import quad
TH = np.array([float(v) for v in sys.argv[1:4]]) if len(sys.argv) > 3 else np.array([-0.99, -0.98, -0.97])
F = lambda i, x: (x + 1) / 2 + TH[i] * (x * x - 1) / 4
f = lambda i, x: (1 + TH[i] * x) / 2
def eqs(l, rho): return [F(i, l[i]) + sum(F(j, -rho * l[j]) for j in range(3) if j != i) - 2 for i in range(3)]
import warnings; warnings.filterwarnings("ignore")
# camino calculado una vez, por continuación desde ρ = 1 (l = -1)
RG = np.linspace(1, -0.6, 3201); LG = []; l = np.array([-1.0, -1, -1])
for r in RG:
    l = fsolve(eqs, l, args=(r,), xtol=1e-15); LG.append(l.copy())
LG = np.array(LG)
def L(rho):
    k = int(np.argmin(np.abs(RG - rho)))
    return fsolve(eqs, LG[k], args=(rho,), xtol=1e-15)
def M(rho): l = L(rho); return np.array([1 - F(i, -rho * l[i]) for i in range(3)])
def P(rho): return -rho * L(rho).prod()
def Ecut(rho):
    l = L(rho); m = 1 - M(rho).sum(); kap = -P(rho)
    return sum(quad(lambda x: np.log(-x) * f(i, x), l[i], -rho * l[i])[0] for i in range(3)) / m - np.log(kap)
rT = brentq(Ecut, -0.6, -1e-3, xtol=1e-13)
lT = L(rT); kap = -P(rT); mT = 1 - M(rT).sum()
print("θ =", TH, " ρ_T =", rT, " l(ρ_T) =", lT, " r(ρ_T) =", -rT * lT, " κ =", kap, " masa del bloque =", mT, " masas de patas =", M(rT), flush=True)
sel = RG > rT; rs = np.concatenate([RG[sel], [rT]]); Ls = np.vstack([LG[sel], lT])
Ps = -rs * Ls.prod(axis=1); Mi = np.array([[1 - F(i, -r * l[i]) for i in range(3)] for r, l in zip(rs, Ls)])
V = np.trapezoid(Ps, Mi.sum(axis=1)) - kap * mT
print("M_3 (estructura) ≈", V)
print("chequeos: ρ_T en (-1,0):", -1 < rT < 0, "; P estrictamente monótona:", np.all(np.diff(Ps) < 0),
      "; masas estrictamente crecientes:", np.all(np.diff(Mi, axis=0) > 0), "; l_i estrictamente crecientes:", np.all(np.diff(Ls, axis=0) > 0), flush=True)
xs = np.linspace(-1, 1, 8001); phis = []
for i in range(3):
    lo = Ls[:, i]; hi = -rs * lo
    d = np.where(xs <= lo[-1], np.interp(xs, lo, Ps) / xs, np.where(xs <= hi[-1], -kap / xs, np.interp(xs, hi[::-1], Ps[::-1]) / np.where(xs == 0, 1, xs)))
    phis.append(np.concatenate([[0], np.cumsum((d[1:] + d[:-1]) / 2 * np.diff(xs))]))
I = [p[-1] for p in phis]; print("∫φ_i' (deben coincidir):", I)
c = 1 - (phis[0][0] + phis[1][0] + phis[2][-1])
phi = [lambda x, p=p, i=i: np.interp(x, xs, p) + (c if i == 0 else 0) for i, p in enumerate(phis)]
g = lambda v: phi[0](v[0]) + phi[1](v[1]) + phi[2](v[2]) - v[0] * v[1] * v[2]
print("g en esquinas (-1,-1,1), (-1,1,-1), (1,-1,-1), (1,1,1):", [float(g(np.array(t))) for t in [(-1, -1, 1), (-1, 1, -1), (1, -1, -1), (1, 1, 1)]])
G = np.linspace(-1, 1, 101); A3 = [phi[i](G) for i in range(3)]
X, Y, Z = np.meshgrid(G, G, G, indexing='ij')
gap = A3[0][:, None, None] + A3[1][None, :, None] + A3[2][None, None, :] - X * Y * Z
rng = np.random.default_rng(0)
loc = min(minimize(g, rng.uniform(-1, 1, 3), bounds=[(-1, 1)] * 3).fun for _ in range(200))
print("min g grilla = %.2e ; min g local = %.2e" % (gap.min(), loc))
D = sum(np.trapezoid(phi[i](xs) * f(i, xs), xs) for i in range(3))
print("dual Σ E φ_i =", D)
