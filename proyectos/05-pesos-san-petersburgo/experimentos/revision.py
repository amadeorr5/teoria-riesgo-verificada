"""Revisión independiente R2 del proyecto 05 (no reutiliza sp.py ni los exp0*).

Cómputo exacto (fractions.Fraction) de la ley de S = sum_i theta_i X_i truncada en un
umbral T: se convoluciona sumando por sumando sobre la red {theta_i 2^j : j >= 1},
descartando toda suma parcial >= T (los sumandos son positivos, así que no vuelve a bajar).
Con eso, P(S < t) es exacto para todo t <= T.

Pruebas:
  A. Teorema 1: Kraft no falla; no diádicos fallan; la cota (*) vale en todo m calculado;
     el primer m que falla es <= m0.
  B. Teorema 2: fórmula exacta y m*(eps) contra el cómputo directo.
  C. Teorema 3: barrido de (k, l) chequeando la dominancia en todos los átomos < T.
  D. Teorema 4 / Conjetura 5: pares con masas de fase distintas y un par de Kraft
     que no es refinamiento en ninguna dirección.
  E. Prop. 3 de Chen-Hu-Wang-Zou: X <=_st (X1+X2)/2 en todos los átomos < T.
"""
from fractions import Fraction as F
from math import ceil, log2, floor
import itertools, random, sys

HALF = F(1, 2)


def law_trunc(thetas, T):
    """dict valor -> prob de S restringida a S < T (exacto)."""
    dist = {F(0): F(1)}
    for th in thetas:
        th = F(th)
        if th == 0:
            continue
        atoms = []
        j = 1
        while th * 2 ** j < T:
            atoms.append((th * 2 ** j, F(1, 2 ** j)))
            j += 1
        new = {}
        for v, p in dist.items():
            for a, q in atoms:
                s = v + a
                if s < T:
                    new[s] = new.get(s, 0) + p * q
        dist = new
    return dist


def p_lt(dist, t):
    return sum((p for v, p in dist.items() if v < t), F(0))


def p_le(dist, t):
    return sum((p for v, p in dist.items() if v <= t), F(0))


def ceilL(th):
    """ceil(log2(1/th)) exacto para th racional en (0,1]."""
    th = F(th)
    k = 0
    while F(1, 2 ** k) > th:
        k += 1
    return k


def d(th):
    return F(1, 2 ** ceilL(th))


def rho(th):
    return F(th) * 2 ** ceilL(th) / 2


def is_dyadic(th):
    return d(th) == F(th)


def tail_check(thetas, M):
    """Devuelve lista de (m, P(S>=2^{m+1}), 2^{-m}) para m=1..M."""
    T = F(2 ** (M + 1))
    dist = law_trunc(thetas, T)
    out = []
    for m in range(1, M + 1):
        PS = 1 - p_lt(dist, F(2 ** (m + 1)))
        out.append((m, PS, F(1, 2 ** m)))
    return out


def bound_star(thetas, m):
    th = [F(t) for t in thetas if t != 0]
    n = len(th)
    D = 1 - sum(d(t) for t in th)
    r = max(rho(t) for t in th)
    eta = (1 - r) / (n - 1)
    return F(1, 2 ** m) * (1 - D) + F(1, 4 ** m) / (2 * eta ** 2), D, eta


def m0(thetas):
    th = [F(t) for t in thetas if t != 0]
    n = len(th)
    D = 1 - sum(d(t) for t in th)
    r = max(rho(t) for t in th)
    eta = (1 - r) / (n - 1)
    c = 2 * eta ** 2 * D
    m = 1
    while F(1, 2 ** m) >= c:
        m += 1
    return m


fails = []


def report(name, ok):
    print(("OK   " if ok else "FAIL ") + name)
    if not ok:
        fails.append(name)


# ---------------------------------------------------------------- A. Teorema 1
print("== A. Teorema 1 ==")
kraft = [(1,), (HALF, HALF), (HALF, F(1, 4), F(1, 4)), (F(1, 4),) * 4,
         (HALF, F(1, 8), F(1, 8), F(1, 8), F(1, 8)),
         (F(1, 4), F(1, 4), F(1, 4), F(1, 8), F(1, 8)),
         (HALF, F(1, 4), F(1, 8), F(1, 16), F(1, 16)),
         (HALF, 0, HALF, 0)]
for th in kraft:
    M = 11 if len(th) <= 3 else 8
    res = tail_check(th, M)
    viol = [m for m, PS, b in res if PS < b]
    report(f"Kraft {tuple(str(x) for x in th)} sin violación hasta m={M}", not viol)

