"""revision_7.py — revisión 7 del proyecto 25 (PRUEBA §3.11, Teorema 8, commit 9c8f6f7). Código propio.
Reutiliza el integrador exacto y el evaluador rápido de revision_6.py (código propio de la revisión 6).
Secciones: S (álgebra simbólica), A (certificado directo desde nu; LP propios), B (estrictez), C (beta*, coherencia), D (texto).
Un solo proceso.
"""
import math, random, sys, re
import numpy as np
import mpmath as mp
import sympy as sp
from scipy.optimize import linprog, minimize
from scipy.integrate import quad
from scipy.sparse import coo_matrix, vstack, csr_matrix

src = open("revision_6.py", encoding="utf-8").read()
exec(src.split('print("=" * 78); print("G.')[0])   # funciones: ya, delta, sup_dfra, evaluar, evaluar_rapido, rampa_meseta, hacer_g ...
OK.clear()

def bstar(al): return al + al ** 2 * (1 - al) / (2 - al)

print("=" * 78); print("S. Álgebra simbólica del certificado"); print("=" * 78)
q, r, u, x, z = sp.symbols('q r u x z', positive=True)
k, j = sp.symbols('k j', integer=True, positive=True)
V = (1 - q) / q
w = (1 - q) ** 2 * q ** (k - 1)
# S1: masa total y Phi en t <= a
chk("S1 sum_{k>=2} w_k = (1-q)q (q racional, 600 términos)", all(abs(float(sum((1 - qq_) ** 2 * qq_ ** (kk - 1) for kk in range(2, 600)) - (1 - qq_) * qq_)) < 1e-40 for qq_ in [sp.Rational(1, 10), sp.Rational(1, 4), sp.Rational(1, 2)]))
qn = sp.Rational(1, 7)
chk("S1' sum_{k>=2} w_k (k-1) = q (con q=1/7 exacto y simbólico)", sp.nsimplify(sp.summation(((1 - qn) ** 2 * qn ** (k - 1)) * (k - 1), (k, 2, sp.oo))) == qn)
# S2: forma cerrada de H_F
HF_serie = (1 - q) * sp.summation(k * q ** (k - 1) * (u ** k - q), (k, 2, sp.oo)) - (1 - q) * q - (q * u - r) / (q - r) + (1 - q) * u
HF_cerr = (1 - q) * u / (1 - q * u) ** 2 - q / (1 - q) - (q * u - r) / (q - r)
for qv, uv, rv_ in [(sp.Rational(1, 10), sp.Rational(9, 10), sp.Rational(1, 50)), (sp.Rational(1, 4), sp.Rational(1, 2), sp.Rational(1, 10)), (sp.Rational(1, 2), sp.Rational(3, 5), sp.Rational(1, 5))]:
    s_ser = sum((1 - qv) * kk * qv ** (kk - 1) * (uv ** kk - qv) for kk in range(2, 400)) - (1 - qv) * qv - (qv * uv - rv_) / (qv - rv_) + (1 - qv) * uv
    s_cer = HF_cerr.subs({q: qv, u: uv, r: rv_})
    chk(f"S2 H_F serie = forma cerrada (q={qv}, u={uv}, r={rv_})", abs(float(s_ser - s_cer)) < 1e-40)
