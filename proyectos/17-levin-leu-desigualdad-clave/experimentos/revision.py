"""Revisión independiente del Proyecto 17 (desigualdad clave de Levin–Leu, arXiv:2009.02578, ec. (2.1)).
No importa código del proyecto. Todo en racionales exactos (Fraction): w enteros, exponentes enteros.
  0. Tres lecturas de (2.1):
       L  literal: π ∈ σ_K ℘_{C∖K} (π = σ_K∘τ), w_π^a = Π_i w_{π(i)}^{a_i};
       P  la del proyecto: misma coclase, w_π^a = Π_j w_j^{a_{π(j)}};
       R  la mía: π ∈ ℘_{C∖K} σ_K (π = τ∘σ_K), w_π^a = Π_i w_{π(i)}^{a_i} (convención de exponentes literal).
     (a) P ≡ R término a término; (b) signo de F en grillas exhaustivas c ≤ 5;
     (c) pruebas internas del paper en a+: hecho (i) de §4, Lema 4.2 (signos de F_[j]^[i]) y Lema 2.1 con p = 1, 2.
  1. Lema 1 (permanentes) contra la fuerza bruta.
  2. Teorema A (k = c − b), 3. Teorema B (b = 1): F > 0 y los pasos φ(T′) ≥ Π(V) y el conteo.
  4. Lema 16, Lema 17, Teorema C (identidad de Abel, F ≥ 0, estrictez y el caso u_b = u_{b+1}).
  5. §8: V ⊂ N, ν_L(V) = P(V ⊂ W | N∖V ⊂ W) ≤ P(V ⊂ W).
Uso: python revision.py"""
import itertools, random
from fractions import Fraction as Fr
from math import comb, factorial

random.seed(17)
ok_all = True
def check(c, msg):
    global ok_all
    print(("OK   " if c else "FALLA") + "  " + msg, flush=True); ok_all &= bool(c)

def prod(xs):
    p = 1
    for x in xs: p *= x
    return p

PERMS = {}
def perms(c):
    if c not in PERMS: PERMS[c] = list(itertools.permutations(range(c)))
    return PERMS[c]

def sigma(K, c, k):
    Z = list(range(c - k, c)); s = list(range(c))
    A = sorted(set(K) - set(Z)); Bz = sorted(set(Z) - set(K))
    for x, y in zip(A, Bz): s[x], s[y] = y, x
    return s

def coset(K, c, k, lectura):
    s = sigma(K, c, k); out = []
    for t in perms(c):
        if any(t[x] != x for x in K): continue
        if lectura in ("L", "P"): out.append(tuple(s[t[i]] for i in range(c)))   # σ_K ∘ τ
        else: out.append(tuple(t[s[i]] for i in range(c)))                       # τ ∘ σ_K
    return out

def pos(pi, lectura):
    """pos[i] = índice j de la w que recibe el exponente a_i."""
    if lectura == "P":
        inv = [0] * len(pi)
        for j, x in enumerate(pi): inv[x] = j
        return inv
    return list(pi)

def wpi(w, a, pi, lectura):
    p = pos(pi, lectura)
    return prod(w[p[i]] ** a[i] for i in range(len(a)))

def F(w, a, b, k, lectura):
    c = len(w); astar = [a[b - 1]] * b + [0] * (c - b)
    tot = Fr(0)
    for K in itertools.combinations(range(b, c), k):
        cs = coset(K, c, k, lectura)
        tot += Fr(sum(wpi(w, a, p, lectura) for p in cs), sum(wpi(w, astar, p, lectura) for p in cs))
    full = perms(c)
    tot -= comb(c - b, k) * Fr(sum(wpi(w, a, p, "L") for p in full), sum(wpi(w, astar, p, "L") for p in full))
    return tot

def configs(c, b, k, r=2, top=4):
    """a enteros: a_1 ≥ … ≥ a_b = r ≥ a_{b+1} ≥ … ≥ a_{c−k} ≥ 1, ceros al final, a_1 ≤ top."""
    m = c - k; out = []
    for head in itertools.product(range(r, top + 1), repeat=b - 1):
        if list(head) != sorted(head, reverse=True): continue
        for mid in itertools.product(range(1, r + 1), repeat=m - b):
            if list(mid) != sorted(mid, reverse=True): continue
            out.append(list(head) + [r] + list(mid) + [0] * k)
    return out

def wvecs(c, n):
    out = set()
    while len(out) < n:
        w = tuple(sorted((random.randint(1, 4) for _ in range(c)), reverse=True))
        if len(set(w)) > 1: out.add(w)
    return [list(x) for x in out]