nondy = [
    (F(3, 4), F(1, 4)), (F(2, 3), F(1, 3)), (F(3, 5), F(2, 5)),
    (F(1, 3), F(1, 3), F(1, 3)), (F(1, 2), F(1, 3), F(1, 6)),
    (F(1, 2), F(1, 4) + F(1, 64), F(1, 4) - F(1, 64)),   # casi diádico
    (F(1, 2) + F(1, 128), F(1, 2) - F(1, 128)),          # casi diádico, n=2
    (F(1, 2) + F(1, 60), F(1, 4) + F(1, 60), F(1, 4) - F(2, 60)),
    # D chico: d=(1/2,1/4,1/8,1/16), exceso 1/16 repartido
    (F(1, 2) + F(1, 64), F(1, 4) + F(1, 64), F(1, 8) + F(1, 64), F(1, 16) + F(1, 64)),
    # muchos pesos chicos
    (F(1, 5),) * 5, (F(1, 6),) * 6,
    (F(1, 2), F(1, 8), F(1, 8), F(1, 8), F(1, 12), F(1, 24) + F(0)),
]
for th in nondy:
    assert sum(th) == 1, th
    n = len(th)
    M = {2: 13, 3: 11, 4: 9, 5: 8, 6: 7}[n]
    res = tail_check(th, M)
    viol = [m for m, PS, b in res if PS < b]
    bnd_ok = all(PS <= bound_star(th, m)[0] for m, PS, b in res)
    mm0 = m0(th)
    _, D, eta = bound_star(th, 1)
    first = viol[0] if viol else None
    report(f"no diádico {tuple(str(x) for x in th)}: D={D}, eta={float(eta):.4g}, m0={mm0}, "
           f"primer fallo={first} (M={M}), cota (*) ok={bnd_ok}",
           bnd_ok and (first is not None or mm0 > M) and (first is None or first <= mm0))
    # si m0<=M, el fallo debe darse en TODO m en [m0, M]
    if mm0 <= M:
        report(f"   falla en todo m de [m0,M]", all(m in viol for m in range(mm0, M + 1)))

# fuzz: pesos aleatorios con denominador chico, chequeo de la cota (*) y de la dicotomía
random.seed(2)
cnt = 0
for _ in range(60):
    n = random.choice([2, 3, 4])
    den = random.choice([6, 10, 12, 20, 24, 30, 48, 64, 96])
    cuts = sorted(random.sample(range(1, den), n - 1))
    parts = [b - a for a, b in zip([0] + cuts, cuts + [den])]
    th = tuple(F(p, den) for p in parts)
    M = {2: 12, 3: 10, 4: 8}[n]
    res = tail_check(th, M)
    viol = [m for m, PS, b in res if PS < b]
    dy = all(is_dyadic(t) for t in th)
    if dy:
        ok = not viol
    else:
        ok = all(PS <= bound_star(th, m)[0] for m, PS, b in res)
        mm0 = m0(th)
        if mm0 <= M:
            ok = ok and all(m in viol for m in range(mm0, M + 1))
        ok = ok and (bool(viol) or mm0 > M)
    cnt += ok
    if not ok:
        print("   fuzz FAIL", th, viol)
report(f"fuzz Teorema 1: {cnt}/60 consistentes", cnt == 60)

# ---------------------------------------------------------------- B. Teorema 2
print("== B. Teorema 2 ==")


def P_X_lt(c):
    """P(X < c) exacto."""
    s = F(0)
    j = 1
    while 2 ** j < c:
        s += F(1, 2 ** j)
        j += 1
    return s


bad = 0
tot = 0
epss = [F(1, q) for q in range(5, 40)] + [F(p, q) for q in (7, 9, 11, 13, 101, 1000) for p in range(1, q) if F(p, q) < F(1, 4)][:80] \
       + [F(1, 2 ** 10), F(1, 3 * 2 ** 12), F(1, 2 ** 9) + F(1, 2 ** 20)]
for eps in epss:
    th = (HALF + eps, HALF - eps)
    M = 13
    res = tail_check(th, M)
    first = None
    for m, PS, b in res:
        formula = F(1, 2 ** m) - F(1, 2 ** (m + 2)) * P_X_lt(eps * 2 ** (m + 3) / (1 + 2 * eps))
        tot += 1
        if formula != PS:
            bad += 1
        if PS < b and first is None:
            first = m
    mstar = 1
    while not (2 ** (mstar + 2) > 2 + 1 / eps):
        mstar += 1
    if not ((first == mstar) or (first is None and mstar > M)):
        bad += 1
        print("   m* FAIL", eps, first, mstar)
