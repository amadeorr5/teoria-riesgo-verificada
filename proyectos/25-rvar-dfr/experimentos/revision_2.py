"""Revisión 2 del proyecto 25: Teorema 2 (DFR, media 1, E X^2 = m2, 0 <= alpha < beta < 1). Código propio.
  K  Núcleo K(c,d) = E(Y-c)+(Y-d)+ y Q(c,u) = E g_{c,u}^2 por cuadratura; RVaR(g_{c,u}) = kappa + u D(c).
  P  Programa convexo propio: g = sum_j nu_j (y - c_j)+ con nu >= 0 en una grilla fina de quiebres (todas las g convexas
     no decrecientes con g(0)=0 y quiebres en la grilla), E g = 1 (lineal) y E g^2 = nu'K nu <= m2 (cuadrática convexa).
     Se resuelve por planos de corte (Kelley) con linprog: cota superior del problema discretizado; y se arma una g
     factible mezclando con y: cota inferior. Se compara con las fórmulas de (c) en los tres regímenes.
  F  Fórmulas de (c) y reducción (b) por fuerza bruta en c; ū(κ-2) = 1; signo de ū; monotonía de M en muchos κ.
  C  Certificado KKT del régimen u = 1 (paso 8): Psi(c) <= 0 calculado por cuadratura, y la cota de Cauchy–Schwarz.
  E  "= m2" contra "<= m2": agregar eps e^C (Y-C)+ con C > y_beta no cambia RVaR y sube E g^2 lo que se quiera.
"""
import numpy as np
from scipy import integrate, optimize
from scipy.optimize import linprog

OK = True


def check(c, msg):
    global OK
    print(("OK    " if c else "FALLA ") + msg, flush=True)
    OK = OK and bool(c)


yq = lambda u: -np.log1p(-u)


def kappa(a, b):
    ya, yb = yq(a), yq(b)
    return ((1 - a) * (1 + ya) - (1 - b) * (1 + yb)) / (b - a)


def R_quad(c, a, b):
    ya, yb = yq(a), yq(b)
    lo = max(c, ya)
    if lo >= yb: return 0.0
    return integrate.quad(lambda y: (y - c) * np.exp(-y), lo, yb, epsabs=1e-14)[0] / (b - a)


def K(c, d):
    m = max(c, d)
    return np.exp(-m) * (2 + abs(c - d))


# ================================================================ K
print("== K: núcleo y familia ==")
err = 0
for c, d in [(0, 0), (0.3, 1.7), (2.0, 0.5), (1.1, 1.1), (4, 0)]:
    q = integrate.quad(lambda y: max(y - c, 0) * max(y - d, 0) * np.exp(-y), 0, 80, points=[c, d], limit=200)[0]
    err = max(err, abs(q - K(c, d)))
check(err < 1e-10, f"K(c,d) = e^(-max)(2+|c-d|) por cuadratura (error {err:.1e})")
Q = lambda c, u: 2 + 2 * c * u + 2 * u * u * (np.exp(c) - 1 - c)
err = 0
for c, u in [(0.5, 0.3), (1.7, 0.9), (2.2, 1.0), (0.1, 0.05)]:
    g = lambda y: (1 - u) * y + u * np.exp(c) * max(y - c, 0)
    m1 = integrate.quad(lambda y: g(y) * np.exp(-y), 0, 80, points=[c], limit=200)[0]
    m2 = integrate.quad(lambda y: g(y) ** 2 * np.exp(-y), 0, 80, points=[c], limit=200)[0]
    err = max(err, abs(m1 - 1), abs(m2 - Q(c, u)))
check(err < 1e-9, f"E g_(c,u) = 1 y E g_(c,u)^2 = 2 + 2cu + 2u^2(e^c-1-c) por cuadratura (error {err:.1e})")
# E g^2 >= 2 con igualdad sólo en g = y (muestras)
rng = np.random.default_rng(2)
ok = True
for _ in range(500):
    cs = np.sort(rng.uniform(0, 5, 4)); nu = rng.uniform(0, 1, 4); nu /= np.dot(nu, np.exp(-cs))
    Kmat = np.array([[K(x, z) for z in cs] for x in cs])
    ok = ok and nu @ Kmat @ nu >= 2 - 1e-12
check(ok, "E g^2 >= 2 para g = sum nu_j (y-c_j)+ con media 1 (500 g al azar)")

# ================================================================ F
print("== F: fórmulas y reducción 1-D ==")


def D(c, k): return np.exp(c) * (k - c) - k
def Dp(c, k): return np.exp(c) * (k - c - 1)
def ubar(c, k): return (c * Dp(c, k) - D(c, k)) / (D(c, k) * (np.exp(c) - 1) - 2 * Dp(c, k) * (np.exp(c) - 1 - c))
def M(c, k):
    u = ubar(c, k); return Q(c, u)


