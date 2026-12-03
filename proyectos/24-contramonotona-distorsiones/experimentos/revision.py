"""Revisión independiente del Proyecto 24 (Ghossoub–Ren–Wang, arXiv:2412.00655v2: □⁻ de distorsiones cóncavas).
No importa código del proyecto.
Convención de la fuente: ρ_h(Y) = ∫_0^∞ h(P(Y ≥ y))dy + ∫_{-∞}^0 (h(P(Y ≥ y)) − 1)dy, h̃(t) = 1 − h(1 − t).
Para Y discreta: ρ_h(Y) = y_min + Σ_k (y_k − y_{k−1}) h(P(Y ≥ y_k)).

  1. Props. 4 y 5 en aritmética racional exacta: J, S (n^K asignaciones σ), C(π) (K! permutaciones), la asignación
     explícita (costo por la definición, contramonotonía par a par, suma = X), y el n = 3 por el Teorema 2.
  2. n = 2, fuerza bruta independiente: Ω con 7 celdas equiprobables, todas las 5040 órdenes de celdas; para cada
     orden, el mínimo exacto sobre asignaciones contramonótonas medibles por celdas (PL con scipy en una muestra,
     forma cerrada en todas). Se compara con min_π C(π) (Teorema 3). La bruta incluye órdenes donde un átomo
     queda partido en bloques no contiguos, así que pone a prueba la reducción a permutaciones.
  3. n = 3, fuerza bruta independiente (sin Lauzier–Lin–Wang): Ω con 4 celdas equiprobables, X_1, X_2 enteras en
     [−4, 4]^4, X_3 = X − X_1 − X_2, chequeo de contramonotonía par a par; se compara con min{J, S, pares}.
  4. K ≤ 3: min_π C(π) = min(J, S) en casos al azar; las permutaciones en "V" cuestan ≥ J y en "Λ" ≥ S.
Uso: python revision.py  (con el .venv del repo: numpy, scipy)"""
import itertools, random
from fractions import Fraction as Fr
import numpy as np
from scipy.optimize import linprog

random.seed(24); rng = np.random.default_rng(24)
ok_all = True
def check(c, msg):
    global ok_all
    print(("OK   " if c else "FALLA") + "  " + msg, flush=True); ok_all &= bool(c)

# ---------------- utilidades ----------------
def pl(points):
    """h lineal por tramos por los puntos [(t, h(t))]; t = 0 puede tener salto: points[0] = (0, 0) y h(0+) aparte."""
    def h(t):
        if t <= 0: return 0 * points[0][1]
        for (a, ha), (b, hb) in zip(points, points[1:]):
            if t <= b:
                return ha + (hb - ha) * (t - a) / (b - a)
        return points[-1][1]
    return h

def dual(h): return lambda t: 1 - h(1 - t)

def rho(h, vals, probs):
    """ρ_h de la variable discreta con valores vals y probabilidades probs (cualquier orden, con repeticiones)."""
    lv = sorted(set(vals))
    surv = lambda y: sum(p for v, p in zip(vals, probs) if v >= y)
    out = lv[0]
    for a, b in zip(lv, lv[1:]):
        out += (b - a) * h(surv(b))
    return out

def counter(vecs, probs):
    for i, j in itertools.combinations(range(len(vecs)), 2):
        a, b = vecs[i], vecs[j]
        for s, t in itertools.combinations(range(len(probs)), 2):
            if probs[s] > 0 and probs[t] > 0 and (a[s] - a[t]) * (b[s] - b[t]) > 0: return False
    return True

def J_S(hs, x, p):
    K, n = len(x), len(hs)
    best_J = best_S = None
    for sig in itertools.product(range(n), repeat=K):
        cj = x[0]; cs = x[-1]
        for k in range(1, K):
            D = x[k] - x[k - 1]
            cj += D * sum(hs[i](sum(p[l] for l in range(k, K) if sig[l] == i)) for i in range(n))
            cs -= D * sum(dual(hs[i])(sum(p[l] for l in range(0, k) if sig[l] == i)) for i in range(n))
        best_J = cj if best_J is None else min(best_J, cj)
        best_S = cs if best_S is None else min(best_S, cs)
    return best_J, best_S

