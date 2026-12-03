"""Tercera revisión independiente (commits 230bcd1 y a4f930b) del Proyecto 07.

No usa scripts ni JSON del autor. Todo exacto (sympy), salvo el LP de corroboración.
  A. Teorema 6, versión continua (d = 3, 5, 7): P, corte C^{d-1}, S = P·φ, ω = dS^{(d)}/d!,
     identidad ∫(z-t)_+^d dω = S(t), momentos de ω, D >= 0 y D(1) = 0.
  B. Versión discreta (n = 4..12): reconstrucción propia de X, Y desde la receta de TEOREMA §7,
     positividad de D en todo R, momentos, Δ = p/2, D(1) = 0, un solo átomo de X en (-inf, 1];
     comparación con el miembro n = 4 publicado; LP de Z (corroboración) para n = 4, 6.
  C. lean/FamiliaN4.lean: parser propio, coherencia con el par escalado por 2, certificado exacto.
"""
import re
import sympy as sp

R = sp.Rational
z, t = sp.symbols("z t", real=True)
LEAN = __file__.replace("\\", "/").rsplit("/experimentos/", 1)[0] + "/lean/"
ok_all = True


def check(cond, msg):
    global ok_all
    print(("OK   " if cond else "FALLA") + "  " + msg)
    ok_all &= bool(cond)


def nonneg_on(P, var, a, b):
    """P >= 0 en [a,b] (None = infinito), exacto: sin raíces de multiplicidad impar en el interior
    y positivo en un punto interior no raíz."""
    P = sp.Poly(sp.expand(P), var)
    if P.is_zero:
        return True
    _, facs = P.sqf_list()
    for f, mult in facs:
        if mult % 2 == 0 or f.degree() == 0:
            continue
        c = f.count_roots(a, b)
        if a is not None and f.eval(a) == 0:
            c -= 1
        if b is not None and f.eval(b) == 0:
            c -= 1
        if c > 0:
            return False
    base = R(0) if a is None and b is None else (b - 1 if a is None else (a + 1 if b is None else (a + b) / 2))
    s, k = base, 1
    while P.eval(s) == 0:
        s = base + R(1, 7 * k) * (1 if b is None or base + R(1, 7 * k) < b else -1)
        k += 1
    return P.eval(s) > 0


check(nonneg_on((z - 1) ** 2, z, None, None) and not nonneg_on((z - 1) ** 2 - R(1, 10**9), z, None, None)
      and nonneg_on((z - 1) * (2 - z), z, R(1), R(2)) and not nonneg_on((z - 1) * (2 - z), z, R(1), R(3)),
      "autotest nonneg_on")


def Pfun(d, p, var):
    return p * (R(1, 2) + 2 ** (d - 1) * (var - R(1, 2)) ** d - var ** d)


