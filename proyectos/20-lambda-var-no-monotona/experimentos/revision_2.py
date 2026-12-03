"""Revisión independiente, ronda 2, del Proyecto 20: CARACTERIZACION.md (Teorema 2, Lemas A y B, Corolario 3).
No importa código del proyecto. Todo en racionales exactos (Fraction); ±inf como float.

Modelo: Ω finito (3 o 4 puntos, subconjuntos como máscaras de bits). Las familias {A_x} son constantes por
"celdas" de la recta: (-inf,0), {0}, (0,1), {1}, ..., {K-1}, (K-1, inf). Así S_E es una unión finita de celdas y
ρ_A(X) = inf{x : {X>x} ∈ A_x} se calcula exacto. Cada A_x es un downset (∅ adentro, cerrado por subconjuntos) y,
salvo que se diga, Ω ∉ A_x (N2).

  1. Lema A: ρ_A = ρ_{A*} (A* desde la regla de celdas para S*), y A* cumple downset, (N1), (N2).
  2. Lema B: ρ(x + k·1_E) = min(inf(S_E ∩ [x,x+k)), x+k), y x ∈ S*_E ⟺ ρ(x+k1_E) = x para todo k.
  3. Teorema 2, 3 ⇒ 1: si los S*_E son cadena, la (w, Λ) construida es capacidad, Λ ∈ (0,1) y ΛVaR^w = ρ_A.
  4. Teorema 2, iff por fuerza bruta sin usar Lemas A/B: Ω de 3 puntos, K = 1 (3 celdas), las 18^3 familias.
     "Representable con Λ constante por celdas" ⟺ la firma de ρ (sobre 4^3 X de prueba) coincide con la de una
     familia de ΛVaR (downsets de celdas totalmente ordenados, w real creciente cualquiera). Se compara con
     "los S*_E son cadena".
  5. Teorema 2, 2 ⇒ 3 al azar: ΛVaR^w con w: 2^Ω → ℝ creciente cualquiera (w(∅) puede ser > Λ) y Λ: ℝ → ℝ
     constante por celdas, con ρ(c) = c: los S*_E leídos SOLO con ρ vía el Lema B están anidados.
  6. Corolario 3: S_E = ∪ (L¹_{w1(E1)} + L²_{w2(E2)}) contra pertenencia directa (búsqueda de y1 en grilla),
     dos agentes, Ω de 3 puntos, Λ_i constantes por celdas. Monótonas en el mismo sentido ⇒ cadena siempre.
  7. Ejemplo de 4 puntos (lean/VarianteFinita.lean): S_A y S_B, S* = S, no anidados.
Uso: python revision_2.py"""
import itertools, random
from fractions import Fraction as Fr

random.seed(202)
INF = float("inf")
ok_all = True
def check(c, msg):
    global ok_all
    print(("OK   " if c else "FALLA") + "  " + msg, flush=True); ok_all &= bool(c)

# ---------------- celdas ----------------
def cells(K):
    """lista de intervalos (a, b, a_cerrado, b_cerrado) de las 2K+1 celdas."""
    out = [(-INF, Fr(0), False, False)]
    for i in range(K):
        out.append((Fr(i), Fr(i), True, True))
        out.append((Fr(i), Fr(i + 1) if i < K - 1 else INF, False, False))
    return out

def cell_of(x, K):
    if x < 0: return 0
    if x > K - 1: return 2 * K
    if x == int(x): return 2 * int(x) + 1
    return 2 * int(x) + 2

def inf_in(S, lo, hi):
    """inf de (unión de intervalos S) ∩ [lo, hi); None si vacío."""
    best = None
    for a, b, ac, bc in S:
        L_, R_ = max(a, lo), min(b, hi)
        if L_ < R_:
            # [lo,hi) ∩ intervalo tiene interior: el inf es L_ (aunque L_ = a sea abierto, es un ínfimo)
            pass
        elif L_ == R_ and L_ < hi and (L_ > a or ac) and (L_ < b or bc):
            pass
        else:
            continue
        best = L_ if best is None else min(best, L_)
    return best

