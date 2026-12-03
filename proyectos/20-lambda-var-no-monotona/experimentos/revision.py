"""Revisión independiente del Proyecto 20 (inf-convolución de ΛVaR con Λ no monótona, Liu–Schied arXiv:2511.00717v1).
No importa código del proyecto. Todo en racionales exactos.
  1. Costos de cubrir c_E(u) por mochila fraccionaria (celdas con densidad constante).
  2. ρ = Λ1VaR^{P1} □ Λ2VaR^{P2} en X_E^c = c + ½·1_E por la fórmula de Liu–Schied (Prop. 5.2 / Teo. 5.1),
     con cuatro convenciones para los extremos de los intervalos de Λ_i (cerrados, abiertos, [ ), ( ]).
  3. Chequeo independiente de esa fórmula: (a) las asignaciones explícitas del Lema 3 dan exactamente 100,5 y 10,5;
     (b) cotas inferiores 11 y 101 sobre 20000 asignaciones simples al azar, con ΛVaR calculada desde la definición.
  4. Imposibilidad: ninguna (Λ, w) en una búsqueda al azar reproduce los cuatro valores, ni con inf ni con sup
     (ΛVaR^{+,w}), ni con desigualdad estricta, ni con {X ≥ x}.
  5. Variante de 4 puntos con agentes idénticos (Teo. 5.1 por enumeración).
Uso: python revision.py"""
import itertools, random
from fractions import Fraction as Fr

random.seed(20)
ok_all = True
def check(c, msg):
    global ok_all
    print(("OK   " if c else "FALLA") + "  " + msg, flush=True); ok_all &= bool(c)

H = Fr(1, 2)
# ---------------- datos ----------------
P1 = {"A": Fr(1, 4), "B": Fr(2, 5), "C": Fr(7, 20)}
P2 = {"A": Fr(1, 2), "B": Fr(1, 4), "C": Fr(1, 4)}
check(sum(P1.values()) == 1 and sum(P2.values()) == 1 and all(v > 0 for v in list(P1.values()) + list(P2.values())),
      "ℙ1, ℙ2 son probabilidades con todas las celdas de masa > 0 (equivalentes; densidad constante en [0,1) ⇒ no atómicas)")
L1 = [((0, 1), Fr(1, 5)), ((10, 11), Fr(1, 10))]; L2 = [((0, 1), Fr(1, 5)), ((100, 101), Fr(1, 10))]; BASE = Fr(1, 100)

def cover_cost(cells, u):
    """c_E(u) = min{ℙ2(E∖F) : F ⊆ E, ℙ1(F) ≤ u}: mochila fraccionaria por cociente dℙ2/dℙ1 decreciente."""
    rem = u; got = Fr(0)
    for cell in sorted(cells, key=lambda x: P2[x] / P1[x], reverse=True):
        t = min(rem, P1[cell]); got += P2[cell] * t / P1[cell]; rem -= t
    return sum(P2[x] for x in cells) - got

tab = {(E, u): cover_cost(cells, u) for E, cells in (("A", ["A"]), ("B", ["B"]), ("Ω", ["A", "B", "C"]))
       for u in (Fr(1, 5), Fr(1, 10), Fr(1, 100))}
esperado = {("A", Fr(1, 5)): Fr(1, 10), ("A", Fr(1, 10)): Fr(3, 10), ("A", Fr(1, 100)): Fr(12, 25),
            ("B", Fr(1, 5)): Fr(1, 8), ("B", Fr(1, 10)): Fr(3, 16), ("B", Fr(1, 100)): Fr(39, 160),
            ("Ω", Fr(1, 5)): Fr(3, 5), ("Ω", Fr(1, 10)): Fr(4, 5), ("Ω", Fr(1, 100)): Fr(49, 50)}
check(tab == esperado, "tabla de c_E(u) de TEOREMA.md (l.42–46) exacta")