def C_perm(h1, h2, x, p, perm):
    h2d = dual(h2); K = len(perm)
    c = x[perm[0]]
    for j in range(K - 1):
        T = sum(p[perm[l]] for l in range(j + 1, K)); D = x[perm[j + 1]] - x[perm[j]]
        c += D * h1(T) if D > 0 else D * h2d(T)
    return c

def pair_value(h1, h2, x, p):
    return min((C_perm(h1, h2, x, p, perm), perm) for perm in itertools.permutations(range(len(x))))

# ---------------- 1. Props. 4 y 5 exactas ----------------
h1 = pl([(Fr(0), Fr(0)), (Fr(1, 3), Fr(2, 5)), (Fr(1), Fr(1))])
h2 = pl([(Fr(0), Fr(0)), (Fr(1, 20), Fr(3, 40)), (Fr(4, 5), Fr(21, 25)), (Fr(1), Fr(1))])
x = [Fr(0), Fr(22), Fr(23), Fr(24)]; p = [Fr(1, 20), Fr(7, 12), Fr(1, 3), Fr(1, 30)]
check(sum(p) == 1, "Prop. 4: las probabilidades suman 1")
sl1 = [Fr(6, 5), Fr(9, 10)]; sl2 = [Fr(3, 2), Fr(51, 50), Fr(4, 5)]
check(sl1 == sorted(sl1, reverse=True) and sl2 == sorted(sl2, reverse=True) and
      (h1(Fr(3, 5)) - h1(Fr(1, 3))) / (Fr(3, 5) - Fr(1, 3)) == Fr(9, 10) and
      (h2(Fr(1, 2)) - h2(Fr(1, 20))) / (Fr(1, 2) - Fr(1, 20)) == Fr(51, 50),
      "h_1, h_2 cóncavas (pendientes 6/5 > 9/10; 3/2 > 51/50 > 4/5), h(0) = 0, h(1) = 1")
check(h2(Fr(1, 40)) > h1(Fr(1, 40)) and h2(Fr(1, 3)) < h1(Fr(1, 3)),
      f"se cruzan: h_2 > h_1 cerca de 0; h_2(1/3) = {h2(Fr(1, 3))} < h_1(1/3) = 2/5 (ningún agente es el mínimo)")
J, S = J_S([h1, h2], x, p)
r1, r2 = rho(h1, x, p), rho(h2, x, p)
check(J == Fr(537, 25) and S == Fr(10739, 500) and J == min(r1, r2),
      f"J = {J} = {float(J)}, S = {S} = {float(S)}, ρ_h1(X) = {r1}, ρ_h2(X) = {r2}")
val, perm = pair_value(h1, h2, x, p)
check(val == Fr(1073, 50) and [x[i] for i in perm] == [0, 23, 22, 24],
      f"min_π C(π) = {val} = {float(val)} en el orden {[int(x[i]) for i in perm]}")
# asignación explícita, en los átomos (0, 22, 23, 24)
X1 = [Fr(0), Fr(23), Fr(23), Fr(25)]; X2 = [Fr(0), Fr(-1), Fr(0), Fr(-1)]
cost = rho(h1, X1, p) + rho(h2, X2, p)
check(all(a + b == c for a, b, c in zip(X1, X2, x)) and counter([X1, X2], p) and cost == Fr(1073, 50),
      f"asignación X1 = (0,23,23,25), X2 = (0,−1,0,−1) en (0,22,23,24): suma X, contramonótona, costo {cost}")
