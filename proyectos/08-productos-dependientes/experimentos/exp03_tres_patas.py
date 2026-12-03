"""exp03 — Marginales idénticas con densidad f(x) = (1 - x)/2 en [-1,1] (θ = -1), d = 3, cota superior M_3.
Conjetura [C]: el óptimo tiene tres patas. Se elige K uniforme en {1,2,3} y U ~ U[0, 2/3]; las dos coordenadas != K
valen Q(U) y X_K = Q(1 - U/2), con Q(u) = 1 - 2 sqrt(1-u).
  M_3 = (3/2) ∫_0^{2/3} Q(u)^2 Q(1-u/2) du.
Potencial dual: φ'(Q(u)) = Q(u) Q(1-u/2) para u ∈ [0,2/3], y φ'(Q(w)) = Q(2-2w)^2 para w ∈ [2/3,1]; la constante sale
de 2φ(a)+φ(b) = a^2 b en una pata. Certificado: φ(x)+φ(y)+φ(z) >= xyz en [-1,1]^3 => M_3 <= 3 E φ(X).
Compara con el LP multimarginal y chequea la desigualdad dual en una grilla [N]."""
import numpy as np, sympy as sp
from scipy.integrate import quad
Q = lambda u: 1 - 2 * np.sqrt(1 - u)
Fc = lambda x: (1 + x) * (3 - x) / 4
M = 1.5 * quad(lambda u: Q(u) ** 2 * Q(1 - u / 2), 0, 2 / 3)[0]
print("M_3 (tres patas) =", M)
# forma cerrada simbólica
u = sp.symbols('u', positive=True)
Qs = lambda v: 1 - 2 * sp.sqrt(1 - v)
Ms = sp.nsimplify(sp.simplify(sp.Rational(3, 2) * sp.integrate(sp.expand(Qs(u) ** 2 * Qs(1 - u / 2)), (u, 0, sp.Rational(2, 3)))))
print("forma cerrada:", sp.simplify(Ms), "=", float(Ms))
# potencial φ por integración numérica de φ'
xs = np.linspace(-1, 1, 4001)
uq = Fc(xs)
dphi = np.where(uq <= 2 / 3, xs * Q(1 - uq / 2), Q(np.clip(2 - 2 * uq, 0, 1)) ** 2)
phi = np.concatenate([[0], np.cumsum((dphi[1:] + dphi[:-1]) / 2 * np.diff(xs))])
# constante: 2φ(a)+φ(b) = a^2 b en u = 0: a = -1, b = Q(1) = 1
ia, ib = 0, len(xs) - 1
c = (xs[ia] ** 2 * xs[ib] - 2 * phi[ia] - phi[ib]) / 3
phi = phi + c
# chequeo dual en grilla gruesa
g = np.arange(0, 4001, 40)
X, Y, Z = np.meshgrid(xs[g], xs[g], xs[g], indexing='ij')
gap = phi[g][:, None, None] + phi[g][None, :, None] + phi[g][None, None, :] - X * Y * Z
print("min de φ(x)+φ(y)+φ(z)-xyz en la grilla:", gap.min())
# valor dual 3 E φ(X)
Ephi = np.trapezoid(phi * (1 - xs) / 2, xs)
print("3 E φ(X) =", 3 * Ephi)
k = np.unravel_index(np.argmin(gap), gap.shape)
print("violación máxima en (x,y,z) =", xs[g][k[0]], xs[g][k[1]], xs[g][k[2]])
import exp02_lp_continuo as e
for n in [20, 30, 40]:
    Mlp, _, _ = e.resolver((-1.0, -1.0, -1.0), n, +1)
    print("LP n=%d: M ≈ %.5f" % (n, Mlp))