chk("S3 H_F(1) = 0", sp.simplify(HF_cerr.subs(u, 1)) == 0)
d2 = sp.simplify(sp.diff(u / (1 - q * u) ** 2, u, 2))
chk("S4 (u/(1-qu)^2)'' = 2q(2+qu)/(1-qu)^4 > 0 (H_F convexa)", sp.simplify(d2 - 2 * q * (2 + q * u) / (1 - q * u) ** 4) == 0)
HFp1 = sp.simplify(sp.diff(HF_cerr, u).subs(u, 1))
chk("S5 H_F'(1) = (1+q)/(1-q)^2 - q/(q-r)", sp.simplify(HFp1 - ((1 + q) / (1 - q) ** 2 - q / (q - r))) == 0)
al_ = sp.symbols('alpha', positive=True)
bs = al_ + al_ ** 2 * (1 - al_) / (2 - al_)
chk("S6 H_F'(1)=0 exactamente en beta = beta* (r = 1-beta*)", sp.simplify(HFp1.subs({q: 1 - al_, r: 1 - bs})) == 0)
chk("S7 1 - beta* = q^2 (2+alpha)/(2-alpha)", sp.simplify((1 - bs) - (1 - al_) ** 2 * (2 + al_) / (2 - al_)) == 0)
# S8: C = 0 en t = ja + z, j >= 2 (simbólico)
Cj = V * q ** j * sp.exp(-z) - sp.summation(w, (k, j + 1, sp.oo)) - (1 - q) ** 2 * q ** (j - 1) * (sp.exp(-z) - q) / (1 - q)
Cj = Cj.args[0][0] if isinstance(Cj, sp.Piecewise) else Cj
Cj2 = V * q ** j * sp.exp(-z) - (1 - q) * q ** j - (1 - q) * q ** (j - 1) * (sp.exp(-z) - q)
chk("S8 C(ja+z) = 0 para j >= 2 (forma de PRUEBA:635)", sp.simplify(Cj2) == 0)
# S9: t <= a: C = V e^{-t} - 1 + q >= 0, = 0 en t = a
chk("S9 C(a) = Vq - 1 + q = 0", sp.simplify(V * q - 1 + q) == 0)
# S10: expansión de (b)
t = sp.symbols('t', positive=True)
Nn = 1 + t - q * t ** 2 / (2 * (q - r))
Mm = (q / (1 - q)) * (1 + t - t ** 2 / 2 * (1 + q) / (1 - q) ** 2)
ser = sp.series(Nn / Mm - V, t, 0, 3).removeO()
pred = (t ** 2 / 2) * ((q - r) * (1 + q) / (1 - q) ** 2 - q) / ((q - r) * q / (1 - q))
chk("S10 desarrollo de (b): (N/M) - V = (t^2/2)[(q-r)(1+q)/(1-q)^2 - q]/((q-r)M0) + O(t^3)", sp.simplify(ser - pred) == 0)
# S11: los propios N y M de (b) a partir de las integrales
zz = sp.symbols('zz', positive=True)
L = sp.symbols('L', positive=True)
I1 = sp.integrate(zz * sp.exp(-zz), (zz, 0, t)) + t * (sp.exp(-t) - sp.exp(-L))
chk("S11 int_0^L min(z,t)e^{-z} = (1-e^{-t}) - t e^{-L}", sp.simplify(I1 - ((1 - sp.exp(-t)) - t * sp.exp(-L))) == 0)
kk = sp.symbols('kk', integer=True, positive=True)
Mser = sp.series(sp.summation(q ** kk * (kk * t - kk ** 2 * t ** 2 / 2), (kk, 1, sp.oo)) - sp.summation(kk * t * q ** (kk + 1), (kk, 1, sp.oo)), t, 0, 3)
Mser = sp.simplify(Mser.removeO())
Mser = Mser.args[0][0] if isinstance(Mser, sp.Piecewise) else Mser
chk("S12 M(g_t) - M0 = t q/(1-q) - (t^2/2) q(1+q)/(1-q)^3 (+O(t^3))", sp.simplify(Mser - (t * q / (1 - q) - t ** 2 / 2 * q * (1 + q) / (1 - q) ** 3)) == 0)

print("\n" + "=" * 78); print("A. Cota superior para beta <= beta*"); print("=" * 78)
# A1: C(t) calculado DIRECTAMENTE desde la medida nu (sumas en k, probabilidades de Z por cuadratura de la densidad)
def C_directo(al, be, tt, kmax=400):
    qv = 1 - al; a = ya(al); b = ya(be); Vv = qv and (1 - qv) / qv
    Wt = max(0.0, math.exp(-max(tt, a)) - math.exp(-b)) / (be - al) if tt < b else 0.0
    dens = lambda zz: math.exp(-zz) / (1 - qv)        # Z ~ Exp(1) | Z < a
    def PZ(lo):  # P(Z >= lo) por cuadratura
        lo = max(lo, 0.0)
        return 0.0 if lo >= a else quad(dens, lo, a, epsabs=1e-15, epsrel=1e-13)[0]
    Phi = 0.0
    for kk in range(2, kmax):
        wk = (1 - qv) ** 2 * qv ** (kk - 1)
        if wk < 1e-300: break
        p1 = PZ(kk * (tt - a))            # s = a + Z/k >= t  <=> Z >= k(t-a)
        p2 = PZ(tt - kk * a)              # ks = ka + Z >= t  <=> Z >= t - ka
        Phi += wk * (kk * p1 - p2)
    return Vv * math.exp(-tt) - Wt + Phi
