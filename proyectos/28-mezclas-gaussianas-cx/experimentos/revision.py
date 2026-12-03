"""revision — Revisión independiente de PRUEBA.md (proyecto 28). Código propio; no importa exp01-04.

Sigma = I_2, u_i a 0, 60 y 120 grados, p_i = 1/3, Y = lam u_I g.
S1  Prop. 1(a): min_theta sum_i |cos(theta - alpha_i)| = sqrt(3)  =>  (1.7) <=> lam >= sqrt(3).
S2  Prop. 1(b): certificado de Farkas simbólico (sympy, lam libre); R = G para lam >= 2; y un óptimo numérico
    independiente: max sobre correlaciones R de lambda_min((lam^2/9) U R U^T), que debe dar lam^2/4.
S3  Robustez: certificado estricto con bloques completos (6x6) que sigue valiendo si se suma delta*I a todas las
    covarianzas (versión no degenerada del ejemplo).
S4  Teorema 2, en forma exacta/cuadratura: descomposición en el hexágono, E[Y|X] = X para cada theta,
    P(I=i, S=s) = 1/6 por integración en theta, y ley de g | I por la densidad de R|cos V| (sin Monte Carlo).
S5  Monte Carlo del acoplamiento (semilla propia).
S6  Prueba directa de X <=cx Y con funciones convexas de prueba a lam = 1.9 (cuadratura) y búsqueda adversarial
    sobre máximos de afines; control: a lam = 1.6 < sqrt(3) las mismas pruebas sí encuentran violaciones.
"""
import sys
import numpy as np
import sympy as sp
from scipy import integrate, optimize, stats

OK = []
def chk(nombre, cond, extra=""):
    OK.append(bool(cond))
    print(("  [OK] " if cond else "  [FALLA] ") + nombre + (("  " + extra) if extra else ""))
    sys.stdout.flush()

ang = np.array([0, np.pi / 3, 2 * np.pi / 3])
U = np.stack([np.cos(ang), np.sin(ang)])          # 2 x 3, columnas u_i

# ---------------------------------------------------------------- S1
print("S1. Prop. 1(a)")
th = np.linspace(0, np.pi, 600001)
h = np.abs(np.cos(th[:, None] - ang[None, :])).sum(1)
chk("min sum |cos(theta-alpha_i)| = sqrt(3) en theta = pi/6 mod pi/3",
    abs(h.min() - np.sqrt(3)) < 1e-9 and abs((th[h.argmin()] - np.pi / 6 + 1e-12) % (np.pi / 3)) < 1e-5,
    "(min %.12f)" % h.min())
t = sp.symbols("t")
val = sum(sp.Abs(sp.cos(sp.pi / 6 - a_)) for a_ in [0, sp.pi / 3, 2 * sp.pi / 3])
chk("valor exacto en pi/6: sqrt(3)", sp.simplify(val - sp.sqrt(3)) == 0)

# ---------------------------------------------------------------- S2
print("S2. Prop. 1(b)")
lam = sp.symbols("lam", positive=True)
Us = sp.Matrix([[1, sp.Rational(1, 2), -sp.Rational(1, 2)], [0, sp.sqrt(3) / 2, sp.sqrt(3) / 2]])
G = sp.simplify(Us.T * Us)
chk("U U^T = (3/2) I", sp.simplify(Us * Us.T - sp.Rational(3, 2) * sp.eye(2)) == sp.zeros(2))
chk("G^2 = (3/2) G, autovalores {0, 3/2, 3/2}", sp.simplify(G * G - sp.Rational(3, 2) * G) == sp.zeros(3)
    and sorted(G.eigenvals().items()) == [(0, 1), (sp.Rational(3, 2), 2)])
Mcert = sp.diag(*([lam ** 2 / 6] * 3)) - lam ** 2 / 9 * G
ev = Mcert.eigenvals()
chk("diag(y) - (lam^2/9) G tiene autovalores {lam^2/6, 0, 0} (PSD)",
    set(sp.simplify(k) for k in ev) == {lam ** 2 / 6, 0})
