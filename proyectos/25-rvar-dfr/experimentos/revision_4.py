"""Revisión 4 del proyecto 25: §3.7 (Teorema 4, DFRA con media) y §3.8 (Teorema 5, DFRA con media y segundo momento).
Código propio. No importa exp09–exp12.
  A  Lema A: leyes de mezclas de rayos k_c = y·1{y>c} -> Λ(x)/x no creciente (supervivencia calculada directamente);
     g con g/y no monótona -> Λ(x)/x crece en algún punto. E k_c, S(c) por cuadratura.
  H  Programa propio en la parametrización g(y) = y·h(y), h escalonada, no decreciente, >= 0, continua por izquierda
     (saltos en una grilla que contiene y_α, y_β): media y RVaR lineales en h, E g² = Σ v_j h_j² (diagonal). Sin rayos.
     - Teorema 4 (LP, sólo media): sup e inf, con α = 0 y β = 1.
     - Teorema 5 (planos de corte): sup e inf en los cuatro regímenes.
  K  Sympy: E[Y k̃_c], q(c), Q_c(u), monotonía de q, q_β < 2/(1−β), álgebra de los contactos (sup e inf).
     Certificados por cuadratura: ψ <= 0 (sup), ψ₋ >= 0 (inf), RVaR(g*) = λ ± 2η m2.
  D  Consistencia: sup DFRA >= sup DFR (Teorema 2) e inf DFRA <= inf DFR (Teorema 3), con las fórmulas DFR
     tomadas de mi revision_3.py.
  V  Límite VaR: y_α/((1−α)(1+y_α)) = inversa de la cota DFRA de Sengupta (1994, Tabla 2, r = 1):
     F̄(x) <= δ con δ(1 − 1/ln δ) = μ/x.
"""
import os
import numpy as np
import sympy as sp
from scipy import integrate, optimize
from scipy.optimize import linprog

OK = True


def check(c, msg):
    global OK
    print(("OK    " if c else "FALLA ") + msg, flush=True)
    OK = OK and bool(c)


# funciones DFR de mi revisión 3 (kappa, R, r, rp, K, Q, ubar_num, Gamma, rama_inf, W_formula, V_formula)
_src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "revision_3.py"), encoding="utf-8").read()
_pre = _src.split("# ================================================================ S")[0]
_form = _src.split("# ================================================================ formulas (desde cero)")[1].split(
    "# ================================================================ P")[0]
exec(_pre.split('"""', 2)[2])
exec(_form)

yq = lambda u: np.inf if u >= 1 else -np.log1p(-u)
T_ = lambda m: (m * m + 2 * m + 2) * np.exp(-m)          # E[Y² 1{Y>m}]
Ek = lambda c: (1 + c) * np.exp(-c)
q = lambda c: (c * c + 2 * c + 2) * np.exp(c) / (1 + c) ** 2


def S(c, a, b):
    """RVaR(k_c), fórmula de PRUEBA §3.7."""
    ya, yb = yq(a), yq(b)
    if c <= ya: return kappa(a, b)
    if c >= yb: return 0.0
    tail = (1 - b) * (1 + yb) if b < 1 else 0.0
    return (Ek(c) - tail) / (b - a)


def s_alpha(a, b): return kappa(a, b) / ((1 - a) * (1 + yq(a)))


# ================================================================ A
print("== A: Lema A y rayos ==")
err = 0
for c in [0.0, 0.4, 1.3, 2.7]:
    err = max(err, abs(integrate.quad(lambda y: y * np.exp(-y), c, 80)[0] - Ek(c)))
    for a, b in [(0.3, 0.6), (0.9, 0.99), (0.5, 1.0)]:
        ya, yb = yq(a), yq(b)
        hi = yb if b < 1 else 80
        v = integrate.quad(lambda y: y * (y > c) * np.exp(-y), ya, hi, points=[c] if ya < c < hi else None, limit=200)[0] / (b - a)
        err = max(err, abs(v - S(c, a, b)))
check(err < 1e-10, f"E k_c = (1+c)e^(−c) y S(c) = RVaR(k_c) por cuadratura (error {err:.1e})")