# ---------------- A. versión continua ----------------
print("== A. Teorema 6, construcción continua ==")
for d in (3, 5, 7):
    p = sp.Symbol("p", positive=True)
    q = 2 ** (d - 1) * p
    P = Pfun(d, p, t)
    dP = sp.diff(P, t)
    check(sp.simplify(P.subs(t, 1)) == 0 and sp.simplify(dP.subs(t, 1)) == 0, f"d={d}: P(1) = P'(1) = 0")
    P1 = sp.expand(P / p)
    dP1 = sp.diff(P1, t)
    check(nonneg_on(dP1, t, R(1), None) and nonneg_on(-dP1, t, R(1, 2), R(1)),
          f"d={d}: P' >= 0 en [1,inf), P' <= 0 en [1/2,1]  (=> P >= 0 en [1/2, inf))")
    # factor exacto: P'(t)/p = d t^{d-1}[(2-1/t)^{d-1} - 1]
    check(sp.simplify(dP1 - d * t ** (d - 1) * ((2 - 1 / t) ** (d - 1) - 1)) == 0, f"d={d}: fórmula de P'")
    # corte: I de grado 2d-1, I(0)=0, I(1)=1, I^{(j)}(0)=I^{(j)}(1)=0 para j=1..d-1
    u = sp.Symbol("u")
    I = sp.integrate(u ** (d - 1) * (1 - u) ** (d - 1), (u, 0, u)) / sp.integrate(u ** (d - 1) * (1 - u) ** (d - 1), (u, 0, 1))
    I = sp.expand(I)
    check(sp.degree(I, u) == 2 * d - 1 and I.subs(u, 0) == 0 and I.subs(u, 1) == 1 and
          all(sp.diff(I, u, j).subs(u, 0) == 0 and sp.diff(I, u, j).subs(u, 1) == 0 for j in range(1, d)),
          f"d={d}: corte I (smoothstep de grado {2*d-1}), I' = c u^(d-1)(1-u)^(d-1) >= 0")
    phi_mid = 1 - I.subs(u, t - 2)
    S_mid = sp.expand(P1 * phi_mid)  # S/p en [2,3]
    S_left = P1                       # S/p en [1,2]
    # S ∈ C^{d-1}: en 2 contra P, en 3 contra 0
    c2 = all(sp.simplify(sp.diff(S_mid, t, j).subs(t, 2) - sp.diff(S_left, t, j).subs(t, 2)) == 0 for j in range(d))
    c3 = all(sp.simplify(sp.diff(S_mid, t, j).subs(t, 3)) == 0 for j in range(d))
    check(c2 and c3, f"d={d}: S ∈ C^(d-1) (empalmes en 2 y 3)")
    check(nonneg_on(S_mid, t, R(2), R(3)), f"d={d}: S >= 0 en [2,3]")
    # ω = dS^{(d)}/d!  (d impar): densidad S^{(d+1)}/d! en (2,3) + átomos (saltos de S^{(d)})/d! en 2 y 3
    dens = sp.diff(S_mid, t, d + 1) / sp.factorial(d)
    a2 = (sp.diff(S_mid, t, d).subs(t, 2) - sp.diff(S_left, t, d).subs(t, 2)) / sp.factorial(d)
    a3 = (0 - sp.diff(S_mid, t, d).subs(t, 3)) / sp.factorial(d)

    def int_omega(f):  # ∫ f dω  (por unidad de p)
        return sp.expand(sp.integrate(f * dens.subs(t, z), (z, 2, 3)) + a2 * f.subs(z, 2) + a3 * f.subs(z, 3))

    # identidad S(t) = ∫(z-t)_+^d dω para t en [1,2] (todo z >= t) y t en [2,3] (z en (t,3])
    id12 = sp.simplify(int_omega((z - t) ** d) - S_left) == 0
    id23 = sp.simplify(sp.integrate((z - t) ** d * dens.subs(t, z), (z, t, 3)) + a3 * (3 - t) ** d - S_mid) == 0
    check(id12 and id23, f"d={d}: ∫(z-t)_+^d dω = S(t) en [1,2] y [2,3] (y 0 en [3,inf))")
    check(sp.simplify(int_omega((z - t) ** d) - P1) == 0, f"d={d}: ∫(z-t)^d dω = P(t) como polinomio")
    mk = [sp.nsimplify(int_omega(z ** k)) for k in range(d + 1)]
    want = [(1 if k == 0 else 0) - 2 ** (d - 1) * R(1, 2 ** k) for k in range(d)] + [R(1, 2) - 2 ** (d - 1) * R(1, 2 ** d)]
    check(mk == want, f"d={d}: m_k(ω)/p = 0^k - 2^(d-1) 2^-k (k<d), m_d(ω)/p = 1/2 - 2^(d-1) 2^-d")
    # Δ = q 2^-d + m_d(ω) - p 0^d = p/2 ; momentos k<d se anulan
    diffs = [2 ** (d - 1) * R(1, 2 ** k) - (1 if k == 0 else 0) + mk[k] for k in range(d + 1)]
    check(all(x == 0 for x in diffs[:d]) and diffs[d] == R(1, 2), f"d={d}: EY^k = EX^k (k<d), Δ = p/2")
    # D en (-inf, 1]: Δ + q(t-1/2)_+^d - p t_+^d
    Dl = [(None, R(0), R(1, 2)), (R(0), R(1, 2), R(1, 2) - t ** d),
          (R(1, 2), R(1), R(1, 2) + 2 ** (d - 1) * (t - R(1, 2)) ** d - t ** d)]
    check(all(nonneg_on(e, t, a, b) for a, b, e in Dl) and (R(1, 2) + 2 ** (d - 1) * R(1, 2) ** d - 1) == 0,
          f"d={d}: D >= 0 en (-inf,1] y D(1) = 0; en [1,inf) D = S >= 0")
    # identidad usada en el punto 4: (w-t)_+^d = (w-t)^d + (t-w)_+^d con d impar
    check(all(max(w - s, 0) ** d == (w - s) ** d + max(s - w, 0) ** d for w in (R(-1), R(0), R(2)) for s in (R(-2), R(0), R(1), R(3))),
          f"d={d}: (w-t)_+^d = (w-t)^d + (t-w)_+^d")
    # masa total de |ω| por unidad de p (numérica) para ver que p chico da leyes válidas
    tv = float(sp.integrate(sp.Abs(dens), (t, 2, 3)).evalf()) if d <= 3 else float(sp.Integral(sp.Abs(dens), (t, 2, 3)).evalf(20))
    tv += abs(float(a2)) + abs(float(a3))
    print(f"    |ω|(R)/p ≈ {tv:.4g}; con p <= 1/(2(2^(d-1) + |ω|/p)) = {1/(2*(2**(d-1)+tv)):.3g} las masas son válidas")

