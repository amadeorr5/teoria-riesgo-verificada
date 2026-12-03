"""Revisión 3 del proyecto 25 (commit f9ca0d6): paso 10, Teorema 3 (inf con segundo momento), §3.4 (beta = 1). Código propio.
  S  Sympy: identidades del paso 10 (N, Den − N), contacto en 0 para r general (sup e inf), Ψ₋(0) con u = 1 = e^{-c} Γ,
     continuidad de Ψ'' en c, signos de N en s = 2 y s = 1; identidades de §3.6 (F(t), F(1), α = 0).
  P  Programa convexo propio (planos de corte + linprog) para el INF sobre g = Σ ν_j (y − c_j)_+, ν >= 0, E g = 1,
     E g² <= m2 (el inf con '=' es el mismo: se muestra en el texto de la revisión), en los tres regímenes y con α = 0.
     Se compara con las fórmulas de (b)/(c), implementadas desde cero.
  C  Certificados por cuadratura: paso 10 (Ψ <= 0) y Teorema 3(b) (Ψ₋ >= 0), en puntos de las ramas.
  T  β = 1: sup de TVaR con el mismo programa, contra el Teorema 2 con κ = 1 + y_α; maximizadores no únicos en el
     régimen 1 (rayo lejano), y caso α = 0 del inf.
  G  Pares de exp07 que fallaron con α = 0,02: ¿hay rama?
"""
import numpy as np
import sympy as sp
from scipy import integrate, optimize
from scipy.optimize import linprog

OK = True


def check(c, msg):
    global OK
    print(("OK    " if c else "FALLA ") + msg, flush=True)
    OK = OK and bool(c)


yq = lambda u: np.inf if u >= 1 else -np.log1p(-u)


def kappa(a, b):
    ya = yq(a)
    if b >= 1: return 1 + ya
    yb = yq(b)
    return ((1 - a) * (1 + ya) - (1 - b) * (1 + yb)) / (b - a)


def R(c, a, b):
    ya, yb = yq(a), yq(b)
    lo = max(c, ya)
    if lo >= yb: return 0.0
    hi = (yb - c + 1) * np.exp(-yb) if b < 1 else 0.0
    return ((lo - c + 1) * np.exp(-lo) - hi) / (b - a)


def r(c, a, b): return np.exp(c) * R(c, a, b)
def rp(c, a, b):
    """r' exacta: e^c(κ−c−1) en [0,y_α); −(1−β)e^c(y_β−c)/(β−α) en [y_α,y_β); 0 después."""
    ya, yb = yq(a), yq(b)
    if c < ya: return np.exp(c) * (kappa(a, b) - c - 1)
    if c < yb: return -(1 - b) * np.exp(c) * (yb - c) / (b - a)
    return 0.0


def K(c, d): return np.exp(-max(c, d)) * (2 + abs(c - d))
def Q(c, u): return 2 + 2 * c * u + 2 * u * u * (np.exp(c) - 1 - c)


# ================================================================ S
print("== S: álgebra simbólica ==")
c, s, u, kap, E_, rr, rq, x = sp.symbols("c s u kappa E r rp x", real=True)
E = sp.exp(c)
D = E * s - (s + c)                  # D = e^c (κ − c) − κ, con s = κ − c
Dp = E * (s - 1)
N = c * Dp - D
Den = D * (E - 1) - 2 * Dp * (E - 1 - c)
check(sp.simplify(N - (E * c * s - E * c - E * s + c + s)) == 0, "paso 10: N = E c s − E c − E s + c + s")
check(sp.simplify(Den - N - E * (2 - s) * (E - 1 - c)) == 0, "paso 10: Den − N = E (2 − s)(E − 1 − c)")
check(sp.simplify(N.subs(s, 2) - (E * (c - 2) + c + 2)) == 0 and sp.simplify(N.subs(s, 1) - (c + 1 - E)) == 0,
      "N(s=2) = E(c−2)+c+2 y N(s=1) = c+1−E")
