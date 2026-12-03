"""Revisión independiente de PRUEBA_2.md (Proyecto 24). No importa código del proyecto.
  1. Prop. 1.2 en aritmética racional exacta: h_1, h_2 de dos tramos que se cruzan exactamente una vez,
     X ∈ {0, 10, 12, 35}; J, S, min sobre las 24 permutaciones, la asignación explícita (costo por la definición,
     contramonotonía, suma X).
  2. Prop. 3.1: programación dinámica de Held–Karp en O(2^K K^2) contra la enumeración de las K! permutaciones
     (exacta en racionales para K ≤ 7).
  3. Conjetura 3.2 [C] (no se prueba): número de extremos interiores del orden óptimo en casos al azar (DP), K = 4–10.
Uso: python revision_2.py"""
import itertools, random
from fractions import Fraction as Fr

random.seed(2412)
ok_all = True
def check(c, msg):
    global ok_all
    print(("OK   " if c else "FALLA") + "  " + msg, flush=True); ok_all &= bool(c)

def pl(points):
    def h(t):
        if t <= 0: return 0 * points[0][1]
        for (a, ha), (b, hb) in zip(points, points[1:]):
            if t <= b: return ha + (hb - ha) * (t - a) / (b - a)
        return points[-1][1]
    return h
def dual(h): return lambda t: 1 - h(1 - t)
def rho(h, vals, probs):
    lv = sorted(set(vals)); out = lv[0]
    for a, b in zip(lv, lv[1:]):
        out += (b - a) * h(sum(p for v, p in zip(vals, probs) if v >= b))
    return out
def counter(a, b, probs):
    return all((a[s] - a[t]) * (b[s] - b[t]) <= 0 for s, t in itertools.combinations(range(len(probs)), 2))
def J_S(hs, x, p):
    K, n = len(x), len(hs); bJ = bS = None
    for sig in itertools.product(range(n), repeat=K):
        cj, cs = x[0], x[-1]
        for k in range(1, K):
            D = x[k] - x[k - 1]
            cj += D * sum(hs[i](sum(p[l] for l in range(k, K) if sig[l] == i)) for i in range(n))
            cs -= D * sum(dual(hs[i])(sum(p[l] for l in range(k) if sig[l] == i)) for i in range(n))
        bJ = cj if bJ is None else min(bJ, cj); bS = cs if bS is None else min(bS, cs)
    return bJ, bS
def step(h1, h2d, D, T): return D * h1(T) if D > 0 else D * h2d(T)
def C_perm(h1, h2, x, p, perm):
    h2d = dual(h2); c = x[perm[0]]; K = len(perm)
    for j in range(K - 1):
        c += step(h1, h2d, x[perm[j + 1]] - x[perm[j]], sum(p[perm[l]] for l in range(j + 1, K)))
    return c
def brute(h1, h2, x, p):
    return min((C_perm(h1, h2, x, p, pm), pm) for pm in itertools.permutations(range(len(x))))
def dp(h1, h2, x, p):
    """g(S, b) = min_{a∈S∖b} g(S∖b, a) + paso(x_b − x_a, 1 − p(S∖b)); g({b}, b) = x_b."""
    K = len(x); h2d = dual(h2); full = (1 << K) - 1
    mass = [sum(p[i] for i in range(K) if S >> i & 1) for S in range(1 << K)]
    g = {}; arg = {}
    for b in range(K): g[(1 << b, b)] = x[b]
    for S in range(1, 1 << K):
        for b in range(K):
            if not (S >> b & 1) or S == 1 << b: continue
            R = S & ~(1 << b); best = None
            for a in range(K):
                if R >> a & 1 and (R, a) in g:
                    v = g[(R, a)] + step(h1, h2d, x[b] - x[a], 1 - mass[R])
                    if best is None or v < best: best, ba = v, a
            g[(S, b)] = best; arg[(S, b)] = ba
    val, b = min((g[(full, b)], b) for b in range(K))
    order = [b]; S = full
    while S != 1 << b:
        a = arg[(S, b)]; S &= ~(1 << b); b = a; order.append(b)
    return val, order[::-1]

# ---------------- 1. Prop. 1.2 ----------------
h1 = pl([(Fr(0), Fr(0)), (Fr(2, 5), Fr(3, 4)), (Fr(1), Fr(1))])
h2 = pl([(Fr(0), Fr(0)), (Fr(1, 10), Fr(3, 10)), (Fr(1), Fr(1))])
check((Fr(3, 4) / Fr(2, 5), Fr(1, 4) / Fr(3, 5)) == (Fr(15, 8), Fr(5, 12)) and
      (Fr(3, 10) / Fr(1, 10), Fr(7, 10) / Fr(9, 10)) == (Fr(3), Fr(7, 9)), "pendientes 15/8 > 5/12 y 3 > 7/9: cóncavas")