# ---------------- B. versión discreta ----------------
print("\n== B. versión discreta (receta de TEOREMA §7, reconstrucción propia) ==")


def discreto(d, p=None):
    k = [R(2 + j) for j in range(d + 1)]
    cs = sp.symbols(f"c0:{d+1}")
    eq = sp.Poly(sp.expand(Pfun(d, 1, t) - sum(c * (t - kk) ** d for c, kk in zip(cs, k))), t).all_coeffs()
    sol = sp.solve(eq, cs, dict=True)[0]
    c = [sol[ci] for ci in cs]            # por unidad de p
    w = {kk: -cc for kk, cc in zip(k, c)}  # ω/p
    neg = sum(-v for v in w.values() if v < 0)
    pos = sum(v for v in w.values() if v > 0)
    q1 = 2 ** (d - 1)
    if p is None:
        p = R(1, 2 ** sp.ceiling(sp.log(2 * max(1 + neg, q1 + pos), 2)))
    top = k[-1] + 1
    X = {R(0): p}
    Y = {R(1, 2): q1 * p}
    for kk, v in w.items():
        if v < 0:
            X[kk] = X.get(kk, 0) - v * p
        elif v > 0:
            Y[kk] = Y.get(kk, 0) + v * p
    X[top] = 1 - sum(X.values())
    Y[top] = 1 - sum(Y.values())
    return X, Y, p


def Ew(L, f):
    return sum(m * f(x) for x, m in L.items())


import numpy as np
from scipy.optimize import linprog


def z_lp(X, Y, n, hz=R(1, 8)):
    d = n - 1
    lo, hi = float(min(Y)), float(max(Y))
    zs = np.arange(lo, hi + 1e-9, float(hz)); ts = np.arange(lo - 1, hi + 1e-9, float(hz) / 2)
    sx = np.array([float(a) for a in X]); px = np.array([float(m) for m in X.values()])
    sy = np.array([float(a) for a in Y]); py = np.array([float(m) for m in Y.values()])
    Aeq = [np.ones_like(zs)] + [zs ** k for k in range(1, d + 1)]
    beq = [1.0] + [float(Ew(Y, lambda y: y ** k)) for k in range(1, d + 1)]
    Aub, bub = [], []
    for tt in ts:
        for rr, bb in ((-np.maximum(zs - tt, 0) ** (d - 1), -(np.maximum(sx - tt, 0) ** (d - 1)) @ px),
                       (np.maximum(zs - tt, 0) ** d, (np.maximum(sy - tt, 0) ** d) @ py)):
            s = max(np.abs(rr).max(), 1e-12)
            Aub.append(np.append(rr / s, -1.0)); bub.append(bb / s)
    Aeq2, beq2 = [], []
    for rr, bb in zip(Aeq, beq):
        s = np.abs(rr).max(); Aeq2.append(np.append(rr / s, 0.0)); beq2.append(bb / s)
    cc = np.zeros(len(zs) + 1); cc[-1] = 1
    r = linprog(cc, A_ub=np.array(Aub), b_ub=np.array(bub), A_eq=np.array(Aeq2), b_eq=np.array(beq2),
                bounds=[(0, None)] * (len(zs) + 1), method="highs")
    return r.fun