fpos = sp.exp(c) * (c - 2) + c + 2
check(fpos.subs(c, 0) == 0 and sp.diff(fpos, c).subs(c, 0) == 0 and sp.simplify(sp.diff(fpos, c, 2) - c * sp.exp(c)) == 0,
      "E(c−2)+c+2: vale 0 y derivada 0 en 0, segunda derivada c e^c > 0  ⇒ > 0 para c > 0")
# contacto en 0, r general: Ψ(0) con λ de Ψ(c) = 0 y 2η = r'/(θ0+θ1) (sup) o −r'/(θ0+θ1) (inf)
k0, rc, rpc = sp.symbols("kappa r_c rp_c", real=True)
th0, th1 = 1 - u, u * E
h0 = th0 * 2 + th1 * sp.exp(-c) * (2 + c)            # h(0) = θ0 K(0,0) + θ1 K(0,c)
ehc = th0 * (2 + c) + th1 * 2                       # e^c h(c)
two_eta = rpc / (th0 + th1)
Psi0_sup = k0 - (rc - two_eta * ehc) - two_eta * h0              # r(0) − λ − 2η h(0)
two_eta_m = -rpc / (th0 + th1)
Psi0_inf = k0 - (rc + two_eta_m * ehc) + two_eta_m * h0           # r(0) − λ + 2η h(0)
Dg, Dpg = rc - k0, rpc
ubar_g = (c * Dpg - Dg) / (Dg * (E - 1) - 2 * Dpg * (E - 1 - c))
num_sup = sp.numer(sp.together(Psi0_sup))
check(sp.simplify(Psi0_sup.subs(u, ubar_g)) == 0, "sup: con esos multiplicadores, Ψ(0) = 0 en u = ū(c) (r general)")
check(sp.degree(sp.expand(sp.numer(sp.together(Psi0_sup * (th0 + th1)))), u) == 1,
      "  y Ψ(0)·(θ0+θ1) es lineal en u: la raíz es única (⟺)")
check(sp.simplify(Psi0_inf - Psi0_sup) == 0, "inf: Ψ₋(0) es la MISMA expresión que Ψ(0) ⇒ ū₋ = ū con D = r − κ, D' = r' "
      "(igual a D₋ = κ − r con D₋' = −r'; NO con D₋' = +r')")
ubar_lit = (c * rpc - (k0 - rc)) / ((k0 - rc) * (E - 1) - 2 * rpc * (E - 1 - c))   # lectura literal: D₋ = κ − r, D₋' = r'
val = sp.simplify(Psi0_inf.subs(u, ubar_lit))
check(val != 0, "  con la lectura literal (D₋' = +r') Ψ₋(0) ≠ 0: hay que aclarar la notación")
G = E * (k0 - rc) + rpc * (2 * E - 2 - c)
check(sp.simplify(Psi0_inf.subs(u, 1) - sp.exp(-c) * G) == 0, "inf, u = 1: Ψ₋(0) = e^{−c} Γ(c) (el factor positivo es e^{−c})")
w = sp.symbols("w", real=True)
check(sp.diff(sp.exp(w) * (2 - w), w, 2).subs(w, 0) == 0, "(e^x K(x,c))'' → 0 en x = c⁻: Ψ'' continua en c y Ψ''(c) = r''(c)")
# §3.6: F(t)
t, rho, bb, yb = sp.symbols("t rho b y_b", positive=True)
cc = yb - t
r36 = (1 - (1 + t) * sp.exp(-t)) / rho
rp36 = -t * sp.exp(-t) / rho
# r para c en [y_α, y_β]: [1 − b (y_β − c + 1) e^c]/ρ  con b = e^{−y_β}
r_dir = (1 - bb * (yb - cc + 1) * sp.exp(cc)) / rho
check(sp.simplify((r_dir - r36).subs(bb, sp.exp(-yb))) == 0, "§3.6: r = [1 − (1+t)e^{−t}]/ρ con t = y_β − c")
Gam = sp.exp(cc) * (k0 - r36) + rp36 * (2 * sp.exp(cc) - 2 - cc)
F = rho * k0 - 1 + (1 - t) * sp.exp(-t) + bb * t * (2 + yb - t)
check(sp.simplify((rho * Gam / sp.exp(cc) - F).subs(bb, sp.exp(-yb))) == 0, "§3.6 (i): ρ Γ / e^c = F(t)")
# α = 0: ρ = β = 1 − b, κ = (1 − b(1+y_β))/β
F0 = F.subs({rho: 1 - bb, k0: (1 - bb * (1 + yb)) / (1 - bb)})
check(sp.simplify((F0 - (1 - t) * bb * (sp.exp(cc) - 1 - cc)).subs(bb, sp.exp(-yb))) == 0,
      "§3.6, α = 0: F(t) = (1 − t) b (e^c − 1 − c)")

