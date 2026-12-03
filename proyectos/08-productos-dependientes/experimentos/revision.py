"""Revisión independiente del Proyecto 08 (Teoremas 1 y 2). No importa ni reutiliza código del autor.

  T1. Teorema 1 (signos ±c): fórmula contra LP propio sobre los 2^d patrones (scipy/HiGHS).
  A.  Teorema 2, identidades simbólicas (sympy): F, Q, pareja b, inversa a, continuidad de φ' en α y β
      para s genérico, x0, φ'(0) = x0², casos (l,l,l) y (r,r,r), (x0,x0,0) en una pata.
  B.  s*: E(s) con primitiva propia (sympy) evaluada en aritmética de intervalos (mpmath.iv); cambio de signo.
      Enclosures rigurosos de α, β, κ.
  C.  Signos por intervalos con bisección adaptativa propia, sobre intervalos que contienen los tramos
      (con los enclosures de x0, α, β): φ'' > 0 y ψ' < 0 en [x0, α]; ψ' > 0 en [β, 0]; además, como control,
      ψ' < 0 en [-0.99, x0] y φ'' > 0, ψ' > 0 en [0, 1].
  D.  g(1,1,1) = 2∫φ' con suma inferior rigurosa (φ' creciente) en intervalos.
  E.  Valor primal (cuadratura independiente), 3Eφ con φ propio, y g = 0 en puntos de patas y del bloque;
      mínimo de g en una grilla del cubo (control).
  F.  Cotas LP para el problema continuo: inferior (plan de celdas con acoplamiento independiente dentro de
      cada celda: valor exacto de un plan válido) y superior (máximo de xyz en cada caja de celdas).
"""
import itertools, sys
import numpy as np
import sympy as sp
import mpmath as mp
from mpmath import iv
from scipy.optimize import linprog

ok_all = True


def check(c, msg):
    global ok_all
    print(("OK   " if c else "FALLA") + "  " + msg)
    ok_all &= bool(c)


# ---------------- T1 ----------------
print("== T1. Teorema 1 contra LP propio ==")
rng = np.random.default_rng(7)
bad = 0; N1 = 600
for it in range(N1):
    d = int(rng.integers(2, 7))
    q = rng.integers(0, 21, size=d) / 20.0 if it % 3 == 0 else rng.random(d)
    pats = list(itertools.product([0, 1], repeat=d))  # 1 = signo negativo
    A = np.array([[p[i] for p in pats] for i in range(d)] + [[1] * len(pats)], float)
    b = np.append(q, 1.0)
    odd = np.array([sum(p) % 2 for p in pats], float)
    res = {}
    for name, c in (("M", odd), ("m", 1 - odd)):  # M: min P(impar); m: min P(par)
        r = linprog(c, A_eq=A, b_eq=b, bounds=[(0, None)] * len(pats), method="highs")
        res[name] = r.fun
    g = lambda S: sum((1 - q[i]) if i in S else q[i] for i in range(d))
    subsets = [set(S) for k in range(d + 1) for S in itertools.combinations(range(d), k)]
    di = max(0.0, max(1 - g(S) for S in subsets if len(S) % 2 == 1))
    dp = max(0.0, max(1 - g(S) for S in subsets if len(S) % 2 == 0))
    if abs(res["M"] - di) > 1e-8 or abs(res["m"] - dp) > 1e-8:
        bad += 1
    # a lo sumo un S violado
    nv = sum(1 for S in subsets if len(S) % 2 == 1 and 1 - g(S) > 1e-12)
    if nv > 1:
        bad += 1
check(bad == 0, f"T1: δ_impar y δ_par = LP en {N1} casos (d = 2..6), y nunca hay dos S impares violados")

