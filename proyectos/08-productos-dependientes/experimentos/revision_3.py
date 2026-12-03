"""Tercera revisión independiente del Proyecto 08: lema de la franja (exp11) y Teorema 5.1 (exp09, exp12).

  S. Lema de la franja (θ en [-0.67, -2/3)):
     S1  identidad de inclinación E_c[g] - E_u[g] = c Cov_u(g, W) / E_u(1 + cW)  (sympy) y cota de Popoviciu;
     S2  cota E0(5) + 3|x0|(λ-1)log λ/(4λ) < 0 por intervalos, con x0 en forma estable (sin cancelación);
     S3  alta precisión en θ de la franja: s*, λ = α/β, |β|; λ > 5 > 4(1+|β|); E(s) <= cota del lema en una grilla de s;
         signos reales de φ'', ψ_L', ψ_R' frente a las cotas del lema; E0(λ∞) = 0 con λ∞ ≈ 8.5774.
  T. Teorema 5.1, θ = (-0.99, -0.98, -0.97):
     T1  camino l(ρ) con Newton en mpmath (dps 30), monotonías, ρ_T, κ, masas, valor primal V y dual D por cuadratura
         independiente, I_i iguales, g(1,1,1) = I_1 + I_2;
     T2  g >= 0 en una grilla 81³ con φ_i tabulados (control);
     T3  auditoría del certificado de exp12: se ejecuta la parte (a,b) de exp12 para obtener sus cajas y
         (i)  Krawczyk propio en cada unión de cajas consecutivas, con L = envolvente de las dos cajas (pegado continuo);
         (ii) dl/dρ re-encerrado con eliminación gaussiana propia por intervalos en cada caja: signos;
         (iii) ¿alguna caja con ρ_a < 0 < ρ_b, que la cota (d) de g(1,1,1) descartaría?;
         (iv) corchete de ρ_T con Krawczyk propio en ρ puntual y E por primitiva propia.
Uso: python revision_3.py
"""
import os, re, itertools
import numpy as np
import sympy as sp
import mpmath as mp
from mpmath import iv

AQUI = os.path.dirname(os.path.abspath(__file__))
ok_all = True


def check(c, msg):
    global ok_all
    print(("OK   " if c else "FALLA") + "  " + msg, flush=True)
    ok_all &= bool(c)


# ======================= S. lema de la franja =======================
print("== S. lema de la franja ==")
A, B, C, c = sp.symbols("A B C c")
check(sp.simplify((A + c * C) / (1 + c * B) - A - c * (C - A * B) / (1 + c * B)) == 0,
      "S1: E_c[g] - E_u[g] = c (E_u[gW] - E_u g E_u W)/(1 + c E_u W)  (A=E_u g, B=E_u W, C=E_u gW)")
mp.mp.dps = 30


def cov_u(lam):
    lam = mp.mpf(lam)
    Eu = lambda h: mp.quad(h, [1, lam]) / (lam - 1)
    return Eu(lambda w: w * mp.log(w)) - Eu(lambda w: w) * Eu(mp.log)


check(all(0 <= cov_u(l) <= (l - 1) * mp.log(l) / 4 for l in (1.5, 3, 5, 8.6, 20, 100)),
      "S1: 0 <= Cov_u(log W, W) <= (λ-1) log λ / 4 (Popoviciu) en λ = 1.5 ... 100")
iv.dps = 30
lam5 = iv.mpf(5)
E05 = 3 * (lam5 * iv.log(lam5) - lam5 + 1) / (lam5 - 1) - 2 * iv.log(lam5)
K5 = 3 * (lam5 - 1) * iv.log(lam5) / (4 * lam5)
peor = -mp.inf; N = 4000; a0, b0 = mp.mpf("-0.67"), -mp.mpf(2) / 3
for i in range(N):
    T = iv.mpf([a0 + (b0 - a0) * i / N, a0 + (b0 - a0) * (i + 1) / N])
    x0 = (2 + 3 * T) / (1 + iv.sqrt(1 + T * (2 + 3 * T)))   # Q(1 + θ/2) en forma estable; x0 <= 0
    cota = E05 + K5 * iv.mpf(max(abs(x0.a), abs(x0.b)))
    peor = max(peor, cota.b)
