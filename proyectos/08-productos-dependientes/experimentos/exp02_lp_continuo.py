"""exp02 — M_3 y m_3 para las densidades lineales f_i(x) = (1 + θ_i x)/2 en [−1,1] (Blier-Wong–Chen, Ej. 1 y Tabla 3),
por LP de transporte multimarginal con marginales discretizadas (n átomos equiprobables en las medias condicionales
de cada cuantil). Numérico [N]: aproxima por debajo el sup (la discretización por medias condicionales da una cota
inferior de M y superior de m, por Jensen condicional? no necesariamente; se reporta la convergencia en n)."""
import numpy as np, sys
from scipy.optimize import linprog
from scipy.integrate import quad
def atomos(th, n):
    F = lambda x: (x + 1) / 2 + th * (x * x - 1) / 4
    from scipy.optimize import brentq
    qs = [-1.0] + [brentq(lambda x: F(x) - k / n, -1, 1) for k in range(1, n)] + [1.0]
    return np.array([quad(lambda x: x * (1 + th * x) / 2, qs[k], qs[k + 1])[0] * n for k in range(n)])
def resolver(th, n, sentido):
    a = [atomos(t, n) for t in th]
    c = np.einsum('i,j,k->ijk', *a).ravel()
    A = []
    for ax in range(3):
        for i in range(n):
            m = np.zeros((n, n, n)); idx = [slice(None)] * 3; idx[ax] = i; m[tuple(idx)] = 1; A.append(m.ravel())
    r = linprog(-c if sentido > 0 else c, A_eq=np.array(A), b_eq=np.full(3 * n, 1 / n), bounds=(0, None), method="highs")
    return sentido * -r.fun if sentido > 0 else r.fun, r.x.reshape(n, n, n), a
if __name__ == "__main__":
    for th in [(-0.99, -0.98, -0.97), (0.99, -0.99, 0.0)]:
        for n in [10, 20, 30]:
            M, _, _ = resolver(th, n, +1); m, _, _ = resolver(th, n, -1)
            print(th, "n=%d  M≈%.4f  m≈%.4f" % (n, M, m))
