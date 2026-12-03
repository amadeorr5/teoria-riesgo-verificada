"""Segunda revisión independiente (commit e8212ef) del Proyecto 07.

No usa scripts ni JSON del autor. Los pares (X, Y) se copian de TEOREMA.md (§5.1, §5.2) y, para
n = 8, del encabezado de lean/ContraejemploN8.lean. Los certificados Ψ se leen del texto de los
archivos Lean con un parser propio (es lo que hay que auditar) y se verifican en aritmética exacta
con un método distinto del del autor: factorización libre de cuadrados + conteo exacto de raíces
reales (Sturm) por trozos, en vez de Bernstein.

Partes:
  B. para cada par (n = 4 casco, n = 6, n = 8): masas, momentos, X <=_{n-wcx} Y para todo t real,
     Ψ <= 0 en todo R, signos del certificado, valor > 0; coherencia con las definiciones Lean
     (SX, SY, AX, exponentes, momentos hm_k); no vacuidad de las hipótesis.
  C. confinamiento para n par / no confinamiento para n impar (identidad exacta).
  D. búsqueda propia para n = 5 con Z no acotada por abajo (LP flotante; ver revision_2.md).
"""
import re, sys, random
from fractions import Fraction
import sympy as sp

R = sp.Rational
z, t = sp.symbols("z t", real=True)
LEAN = __file__.replace("\\", "/").rsplit("/experimentos/", 1)[0] + "/lean/"
ok_all = True


def check(cond, msg):
    global ok_all
    print(("OK   " if cond else "FALLA") + "  " + msg)
    ok_all &= bool(cond)


def vec(s):
    return [R(x) for x in s.split(",")]


# ---------------- pares ----------------
PARES = {
    "casco_n4": dict(n=4, lean="Casco.lean",
                     X=vec("0,83/1000,21/250,537/1000,7/100,113/500,0"),
                     Y=vec("1/1000,0,1207/3000,89/4500,79/150,0,113/2250")),
    "n6": dict(n=6, lean="ContraejemploN6.lean",
               X=vec("1/20,4/25,2/25,19/100,3/100,0,29/100,0,1/10,1/10"),
               Y=vec("156/11275,12851/45100,0,0,18159/56375,0,441/45100,11411/45100,0,26229/225500")),
    "n8": dict(n=8, lean="ContraejemploN8.lean",
               X=vec("1/25,1/20,13/50,1/100,0,1/10,0,1/100,51/100,0,1/50,0"),
               Y=vec("621977/22503950,1384513/11251975,3182071/33755925,214607/1285940,0,0,0,"
                     "269707/1800316,16235623/45007900,135549/1800316,0,22471/9644550")),
}


def E(p, f):
    return sum(pi * f(R(i)) for i, pi in enumerate(p) if pi != 0)


def ppos(a):
    return sp.Max(a, 0)


def nonneg_on(P, var, a, b):
    """P >= 0 en [a,b] (a,b racionales o None = infinito), exacto.
    P >= 0 sii no tiene raíces de multiplicidad impar en el interior y es >= 0 en un punto interior no raíz."""
    P = sp.Poly(P, var)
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
    # punto interior racional que no sea raíz
    if a is None and b is None:
        base = R(0)
    elif a is None:
        base = b - 1
    elif b is None:
        base = a + 1
    else:
        base = (a + b) / 2
    s = base
    k = 1
    while P.eval(s) == 0:
        s = base + R(1, 7 * k) * (1 if b is None or base + R(1, 7 * k) < b else -1)
        k += 1
    return P.eval(s) > 0


def pieces(expr_fn, var, bps):
    """Polinomios de una función lineal a trozos en partes positivas, entre quiebres ordenados."""
    out = []
    ext = [None] + sorted(set(bps)) + [None]
    for a, b in zip(ext[:-1], ext[1:]):
        mid = (a + b) / 2 if a is not None and b is not None else (b - 1 if a is None else a + 1)
        e = expr_fn(var)
        reps = {}
        for m in e.atoms(sp.Max):
            arg = [u for u in m.args if u != 0][0]
            reps[m] = arg if arg.subs(var, mid) > 0 else 0
        out.append((a, b, sp.expand(e.xreplace(reps))))
    return out


num = r"\(?(-?\d+(?:/\d+)?)(?::ℝ)?\)?"


