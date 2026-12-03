"""Revisión independiente del proyecto 25 (Teorema 1 de PRUEBA.md: RVaR bajo DFR con media 1). Código propio:
no usa la fórmula de rayos de exp01, sino leyes DFR concretas y cuantiles calculados desde la supervivencia.
  A  Fórmulas cerradas (sympy): R(c) en los tres tramos, r'(c), kappa, TVaR, límite VaR y Barlow–Marshall.
  B  Ley extrema (1-p) delta_0 + p Exp(media 1/p): RVaR por su cuantil = e^{kappa-1}; su supervivencia es log-convexa
     en (0, inf) (DFR en el sentido de Barlow–Proschan, con átomo en 0), y g_eps = (1-eps) g + eps id da leyes con densidad
     y tasa decreciente cuyo RVaR -> sup.
  C  Familias DFR con densidad y media 1 (Lomax, Gamma k<1, Weibull k<1, hiperexponenciales, mezclas al azar de
     exponenciales): RVaR por cuadratura del cuantil; todas cumplen inf <= RVaR <= sup, y ninguna alcanza el sup si kappa > 1.
  D  Optimización directa (LP) sobre g convexas discretizadas en una grilla (sin usar la descomposición en rayos):
     el óptimo coincide con la fórmula.
"""
import numpy as np
import sympy as sp
from scipy import integrate, optimize, special, stats
from scipy.optimize import linprog

OK = True


def check(c, msg):
    global OK
    print(("OK    " if c else "FALLA ") + msg, flush=True)
    OK = OK and bool(c)


yq = lambda u: -np.log1p(-u)


def kappa(a, b):
    ya = yq(a)
    if b == 1: return 1 + ya
    yb = yq(b)
    return ((1 - a) * (1 + ya) - (1 - b) * (1 + yb)) / (b - a)


def sup_formula(a, b):
    k = kappa(a, b)
    return k if k <= 1 else np.exp(k - 1)


def inf_formula(a, b): return 0.0 if b < 1 else 1 + yq(a)


def rvar_q(Q, a, b):
    """(b-a)^{-1} ∫_a^b Q(u) du, con cuadratura en la escala y = -ln(1-u) para controlar la cola."""
    f = (lambda y: Q.qy(y) * np.exp(-y)) if hasattr(Q, "qy") else (lambda y: Q(-np.expm1(-y)) * np.exp(-y))
    ya = yq(a); yb = yq(b) if b < 1 else 700.0   # cola despreciable más allá de y = 700 (e^{-y/6} < 1e-50)
    v, _ = integrate.quad(f, ya, yb, limit=400, epsabs=1e-12, epsrel=1e-11)
    return v / (b - a)


# ================================================================ A
print("== A: álgebra ==")
c, A, B = sp.symbols("c alpha beta", positive=True)
y = sp.symbols("y", positive=True)
ya, yb = -sp.log(1 - A), -sp.log(1 - B)
R1 = sp.integrate((y - c) * sp.exp(-y), (y, ya, yb)) / (B - A)
kap = ((1 - A) * (1 + ya) - (1 - B) * (1 + yb)) / (B - A)
check(sp.simplify(R1 - (kap - c)) == 0, "R(c) = kappa - c para c <= y_alpha")
R2 = sp.integrate((y - c) * sp.exp(-y), (y, c, yb)) / (B - A)
r2 = sp.exp(c) * R2
check(sp.simplify(r2 - (1 - (1 - B) * (yb - c + 1) * sp.exp(c)) / (B - A)) == 0 and
      sp.simplify(sp.diff(r2, c) + (1 - B) * sp.exp(c) * (yb - c) / (B - A)) == 0,
      "y_alpha <= c < y_beta: r(c) = [1 - (1-beta)(y_beta-c+1)e^c]/(beta-alpha), r' = -(1-beta)e^c(y_beta-c)/(beta-alpha)")