check(min(J, S) - cost == Fr(9, 500), f"min(J, S) − costo = {min(J, S) - cost} = 9/500")
# n = 3 (Prop. 5)
for eps in (Fr(1, 100), Fr(1, 1000)):
    h3 = lambda t, e=eps: min(Fr(1), t / e)
    J3, S3 = J_S([h1, h2, h3], x, p)
    v13, _ = pair_value(h1, h3, x, p); v31, _ = pair_value(h3, h1, x, p)
    v23, _ = pair_value(h2, h3, x, p); v32, _ = pair_value(h3, h2, x, p); v21, _ = pair_value(h2, h1, x, p)
    tot = min(J3, S3, val, v21, v13, v31, v23, v32)
    X3 = [Fr(0)] * 4
    check(J3 == J and S3 == S and tot == Fr(1073, 50) and counter([X1, X2, X3], p),
          f"Prop. 5 (ε = {eps}): J_3 = {J3}, S_3 = {S3}; pares (1,3),(2,3) ≥ {min(v13, v31, v23, v32)}; "
          f"□⁻ = {tot} por el Teorema 2, con (X1, X2, 0) contramonótona")

# ---------------- generador de h cóncavas al azar ----------------
def rand_concave(jump=False):
    m = random.randint(1, 3)
    ts = sorted(random.sample(range(1, 20), m)); ts = [t / 20 for t in ts]
    slopes = sorted([random.uniform(0.2, 3.0) for _ in range(m + 1)], reverse=True)
    pts = [(0.0, 0.0)]; y = 0.0; prev = 0.0
    for t, s in zip(ts + [1.0], slopes):
        y += s * (t - prev); pts.append((t, y)); prev = t
    top = pts[-1][1]
    g = pl([(t, yy / top) for t, yy in pts])                 # cóncava, g(0) = 0, g(1) = 1
    c = random.uniform(0, 0.3) if jump else 0.0               # salto en 0: h = c + (1 − c) g en (0, 1]
    return lambda t: 0.0 if t <= 0 else c + (1 - c) * g(t)

def crossing_pair():
    """h_1, h_2 que se cruzan, con pendientes cercanas a 1 (como en la Prop. 4) para que haya casos no triviales."""
    a = random.uniform(0.15, 0.5); ha = a * random.uniform(1.05, 1.3)
    b = random.uniform(0.02, 0.1); hb = b * random.uniform(1.3, 1.8); c = random.uniform(0.7, 0.9)
    hc = min(c * random.uniform(1.0, 1.08), 1 - 1e-3)
    return pl([(0.0, 0.0), (a, ha), (1.0, 1.0)]), pl([(0.0, 0.0), (b, hb), (c, max(hc, hb + 1e-3)), (1.0, 1.0)])

def is_concave(h):
    ts = np.linspace(0, 1, 201); v = np.array([h(t) for t in ts])
    return np.all(np.diff(v, 2) <= 1e-9)

# ---------------- 2. n = 2, fuerza bruta por órdenes de celdas ----------------
def brute_n2(h1, h2, X):
    """min sobre las asignaciones contramonótonas medibles por las N celdas equiprobables."""
    N = len(X); h2d = dual(h2)
    T = [(N - 1 - j) / N for j in range(N - 1)]               # masa a la derecha del corte j
    w1 = np.array([h1(t) for t in T]); w2 = np.array([h2d(t) for t in T])
    best = np.inf
    for order in itertools.permutations(range(N)):
        Xo = np.array([X[c] for c in order], float); dX = np.diff(Xo)
        # X1 creciente en el orden (a_j ≥ 0), X2 = X − X1 decreciente (a_j ≥ ΔX_j); costo lineal en a:
        # X(c_1) + Σ a_j h1(T_j) − Σ (a_j − ΔX_j) h̃2(T_j)
        a = np.maximum(dX, 0)
        c = Xo[0] + a @ w1 - (a - dX) @ w2
        best = min(best, c)
    return best