for n in (4, 6, 8, 10, 12):
    d = n - 1
    X, Y, p = discreto(d)
    okp = all(m >= 0 for m in list(X.values()) + list(Y.values())) and sum(X.values()) == 1 and sum(Y.values()) == 1
    mom = all(Ew(X, lambda x: x ** k) == Ew(Y, lambda y: y ** k) for k in range(1, d))
    Delta = Ew(Y, lambda y: y ** d) - Ew(X, lambda x: x ** d)
    Dfun = lambda s: Ew(Y, lambda y: sp.Max(y - s, 0) ** d) - Ew(X, lambda x: sp.Max(x - s, 0) ** d)
    bps = sorted(set(X) | set(Y))
    ext = [None] + bps + [None]
    okD = True
    for a, b in zip(ext[:-1], ext[1:]):
        mid = (a + b) / 2 if a is not None and b is not None else (b - 1 if a is None else a + 1)
        e = sum(m * (y - t) ** d for y, m in Y.items() if y > mid) - sum(m * (x - t) ** d for x, m in X.items() if x > mid)
        okD &= nonneg_on(sp.expand(e), t, a, b)
    below = [x for x, m in X.items() if x <= 1 and m > 0]
    check(okp and mom and Delta == p / 2 and okD and Dfun(R(1)) == 0 and below == [0],
          f"n={n}: leyes válidas (p = {p}), momentos 1..{d-1} iguales, Δ = p/2, D >= 0 en todo R, D(1) = 0, "
          f"X tiene un solo átomo (en 0) en (-inf,1]  |sop X|={len(X)}, |sop Y|={len(Y)}")
    if n == 4:
        Xp = {R(0): R(1, 256), R(2): R(49, 768), R(4): R(19, 256), R(6): R(659, 768)}
        Yp = {R(1, 2): R(1, 64), R(3): R(55, 512), R(5): R(29, 1536), R(6): R(659, 768)}
        X4, Y4, _ = discreto(3, R(1, 256))
        check(X4 == Xp and Y4 == Yp, "n=4: con p = 1/256 la receta reproduce exactamente el par publicado")
    if n in (4, 6):
        v = z_lp(X, Y, n)
        print(f"    LP de Z en grilla (Z en [min Y, max Y], paso 1/8): violación mínima = {v:.3e}")
        check(v > 1e-9, f"n={n}: LP de Z infactible en la grilla (corroboración)")

# ---------------- C. FamiliaN4.lean ----------------
print("\n== C. lean/FamiliaN4.lean ==")
src = open(LEAN + "FamiliaN4.lean", encoding="utf8").read()
check(re.search(r"\bsorry\b|\badmit\b|native_decide|^axiom ", src, re.M) is None, "sin sorry/admit/native_decide/axiom")
X2 = {2 * x: m for x, m in discreto(3, R(1, 256))[0].items()}
Y2 = {2 * y: m for y, m in discreto(3, R(1, 256))[1].items()}
n, d = 4, 3
for name, L, e in (("SX", X2, 3), ("SY", Y2, 3), ("AX", X2, 2)):
    line = re.search(rf"def {name} \(t : ℝ\) : ℝ :=\s*(.*)", src).group(1)
    got = sorted((R(c), R(x), int(k)) for c, x, k in re.findall(r"\((-?[\d/]+):ℝ\) \* pp \((\d+) - t\)\^(\d+)", line))
    check(got == sorted((m, x, e) for x, m in L.items()), f"{name}: átomos, pesos y exponente {e} = par n=4 escalado por 2")