check(peor < 0, f"S2: E0(5) = {mp.nstr(E05.a, 8)}, K = {mp.nstr(K5.a, 8)}; cota <= {mp.nstr(peor, 8)} < 0 en [-0.67, -2/3] ({N} cajas)")


def mods(th):
    th = mp.mpf(th)
    F = lambda x: (x + 1) / 2 + th * (x * x - 1) / 4
    f = lambda x: (1 + th * x) / 2
    Q = lambda u: -(2 - th - 4 * u) / (1 + mp.sqrt(1 - th * (2 - th - 4 * u)))
    def E(s):
        al, be = Q(s), Q(1 - s / 2)
        return 3 * mp.quad(lambda x: mp.log(-x) * f(x), [al, be]) / (1 - 3 * s / 2) - 2 * mp.log(-al) - mp.log(-be)
    return th, F, f, Q, E


E0 = lambda l: 3 * (l * mp.log(l) - l + 1) / (l - 1) - 2 * mp.log(l)
mp.mp.dps = 30
ok_s3 = True; filas = []
for th_s in ("-0.67", "-0.668", "-0.6668", "-0.66667", "-0.6666667"):
    th, F, f, Q, E = mods(th_s)
    lo, hi = 1 + th / 2, mp.mpf(2) / 3
    # E(s) <= cota del lema en una grilla (|θ| <= 1 y c = |θ||β|)
    for k in range(1, 40):
        s = lo + (hi - lo) * mp.mpf(k) / 40
        al, be = Q(s), Q(1 - s / 2); lam = al / be
        cota = E0(lam) + 3 * abs(al) * (lam - 1) * mp.log(lam) / (4 * lam)
        ok_s3 &= E(s) <= cota + mp.mpf(10) ** -20
    a_, b_ = lo + mp.mpf(10) ** -25, hi - mp.mpf(10) ** -25
    for _ in range(110):
        m = (a_ + b_) / 2
        if E(m) > 0: a_ = m
        else: b_ = m
    s = (a_ + b_) / 2; al, be = Q(s), Q(1 - s / 2); lam = al / be
    x0 = Q(1 + th / 2)
    b = lambda x: Q(1 - F(x) / 2); db = lambda x: -f(x) / (2 * f(b(x)))
    a = lambda x: Q(2 - 2 * F(x)); da = lambda x: -2 * f(x) / f(a(x))
    xsL = [x0 + (al - x0) * mp.mpf(k) / 200 for k in range(201)]
    xsR = [be * (1 - mp.mpf(k) / 200) for k in range(201)]
    phi2 = min(b(x) + x * db(x) for x in xsL); psiL = max(2 * x * b(x) + x * x * db(x) for x in xsL)
    psiR = min(a(x) ** 2 + 2 * x * a(x) * da(x) for x in xsR)
    lb_phi2 = -abs(be) + abs(al) / (2 * (1 + abs(be)))
    ok_s3 &= lam > 5 and lam > 4 * (1 + abs(be)) and phi2 >= lb_phi2 > 0 and psiL < 0 and psiR > 0
    filas.append((th_s, lam, abs(be), phi2, psiR))
check(ok_s3, "S3: E(s) <= E0(λ) + 3|α|(λ-1)logλ/(4λ) en 39 s por θ; en s*: λ > 5 > 4(1+|β|), φ''>=cota>0, ψ_L'<0, ψ_R'>0")
for th_s, lam, be, p2, pr in filas:
    print(f"      θ = {th_s}: λ = {mp.nstr(lam, 8)}, |β| = {mp.nstr(be, 3)}, min φ'' = {mp.nstr(p2, 3)}, min ψ_R' = {mp.nstr(pr, 3)}")