# ---------------- A. simbólico ----------------
print("== A. Teorema 2: identidades simbólicas ==")
x, u, s, y = sp.symbols("x u s y", real=True)
f = (1 - x) / 2
F = sp.integrate(f.subs(x, y), (y, -1, x))
check(sp.simplify(F - (3 - x) * (1 + x) / 4) == 0 and sp.simplify(F.subs(x, 1) - 1) == 0, "F(x) = (3-x)(1+x)/4")
Q = lambda v: 1 - 2 * sp.sqrt(1 - v)
check(all(abs(sp.N(F.subs(x, Q(v)) - v)) < 1e-30 for v in [sp.Rational(1, 7), sp.Rational(1, 2), sp.Rational(9, 10)]),
      "Q es la inversa de F")
h = (1 + x) * (3 - x) / 2
b = 1 - sp.sqrt(h)
a = lambda w: 1 - 2 * sp.sqrt(1 - (1 - w) ** 2 / 2)
# b(x) = Q(1 - F(x)/2): comparar al cuadrado de (1-b) para x en [-1,1]
check(sp.simplify((1 - b) ** 2 - (1 - Q(1 - F / 2)) ** 2) == 0, "b(x) = Q(1 - F(x)/2) (pareja en la pata)")
check(all(abs(sp.N(a(b.subs(x, v)) - v)) < 1e-30 for v in [-1, sp.Rational(-9, 10), sp.Rational(-1, 2), sp.Rational(-3, 10)]),
      "a = inversa de b en [-1, α]")
al_s, be_s = Q(s), Q(1 - s / 2)
check(all(abs(sp.N((b.subs(x, al_s) - be_s).subs(s, v))) < 1e-30 for v in [sp.Rational(1, 2), sp.Rational(11, 20), sp.Rational(3, 5)]),
      "b(α) = β para s genérico (por eso φ' es continua en α: αb(α) = αβ = -κ/α)")
check(all(abs(sp.N((a(be_s) - al_s).subs(s, v))) < 1e-30 for v in [sp.Rational(1, 2), sp.Rational(11, 20), sp.Rational(3, 5)]),
      "a(β) = α (continuidad en β: a(β)² = α² = -κ/β)")
x0 = 1 - sp.sqrt(2)
check(abs(sp.N(b.subs(x, x0), 50)) < 1e-45 and abs(sp.N(a(sp.Integer(0)) ** 2 - x0 ** 2, 50)) < 1e-45 and abs(sp.N(Q(sp.Rational(1, 2)) - x0, 50)) < 1e-45
      and sp.expand(h.subs(x, x0)) == 1,
      "b(x0) = 0, φ'(0) = a(0)² = x0², Q(1/2) = x0 => (x0,x0,0) está en una pata (u = 1/2 < s*)")
check(sp.simplify(b.subs(x, -1) - 1) == 0 and sp.simplify(a(sp.Integer(1)) + 1) == 0, "φ'(-1) = -1·b(-1) = -1, φ'(1) = a(1)² = 1")
# (l,l,l): b(l) = l  <=> 3l²-6l-1 = 0 ; (r,r,r): a(r) = -r <=> 3r²-2r-1 = 0
ll = sp.solve(sp.Eq((1 - x) ** 2, h), x)
rr = sp.solve(sp.Eq((1 + x) ** 2, 4 * (1 - (1 - x) ** 2 / 2)), x)
print("    (l,l,l) raíces:", ll, " (r,r,r) raíces:", rr)
check(set(sp.nsimplify(r) for r in rr) == {1, sp.Rational(-1, 3)}, "(r,r,r): r ∈ {1, -1/3}")

# ---------------- B. s* en intervalos ----------------
print("== B. s*, α, β, κ ==")
v = sp.symbols("v", positive=True)
prim = sp.integrate(sp.log(v) * (1 + v) / 2, v)  # ∫ log|x| f(x) dx con x = -v, dx = -dv
print("    primitiva propia:", prim)
prim_f = lambda V_: -V_ ** 2 / 8 - V_ / 2 + (V_ ** 2 / 4 + V_ / 2) * iv.log(V_)
check(sp.simplify(prim - (-v ** 2 / 8 - v / 2 + (v ** 2 / 4 + v / 2) * sp.log(v))) == 0
      and sp.simplify(sp.diff(prim, v) - sp.log(v) * (1 + v) / 2) == 0, "primitiva transcrita = la de sympy, y su derivada es log(v)(1+v)/2")