# ================================================================ formulas (desde cero)


def ubar_num(cv, a, b):
    k = kappa(a, b); Dv = r(cv, a, b) - k; Dpv = rp(cv, a, b); Ev = np.exp(cv)
    return (cv * Dpv - Dv) / (Dv * (Ev - 1) - 2 * Dpv * (Ev - 1 - cv))


def Gamma(cv, a, b):
    k = kappa(a, b); Ev = np.exp(cv)
    return Ev * (k - r(cv, a, b)) + rp(cv, a, b) * (2 * Ev - 2 - cv)


def rama_inf(a, b, n=20001):
    """c1⁻ (Γ = 0, ū₋ = 1) y c0⁻ (N₋ = 0) en (max(y_α, y_β−1), y_β): por cambio de signo en una grilla fina + brentq."""
    ya, yb = yq(a), yq(b)
    lo = max(ya, yb - 1, 0.0)
    cs = np.linspace(lo + 1e-9, yb - 1e-9, n)
    Gs = np.array([Gamma(z, a, b) for z in cs])
    if np.all(Gs > 0): c1 = lo                       # sin régimen mixto (c1⁻ en el borde izquierdo)
    else:
        i = np.where(Gs <= 0)[0][-1]
        c1 = optimize.brentq(lambda z: Gamma(z, a, b), cs[i], cs[i + 1], xtol=1e-14)
    k = kappa(a, b)
    Nf = lambda z: z * rp(z, a, b) - (r(z, a, b) - k)
    Ns = np.array([Nf(z) for z in cs])
    j = [i for i in range(n - 1) if cs[i] > c1 and np.sign(Ns[i]) != np.sign(Ns[i + 1])]
    c0 = optimize.brentq(Nf, cs[j[0]], cs[j[0] + 1], xtol=1e-14) if j else None
    return c1, c0


def W_formula(a, b, m2):
    yb = yq(b)
    if m2 >= 2 / (1 - b): return 0.0, "3 (cero)", None
    c1, c0 = rama_inf(a, b)
    if m2 >= 2 * np.exp(c1):
        cv = np.log(m2 / 2); return r(cv, a, b), "2 (u=1)", (cv, 1.0)
    Mf = lambda z: Q(z, ubar_num(z, a, b)) - m2
    cs = np.linspace(c1 + 1e-7, c0 - 1e-7, 2001)
    Ms = np.array([Mf(z) for z in cs])
    roots = [optimize.brentq(Mf, cs[i], cs[i + 1]) for i in range(len(cs) - 1) if Ms[i] * Ms[i + 1] < 0]
    assert len(roots) == 1, roots
    cv = roots[0]; uv = ubar_num(cv, a, b); k = kappa(a, b)
    return k - uv * (k - r(cv, a, b)), "1 (mixto)", (cv, uv)


