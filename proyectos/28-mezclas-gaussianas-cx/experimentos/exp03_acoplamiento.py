# Proyecto 28, Q1. Control Monte Carlo del acoplamiento de martingala explícito (Teorema 1 de PRUEBA.md), Sigma = I, lam = 1.9.
# X = R e(theta). Vértices del hexágono: w_k = (cos k pi/3, sin k pi/3), w_k = s * u_i con u_i la recta k mod 3, s = +1 si k < 3.
# Con theta en [k pi/3, (k+1) pi/3]: e/(a lam) = alpha w_k + beta w_{k+1}, resto (1-alpha-beta) repartido 1/2, 1/2 en +-u de la tercera recta.
# g = s R |cos U|, Y = lam u_i g, a = 2/pi. Se comprueba: E[Y|X] = X (por bins), P(I=i) = 1/3, g | I ~ N(0,1) (KS).
import numpy as np
from scipy import stats
rng = np.random.default_rng(1); n = 2_000_000; lam = 1.9; a = 2/np.pi
X = rng.standard_normal((n, 2)); R = np.hypot(X[:, 0], X[:, 1]); th = np.mod(np.arctan2(X[:, 1], X[:, 0]), 2*np.pi)
k = np.floor(th/(np.pi/3)).astype(int) % 6; phi = th - k*np.pi/3
al = 2*np.sin(np.pi/3 - phi)/(np.sqrt(3)*a*lam); be = 2*np.sin(phi)/(np.sqrt(3)*a*lam); rest = 1 - al - be
assert rest.min() >= -1e-12
ang = np.array([0, np.pi/3, 2*np.pi/3]); U3 = np.stack([np.cos(ang), np.sin(ang)], 1)
def vert(kk): return kk % 3, np.where(kk < 3, 1.0, -1.0)
v = rng.random(n); I = np.empty(n, int); S = np.empty(n)
iA, sA = vert(k); iB, sB = vert((k+1) % 6); iC = 3 - iA - iB  # la tercera recta
selA = v < al; selB = (v >= al) & (v < al+be); selC = v >= al+be
I[selA], S[selA] = iA[selA], sA[selA]; I[selB], S[selB] = iB[selB], sB[selB]
I[selC] = iC[selC]; S[selC] = np.where(rng.random(selC.sum()) < 0.5, 1.0, -1.0)
g = S*R*np.abs(np.cos(rng.uniform(0, 2*np.pi, n)))
Y = lam*U3[I]*g[:, None]
print('P(I=i):', np.bincount(I)/n)
for i in range(3): print(f'g | I={i}: media {g[I==i].mean():+.4f}, var {g[I==i].var():.4f}, KS p-valor {stats.kstest(g[I==i][:200000], "norm").pvalue:.3f}')
# E[Y - X | X en celdas]: residuos promedio por celdas de una grilla 6x6 en [-2,2]^2
D = Y - X; cx = np.clip(((X[:, 0]+2)/4*6).astype(int), 0, 5); cy = np.clip(((X[:, 1]+2)/4*6).astype(int), 0, 5)
mx = 0
for p_ in range(6):
    for q in range(6):
        m = (cx == p_) & (cy == q)
        if m.sum() > 1000: mx = max(mx, np.abs(D[m].mean(0)).max()/ (D[m].std(0).max()/np.sqrt(m.sum())))
print('max |E[Y-X | celda]| en errores estándar:', round(mx, 2))
# testigo de Zenodo adaptado no debe separar: E f(X) <= E f(Y) para algunos convexos
for nm, f in [('|x|+|y|', lambda Z: np.abs(Z[:, 0])+np.abs(Z[:, 1])), ('max(|x|,|y|)', lambda Z: np.maximum(np.abs(Z[:, 0]), np.abs(Z[:, 1]))), ('|Z|^3', lambda Z: np.hypot(Z[:, 0], Z[:, 1])**3)]:
    print(f'E {nm}: X {f(X).mean():.4f}  Y {f(Y).mean():.4f}')
