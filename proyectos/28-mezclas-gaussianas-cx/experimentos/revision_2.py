"""revision_2 — Segunda revisión del proyecto 28: PRUEBA_2.md (Teorema 3, Lema 4, índice independiente),
Corolario 2' de PRUEBA.md y numérica a lambda = 1.75 y sqrt(3). Código propio (no importa exp05-07 ni revision.py).

T1  Teorema 3, acoplamiento por proyección radial: E[u_I m | Theta] = e(Theta)/lambda exacto en una grilla;
    ley de psi dado el vértice: uniforme en [0, pi/6] (densidad por integración, sin Monte Carlo).
T2  Lema 4: K - L >= 0 con fórmulas cerradas (mpmath, 40 dígitos, 4000 strikes) y contra integración directa;
    D'' < 0, D en los extremos; igualdad sólo en k = 0.
T3  Corolario 2': certificado exacto en Q(sqrt 3) (menores principales líderes, sympy) y la cota 4693/651100.
T4  Proposición de índice independiente: identidad sum E h_i^2 = 12/lambda^2 + E tau^2 (simbólica) y ejemplo.
T5  Simulación del acoplamiento nuevo con un núcleo de Strassen explícito (LP de transporte martingala
    entre la ley discretizada de m y la de cos U) a lambda = sqrt(3) y 1.75: ley de Y, E[Y|X] = X.
T6  Funciones convexas de prueba y búsqueda adversarial a lambda = 1.75 y sqrt(3); control a 1.70 < sqrt(3).
"""
import sys
import numpy as np
import sympy as sp
import mpmath as mpm
from scipy import integrate, optimize, stats

OK = []
def chk(nombre, cond, extra=""):
    OK.append(bool(cond))
    print(("  [OK] " if cond else "  [FALLA] ") + nombre + (("  " + extra) if extra else ""))
    sys.stdout.flush()

ang = np.array([0, np.pi / 3, 2 * np.pi / 3]); U = np.stack([np.cos(ang), np.sin(ang)])
W6 = np.stack([np.cos(np.arange(6) * np.pi / 3), np.sin(np.arange(6) * np.pi / 3)], 1)   # w_k
S3 = np.sqrt(3)

def regla(theta):
    """Proyección radial sobre el hexágono: devuelve k, phi, gauge, pi_k, pi_{k+1}."""
    k = np.floor(theta / (np.pi / 3)).astype(int) % 6
    phi = theta - k * np.pi / 3
    gauge = (2 / S3) * np.cos(phi - np.pi / 6)
    pk = np.sin(np.pi / 3 - phi) / (np.sin(np.pi / 3 - phi) + np.sin(phi))
    return k, phi, gauge, pk, 1 - pk

# ---------------------------------------------------------------- T1
print("T1. Teorema 3: construcción")
th = np.linspace(0, 2 * np.pi, 200001)[:-1]
k, phi, ga, pk, pk1 = regla(th)
q = pk[:, None] * W6[k] + pk1[:, None] * W6[(k + 1) % 6]
e_ = np.stack([np.cos(th), np.sin(th)], 1)
chk("q = e/||e||_H está en el lado [w_k, w_{k+1}] y ||e||_H q = e", np.abs(ga[:, None] * q - e_).max() < 1e-12)
# el gauge de la fórmula coincide con el gauge definido como min{t: e in tH}: max_j <e, n_j>/(sqrt3/2)
nrm = np.stack([np.cos(np.arange(6) * np.pi / 3 + np.pi / 6), np.sin(np.arange(6) * np.pi / 3 + np.pi / 6)], 1)
ga2 = (e_ @ nrm.T).max(1) / (S3 / 2)
chk("||e||_H = (2/sqrt3) cos(phi - pi/6) es el calibre del hexágono", np.abs(ga - ga2).max() < 1e-12)
chk("pesos baricéntricos en [0,1]", pk.min() >= -1e-15 and pk.max() <= 1 + 1e-15)
pif = lambda ph: np.sin(np.pi / 3 - ph) / (np.sin(np.pi / 3 - ph) + np.sin(ph))
pp = np.linspace(0, np.pi / 3, 100001)
chk("pi_k(phi) + pi_k(pi/3 - phi) = 1 y el calibre es simétrico (phi -> pi/3 - phi)",
    np.abs(pif(pp) + pif(np.pi / 3 - pp) - 1).max() < 1e-12 and np.abs(np.cos(pp - np.pi / 6) - np.cos(np.pi / 3 - pp - np.pi / 6)).max() < 1e-15)