chk("sum y = lam^2/2 < 2 = tr(I) iff lam < 2", sp.simplify(3 * lam ** 2 / 6 - lam ** 2 / 2) == 0)
chk("lam >= 2: R = G es correlación (diag 1, PSD) y (lam^2/9) U G U^T = (lam^2/4) I",
    all(sp.simplify(G[i, i] - 1) == 0 for i in range(3))
    and sp.simplify(lam ** 2 / 9 * Us * G * Us.T - lam ** 2 / 4 * sp.eye(2)) == sp.zeros(2))
# óptimo numérico independiente sobre el elíptopo 3x3: R = B B^T con filas unitarias
def lmin_opt(l):
    def obj(z):
        B = z.reshape(3, 3); B = B / np.linalg.norm(B, axis=1, keepdims=True)
        R = B @ B.T
        return -np.linalg.eigvalsh(l ** 2 / 9 * U @ R @ U.T)[0]
    best = np.inf
    rng = np.random.default_rng(0)
    for _ in range(15):
        r = optimize.minimize(obj, rng.standard_normal(9), method="Nelder-Mead",
                              options=dict(xatol=1e-12, fatol=1e-14, maxiter=40000))
        best = min(best, r.fun)
    return -best
res = [(l, lmin_opt(l)) for l in [1.5, 1.9, 2.0, 2.3]]
print("  max_R lambda_min((lam^2/9) U R U^T):", ["lam=%.2f: %.8f (lam^2/4 = %.8f)" % (l, v, l * l / 4) for l, v in res])
chk("el óptimo sobre correlaciones es lam^2/4 (=> (1.5) <=> lam >= 2)", all(abs(v - l * l / 4) < 1e-6 for l, v in res))
# también la traza: tr((lam^2/9) U R U^T) <= lam^2/2 para toda R
rng = np.random.default_rng(1); mx = 0
for _ in range(20000):
    B = rng.standard_normal((3, 3)); B /= np.linalg.norm(B, axis=1, keepdims=True); R = B @ B.T
    mx = max(mx, np.trace(U @ R @ U.T) / 9)
chk("tr((1/9) U R U^T) <= 1/2 en 20000 correlaciones al azar", mx <= 0.5 + 1e-12, "(máx %.6f)" % mx)
# coordenadas racionales del texto, lam = 19/10
l0 = sp.Rational(19, 10)
Mm = sp.diag(1, 1 / sp.sqrt(3))
W = sp.simplify(l0 / 3 * Mm * Us)                  # columnas (lam/3) M u_i
Lp = sp.diag(1, 3); Sp = Mm * Mm.T
C = sp.simplify(sp.diag(*([l0 ** 2 / 6] * 3)) - W.T * Lp * W)
chk("versión racional: W racional, autovalores {361/600, 0, 0}, brecha 39/200",
    all(x.is_rational for x in W) and set(C.eigenvals()) == {sp.Rational(361, 600), 0}
    and sp.simplify((Lp * Sp).trace() - 3 * l0 ** 2 / 6) == sp.Rational(39, 200))

# ---------------------------------------------------------------- S3
print("S3. Certificado estricto y versión no degenerada (Sigma_i + delta I)")
def cert_estricto(l, eta, Mperp, delta):
    # dual de (1.5): Lam = I, Y_i = (y/l^2) u_i u_i^T + Mperp v_i v_i^T, y = l^2/6 + eta
    y = l * l / 6 + eta
    P = np.hstack([np.eye(2) / 3] * 3)                 # 2 x 6
    Bd = np.zeros((6, 6))
    for i in range(3):
        u = U[:, i]; v = np.array([-u[1], u[0]])
        Bd[2 * i:2 * i + 2, 2 * i:2 * i + 2] = (y / l ** 2) * np.outer(u, u) + Mperp * np.outer(v, v)
    lmin = np.linalg.eigvalsh(Bd - P.T @ P)[0]
    lado_y = sum(np.trace(Bd[2 * i:2 * i + 2, 2 * i:2 * i + 2] @ (l * l * np.outer(U[:, i], U[:, i]) + delta * np.eye(2)))
                 for i in range(3))
    lado_L = np.trace(np.eye(2) @ ((1 + delta) * np.eye(2)))
    return lmin, lado_L - lado_y
