"""exp17 — Fase 2 con θ distintas (conjetura [C], control [N]). Reducido a Σθ = σ ∈ [-2, -1) (cambiando el signo de dos
coordenadas si hace falta). Estructura conjeturada: patas (r_i, l_j, l_k) con r_i = -ρ l_i (como 5.1) que salen de
(-1,-1,-1), ρ = 1, y vuelven a ρ = 1 en l = (-β,-β,-β), con
      β = 2/|σ| - 1     (la ecuación F_i(-β) + F_j(β) + F_k(β) = 2 es la misma para los tres i),
más el bloque [-β, β]^3 de paridad (Corolario 4 reescalado), que aporta β^4/4.
Para cada θ: continuación en l_1 ∈ [-1, -β]; monotonías; valor; LP (exp02, n = 30, 45, extrapolado); dual en grilla."""
import numpy as np, warnings
from scipy.optimize import fsolve
from scipy.integrate import trapezoid
warnings.filterwarnings("ignore")
import exp02_lp_continuo as e

def estructura(th, N=4000):
    th = np.array(th, float); S = th.sum(); beta = 2 / abs(S) - 1
    F = lambda i, x: (x + 1) / 2 + th[i] * (x * x - 1) / 4
    def G(z, l1):
        l = np.array([l1, z[0], z[1]]); r = -z[2] * l
        return [F(i, l[i]) + sum(F(j, r[j]) for j in range(3) if j != i) - 2 for i in range(3)]
    L1 = -1 + (1 - beta) * (1 - np.cos(np.linspace(0, np.pi, N + 1))) / 2   # nodos más densos en los extremos
    z = np.array([-1.0, -1.0, 1.0]); sol = []
    for l1 in L1[1:]:
        z = fsolve(G, z, args=(l1,), xtol=1e-14); sol.append([l1, *z])
    sol = np.array([[-1, -1, -1, 1]] + sol)
    l = sol[:, :3]; rho = sol[:, 3]; r = -rho[:, None] * l; P = -rho * l.prod(1)
    M = np.array([1 - F(i, r[:, i]) for i in range(3)]).T; Stot = M.sum(1)
    mono = dict(l_crece=bool((np.diff(l, axis=0) > -1e-12).all()), M_crece=bool((np.diff(M, axis=0) > -1e-12).all()),
                P_baja=bool((np.diff(P) < 1e-12).all()), rho_min=rho.min(), fin=(l[-1], rho[-1]))
    V = trapezoid(P, Stot) + beta**4 / 4
    return dict(beta=beta, V=V, l=l, r=r, P=P, mono=mono, masa_bloque=1 - Stot[-1])

def dual_grilla(th, est, n=41):
    beta = est['beta']; l, r, P = est['l'], est['r'], est['P']; xb = np.linspace(-beta, beta, 401)[1:-1]
    Phis = []
    for i in range(3):
        X = np.concatenate([l[:, i], xb, r[:, i]]); D = np.concatenate([P / l[:, i], xb * np.abs(xb), P / r[:, i]])
        o = np.argsort(X); X, D = X[o], D[o]
        Phis.append((X, np.concatenate([[0], np.cumsum((D[1:] + D[:-1]) / 2 * np.diff(X))])))
    ph = lambda i, x: np.interp(x, *Phis[i])
    c = -(ph(0, 1) + ph(1, -1) + ph(2, -1) - 1)       # g = 0 en (1,-1,-1), comienzo de la pata 1
    gr = np.linspace(-1, 1, n); X, Y, Z = np.meshgrid(gr, gr, gr, indexing='ij')
    g = ph(0, X) + ph(1, Y) + ph(2, Z) + c - X * Y * Z
    return g.min(), [ph(0, a) + ph(1, b) + ph(2, d) + c - a * b * d for a, b, d in [(1, -1, -1), (-1, 1, -1), (-1, -1, 1), (1, 1, 1)]]

for th in [(-0.5, -0.5, -0.5), (-1.0, -0.6, -0.3), (-0.95, -0.95, 0.0), (-0.9, -0.9, -0.1), (-0.7, -0.5, -0.1), (-1.0, -0.9, -0.05)]:
    est = estructura(th); mo = est['mono']
    gmin, esq = dual_grilla(th, est)
    v = [e.resolver(th, n, +1)[0] for n in (30, 45)]; ext = v[1] + (v[1] - v[0]) * (1 / 45**2) / (1 / 30**2 - 1 / 45**2)
    print("θ = %-20s Σθ = %.2f β = %.5f | l crece %s, M crece %s, P baja %s, ρ_min = %.4f, fin l = %s ρ = %.6f, masa bloque %.5f (β = %.5f)"
          % (th, sum(th), est['beta'], mo['l_crece'], mo['M_crece'], mo['P_baja'], mo['rho_min'], np.round(mo['fin'][0], 6), mo['fin'][1], est['masa_bloque'], est['beta']))
    print("     M3 estructura = %.6f | LP 30, 45: %.5f %.5f extrap %.5f | min g grilla 41³ = %.1e ; g en esquinas pares = %s"
          % (est['V'], v[0], v[1], ext, gmin, np.round(esq, 4)), flush=True)