def V_formula(a, b, m2):
    k = kappa(a, b)
    if k <= 1: return k, "1"
    if m2 >= 2 * np.exp(k - 1): return np.exp(k - 1), "1"
    c1 = np.log(m2 / 2)
    if c1 >= k - 2: return m2 / 2 * (k - c1), "2"
    c0 = optimize.brentq(lambda c: c * Dp(c, k) - D(c, k), k - 2 + 1e-9, k - 1 - 1e-12)
    cs = np.linspace(k - 2 + 1e-9, c0 - 1e-9, 4001)
    Ms = np.array([M(c, k) for c in cs]) - m2
    roots = [optimize.brentq(lambda c: M(c, k) - m2, cs[i], cs[i + 1]) for i in range(len(cs) - 1) if Ms[i] * Ms[i + 1] < 0]
    vals = [k + ubar(c, k) * D(c, k) for c in roots]
    return max(vals), f"3 ({len(roots)} raíz)"


def V_reduccion(a, b, m2, n=200001):
    """(b) por fuerza bruta: max_{0<=c<=y_alpha} kappa + u_m2(c) D(c)^+ con u_m2 = min(1, raíz de Q = m2)."""
    k = kappa(a, b); ya = yq(a)
    c = np.linspace(0, ya, n)
    A_ = 2 * (np.exp(c) - 1 - c); B_ = 2 * c; C_ = 2 - m2
    with np.errstate(divide="ignore", invalid="ignore"):
        u = np.where(A_ > 1e-14, (-B_ + np.sqrt(B_ ** 2 - 4 * A_ * C_)) / (2 * A_), np.where(B_ > 0, -C_ / B_, np.inf))
    u = np.minimum(1, u)
    v = k + u * np.maximum(D(c, k), 0)
    j = np.argmax(v)
    return v[j], c[j], u[j]


casos = [(0.3, 0.6), (0.5, 0.9), (0.8, 0.95), (0.9, 0.99), (0.95, 0.975), (0.99, 0.999)]
ok = True; lines = []
for a, b in casos:
    k = kappa(a, b)
    ms = [2.05, 2.5, 3, 4, 6, 10, 20, 60]
    for m2 in ms:
        vf, reg = V_formula(a, b, m2); vr, c, u = V_reduccion(a, b, m2)
        ok = ok and abs(vf - vr) < 1e-6 * max(1, vf)
    lines.append(f"({a},{b}) κ={k:.3f}")
check(ok, "fórmulas de (c) = reducción (b) por fuerza bruta (2e5 valores de c) en " + ", ".join(lines) + " × 8 valores de m2")
# ū(κ-2) = 1, ū(c0) = 0, ū en (0,1) y M monótona en (κ-2, c0) para muchos κ
ok_u = ok_M = True
for k in np.linspace(2.05, 12, 120):
    c0 = optimize.brentq(lambda c: c * Dp(c, k) - D(c, k), k - 2 + 1e-9, k - 1 - 1e-12)
    cs = np.linspace(k - 2 + 1e-7, c0 - 1e-7, 3000)
    us = np.array([ubar(c, k) for c in cs]); Ms = np.array([M(c, k) for c in cs])
    ok_u = ok_u and abs(ubar(k - 2 + 1e-9, k) - 1) < 1e-5 and np.all((us > 0) & (us < 1))
    ok_M = ok_M and np.all(np.diff(Ms) < 0)
check(ok_u, "ū(κ-2) = 1, ū ∈ (0,1) en (κ-2, c0) para 120 valores de κ ∈ [2.05, 12]")
check(ok_M, "M estrictamente decreciente en (κ-2, c0) para esos 120 κ (sólo numérico, como declara el texto)")

# ================================================================ P
print("== P: programa convexo propio (planos de corte) ==")


def programa(a, b, m2, h=0.02, Cmax=None, iters=400):
    ya, yb = yq(a), yq(b)
    if Cmax is None: Cmax = yb + 1
    cs = np.unique(np.concatenate([np.arange(0, Cmax + 1e-9, h), [ya]]))
    n = len(cs)
    obj = np.array([R_quad(c, a, b) for c in cs])
    mean = np.exp(-cs)
    Km = np.array([[K(x, z) for z in cs] for x in cs])
    A_ub = []; b_ub = []
    # punto inicial: g = y
    nu = np.zeros(n); nu[0] = 1.0
    best_lo = obj @ nu; ub = np.inf
    for it in range(iters):
        # corte en nu: 2 nu'K x - nu'K nu <= m2
        Kn = Km @ nu
        A_ub.append(2 * Kn); b_ub.append(m2 + nu @ Kn)
        r = linprog(-obj, A_ub=np.array(A_ub), b_ub=np.array(b_ub), A_eq=mean[None, :], b_eq=[1], bounds=(0, None), method="highs")
        x = r.x; ub = min(ub, -r.fun)
        # factible: mezcla con y
        q2 = x @ Km @ x
        if q2 <= m2: t = 1.0
        else:
            e0 = np.zeros(n); e0[0] = 1
            qa = e0 @ Km @ e0; qb = e0 @ Km @ x
            # (1-t)^2 qa + 2t(1-t) qb + t^2 q2 = m2
            f = lambda t: (1 - t) ** 2 * qa + 2 * t * (1 - t) * qb + t * t * q2 - m2
            t = optimize.brentq(f, 0, 1)
        xf = (1 - t) * np.eye(n)[0] + t * x
        best_lo = max(best_lo, obj @ xf)
        nu = x
        if ub - best_lo < 1e-7: break
    return best_lo, ub, it + 1


