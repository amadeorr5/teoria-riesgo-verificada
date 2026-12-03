"""Segunda revisión independiente del Proyecto 08: Teorema 3 (θ idénticas) y Corolario 4.
No importa código del autor.

  A1. Régimen A: certificación por intervalos propia, uniforme en cajas de θ ⊂ [-1, θ_c]:
      corchete de s*(θ) con E(θ, s_lo) > 0 > E(θ, s_hi), 1+θ/2 < s_lo, s_hi < 2/3, β < 0;
      φ'' > 0 y ψ_L' < 0 en [x0, α]; ψ_R' > 0 en [β, 0].  Q en forma estable (sin cancelación),
      primitiva de E derivada con sympy.
  A2. Régimen A cerca de -2/3 (no riguroso): ψ_R'(β) y |α|/|β| con alta precisión.
  B.  Régimen B: identidades exactas (sympy) y controles numéricos: primal = dual, g >= 0 en grilla,
      cotas LP.  Continuidad en -1/3 y -2/3.
  C.  Corolario 4: chequeo de la reducción a w = 1 y comparación con (24) de Blier-Wong–Chen.
Uso: python revision_2.py [--solo-B] [--extender]   (--extender: A1b, certifica hasta -2/3 - 1e-7)
"""
import sys, itertools
import numpy as np
import sympy as sp
import mpmath as mp
from mpmath import iv
from scipy.optimize import linprog

ok_all = True


def check(c, msg):
    global ok_all
    print(("OK   " if c else "FALLA") + "  " + msg, flush=True)
    ok_all &= bool(c)


# ---------------- fórmulas ----------------
th_, v_, x_ = sp.symbols("theta v x", real=True)
prim = sp.integrate(sp.log(v_) * (1 - th_ * v_) / 2, v_)
hand = (v_ * sp.log(v_) - v_) / 2 - th_ * (v_ ** 2 * sp.log(v_) / 2 - v_ ** 2 / 4) / 2
check(sp.simplify(sp.diff(hand, v_) - sp.log(v_) * (1 - th_ * v_) / 2) == 0,
      "primitiva de log(v)(1-θv)/2 (= ∫ log|x| f(x) dx con x = -v): derivada verificada con sympy")
Fs = (x_ + 1) / 2 + th_ * (x_ ** 2 - 1) / 4
check(sp.simplify(sp.diff(Fs, x_) - (1 + th_ * x_) / 2) == 0 and Fs.subs(x_, -1) == 0 and sp.simplify(Fs.subs(x_, 1) - 1) == 0,
      "F_θ(x) = (x+1)/2 + θ(x²-1)/4 es la cdf de (1+θx)/2")
uu = sp.symbols("u")
Qst = -(2 - th_ - 4 * uu) / (1 + sp.sqrt(1 - th_ * (2 - th_ - 4 * uu)))
check(all(abs(sp.N(Fs.subs(x_, Qst).subs({th_: t, uu: w}) - w, 40)) < 1e-35
          for t in (sp.Rational(-1), sp.Rational(-7, 10), sp.Rational(-2, 5)) for w in (sp.Rational(1, 10), sp.Rational(1, 2), sp.Rational(9, 10))),
      "Q estable -(2-θ-4u)/(1+√(1-θ(2-θ-4u))) invierte a F_θ")


def mk(lib):
    sqrt, log = lib.sqrt, lib.log

    def sq0(d):
        if lib is iv and d.a < 0:  # el discriminante es >= 0 para u en [0,1] (lineal en u, vale (1∓θ)² en los extremos)
            assert d.b >= 0
            d = iv.mpf([0, d.b])
        return sqrt(d)
    F = lambda th, x: (x + 1) / 2 + th * (x * x - 1) / 4
    f = lambda th, x: (1 + th * x) / 2
    Q = lambda th, u: -(2 - th - 4 * u) / (1 + sq0(1 - th * (2 - th - 4 * u)))
    b = lambda th, x: Q(th, 1 - F(th, x) / 2)
    db = lambda th, x: -f(th, x) / (2 * f(th, b(th, x)))
    a = lambda th, x: Q(th, 2 - 2 * F(th, x))
    da = lambda th, x: -2 * f(th, x) / f(th, a(th, x))
    P = lambda th, v: (v * log(v) - v) / 2 - th * (v * v * log(v) / 2 - v * v / 4) / 2

    def E(th, s):
        al, be = Q(th, s), Q(th, 1 - s / 2)
        return 3 * (P(th, -al) - P(th, -be)) / (1 - 3 * s / 2) - (2 * log(-al) + log(-be))
    return dict(F=F, f=f, Q=Q, b=b, db=db, a=a, da=da, E=E)


