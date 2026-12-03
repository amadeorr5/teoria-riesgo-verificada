"""exp18 — Fases 2 y 3 con θ distintas (Teorema 7 y su complemento numérico).
Camino de patas (r_i, l_j, l_k), l_i = -a_i, r_i = ρ a_i, parametrizado por la masa S = Σ M_i:
     u_i + M_i = S  (u_i = F_i(l_i), M_i = 1 - F_i(r_i)),   Σ M_i = S.
(1) sympy: la "cantidad conservada" K = 1 - S = (1+ρ) a_i/2 - θ_i (1-ρ²) a_i²/4 (igual para los tres i), y las identidades
    1/y_i := α_i a_i = κ - D_i,  1/x_i := γ_i r_i = ρ(κ + D_i),  con κ = K/(1+ρ), D_i = (1+ρ)θ_i a_i²/4,
    α_i = f_i(l_i), γ_i = f_i(r_i).
(2) la fórmula de las tasas de masa m_i = M_i' = (μ + y_i)/(x_i + y_i), μ = (Σ x_i h_i - 2)/Σ h_i, h_i = 1/(x_i+y_i),
    contra la solución directa del sistema lineal 4×4.
(3) el lema f(u; v) > 1/2 para u ∈ (-1, 0], v < 1, ρ ∈ [0, 1] en una grilla (la prueba está en TEOREMA.md).
(4) fase 2: barrido aleatorio de θ con -2 < σ < -1 (y las otras sumas ≥ -1): el camino termina en el cruce
    (a = β, ρ = 1, S = 1 - β) y min m_i > 0; separado por subfamilia (todas θ ≤ 0 / dos iguales / una positiva distinta).
(5) fase 3: barrido con σ < -2: el camino llega a ρ = 0 y sigue con ρ < 0 hasta E(ρ_T) = 0; se controla m_i ∈ (0,1),
    ρ_T ∈ (-1, 0) y la monotonía de la densidad de log|X_i| en el bloque."""
import numpy as np, sympy as sp
from scipy.integrate import solve_ivp, quad
from scipy.optimize import brentq
# (1)
a, r, th, K = sp.symbols('a rho theta K', real=True)
F = lambda x: (x + 1) / 2 + th * (x**2 - 1) / 4
u = F(-a); M = 1 - F(r * a)
Kexpr = sp.expand(1 - (u + M))
assert sp.expand(Kexpr - ((1 + r) * a / 2 - th * (1 - r**2) * a**2 / 4)) == 0
kap = Kexpr / (1 + r); D = (1 + r) * th * a**2 / 4
assert sp.simplify((1 - th * a) / 2 * a - (kap - D)) == 0
assert sp.simplify((1 + th * r * a) / 2 * r * a - r * (kap + D)) == 0
uu, vv, rr = sp.symbols('u v r', real=True)
ff = (1 - uu) * (1 + rr - vv + rr * uu) / ((1 - vv) * (1 + rr - (1 - rr) * uu))
assert sp.simplify(ff - (1 - rr * (uu - vv) * (1 + uu) / ((1 - vv) * (1 + rr - (1 - rr) * uu)))) == 0
xx = 1 / (rr * (1 + uu)); yv = 1 / (1 - vv); yu = 1 / (1 - uu)   # x_i, y_j, y_i con κ = 1
assert sp.simplify((xx + yv) / (xx + yu) - ff) == 0
print("(1) K = 1 - S = (1+ρ)a_i/2 - θ_i(1-ρ²)a_i²/4 para cada i;  α_i a_i = κ - D_i,  γ_i r_i = ρ(κ + D_i);  (x_i+y_j)/(x_i+y_i) = f(u_i;u_j) = 1 - ρ(u_i-u_j)(1+u_i)/((1-u_j)(1+ρ-(1-ρ)u_i))  [sympy]")

def sistema(thv, z):
    """derivadas en S por el sistema lineal 4x4: incógnitas a_1', a_2', a_3', ρ'"""
    av, rho = z[:3], z[3]; rv = rho * av
    al = (1 - thv * av) / 2; ga = (1 + thv * rv) / 2
    Mt = np.zeros((4, 4)); b = np.ones(4)
    for i in range(3):
        Mt[i, i] = -al[i] - ga[i] * rho; Mt[i, 3] = -ga[i] * av[i]
        Mt[3, i] = -ga[i] * rho; Mt[3, 3] += -ga[i] * av[i]
    d = np.linalg.solve(Mt, b); m = -ga * (d[3] * av + rho * d[:3])
    return d, m
def formula(thv, z):
    av, rho = z[:3], z[3]; rv = rho * av
    x = 1 / ((1 + thv * rv) / 2 * rv); y = 1 / ((1 - thv * av) / 2 * av); h = 1 / (x + y)
    mu = ((x * h).sum() - 2) / h.sum(); return (mu + y) / (x + y)
# (2)
rng = np.random.default_rng(0); err = 0
for _ in range(2000):
    thv = rng.uniform(-1, 1, 3); z = np.concatenate([rng.uniform(0.05, 1, 3), [rng.uniform(0.05, 1)]])
    err = max(err, np.abs(sistema(thv, z)[1] - formula(thv, z)).max())
print("(2) fórmula cerrada de m_i contra el sistema lineal: error máximo %.1e en 2000 puntos" % err)
# (3)
U = np.linspace(-0.999, 0, 400); V = np.linspace(-0.999, 0.999, 400); R = np.linspace(0, 1, 101)
peor = 9
for rho in R:
    uu, vv = np.meshgrid(U, V, indexing='ij')
    f = (1 - uu) * (1 + rho - vv + rho * uu) / ((1 - vv) * (1 + rho - (1 - rho) * uu))
    peor = min(peor, f.min())