def parse_lean(path, n):
    src = open(path, encoding="utf8").read()
    d = {}
    for name in ("SX", "SY", "AX"):
        line = re.search(rf"def {name} \(t : ℝ\) : ℝ :=\s*(.*)", src).group(1)
        d[name] = [(R(c), R(x), int(e)) for c, x, e in
                   re.findall(r"\((-?[\d/]+):ℝ\) \* pp \((\d+) - t\)\^(\d+)", line)]
    psi = re.search(r"def Psi \(z : ℝ\) : ℝ :=\s*(.*)", src).group(1)
    poly = {int(k): R(c) for c, k in re.findall(r"\((-?[\d/]+):ℝ\) \* z\^(\d+)", psi)}
    tails = [(R(c), R(tt), int(e)) for c, tt, e in
             re.findall(r"\((-?[\d/]+):ℝ\) \* pp \(z - \((-?[\d/]+):ℝ\)\)\^(\d+)", psi)]
    hm = {int(k): R(v) for k, v in re.findall(r"\(hm(\d) : ∫ z, z\^\d ∂μ = \((-?[\d/]+):ℝ\)\)", src)}
    hd = int(re.search(r"\(hd : Integrable \(fun z : ℝ => \|z\|\^(\d+)\) μ\)", src).group(1))
    low = re.search(r"\(hlow : ∀ t : ℝ, AX t ≤ ∫ z, pp \(z - t\)\^(\d+) ∂μ\)", src)
    up = re.search(r"\(hup : ∀ t : ℝ, ∫ z, pp \(z - t\)\^(\d+) ∂μ ≤ SY t\)", src)
    sorry = re.search(r"\bsorry\b|\badmit\b|native_decide|^axiom ", src, re.M)
    return d, poly, tails, hm, hd, int(low.group(1)), int(up.group(1)), sorry


def verify_pair(key, P):
    n, X, Y = P["n"], P["X"], P["Y"]
    print(f"\n===== {key} (n = {n}) =====")
    check(sum(X) == 1 and sum(Y) == 1 and min(X + Y) >= 0, "leyes de probabilidad")
    mX = [E(X, lambda x, k=k: x ** k) for k in range(n)]
    mY = [E(Y, lambda y, k=k: y ** k) for k in range(n)]
    check(all(mX[k] == mY[k] for k in range(1, n - 1)), f"momentos 1..{n-2} iguales: {mY[1:n-1]}")
    check(mX[n - 1] < mY[n - 1], f"E X^{n-1} = {mX[n-1]} < E Y^{n-1} = {mY[n-1]}")
    # orden n-wcx para todo t
    dfun = lambda tt: E(Y, lambda y: ppos(y - tt) ** (n - 1)) - E(X, lambda x: ppos(x - tt) ** (n - 1))
    supp = list(range(max(len(X), len(Y))))
    okw = all(nonneg_on(Pc, t, a, b) for a, b, Pc in pieces(dfun, t, [R(s) for s in supp]))
    check(okw, f"X <=_{{{n}-wcx}} Y: E(Y-t)+^{n-1} - E(X-t)+^{n-1} >= 0 en todo R (exacto, por trozos)")
    # Lean
    d, poly, tails, hm, hd, elow, eup, sorry = parse_lean(LEAN + P["lean"], n)
    check(sorry is None, "Lean: sin sorry/admit/native_decide/axiom")
    for name, p, e in (("SX", X, n - 1), ("SY", Y, n - 1), ("AX", X, n - 2)):
        want = sorted((pi, R(i), e) for i, pi in enumerate(p) if pi != 0)
        check(sorted(d[name]) == want, f"Lean {name}: átomos, pesos y exponente {e} coinciden con el par")
    check(hd == n - 1 and elow == n - 2 and eup == n - 1,
          f"Lean: |z|^{hd} integrable, hlow con exponente {elow}, hup con exponente {eup}")
    check(sorted(hm) == list(range(1, n)) and all(hm[k] == mY[k] for k in hm),
          f"Lean: hm1..hm{n-1} = momentos de Y (y de X para k <= {n-2})")
    # certificado
    mus = [(c, tt) for c, tt, e in tails if e == n - 2]
    nus = [(c, tt) for c, tt, e in tails if e == n - 1]
    check(len(mus) + len(nus) == len(tails), "Ψ sólo tiene colas de orden n-2 y n-1")
    check(all(c > 0 for c, _ in mus) and all(c < 0 for c, _ in nus),
          "signos: colas (z-t)+^{n-2} con coef > 0 (cotas inferiores 3-cx/(n-1)-cx), "
          "colas (z-t)+^{n-1} con coef < 0 (cotas superiores n-cx)")
    Psi = lambda zz: (sum(c * zz ** k for k, c in poly.items())
                      + sum(c * ppos(zz - tt) ** (n - 2) for c, tt in mus)
                      + sum(c * ppos(zz - tt) ** (n - 1) for c, tt in nus))
    okp = all(nonneg_on(-Pc, z, a, b) for a, b, Pc in pieces(Psi, z, [tt for _, tt, _ in tails]))
    check(okp, "Ψ <= 0 en todo R (exacto, por trozos)")
    val = (sum(c * mY[k] for k, c in poly.items())
           + sum(c * E(X, lambda x: ppos(x - tt) ** (n - 2)) for c, tt in mus)
           + sum(c * E(Y, lambda y: ppos(y - tt) ** (n - 1)) for c, tt in nus))
    check(val > 0, f"val = {val} ~ {float(val):.4g} > 0")
    print(f"  μ en t = {[str(tt) for _, tt in mus]}, ν en t = {[str(tt) for _, tt in nus]}")
    # no vacuidad: ley de Y cumple todo menos hlow; ley de X cumple hlow pero no el momento n-1
    gap = [E(Y, lambda y: ppos(y - R(s, 4)) ** (n - 2)) - E(X, lambda x: ppos(x - R(s, 4)) ** (n - 2))
           for s in range(-4, 4 * len(supp) + 4)]
    check(min(gap) < 0, "no vacuidad: μ = ley de Y cumple momentos y hup pero viola hlow en algún t")
    return mY