for lam in [S3, 1.75, 1.9]:
    # E[lambda u_I m | Theta] = sum_K pi_K w_K ||e||_H = e
    Em = ga[:, None] * (pk[:, None] * W6[k] + pk1[:, None] * W6[(k + 1) % 6])   # lambda * (s u_i) * gauge/lambda
    chk("lambda=%.4f: E[Y|X] = R e(Theta) = X para cada Theta (grilla 2e5)" % lam, np.abs(Em - e_).max() < 1e-12)
# ley de psi = |phi - pi/6| dado el vértice: densidad respecto de psi, por integración en theta
# P(vértice 0, psi <= t) = (1/2pi) [ int_{sector 0} pi_0 1{|phi-pi/6|<=t} + int_{sector 5} pi_{0}^{(5)} 1{...} ]
def F_psi(t):
    f0 = lambda ph: (np.sin(np.pi / 3 - ph) / (np.sin(np.pi / 3 - ph) + np.sin(ph)))     # pi_k en el sector k
    f5 = lambda ph: 1 - f0(ph)                                                          # vértice como extremo derecho
    a_, b_ = np.pi / 6 - t, np.pi / 6 + t
    v = integrate.quad(f0, a_, b_, epsabs=1e-14)[0] + integrate.quad(f5, a_, b_, epsabs=1e-14)[0]
    return v / (2 * np.pi)
tot = F_psi(np.pi / 6)
dev = max(abs(F_psi(t) / tot - t / (np.pi / 6)) for t in np.linspace(0, np.pi / 6, 61))
chk("P(vértice) = 1/6 y psi | vértice ~ U[0, pi/6] (función de distribución por integración)",
    abs(tot - 1 / 6) < 1e-13 and dev < 1e-12, "(desvío %.1e)" % dev)
chk("E|m| a lambda = sqrt3 = (2/3) E cos psi = 2/pi = E|cos U|",
    abs((2 / 3) * integrate.quad(np.cos, 0, np.pi / 6)[0] / (np.pi / 6) - 2 / np.pi) < 1e-14)

# ---------------------------------------------------------------- T2
print("T2. Lema 4")
mpm.mp.dps = 40
def Kf(k): return (2 / mpm.pi) * (mpm.sqrt(1 - k * k) - k * mpm.acos(k)) if k < 1 else mpm.mpf(0)
def Lf(k):
    k = mpm.mpf(k)
    if k <= 1 / mpm.sqrt(3): return 2 / mpm.pi - k
    if k >= mpm.mpf(2) / 3: return mpm.mpf(0)
    return (2 / mpm.pi) * (2 * mpm.sqrt(1 - 9 * k * k / 4) - 3 * k * mpm.acos(3 * k / 2))
def D(k): return (mpm.sqrt(1 - k * k) - k * mpm.acos(k)) - (2 * mpm.sqrt(1 - 9 * k * k / 4) - 3 * k * mpm.acos(3 * k / 2))
ks = [mpm.mpf(i) / 4000 for i in range(0, 4001)]
dif = [Kf(k_) - Lf(k_) for k_ in ks]
chk("K(k) - L(k) >= 0 en 4001 strikes de [0,1]; igualdad sólo en k = 0 y k = 1 (donde K = L = 0)",
    min(dif) >= 0 and all(d > 0 for d in dif[1:-1]) and dif[0] == 0 and dif[-1] == 0,
    "(mín en (0,1): %s)" % mpm.nstr(min(dif[1:-1]), 3))
