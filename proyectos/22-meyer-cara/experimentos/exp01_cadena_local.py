# exp01 (2026-12-03): chequeo numerico de la cadena local (lema de dos puntos) del Teorema 3.
# v con R_v(x) = -sqrt(1+x^2)  (sup R_v = -1, Gamma(v) = -inf).
# Par: A = +-d con prob 1/2, z = CE_gamma(A) + eta, gamma = -1.05 < sup R_v.
# Se verifica: (a) ningun paso unico A+s vs z+s es valido para u = v (no alcanza una sola ventana);
# (b) cada paso local de la cadena es valido para u = v trasladada (la u mas amante del riesgo en U_v
#     sobre la ventana) y para algunas u de control en U_v;
# (c) tras n pasos la ley L_n domina estocasticamente a A (masa en d >= 1/2).
import numpy as np
from scipy.integrate import quad
from scipy.optimize import brentq

def logvp(x):  # log v'(x) = int_0^x sqrt(1+t^2) dt
    return 0.5 * (x * np.sqrt(1 + x * x) + np.arcsinh(x))

def v(x):
    return quad(lambda t: np.exp(logvp(t)), 0.0, x, limit=200)[0]

gam = -1.05
k = -gam
eps = np.sqrt(gam ** 2 - 1)  # R_v >= gam en [-eps, eps]
d, eta = 4.0, 0.01
CE = np.log(np.cosh(k * d)) / k
z = CE + eta
print(f"gamma={gam}, ventana eps={eps:.4f}, d={d}, CE_gamma(A)={CE:.6f}, z={z:.6f}")

# (a) paso unico: CE_{v(.+s)}(A) - s  versus z, para s en una grilla
# CE estable: con f(t) = v'(s+t)/v'(s+d) (log v' es creciente), CE_s resuelve
# int_c^d f = int_{-d}^c f, es decir, v(s+CE) = (v(s-d)+v(s+d))/2.
def ce_trasl(s):
    f = lambda t: np.exp(logvp(s + t) - logvp(s + d))
    G = lambda c: quad(f, c, d, limit=200)[0] - quad(f, -d, c, limit=200)[0]
    return brentq(G, -d, d, xtol=1e-12)
worst = np.inf
for s in np.linspace(-30, 30, 601):
    worst = min(worst, ce_trasl(s) - z)
print(f"(a) min_s [CE_v(A+s) - s - z] = {worst:.4f}  (>0: ningun paso unico sirve)")

# (b) cadena en la grilla a=g_0<...<g_M=b con z en la grilla y espaciado <= eps
a, b = -d, d
n1 = int(np.ceil((z - a) / (0.9 * eps)))
n2 = int(np.ceil((b - z) / (0.9 * eps)))
g = np.concatenate([np.linspace(a, z, n1 + 1)[:-1], np.linspace(z, b, n2 + 1)])
M = len(g) - 1
phi = lambda x: np.exp(k * x)
pi = np.zeros(M + 1)
for j in range(1, M):
    pi[j] = (phi(g[j]) - phi(g[j - 1])) / (phi(g[j + 1]) - phi(g[j - 1]))
assert np.max(np.diff(g)) <= eps
# control de validez de cada paso local: E u(T_j - g_j) <= u(0) con la ventana centrada en 0
def cev(f, lo, hi, p):  # chequeo E f(T) <= f(0)
    return p * f(hi) + (1 - p) * f(lo) - f(0.0)
controles = {
    "v": v,
    "exp(x)": lambda x: np.exp(x),        # R = -1 >= R_v
    "x": lambda x: x,                     # R = 0
    "-exp(-x)": lambda x: -np.exp(-x),    # R = 1
}
peor = {key: -np.inf for key in controles}
for j in range(1, M):
    lo, hi = g[j - 1] - g[j], g[j + 1] - g[j]
    for key, f in controles.items():
        peor[key] = max(peor[key], cev(f, lo, hi, pi[j]) / max(abs(f(hi)), 1e-12))
print("(b) max relativo de E u(T_j) - u(0) sobre los pasos (<=0: validos):")
for key in peor:
    print(f"    {key:10s} {peor[key]: .3e}")

# (c) evolucion de la ley
j0 = n1
L = np.zeros(M + 1); L[j0] = 1.0
n = 0
while L[M] < 0.5 and n < 10 ** 6:
    Ln = np.zeros_like(L); Ln[0] += L[0]; Ln[M] += L[M]
    Ln[2:M + 1] += L[1:M] * pi[1:M]
    Ln[0:M - 1] += L[1:M] * (1 - pi[1:M])
    L = Ln; n += 1
pinf = (phi(z) - phi(a)) / (phi(b) - phi(a))
print(f"(c) M={M} puntos de grilla; tras n={n} pasos, P(L_n = d) = {L[M]:.6f} >= 1/2; limite p_inf = {pinf:.6f}")
print(f"    masa interior remanente = {1 - L[0] - L[M]:.3e}; por lo tanto A <=_st L_n y rho(A) >= rho(z) = -z")