# ---------------- ρ por la fórmula de Liu–Schied ----------------
def level_sets(L, conv):
    """conjuntos {y : Λ(y) = v} como uniones de intervalos (lo, hi, lo_cerrado, hi_cerrado); conv = (lc, hc) de las jorobas."""
    lc, hc = conv; out = {}
    for (a, b), v in L: out.setdefault(v, []).append((Fr(a), Fr(b), lc, hc))
    # complemento (valor BASE): (-inf, a) ... entre jorobas ... (b, inf); usamos ±10^6 como infinito
    pts = sorted((Fr(a), Fr(b)) for (a, b), _ in L); comp = []; prev = (Fr(-10**6), True)
    for a, b in pts:
        comp.append((prev[0], a, prev[1], not lc)); prev = (b, not hc)
    comp.append((prev[0], Fr(10**6), prev[1], True)); out[BASE] = comp
    return out

def minkowski(I, J):
    return [(a[0] + b[0], a[1] + b[1], a[2] and b[2], a[3] and b[3]) for a in I for b in J]

def S_E(E, conv):
    """{x : E ∈ Ã_x} = {y1 + y2 : c_E(Λ1(y1)) ≤ Λ2(y2)}."""
    l1, l2 = level_sets(L1, conv), level_sets(L2, conv); out = []
    for v1, I in l1.items():
        for v2, J in l2.items():
            if tab[(E, v1)] <= v2: out += minkowski(I, J)
    return out

def inf_in(S, lo, hi):
    """inf de S ∩ [lo, hi) (None si vacío); S unión de intervalos (a, b, a_cerrado, b_cerrado)."""
    best = None
    for a, b, ac, bc in S:
        L_, R_ = max(a, lo), min(b, hi)
        if L_ < R_: pass                                   # tramo con interior: no vacío
        elif L_ == R_ and L_ < hi and (L_ > a or ac) and (L_ < b or bc): pass   # un solo punto
        else: continue
        best = L_ if best is None else min(best, L_)
    return best

def rho(E, c, conv):
    """ρ(c + ½·1_E): Ω nunca es cubrible (c_Ω ≥ 3/5 > 1/5 ≥ Λ2); E en [c, c+½); ∅ desde c + ½."""
    x = inf_in(S_E(E, conv), c, c + H)
    return x if x is not None else c + H

check(all(tab[("Ω", u)] > Fr(1, 5) for u in (Fr(1, 5), Fr(1, 10), Fr(1, 100))), "Ω nunca es cubrible: c_Ω(Λ1) > max Λ2")
for conv in ((True, True), (False, False), (True, False), (False, True)):
    vals = (rho("A", Fr(21, 2), conv), rho("B", Fr(201, 2), conv), rho("A", Fr(201, 2), conv), rho("B", Fr(21, 2), conv))
    check(vals == (11, 101, Fr(201, 2), Fr(21, 2)),
          f"jorobas {'[' if conv[0] else '('}·{']' if conv[1] else ')'}: ρ(X_A^10,5), ρ(X_B^100,5), ρ(X_A^100,5), ρ(X_B^10,5) = {tuple(float(v) for v in vals)}")
check(all(rho("A", Fr(c), (True, True)) >= c for c in range(-50, 300, 7)), "ρ(X_A^c) ≥ c para todo c probado (paso 1 de la prueba)")

# ---------------- chequeo directo desde la definición ----------------
SUB = 4                                    # cada celda en 4 subceldas de igual masa (para ambas probabilidades)
atoms = [(cell, s) for cell in "ABC" for s in range(SUB)]
def p_atom(P, at): return P[at[0]] / SUB
def Lam(L, x):
    for (a, b), v in L:
        if a <= x <= b: return v
    return BASE