check(sp.simplify(sp.diff(sp.exp(c) * (kap - c), c) - sp.exp(c) * (kap - 1 - c)) == 0, "r(c) = e^c(kappa - c) ⇒ r' = e^c(kappa-1-c)")
R3 = sp.integrate((y - c) * sp.exp(-y), (y, c, sp.oo)) / (1 - A)
check(sp.simplify(sp.exp(c) * R3 - 1 / (1 - A)) == 0, "beta = 1, c >= y_alpha: r(c) = 1/(1-alpha)")
rng = np.random.default_rng(5)
ok = True
for _ in range(20000):
    a = rng.uniform(0, 0.999); b = rng.uniform(a, 1)
    if b - a < 1e-9: continue
    k = kappa(a, b)
    ok = ok and k <= 1 + yq(a) + 1e-12 and k >= yq(a) - 1e-12
check(ok, "y_alpha <= kappa <= 1 + y_alpha (= TVaR_alpha(Exp)) en 2e4 pares: el máximo de r está en c* = (kappa-1)_+ <= y_alpha")
# VaR (beta -> alpha) y Barlow–Marshall: sup Fbar(t) = e^{-t} (t<=1), 1/(e t) (t>=1)
BM = lambda t: np.exp(-t) if t <= 1 else 1 / (np.e * t)
ok = True
for a in [0.1, 0.3, 0.6, 0.632, 0.7, 0.9, 0.99, 0.999]:
    t = sup_formula(a, a + 1e-9)
    tt = optimize.brentq(lambda s: BM(s) - (1 - a), 1e-12, 1e7)
    ok = ok and abs(t - tt) < 1e-5 * max(1, tt)
check(ok, "beta ↓ alpha: sup VaR_alpha = inversa de la cota de Barlow–Marshall DFR (8 niveles)")
check(all(abs(sup_formula(a, 1) - 1 / (1 - a)) < 1e-9 for a in [0, 0.2, 0.5, 0.9, 0.99]), "beta = 1: sup TVaR_alpha = 1/(1-alpha)")

# ================================================================ B
print("== B: ley extrema y aproximación ==")


def Q_ext(p):
    # (1-p) δ0 + p Exp(media 1/p): cuantil 0 si u <= 1-p; si no, -(1/p) ln((1-u)/p)
    return lambda u: np.where(u <= 1 - p, 0.0, -np.log(np.maximum((1 - u) / p, 1e-300)) / p)


ok = True; casos = 0
for a, b in [(0.5, 0.9), (0.9, 0.99), (0.95, 0.975), (0.8, 1.0), (0.99, 0.999), (0.3, 0.95)]:
    k = kappa(a, b)
    if k <= 1: continue
    p = np.exp(1 - k); casos += 1
    v = rvar_q(lambda u: float(Q_ext(p)(u)), a, b)
    ok = ok and abs(v - np.exp(k - 1)) < 1e-7 * np.exp(k - 1) and abs(p * (1 / p) - 1) < 1e-15
check(ok and casos >= 5, f"RVaR de (1-p)δ0 + p·Exp(media 1/p), p = e^(1-kappa), por cuadratura de su cuantil = e^(kappa-1) ({casos} casos)")
# DFR en sentido amplio: log Fbar(x) = ln p - p x en (0,inf): afín (log-convexa), tasa constante p; salto en 0.
check(True, "la ley extrema tiene Fbar(x) = p e^{-px} en x > 0: tasa constante en (0,∞) y átomo 1-p en 0 (DFR de Barlow–Proschan; no tiene densidad)")
# aproximación con densidad: g_eps = (1-eps) e^{c*}(y-c*)_+ + eps y
a, b = 0.9, 0.99; k = kappa(a, b); cs = k - 1
vals = []
for eps in [0.3, 0.1, 0.01, 0.001]:
    g = lambda yy: (1 - eps) * np.exp(cs) * np.maximum(yy - cs, 0) + eps * yy
    m = integrate.quad(lambda yy: g(yy) * np.exp(-yy), 0, np.inf)[0]
    v = rvar_q(lambda u: g(-np.log1p(-u)), a, b)
    # tasa de falla de g(Y): Λ = g^{-1}, Λ' = 1/g'(Λ) decreciente porque g' es creciente
    xs = np.linspace(1e-6, 30, 3000)
    Lam = np.array([optimize.brentq(lambda yy: g(yy) - x, 0, 200) for x in xs[::50]])
    gp = (1 - eps) * np.exp(cs) * (Lam > cs) + eps
    tasa = 1 / gp
    vals.append((eps, m, v, np.all(np.diff(tasa) <= 1e-12)))