def V_formula(a, b, m2):
    """Teorema 2 (sup), con κ = 1 + y_α si β = 1."""
    k = kappa(a, b)
    if k <= 1: return k, "1"
    if m2 >= 2 * np.exp(k - 1): return np.exp(k - 1), "1"
    c1 = np.log(m2 / 2)
    if c1 >= k - 2: return m2 / 2 * (k - c1), "2"
    D_ = lambda z: np.exp(z) * (k - z) - k
    Dp_ = lambda z: np.exp(z) * (k - z - 1)
    ub = lambda z: (z * Dp_(z) - D_(z)) / (D_(z) * (np.exp(z) - 1) - 2 * Dp_(z) * (np.exp(z) - 1 - z))
    c0 = optimize.brentq(lambda z: z * Dp_(z) - D_(z), k - 2 + 1e-9, k - 1 - 1e-12)
    z = optimize.brentq(lambda z: Q(z, ub(z)) - m2, k - 2 + 1e-9, c0 - 1e-9)
    return k + ub(z) * D_(z), "3"


# ================================================================ P
def programa(a, b, m2, sentido, h=0.01, extra=2.0, iters=500):
    """sentido = +1: sup; −1: inf. Planos de corte sobre E g² <= m2. Devuelve (cota_LP, valor factible)."""
    ya, yb = yq(a), yq(b)
    top = (yb if b < 1 else ya) + extra
    cs = np.unique(np.concatenate([np.arange(0, top + 1e-9, h), [ya] + ([yb] if b < 1 else [])]))
    n = len(cs)
    obj = np.array([R(z, a, b) for z in cs])
    mean = np.exp(-cs)
    Km = np.array([[K(p, q) for q in cs] for p in cs])
    A_ub, b_ub = [], []
    e0 = np.zeros(n); e0[0] = 1
    nu = e0.copy()
    best = obj @ nu; bound = sentido * np.inf
    for it in range(iters):
        Kn = Km @ nu
        A_ub.append(2 * Kn); b_ub.append(m2 + nu @ Kn)
        res = linprog(-sentido * obj, A_ub=np.array(A_ub), b_ub=np.array(b_ub), A_eq=mean[None, :], b_eq=[1],
                      bounds=(0, None), method="highs")
        xv = res.x; lp = -sentido * res.fun
        bound = min(bound, lp) if sentido > 0 else max(bound, lp)
        q2 = xv @ Km @ xv
        if q2 <= m2: tt = 1.0
        else:
            qa, qb = e0 @ Km @ e0, e0 @ Km @ xv
            tt = optimize.brentq(lambda t_: (1 - t_) ** 2 * qa + 2 * t_ * (1 - t_) * qb + t_ * t_ * q2 - m2, 0, 1)
        xf = (1 - tt) * e0 + tt * xv
        val = obj @ xf
        best = max(best, val) if sentido > 0 else min(best, val)
        nu = xv
        if abs(bound - best) < 1e-8: break
    return bound, best, cs, xf


print("== P: programa convexo propio para el inf (Teorema 3) ==")
ok = True; filas = []
pares = [(0.3, 0.6), (0.5, 0.9), (0.8, 0.95), (0.9, 0.99)]
for a, b in pares:
    c1, c0 = rama_inf(a, b)
    ms = [1 + np.exp(c1), (2 * np.exp(c1) + 2 / (1 - b)) / 2, 1.5 * 2 / (1 - b)]
    for m2 in ms:
        wf, reg, par = W_formula(a, b, m2)
        lp, feas, cs, xf = programa(a, b, m2, -1)
        good = feas >= wf - 1e-9 and feas - wf <= 2e-3 * max(1, wf) + 1e-6 and abs(lp - feas) < 1e-6
        ok = ok and good
        sop = cs[xf > 1e-4 * xf.max()]
        filas.append(f"({a},{b}) m2={m2:.3f}: régimen {reg}, fórmula {wf:.6f}, programa [{lp:.6f}, {feas:.6f}]"
                     + (f", (c,u)=({par[0]:.4f},{par[1]:.4f})" if par else "") + f", soporte del programa ≈ {np.round(sop, 2).tolist()[:6]}")
for f_ in filas: print("      " + f_)
check(ok, "inf: fórmula <= valor factible del programa (que convergió: cota LP = valor factible) y la brecha es de grilla, en los tres regímenes")