l = 1.9; eta = (2 - l * l / 2) / 6
for Mperp in [1, 10, 100]:
    lm, gap = cert_estricto(l, eta, Mperp, 0.0)
    print("  Mperp=%g: lambda_min(blockdiag(Y) - P^T P) = %.3e, brecha (delta=0) = %.4f" % (Mperp, lm, gap))
Mok = min(M_ for M_ in [1, 2, 5, 10, 100] if cert_estricto(l, eta, M_, 0.0)[0] > 1e-9)
lm, gap = cert_estricto(l, eta, Mok, 0.0)
y_ = l * l / 6 + eta
dmax = gap / (3 * (y_ / l ** 2 + Mok) - 2)
ds = [d for d in np.linspace(0, 0.99 * dmax, 50) if cert_estricto(l, eta, Mok, d)[1] > 0]
chk("certificado estricto (eta = %.4f, Mperp = %g) es PSD con margen" % (eta, Mok), lm > 1e-9, "(lambda_min %.3e, brecha %.4f)" % (lm, gap))
chk("sigue certificando la infactibilidad de (1.5) con Sigma = (1+delta) I y Sigma_i = lam^2 u_i u_i^T + delta I, 0 <= delta < %.4f" % dmax,
    len(ds) == 50)

# ---------------------------------------------------------------- S4
print("S4. Teorema 2 sin Monte Carlo")
a = 2 / np.pi
def reparto(theta, l):
    """devuelve dict (i, s) -> P(I=i, S=s | Theta=theta)."""
    k = int(np.floor(theta / (np.pi / 3))) % 6
    phi = theta - k * np.pi / 3
    al = 2 * np.sin(np.pi / 3 - phi) / (np.sqrt(3) * a * l)
    be = 2 * np.sin(phi) / (np.sqrt(3) * a * l)
    out = {}
    def add(key, p): out[key] = out.get(key, 0) + p
    add((k % 3, 1 if k < 3 else -1), al)
    k1 = (k + 1) % 6
    add((k1 % 3, 1 if k1 < 3 else -1), be)
    i3 = 3 - (k % 3) - (k1 % 3)
    add((i3, 1), (1 - al - be) / 2); add((i3, -1), (1 - al - be) / 2)
    return out, al, be
for l in [np.pi / np.sqrt(3), 1.9, 2.5]:
    errE = 0; minp = 1; errdec = 0
    for theta in np.linspace(0, 2 * np.pi, 20001)[:-1]:
        rp, al, be = reparto(theta, l)
        minp = min(minp, min(rp.values()), al, be)
        m = sum(p * s * U[:, i] for (i, s), p in rp.items()) * a * l
        errE = max(errE, np.abs(m - np.array([np.cos(theta), np.sin(theta)])).max())
        k = int(np.floor(theta / (np.pi / 3))) % 6
        wk = np.array([np.cos(k * np.pi / 3), np.sin(k * np.pi / 3)]); wk1 = np.array([np.cos((k + 1) * np.pi / 3), np.sin((k + 1) * np.pi / 3)])
        errdec = max(errdec, np.abs(al * wk + be * wk1 - np.array([np.cos(theta), np.sin(theta)]) / (a * l)).max())
    chk("lam=%.4f: alpha w_k + beta w_{k+1} = e(theta)/(a lam), probabilidades >= 0, E[Y|X] = X para todo theta" % l,
        errdec < 1e-12 and errE < 1e-12 and minp >= -1e-12, "(min prob %.4f)" % minp)