lr = mp.findroot(E0, 8.5)
check(abs(lr - mp.mpf("8.5774")) < 1e-4, f"S3: raíz de E0 = {mp.nstr(lr, 10)} (límite de λ cuando θ -> -2/3)")

# ======================= T. Teorema 5.1 =======================
print("== T. Teorema 5.1, θ = (-0.99, -0.98, -0.97) ==")
mp.mp.dps = 30
TH = [mp.mpf("-0.99"), mp.mpf("-0.98"), mp.mpf("-0.97")]
Fm = lambda i, x: (x + 1) / 2 + TH[i] * (x * x - 1) / 4
fm = lambda i, x: (1 + TH[i] * x) / 2
oth = lambda i: [j for j in range(3) if j != i]


def Gm(l, r): return mp.matrix([Fm(i, l[i]) + sum(Fm(j, -r * l[j]) for j in oth(i)) - 2 for i in range(3)])
def Jm(l, r): return mp.matrix([[fm(i, l[i]) if i == j else -r * fm(j, -r * l[j]) for j in range(3)] for i in range(3)])
def Grm(l, r): return mp.matrix([sum(fm(j, -r * l[j]) * (-l[j]) for j in oth(i)) for i in range(3)])


CACHE = {}
def newton(r, l0):
    l = mp.matrix(l0)
    for _ in range(60):
        d = mp.lu_solve(Jm(l, r), Gm(l, r)); l = l - d
        if mp.norm(d) < mp.mpf(10) ** -27: break
    return l


# camino por continuación (grilla densa) para tener buenos arranques
RHO = [mp.mpf(1) - mp.mpf(k) / 2000 * mp.mpf("1.2") for k in range(2001)]   # 1 -> -0.2
PATH = []; l = mp.matrix([-1, -1, -1])
for r in RHO:
    l = newton(r, l); PATH.append(l.copy())
def L(r):
    k = min(range(len(RHO)), key=lambda k: abs(RHO[k] - r))
    return newton(r, PATH[k])
def dL(r, l): return -mp.lu_solve(Jm(l, r), Grm(l, r))


arr = np.array([[float(v) for v in p] for p in PATH]); rr = np.array([float(r) for r in RHO])
Pp = -rr * arr.prod(axis=1)
mono = np.all(np.diff(arr, axis=0) > 0) and np.all(np.diff(-rr[:, None] * arr, axis=0) < 0) and np.all(np.diff(Pp) < 0)
check(mono, "T1: en la grilla ρ = 1 ... -0.2 (2001 puntos, Newton dps 30): l_i ↑ y r_i ↓ y P ↓ al bajar ρ")


def Ip(i, v): return (v * mp.log(v) - v) / 2 - TH[i] * (v * v * mp.log(v) / 2 - v * v / 4) / 2
def Ecut(r):
    l = L(r); rr_ = [-r * l[i] for i in range(3)]
    m = sum(Fm(i, rr_[i]) - Fm(i, l[i]) for i in range(3)) / 3
    return sum(Ip(i, -l[i]) - Ip(i, -rr_[i]) for i in range(3)) / m - mp.log(r * l[0] * l[1] * l[2])


rT = mp.findroot(Ecut, (mp.mpf("-0.150101"), mp.mpf("-0.148101")), solver="anderson")
lT = L(rT); kap = rT * lT[0] * lT[1] * lT[2]; rTv = [-rT * lT[i] for i in range(3)]
mb = [Fm(i, rTv[i]) - Fm(i, lT[i]) for i in range(3)]
check(abs(rT - mp.mpf("-0.14910059717849095")) < 1e-9 and max(mb) - min(mb) < 1e-25,
      f"T1: ρ_T = {mp.nstr(rT, 15)}, κ = {mp.nstr(kap, 10)}, masa del bloque = {mp.nstr(mb[0], 10)} (igual en las 3 coordenadas)")