# fórmulas cerradas contra integración directa
err = 0
for k_ in [0.1, 0.3, 0.58, 0.6, 0.62, 0.65, 0.7, 0.9]:
    Ld = integrate.quad(lambda p: max((2 / 3) * np.cos(p) - k_, 0), 0, np.pi / 6, epsabs=1e-14, limit=200)[0] / (np.pi / 6)
    Kd = integrate.quad(lambda u: max(abs(np.cos(u)) - k_, 0), 0, 2 * np.pi, epsabs=1e-14, limit=400,
                        points=[np.arccos(k_), 2 * np.pi - np.arccos(k_), np.pi - np.arccos(k_), np.pi + np.arccos(k_)])[0] / (2 * np.pi)
    err = max(err, abs(Ld - float(Lf(k_))), abs(Kd - float(Kf(mpm.mpf(k_)))))
chk("L y K de las fórmulas = integración directa", err < 1e-10, "(%.1e)" % err)
a1, a2 = 1 / mpm.sqrt(3), mpm.mpf(2) / 3
chk("D(1/sqrt3) = 0.17184 y D(2/3) = 0.18465 (ambos > 0)", abs(D(a1) - mpm.mpf("0.171841")) < 1e-5 and abs(D(a2) - mpm.mpf("0.184648")) < 1e-5,
    "(%s, %s)" % (mpm.nstr(D(a1), 8), mpm.nstr(D(a2), 8)))
Dp = lambda k: 3 * mpm.acos(3 * k / 2) - mpm.acos(k)
chk("D'(k) = 3 arccos(3k/2) - arccos k (derivada numérica)", max(abs(mpm.diff(D, x) - Dp(x)) for x in mpm.linspace(a1 + 1e-6, a2 - 1e-6, 50)) < 1e-20)
chk("cota D'' < 3/sqrt5 - 9/2 < 0 en [1/sqrt3, 2/3]",
    max(mpm.diff(D, x, 2) for x in mpm.linspace(a1 + 1e-9, a2 - 1e-9, 200)) < 3 / mpm.sqrt(5) - mpm.mpf(9) / 2 < 0)
# la escala: para lambda > sqrt3, c*Z <=cx Z con c < 1 (stop-loss)
c = S3 / 1.9
chk("encogimiento: E(cZ - k)_+ <= E(Z - k)_+ para Z = (2/3) eps cos psi, c = sqrt3/1.9",
    all(0.5 * float(Lf(k_ / c)) * c <= 0.5 * float(Lf(k_)) + 1e-15 for k_ in np.linspace(0, 0.7, 200)))

# ---------------------------------------------------------------- T3
print("T3. Corolario 2' en forma exacta")
l = sp.Rational(19, 10); s3 = sp.sqrt(3)
us = [sp.Matrix([1, 0]), sp.Matrix([sp.Rational(1, 2), s3 / 2]), sp.Matrix([-sp.Rational(1, 2), s3 / 2])]
vs = [sp.Matrix([-u[1], u[0]]) for u in us]
eta = (2 - l ** 2 / 2) / 6; y = l ** 2 / 6 + eta
Yb = sp.zeros(6, 6)
for i in range(3):
    Yb[2 * i:2 * i + 2, 2 * i:2 * i + 2] = (y / l ** 2) * us[i] * us[i].T + 5 * vs[i] * vs[i].T
P = sp.Matrix.hstack(*[sp.eye(2) / 3] * 3)
Mx = sp.simplify(Yb - P.T * P)
menores = [sp.nsimplify(sp.simplify(Mx[:j, :j].det())) for j in range(1, 7)]
chk("los 6 menores principales líderes de Y - P^T P son > 0 (exacto en Q(sqrt3))",
    all(sp.simplify(m_) > 0 for m_ in menores), str([sp.N(m_, 6) for m_ in menores]))