print("== P: α = 0 (abierto en f9ca0d6) ==")
ok = True; filas = []
for b in [0.5, 0.6, 0.9, 0.99]:
    yb = yq(b)
    c1 = max(yb - 1, 0.0)
    for m2 in [2.2, 1 + np.exp(c1) if c1 > 0 else 3.0, (2 * np.exp(c1) + 2 / (1 - b)) / 2]:
        if m2 >= 2 / (1 - b): continue
        wf, reg, par = W_formula(0.0, b, m2)
        lp, feas, cs, xf = programa(0.0, b, m2, -1)
        good = feas >= wf - 1e-9 and feas - wf <= 2e-3 * max(1, wf) + 1e-6 and abs(lp - feas) < 1e-6
        ok = ok and good
        filas.append(f"(0,{b}) m2={m2:.3f}: c1⁻ calculado {rama_inf(0.0, b)[0]:.4f} vs (y_β−1)_+ = {c1:.4f}; régimen {reg}, fórmula {wf:.6f}, programa [{lp:.6f}, {feas:.6f}]")
for f_ in filas: print("      " + f_)
check(ok, "α = 0: las mismas fórmulas (con c1⁻ = (y_β − 1)_+, como dice §3.6) coinciden con el programa")

# ================================================================ C
print("== C: certificados por cuadratura ==")


def h_of(xv, cv, uv):
    th0, th1 = 1 - uv, uv * np.exp(cv)
    return th0 * K(xv, 0) + th1 * K(xv, cv)


def certificado(a, b, cv, uv, sentido):
    """Ψ = r − λ − (sentido) 2η e^x h; sentido=+1 sup (Ψ <= 0), −1 inf (Ψ₋ >= 0)."""
    th0, th1 = 1 - uv, uv * np.exp(cv)
    two_eta = sentido * rp(cv, a, b) / (th0 + th1)
    lam = r(cv, a, b) - sentido * two_eta * np.exp(cv) * h_of(cv, cv, uv)
    yb = yq(b) if b < 1 else yq(a) + 5
    xs = np.linspace(0, yb + 6, 3001)
    Psi = np.array([r(z, a, b) - lam - sentido * two_eta * np.exp(z) * h_of(z, cv, uv) for z in xs])
    # comprobación de h por cuadratura en algunos puntos
    gs = lambda y: (1 - uv) * y + uv * np.exp(cv) * max(y - cv, 0)
    errh = max(abs(integrate.quad(lambda y: max(y - z, 0) * gs(y) * np.exp(-y), 0, 80, points=[z, cv], limit=200)[0] - h_of(z, cv, uv))
               for z in [0, cv / 2, cv, cv + 1])
    return Psi, two_eta, errh


ok = True
for a, b in [(0.9, 0.99), (0.95, 0.975)]:
    k = kappa(a, b)
    D_ = lambda z: np.exp(z) * (k - z) - k
    Dp_ = lambda z: np.exp(z) * (k - z - 1)
    ub = lambda z: (z * Dp_(z) - D_(z)) / (D_(z) * (np.exp(z) - 1) - 2 * Dp_(z) * (np.exp(z) - 1 - z))
    c0 = optimize.brentq(lambda z: z * Dp_(z) - D_(z), k - 2 + 1e-9, k - 1 - 1e-12)
    for cv in np.linspace(k - 2 + 0.01, c0 - 0.01, 4):
        Psi, te, errh = certificado(a, b, cv, ub(cv), +1)
        ok = ok and Psi.max() <= 1e-9 and te > 0 and errh < 1e-10 and 0 < ub(cv) < 1