def Lambda_de_g(gfun, xs, Y=60, n=600001):
    """Λ(x) = −ln P(g(Y) > x), por la ley de Y (grilla fina en y)."""
    ys = np.linspace(0, Y, n); gv = gfun(ys)
    w = np.exp(-ys)
    out = []
    for x in xs:
        mask = gv > x
        if not mask.any(): out.append(np.inf); continue
        ystar = ys[np.argmax(mask)]           # primer y con g(y) > x (g no decreciente)
        out.append(ystar)                     # P(Y > y*) = e^{−y*}  ->  Λ = y*
    return np.array(out)


rng = np.random.default_rng(4)
ok1 = True
for _ in range(20):
    cs = np.sort(rng.uniform(0, 3, 3)); wts = rng.uniform(0.1, 1, 3)
    gfun = lambda y, cs=cs, wts=wts: sum(w_ * y * (y > c_) for c_, w_ in zip(cs, wts))
    xs = np.linspace(0.05, 8, 300)
    L = Lambda_de_g(gfun, xs)
    rat = L / xs
    ok1 = ok1 and np.all(np.diff(rat[np.isfinite(rat)]) <= 1e-3)
check(ok1, "20 mezclas al azar de 3 rayos: Λ(x)/x no creciente (DFRA)")
# g convexa con g/y no monótona: g = (y−1)_+ (DFR, también DFRA) vs g = min(y,1) + (y−2)_+ (g/y baja en (1,2))
gbad = lambda y: np.minimum(y, 1.0) + np.maximum(y - 2, 0)
xs = np.linspace(0.05, 5, 400); L = Lambda_de_g(gbad, xs); rat = L / xs
check(np.any(np.diff(rat) > 1e-3), "g = min(y,1) + (y−2)_+ (g/y decrece en (1,2)): Λ(x)/x crece en algún punto, no es DFRA")


# ================================================================ H
def grilla(a, b, h=0.01, extra=6.0):
    ya, yb = yq(a), yq(b)
    top = (yb if b < 1 else ya) + extra
    pts = np.unique(np.concatenate([np.arange(h, top + 1e-9, h), [ya] if ya > 0 else [], [yb] if b < 1 else []]))
    pts = pts[pts > 0]
    lo = np.concatenate([[0.0], pts])          # celdas (lo_j, hi_j], la última hasta ∞
    hi = np.concatenate([pts, [np.inf]])
    I1 = lambda l, u_: ((1 + l) * np.exp(-l) - ((1 + u_) * np.exp(-u_) if np.isfinite(u_) else 0))
    I2 = lambda l, u_: (T_(l) - (T_(u_) if np.isfinite(u_) else 0))
    mvec = np.array([I1(l, u_) for l, u_ in zip(lo, hi)])
    vvec = np.array([I2(l, u_) for l, u_ in zip(lo, hi)])
    hiR = yb if b < 1 else np.inf
    wvec = np.array([I1(max(l, ya), min(u_, hiR)) if min(u_, hiR) > max(l, ya) else 0.0 for l, u_ in zip(lo, hi)]) / (b - a)
    return lo, hi, mvec, vvec, wvec


def prog_h(a, b, m2, sentido, iters=800):
    lo, hi, mv, vv, wv = grilla(a, b)
    n = len(mv)
    # monotonía: h_{j} − h_{j+1} <= 0
    Amono = np.zeros((n - 1, n)); Amono[np.arange(n - 1), np.arange(n - 1)] = 1; Amono[np.arange(n - 1), np.arange(1, n)] = -1
    if m2 is None:
        res = linprog(-sentido * wv, A_ub=Amono, b_ub=np.zeros(n - 1), A_eq=mv[None, :], b_eq=[1], bounds=(0, None), method="highs")
        return -sentido * res.fun, None, res.x, (lo, hi)
    cuts_A, cuts_b = [], []
    hh = np.ones(n)                                 # h ≡ 1: Exp(1), E g² = 2
    one = np.ones(n)
    best = wv @ one; bound = sentido * np.inf
    for it in range(iters):
        cuts_A.append(2 * vv * hh); cuts_b.append(m2 + vv @ (hh * hh))
        res = linprog(-sentido * wv, A_ub=np.vstack([Amono, np.array(cuts_A)]), b_ub=np.concatenate([np.zeros(n - 1), cuts_b]),
                      A_eq=mv[None, :], b_eq=[1], bounds=(0, None), method="highs")
        x = res.x; lp = -sentido * res.fun
        bound = min(bound, lp) if sentido > 0 else max(bound, lp)
        f = lambda t: vv @ ((1 - t) * one + t * x) ** 2 - m2
        t = 1.0 if f(1.0) <= 0 else optimize.brentq(f, 0, 1)
        xf = (1 - t) * one + t * x
        val = wv @ xf
        if (sentido > 0 and val > best) or (sentido < 0 and val < best): best, hbest = val, xf
        elif it == 0: hbest = xf
        hh = x
        if abs(bound - best) < 1e-9 * max(1, abs(best)): break
    return best, bound, hbest, (lo, hi)