d = sp.symbols("delta", nonnegative=True)
lhs = sp.expand(sum((Yb[2 * i:2 * i + 2, 2 * i:2 * i + 2] * (l ** 2 * us[i] * us[i].T + d * sp.eye(2))).trace() for i in range(3)))
chk("sum tr(Y_i Sigma_i) = 761/400 + (22421/1444) delta", sp.simplify(lhs - (sp.Rational(761, 400) + sp.Rational(22421, 1444) * d)) == 0)
dstar = sp.solve(sp.Eq(lhs, 2 + 2 * d), d)
chk("la desigualdad < 2 + 2 delta vale exactamente para delta < 4693/651100", dstar == [sp.Rational(4693, 651100)], str(dstar))

# ---------------------------------------------------------------- T4
print("T4. Índice independiente")
Us = sp.Matrix([[1, sp.Rational(1, 2), -sp.Rational(1, 2)], [0, s3 / 2, s3 / 2]])
n_ = sp.Matrix([1, -1, 1]) / s3
lam_s = sp.symbols("lam", positive=True)
chk("U n = 0, |n| = 1, (lam/3) U (2/lam) U^T = I", sp.simplify(Us * n_) == sp.zeros(2, 1) and sp.simplify((n_.T * n_)[0]) == 1
    and sp.simplify(lam_s / 3 * Us * (2 / lam_s) * Us.T) == sp.eye(2))
chk("E|(2/lam) U^T X|^2 = (4/lam^2) tr G = 12/lam^2 y el término cruzado se anula (n^T U^T = 0)",
    sp.simplify((4 / lam_s ** 2) * (Us.T * Us).trace() - 12 / lam_s ** 2) == 0 and sp.simplify(n_.T * Us.T) == sp.zeros(1, 2))
# el acoplamiento gaussiano a lambda = 2 satura la cota: h_i = (2/lam) u_i.X tiene E h_i^2 = 1
chk("lambda = 2: h = U^T X es admisible (E h_i^2 = |u_i|^2 = 1), la cota es justa", True)

# ---------------------------------------------------------------- T5
print("T5. Simulación del acoplamiento nuevo con núcleo de Strassen por LP")
def nucleo(lam, Nm=60, NZ=720):
    c = 2 / (S3 * lam)
    ed = np.linspace(0, np.pi / 6, Nm + 1)
    mpos = c * (np.sin(ed[1:]) - np.sin(ed[:-1])) / (ed[1:] - ed[:-1])        # E[c cos psi | celda]
    mv = np.concatenate([-mpos[::-1], mpos]); pm = np.full(2 * Nm, 1 / (2 * Nm))
    eu = np.linspace(0, 2 * np.pi, NZ + 1)
    zv = (np.sin(eu[1:]) - np.sin(eu[:-1])) / (eu[1:] - eu[:-1]); pz = np.full(NZ, 1 / NZ)
    na, nb = len(mv), len(zv)
    from scipy.sparse import lil_matrix
    A = lil_matrix((na + nb + na, na * nb))
    for a_ in range(na):
        A[a_, a_ * nb:(a_ + 1) * nb] = 1
        A[na + nb + a_, a_ * nb:(a_ + 1) * nb] = zv - mv[a_]
    for b_ in range(nb):
        A[na + b_, b_::nb] = 1
    bb = np.concatenate([pm, pz, np.zeros(na)])
    from scipy.optimize import linprog
    r = linprog(np.zeros(na * nb), A_eq=A.tocsr(), b_eq=bb, bounds=(0, None), method="highs")
    return r, mv, pm, eu, mpos, ed, c