mp.mp.dps = 20
piezas = [rT, mp.mpf("-0.1"), 0, mp.mpf("0.3"), mp.mpf("0.6"), mp.mpf("0.85"), mp.mpf("0.97"), 1]


def integ(fun):
    return mp.quad(lambda r: fun(r, L(r)), piezas)


V = sum(integ(lambda r, l, i=i: (-r * l[0] * l[1] * l[2]) * fm(i, -r * l[i]) * (-l[i] - r * dL(r, l)[i])) for i in range(3)) - kap * mb[0]
masa = sum(1 - Fm(i, rTv[i]) for i in range(3)) + mb[0]
Ilow = [integ(lambda r, l, i=i: (-r * l[0] * l[1] * l[2]) / l[i] * (-dL(r, l)[i])) for i in range(3)]
Ihigh = [integ(lambda r, l, i=i: l[oth(i)[0]] * l[oth(i)[1]] * (-l[i] - r * dL(r, l)[i])) for i in range(3)]
Iblk = -kap * mp.log(abs(rT))
Itot = [Ilow[i] + Iblk + Ihigh[i] for i in range(3)]
g111 = Itot[0] + Itot[1]
check(abs(masa - 1) < 1e-15 and max(Itot) - min(Itot) < 1e-12,
      f"T1: masas suman 1; I_i = ∫φ_i' iguales: {[mp.nstr(v, 12) for v in Itot]}")
# dual: Σ_i E φ_i = Σ A_i + Σ_i ∫ φ_i'(x)(1 - F_i(x)) dx, con Σ A_i = 1 - I (normalización g = 0 en las patas)
Dlow = [integ(lambda r, l, i=i: (-r * l[0] * l[1] * l[2]) / l[i] * (-dL(r, l)[i]) * (1 - Fm(i, l[i]))) for i in range(3)]
Dhigh = [integ(lambda r, l, i=i: l[oth(i)[0]] * l[oth(i)[1]] * (-l[i] - r * dL(r, l)[i]) * (1 - Fm(i, -r * l[i]))) for i in range(3)]
Dblk = [mp.quad(lambda x, i=i: -kap / x * (1 - Fm(i, x)), [lT[i], rTv[i]]) for i in range(3)]
D = 1 - Itot[0] + sum(Dlow[i] + Dhigh[i] + Dblk[i] for i in range(3))
check(abs(V - D) < 1e-12 and g111 > 1,
      f"T1: primal V = {mp.nstr(V, 14)}, dual Σ Eφ_i = {mp.nstr(D, 14)}; g(1,1,1) = I_1 + I_2 = {mp.nstr(g111, 10)}")

# T2: g >= 0 en grilla con φ tabulados
rg = np.array([float(rT) + (1 - float(rT)) * k / 6000 for k in range(6001)])[::-1]   # 1 -> ρ_T
LG = []; lcur = PATH[0]
for r in rg:
    lcur = newton(mp.mpf(r), lcur); LG.append([float(v) for v in lcur])
LG = np.array(LG); PG = -rg * LG.prod(axis=1); kf = float(kap)
phis = []
for i in range(3):
    lo_x = LG[:, i]; hi_x = -rg * LG[:, i]
    # φ_i'(x) = P/x por tramos; integración por trapecios en x muy fina
    xs = np.linspace(-1, 1, 400001)
    d = np.where(xs <= lo_x[-1], np.interp(xs, lo_x, PG) / np.where(xs == 0, 1, xs),
                 np.where(xs <= hi_x[-1], -kf / np.where(xs == 0, 1, xs), np.interp(xs, hi_x[::-1], PG[::-1]) / np.where(xs == 0, 1, xs)))
    j, k = oth(i)
    d = np.where(np.abs(xs) < 1e-12, np.interp(0.0, rg[::-1], (LG[:, j] * LG[:, k])[::-1]), d)   # φ'(0) = l_j l_k en ρ = 0
    phis.append((xs, np.concatenate([[0], np.cumsum((d[1:] + d[:-1]) / 2 * np.diff(xs))])))