# con lam < pi/sqrt(3) la regla deja de ser una probabilidad
rp_, al_, be_ = reparto(np.pi / 6, 1.8)
chk("lam = 1.8 < pi/sqrt(3): alpha + beta > 1 en theta = pi/6 (la cota es justa)", al_ + be_ > 1, "(%.5f)" % (al_ + be_))
# P(I=i, S=s) por integración en theta
for l in [np.pi / np.sqrt(3), 1.9]:
    tot = {}
    for (i, s) in [(i, s) for i in range(3) for s in (1, -1)]:
        f = lambda th_: reparto(th_, l)[0].get((i, s), 0.0)
        brk = [j * np.pi / 3 for j in range(7)]
        v_ = sum(integrate.quad(f, brk[j], brk[j + 1], epsabs=1e-13, epsrel=1e-13)[0] for j in range(6)) / (2 * np.pi)
        tot[(i, s)] = v_
    chk("lam=%.4f: P(I=i, S=s) = 1/6 para los 6 pares (integración exacta en theta)" % l,
        all(abs(v_ - 1 / 6) < 1e-11 for v_ in tot.values()), "(desvío máx %.1e)" % max(abs(v_ - 1 / 6) for v_ in tot.values()))
# densidad de R|cos V|: f(t) = int_0^inf f_R(r) f_{|cos V|}(t/r) / r dr, con f_{|cos V|}(c) = 2/(pi sqrt(1-c^2)) en (0,1)
def dens_abs(tt):
    fR = lambda r: r * np.exp(-r * r / 2)
    # sustitución r = t/cos w, dr = t sin w/cos^2 w dw, sqrt(1-c^2) = sin w:
    g_ = lambda w: (2 * tt / np.pi) * np.exp(-(tt / np.cos(w)) ** 2 / 2) / np.cos(w) ** 2
    return integrate.quad(g_, 0, np.pi / 2, epsabs=1e-14, epsrel=1e-13, limit=200)[0]
errd = max(abs(dens_abs(tt) - 2 * stats.norm.pdf(tt)) for tt in np.linspace(0.01, 6, 120))
chk("R|cos V| tiene densidad 2 phi(t) en t > 0 (semi-normal); con signo simétrico independiente da N(0,1)", errd < 1e-10,
    "(error máx %.1e)" % errd)
chk("E|cos V| = 2/pi", abs(integrate.quad(lambda v: abs(np.cos(v)), 0, 2 * np.pi, points=[np.pi / 2, 3 * np.pi / 2])[0] / (2 * np.pi) - 2 / np.pi) < 1e-13)

# ---------------------------------------------------------------- S5
print("S5. Monte Carlo del acoplamiento (lam = 1.9)")
rng = np.random.default_rng(20261203); n = 1_000_000; l = 1.9
Xs = rng.standard_normal((n, 2)); R = np.hypot(*Xs.T); TH = np.mod(np.arctan2(Xs[:, 1], Xs[:, 0]), 2 * np.pi)
k = np.floor(TH / (np.pi / 3)).astype(int) % 6; phi = TH - k * np.pi / 3
al = 2 * np.sin(np.pi / 3 - phi) / (np.sqrt(3) * a * l); be = 2 * np.sin(phi) / (np.sqrt(3) * a * l)
k1 = (k + 1) % 6; i3 = 3 - k % 3 - k1 % 3
v = rng.random(n); I = np.where(v < al, k % 3, np.where(v < al + be, k1 % 3, i3))
S = np.where(v < al, np.where(k < 3, 1, -1), np.where(v < al + be, np.where(k1 < 3, 1, -1), rng.choice([-1, 1], n)))
g = S * R * np.abs(np.cos(rng.uniform(0, 2 * np.pi, n)))
Ys = l * U.T[I] * g[:, None]
pI = np.bincount(I, minlength=3) / n
chk("P(I=i) ~ 1/3", np.abs(pI - 1 / 3).max() < 4 * np.sqrt(1 / 3 * 2 / 3 / n), str(np.round(pI, 4)))
pks = [stats.kstest(g[I == i], "norm").pvalue for i in range(3)]
chk("g | I=i ~ N(0,1) (KS, todas las muestras)", min(pks) > 0.001, str(np.round(pks, 3)))
# E[Y - X | X] por celdas en coordenadas polares (12 sectores x 5 anillos)
Dm = Ys - Xs; cs = (TH / (np.pi / 6)).astype(int); rs = np.minimum((R / 0.7).astype(int), 4); zmax = 0
for c_ in range(12):
    for r_ in range(5):
        m = (cs == c_) & (rs == r_)
        z = np.abs(Dm[m].mean(0)) / (Dm[m].std(0) / np.sqrt(m.sum()))
        zmax = max(zmax, z.max())