report(f"Teorema 2(b): fórmula = cómputo directo en {tot} pares (eps,m), y m* correcto", bad == 0)
mk = [(k, (lambda e: next(m for m in range(1, 60) if 2 ** (m + 2) > 2 + 1 / e))(F(1, 2 ** k))) for k in range(3, 20)]
report("eps=2^-k da m*=k-1 (k=3..19)", all(m == k - 1 for k, m in mk))
ok = True
for t in [F(1, q) for q in range(4, 30)] + [F(p, 100) for p in range(1, 26)]:
    dist = law_trunc((1 - t, t), F(4))
    ok &= (p_lt(dist, F(4)) >= F(9, 16))
report("Teorema 2(a): P(S<4) >= 9/16 para t<=1/4 (51 valores)", ok)

# ---------------------------------------------------------------- C. Teorema 3
print("== C. Teorema 3 ==")


def dominates(thA, thB, T):
    """¿S_A <=_st S_B en (0, T)?  Chequea P(S_A <= x) >= P(S_B <= x) en todos los átomos x < T.
    Devuelve (ok, primer testigo)."""
    dA = law_trunc(thA, T)
    dB = law_trunc(thB, T)
    xs = sorted(set(dA) | set(dB))
    cA = cB = F(0)
    iA = sorted(dA.items())
    iB = sorted(dB.items())
    a = b = 0
    for x in xs:
        while a < len(iA) and iA[a][0] <= x:
            cA += iA[a][1]; a += 1
        while b < len(iB) and iB[b][0] <= x:
            cB += iB[b][1]; b += 1
        if cA < cB:
            return False, x
    return True, None


ok = True
for k in range(1, 6):
    for l in range(1, 7):
        if k == l:
            continue
        r = F(l, k)
        pow2 = r.denominator == 1 and (r.numerator & (r.numerator - 1)) == 0
        # T: suficientemente grande; la convolución de l sumandos es lo caro
        T = F(2 ** {1: 13, 2: 12, 3: 10, 4: 9, 5: 8, 6: 8}[max(k, l)])
        dom, wit = dominates((F(1, k),) * k, (F(1, l),) * l, T)
        good = (dom == pow2)
        ok &= good
        print(f"   k={k} l={l} l/k pot2={pow2} domina(<T={T})={dom} testigo x={wit}")
report("Teorema 3 en k<=5, l<=6", ok)

# ---------------------------------------------------------------- D. Teorema 4 / Conj. 5
print("== D. Teorema 4 y Conjetura 5 ==")


def phase_mass(th):
    """masa por clase de fase: clave = peso reducido a [1/2,1) multiplicando por 2."""
    W = {}
    for t in th:
        t = F(t)
        if t == 0:
            continue
        u = t
        while u < HALF:
            u *= 2
        while u >= 1:
            u /= 2
        W[u] = W.get(u, 0) + t
    return W


pairs = [
    ((F(3, 4), F(1, 4)), (F(3, 8), F(3, 8), F(1, 4))),                 # refinamiento: pred. A<=B
    ((F(3, 4), F(1, 8), F(1, 8)), (F(3, 8), F(3, 8), F(1, 4))),        # cruzado: pred. ninguno
    ((HALF, F(1, 8), F(1, 8), F(1, 8), F(1, 8)), (F(1, 4), F(1, 4), F(1, 4), F(1, 8), F(1, 8))),  # Kraft no-refinamiento
    ((F(2, 3), F(1, 3)), (F(1, 3), F(1, 3), F(1, 3))),                 # misma clase (2/3 = 2*1/3): refinamiento
    ((F(3, 5), F(2, 5)), (HALF, F(1, 4), F(1, 4))),                     # fases distintas
    ((F(1, 3), F(1, 3), F(1, 3)), (HALF, HALF)),                        # fases distintas
    ((F(3, 4), F(1, 4)), (F(2, 3), F(1, 3))),                           # fases distintas
    ((F(3, 5), F(2, 5)), (F(3, 10), F(3, 10), F(2, 5))),               # refinamiento
]
for A, B in pairs:
    WA, WB = phase_mass(A), phase_mass(B)
    T = F(2 ** 9) if max(len(A), len(B)) >= 5 else F(2 ** 10)
    ab, wab = dominates(A, B, T)
    ba, wba = dominates(B, A, T)
    print(f"   A={tuple(map(str, A))} B={tuple(map(str, B))} W iguales={WA == WB} "
          f"A<=B?{ab} (x={wab})  B<=A?{ba} (x={wba})")
    if WA != WB:
        report("   Teorema 4: masas distintas => ninguno domina", not ab and not ba)