# ============ 0. lecturas ============
print("== 0. lecturas de (2.1) ==")
same = True
for c in (3, 4, 5):
    for k in range(1, c):
        for K in itertools.combinations(range(c), k):
            P_ = sorted(tuple(pos(p, "P")) for p in coset(K, c, k, "P"))
            R_ = sorted(tuple(pos(p, "R")) for p in coset(K, c, k, "R"))
            same &= P_ == R_
check(same, "P y R asignan exactamente los mismos exponentes (para toda K, c ≤ 5): son la misma lectura")
cnt = {"L": [0, 0, 0], "R": [0, 0, 0]}; peorL = None
for c in (3, 4, 5):
    for b in range(1, c):
        for k in range(1, c - b + 1):
            for a in configs(c, b, k):
                astar = [2] * b + [0] * (c - b)
                if a == astar: continue
                for w in wvecs(c, 3 if c < 5 else 2):
                    for lec in ("L", "R"):
                        f = F(w, a, b, k, lec)
                        cnt[lec][0 if f > 0 else (1 if f == 0 else 2)] += 1
                        if lec == "L" and f < 0 and peorL is None: peorL = (c, b, k, a, w, float(f))
print(f"   F>0 / F=0 / F<0 en la grilla (c ≤ 5, todo b, k, a ≠ a*): literal {cnt['L']}, proyecto {cnt['R']}")
print(f"   primer F<0 literal: c,b,k,a,w,F = {peorL}")
check(cnt["R"][1] == 0 and cnt["R"][2] == 0, "lectura del proyecto: F > 0 en todos los casos de la grilla")
check(cnt["L"][2] > 0, "lectura literal: hay casos con F < 0")

# (c) pruebas internas del paper en a+ (r = 1; bloque 0+ con exponente 0 pero posición distinguida)
def comp(w, b, k, I_, J_, lectura):
    """F^{(i)}_{(j)}(a+) con restricción pos(i_l) = j_l."""
    c = len(w); a = [1] * b + [0] * (c - b); tot = Fr(0)
    def num(cs):
        return sum(wpi(w, a, p, lectura) for p in cs if all(pos(p, lectura)[i] == j for i, j in zip(I_, J_)))
    for K in itertools.combinations(range(b, c), k):
        cs = coset(K, c, k, lectura)
        tot += Fr(num(cs), sum(wpi(w, a, p, lectura) for p in cs))
    full = perms(c)
    tot -= comb(c - b, k) * Fr(sum(wpi(w, a, p, "L") for p in full if all(p[i] == j for i, j in zip(I_, J_))),
                              sum(wpi(w, a, p, "L") for p in full))
    return tot

res = {}
for lec in ("L", "R"):
    hecho_i = True; l42 = [0, 0]; l21_1 = [0, 0]; l21_2 = [0, 0]
    for c in (3, 4, 5):
        for b in range(1, c):
            for k in range(1, c - b + 1):
                I = list(range(c - k))
                for K in itertools.combinations(range(b, c), k):     # hecho (i): ninguna π de la coclase manda I a K
                    hecho_i &= all(not (set(pos(p, lec)[i] for i in I) & set(K)) for p in coset(K, c, k, lec))
                for w in wvecs(c, 2 if c < 5 else 1):
                    Fc = {(i, j): comp(w, b, k, [i], [j], lec) for i in I for j in range(c)}
                    for (i, j), v in Fc.items():
                        l42[0 if (v >= 0 if j < b else v <= 0) else 1] += 1
                    for i in I:
                        for h in range(1, c):
                            s = sum(Fc[(i, j)] for j in range(h)); l21_1[0 if s > 0 else 1] += 1
                    if c <= 4:
                        for i1, i2 in itertools.combinations(I, 2):
                            F2 = {(j1, j2): (comp(w, b, k, [i1, i2], [j1, j2], lec) if j1 != j2 else 0)
                                  for j1 in range(c) for j2 in range(c)}
                            for h1 in range(1, c):
                                for h2 in range(1, c):
                                    if sorted((h1, h2))[1] < 2: continue          # no contribuyente
                                    s = sum(F2[(j1, j2)] for j1 in range(h1) for j2 in range(h2))
                                    l21_2[0 if s > 0 else 1] += 1
    res[lec] = (hecho_i, l42, l21_1, l21_2)
    print(f"   lectura {lec}: hecho (i) de §4 {'vale' if hecho_i else 'NO vale'}; Lema 4.2 cumple/viola {l42}; "
          f"Lema 2.1 p=1 cumple/viola {l21_1}; p=2 (c ≤ 4) cumple/viola {l21_2}")
check(res["R"][0] and res["R"][1][1] == 0 and res["R"][2][1] == 0 and res["R"][3][1] == 0,
      "con la lectura del proyecto valen el hecho (i), el Lema 4.2 y el Lema 2.1 (p = 1, 2) del paper")