# autotest del verificador (controles negativos y positivos)
check(nonneg_on((z - 1) ** 2, z, None, None) and not nonneg_on((z - 1) ** 2 - R(1, 10**9), z, None, None)
      and nonneg_on((z - 1) * (2 - z), z, R(1), R(2)) and not nonneg_on((z - 1) * (2 - z), z, R(1), R(3))
      and not nonneg_on(z ** 3, z, None, R(1)) and nonneg_on(-(z - 5) ** 3, z, None, R(5)),
      "autotest de nonneg_on")

for k, P in PARES.items():
    verify_pair(k, P)
P = PARES["casco_n4"]
check(P["Y"][0] > 0 and P["Y"][6] > 0 and P["X"][0] == 0 and P["X"][6] == 0,
      "casco: min Y = 0, max Y = 6, supp X = {1..5} ⊂ [0,6]")
P = PARES["n6"]
check(P["Y"][0] > 0 and P["Y"][9] > 0, "n=6: supp X ⊂ [0,9] = [min Y, max Y]")

# ---------------- C. confinamiento ----------------
print("\n===== C. confinamiento por paridad =====")
for n in range(3, 10):
    good = True
    for zz in [R(-3), R(0), R(1, 2), R(2)]:
        for tt in [R(-1), R(0), R(1, 2), R(3)]:
            lhs = max(tt - zz, 0) ** (n - 1)
            rhs = max(zz - tt, 0) ** (n - 1) - (zz - tt) ** (n - 1) if n % 2 == 0 else \
                (zz - tt) ** (n - 1) - max(zz - tt, 0) ** (n - 1)
            good &= (lhs == rhs)
    check(good, f"n={n}: (t-z)+^{n-1} = " + ("(z-t)+^{n-1} - (z-t)^{n-1}  => E(t-Z)+^{n-1} <= E(t-Y)+^{n-1}"
                                             if n % 2 == 0 else
                                             "(z-t)^{n-1} - (z-t)+^{n-1}  => E(t-Z)+^{n-1} >= E(t-Y)+^{n-1}"))

print("\nRESULTADO EXACTO:", "TODO OK" if ok_all else "HAY FALLAS")

# ---------------- D. búsqueda propia n = 5 ----------------
if "--n5" not in sys.argv:
    sys.exit(0)
import numpy as np
from math import comb
from scipy.optimize import linprog

n = 5


def bern_rows(N, deg):
    """Filas lineales en q (ley de Y en {0..N}) y constante (de X) de los coeficientes de Bernstein de
    d(t) = E(Y-t)+^deg - E(X-t)+^deg en cada [j, j+1], j = 0..N-1 (con t = j + u, u ∈ [0,1])."""
    # (y - j - u)^deg para y >= j+1 = sum_m C(deg,m) (y-j)^(deg-m) (-u)^m ; monomios -> Bernstein
    rows = []
    for j in range(N):
        mono = np.zeros((deg + 1, N + 1))  # coef de u^m para cada y
        for y in range(j + 1, N + 1):
            for m in range(deg + 1):
                mono[m, y] = comb(deg, m) * (y - j) ** (deg - m) * (-1) ** m
        # u^m = sum_{i>=m} C(i,m)/C(deg,m) B_i
        for i in range(deg + 1):
            rows.append(sum(comb(i, m) / comb(deg, m) * mono[m] for m in range(i + 1)))
    return np.array(rows)