M = mk(mp)
I = mk(iv)


def sstar(th):
    th = mp.mpf(th)
    lo, hi = 1 + th / 2 + mp.mpf(10) ** -18, mp.mpf(2) / 3 - mp.mpf(10) ** -18
    for _ in range(90):
        m = (lo + hi) / 2
        if M["E"](th, m) > 0: lo = m
        else: hi = m
    return (lo + hi) / 2


def positive(fn, TH, lo, hi, depth=0):
    v = fn(TH, iv.mpf([lo, hi]))
    if v.a > 0: return True
    if depth > 24: return False
    m = (lo + hi) / 2
    return positive(fn, TH, lo, m, depth + 1) and positive(fn, TH, m, hi, depth + 1)


phi2 = lambda TH, X: I["b"](TH, X) + X * I["db"](TH, X)
mpsiL = lambda TH, X: -(2 * X * I["b"](TH, X) + X * X * I["db"](TH, X))
psiR = lambda TH, X: I["a"](TH, X) ** 2 + 2 * X * I["a"](TH, X) * I["da"](TH, X)


def certify_box(t1, t2):
    TH = iv.mpf([t1, t2])
    s1, s2 = sstar(t1), sstar(t2)
    marg = max(abs(s1 - s2), mp.mpf(10) ** -9)
    slo, shi = min(s1, s2) - marg, max(s1, s2) + marg
    if not (slo > 1 + t2 / 2 and shi < mp.mpf(2) / 3):
        return False
    # E en subcajas de θ (E es muy sensible a θ y el intervalo de la caja entera es demasiado ancho)
    def signs_ok(u1, u2, depth=0):
        T = iv.mpf([u1, u2])
        if I["E"](T, slo).a > 0 and I["E"](T, shi).b < 0: return True
        if depth > 10: return False
        um = (u1 + u2) / 2
        return signs_ok(u1, um, depth + 1) and signs_ok(um, u2, depth + 1)
    if not signs_ok(t1, t2):
        return False
    if not (I["Q"](TH, 1 - slo / 2).b < 0):  # β < 0
        return False
    x0lo = I["Q"](TH, 1 + TH / 2).a
    alhi = I["Q"](TH, shi).b
    belo = I["Q"](TH, 1 - shi / 2).a
    return positive(phi2, TH, x0lo, alhi) and positive(mpsiL, TH, x0lo, alhi) and positive(psiR, TH, belo, mp.mpf(0))


if "--solo-B" not in sys.argv:
    print("== A1. régimen A: certificación propia por intervalos ==", flush=True)
    iv.dps = 30; mp.mp.dps = 30
    TC = mp.mpf("-0.66686")
    t = mp.mpf(-1); w = mp.mpf("0.004"); boxes = 0; stop = None
    while t < TC:
        t2 = min(t + w, TC)
        if certify_box(t, t2):
            t = t2; boxes += 1; w = min(w * 2, mp.mpf("0.004"))
            if boxes % 25 == 0: print(f"    certificado hasta θ = {mp.nstr(t, 8)} ({boxes} cajas)", flush=True)
        else:
            w /= 2
            if w < mp.mpf("1e-7"):
                stop = t; break
    if stop is None:
        check(True, f"régimen A certificado con código propio en [-1, {TC}] ({boxes} cajas)")
    else:
        check(False, f"régimen A: mi certificación se detiene en θ = {mp.nstr(stop, 10)} ({boxes} cajas)")

    if "--extender" in sys.argv:
        print("== A1b. extensión hacia -2/3 (dps 40) ==", flush=True)
        iv.dps = 40; mp.mp.dps = 40
        t = TC; TE = -mp.mpf(2) / 3 - mp.mpf("1e-7"); w = mp.mpf("1e-5"); nb = 0; stop = None
        while t < TE:
            t2 = min(t + w, TE)
            if certify_box(t, t2):
                t = t2; nb += 1; w = min(w * 2, mp.mpf("1e-5"))
            else:
                w /= 2
                if w < mp.mpf("1e-10"):
                    stop = t; break
        check(stop is None, f"régimen A extendido: certificado en [{TC}, {mp.nstr(t, 12)}] ({nb} cajas)")
    print("== A2. cerca de θ = -2/3 (alta precisión, no riguroso) ==")
    mp.mp.dps = 40
    for th in ["-0.7", "-0.67", "-0.6669", "-0.66686", "-0.6668", "-0.6667", "-0.666667"]:
        s = sstar(th); thm = mp.mpf(th)
        al, be = M["Q"](thm, s), M["Q"](thm, 1 - s / 2)
        pr = lambda X: M["a"](thm, X) ** 2 + 2 * X * M["a"](thm, X) * M["da"](thm, X)
        mn = min(pr(be * (1 - mp.mpf(k) / 400)) for k in range(401))
        print(f"    θ = {th}: α/β = {mp.nstr(al/be, 6)}, min ψ_R' en [β,0] / α² = {mp.nstr(mn/al**2, 6)}")