chk("E[Y - X | celda] = 0 (60 celdas, máx |z|)", zmax < 4.5, "(%.2f)" % zmax)
chk("Cov(Y) ~ (lam^2/2) I", np.abs(np.cov(Ys.T) - l * l / 2 * np.eye(2)).max() < 0.02, str(np.round(np.cov(Ys.T), 3)))

# ---------------------------------------------------------------- S6
print("S6. Funciones convexas de prueba (cuadratura)")
# X: polar, r con Gauss-Legendre en [0, 9] (600 nodos), theta con 1440 nodos (trapecio periódico, desplazado)
xr, wr = np.polynomial.legendre.leggauss(600); r_ = (xr + 1) * 4.5; wr = wr * 4.5 * r_ * np.exp(-r_ ** 2 / 2)
tt_ = (np.arange(1440) + 0.5) * 2 * np.pi / 1440
PX = np.stack([np.outer(r_, np.cos(tt_)).ravel(), np.outer(r_, np.sin(tt_)).ravel()], 1)
WX = np.outer(wr, np.full(1440, 1 / 1440)).ravel()
xg, wg = np.polynomial.legendre.leggauss(3000); tg = xg * 10; wg = wg * 10 * stats.norm.pdf(tg)
def EX(phi, Q=None):
    P_, W_ = (PX, WX) if Q is None else Q[0]
    return np.dot(W_, phi(P_))
def EY(phi, l, Q=None):
    t_, w_ = (tg, wg) if Q is None else Q[1]
    return sum(np.dot(w_, phi(l * np.outer(t_, U[:, i]))) for i in range(3)) / 3
def cuadratura(nr, nt, ny):
    xr, wr = np.polynomial.legendre.leggauss(nr); r_ = (xr + 1) * 4.5; wr = wr * 4.5 * r_ * np.exp(-r_ ** 2 / 2)
    tt_ = (np.arange(nt) + 0.5) * 2 * np.pi / nt
    P_ = np.stack([np.outer(r_, np.cos(tt_)).ravel(), np.outer(r_, np.sin(tt_)).ravel()], 1)
    W_ = np.outer(wr, np.full(nt, 1 / nt)).ravel()
    xg, wg_ = np.polynomial.legendre.leggauss(ny); t_ = xg * 10; wg_ = wg_ * 10 * stats.norm.pdf(t_)
    return (P_, W_), (t_, wg_)