# asintótica de G: P(S>=2^s) 2^{s-1} -> G_theta(w)
def G(th, w):
    # w racional en [0,1): usamos 2^w exacto sólo para w=0; aquí w=0 y w=1/2 vía float
    return sum(float(t) * 2 ** ((w + log2(1 / float(t))) - ceil(w + log2(1 / float(t)) - 1e-12)) for t in th)


th = (F(3, 5), F(2, 5))
dist = law_trunc(th, F(2 ** 15))
for N in (8, 11, 14):
    v = float(1 - p_lt(dist, F(2 ** N))) * 2 ** (N - 1)
    print(f"   theta=(3/5,2/5) N={N}: P(S>=2^N)2^(N-1)={v:.6f}  G(0)={G(th, 0):.6f}")

# ---------------------------------------------------------------- E. CHWZ Prop 3
print("== E. X <=_st (X1+X2)/2 ==")
dom, wit = dominates((F(1),), (HALF, HALF), F(2 ** 16))
report("X <=_st (X1+X2)/2 en átomos < 2^16", dom)
dom, wit = dominates((F(1),), (F(1, 3),) * 3, F(2 ** 10))
report(f"X <=_st Xbar_3 falla (CHWZ Ej. 1), testigo x={wit}", not dom)
d3 = law_trunc((F(1, 3),) * 3, F(8))
report("P(Xbar_3 < 8) = 195/256 (CHWZ Ej. 1)", p_lt(d3, F(8)) == F(195, 256))

# ---------------------------------------------------------------- F. Conjetura 5: candidato a contraejemplo
# Red diádica en enteros (unidades de 2^-K, probabilidades como numeradores sobre 2^P): exacto y rápido.
print("== F. Conjetura 5, par de Kraft que no es refinamiento ==")


def law_int(ks, K, Tbits):
    T = 1 << (Tbits + K)
    dist = {0: 1}; P = 0
    for k in ks:
        atoms = []; j = 1
        while (1 << (j + K - k)) < T:
            atoms.append((1 << (j + K - k), j)); j += 1
        J = j - 1; new = {}
        for v, p in dist.items():
            for a, jj in atoms:
                s2 = v + a
                if s2 < T:
                    new[s2] = new.get(s2, 0) + (p << (J - jj))
        dist = new; P += J
    return dist, P


def margins(A, B, K, Tbits):
    """Primer átomo x con F_A(x) < F_B(x) (violación de A<=_st B) y, por octava,
    min (F_A - F_B)(x) * x^3."""
    dA, PA = law_int(A, K, Tbits); dB, PB = law_int(B, K, Tbits); P = max(PA, PB)
    ca = cb = 0; first = None; mins = {}
    for x in sorted(set(dA) | set(dB)):
        ca += dA.get(x, 0) << (P - PA); cb += dB.get(x, 0) << (P - PB)
        if ca < cb and first is None:
            first = F(x, 2 ** K)
        if x >= 2 << K:
            o = (x >> K).bit_length() - 1
            v = (ca - cb) / 2 ** P * (x / 2 ** K) ** 3
            if o not in mins or v < mins[o]:
                mins[o] = v
    return first, mins


A = [1, 3, 3, 3, 3]   # (1/2,1/8,1/8,1/8,1/8)
B = [2, 2, 2, 3, 3]   # (1/4,1/4,1/4,1/8,1/8): no es refinamiento de A ni al revés
TB = 15
fAB, mins = margins(A, B, 3, TB)
fBA, _ = margins(B, A, 3, TB)
print(f"   A<=B: primer testigo de violación hasta 2^{TB}: {fAB}")
print(f"   B<=A: primer testigo de violación: {fBA}")
print("   min por octava de (F_A-F_B) x^3:", {o: round(v, 4) for o, v in sorted(mins.items())})
report("Conj. 5 predice que A y B no se comparan; el cómputo da A<=_st B en todo x < 2^15 "
       "(candidato a contraejemplo de '=>')", fAB is None and fBA is not None)

print()
print("RESUMEN:", "todo OK" if not fails else f"{len(fails)} fallos: {fails}")