print("== H: Teorema 4 (sólo media), LP propio en h = g/y ==")
ok = True; filas = []
for a, b in [(0.0, 0.5), (0.3, 0.6), (0.5, 0.9), (0.9, 0.99), (0.95, 0.975), (0.5, 1.0), (0.9, 1.0)]:
    sup, _, hs, (lo, hi) = prog_h(a, b, None, +1)
    inf, _, hi_, _ = prog_h(a, b, None, -1)
    sa = s_alpha(a, b) if a > 0 else kappa(a, b)
    infF = 0.0 if b < 1 else 1 + yq(a)
    salto = lo[np.argmax(hs > 1e-9)] if np.any(hs > 1e-9) else None
    ok = ok and abs(sup - sa) < 1e-9 * sa and abs(inf - infF) < 1e-9 * max(1, infF)
    filas.append(f"({a},{b}): sup LP = {sup:.8f}, fórmula s(y_α) = {sa:.8f}; inf LP = {inf:.8f} (fórmula {infF:.6f}); "
                 f"h del sup arranca en y = {salto:.4f} (y_α = {yq(a):.4f})")
for f_ in filas: print("      " + f_)
check(ok, "Teorema 4: sup = κ/((1−α)(1+y_α)) (κ si α = 0) e inf = 0 (β < 1) o 1 + y_α (β = 1), exacto a 1e-9")

print("== H: Teorema 5 (media y segundo momento), programa propio en h ==")


def EYkt(c): return (c * c + 2 * c + 2) / (1 + c)


def u_of(c, m2):
    A2 = q(c) - 2 * EYkt(c) + 2; B = 2 * c * c / (1 + c); C0 = 2 - m2
    if A2 < 1e-15: return -C0 / B
    return (-B + np.sqrt(B * B - 4 * A2 * C0)) / (2 * A2)


def V5(a, b, m2):
    ya = yq(a); k = kappa(a, b); sa = s_alpha(a, b)
    if m2 >= q(ya): return sa, "sup: s_α"
    u = u_of(ya, m2); return k + u * (sa - k), f"sup: mezcla u={u:.4f}"


def W5(a, b, m2):
    yb = yq(b); k = kappa(a, b)
    if m2 >= q(yb): return 0.0, "inf: 0"
    u = u_of(yb, m2); return (1 - u) * k, f"inf: mezcla u={u:.4f}"


ok = True; filas = []
for a, b in [(0.3, 0.6), (0.5, 0.9), (0.8, 0.95), (0.9, 0.99)]:
    qa, qb = q(yq(a)), q(yq(b))
    for m2 in [(2 + qa) / 2, (qa + qb) / 2, 1.5 * qb]:
        vf, rv = V5(a, b, m2); wf, rw = W5(a, b, m2)
        vs, vb, _, _ = prog_h(a, b, m2, +1)
        ws, wb, _, _ = prog_h(a, b, m2, -1)
        good = abs(vs - vf) < 1e-6 * max(1, vf) and abs(ws - wf) < 1e-6 * max(1, wf)
        ok = ok and good
        filas.append(f"({a},{b}) q_α={qa:.3f} q_β={qb:.3f} m2={m2:.3f}: {rv} {vf:.7f} | programa {vs:.7f} (cota {vb:.7f}); "
                     f"{rw} {wf:.7f} | programa {ws:.7f} (cota {wb:.7f})")
for f_ in filas: print("      " + f_)
check(ok, "Teorema 5: los cuatro regímenes (sup mezcla / s_α, inf mezcla / 0) coinciden con el programa a 1e-6")

# ================================================================ K
print("== K: álgebra y certificados del Teorema 5 ==")
c, u, y = sp.symbols("c u y", positive=True)
Ekc = sp.integrate(y * sp.exp(-y), (y, c, sp.oo))
EY2 = sp.integrate(y ** 2 * sp.exp(-y), (y, c, sp.oo))
check(sp.simplify(Ekc - (1 + c) * sp.exp(-c)) == 0 and sp.simplify(EY2 / Ekc - (c ** 2 + 2 * c + 2) / (1 + c)) == 0,
      "E k_c = (1+c)e^(−c); E[Y k̃_c] = (c²+2c+2)/(1+c)")
