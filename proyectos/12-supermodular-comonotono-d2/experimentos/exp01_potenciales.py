"""Proyecto 12, exp01: chequeo numérico de los potenciales de Rockafellar para ψ supermodular.

Sobre una grilla finita x_1 < ... < x_n se arma ψ supermodular al azar (incrementos de celda ≥ 0,
partes separables arbitrarias y con colas grandes), se define K(u,v) = ψ(u,v) − ψ(v,v) y
  a(u) = sup sobre cadenas u0 = y0, y1, ..., yk = u de Σ K(y_{i+1}, y_i)
(camino más largo; no hay ciclos positivos por el reordenamiento finito). Se verifica:
  (1) los ciclos tienen suma ≤ 0 (a(u0) = 0);
  (2) ψ(u,v) ≤ a(u) + b(v), con b(v) = ψ(v,v) − a(v), e igualdad en la diagonal;
  (3) g(u) = a(u) − ψ(u,u0) es no decreciente en u ≥ u0 y no creciente en u ≤ u0;
  (4) para acoplamientos al azar con marginales uniformes en la grilla (permutaciones),
      E ψ(X, σ(X)) ≤ E ψ(X, X).
"""
import numpy as np

rng = np.random.default_rng(12)
fallas = 0
for caso in range(400):
    n = int(rng.integers(3, 25))
    inc = rng.exponential(1.0, size=(n - 1, n - 1)) * (rng.random((n - 1, n - 1)) < 0.4)
    R = np.zeros((n, n))
    R[1:, 1:] = inc.cumsum(0).cumsum(1)
    f = rng.standard_cauchy(n) * 50
    g = rng.standard_cauchy(n) * 50
    psi = R + f[:, None] + g[None, :]
    i0 = int(rng.integers(0, n))
    K = psi - np.diag(psi)[None, :]          # K[u, v] = ψ(u,v) − ψ(v,v)
    a = np.full(n, -np.inf)
    a[i0] = 0.0
    for _ in range(n + 2):                    # Bellman-Ford (camino más largo), n+2 rondas completas
        a = np.maximum(np.max(a[None, :] + K, axis=1), a)
    ok = abs(a[i0]) < 1e-9                                         # (1)
    b = np.diag(psi) - a
    ok &= bool(np.all(psi <= a[:, None] + b[None, :] + 1e-7))      # (2)
    gg = a - psi[:, i0]
    ok &= bool(np.all(np.diff(gg[i0:]) >= -1e-7))                  # (3)
    ok &= bool(np.all(np.diff(gg[: i0 + 1]) <= 1e-7))
    for _ in range(20):                                            # (4)
        s = rng.permutation(n)
        ok &= psi[np.arange(n), s].mean() <= np.diag(psi).mean() + 1e-7
    if not ok:
        fallas += 1
print(f"casos: 400, fallas: {fallas}")