# un solo cruce: d = h2 − h1 es lineal por tramos con quiebres en 1/10 y 2/5, d(0) = d(1) = 0
d = lambda t: h2(t) - h1(t)
vals = [d(Fr(1, 10)), d(Fr(2, 5))]
c0 = Fr(1, 10) + (Fr(2, 5) - Fr(1, 10)) * vals[0] / (vals[0] - vals[1])
check(vals[0] > 0 and vals[1] < 0 and all(d(Fr(k, 1000)) > 0 for k in range(1, int(c0 * 1000))) and
      all(d(Fr(k, 1000)) < 0 for k in range(int(c0 * 1000) + 1, 1000)),
      f"un solo cruce interior, en c = {c0}: h2 > h1 en (0, c) y h2 < h1 en (c, 1)")
x = [Fr(0), Fr(10), Fr(12), Fr(35)]; p = [Fr(1, 50), Fr(2, 5), Fr(14, 25), Fr(1, 50)]
check(sum(p) == 1, "probabilidades suman 1")
J, S = J_S([h1, h2], x, p); val, pm = brute(h1, h2, x, p)
check(J == Fr(44341, 3600) and S == Fr(2983, 240) and val == Fr(14621, 1200) and [x[i] for i in pm] == [0, 12, 10, 35],
      f"J = {J}, S = {S}, min_π C(π) = {val} en {[int(x[i]) for i in pm]}")
X1 = [Fr(0), Fr(12), Fr(12), Fr(37)]; X2 = [Fr(0), Fr(-2), Fr(0), Fr(-2)]       # en los átomos (0, 10, 12, 35)
cost = rho(h1, X1, p) + rho(h2, X2, p)
check(all(a + b == c for a, b, c in zip(X1, X2, x)) and counter(X1, X2, p) and cost == Fr(14621, 1200),
      f"asignación X1 = (0,12,12,37), X2 = (0,−2,0,−2) en (0,10,12,35): suma X, contramonótona, costo {cost}")
check(min(J, S) - cost == Fr(239, 1800), f"min(J, S) − costo = {min(J, S) - cost}")
check(rho(h1, x, p) >= J and rho(h2, x, p) >= J, f"ρ_h1(X) = {rho(h1, x, p)}, ρ_h2(X) = {rho(h2, x, p)} (≥ J)")

# ---------------- 2. DP contra enumeración ----------------
def rand_h():
    m = random.randint(1, 3); ts = sorted(random.sample(range(1, 20), m))
    sl = sorted([Fr(random.randint(2, 30), 10) for _ in range(m + 1)], reverse=True)
    pts = [(Fr(0), Fr(0))]; y = Fr(0); prev = Fr(0)
    for t, s in zip([Fr(t, 20) for t in ts] + [Fr(1)], sl):
        y += s * (t - prev); pts.append((t, y)); prev = t
    return pl([(t, yy / y) for t, yy in pts])
bad = 0
for _ in range(60):
    K = random.randint(3, 7)
    x_ = sorted(Fr(v) for v in random.sample(range(0, 40), K)); w = [random.randint(1, 9) for _ in range(K)]
    p_ = [Fr(v, sum(w)) for v in w]; a_, b_ = rand_h(), rand_h()
    v1, _ = brute(a_, b_, x_, p_); v2, o2 = dp(a_, b_, x_, p_)
    bad += v1 != v2 or C_perm(a_, b_, x_, p_, o2) != v2
check(bad == 0, "DP de Held–Karp = mínimo sobre las K! permutaciones, exacto en racionales (60 casos, K = 3–7), "
                "y el orden reconstruido realiza el valor")
v_dp, o_dp = dp(h1, h2, x, p)
check(v_dp == Fr(14621, 1200), "la DP da 14621/1200 en la Prop. 1.2")

# ---------------- 3. extremos interiores del óptimo (Conjetura 3.2, sólo observación) ----------------
def extremos(seq):
    return sum(1 for i in range(1, len(seq) - 1) if (seq[i] - seq[i - 1]) * (seq[i + 1] - seq[i]) < 0)
def pl_f(points):
    def h(t):
        if t <= 0: return 0.0
        for (a, ha), (b, hb) in zip(points, points[1:]):
            if t <= b: return ha + (hb - ha) * (t - a) / (b - a)
        return 1.0
    return h
cnt = {}
ties = 0
for _ in range(300):
    K = random.randint(4, 10)
    a = random.uniform(0.1, 0.6); bb = random.uniform(0.02, 0.2)
    h1f = pl_f([(0.0, 0.0), (a, min(a * random.uniform(1.02, 1.6), 0.999)), (1.0, 1.0)])
    h2f = pl_f([(0.0, 0.0), (bb, min(bb * random.uniform(1.1, 3.0), 0.999)), (1.0, 1.0)])
    x_ = sorted(random.sample(range(0, 60), K)); w = [random.random() for _ in range(K)]; p_ = [v / sum(w) for v in w]
    v, o = dp(h1f, h2f, x_, p_)
    e = extremos([x_[i] for i in o]); cnt[e] = cnt.get(e, 0) + 1
print(f"     extremos interiores del óptimo (DP; h de dos tramos al azar, K = 4–10, 300 casos): {dict(sorted(cnt.items()))}")
check(max(cnt) <= 2, "ningún óptimo con más de 2 extremos interiores en esta muestra (evidencia para la Conj. 3.2, no prueba)")

print("\nTODO OK" if ok_all else "\nHAY FALLAS")