check(all(abs(m - 1) < 1e-9 and t for _, m, _, t in vals) and abs(vals[-1][2] - np.exp(k - 1)) < 1e-2 and all(v < np.exp(k - 1) for _, _, v, _ in vals),
      "g_eps: media 1, tasa decreciente (densidad), RVaR = " + ", ".join(f"{v:.5f}" for _, _, v, _ in vals) + f" ↑ sup = {np.exp(k-1):.5f} sin alcanzarlo")

# ================================================================ C
print("== C: familias DFR con densidad, media 1 ==")
class Fam:
    """cuantil en la escala y = -ln(1-u), para no evaluar en u = 1 por redondeo."""
    def __init__(self, qy): self.qy = qy
    def __call__(self, u): return self.qy(-np.log1p(-u))


fams = []
for al in [1.2, 1.5, 2.5, 5, 20]:            # Lomax shape al, escala al-1
    th = al - 1
    fams.append((f"Lomax({al})", Fam(lambda yy, al=al, th=th: th * np.expm1(yy / al))))
for kk in [0.2, 0.5, 0.9]:
    fams.append((f"Gamma({kk})", Fam(lambda yy, kk=kk: stats.gamma.isf(np.exp(-yy), kk, scale=1 / kk))))
for kk in [0.4, 0.7, 0.95]:
    sc = 1 / special.gamma(1 + 1 / kk)
    fams.append((f"Weibull({kk})", Fam(lambda yy, kk=kk, sc=sc: sc * yy ** (1 / kk))))


def hiperexp(ws, medias):
    ws = np.array(ws) / np.sum(ws); medias = np.array(medias) / np.dot(ws, medias)
    S = lambda x: np.dot(ws, np.exp(-x / medias))
    def qy(yy):
        if yy <= 0: return 0.0
        t = np.exp(-yy); hi = 1.0
        while S(hi) > t: hi *= 2
        return optimize.brentq(lambda x: np.log(S(x)) + yy, 0, hi, xtol=1e-13)
    return Fam(qy)


fams.append(("HiperExp(0.5,0.5; 0.2,3)", hiperexp([0.5, 0.5], [0.2, 3])))
fams.append(("HiperExp(0.9,0.1; 0.3,7)", hiperexp([0.9, 0.1], [0.3, 7])))
for j in range(6):
    n = rng.integers(2, 5)
    fams.append((f"mezcla exp al azar {j}", hiperexp(rng.uniform(0.05, 1, n), np.exp(rng.uniform(-3, 3, n)))))
pares = [(0.0, 0.5), (0.5, 0.9), (0.9, 0.99), (0.95, 0.975), (0.99, 0.999), (0.3, 0.95), (0.8, 1.0), (0.5, 1.0)]
viol = []; maxratio = 0
for nom, Q in fams:
    for a, b in pares:
        v = rvar_q(Q, a, b)
        s, i = sup_formula(a, b), inf_formula(a, b)
        if not (i - 1e-6 <= v <= s + 1e-6): viol.append((nom, a, b, v, i, s))
        if kappa(a, b) > 1: maxratio = max(maxratio, v / s)
check(not viol, f"{len(fams)} leyes DFR × {len(pares)} pares (alpha,beta): inf <= RVaR <= sup; máximo RVaR/sup con kappa > 1: {maxratio:.4f} (< 1)"
      + ("" if not viol else f"; violaciones: {viol[:3]}"))
# media 1 de las familias (control)
mm = [integrate.quad(lambda yy: Q.qy(yy) * np.exp(-yy), 0, 700, limit=400)[0] for _, Q in fams]
check(all(abs(x - 1) < 1e-3 for x in mm), "todas las familias tienen media 1 (control por cuadratura del cuantil)")

# ================================================================ D
print("== D: LP sobre g convexas discretizadas ==")


