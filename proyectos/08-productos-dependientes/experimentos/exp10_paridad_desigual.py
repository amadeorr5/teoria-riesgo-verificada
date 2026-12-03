"""exp10 — Régimen "de paridad" con marginales lineales distintas y M_3 < 1/4 (ej.: θ = (0,99; -0,99; 0)).
Estructura conjeturada (TEOREMA.md): tres patrones de signo pares (+,-,-), (-,-,+), (+,+,+) con masas acumuladas A, B, C
medidas desde los extremos; módulos de cada coordenada leídos de sus colas:
  n1 = Q1(B), p1 = Q1(1-A-C);  n2 = Q2(A+B), p2 = Q2(1-C);  n3 = Q3(A), p3 = Q3(1-B-C)
y producto común P en los tres patrones: p1|n2||n3| = |n1||n2|p3 = p1 p2 p3.
Se recorre s = A+B+C de 0 a 1, se calcula el valor y se chequea numéricamente el dual φ_i' = P(x)/x [N].
Uso: python exp10_paridad_desigual.py θ1 θ2 θ3 [patrón omitido: 1, 2 o 3 = coordenada positiva sola en el patrón que falta]"""
import sys, numpy as np, warnings
from scipy.optimize import fsolve, minimize
from scipy.integrate import quad
warnings.filterwarnings("ignore")
TH = np.array([float(v) for v in sys.argv[1:4]]) if len(sys.argv) > 3 else np.array([0.99, -0.99, 0.0])
def Q(i, u):
    th = TH[i]; u = min(max(u, 0.0), 1.0)
    return 2 * u - 1 if abs(th) < 1e-12 else (-1 + np.sqrt(max(0.0, 1 - th * (2 - th - 4 * u)))) / th
f = lambda i, x: (1 + TH[i] * x) / 2
def coords(A, B, C):
    return (Q(0, B), Q(0, 1 - A - C), Q(1, A + B), Q(1, 1 - C), Q(2, A), Q(2, 1 - B - C))
def eqs(v, s):
    A, B = v; C = s - A - B
    n1, p1, n2, p2, n3, p3 = coords(A, B, C)
    return [p1 * abs(n3) - abs(n1) * p3, p1 * p2 - abs(n1) * abs(n2)]
S = np.linspace(0, 1, 4001)[1:-1]; v = np.array([S[0] / 3, S[0] / 3]); path = []
for s in S:
    v = fsolve(eqs, v, args=(s,), xtol=1e-14); A, B = v; C = s - A - B
    n1, p1, n2, p2, n3, p3 = coords(A, B, C)
    path.append((s, A, B, C, n1, p1, n2, p2, n3, p3, p1 * p2 * p3, max(abs(e) for e in eqs(v, s))))
path = np.array(path)
print("θ =", TH)
print("residuo máx:", path[:, 11].max())
dm = np.diff(path[:, 1:4], axis=0); print("masas A, B, C no decrecientes:", (dm >= -1e-10).all(axis=0), " min:", path[:, 1:4].min(axis=0))
Pv = path[:, 10]; print("P decreciente:", np.all(np.diff(Pv) < 0))
print("masas finales A, B, C:", path[-1, 1:4])
V = np.trapezoid(np.concatenate([[1.0], Pv, [0.0]]), np.concatenate([[0.0], path[:, 0], [1.0]]))  # extremos: P(0) = 1, P(1) = 0
print("M_3 (estructura) ≈", V)
k0 = int(np.argmax(np.abs(path[:, 6]) < 1e-9)) if np.any(np.abs(path[:, 6]) < 1e-9) else None
if k0: print("n2 llega a 0 en s ≈ %.5f, con P ≈ %.1e: desde ahí hace falta otro patrón (cola final, aporte ≤ %.1e)" % (path[k0, 0], Pv[k0], Pv[k0] * (1 - path[k0, 0])))
# patrón omitido (-,+,-): |n1| p2 |n3| / P = (|n1|/p1)^2
ratio = np.abs(path[:, 4]) / path[:, 5]; print("|n1|/p1 en [%.4f, %.4f] (=1 sólo arriba)" % (ratio.min(), ratio.max()))
# dual numérico
neg = [path[:, 4], path[:, 6], path[:, 8]]; pos = [path[:, 5], path[:, 7], path[:, 9]]
def dphi(i, x):
    if x < 0: return np.interp(x, neg[i], Pv) / x
    if x > 0: return np.interp(x, pos[i][::-1], Pv[::-1]) / x
    return 0.0
xs = np.concatenate([np.linspace(-1, -1e-6, 4000), np.linspace(1e-6, 1, 4000)])
phis = []
for i in range(3):
    d = np.array([dphi(i, x) for x in xs]); phis.append(np.concatenate([[0], np.cumsum((d[1:] + d[:-1]) / 2 * np.diff(xs))]))
I = [p[-1] for p in phis]; print("∫φ_i':", I)
# constantes: igualdad en (1,-1,-1), (-1,-1,1), (1,1,1) (patrones usados arriba)
c = np.linalg.lstsq(np.array([[1, 1, 1]]), [0], rcond=None)[0]
phi0 = [lambda x, p=p: np.interp(x, xs, p) for p in phis]
k = 1 - (phi0[0](1) + phi0[1](1) + phi0[2](1))
phi = [lambda x, p=p, i=i: np.interp(x, xs, p) + (k if i == 0 else 0) for i, p in enumerate(phis)]
g = lambda v: phi[0](v[0]) + phi[1](v[1]) + phi[2](v[2]) - v[0] * v[1] * v[2]
print("g en (1,-1,-1), (-1,-1,1), (1,1,1), (-1,1,-1):", [g(np.array(t)) for t in [(1, -1, -1), (-1, -1, 1), (1, 1, 1), (-1, 1, -1)]])
G = np.linspace(-1, 1, 101); A3 = [phi[i](G) for i in range(3)]
X, Y, Z = np.meshgrid(G, G, G, indexing='ij')
gap = A3[0][:, None, None] + A3[1][None, :, None] + A3[2][None, None, :] - X * Y * Z
rng = np.random.default_rng(0)
loc = min(minimize(g, rng.uniform(-1, 1, 3), bounds=[(-1, 1)] * 3).fun for _ in range(300))
print("min g grilla = %.2e ; min g local = %.2e" % (gap.min(), loc))
D = sum(quad(lambda x: phi[i](x) * f(i, x), -1, 1, points=[0], limit=400)[0] for i in range(3))
print("dual Σ E φ_i =", D)