qs = EY2 / Ekc ** 2
check(sp.simplify(qs - (c ** 2 + 2 * c + 2) * sp.exp(c) / (1 + c) ** 2) == 0, "E k̃_c² = q(c) = (c²+2c+2)e^c/(1+c)²")
Qc = 2 + 2 * u * (EY2 / Ekc - 2) + u ** 2 * (qs - 2 * EY2 / Ekc + 2)
check(sp.simplify(2 * (EY2 / Ekc - 2) - 2 * c ** 2 / (1 + c)) == 0 and sp.simplify(Qc.subs(u, 1) - qs) == 0,
      "Q_c(u) = 2 + u·2c²/(1+c) + u²E(k̃−Y)², Q_c(1) = q(c)")
dlogq = sp.diff(sp.log((c ** 2 + 2 * c + 2) * sp.exp(c) / (1 + c) ** 2), c)
check(sp.simplify(sp.together(dlogq) - (c ** 3 + 3 * c ** 2 + 4 * c) / ((c ** 2 + 2 * c + 2) * (1 + c))) == 0,
      "(ln q)' = (c³+3c²+4c)/((c²+2c+2)(1+c)) > 0: q creciente")
check(sp.simplify(2 * (1 + c) ** 2 - (c ** 2 + 2 * c + 2) - (c ** 2 + 2 * c)) == 0, "q(c) < 2e^c ⟺ c²+2c > 0: q_β < 2/(1−β)")
# contactos (sup): ψ(0) = κ − λ − 2η(2θ0 + θ1 T(a)), ψ(a) = κ − λ(1+a)e^{−a} − 2η T(a)(θ0+θ1)
a_, lam, eta2, th0, th1, kap = sp.symbols("a lambda eta2 theta0 theta1 kappa", real=True)
Ta = (a_ ** 2 + 2 * a_ + 2) * sp.exp(-a_)
e1 = 1 - (1 + a_) * sp.exp(-a_)
sol = sp.solve([kap - lam - eta2 * (2 * th0 + th1 * Ta), kap - lam * (1 + a_) * sp.exp(-a_) - eta2 * Ta * (th0 + th1)], [lam, eta2], dict=True)[0]
check(sp.simplify(sol[lam] * e1 + sol[eta2] * th0 * (2 - Ta)) == 0 and
      sp.simplify(kap / sol[eta2] - (th0 * a_ ** 2 * sp.exp(-a_) / e1 + th1 * Ta)) == 0,
      "sup: λe₁ = −2ηθ₀(2 − T(a)) y κ = 2η[θ₀a²e^(−a)/e₁ + θ₁T(a)]")
bq = sp.symbols("bq", positive=True)
Tb = (bq ** 2 + 2 * bq + 2) * sp.exp(-bq); e1b = (1 + bq) * sp.exp(-bq)
sol = sp.solve([kap - lam + eta2 * (2 * th0 + th1 * Tb), -lam * e1b + eta2 * Tb * (th0 + th1)], [lam, eta2], dict=True)[0]
check(sp.simplify(sol[lam] - sol[eta2] * Tb * (th0 + th1) / e1b) == 0 and
      sp.simplify(kap / sol[eta2] - (th0 * (Tb / e1b - 2) + th1 * Tb * (1 / e1b - 1))) == 0,
      "inf: λ = 2ηT(b')(θ₀+θ₁)/e₁' y κ = 2η[θ₀(T/e₁' − 2) + θ₁T(1/e₁' − 1)]")
check(sp.simplify(Tb / e1b - (bq ** 2 + 2 * bq + 2) / (1 + bq)) == 0 and sp.simplify(sp.exp(-a_) * (sp.exp(a_) - 1 - a_ - a_ ** 2 / 2) - (1 - Ta / 2)) == 0,
      "T(b')/e₁' = (b'²+2b'+2)/(1+b') > 2, y 2 − T(a) = 2e^(−a)(e^a − 1 − a − a²/2) > 0")