QG = cuadratura(100, 360, 600)
def maxaf(A, b): return lambda P: (P @ A.T + b).max(1)
pruebas = {
    "norma euclídea": lambda P: np.hypot(P[:, 0], P[:, 1]),
    "(|x| - 1)_+": lambda P: np.maximum(np.hypot(P[:, 0], P[:, 1]) - 1, 0),
    "(|x| - 2)_+": lambda P: np.maximum(np.hypot(P[:, 0], P[:, 1]) - 2, 0),
    "|x|^2": lambda P: (P ** 2).sum(1),
    "|x|^3": lambda P: np.hypot(P[:, 0], P[:, 1]) ** 3,
    "gauge hexágono (vértices u_i)": lambda P: np.abs(P @ np.stack([np.cos(ang + np.pi / 6), np.sin(ang + np.pi / 6)]) / (np.sqrt(3) / 2)).max(1),
    "gauge hexágono girado": lambda P: np.abs(P @ U / (np.sqrt(3) / 2)).max(1),
    "max |x_1|, |x_2|": lambda P: np.abs(P).max(1),
    "(|x . e(pi/6)| - 1)_+": lambda P: np.maximum(np.abs(P @ np.array([np.cos(np.pi / 6), np.sin(np.pi / 6)])) - 1, 0),
}
# sanidad de la cuadratura: E|X| = sqrt(pi/2), E|Y| = lam sqrt(2/pi)
eX = abs(EX(pruebas["norma euclídea"]) - np.sqrt(np.pi / 2)); eY = abs(EY(pruebas["norma euclídea"], 1.9) - 1.9 * np.sqrt(2 / np.pi))
eYc = abs(EY(pruebas["norma euclídea"], 1.9, QG) - 1.9 * np.sqrt(2 / np.pi))
chk("cuadratura: E|X| = sqrt(pi/2) y E|Y| = lam sqrt(2/pi) (error por el pliegue en 0 de orden h^2)",
    eX < 1e-4 and eY < 1e-4, "(errores fina %.1e, %.1e; gruesa en Y %.1e)" % (eX, eY, eYc))
gaps19 = {k_: EY(f, 1.9) - EX(f) for k_, f in pruebas.items()}
for k_, v_ in gaps19.items(): print("   lam=1.9  %-32s E phi(Y) - E phi(X) = %+.6f" % (k_, v_))
chk("lam = 1.9: todas las funciones de prueba fijas dan E phi(Y) >= E phi(X)", min(gaps19.values()) > -1e-7)
# adversarial: max de K afines, minimizar (E phi(Y) - E phi(X)) / E phi(X)-normalización por pendiente
def gap_norm(z, l, K, Q=QG):
    A = z[:2 * K].reshape(K, 2); b = z[2 * K:]
    s = np.abs(A).max()
    if s == 0: return 0.0
    f = maxaf(A / s, b / s)
    return EY(f, l, Q) - EX(f, Q)
def adversarial(l, K=6, reps=6, seed=0):
    rng = np.random.default_rng(seed); best = (np.inf, None)
    for _ in range(reps):
        z0 = np.concatenate([rng.standard_normal(2 * K), rng.standard_normal(K) * 1.5])
        r = optimize.minimize(gap_norm, z0, args=(l, K), method="Nelder-Mead", options=dict(maxiter=2500, xatol=1e-6, fatol=1e-9))
        if r.fun < best[0]: best = (r.fun, r.x)
    return gap_norm(best[1], l, K, Q=None)     # reevaluado con la cuadratura fina
b19 = adversarial(1.9); b16 = adversarial(1.6); b175 = adversarial(1.75)
print("   (informativo) lam = 1.75, entre sqrt(3) y pi/sqrt(3): mínimo adversarial %+.6f" % b175)
print("   mínimo adversarial (max de 6 afines, pendiente máx 1): lam=1.9 -> %+.6f ; lam=1.6 -> %+.6f" % (b19, b16))
chk("lam = 1.9: la búsqueda adversarial no encuentra violación por encima del error de cuadratura (mín >= -1e-4; el ínfimo verdadero es 0, por las afines)", b19 > -1e-4)
chk("control lam = 1.6 < sqrt(3): la misma búsqueda sí encuentra violación", b16 < -1e-3)

print()
print("RESULTADO:", "TODO OK" if all(OK) else "HAY FALLAS", "(%d chequeos)" % len(OK))