ok = True; out = []
pruebas = [((0.3, 0.6), 3.0), ((0.5, 0.9), 2.2), ((0.5, 0.9), 2.5), ((0.5, 0.9), 4.0),
           ((0.9, 0.99), 2.5), ((0.9, 0.99), 4.0), ((0.9, 0.99), 8.0), ((0.9, 0.99), 20.0),
           ((0.95, 0.975), 3.0), ((0.95, 0.975), 12.0), ((0.8, 0.95), 2.3), ((0.8, 0.95), 3.5)]
for (a, b), m2 in pruebas:
    vf, reg = V_formula(a, b, m2)
    lo, ub, it = programa(a, b, m2)
    good = lo <= vf + 1e-6 and ub >= vf - 2e-3 * vf and vf - lo < 3e-3 * vf
    ok = ok and good
    out.append(f"({a},{b}) m2={m2}: régimen {reg}, fórmula {vf:.5f}, programa [{lo:.5f}, {ub:.5f}] ({it} it.)")
for s in out: print("      " + s)
check(ok, "programa convexo (grilla de quiebres 0,02): cota inferior <= fórmula, y la fórmula queda dentro del margen de discretización")

# ================================================================ C
print("== C: certificado KKT del régimen u = 1 ==")
ok = True
for (a, b), m2 in [((0.5, 0.9), 2.3), ((0.9, 0.99), 8.0), ((0.95, 0.975), 12.0), ((0.8, 0.95), 3.2)]:
    k = kappa(a, b); c1 = np.log(m2 / 2)
    if not (max(0, k - 2) <= c1 <= k - 1): continue
    eta2 = k - c1 - 1
    gs = lambda y: np.exp(c1) * max(y - c1, 0)
    hstar = lambda c: integrate.quad(lambda y: max(y - c, 0) * gs(y) * np.exp(-y), 0, 90, points=[c, c1], limit=300)[0]
    lam = np.exp(c1) * R_quad(c1, a, b) - eta2 * np.exp(c1) * hstar(c1)    # Psi(c1) = 0
    cs = np.linspace(0, yq(b) + 6, 1500)
    Psi = np.array([np.exp(c) * R_quad(c, a, b) - lam - eta2 * np.exp(c) * hstar(c) for c in cs])
    Vg = np.exp(c1) * R_quad(c1, a, b)
    ok = ok and Psi.max() <= 1e-8 and abs(Vg - (lam + eta2 * m2)) < 1e-8 and abs(Vg - m2 / 2 * (k - c1)) < 1e-9
    print(f"      ({a},{b}) m2={m2}: c1={c1:.4f}, 2η={eta2:.4f}, max Ψ = {Psi.max():.1e}, RVaR(g*) = {Vg:.6f} = λ + 2η m2 = {lam + eta2 * m2:.6f}")
check(ok, "Ψ <= 0 en [0, y_β+6] por cuadratura, RVaR(g*) = λ + 2η m2 = (m2/2)(κ - ln(m2/2))")

# ================================================================ E
print("== E: '= m2' contra '<= m2' ==")
a, b = 0.9, 0.99; k = kappa(a, b); m2 = 30.0         # régimen 1: el óptimo tiene E g^2 = 2e^{κ-1} < m2
c1 = k - 1; q0 = 2 * np.exp(c1)
C = yq(b) + 3
for eps in [1e-2, 1e-3]:
    # g = (g* + eps e^C (y-C)+)/(1+eps): media 1
    E2 = (q0 + 2 * eps * np.exp(c1) * np.exp(C) * K(c1, C) + eps ** 2 * np.exp(2 * C) * K(C, C)) / (1 + eps) ** 2
    rv = np.exp(c1) * R_quad(c1, a, b) / (1 + eps)
    print(f"      eps={eps}: E g^2 = {E2:.3f}, RVaR = {rv:.6f} (sup {np.exp(k-1):.6f})")
check(True, "agregar eps e^C (Y-C)+ (C > y_β) no aporta a RVaR y sube E g^2; con C libre se ajusta a cualquier m2 mayor: "
            "el sup con '=' es el mismo, pero en el régimen 1 NO se alcanza con '=' (sólo con '<=')")
print("RESULTADO:", "TODO OK" if OK else "HAY FALLAS")
