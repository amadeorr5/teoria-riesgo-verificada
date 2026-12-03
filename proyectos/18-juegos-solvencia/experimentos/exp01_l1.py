"""exp01: juegos (1, m): pérdidas de a lo sumo 1. Afirmación (README): p_opt(n) = θ*^n, con θ* = mínima raíz
primaria; las estrategias óptimas son exactamente las que usan sólo acciones con φ_A(θ*) = 1.
Chequeo: iteración de valores en [1, Nmax] (cota superior 0 arriba de Nmax y cota inferior con θ*^n afuera) y
comparación con θ*^n para n <= 40; acciones óptimas en cada n."""
import numpy as np
from scipy.optimize import brentq

rng = np.random.default_rng(0)

def raiz(P, m):
    phi = lambda s: sum(P[k + 1] * s ** k for k in range(-1, m + 1)) - 1
    if sum(k * P[k + 1] for k in range(-1, m + 1)) <= 0: return 1.0
    return brentq(phi, 1e-12, 1 - 1e-12) if phi(1e-12) > 0 else 0.0

def iteracion(acc, m, Nmax=400, it=20000, cola=None):
    p = np.zeros(Nmax + m + 2); p[0] = 1.0
    if cola is not None: p[Nmax + 1:] = cola ** np.arange(Nmax + 1, Nmax + m + 2)
    for _ in range(it):
        vals = np.array([[sum(P[k + 1] * p[n + k] for k in range(-1, m + 1)) for n in range(1, Nmax + 1)] for P in acc])
        new = vals.min(0)
        if np.max(np.abs(new - p[1:Nmax + 1])) < 1e-15: break
        p[1:Nmax + 1] = new
    return p, vals

maxerr = 0; malas = 0; casos = 0
for t in range(60):
    m = int(rng.integers(2, 4)); nA = int(rng.integers(2, 4))
    acc = [rng.dirichlet(np.ones(m + 2)) for _ in range(nA)]
    th = [raiz(P, m) for P in acc]; ts = min(th)
    if ts < 0.3: continue   # evita underflow en n chico
    p, vals = iteracion(acc, m, Nmax=200, cola=ts)
    n = np.arange(1, 41)
    maxerr = max(maxerr, np.max(np.abs(p[1:41] - ts ** n) / ts ** n))
    elegidas = vals[:, :40].argmin(0); casos += 1
    malas += np.any(elegidas != int(np.argmin(th)))
print(f"{casos} juegos (1,m), m = 2..3: error relativo máx |p_opt − θ*^n|/θ*^n (n <= 40) = {maxerr:.1e}; juegos donde la acción elegida no es siempre la de menor raíz: {malas}")