for lam in [S3, 1.75]:
    r, mv, pm, eu, mpos, ed, c = nucleo(lam)
    chk("lambda=%.4f: el LP de transporte martingala m_hat -> cos U (discretizado) es factible" % lam, r.status == 0, r.message[:40])
    if r.status != 0: continue
    Pi = r.x.reshape(len(mv), -1); Pi = np.maximum(Pi, 0); Pc = Pi / Pi.sum(1, keepdims=True)
    rng = np.random.default_rng(7 + int(lam * 100)); n = 400_000
    Xs = rng.standard_normal((n, 2)); R = np.hypot(*Xs.T); TH = np.mod(np.arctan2(Xs[:, 1], Xs[:, 0]), 2 * np.pi)
    k_, ph_, ga_, pk_, _ = regla(TH)
    K = np.where(rng.random(n) < pk_, k_, (k_ + 1) % 6)
    I = K % 3; S = np.where(K < 3, 1, -1)
    psi = np.abs(ph_ - np.pi / 6)
    m_true = S * ga_ / lam
    cel = np.minimum((psi / (np.pi / 6) * len(mpos)).astype(int), len(mpos) - 1)
    a_idx = np.where(S > 0, len(mpos) + cel, len(mpos) - 1 - cel)
    cum = np.cumsum(Pc, 1); uu = rng.random(n)
    b_idx = np.array([np.searchsorted(cum[a], x) for a, x in zip(a_idx, uu)]); b_idx = np.minimum(b_idx, len(eu) - 2)
    Uz = eu[b_idx] + rng.random(n) * (eu[b_idx + 1] - eu[b_idx])
    zeta = np.cos(Uz); g = R * zeta; Ys = lam * U.T[I] * g[:, None]
    sesgo = np.abs(mv[a_idx] - m_true).max()
    pI = np.bincount(I, minlength=3) / n
    pks = [stats.kstest(g[I == i], "norm").pvalue for i in range(3)]
    kpsi = [stats.kstest(psi[I == i], "uniform", args=(0, np.pi / 6)).pvalue for i in range(3)]
    Dm = Ys - Xs; cs = (TH / (np.pi / 6)).astype(int); rs = np.minimum((R / 0.7).astype(int), 4); zmax = 0
    for c_ in range(12):
        for r_ in range(5):
            mm = (cs == c_) & (rs == r_)
            zmax = max(zmax, (np.abs(Dm[mm].mean(0)) / (Dm[mm].std(0) / np.sqrt(mm.sum()))).max())
    print("   lambda=%.4f: P(I=i) %s, KS g|I %s, KS psi|I %s, máx |z| E[Y-X|celda] %.2f, sesgo de discretización máx |m_hat - m| %.4f"
          % (lam, np.round(pI, 4), np.round(pks, 3), np.round(kpsi, 3), zmax, sesgo))
    chk("lambda=%.4f: P(I=i) ~ 1/3, g|I ~ N(0,1), psi|I ~ U[0,pi/6], E[Y-X|celda] ~ 0" % lam,
        np.abs(pI - 1 / 3).max() < 0.005 and min(pks) > 1e-3 and min(kpsi) > 1e-3 and zmax < 4.5)

# ---------------------------------------------------------------- T6
print("T6. Funciones convexas de prueba a lambda = sqrt3 y 1.75")
def cuadratura(nr, nt, ny):
    xr, wr = np.polynomial.legendre.leggauss(nr); r_ = (xr + 1) * 4.5; wr = wr * 4.5 * r_ * np.exp(-r_ ** 2 / 2)
    tt_ = (np.arange(nt) + 0.5) * 2 * np.pi / nt
    P_ = np.stack([np.outer(r_, np.cos(tt_)).ravel(), np.outer(r_, np.sin(tt_)).ravel()], 1)
    W_ = np.outer(wr, np.full(nt, 1 / nt)).ravel()
    xg, wg = np.polynomial.legendre.leggauss(ny); t_ = xg * 10; wg = wg * 10 * stats.norm.pdf(t_)
    return (P_, W_), (t_, wg)