# ---------------- B ----------------
print("== B. régimen B ==", flush=True)
mp.mp.dps = 30
r = sp.symbols("r")
quad = 3 * th_ * r ** 2 + 2 * r - (2 + 3 * th_)
check(sp.simplify(quad.subs(r, 1)) == 0 and sp.simplify(quad.subs(r, 2 / (3 * sp.Abs(th_)) - 1).subs(th_, -sp.Rational(1, 2))) == 0
      and sp.simplify(sp.expand(4 * (2 * Fs.subs(x_, r) + Fs.subs(x_, -r) - 2)) - quad) == 0,
      "3θr²+2r-(2+3θ) = 4(2F(r)+F(-r)-2), raíces 1 y β = 2/(3|θ|) - 1")
ws, tt = sp.symbols("w t", positive=True)
check(sp.simplify((1 + tt * (2 / (3 * tt) - 1)) / 2 - (sp.Rational(5, 3) - tt) / 2) == 0,
      "q(β) = (1+|θ|β)/2 = (5/3-|θ|)/2 <= 2/3 sii |θ| >= 1/3")
check(sp.simplify(sp.integrate(ws ** 3 * ((1 + th_ * ws) / 2 + (1 - th_ * ws) / 2), (ws, 0, sp.Symbol("B", positive=True)))
                  - sp.Symbol("B", positive=True) ** 4 / 4) == 0, "aporte del bloque ∫_{-β}^{β}|x|³f = β⁴/4")


def regimeB(th):
    th = mp.mpf(th); be = 2 / (3 * abs(th)) - 1; s = M["F"](th, -be)
    Q = lambda u: M["Q"](th, u)
    V = mp.mpf(3) / 2 * mp.quad(lambda u: Q(u) ** 2 * Q(1 - u / 2), [0, s]) + be ** 4 / 4
    b = lambda x: M["b"](th, x); a = lambda x: M["a"](th, x)
    dphi = lambda x: x * b(x) if x <= -be else (x * abs(x) if x <= be else a(x) ** 2)
    IL = mp.quad(lambda w: w * b(w), [-1, -be])
    def phi0(x):
        if x <= -be: return mp.quad(lambda w: w * b(w), [-1, x])
        if x <= be: return IL + (abs(x) ** 3 - be ** 3) / 3  # primitiva de x|x| es |x|³/3
        return IL + mp.quad(lambda w: a(w) ** 2, [be, x])
    # normalización: g(-β,-β,β) = 0  <=> 2φ(-β)+φ(β) = β³
    C = (be ** 3 - 2 * phi0(-be) - phi0(be)) / 3
    phi = lambda x: phi0(x) + C
    f = lambda x: (1 + th * x) / 2
    D = 3 * mp.quad(lambda x: phi(x) * f(x), [-1, -be, be, 1])
    return V, D, phi, be, s, b, a


for th in ("-0.6", "-0.5", "-0.4"):
    V, D, phi, be, s, b, a = regimeB(th)
    tg = np.linspace(-1, 1, 121)
    ph = np.array([float(phi(mp.mpf(z))) for z in tg])
    G = ph[:, None, None] + ph[None, :, None] + ph[None, None, :] - tg[:, None, None] * tg[None, :, None] * tg[None, None, :]
    cont = abs(b(-be) - be) + abs(a(be) + be)
    check(abs(V - D) < 1e-9 and G.min() > -1e-12 and cont < 1e-25,
          f"θ = {th}: β = {mp.nstr(be,8)}, s = {mp.nstr(s,8)}, primal V = {mp.nstr(V,12)}, |V - 3Eφ| = {mp.nstr(abs(V-D),2)} (cuadratura anidada); min g en grilla 121³ = {G.min():.1e}; b(-β)=β, a(β)=-β")
    if th == "-0.5":
        check(abs(V - mp.mpf("0.2490618")) < 1e-7, "θ = -0.5: V ≈ 0.2490618 (TEOREMA)")