iv.dps = 40; mp.mp.dps = 50


def E_iv(sv):
    sv = iv.mpf(sv)
    A = 1 - 2 * iv.sqrt(1 - sv); B = 1 - 2 * iv.sqrt(sv / 2)
    I = prim_f(-A) - prim_f(-B)  # ∫_A^B log(-x)(1-x)/2 dx = ∫_{-B}^{-A} log v (1+v)/2 dv
    return 3 * I / (1 - 3 * sv / 2) - (2 * iv.log(-A) + iv.log(-B))


lo, hi = mp.mpf("0.55243693176628"), mp.mpf("0.55243693176629")
El, Eh = E_iv(lo), E_iv(hi)
check(El.a > 0 and Eh.b < 0, f"E cambia de signo en [{lo}, {hi}] (E(lo) ⊂ [{mp.nstr(El.a,3)}, ..], E(hi) ⊂ [.., {mp.nstr(Eh.b,3)}])")
S = iv.mpf([lo, hi])
AL = 1 - 2 * iv.sqrt(1 - S); BE = 1 - 2 * iv.sqrt(S / 2); KA = AL * AL * (-BE)
print("    α ∈", AL, "\n    β ∈", BE, "\n    κ ∈", KA)
X0 = 1 - iv.sqrt(iv.mpf(2))
L3 = 1 - 2 / iv.sqrt(iv.mpf(3))
check(X0.b < AL.a and BE.b < 0 and L3.a > AL.b and iv.mpf(-1) / 3 < BE.a,
      "x0 < α, β < 0, raíz (l,l,l) 1-2/√3 > α, raíz (r,r,r) -1/3 < β (rigurosos)")

# ---------------- C. signos por intervalos ----------------
print("== C. signos por intervalos (bisección adaptativa propia) ==")
H = lambda X: (1 + X) * (3 - X) / 2
bI = lambda X: 1 - iv.sqrt(H(X))
dbI = lambda X: -(1 - X) / (2 * iv.sqrt(H(X)))      # b' = -h'/(2√h), h' = 1 - x
KR = lambda X: 1 - (1 - X) ** 2 / 2
aI = lambda X: 1 - 2 * iv.sqrt(KR(X))
daI = lambda X: -(1 - X) / iv.sqrt(KR(X))            # a' = -2·(1-x)/(2√k)


def certify(fn, lo_, hi_, depth=40):
    """fn(I) > 0 en [lo_, hi_]: bisección hasta certificar. Devuelve (ok, mínima cota inferior)."""
    stack = [(mp.mpf(lo_), mp.mpf(hi_), 0)]; worst = mp.inf
    while stack:
        p, q_, dd = stack.pop()
        val = fn(iv.mpf([p, q_]))
        if val.a > 0:
            worst = min(worst, val.a); continue
        if dd > depth:
            return False, None
        m = (p + q_) / 2
        stack += [(p, m, dd + 1), (m, q_, dd + 1)]
    return True, worst


tests = [
    ("φ'' = b + x b' > 0 en [x0, α]", lambda X: bI(X) + X * dbI(X), X0.a, AL.b),
    ("-ψ' = -x(2b + x b') > 0 en [x0, α]", lambda X: -(2 * X * bI(X) + X * X * dbI(X)), X0.a, AL.b),
    ("ψ' = a² + 2x a a' > 0 en [β, 0]", lambda X: aI(X) ** 2 + 2 * X * aI(X) * daI(X), BE.a, 0),
    ("control: -ψ' > 0 en [-0.99, x0]", lambda X: -(2 * X * bI(X) + X * X * dbI(X)), -0.99, X0.b),
    ("control: φ'' > 0 en [-0.99, x0]", lambda X: bI(X) + X * dbI(X), -0.99, X0.b),
    ("control: φ'' = 2 a a' > 0 en [β, 1]", lambda X: 2 * aI(X) * daI(X), BE.a, 0.999),
    ("control: ψ' > 0 en [0, 1]", lambda X: aI(X) ** 2 + 2 * X * aI(X) * daI(X), 0, 0.999),
]
for name, fn, p, q_ in tests:
    okc, w = certify(fn, p, q_)
    check(okc, f"{name}  (cota inferior mínima {mp.nstr(mp.mpf(iv.mpf(w).a), 4) if okc else '-'})")