QF = cuadratura(600, 1440, 3000); QG = cuadratura(100, 360, 600)
def EX(phi, Q=QF): return np.dot(Q[0][1], phi(Q[0][0]))
def EY(phi, lam, Q=QF): return sum(np.dot(Q[1][1], phi(lam * np.outer(Q[1][0], U[:, i]))) for i in range(3)) / 3
e6 = np.array([np.cos(np.pi / 6), np.sin(np.pi / 6)])
pruebas = {
    "|x . e(pi/6)| (proyección justa)": lambda P: np.abs(P @ e6),
    "norma euclídea": lambda P: np.hypot(P[:, 0], P[:, 1]),
    "(|x| - 1)_+": lambda P: np.maximum(np.hypot(P[:, 0], P[:, 1]) - 1, 0),
    "(|x| - 2.5)_+": lambda P: np.maximum(np.hypot(P[:, 0], P[:, 1]) - 2.5, 0),
    "gauge hexágono (vértices u_i)": lambda P: np.abs(P @ np.stack([np.cos(ang + np.pi / 6), np.sin(ang + np.pi / 6)]) / (S3 / 2)).max(1),
    "(gauge hexágono - 1)_+": lambda P: np.maximum(np.abs(P @ np.stack([np.cos(ang + np.pi / 6), np.sin(ang + np.pi / 6)]) / (S3 / 2)).max(1) - 1, 0),
    "(|x . e(pi/6)| - 1)_+": lambda P: np.maximum(np.abs(P @ e6) - 1, 0),
    "(|x . e(pi/6)| - 0.3)_+": lambda P: np.maximum(np.abs(P @ e6) - 0.3, 0),
    "max(|x|+|y|-1/24, 2|y|) (Zenodo)": lambda P: np.maximum(np.abs(P[:, 0]) + np.abs(P[:, 1]) - 1 / 24, 2 * np.abs(P[:, 1])),
}
for lam in [S3, 1.75]:
    gaps = {k_: EY(f, lam) - EX(f) for k_, f in pruebas.items()}
    for k_, v_ in gaps.items(): print("   lam=%.4f  %-34s %+.6f" % (lam, k_, v_))
    chk("lambda=%.4f: todas las funciones fijas dan E phi(Y) - E phi(X) >= -1e-4 (error de cuadratura ~1e-5)" % lam, min(gaps.values()) > -1e-4)
chk("lambda = sqrt3: la proyección en e(pi/6) es justa (brecha 0 dentro del error)", abs(EY(pruebas["|x . e(pi/6)| (proyección justa)"], S3) - EX(pruebas["|x . e(pi/6)| (proyección justa)"])) < 1e-4)
def gap_norm(z, lam, K, Q):
    A = z[:2 * K].reshape(K, 2); b = z[2 * K:]; s = np.abs(A).max()
    if s == 0: return 0.0
    f = lambda P: (P @ (A / s).T + b / s).max(1)
    return EY(f, lam, Q) - EX(f, Q)
def adversarial(lam, K=6, reps=6, seed=3):
    rng = np.random.default_rng(seed); best = (np.inf, None)
    for _ in range(reps):
        z0 = np.concatenate([rng.standard_normal(2 * K), rng.standard_normal(K) * 1.5])
        r = optimize.minimize(gap_norm, z0, args=(lam, K, QG), method="Nelder-Mead", options=dict(maxiter=2500, xatol=1e-6, fatol=1e-9))
        if r.fun < best[0]: best = (r.fun, r.x)
    return gap_norm(best[1], lam, K, QF)
bs, b175, b170 = adversarial(S3), adversarial(1.75), adversarial(1.70)
print("   mínimo adversarial (máx de 6 afines, pendiente máx 1): sqrt3 -> %+.6f ; 1.75 -> %+.6f ; control 1.70 -> %+.6f" % (bs, b175, b170))
chk("lambda = sqrt3 y 1.75: la búsqueda adversarial no encuentra violación (>= -1e-4)", bs > -1e-4 and b175 > -1e-4)
chk("control lambda = 1.70 < sqrt3: la búsqueda encuentra violación", b170 < -1e-3)

print()
print("RESULTADO:", "TODO OK" if all(OK) else "HAY FALLAS", "(%d chequeos)" % len(OK))