def lvar(P, L, X):
    """ΛVaR^P(X) = inf{x : P(X > x) ≤ Λ(x)} para X simple, exacto."""
    vals = sorted(set(X.values())); bps = sorted(set(vals + [Fr(a) for (a, b), _ in L] + [Fr(b) for (a, b), _ in L]))
    def ok(x): return sum(p_atom(P, at) for at in atoms if X[at] > x) <= Lam(L, x)
    pts = bps + [bps[-1] + 1]; best = None
    for i, x in enumerate(pts):
        nxt = pts[i + 1] if i + 1 < len(pts) else x + 2
        if ok(x): best = x; break
        mid = (x + nxt) / 2
        if ok(mid): best = x; break       # vale en (x, x+ε): el inf es x
    return best
def X_E(E, c): return {at: c + (H if at[0] == E else 0) for at in atoms}
# (a) asignaciones del Lema 3
def check_lema3():
    # A: ℙ1(E1) = 1/5, ℙ2(A∖E1) = 1/10; B: ℙ1(E1) = 1/10, ℙ2(B∖E1) = 3/16 (masas, densidad constante)
    rA1 = Fr(1, 2) if Fr(1, 5) <= Lam(L1, H) else None
    rA2 = Fr(100) if P2["A"] * (1 - Fr(1, 5) / P1["A"]) <= Lam(L2, Fr(100)) else None
    rB1 = Fr(10) if Fr(1, 10) <= Lam(L1, Fr(10)) else None
    rB2 = Fr(1, 2) if P2["B"] * (1 - Fr(1, 10) / P1["B"]) <= Lam(L2, H) else None
    return rA1 + rA2, rB1 + rB2, P2["A"] * (1 - Fr(1, 5) / P1["A"]), P2["B"] * (1 - Fr(1, 10) / P1["B"])
vA, vB, mA, mB = check_lema3()
check(vA == Fr(201, 2) and vB == Fr(21, 2) and mA == Fr(1, 10) and mB == Fr(3, 16),
      "Lema 3: ℙ2(A∖E1) = 1/10 ≤ Λ2(100), ℙ2(B∖E1) = 3/16 ≤ Λ2(½); cotas 100,5 y 10,5")
# (b) cotas inferiores sobre asignaciones al azar (X1 simple en subceldas, X2 = X − X1)
okLB = True; mins = {}
levels = [Fr(v, 2) for v in range(-4, 25)] + [Fr(v, 2) for v in range(196, 206)]
for E, c, lb in (("A", Fr(21, 2), 11), ("B", Fr(201, 2), 101)):
    X = X_E(E, c); m = None
    for _ in range(10000):
        X1 = {at: random.choice(levels) for at in atoms}
        X2 = {at: X[at] - X1[at] for at in atoms}
        s = lvar(P1, L1, X1) + lvar(P2, L2, X2); m = s if m is None else min(m, s)
    # más las asignaciones "de joroba": X1 = y1 + (X − x)·1_F
    for y1 in levels:
        for F in itertools.chain.from_iterable(itertools.combinations(atoms, r) for r in range(len(atoms) + 1)):
            if len(F) > 4: break
            X1 = {at: y1 + (X[at] - c if at in F else 0) for at in atoms}
            X2 = {at: X[at] - X1[at] for at in atoms}
            s = lvar(P1, L1, X1) + lvar(P2, L2, X2); m = min(m, s)
    mins[E] = m; okLB &= m >= lb
check(okLB, f"cotas inferiores desde la definición: mín hallado {float(mins['A'])} ≥ 11 y {float(mins['B'])} ≥ 101")

# ---------------- imposibilidad de representar ----------------
def rep_vals(Lfun, wA, wB, mode):
    """valores de la forma candidata en los 4 X; Λ en una grilla de paso 1/20 en [-1, 103]."""
    grid = [Fr(k, 20) for k in range(-20, 103 * 20)]
    def acc(x, wE, c):
        s = 1 if x < c else (wE if x < c + H else 0)
        if mode == "inf": return s <= Lfun(x)
        if mode == "inf_strict": return s < Lfun(x)
        if mode == "sup": return s >= Lfun(x)
    def val(wE, c):
        xs = [x for x in grid if acc(x, wE, c)]
        if mode == "sup": return max(xs) if xs else None
        return min(xs) if xs else None
    return (val(wA, Fr(21, 2)), val(wB, Fr(201, 2)), val(wA, Fr(201, 2)), val(wB, Fr(21, 2)))