hm = {int(k): R(v) for k, v in re.findall(r"\(hm(\d) : ∫ z, z\^\d ∂μ = \((-?[\d/]+):ℝ\)\)", src)}
check(sorted(hm) == [1, 2, 3] and all(hm[k] == Ew(Y2, lambda y: y ** k) for k in hm), "hm1..hm3 = momentos de Y escalada")
check(all(Ew(X2, lambda x: x ** k) == Ew(Y2, lambda y: y ** k) for k in (1, 2)) and
      Ew(X2, lambda x: x ** 3) < Ew(Y2, lambda y: y ** 3), "momentos 1,2 iguales y E X^3 < E Y^3 (escalado)")
check(re.search(r"\(hd : Integrable \(fun z : ℝ => \|z\|\^3\) μ\)", src) is not None
      and re.search(r"hlow : ∀ t : ℝ, AX t ≤ ∫ z, pp \(z - t\)\^2 ∂μ", src) is not None
      and re.search(r"hup : ∀ t : ℝ, ∫ z, pp \(z - t\)\^3 ∂μ ≤ SY t", src) is not None,
      "no_existe_Z: |z|^3 integrable, hlow (exp. 2) y hup (exp. 3) para todo t")
psi = re.search(r"def Psi \(z : ℝ\) : ℝ :=\s*(.*)", src).group(1)
poly = {int(k): R(c) for c, k in re.findall(r"\((-?[\d/]+):ℝ\) \* z\^(\d+)", psi)}
tails = [(R(c), R(tt), int(e)) for c, tt, e in re.findall(r"\((-?[\d/]+):ℝ\) \* pp \(z - \((-?[\d/]+):ℝ\)\)\^(\d+)", psi)]
mus = [(c, tt) for c, tt, e in tails if e == 2]; nus = [(c, tt) for c, tt, e in tails if e == 3]
check(len(mus) + len(nus) == len(tails) and all(c > 0 for c, _ in mus) and all(c < 0 for c, _ in nus),
      f"Ψ: colas ^2 con coef > 0 en {[str(x) for _, x in mus]}, colas ^3 con coef < 0 en {[str(x) for _, x in nus]}")
Psi = lambda zz: (sum(c * zz ** k for k, c in poly.items()) + sum(c * sp.Max(zz - tt, 0) ** 2 for c, tt in mus)
                  + sum(c * sp.Max(zz - tt, 0) ** 3 for c, tt in nus))
bps = sorted(tt for _, tt, _ in tails)
ext = [None] + bps + [None]
okp = True
for a, b in zip(ext[:-1], ext[1:]):
    mid = (a + b) / 2 if a is not None and b is not None else (b - 1 if a is None else a + 1)
    e = sum(c * z ** k for k, c in poly.items()) + sum(c * (z - tt) ** 2 for c, tt in mus if mid > tt) \
        + sum(c * (z - tt) ** 3 for c, tt in nus if mid > tt)
    okp &= nonneg_on(-sp.expand(e), z, a, b)
check(okp, "Ψ <= 0 en todo R (exacto)")
val = (sum(c * Ew(Y2, lambda y: y ** k) for k, c in poly.items())
       + sum(c * Ew(X2, lambda x: max(x - tt, 0) ** 2) for c, tt in mus)
       + sum(c * Ew(Y2, lambda y: max(y - tt, 0) ** 3) for c, tt in nus))
check(val > 0, f"val = {float(val):.4g} > 0")
gap = [Ew(Y2, lambda y: max(y - R(s, 4), 0) ** 2) - Ew(X2, lambda x: max(x - R(s, 4), 0) ** 2) for s in range(-4, 60)]
check(min(gap) < 0, "no vacuidad: la ley de Y viola hlow en algún t")

print("\nRESULTADO:", "TODO OK" if ok_all else "HAY FALLAS")