def certificado5(a, b, m2, lado):
    ya, yb = yq(a), yq(b); k = kappa(a, b)
    cpt = ya if lado > 0 else yb
    u_ = u_of(cpt, m2)
    t0, t1 = 1 - u_, u_ / Ek(cpt)
    gs = lambda yy: t0 * yy + t1 * yy * (yy > cpt)
    Ekg = lambda cc: integrate.quad(lambda yy: yy * gs(yy) * np.exp(-yy), cc, 90, points=[cpt] if cc < cpt else None, limit=300)[0]
    # λ, η de los dos contactos (0 y cpt): resolver el sistema lineal numéricamente
    A = np.array([[1.0, lado * Ekg(0)], [Ek(cpt), lado * Ekg(cpt)]])
    rhs = np.array([S(0, a, b), S(cpt, a, b)])
    lam_, te = np.linalg.solve(A, rhs)           # S(c) = λ E k_c + lado·2η E[k_c g*]
    xs = np.linspace(0, yb + 6, 1200)
    psi = np.array([S(z, a, b) - lam_ * Ek(z) - lado * te * Ekg(z) for z in xs])
    E2 = t0 ** 2 * 2 + 2 * t0 * t1 * T_(cpt) + t1 ** 2 * T_(cpt)
    rv = t0 * k + t1 * Ek(cpt) * S(cpt, a, b) / Ek(cpt)
    return psi, te, lam_, abs(E2 - m2), abs(rv - (lam_ + lado * te * m2))


ok = True; filas = []
for a, b in [(0.3, 0.6), (0.9, 0.99), (0.8, 0.95)]:
    qa, qb = q(yq(a)), q(yq(b))
    p1, te1, l1, e2a, eqa = certificado5(a, b, (2 + qa) / 2, +1)
    p2, te2, l2, e2b, eqb = certificado5(a, b, (2 + qb) / 2, -1)
    ok = ok and p1.max() <= 1e-9 and te1 > 0 and p2.min() >= -1e-9 and te2 > 0 and max(e2a, e2b, eqa, eqb) < 1e-8
    filas.append(f"({a},{b}): sup m2={(2+qa)/2:.3f}: 2η={te1:.4f}, λ={l1:.4f}, max ψ={p1.max():.1e}; "
                 f"inf m2={(2+qb)/2:.3f}: 2η={te2:.4f}, min ψ₋={p2.min():.1e}")
for f_ in filas: print("      " + f_)
check(ok, "certificados por cuadratura: η > 0, ψ <= 0 (sup), ψ₋ >= 0 (inf), E g*² = m2 y RVaR(g*) = λ ± 2η m2")

# ================================================================ D
print("== D: DFRA contra DFR ==")
ok = True; peor_s = np.inf; peor_i = np.inf
for a, b in [(0.3, 0.6), (0.5, 0.9), (0.8, 0.95), (0.9, 0.99), (0.95, 0.975), (0.99, 0.999)]:
    for m2 in [2.05, 2.5, 3, 4, 6, 10, 20, 60, 200]:
        vA, _ = V5(a, b, m2); vD, _ = V_formula(a, b, m2)
        wA, _ = W5(a, b, m2); wD, _, _ = W_formula(a, b, m2)
        peor_s = min(peor_s, vA - vD); peor_i = min(peor_i, wD - wA)
        ok = ok and vA >= vD - 1e-10 and wA <= wD + 1e-10
check(ok, f"sup DFRA >= sup DFR (min diferencia {peor_s:.2e}) e inf DFRA <= inf DFR (min diferencia {peor_i:.2e}), 6 pares × 9 m2")
a, b, m2 = 0.9, 0.99, 4.0
print(f"      (0,9; 0,99), m2 = 4: sup DFRA {V5(a,b,m2)[0]:.5f}, sup DFR {V_formula(a,b,m2)[0]:.5f}; inf DFRA {W5(a,b,m2)[0]:.5f}, inf DFR {W_formula(a,b,m2)[0]:.5f}")

# ================================================================ V
print("== V: límite VaR contra Sengupta (1994), Tabla 2, DFRA, r = 1 ==")
ok = True
for a in [0.1, 0.5, 0.9, 0.99]:
    x = yq(a) / ((1 - a) * (1 + yq(a)))
    delta = 1 - a
    ok = ok and abs(delta * (1 - 1 / np.log(delta)) - 1 / x) < 1e-12
check(ok, "sup VaR_α = y_α/((1−α)(1+y_α)) es la x con δ_x = 1−α en δ(1 − 1/ln δ) = μ/x (μ = 1): la cota de Sengupta invertida")
print("RESULTADO:", "TODO OK" if OK else "HAY FALLAS")