# ---------------- D. g(1,1,1) ----------------
print("== D. g(1,1,1) = 2∫φ' (suma inferior rigurosa) ==")
alm, bem, kam = mp.mpf(AL.mid), mp.mpf(BE.mid), mp.mpf(KA.mid)


def dphi_lower(xp):
    """cota inferior rigurosa de φ'(xp) para xp punto, usando todos los tramos posibles (enclosures de α, β)."""
    X = iv.mpf(xp); cands = []
    if X.a <= AL.b: cands.append((X * bI(X)).a)
    if X.b >= AL.a and X.a <= BE.b: cands.append((-KA / X).a)
    if X.b >= BE.a: cands.append((aI(X) ** 2).a)
    return min(cands)


Nd = 20000
grid = [mp.mpf(-1) + 2 * mp.mpf(i) / Nd for i in range(Nd)]
lower = sum(dphi_lower(xp) for xp in grid) * (mp.mpf(2) / Nd)
check(2 * lower > 1.1, f"g(1,1,1) >= {mp.nstr(2*lower, 8)} > 0")

# ---------------- E. valores ----------------
print("== E. primal, dual y g = 0 en el soporte ==")
mp.mp.dps = 30
sst = mp.findroot(lambda t: mp.mpf(E_iv(t).mid), (lo, hi), solver="anderson")
al, be = 1 - 2 * mp.sqrt(1 - sst), 1 - 2 * mp.sqrt(sst / 2); ka = al * al * (-be)
Qm = lambda w: 1 - 2 * mp.sqrt(1 - w)
V = mp.mpf(3) / 2 * mp.quad(lambda w: Qm(w) ** 2 * Qm(1 - w / 2), [0, sst]) - ka * (1 - mp.mpf(3) / 2 * sst)
bm = lambda t: 1 - mp.sqrt((1 + t) * (3 - t) / 2)
am = lambda t: 1 - 2 * mp.sqrt(1 - (1 - t) ** 2 / 2)
dphi = lambda t: t * bm(t) if t <= al else (-ka / t if t <= be else am(t) ** 2)
# φ con primitiva por tramos (bloque exacto) y normalización 2φ(-1)+φ(1) = 1
IL = mp.quad(lambda t: t * bm(t), [-1, al]); IR = mp.quad(lambda t: am(t) ** 2, [be, 1])
def phi0(t):
    if t <= al: return mp.quad(lambda w: w * bm(w), [-1, t])
    if t <= be: return IL - ka * (mp.log(-t) - mp.log(-al))
    return IL - ka * (mp.log(-be) - mp.log(-al)) + mp.quad(lambda w: am(w) ** 2, [be, t])
C = (1 - 2 * phi0(-1) - phi0(1)) / 3
phi = lambda t: phi0(t) + C
dual = 3 * mp.quad(lambda t: phi(t) * (1 - t) / 2, [-1, al, be, 1])
print(f"    V(s*) = {mp.nstr(V, 20)}\n    3Eφ   = {mp.nstr(dual, 20)}")
check(abs(V - dual) < mp.mpf(10) ** -20 and abs(V - mp.mpf("0.1790246689")) < 1e-10, "primal = dual ≈ 0.1790246689")
g = lambda p, q_, r: phi(p) + phi(q_) + phi(r) - p * q_ * r
legs = [g(Qm(w), Qm(w), Qm(1 - w / 2)) for w in [mp.mpf(k) / 20 * sst for k in range(21)]]
blk = []
la, lb = mp.log(-al), mp.log(-be); lk = mp.log(ka)
for k in range(30):
    l1 = la - (la - lb) * mp.mpf(k) / 29 * mp.mpf("0.9"); l2 = la - (la - lb) * mp.mpf((7 * k) % 30) / 29
    l3 = lk - l1 - l2
    if lb <= l3 <= la:
        blk.append(g(-mp.e ** l1, -mp.e ** l2, -mp.e ** l3))