def search(N, trials, seed, Lz=(-10.0, -30.0, -80.0), alpha=0.3):
    rng = np.random.default_rng(seed)
    B = bern_rows(N, n - 1)
    pts = np.arange(N + 1, dtype=float)
    found = []
    global VALID
    VALID = 0
    for it in range(trials):
        p = rng.dirichlet(alpha * np.ones(N + 1))
        p = np.round(p, 4); p[p < 0] = 0; p /= p.sum()
        # Y: vértice aleatorio del poliedro {q >= 0, momentos 0..3 = X, Bernstein(d) >= 0, E Y^4 >= E X^4 + 0.05}
        Aeq = np.array([pts ** k for k in range(n - 1)]); beq = Aeq @ p
        bconst = B @ p
        Aub = np.vstack([-B, -(pts ** (n - 1))[None, :]])
        bub = np.concatenate([-bconst, [-(pts ** (n - 1)) @ p - 0.05]])
        # nota: B @ q - B @ p >= 0 en cada trozo es suficiente para d >= 0 en [0, N]; fuera, d >= 0 automático
        c = rng.normal(size=N + 1)
        r = linprog(c, A_ub=Aub, b_ub=bub, A_eq=Aeq, b_eq=beq, bounds=[(0, None)] * (N + 1), method="highs")
        if r.status != 0:
            continue
        q = np.maximum(r.x, 0)
        VALID += 1
        verdict = []
        for L in Lz:
            verdict.append(z_lp(p, q, N, L))
        if verdict[0] > 1e-7:
            found.append((it, p, q, verdict))
    return found


def z_lp(p, q, N, L, hz=0.25, ht=0.25):
    """Mínima violación máxima del sistema de Z en grilla [L, N] (Z <= max Y es forzado por n-cx).
    Filas normalizadas por su norma infinito para estabilidad numérica."""
    pts = np.arange(N + 1, dtype=float)
    zs = np.arange(L, N + 1e-9, hz); ts = np.arange(L - 1, N + 1e-9, ht)
    Aeq = [np.ones_like(zs)] + [zs ** k for k in range(1, n)]
    beq = [1.0] + [(pts ** k) @ q for k in range(1, n)]
    Aub, bub = [], []
    for tt in ts:
        r1 = -np.maximum(zs - tt, 0) ** (n - 2); b1 = -(np.maximum(pts - tt, 0) ** (n - 2)) @ p
        r2 = np.maximum(zs - tt, 0) ** (n - 1); b2 = (np.maximum(pts - tt, 0) ** (n - 1)) @ q
        for rr, bb in ((r1, b1), (r2, b2)):
            s = max(np.abs(rr).max(), 1e-12)
            Aub.append(np.append(rr / s, -1.0)); bub.append(bb / s)
    Aeq2 = []
    beq2 = []
    for rr, bb in zip(Aeq, beq):
        s = max(np.abs(rr).max(), 1e-12)
        Aeq2.append(np.append(rr / s, 0.0)); beq2.append(bb / s)
    cc = np.zeros(len(zs) + 1); cc[-1] = 1
    res = linprog(cc, A_ub=np.array(Aub), b_ub=np.array(bub), A_eq=np.array(Aeq2), b_eq=np.array(beq2),
                  bounds=[(0, None)] * (len(zs) + 1), method="highs")
    return res.fun if res.status == 0 else float("nan")


print("\n===== D0. control positivo: el mismo buscador con n = 4 =====")
n = 4
for N, seed in [(5, 11), (6, 12)]:
    f = search(N, 120, seed)
    print(f"  n=4 N={N} pares=120 Y válidas={VALID}: candidatos con L=-10: {len(f)}; "
          f"siguen infactibles con L=-80: {sum(1 for x in f if x[3][-1] > 1e-7)}")
n = 5
print("\n===== D. búsqueda n = 5 (Z no acotada por abajo) =====")
tot = 0
for N, trials, alpha, seed in [(5, 120, 0.3, 1), (6, 120, 0.3, 2), (8, 100, 0.3, 3), (6, 120, 3.0, 4),
                               (10, 60, 0.3, 5)]:
    f = search(N, trials, seed, alpha=alpha)
    tot += trials
    print(f"  N={N} alpha={alpha} pares={trials} Y válidas={VALID}: candidatos con L=-10: {len(f)}")
    for it, p, q, v in f:
        print(f"    it={it} violaciones L=-10,-30,-80: {['%.2e' % x for x in v]}")
        print(f"      X={np.round(p, 4).tolist()}\n      Y={np.round(q, 4).tolist()}")
print(f"  total pares: {tot}")

print("\n===== D2. n = 5 con Z restringida a Z >= 0 (artificial) =====")
f = search(6, 100, 21, Lz=(0.0, -1.0, -10.0))
print(f"  N=6 pares=100 Y válidas={VALID}: infactibles con Z >= 0: {len(f)}; "
      f"siguen infactibles con Z >= -1: {sum(1 for x in f if x[3][1] > 1e-7)}; "
      f"con Z >= -10: {sum(1 for x in f if x[3][2] > 1e-7)}")