cst = 1 - (phis[0][1][0] + phis[1][1][0] + phis[2][1][-1])   # g(-1,-1,1) = 0
ph = lambda i, x: np.interp(x, phis[i][0], phis[i][1]) + (cst if i == 0 else 0)
G = np.linspace(-1, 1, 81)
gg = ph(0, G)[:, None, None] + ph(1, G)[None, :, None] + ph(2, G)[None, None, :] - G[:, None, None] * G[None, :, None] * G[None, None, :]
check(gg.min() > -1e-6, f"T2: min g en grilla 81³ = {gg.min():.1e} (φ tabulados; control)")

# T3: auditoría de exp12
print("== T3. auditoría del certificado de exp12 ==", flush=True)
src = open(os.path.join(AQUI, "exp12_krawczyk_ej2.py"), encoding="utf-8").read().split("# (c) corchete")[0]
ns = {"__name__": "exp12_parcial"}
import io, contextlib
with contextlib.redirect_stdout(io.StringIO()):
    exec(compile(src, "exp12_parcial", "exec"), ns)
cajas = ns["cajas"]
iv.dps = 30
THi = [iv.mpf("-0.99"), iv.mpf("-0.98"), iv.mpf("-0.97")]
Fi = lambda i, x: (x + 1) / 2 + THi[i] * (x * x - 1) / 4
fi = lambda i, x: (1 + THi[i] * x) / 2
def Gi(l, r): return [Fi(i, l[i]) + sum(Fi(j, -r * l[j]) for j in oth(i)) - 2 for i in range(3)]
def Ji(l, r): return [[fi(i, l[i]) if i == j else -r * fi(j, -r * l[j]) for j in range(3)] for i in range(3)]
def Gri(l, r): return [sum(fi(j, -r * l[j]) * (-l[j]) for j in oth(i)) for i in range(3)]
def inside(a, b): return a.a > b.a and a.b < b.b


def krawczyk(R, Lb):
    """Krawczyk propio: centro = punto medio de Lb; ¿K(Lb, R) ⊂ int Lb?"""
    m = [mp.mpf(x.mid) for x in Lb]; mi = [iv.mpf(v) for v in m]
    rm = mp.mpf(R.mid)
    Jf = mp.matrix([[float(fm(i, m[i])) if i == j else -float(rm) * float(fm(j, -rm * m[j])) for j in range(3)] for i in range(3)])
    Y = mp.inverse(Jf)
    Gc = [a + b * (R - iv.mpf(rm)) for a, b in zip(Gi(mi, iv.mpf(rm)), Gri(mi, R))]   # valor medio en ρ
    JL = Ji(Lb, R); K = []
    for i in range(3):
        v = mi[i] - sum(iv.mpf(Y[i, k]) * Gc[k] for k in range(3))
        for j in range(3):
            cc = (1 if i == j else 0) - sum(iv.mpf(Y[i, k]) * JL[k][j] for k in range(3))
            v += cc * (Lb[j] - mi[j])
        K.append(v)
    return all(inside(K[i], Lb[i]) for i in range(3)), K


def gauss_iv(Am, bv):
    Am = [row[:] for row in Am]; bv = bv[:]
    for c_ in range(3):
        for r_ in range(c_ + 1, 3):
            fct = Am[r_][c_] / Am[c_][c_]
            for k in range(c_, 3): Am[r_][k] = Am[r_][k] - fct * Am[c_][k]
            bv[r_] = bv[r_] - fct * bv[c_]
    x = [None] * 3
    for r_ in (2, 1, 0):
        x[r_] = (bv[r_] - sum(Am[r_][k] * x[k] for k in range(r_ + 1, 3))) / Am[r_][r_]
    return x