def rho_from_sets(X, Sof, n):
    """ρ(X) = inf{x : {X>x} ∈ A_x}, con Sof(E) = lista de intervalos de S_E. X: tupla de valores."""
    full = (1 << n) - 1
    vals = sorted(set(X))
    tramos = [(-INF, vals[0], full)]
    for j, v in enumerate(vals):
        E = sum(1 << i for i in range(n) if X[i] > v)
        tramos.append((v, vals[j + 1] if j + 1 < len(vals) else INF, E))
    best = INF
    for lo, hi, E in tramos:
        m = inf_in(Sof(E), lo, hi)
        if m is not None: best = min(best, m)
    return best

def subsets(E):
    s = E
    while True:
        yield s
        if s == 0: break
        s = (s - 1) & E

def downsets(n):
    """todos los downsets de 2^[n] que contienen ∅ y NO contienen Ω."""
    full = (1 << n) - 1; N = 1 << n
    out = []
    for bits in range(1 << N):
        D = {E for E in range(N) if bits >> E & 1}
        if 0 not in D or full in D: continue
        if all(s in D for E in D for s in subsets(E)): out.append(frozenset(D))
    return out

def S_cells(fam, E):
    return frozenset(c for c, D in enumerate(fam) if E in D)

def star_cells(Sc, K):
    """regla de celdas para S*: un punto {i} entra si está en S o si (i, i+1) está en S; las celdas abiertas igual."""
    out = set(Sc)
    for i in range(K):
        if 2 * i + 2 in Sc: out.add(2 * i + 1)
    return frozenset(out)

def as_intervals(Sc, K):
    C = cells(K); return [C[c] for c in sorted(Sc)]

def test_X(n, K, vals=None):
    if vals is None:
        vals = sorted({Fr(-1), Fr(K + 1)} | {Fr(i) for i in range(K)} | {Fr(2 * i + 1, 2) for i in range(K)}
                      | {Fr(4 * i + 1, 4) for i in range(K)})
    return list(itertools.product(vals, repeat=n))

def rand_fam(DS, K, p_chain=0.0):
    return [random.choice(DS) for _ in range(2 * K + 1)]

def chain(sets_):
    L = list(set(sets_))
    return all(a <= b or b <= a for a in L for b in L)