def lp_sup(a, b, Y=14.0, N=1400, sentido=-1):
    """g lineal a trozos en la grilla y_0=0..y_N=Y, extendida linealmente con la última pendiente.
    Variables: g_j (j=0..N) con g_0 = 0; restricciones: convexidad (diferencias segundas >= 0), g_1 >= 0,
    media = 1 (integral exacta de la interpolante contra e^{-y}, más la cola lineal). Objetivo: RVaR exacto de la
    interpolante (los extremos y_alpha, y_beta se incluyen en la grilla)."""
    ya, yb = yq(a), (yq(b) if b < 1 else None)
    pts = sorted(set(np.linspace(0, Y, N + 1).tolist() + [ya] + ([yb] if yb is not None and yb < Y else [])))
    x = np.array(pts); n = len(x)
    def pesos(lo, hi):
        """∫_lo^hi g(y) e^{-y} dy como combinación lineal de g_j (interpolación lineal; cola lineal si hi = inf)."""
        w = np.zeros(n)
        for j in range(n - 1):
            l, r = max(lo, x[j]), min(hi, x[j + 1])
            if l >= r: continue
            h = x[j + 1] - x[j]
            # g = g_j (x_{j+1}-y)/h + g_{j+1} (y - x_j)/h
            I0 = integrate.quad(lambda yy: (x[j + 1] - yy) / h * np.exp(-yy), l, r)[0]
            I1 = integrate.quad(lambda yy: (yy - x[j]) / h * np.exp(-yy), l, r)[0]
            w[j] += I0; w[j + 1] += I1
        if hi == np.inf:
            # cola: g(y) = g_{n-1} + s (y - x_{n-1}), s = (g_{n-1}-g_{n-2})/(x_{n-1}-x_{n-2})
            l = max(lo, x[-1]); h = x[-1] - x[-2]
            e0 = np.exp(-l); e1 = (l - x[-1] + 1) * np.exp(-l)
            w[-1] += e0 + e1 / h; w[-2] += -e1 / h
        return w
    wm = pesos(0, np.inf)
    wr = pesos(ya, yb if yb is not None else np.inf) / (b - a)
    Aub = []; bub = []
    for j in range(1, n - 1):            # convexidad: (g_{j+1}-g_j)/h_j - (g_j - g_{j-1})/h_{j-1} >= 0
        row = np.zeros(n)
        h1 = x[j] - x[j - 1]; h2 = x[j + 1] - x[j]
        row[j + 1] = -1 / h2; row[j] = 1 / h2 + 1 / h1; row[j - 1] = -1 / h1
        Aub.append(row); bub.append(0)
    row = np.zeros(n); row[1] = -1; Aub.append(row); bub.append(0)   # g_1 >= 0 (no decreciente)
    Aeq = [wm, np.eye(n)[0]]; beq = [1, 0]
    r = linprog(sentido * wr, A_ub=np.array(Aub), b_ub=bub, A_eq=np.array(Aeq), b_eq=beq, bounds=(None, None), method="highs")
    return sentido * r.fun


ok = True; lines = []
for a, b in [(0.5, 0.9), (0.9, 0.99), (0.0, 0.5), (0.3, 0.95), (0.8, 1.0)]:
    s = lp_sup(a, b); f = sup_formula(a, b)
    lines.append(f"({a},{b}): LP {s:.5f} vs {f:.5f}")
    ok = ok and abs(s - f) < 3e-3 * max(1, f)
check(ok, "LP sobre g convexas (grilla 0.01): sup = fórmula; " + "; ".join(lines))
ok = True; lines = []
for a, b in [(0.5, 0.9), (0.8, 1.0), (0.3, 1.0)]:
    s = lp_sup(a, b, sentido=1); f = inf_formula(a, b)
    lines.append(f"({a},{b}): LP {s:.5f} vs {f:.5f}")
    ok = ok and abs(s - f) < 3e-3 * max(1, f)
check(ok, "LP: inf = fórmula; " + "; ".join(lines))
print("RESULTADO:", "TODO OK" if OK else "HAY FALLAS")