check(not res["L"][0] and (res["L"][1][1] > 0 or res["L"][2][1] > 0),
      "con la lectura literal fallan las afirmaciones internas del paper: la lectura literal no es la que usan")

# ============ 1. Lema 1 ============
print("== 1. Lema 1 ==")
def esym(vals, b):
    return sum(prod(x) for x in itertools.combinations(vals, b))
def P_T(w, a, T, m):
    return sum(prod(w[psi[i]] ** a[i] for i in range(m)) for psi in itertools.permutations(T))
def LR(w, a, b, k, r=2):
    c = len(w); m = c - k; u = [x ** r for x in w]
    L = sum(Fr(P_T(w, a, T, m), esym([u[j] for j in T], b)) for T in itertools.combinations(range(c), m) if set(range(b)) <= set(T))
    R = sum(Fr(P_T(w, a, T, m), esym(u, b)) for T in itertools.combinations(range(c), m))
    return L, R
ok1 = True; n1 = 0
for c in (3, 4, 5):
    for b in range(1, c):
        for k in range(1, c - b + 1):
            for a in configs(c, b, k)[:6]:
                for w in wvecs(c, 2):
                    L, R = LR(w, a, b, k); m = c - k
                    ok1 &= F(w, a, b, k, "R") * factorial(b) * factorial(m - b) == L - R; n1 += 1
check(ok1, f"F·b!(m−b)! = L − R exacto en {n1} casos (c ≤ 5)")

# ============ 2. Teorema A, 3. Teorema B ============
print("== 2–3. Teoremas A y B ==")
def perm_val(rows_exps, cols, u):   # perm(u_j^{e_i}) con exponentes racionales -> usar w y exponentes enteros
    return sum(prod(u[cj] ** e for e, cj in zip(rows_exps, sig)) for sig in itertools.permutations(cols))
okA = True; nA = 0
for c in (3, 4, 5, 6):
    for b in range(1, c):
        k = c - b
        for a in configs(c, b, k, r=1, top=3):
            if a == [1] * b + [0] * k: continue
            for w in wvecs(c, 2):
                f = F(w, a, b, k, "R") if c <= 5 else None
                beta = [x - 1 for x in a[:b]]
                QB = perm_val(beta, list(range(b)), w)
                okA &= all(perm_val(beta, list(T), w) <= QB for T in itertools.combinations(range(c), b))
                if f is not None: okA &= f > 0
                nA += 1
check(okA, f"Teorema A (k = c − b): F > 0 y Q_T ≤ Q_B en {nA} casos (c ≤ 6, r = 1)")
okB = True; nB = 0; okBstep = True
for c in (3, 4, 5, 6):
    b = 1
    for k in range(1, c - 1):
        m = c - k
        for a in configs(c, 1, k, r=2, top=2):
            if a == [2] + [0] * (c - 1): continue
            for w in wvecs(c, 2 if c < 6 else 1):
                u = [x ** 2 for x in w]
                if c <= 5: okB &= F(w, a, 1, k, "R") > 0
                else:
                    L, R = LR(w, a, 1, k); okB &= L > R
                Pi = lambda V: perm_val(a[1:m], list(V), w)          # exponentes a_i (i ≥ 2) sobre w = u^{α}
                for V in itertools.combinations(range(1, c), m - 1):
                    Tp = (0,) + V; uT = sum(u[x] for x in Tp)
                    phi = sum(Fr(u[x], uT) * Pi(tuple(y for y in Tp if y != x)) for x in Tp)
                    okBstep &= phi >= Pi(V)
                nB += 1
check(okB, f"Teorema B (b = 1): F > 0 en {nB} casos (c ≤ 6, todo k ≤ c − 2)")
check(okBstep, "paso clave del Teorema B: φ(V ∪ {1}) ≥ Π(V) para todo V ∌ 1")

# ============ 4. Lemas 16, 17 y Teorema C ============
print("== 4. Lemas 16–17 y Teorema C ==")
def cb_incl(yv, S_size, elems, v):
    """P(v ∈ W), W ~ CB_{S_size}(y) sobre elems (P(W) ∝ y^W)."""
    Z = esym([yv[x] for x in elems], S_size)
    num = sum(prod(yv[x] for x in Wd) for Wd in itertools.combinations(elems, S_size) if v in Wd)
    return Fr(num, 1) / Z