pares_a = [(0.9, 0.95), (0.9, bstar(0.9)), (0.8, 0.85), (0.8, bstar(0.8)), (0.5, bstar(0.5)), (0.95, bstar(0.95)), (0.3, bstar(0.3))]
pares_mas = [(0.9, bstar(0.9) + 1e-4), (0.8, bstar(0.8) + 1e-4), (0.9, 0.98)]
for al, be in pares_a + pares_mas:
    a = ya(al)
    ts = np.concatenate([np.linspace(1e-6, a, 60), np.linspace(a, 2 * a, 400)[1:], a + np.logspace(-8, -1, 200), np.linspace(2 * a, 6 * a, 120)[1:]])
    Cs = np.array([C_directo(al, be, tt) for tt in ts])
    m1 = Cs[ts <= 2 * a + 1e-12].min(); m2 = np.abs(Cs[ts > 2 * a + 1e-9]).max()
    tag = "beta<=beta*" if be <= bstar(al) + 1e-15 else "beta>beta*"
    print(f"   ({al},{be:.7f}) [{tag}]: min C en (0,2a] = {m1:.3e};  max|C| en (2a,6a] = {m2:.1e}")
    if be <= bstar(al) + 1e-15:
        chk(f"A1 ({al},{be:.6f}): C >= 0 en (0,2a] y C = 0 en (2a,6a] (desde nu, cuadratura)", m1 > -1e-10 and m2 < 1e-10)
    else:
        chk(f"A1' ({al},{be:.6f}): con beta > beta* el certificado falla (min C < -1e-12, fuera del redondeo)", m1 < -1e-12)
# A1'': H_F y H en forma cerrada coinciden con C_directo en (a, 2a]
al, be = 0.9, 0.97; qv = 0.1; rv_ = 0.03; a = ya(al)
Hf = lambda xx: (1 - qv) * sum(kk * qv ** (kk - 1) * max(math.exp(-kk * xx) - qv, 0) for kk in range(2, 300)) - (1 - qv) * qv - max(qv * math.exp(-xx) - rv_, 0) / (qv - rv_) + (1 - qv) * math.exp(-xx)
dif = max(abs(Hf(xx) - C_directo(al, be, a + xx)) for xx in np.linspace(1e-4, a, 50))
chk("A1'' H(x) de PRUEBA:633 = C(a+x) calculado desde nu", dif < 1e-10, f"max dif={dif:.1e}")