def lp_order(h1, h2, X, order):
    N = len(X); h2d = dual(h2)
    T = [(N - 1 - j) / N for j in range(N - 1)]
    Xo = np.array([X[c] for c in order], float); dX = np.diff(Xo)
    w = np.array([h1(t) - h2d(t) for t in T])
    res = linprog(w, bounds=[(max(0, d), None) for d in dX], method="highs")
    return Xo[0] + res.fun + dX @ np.array([h2d(t) for t in T])

def atoms(X):
    vals = sorted(set(X)); N = len(X)
    return vals, [X.count(v) / N for v in vals]

bad = 0; strict = 0; ncases = 0; lp_bad = 0
for case in range(40):
    if case % 2 == 0: h1_, h2_ = crossing_pair()
    else: h1_, h2_ = rand_concave(jump=case % 4 == 1), rand_concave()
    N = 7; K = random.randint(3, 5)
    base_vals = sorted(random.sample(range(0, 30), K))
    X = [random.choice(base_vals) for _ in range(N)]
    xs, ps = atoms(X)
    br = brute_n2(h1_, h2_, X)
    fv, _ = pair_value(h1_, h2_, xs, ps)
    Jc, Sc = J_S([h1_, h2_], xs, ps)
    ncases += 1
    if abs(br - fv) > 1e-9: bad += 1
    if fv < min(Jc, Sc) - 1e-9: strict += 1
    for order in random.sample(list(itertools.permutations(range(N))), 5):
        Xo = [X[c] for c in order]; dX = np.diff(Xo)
        closed = Xo[0] + np.maximum(dX, 0) @ np.array([h1_((N - 1 - j) / N) for j in range(N - 1)]) \
            - (np.maximum(dX, 0) - dX) @ np.array([dual(h2_)((N - 1 - j) / N) for j in range(N - 1)])
        if abs(lp_order(h1_, h2_, X, order) - closed) > 1e-8: lp_bad += 1
check(lp_bad == 0, "por orden de celdas, el PL (scipy/HiGHS) da el mismo mínimo que a_j = max(0, ΔX_j)")
check(bad == 0, f"n = 2: en {ncases} casos (7 celdas, 5040 órdenes), fuerza bruta = min_π C(π) (Teorema 3); "
                f"en {strict} el valor queda estrictamente por debajo de min(J, S)")

# 2b. un caso con brecha en un modelo de 8 celdas (hallado con la fórmula, confirmado por fuerza bruta):
#     h_1 por (0.472, 0.5538), h_2 por (0.1868, 0.2201) y (0.816, 0.8522); X ∈ {0, 20, 21, 22} en 1, 3, 3, 1 celdas
h1b = pl([(0.0, 0.0), (0.472, 0.5538), (1.0, 1.0)]); h2b = pl([(0.0, 0.0), (0.1868, 0.2201), (0.816, 0.8522), (1.0, 1.0)])
X = [0] + [20] * 3 + [21] * 3 + [22]
xs, ps = atoms(X)
br = brute_n2(h1b, h2b, X); fv, perm = pair_value(h1b, h2b, xs, ps); Jc, Sc = J_S([h1b, h2b], xs, ps)
check(is_concave(h1b) and is_concave(h2b) and abs(br - fv) < 1e-9 and fv < min(Jc, Sc) - 1e-4,
      f"n = 2, 8 celdas (40320 órdenes): fuerza bruta = min_π C(π) = {fv:.6f} < min(J, S) = {min(Jc, Sc):.6f} "
      f"(orden {[xs[k] for k in perm]})")

# ---------------- 3. n = 3, fuerza bruta en 4 celdas ----------------
grid = np.array(list(itertools.product(range(-4, 5), repeat=4)), float)     # 6561 × 4
cellpairs = list(itertools.combinations(range(4), 2))
def cm_mask(A, B):
    """máscara de filas de B contramonótonas con el vector A (o fila a fila si A es matriz)."""
    ok = np.ones(len(B), bool)
    for s, t in cellpairs:
        ok &= (A[..., s] - A[..., t]) * (B[:, s] - B[:, t]) <= 0
    return ok