print("(3) min f(u; v) en u ∈ [-0,999, 0], v ∈ [-0,999, 0,999], ρ ∈ [0,1]: %.4f (> 1/2)" % peor)

def camino(thv, rho_stop=None):
    def rhs(S, z): return sistema(thv, z)[0]
    evs = []
    def ev1(S, z): return z[3] - 1 if S > 1e-4 else -1.0
    ev1.terminal = True; ev1.direction = 1; evs.append(ev1)
    def ev2(S, z): return z[3] - (rho_stop if rho_stop is not None else -2.0)
    ev2.terminal = True; ev2.direction = -1; evs.append(ev2)
    def ev3(S, z): return min(z[:3]) - 1e-6
    ev3.terminal = True; evs.append(ev3)
    return solve_ivp(rhs, [0, 1], [1.0, 1.0, 1.0, 1.0], events=evs, rtol=1e-10, atol=1e-12, dense_output=True, max_step=2e-3)
def otras(thv): return [thv[0] - thv[1] - thv[2], -thv[0] + thv[1] - thv[2], -thv[0] - thv[1] + thv[2]]
# (4) fase 2
grupos = {'todas<=0': [], 'dos iguales': [], 'una positiva': []}
cnt = 0; raros = 0
while cnt < 300:
    thv = rng.uniform(-0.999, 0.999, 3)
    if cnt % 3 == 1: thv[2] = thv[1]
    s = thv.sum()
    if not (-1.999 < s < -1.001 and min(otras(thv)) >= -1): continue
    cnt += 1; beta = 2 / abs(s) - 1
    sol = camino(thv); Sf = sol.t[-1]; zf = sol.y[:, -1]
    Ss = np.linspace(0, Sf, 800)[1:]; mm = np.array([sistema(thv, sol.sol(S))[1] for S in Ss])
    if abs(Sf - (1 - beta)) > 1e-5 or abs(zf[:3] - beta).max() > 1e-4 or abs(zf[3] - 1) > 1e-6: raros += 1
    g = 'dos iguales' if thv[1] == thv[2] else ('todas<=0' if (thv <= 0).all() else 'una positiva')
    grupos[g].append((mm.min(), mm.max()))
print("(4) fase 2: %d casos, %d sin terminar en el cruce (a = β, ρ = 1, S = 1 - β)" % (cnt, raros))
for g, v in grupos.items():
    v = np.array(v); print("    %-13s %3d casos: min m_i = %.4f, max m_i = %.4f" % (g, len(v), v[:, 0].min(), v[:, 1].max()))
# (5) fase 3
Fi = lambda t, x: (x + 1) / 2 + t * (x * x - 1) / 4
def E_bloque(thv, z):
    av, rho = z[:3], z[3]; S = 1 - (1 + rho) * av[0] / 2 + thv[0] * (1 - rho**2) * av[0]**2 / 4
    mb = 1 - S; kap = -rho * np.prod(av)
    tot = sum(quad(lambda x: np.log(-x) * (1 + thv[i] * x) / 2, -av[i], rho * av[i])[0] for i in range(3)) / mb
    return tot - np.log(kap)
cnt = 0; res = []
while cnt < 60:
    thv = rng.uniform(-0.999, 0.999, 3)
    if cnt % 3 == 1: thv[2] = thv[1]
    s = thv.sum()
    if not (s < -2.001 and min(otras(thv)) >= -1): continue
    cnt += 1
    sol = camino(thv, rho_stop=-0.999)
    Se = sol.t[-1]; Ss = np.unique(np.concatenate([np.linspace(0, Se, 1500)[1:], Se - Se * np.geomspace(1e-2, 1e-9, 800)])); Z = np.array([sol.sol(S) for S in Ss])
    neg = Z[:, 3] < -1e-4
    Es = np.array([E_bloque(thv, z) for z in Z[neg][::3]])
    k = np.where(np.diff(np.sign(Es)) != 0)[0]
    if len(k) == 0: res.append((thv, None)); continue
    Sa, Sb = Ss[neg][::3][k[0]], Ss[neg][::3][k[0] + 1]   # raíz refinada con brentq en S (antes: el punto de muestra)
    ST = brentq(lambda S: E_bloque(thv, sol.sol(S)), Sa, Sb, xtol=1e-14); zT = sol.sol(ST); rhoT = zT[3]
    mm = np.array([sistema(thv, sol.sol(S))[1] for S in Ss[Ss <= ST]])
    dens_ok = all((1 - 2 * thv[i] * zT[i]) > 0 for i in range(3))   # (e^y f(-e^y))' > 0 en el bloque
    res.append((thv, (rhoT, mm.min(), mm.max(), dens_ok, len(k))))
ok = [x for x in res if x[1] is not None]
print("(5) fase 3: %d casos; con raíz de E en (-1, 0): %d" % (len(res), len(ok)))
if ok:
    rT = np.array([x[1][0] for x in ok]); m0 = min(x[1][1] for x in ok); m1 = max(x[1][2] for x in ok)
    print("    ρ_T ∈ [%.4f, %.4f]; m_i ∈ [%.4f, %.4f] hasta ρ_T; densidad de log|X| creciente en el bloque: %d/%d; raíces únicas: %d/%d"
          % (rT.min(), rT.max(), m0, m1, sum(x[1][3] for x in ok), len(ok), sum(x[1][4] == 1 for x in ok), len(ok)))
for x in res:
    if x[1] is None: print("    sin raíz:", np.round(x[0], 3))