check(ok, "paso 10: en 8 puntos de la rama mixta del sup, η > 0, ū ∈ (0,1) y Ψ <= 0 en [0, y_β+6] (h por cuadratura)")
ok = True; filas = []
for a, b in pares + [(0.0, 0.9), (0.0, 0.99)]:
    c1, c0 = rama_inf(a, b)
    pts = []
    if c0 is not None and c0 - c1 > 1e-3:
        pts += [(cv, ubar_num(cv, a, b)) for cv in np.linspace(c1 + 1e-3 * (c0 - c1), c0 - 1e-3 * (c0 - c1), 3)]
    pts += [(cv, 1.0) for cv in np.linspace(max(c1, 1e-3), yq(b) - 1e-3, 3)]
    mn = min(certificado(a, b, cv, uv, -1)[0].min() for cv, uv in pts)
    ok = ok and mn >= -1e-9
    filas.append(f"({a},{b}): c1⁻={c1:.4f}, c0⁻={c0 if c0 is None else round(c0, 4)}; min Ψ₋ = {mn:.1e} en {len(pts)} puntos")
for f_ in filas: print("      " + f_)
check(ok, "Teorema 3(b): Ψ₋ >= 0 en la rama mixta y en la rama u = 1 (incluido α = 0)")

# ================================================================ T
print("== T: β = 1 (TVaR) ==")
ok = True; filas = []
for a in [0.5, 0.8, 0.95]:
    ya = yq(a)
    for m2 in [2.5, 4.0, 8.0, 30.0]:
        vf, reg = V_formula(a, 1.0, m2)
        lp, feas, cs, xf = programa(a, 1.0, m2, +1, h=0.01, extra=4.0)
        good = feas <= vf + 1e-7 and vf - feas <= 2e-3 * vf and abs(lp - feas) < 1e-6
        ok = ok and good
        filas.append(f"α={a} m2={m2}: régimen {reg}, fórmula {vf:.6f}, programa [{feas:.6f}, {lp:.6f}]")
for f_ in filas: print("      " + f_)
check(ok, "sup TVaR con segundo momento = Teorema 2 con κ = 1 + y_α (12 casos)")
a = 0.8; ya = yq(a); m2 = 30.0; C = np.log(m2 / 2)
tv = r(C, a, 1.0)
check(abs(tv - 1 / (1 - a)) < 1e-12 and C > ya,
      f"β = 1, régimen 1: e^C (Y−C)_+ con C = ln(m2/2) = {C:.3f} > y_α tiene E X² = m2 y TVaR = 1/(1−α) = {tv:.4f}: "
      "el sup SE ALCANZA con '=' y el maximizador NO es g_(c,u) con c < y_α (el Teorema 2(a) y (c)1 no valen 'tal cual')")
# inf TVaR: α = 0 es la media
check(abs(R(0, 0.0, 1.0) - 1) < 1e-15 and abs(r(2.0, 0.0, 1.0) - 1) < 1e-12,
      "β = 1, α = 0: TVaR_0 = E X = 1 para toda g (r ≡ 1): el inf 1 + y_0 = 1 SÍ se alcanza (excepción a 'no se alcanza')")

# ================================================================ G
print("== G: pares de exp07 con α = 0,02 ==")
for a, b in [(0.02, 0.03), (0.02, 0.07969230769230769), (0.02, 0.10453846153846152), (0.02, 0.204), (0.02, 0.229)]:
    c1, c0 = rama_inf(a, b, n=200001)
    ya, yb = yq(a), yq(b)
    print(f"      ({a},{b:.4f}): y_α={ya:.5f}, y_β={yb:.5f}; c1⁻={c1:.7f}, c0⁻={c0 if c0 is None else round(c0, 7)}; "
          f"ancho de la rama = {(c0 - c1) if c0 else 0:.2e}; paso de la grilla de exp07 = {(yb - ya) / 6000:.2e}")