def rho_rows(h, M):
    """ρ_h de cada fila de M (4 celdas equiprobables)."""
    S_ = np.sort(M, axis=1); out = S_[:, 0].copy()
    for k in range(1, 4):
        out += (S_[:, k] - S_[:, k - 1]) * h((4 - k) / 4)   # P(Y ≥ S_k) ≥ (4−k)/4; con empates el salto es 0
    return out

def brute_n3(hs, X):
    X = np.array(X, float); best = np.inf
    hv = [np.vectorize(h) for h in hs]
    r = [rho_rows(h, grid) for h in hs]
    for a in range(len(grid)):
        A = grid[a]
        m = cm_mask(A, grid)
        if not m.any(): continue
        B = grid[m]; C = X - A - B
        m2 = cm_mask(A, C) & np.all([(B[:, s] - B[:, t]) * (C[:, s] - C[:, t]) <= 0 for s, t in cellpairs], axis=0)
        if not m2.any(): continue
        cost = r[0][a] + r[1][m][m2] + rho_rows(hs[2], C[m2])
        best = min(best, cost.min())
    return best

bad3 = 0; eq3 = 0; strict3 = 0; tot3 = 0
for case in range(12):
    hs = [rand_concave() for _ in range(3)]
    if case % 3 == 0:
        a_, b_ = crossing_pair(); hs = [a_, b_, rand_concave()]
    X = [random.randint(0, 3) for _ in range(4)]
    if len(set(X)) < 2: X[0] = 0; X[1] = 3
    xs, ps = atoms(X)
    br = brute_n3(hs, X)
    Jc, Sc = J_S(hs, xs, ps)
    pv = min(pair_value(hs[i], hs[j], xs, ps)[0] for i in range(3) for j in range(3) if i != j)
    fv = min(Jc, Sc, pv); tot3 += 1
    if br < fv - 1e-9: bad3 += 1
    if abs(br - fv) <= 1e-9: eq3 += 1
    if pv < min(Jc, Sc) - 1e-9: strict3 += 1
check(bad3 == 0 and eq3 == tot3,
      f"n = 3: en {tot3} casos (4 celdas, X_1, X_2 ∈ [−4,4]^4 enteras), fuerza bruta = min{{J, S, pares}} "
      f"(Teorema 2) en {eq3}; nunca por debajo; el término de pares gana estrictamente en {strict3}")

# ---------------- 4. K ≤ 3 y formas V / Λ ----------------
badK = 0; badV = 0
for _ in range(300):
    h1_, h2_ = crossing_pair() if random.random() < 0.5 else (rand_concave(), rand_concave())
    K = random.randint(2, 5)
    xs = sorted(random.sample(range(0, 40), K)); w = [random.random() for _ in range(K)]
    ps = [v / sum(w) for v in w]
    Jc, Sc = J_S([h1_, h2_], xs, ps)
    for perm in itertools.permutations(range(K)):
        vals = [xs[i] for i in perm]; im = vals.index(min(vals)); iM = vals.index(max(vals))
        V = all(vals[i] > vals[i + 1] for i in range(im)) and all(vals[i] < vals[i + 1] for i in range(im, K - 1))
        L = all(vals[i] < vals[i + 1] for i in range(iM)) and all(vals[i] > vals[i + 1] for i in range(iM, K - 1))
        c = C_perm(h1_, h2_, xs, ps, perm)
        if (V and c < Jc - 1e-9) or (L and c < Sc - 1e-9): badV += 1
    if K <= 3 and abs(pair_value(h1_, h2_, xs, ps)[0] - min(Jc, Sc)) > 1e-9: badK += 1
check(badV == 0, "300 casos: toda permutación en 'V' cuesta ≥ J y toda en 'Λ' cuesta ≥ S")
check(badK == 0, "con K ≤ 3, min_π C(π) = min(J, S)")

print("\nTODO OK" if ok_all else "\nHAY FALLAS")