# ---------------- 1-3: Lemas A, B y construcción 3 ⇒ 1 ----------------
def run_ABC(n, K, trials, nX):
    DS = downsets(n); full = (1 << n) - 1; N = 1 << n
    Xs = test_X(n, K)
    reps = sorted({Fr(-1, 2), Fr(K) - Fr(1, 2) + 1} | {Fr(i) for i in range(K)} | {Fr(2 * i + 1, 2) for i in range(K)}
                  | {Fr(8 * i + 7, 8) for i in range(K - 1)})
    ks = [Fr(1, 1000), Fr(1, 3), Fr(1), Fr(5, 2), Fr(2 * K + 3)]
    badA = badB = badC = 0; nchain = 0; nnot = 0
    for _ in range(trials):
        fam = rand_fam(DS, K)
        S = {E: S_cells(fam, E) for E in range(N)}
        Ss = {E: star_cells(S[E], K) for E in range(N)}
        famS = [frozenset(E for E in range(N) if c in Ss[E]) for c in range(2 * K + 1)]
        # A* es familia de downsets con N1, N2
        if not all(0 in D and full not in D and all(s in D for E in D for s in subsets(E)) for D in famS): badA += 1
        f1 = lambda E: as_intervals(S[E], K); f2 = lambda E: as_intervals(Ss[E], K)
        for X in random.sample(Xs, min(nX, len(Xs))):
            if rho_from_sets(X, f1, n) != rho_from_sets(X, f2, n): badA += 1
        # Lema B
        for E in range(N):
            for x in reps:
                allk = True
                for k in ks:
                    X = tuple(x + k if E >> i & 1 else x for i in range(n))
                    r = rho_from_sets(X, f1, n)
                    m = inf_in(f1(E), x, x + k)
                    if r != (x + k if m is None else min(m, x + k)): badB += 1
                    allk &= (r == x)
                if allk != (cell_of(x, K) in Ss[E]): badB += 1
        # 3 ⇒ 1
        if chain(Ss.values()):
            nchain += 1
            Cs = sorted(set(Ss.values()), key=len, reverse=True)       # C_0 = ℝ ⊋ ... ⊋ C_m = ∅
            m = len(Cs) - 1
            ok = Cs[0] == frozenset(range(2 * K + 1)) and Cs[-1] == frozenset() and m >= 1
            w = {E: Fr(Cs.index(Ss[E]), m) for E in range(N)}
            Lam = []
            for c in range(2 * K + 1):
                lv = max(k for k in range(m + 1) if c in Cs[k])
                Lam.append(Fr(lv, m) if lv >= 1 else Fr(1, 2 * m))
            ok &= w[0] == 0 and w[full] == 1 and all(w[s] <= w[E] for E in range(N) for s in subsets(E))
            ok &= all(0 < l < 1 for l in Lam)
            # ΛVaR^w desde la definición: inf{x : w({X>x}) ≤ Λ(x)}
            fL = lambda E: as_intervals({c for c in range(2 * K + 1) if w[E] <= Lam[c]}, K)
            for X in Xs[:: max(1, len(Xs) // nX)]:
                ok &= rho_from_sets(X, fL, n) == rho_from_sets(X, f1, n)
            badC += not ok
        else:
            nnot += 1
    return badA, badB, badC, nchain, nnot

for n, K, T, nX in ((3, 2, 400, 120), (3, 3, 300, 120), (4, 2, 300, 150)):
    a, b, c, nc, nn = run_ABC(n, K, T, nX)
    check(a == 0, f"Lema A (Ω de {n} puntos, K={K}, {T} familias al azar): ρ_A = ρ_A* y A* downsets con N1, N2")
    check(b == 0, f"Lema B (ídem): fórmula de ρ(x+k1_E) y x ∈ S*_E ⟺ ρ(x+k1_E) = x ∀k")
    check(c == 0, f"3 ⇒ 1 (ídem): en {nc} familias con S* en cadena, w capacidad, Λ ∈ (0,1) y ΛVaR^w = ρ_A; "
                  f"{nn} familias sin cadena")

# ---------------- 4: iff por fuerza bruta, sin Lemas A/B ----------------
def run_exhaustive(n, K):
    DS = downsets(n); N = 1 << n
    Xs = test_X(n, K, vals=[Fr(-1), Fr(0), Fr(1, 2), Fr(1)] if K == 1 else None)
    sig_of = {}
    fams = list(itertools.product(DS, repeat=2 * K + 1))
    for fam in fams:
        S = {E: as_intervals(S_cells(fam, E), K) for E in range(N)}
        sig_of[fam] = tuple(rho_from_sets(X, lambda E: S[E], n) for X in Xs)
    R = {sig_of[f] for f in fams if chain(f)}           # familias de ΛVaR^w con Λ constante por celdas
    bad = 0; cnt = [0, 0]
    for fam in fams:
        Ss = [star_cells(S_cells(fam, E), K) for E in range(N)]
        c = chain(Ss); rep = sig_of[fam] in R
        cnt[c] += 1
        if c != rep: bad += 1
    return len(fams), bad, cnt

nf, bad, cnt = run_exhaustive(3, 1)
check(bad == 0, f"iff exhaustivo (Ω de 3 puntos, 3 celdas, {nf} familias con N2): 'S* en cadena' ⟺ 'ρ coincide "
                f"con una ΛVaR^w de Λ por celdas' — {cnt[1]} representables, {cnt[0]} no")

# ---------------- 5: 2 ⇒ 3 con ΛVaR^w generales ----------------
def run_2to3(n, K, trials):
    N = 1 << n; full = N - 1
    reps = sorted({Fr(-1, 2), Fr(K) + Fr(1, 2)} | {Fr(i) for i in range(K)} | {Fr(2 * i + 1, 2) for i in range(K)})
    ks = [Fr(1, 1000), Fr(1, 3), Fr(1), Fr(2 * K + 3)]
    bad = used = 0
    for _ in range(trials):
        # w: 2^Ω → ℝ creciente, sin normalizar (w(∅) puede ser > algún Λ); Λ: celdas → ℝ
        base = {E: random.randint(-3, 6) for E in range(N)}
        w = {E: max(base[s] for s in subsets(E)) for E in range(N)}
        Lam = [random.randint(-3, 6) for _ in range(2 * K + 1)]
        f = lambda E: as_intervals({c for c in range(2 * K + 1) if w[E] <= Lam[c]}, K)
        consts = [Fr(-2)] + reps + [Fr(K + 2)]
        if any(rho_from_sets((c,) * n, f, n) != c for c in consts): continue    # (N2) ⟺ ρ(c) = c
        if any(w[full] <= l for l in Lam): bad += 1                             # (N2) debe forzar S'_Ω = ∅
        used += 1
        # S*_E leídos sólo de ρ (Lema B), en los representantes de celda
        Sst = {}
        for E in range(N):
            Sst[E] = frozenset(cell_of(x, K) for x in reps
                               if all(rho_from_sets(tuple(x + k if E >> i & 1 else x for i in range(n)), f, n) == x
                                      for k in ks))
        if not chain(Sst.values()): bad += 1
    return used, bad

for n, K in ((3, 2), (4, 2)):
    used, bad = run_2to3(n, K, 1500)
    check(bad == 0 and used > 100, f"2 ⇒ 3 (Ω de {n} puntos): {used} ΛVaR^w con w real creciente y Λ real que "
                                   f"cumplen ρ(c)=c; S'_Ω = ∅ y S* (leídos de ρ) anidados en todas")

# ---------------- 6: Corolario 3 ----------------
def level_set(Lam, u, K):
    return [cells(K)[c] for c in range(2 * K + 1) if Lam[c] >= u]

def mink(I, J):
    return [(a[0] + b[0], a[1] + b[1], a[2] and b[2], a[3] and b[3]) for a in I for b in J]

def inside(x, S):
    return any((a < x or (a == x and ac)) and (x < b or (x == b and bc)) for a, b, ac, bc in S)

def lam_at(Lam, y, K): return Lam[cell_of(y, K)]

def S_formula(E, w1, w2, L1, L2, K):
    out = []
    for E1 in subsets(E):
        for E2 in subsets(E):
            if E1 | E2 == E:
                out += mink(level_set(L1, w1[E1], K), level_set(L2, w2[E2], K))
    return out

def rand_cap(n, vals):
    N = 1 << n; full = N - 1
    base = {E: random.choice(vals) for E in range(N)}
    w = {E: max(base[s] for s in subsets(E)) for E in range(N)}
    w[0] = Fr(0); w[full] = Fr(1)
    for E in range(N):
        if E not in (0, full): w[E] = max(w[s] for s in subsets(E))
    return w

def star_member(x, S):
    """x ∈ S* ⟺ x ∈ S o (x, x+ε) ⊆ S para ε chico (S unión finita de intervalos)."""
    return inside(x, S) or any(a <= x < b for a, b, ac, bc in S)

def run_cor(n, K, trials, mode):
    N = 1 << n; full = N - 1
    LV = [Fr(1, 10), Fr(1, 5), Fr(3, 10), Fr(1, 2), Fr(7, 10)]
    WV = [Fr(k, 10) for k in range(0, 11)]
    xs = [Fr(j, 4) for j in range(-8, 4 * (2 * K) + 8)]
    y1s = [Fr(j, 8) for j in range(-8 * (2 * K + 3), 8 * (2 * K + 3) + 1)]
    badF = 0; nN2 = nchain = 0
    for _ in range(trials):
        w1, w2 = rand_cap(n, WV), rand_cap(n, WV)
        L1 = [random.choice(LV) for _ in range(2 * K + 1)]; L2 = [random.choice(LV) for _ in range(2 * K + 1)]
        if mode == "inc": L1.sort(); L2.sort()
        if mode == "dec": L1.sort(reverse=True); L2.sort(reverse=True)
        SF = {E: S_formula(E, w1, w2, L1, L2, K) for E in range(N)}
        for E in random.sample(range(N), 3):
            for x in xs[::3]:
                direct = any(w1[E1] <= lam_at(L1, y, K) and w2[E2] <= lam_at(L2, x - y, K)
                             for E1 in subsets(E) for E2 in subsets(E) if E1 | E2 == E for y in y1s)
                if direct != inside(x, SF[E]): badF += 1
        if not any(SF[full]):
            nN2 += 1
            Sst = {E: frozenset(x for x in xs if star_member(x, SF[E])) for E in range(N)}
            nchain += chain(Sst.values())
    return badF, nN2, nchain

for mode, T in (("libre", 60), ("inc", 60), ("dec", 60)):
    badF, nN2, nch = run_cor(3, 2, T, mode)
    check(badF == 0, f"Corolario 3, Λ_i {mode}: fórmula de S_E (uniones de sumas de Minkowski) = pertenencia directa")
    if mode == "libre":
        print(f"     (Λ_i libres: {nN2} casos con (N2), {nch} con S* en cadena; al azar la falta de cadena es rara)")
    else:
        check(nch == nN2, f"  Λ_i {mode}: {nN2} casos con (N2), en todos S* en cadena (se recupera la Prop. 8)")

# frecuencia de la falta de cadena con Λ_i libres (sólo la fórmula; Ω de 4 puntos, K = 5)
def freq(n, K, T):
    N = 1 << n; full = N - 1
    LV = [Fr(1, 10), Fr(1, 5), Fr(3, 10), Fr(1, 2), Fr(7, 10)]; WV = [Fr(k, 10) for k in range(11)]
    xs = [Fr(j, 4) for j in range(-8, 4 * (2 * K) + 8)]; n2 = nc = 0
    for _ in range(T):
        w1, w2 = rand_cap(n, WV), rand_cap(n, WV)
        L1 = [random.choice(LV) for _ in range(2 * K + 1)]; L2 = [random.choice(LV) for _ in range(2 * K + 1)]
        SF = {E: S_formula(E, w1, w2, L1, L2, K) for E in range(N)}
        if not any(SF[full]):
            n2 += 1
            nc += chain([frozenset(x for x in xs if star_member(x, SF[E])) for E in range(N)])
    return n2, nc
n2, nc = freq(4, 5, 400)
print(f"     (Ω de 4 puntos, K = 5, 400 pares al azar: {n2} con (N2), {n2 - nc} sin cadena)")

# ---------------- 7: el ejemplo de 4 puntos ----------------
def w4(E):
    pts = [i for i in range(4) if E >> i & 1]
    if len(pts) >= 2: return Fr(1)
    if not pts: return Fr(0)
    return {0: Fr(1, 2), 1: Fr(1, 5), 2: Fr(3, 10), 3: Fr(3, 10)}[pts[0]]
def lev4(u):
    I = [((0, 1), Fr(1, 2)), ((10, 11), Fr(3, 10)), ((100, 101), Fr(1, 5))]
    if u <= Fr(1, 10): return [(-INF, INF, False, False)]
    return [(Fr(a), Fr(b), True, True) for (a, b), v in I if v >= u]
def S4(E):
    out = []
    for E1 in subsets(E):
        for E2 in subsets(E):
            if E1 | E2 == E: out += mink(lev4(w4(E1)), lev4(w4(E2)))
    return out
A, B = 0b0011, 0b1100
pts = [Fr(j, 4) for j in range(-8, 4 * 110)]
SA = {x for x in pts if inside(x, S4(A))}; SB = {x for x in pts if inside(x, S4(B))}
expA = {x for x in pts if 0 <= x <= 2 or 10 <= x <= 12 or 100 <= x <= 102}
expB = {x for x in pts if 0 <= x <= 2 or 10 <= x <= 12 or 20 <= x <= 22}
check(SA == expA and SB == expB, "4 puntos: S_A = [0,2]∪[10,12]∪[100,102], S_B = [0,2]∪[10,12]∪[20,22]")
check({x for x in pts if star_member(x, S4(A))} == SA and {x for x in pts if star_member(x, S4(B))} == SB,
      "4 puntos: S* = S (uniones de cerrados)")
check(not (SA <= SB) and not (SB <= SA) and not any(S4(0b1111)), "4 puntos: S_A, S_B no anidados; Ω nunca aceptable")
check(all(any(S4(1 << i)) and all(star_member(x, S4(1 << i)) for x in pts[::7]) for i in range(4)),
      "4 puntos: los singletons tienen S = ℝ (el otro agente toma ∅ y su nivel es libre)")

print("\nTODO OK" if ok_all else "\nHAY FALLAS")