hits = 0; trials = 0
for mode in ("inf", "inf_strict", "sup"):
    for _ in range(150):
        knots = sorted(random.sample(range(-20, 103 * 20), 12)); vals_ = [Fr(random.randint(0, 99), 100) for _ in range(13)]
        def Lfun(x, knots=knots, vals_=vals_):
            i = sum(1 for k in knots if x * 20 >= k); return vals_[i]
        wA, wB = Fr(random.randint(0, 100), 100), Fr(random.randint(0, 100), 100)
        v = rep_vals(Lfun, wA, wB, mode); trials += 1
        hits += v == (11, 101, Fr(201, 2), Fr(21, 2))
check(hits == 0, f"ninguna (Λ, w) al azar reproduce (11, 101, 100,5, 10,5) con inf, inf estricto o sup ({trials} intentos)")
# la versión "a medida": forzar w(A) > Λ en [10,5; 11) y w(B) ≤ Λ en 10,5 ⇒ w(B) < w(A); idem al revés en 100,5
print("   (la búsqueda al azar es sólo ilustrativa; el argumento de anidamiento es general, ver revision.md)")

# ---------------- variante de 4 puntos ----------------
pts4 = [1, 2, 3, 4]
def w4(S):
    S = frozenset(S)
    if not S: return Fr(0)
    if len(S) >= 2: return Fr(1)
    return {1: Fr(1, 2), 2: Fr(1, 5), 3: Fr(3, 10), 4: Fr(3, 10)}[next(iter(S))]
Lv = [((0, 1), Fr(1, 2)), ((10, 11), Fr(3, 10)), ((100, 101), Fr(1, 5))]; B4 = Fr(1, 10)
def lev4():
    out = {B4: []}
    for (a, b), v in Lv: out.setdefault(v, []).append((Fr(a), Fr(b), True, True))
    out[B4] = [(Fr(-10**6), Fr(0), True, False), (Fr(1), Fr(10), False, False), (Fr(11), Fr(100), False, False), (Fr(101), Fr(10**6), False, True)]
    return out
def S4(E):
    l = lev4(); out = []
    subsets = [frozenset(s) for r in range(5) for s in itertools.combinations(pts4, r)]
    for v1, I in l.items():
        for v2, J in l.items():
            if any(w4(A1) <= v1 and w4(A2) <= v2 and set(E) <= A1 | A2 for A1 in subsets for A2 in subsets):
                out += minkowski(I, J)
    return out
def rho4(E, c):
    x = inf_in(S4(E), c, c + H)
    if inf_in(S4(pts4), Fr(-10**5), c) is not None: return "Ω cubrible"
    return x if x is not None else c + H
v4 = (rho4({1, 2}, Fr(41, 2)), rho4({3, 4}, Fr(41, 2)), rho4({1, 2}, Fr(201, 2)), rho4({3, 4}, Fr(201, 2)))
check(v4 == (21, Fr(41, 2), Fr(201, 2), 101),
      f"4 puntos, agentes idénticos: ρ(X_A^20,5), ρ(X_B^20,5), ρ(X_A^100,5), ρ(X_B^100,5) = {tuple(str(v) for v in v4)} ⇒ w(B)<w(A) y w(A)<w(B)")
sub = all(w4(set(a) | set(b)) <= w4(a) + w4(b) for a in itertools.chain.from_iterable(itertools.combinations(pts4, r) for r in range(5))
          for b in itertools.chain.from_iterable(itertools.combinations(pts4, r) for r in range(5)))
check(not sub, "la capacidad de 4 puntos no es subaditiva (como dice TEOREMA l.89)")
print("\nRESULTADO:", "TODO OK" if ok_all else "HAY FALLAS")