Vb, _, _, _, _, _, _ = regimeB(-mp.mpf(1) / 3)
check(abs(Vb - mp.mpf(1) / 4) < 1e-25, "continuidad en θ = -1/3: (B) da 1/4 = (C)")
# θ = -2/3: B con β = 0 (patas puras hasta s = 2/3) contra A con s* -> 2/3
V23, _, _, be23, s23, _, _ = regimeB(-mp.mpf(2) / 3)
thA = mp.mpf("-0.6666667"); sA = sstar(thA); alA, beA = M["Q"](thA, sA), M["Q"](thA, 1 - sA / 2)
VA = mp.mpf(3) / 2 * mp.quad(lambda u: M["Q"](thA, u) ** 2 * M["Q"](thA, 1 - u / 2), [0, sA]) - alA ** 2 * abs(beA) * (1 - mp.mpf(3) / 2 * sA)
check(be23 == 0 and abs(s23 - mp.mpf(2) / 3) < 1e-25 and abs(VA - V23) < 1e-5,
      f"continuidad en θ = -2/3: (B) = patas puras, s = 2/3, V = {mp.nstr(V23,10)}; (A) en θ = -0.6666667 da {mp.nstr(VA,10)}")


def lp_lower(th, n):
    th = mp.mpf(th)
    edges = [M["Q"](th, mp.mpf(k) / n) for k in range(n + 1)]
    m = np.array([float(mp.quad(lambda z: z * (1 + th * z) / 2, [edges[k], edges[k + 1]]) * n) for k in range(n)])
    idx = np.array(list(itertools.product(range(n), repeat=3)))
    c = m[idx[:, 0]] * m[idx[:, 1]] * m[idx[:, 2]]
    Aeq = np.array([(idx[:, j] == k).astype(float) for j in range(3) for k in range(n)])
    rr = linprog(-c, A_eq=Aeq, b_eq=np.full(3 * n, 1.0 / n), bounds=[(0, None)] * len(c), method="highs")
    return -rr.fun


for th, val in (("-0.5", regimeB("-0.5")[0]), ("-0.9", None)):
    lb = lp_lower(th, 36)
    if val is not None:
        check(lb <= float(val) + 1e-12, f"θ = {th}: cota LP inferior (n=36, plan válido) {lb:.6f} <= {float(val):.7f}")
    else:
        sA = sstar(mp.mpf(th)); thm = mp.mpf(th); al, be = M["Q"](thm, sA), M["Q"](thm, 1 - sA / 2)
        VA = mp.mpf(3) / 2 * mp.quad(lambda u: M["Q"](thm, u) ** 2 * M["Q"](thm, 1 - u / 2), [0, sA]) - al ** 2 * abs(be) * (1 - mp.mpf(3) / 2 * sA)
        check(lb <= float(VA) + 1e-12 and abs(VA - mp.mpf("0.204135")) < 1e-6,
              f"θ = -0.9: (A) da {mp.nstr(VA,8)} (TEOREMA 0,204135); cota LP inferior {lb:.6f} <= ese valor")

# ---------------- C. Corolario 4 ----------------
print("== C. Corolario 4 ==")
rng = np.random.default_rng(3)
bad = 0
for _ in range(4000):
    th3 = rng.uniform(-1, 1, 3)
    cond = th3.sum() >= -1 and all(th3[j] + th3[k] - th3[i] <= 1 for i, j, k in ((0, 1, 2), (1, 0, 2), (2, 0, 1)))
    # factibilidad de paridad par en una grilla de w (Teorema 1 con d = 3: g(S) >= 1 para |S| impar)
    feas = True
    for w in np.linspace(0, 1, 101):
        q = (1 - th3 * w) / 2
        gs = [sum((1 - q[i]) if i in S else q[i] for i in range(3)) for S in ({0}, {1}, {2}, {0, 1, 2})]
        feas &= min(gs) >= 1 - 1e-12
    bad += (cond != feas)
check(bad == 0, "Cor. 4: la condición en w = 1 coincide con la factibilidad par en toda la grilla de w (4000 θ al azar)")
check(abs(0.99 + 0 + 0.99) > 1 and -0.99 - 0.98 - 0.97 < -1, "los ejemplos del paper violan la condición")

print("\nRESULTADO:", "TODO OK" if ok_all else "HAY FALLAS")