cubre = abs(cajas[0][1] - 1) < 1e-15 and all(abs(cajas[k][0] - cajas[k + 1][1]) < 1e-15 for k in range(len(cajas) - 1))
check(cubre and len(cajas) == 577, f"T3: {len(cajas)} cajas contiguas de ρ = 1 a ρ = {cajas[-1][0]:.6f}")
pegado = 0; signos = 0; cruza0 = []
for k, (ra, rb, (Lk, dl, dP)) in enumerate(cajas):
    R = iv.mpf([ra, rb])
    dli = [-v for v in gauss_iv(Ji(Lk, R), Gri(Lk, R))]
    dri = [-Lk[i] - R * dli[i] for i in range(3)]
    dPi = -(Lk[0] * Lk[1] * Lk[2]) - R * (dli[0] * Lk[1] * Lk[2] + Lk[0] * dli[1] * Lk[2] + Lk[0] * Lk[1] * dli[2])
    signos += all(v.b < 0 for v in dli) and all(v.a > 0 for v in dri) and dPi.a > 0
    if ra < 0 < rb: cruza0.append((ra, rb))
    if k + 1 < len(cajas):
        L2 = cajas[k + 1][2][0]
        H = [iv.mpf([min(Lk[i].a, L2[i].a) - mp.mpf(10) ** -14, max(Lk[i].b, L2[i].b) + mp.mpf(10) ** -14]) for i in range(3)]
        okk, _ = krawczyk(iv.mpf(ra), H)
        pegado += okk
check(signos == len(cajas), f"T3(ii): dl/dρ < 0, dr/dρ > 0, dP/dρ > 0 con Gauss propio en {signos}/{len(cajas)} cajas")
check(pegado == len(cajas) - 1, f"T3(i): Krawczyk propio en la envolvente de cajas consecutivas: {pegado}/{len(cajas)-1} uniones => camino continuo")
print(f"   T3(iii): cajas con ρ_a < 0 < ρ_b: {cruza0}")
if cruza0:
    # cota de lo que la suma (d) de exp12 omite en esas cajas: tramo bajo con ρ en [0, ρ_b] (negativo)
    om = 0
    for (ra, rb) in cruza0:
        Lk = [c3 for c3 in cajas if c3[0] == ra][0][2][0]
        R = iv.mpf([0, rb]); dli = [-v for v in gauss_iv(Ji(Lk, iv.mpf([ra, rb])), Gri(Lk, iv.mpf([ra, rb])))]
        for i in (0, 1):
            Pb = -R * Lk[0] * Lk[1] * Lk[2]
            om += (Pb / Lk[i] * (-dli[i]) * rb).a
    print(f"   T3(iii): lo omitido (negativo) en esas cajas es >= {mp.nstr(om, 6)}")


def Ip_iv(i, v): return (v * iv.log(v) - v) / 2 - THi[i] * (v * v * iv.log(v) / 2 - v * v / 4) / 2


def E_iv(rho):
    lf = L(mp.mpf(rho))
    H = [iv.mpf([float(v) - 1e-12, float(v) + 1e-12]) for v in lf]
    okk, K = krawczyk(iv.mpf(rho), H)
    assert okk
    R = iv.mpf(rho); rr_ = [-R * K[i] for i in range(3)]
    m = sum(Fi(i, rr_[i]) - Fi(i, K[i]) for i in range(3)) / 3
    return sum(Ip_iv(i, -K[i]) - Ip_iv(i, -rr_[i]) for i in range(3)) / m - iv.log(R * K[0] * K[1] * K[2])


e1, e2 = E_iv("-0.148101"), E_iv("-0.150101")
check(e1.a > 0 and e2.b < 0, f"T3(iv): E(-0.148101) ∈ [{mp.nstr(e1.a, 6)}, ...] > 0 > E(-0.150101) ∈ [..., {mp.nstr(e2.b, 6)}] (Krawczyk propio)")

print("\nRESULTADO:", "TODO OK" if ok_all else "HAY FALLAS")