# ================================================================ S36: §3.6 (commit 32cfdb8)
print("== S36: §3.6, condiciones de régimen del inf para todo α >= 0 ==")
ya_, yb_ = sp.symbols("y_a y_b", positive=True)
b_ = sp.exp(-yb_); rho_ = sp.exp(-ya_) - sp.exp(-yb_)
kap_ = (sp.exp(-ya_) * (1 + ya_) - b_ * (1 + yb_)) / rho_
F_ = lambda tt: rho_ * kap_ - 1 + (1 - tt) * sp.exp(-tt) + b_ * tt * (2 + yb_ - tt)
check(sp.simplify(F_(0) - rho_ * kap_) == 0, "F(0) = ρκ > 0")
check(sp.simplify(F_(1) - sp.exp(-ya_) * (1 + ya_ - sp.exp(ya_))) == 0, "F(1) = e^{−y_α}(1 + y_α − e^{y_α}) (< 0 si y_α > 0)")
d_ = kap_ - ya_
check(sp.simplify(F_(yb_ - ya_) - rho_ * (d_ - 2) * (sp.exp(ya_) - 1 - ya_)) == 0,
      "F(y_β − y_α) = ρ(d − 2)(e^{y_α} − 1 − y_α), d = κ − y_α ∈ [0,1] (< 0 si y_α > 0)")
Dg2, Dpg2 = sp.symbols("D Dp", real=True)
Ng = c * Dpg2 - Dg2; Deng = Dg2 * (E - 1) - 2 * Dpg2 * (E - 1 - c)
check(sp.simplify(Deng - Ng - (E * Dg2 - Dpg2 * (2 * E - 2 - c))) == 0, "Den − N = E·D − D'(2E − 2 − c) para D general")
check(sp.simplify((E * Dg2 - Dpg2 * (2 * E - 2 - c)).subs({Dg2: k0 - rc, Dpg2: -rpc}) - G) == 0,
      "  con D₋ = κ − r y D₋' = −r' es exactamente Γ")
Dsol = Dpg2 * (2 * E - 2 - c) / E
check(sp.simplify(Ng.subs(Dg2, Dsol) - Dpg2 * (E * (c - 2) + c + 2) / E) == 0, "en Γ = 0: N₋ = D₋'(E(c−2)+c+2)/E > 0")
# numérico: c1⁻ por el primer cero de F contra el cambio de signo de Γ (rama_inf), y límite N₋ → −κ
ok = True; filas = []
for a, b in [(0.3, 0.6), (0.5, 0.9), (0.8, 0.95), (0.9, 0.99), (0.02, 0.03), (0.0, 0.5), (0.0, 0.9), (0.0, 0.99)]:
    ya, yb = yq(a), yq(b); k = kappa(a, b); rh = b - a; bq = 1 - b
    Ff = lambda tt: rh * k - 1 + (1 - tt) * np.exp(-tt) + bq * tt * (2 + yb - tt)
    T = min(1.0, yb - ya)
    ts = np.linspace(1e-12, T, 200001); Fs = Ff(ts)
    idx = np.where(Fs <= 0)[0]
    t1 = optimize.brentq(Ff, ts[idx[0] - 1], ts[idx[0]]) if len(idx) and idx[0] > 0 else (T if len(idx) else None)
    c1F = yb - t1 if t1 is not None else max(ya, yb - 1, 0)
    if a == 0: c1F = max(yb - 1, 0.0) if t1 is None or abs(t1 - T) < 1e-9 else c1F
    c1G, c0 = rama_inf(a, b)
    Nlim = (yb - 1e-7) * (-rp(yb - 1e-7, a, b)) - (k - r(yb - 1e-7, a, b))
    ok = ok and abs(c1F - c1G) < 1e-6 and abs(Nlim + k) < 1e-5 and (a > 0 or abs(c1F - max(yb - 1, 0)) < 1e-6)
    filas.append(f"({a},{b}): c1⁻ por F = {c1F:.6f}, por Γ = {c1G:.6f}; N₋(y_β⁻) = {Nlim:.5f} vs −κ = {-k:.5f}")
for f_ in filas: print("      " + f_)
check(ok, "umbral c1⁻ = y_β − t1 coincide con el cambio de signo de Γ; α = 0 da (y_β − 1)_+; N₋ → −κ en y_β")
print("RESULTADO:", "TODO OK" if OK else "HAY FALLAS")