ok16 = True; ok16bad = 0; tot16 = 0; ok17 = True
for _ in range(400):
    c = random.randint(3, 7); b = random.randint(1, c - 2); n = c - b
    ys = sorted(Fr(random.randint(1, 30), random.randint(1, 30)) for _ in range(c))   # y creciente: B = menores y
    C = list(range(c)); B = C[:b]; N = C[b:]
    yB = sum(ys[x] for x in B)
    for v in B:
        lhs = cb_incl(ys, n, C, v); rhs = ys[v] * sum(1 / (yB + ys[j]) for j in N)
        ok16 &= lhs <= rhs
        Bp = random.sample(C, b); Np = [x for x in C if x not in Bp]            # B arbitrario
        vv = random.choice(Bp); yBp = sum(ys[x] for x in Bp)
        tot16 += 1; ok16bad += cb_incl(ys, n, C, vv) > ys[vv] * sum(1 / (yBp + ys[j]) for j in Np)
    for j in N:
        ok17 &= cb_incl(ys, n, C, j) >= cb_incl(ys, 1, B + [j], j)               # W en B∪j tiene tamaño 1
check(ok16, "Lema 16 (B = los b mayores u) en 400 casos exactos, c ≤ 7")
print(f"   con B arbitrario el Lema 16 falla en {ok16bad} de {tot16} (el orden es necesario)")
check(ok17, "Lema 17: P_C(j ∈ W) ≥ P_{B∪j}(j ∈ W) para j ∈ N")
okN = True
for _ in range(300):                         # Newton: e_{b-2} e_b ≤ e_{b-1}^2
    d = random.randint(2, 7); bb = random.randint(2, d); xs = [Fr(random.randint(1, 20), random.randint(1, 9)) for _ in range(d)]
    okN &= esym(xs, bb - 2) * esym(xs, bb) <= esym(xs, bb - 1) ** 2
check(okN, "Newton e_{b−2}e_b ≤ e_{b−1}² (paso del Lema 17)")
okC = True; okCid = True; strict = True; casos_eq = []; n_ig = 0
for c in (3, 4, 5, 6):
    for b in range(1, c - 1):
        k = c - b - 1; m = b + 1
        for ab1 in (1, 2):                    # r = 2, γ = a_{b+1}/r ∈ {1/2, 1}
            a = [2] * b + [ab1] + [0] * k
            for w in wvecs(c, 3 if c < 6 else 1):
                u = [x ** 2 for x in w]; ys = [Fr(1, x) for x in u]
                L, R = LR(w, a, b, k)
                okC &= L >= R
                C = list(range(c)); B = C[:b]; N = C[b:]
                nuR = {v: cb_incl(ys, c - b, C, v) for v in C}
                nuL = {v: sum(cb_incl(ys, 1, B + [j], v) for j in N if v in B + [j]) for v in C}
                okCid &= L - R == factorial(b) * sum((nuL[v] - nuR[v]) * w[v] ** ab1 for v in C)
                if u[b - 1] > u[b]: strict &= L > R
                else:
                    n_ig += 1
                    if L == R: casos_eq.append((c, b, a, w))
check(okC, "Teorema C: F ≥ 0 en la grilla (c ≤ 6, a_{b+1} ∈ {r/2, r})")
check(okCid, "identidad L − R = b!·Σ_v (ν_L − ν_R)(v)·u_v^γ")
check(strict, "estricta (L > R) cuando u_b > u_{b+1}")
print(f"   con u_b = u_{{b+1}} y w no constante: {n_ig} casos, F = 0 en {len(casos_eq)}" + (f", p. ej. {casos_eq[0]}" if casos_eq else ""))

# ============ 5. §8, V ⊂ N ============
print("== 5. §8 (V ⊂ N) ==")
ok8 = True; ok8f = True
for _ in range(300):
    c = random.randint(4, 7); b = random.randint(1, c - 2); n = c - b
    ys = sorted(Fr(random.randint(1, 30), random.randint(1, 30)) for _ in range(c))
    C = list(range(c)); B = C[:b]; N = C[b:]
    p = random.randint(1, n - 1); V = random.sample(N, p)
    def P(event, elems, size):
        Z = esym([ys[x] for x in elems], size)
        return Fr(sum(prod(ys[x] for x in Wd) for Wd in itertools.combinations(elems, size) if event(set(Wd))), 1) / Z
    rest = [x for x in N if x not in V]
    nuR = P(lambda W: set(V) <= W, C, n)
    cond = P(lambda W: set(V) <= W and set(rest) <= W, C, n) / P(lambda W: set(rest) <= W, C, n)
    nuL = P(lambda W: set(V) <= W, B + V, p)   # en B∪V, S ~ CB_b(u) y W = (B∪V)∖S tiene tamaño p
    ok8f &= nuL == cond
    ok8 &= nuL <= nuR
check(ok8f, "ν_L(V) (CB en B∪V) = P_C(V ⊂ W | N∖V ⊂ W)")
check(ok8, "ν_L(V) ≤ ν_R(V) para V ⊂ N en 300 casos exactos (asociación negativa)")
print("\nRESULTADO:", "TODO OK" if ok_all else "HAY FALLAS")