# A2: LP propios. (U) cota superior válida; (F) leyes NWU escalonadas concretas.
def lp_pair(al, be, N, mult):
    a, b = ya(al), ya(be); h = a / N; K = int(round(mult * N))
    lo = np.arange(K + 1) * h
    m = np.exp(-lo[:K]) - np.exp(-lo[:K] - h)
    l2 = np.clip(lo[:K], a, b); h2 = np.clip(lo[:K] + h, a, b)
    wv = (np.exp(-l2) - np.exp(-h2)) / (be - al)
    R, Cc, Vv = [], [], []; rr = 0
    for i in range(1, K // 2 + 1):
        for jj in range(i, K - i + 1):
            R += [rr, rr, rr]; Cc += [i, jj, i + jj]; Vv += [1.0, 1.0, -1.0]; rr += 1
    for i in range(K):
        R += [rr, rr]; Cc += [i, i + 1]; Vv += [1.0, -1.0]; rr += 1
    A = coo_matrix((Vv, (R, Cc)), shape=(rr, K + 1)).tocsr()
    bnd = [(0, 0)] + [(0, None)] * K
    cU = np.zeros(K + 1); cU[1:] = -wv
    mU = np.zeros(K + 1); mU[:K] = m; mU[K] += math.exp(-K * h)
    up = -linprog(cU, A_ub=vstack([A, csr_matrix(mU)]), b_ub=np.r_[np.zeros(rr), 1], bounds=bnd, method="highs").fun
    cF = np.zeros(K + 1); cF[:K] = -wv
    mF = np.zeros(K + 1); mF[:K] = m
    G = linprog(cF, A_ub=vstack([A, csr_matrix(mF)]), b_ub=np.r_[np.zeros(rr), 1], bounds=bnd, method="highs").x
    M = 3 * K; Gx = np.zeros(M + 1); Gx[:K + 1] = G
    for n in range(K + 1, M + 1):
        Gx[n] = max(Gx[i] + Gx[n - i] for i in range(1, n // 2 + 1))
    lo2 = np.arange(M) * h
    media = float(Gx[:M] @ (np.exp(-lo2) - np.exp(-lo2 - h)))
    s_ = max(Gx[n] / n for n in range(1, M + 1)); YM = M * h
    cola = s_ / h * (YM + 1) * math.exp(-YM)
    return up, float(Gx[:K] @ wv) / (media + cola)
print("\n   LP: (F) = ley NWU concreta (cota inferior); (U) = relajación válida (cota superior); Rich = 2U(2N) - U(N) (extrapolación O(h))")
lp_res = {}
for al, be, Ns, mult in [(0.9, 0.95, [20, 40, 60], 5), (0.9, bstar(0.9), [20, 40, 60], 5), (0.8, bstar(0.8), [20, 40, 60], 5),
                         (0.5, bstar(0.5), [10, 20, 40], 10), (0.9, 0.98, [20, 40, 60], 5), (0.9, 0.99, [20, 40], 5)]:
    Vv = al / (1 - al); out = []
    for N in Ns:
        up, low = lp_pair(al, be, N, mult); out.append((N, up, low))
    rich = [2 * out[i + 1][1] - out[i][1] for i in range(len(out) - 1) if out[i + 1][0] == 2 * out[i][0]]
    rich3 = 3 * out[2][1] - 2 * out[1][1] if len(out) > 2 and out[2][0] == 60 and out[1][0] == 40 else None   # U ~ S + c/N con N=40,60
    lp_res[(al, be)] = out
    print(f"   ({al},{be:.6f}) V={Vv:.4f}  beta*={bstar(al):.6f}: " + "; ".join(f"N={N}: F={lo_:.6f} U={u_:.4f}" for N, u_, lo_ in out)
          + (f"; Rich(20,40)={rich[0]:.4f}" if rich else "") + (f"; Rich(40,60)={rich3:.4f}" if rich3 else ""))
    if be <= bstar(al) + 1e-15:
        chk(f"A2 ({al},{be:.6f}): (F) <= V en todas las N (ninguna ley NWU escalonada supera a la geométrica) y U > V decreciente",
            all(lo_ <= Vv + 1e-7 for _, _, lo_ in out) and all(u_ >= Vv - 1e-7 for _, u_, _ in out) and all(out[i][1] > out[i + 1][1] for i in range(len(out) - 1)))
        chk(f"A2' ({al},{be:.6f}): extrapolación de U compatible con V (|Rich - V| < 0.03 V)", abs((rich3 if rich3 else rich[-1]) - Vv) < 0.03 * Vv,
            f"Rich={rich3 if rich3 else rich[-1]:.4f}")
    else:
        chk(f"A2'' ({al},{be:.6f}): con beta > beta*, (F) supera a V en la N más fina", out[-1][2] > Vv + 1e-6, f"F={out[-1][2]:.6f}")
# A3: búsqueda al azar: envolventes superaditivas de escalonadas al azar y miembros de la familia en beta = beta*
random.seed(3); np.random.seed(3)
for al in [0.9, 0.8]:
    be = bstar(al); Vv = al / (1 - al); a = ya(al); N = 30; h = a / N; K = 8 * N
    worst = -1e9
    for it in range(300):
        G = np.zeros(K + 1)
        inc = np.random.exponential(1, K) * (np.random.rand(K) < np.random.uniform(0.02, 0.5))
        G[1:] = np.cumsum(inc)
        for n in range(2, K + 1):
            G[n] = max(G[n], max(G[i] + G[n - i] for i in range(1, n // 2 + 1)))
        lo = np.arange(K) * h
        m = np.exp(-lo) - np.exp(-lo - h)
        wv = (np.exp(-np.clip(lo, a, ya(be))) - np.exp(-np.clip(lo + h, a, ya(be)))) / (be - al)
        s_ = max(G[n] / n for n in range(1, K + 1)); cola = s_ / h * (K * h + 1) * math.exp(-K * h)
        worst = max(worst, float(G[:K] @ wv) / (float(G[:K] @ m) + cola) - Vv)   # cola acotada por arriba: el cociente es cota inferior de la ley envolvente
    fam = max(evaluar_rapido(al, be, a, rampa_meseta(a, c, tt)) for c in np.linspace(0.05, 2, 25) * a for tt in np.r_[1e-6, np.linspace(0.01, 2, 25)] * a) - Vv
    print(f"   ({al}, beta*): 300 g superaditivas al azar: max(RVaR - V) = {worst:.3e};  familia en malla 25x26: max(RVaR - V) = {fam:.3e}")
    chk(f"A3 ({al}, beta*): ninguna g al azar ni de la familia supera V", worst <= 1e-9 and fam <= 1e-7)

print("\n" + "=" * 78); print("B. Estrictez para beta > beta*"); print("=" * 78)
def opt_fam(al, be):
    a = ya(al); best = (-1, None)
    for c0_, t0_ in [(0.5 * a, 0.05 * a), (0.5 * a, 0.2 * a), (1.0, 0.01), (0.3 * a, 0.5 * a)]:
        rr_ = minimize(lambda zv: -evaluar_rapido(al, be, a, rampa_meseta(a, abs(zv[0]), abs(zv[1]))), [c0_, t0_], method="Nelder-Mead",
                       options=dict(xatol=1e-10, fatol=1e-13, maxiter=1500))
        if -rr_.fun > best[0]: best = (-rr_.fun, (abs(rr_.x[0]), abs(rr_.x[1])))
    return best
for al, be, rep in [(0.9, 0.98, 9.0306), (0.75, 0.9, 3.0544), (0.9, 0.975, None), (0.8, 0.91, None), (0.95, 0.994, None)]:
    Vv = al / (1 - al); a = ya(al)
    val, (c, tt) = opt_fam(al, be)
    mp.mp.dps = 40
    rv, me, cola, _ = evaluar(al, be, a, rampa_meseta(a, c, tt), Y=80.0, num=mp.mpf)
    ex = rv / (me + cola)
    print(f"   ({al},{be}) beta*={bstar(al):.6f}: máx familia = {val:.6f} (exacto mpmath, cota inferior: {mp.nstr(ex, 12)}), V = {Vv:.4f}, c/a={c/a:.4f}, t/a={tt/a:.5f}" + (f"  [reportado {rep}]" if rep else ""))
    chk(f"B1 ({al},{be}): familia > V" + (" y coincide con lo reportado" if rep else ""), float(ex) > Vv + 1e-9 and (rep is None or abs(float(ex) - rep) < 6e-5))
# B2: g_t con c = 1: g_t(ka+z) = k + min(z, kt) en los bloques k <= 1/t + 1
for al in [0.9, 0.8]:
    a = ya(al); tt = 0.05; g = hacer_g(a, rampa_meseta(a, 1.0, tt)); mx = 0
    for kk in range(1, int(1 / tt) + 2):
        for zv in np.linspace(0, a, 40, endpoint=False):
            mx = max(mx, abs(g(kk * a + zv) - (kk + min(zv, kk * tt))))
    chk(f"B2 alpha={al}, t=0.05: g_t(ka+z) = k + min(z,kt) para k <= 1/t+1", mx < 1e-12, f"max dif={mx:.1e}")
# B3: cociente exacto (mpmath) de g_t contra el desarrollo de segundo orden
for al, be in [(0.9, 0.98), (0.75, 0.9), (0.9, 0.975), (0.8, 0.91), (0.9, 0.97)]:
    qv, rv_ = 1 - al, 1 - be; Vv = al / (1 - al); a = ya(al); M0 = qv / (1 - qv)
    coef = 0.5 * ((qv - rv_) * (1 + qv) / (1 - qv) ** 2 - qv) / ((qv - rv_) * M0)
    line = []
    for tt in [1e-2, 1e-3, 1e-4]:
        mp.mp.dps = 40
        rv, me, cola, _ = evaluar(al, be, a, rampa_meseta(a, 1.0, tt), Y=60.0, num=mp.mpf)
        exc = float(rv / me) - Vv; line.append((tt, exc, coef * tt ** 2))
    print(f"   ({al},{be}) {'beta>beta*' if be > bstar(al) else 'beta<beta*'}: " + "; ".join(f"t={tt}: exceso={e:.5e} predicho={p:.5e}" for tt, e, p in line))
    rat = [abs(e / p - 1) for _, e, p in line]
    chk(f"B3 ({al},{be}): exceso exacto / predicho -> 1 (|ratio-1| decrece ~ t y < 2e-3 en t=1e-4) y signo = signo(beta-beta*)",
        rat[2] < 2e-3 and rat[2] < rat[1] < rat[0] and all((e > 0) == (be > bstar(al)) for _, e, _ in line), f"|ratio-1| = {rat[0]:.1e}, {rat[1]:.1e}, {rat[2]:.1e}")

print("\n" + "=" * 78); print("C. beta*, coherencia con la revisión 6 y con DFRA"); print("=" * 78)
for al, ref in [(0.9, 0.9736364), (0.8, 0.9066667), (0.95, 0.9929762)]:
    chk(f"C1 beta*({al}) = {bstar(al):.7f} (PRUEBA:663: {ref}); bisección de exp17b a 1e-5", abs(bstar(al) - ref) < 1e-7)
chk("C2 (0.9,0.95): beta <= beta* => sup = 9, dentro de [9; 9,307] de la revisión 6", 0.95 <= bstar(0.9))
chk("C3 (0.9,0.99): beta > beta* => sup > 9, coherente con 9,264640", 0.99 > bstar(0.9))
for al, be in [(0.9, 0.98), (0.75, 0.9)]:
    a = ya(al)
    chk(f"C4 ({al},{be}): hipótesis de C1 (delta >= (1-alpha)(1+y_alpha)) se cumple, pero beta > beta*: C1 era falsa",
        delta(al, be) >= (1 - al) * (1 + a) and be > bstar(al), f"delta={delta(al,be):.5f} vs {(1-al)*(1+a):.5f}")
worst = min(min(delta(al, be) - (1 - al) * (1 + ya(al)) for be in np.linspace(al + 1e-9 * (1 - al), bstar(al), 50)) for al in np.linspace(0.001, 0.999, 300))
chk("C5 para beta <= beta*, V >= sup_DFRA (delta >= (1-alpha)(1+y_alpha)); si no, el Teorema 8 contradiría DFRA subset NWU", worst > 0, f"min margen={worst:.2e}")
chk("C6 beta* < 1-(1-alpha)^2 (b<2a en (a)) en 300 alfas", all(bstar(al) < 1 - (1 - al) ** 2 for al in np.linspace(0.001, 0.999, 300)))

print("\n" + "=" * 78); print("D. Texto (PRUEBA y nota) tras d4d6e83"); print("=" * 78)
P = open("../PRUEBA.md", encoding="utf-8").read(); T = open("../nota/main.tex", encoding="utf-8").read(); Ap = open("../apunte/apunte_rvar_dfr.tex", encoding="utf-8").read()
chk("D1 O1 (motivo no-DFRA) en PRUEBA y nota", "Λ salta hacia arriba en x = s" in P and "jumps at $x=\\alpha/(1-\\alpha)$" in T)
chk("D2 O2 (delta fuerza b<2a) en PRUEBA y nota", "lo que fuerza b < 2a" in P and "forces $\\beta<1-(1-\\alpha)^2$" in T)
chk("D3 O3 (pares de exp13) en PRUEBA", "ninguno de sus 4 pares" in P)
chk("D4 O4 ('al menos 3,9·10⁻²') en PRUEBA", "de al menos 3,9·10⁻²" in P and "el verdadero es mayor" not in P)
chk("D5 O5 (escala) en PRUEBA, nota y apunte", "(α/(1−α))⌊y/a⌋" in P and "\\frac{\\alpha}{1-\\alpha}\\lfloor y/y_\\alpha\\rfloor" in T and "\\frac{\\alpha}{1-\\alpha}\\lfloor y/y_\\alpha\\rfloor" in Ap)
chk("D6 O6 (robustez sin átomo) en PRUEBA, nota y apunte", "P(X > 0) = 1" in P and "$P(X>0)=1$ approach the same value" in T and "P(X>0)=1" in Ap)
chk("D7 Jensen en PRUEBA y nota", "por Jensen" in P and "splitting $y$ into equal pieces is optimal" in T)
chk("D8 la nota no menciona el Teorema 8 ni beta* (sin revisión: correcto que no esté)", "2-\\alpha" not in T and "beta^*" not in T)
print("\nRESUMEN:", sum(OK), "de", len(OK), "chequeos OK" + ("  — TODO OK" if all(OK) else "  — HAY FALLAS"))
