"""Control independiente (Monte Carlo) de la construcción de n = 3: α = 3, β = 1/3, s = 1/4,
escalas (3/4, 3/4, 3/2), c = 3/4. Muestrea el acoplamiento, chequea marginales (KS contra la ley
exacta de escala*Z) y la frecuencia de X1+X2+X3 = 3/4."""
import numpy as np
from scipy.stats import kstest
rng = np.random.default_rng(7)
alpha, beta, s = 3.0, 1/3, 0.25
sc = np.array([0.75, 0.75, 1.5]); c = 0.75; head = sc*s
tails = beta*(c/sc - s)                       # 1/4, 1/4, 1/12
N = 400000
X = np.zeros((N, 3)); onS = np.zeros(N, bool)
case = rng.choice(4, size=N, p=list(tails) + [1 - tails.sum()])
for j in range(3):
    idx = np.where(case == j)[0]
    x = rng.uniform(head[j], c, idx.size); u = (c - x)/(c - head[j])
    for k in range(3): X[idx, k] = x if k == j else u*head[k]
    onS[idx] = True
# resto: cada componente independiente con la densidad sobrante
idx = np.where(case == 3)[0]; rest = 1 - tails.sum()
for k in range(3):
    used_head = sum(tails[j] for j in range(3) if j != k)/head[k]
    pieces = [(0, head[k], alpha/sc[k] - used_head), (c, sc[k], beta/sc[k])]   # cola en [head,c] usada entera
    masses = np.array([(b - a)*d for a, b, d in pieces]); assert abs(masses.sum() - rest) < 1e-12
    pick = rng.choice(2, size=idx.size, p=masses/masses.sum())
    lo = np.array([p[0] for p in pieces])[pick]; hi = np.array([p[1] for p in pieces])[pick]
    X[idx, k] = rng.uniform(lo, hi)
def cdfZ(z): z = np.clip(z, 0, 1); return alpha*np.minimum(z, s) + beta*np.maximum(z - s, 0)
for k in range(3):
    print('marginal %d: KS p-valor = %.3f' % (k, kstest(X[:, k], lambda x, k=k: cdfZ(x/sc[k])).pvalue))
print('P(suma = 3/4) ≈ %.4f (esperado 7/12 = %.4f); |suma - 3/4| máx en S = %.2e' %
      (np.mean(np.abs(X.sum(1) - c) < 1e-12), 7/12, np.abs(X[onS].sum(1) - c).max()))