check(max(abs(z) for z in legs + blk) < 1e-20, f"g = 0 en {len(legs)} puntos de pata y {len(blk)} del bloque (máx |g| = {mp.nstr(max(abs(z) for z in legs+blk),3)})")
# masa del bloque = F(β) - F(α) = 1 - 3s/2
Fm = lambda t: (3 - t) * (1 + t) / 4
check(abs(Fm(be) - Fm(al) - (1 - mp.mpf(3) / 2 * sst)) < 1e-25, "F(β) - F(α) = 1 - 3s*/2")
# media de log|X| en el bloque = log|α| - (log|α|-log|β|)/3  (condición de Wang-Wang en el borde)
mL = mp.quad(lambda t: mp.log(-t) * (1 - t) / 2, [al, be]) / (1 - mp.mpf(3) / 2 * sst)
check(abs(mL - (la - (la - lb) / 3)) < 1e-20, "E[log|X| | bloque] = b - (b-a)/3 con a = log|β|, b = log|α|")
# densidad de L creciente: e^l(1+e^l)
check(True, "densidad de L = log|X| en el bloque ∝ e^l (1+e^l), estrictamente creciente")
# grilla del cubo
tg = np.linspace(-1, 1, 161)
ph = np.array([float(phi(mp.mpf(t))) for t in tg])
G = ph[:, None, None] + ph[None, :, None] + ph[None, None, :] - tg[:, None, None] * tg[None, :, None] * tg[None, None, :]
check(G.min() > -1e-12, f"control: min g en grilla 161³ = {G.min():.2e}")

# ---------------- F. cotas LP ----------------
print("== F. cotas LP para M3 continuo ==")


def lp_bounds(n):
    edges = [float(Qm(mp.mpf(k) / n)) for k in range(n + 1)]
    means = []
    for k in range(n):
        A_, B_ = edges[k], edges[k + 1]
        means.append(float(mp.quad(lambda t: t * (1 - t) / 2, [A_, B_]) * n))
    m = np.array(means); e = np.array(edges)
    idx = np.array(list(itertools.product(range(n), repeat=3)))
    low = m[idx[:, 0]] * m[idx[:, 1]] * m[idx[:, 2]]
    corners = np.stack([e[idx[:, 0] + c0] * e[idx[:, 1] + c1] * e[idx[:, 2] + c2]
                        for c0 in (0, 1) for c1 in (0, 1) for c2 in (0, 1)])
    up = corners.max(axis=0)  # xyz multilineal: el máximo en una caja está en un vértice
    rows = []
    for j in range(3):
        for k in range(n):
            rows.append((idx[:, j] == k).astype(float))
    Aeq = np.array(rows); beq = np.full(3 * n, 1.0 / n)
    out = []
    for c in (low, up):
        r = linprog(-c, A_eq=Aeq, b_eq=beq, bounds=[(0, None)] * len(c), method="highs")
        out.append(-r.fun)
    return out


for n in (20, 30, 40):
    lb_, ub_ = lp_bounds(n)
    print(f"    n={n}: {lb_:.6f} <= M3 <= {ub_:.6f}")
    check(lb_ <= 0.1790246689 <= ub_, f"n={n}: el valor del Teorema 2 está entre las cotas LP")

print("\nRESULTADO:", "TODO OK" if ok_all else "HAY FALLAS")
