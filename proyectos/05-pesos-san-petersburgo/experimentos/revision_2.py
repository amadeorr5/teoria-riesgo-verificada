"""revision_2 — Revisión independiente del Teorema 6 (thm:e2), la Proposición 7 y el Lema 9 de TEOREMA.md.

Código propio (no importa diad.py ni los exp*). Todo en aritmética exacta (enteros / Fraction).

R1  Barrido exhaustivo: vectores de Kraft con profundidad <= 6 y largo <= 8 (37 vectores, 1332 pares ordenados).
    Dominancia exacta S_theta <=st S_phi en todos los umbrales y <= 2^9 (red 1/64). Para cada par que domina se
    chequea Delta e2 >= 0, (Delta e2 = 0 => Delta e3 >= 0) y la versión fuerte Delta e3 >= 0.
R2  g = Q2 - 2Q1 y h3 = 3Q1 - 3Q2 + Q3: fórmulas cerradas contra enumeración exacta.
R3  Umbrales de la prueba: popcount de v - c (el "3 unos" de la línea 179) y desarrollo D/eps^2, D/eps^3 exacto
    con evaluación puntual exacta de P(S >= u) (recursión con memo), m hasta 20.
R4  Versión fuerte: un par con Delta e2 > 0 y Delta e3 < 0; testigo exacto de no dominancia en el umbral de orden 3.
R5  Lema 9: identidad exacta con mezclas de tamaño <= 4, y contraejemplo con |M| = 5 (faltan los términos c >= 2);
    la versión corregida da diferencia 0.
"""
import sys, random, time
from fractions import Fraction as F
from itertools import combinations, combinations_with_replacement
from functools import lru_cache
from math import prod
import numpy as np

OK = []
def chk(nombre, cond, extra=""):
    OK.append(bool(cond))
    print(("  [OK] " if cond else "  [FALLA] ") + nombre + (("  " + extra) if extra else ""))
    sys.stdout.flush()

def e(t, k):
    return sum((prod(c) for c in combinations(t, k)), F(0))

# ---------------------------------------------------------------- R1
print("R1. Barrido exhaustivo de dominancia (exacto)")
KMAX, LMAX, DEN, YMAX = 6, 8, 64, 2 ** 9
V = DEN * YMAX            # umbrales enteros u = 0..V (en unidades 1/64)
J = 16                    # masas 2^{J-j}; w*2^j < V obliga j <= 15
vecs = [c for n in range(1, LMAX + 1) for c in combinations_with_replacement(range(KMAX + 1), n)
        if sum(F(1, 2 ** k) for k in c) == 1]
print("  vectores:", len(vecs))

def colas(ks):
    """T[u] = 2^{J*LMAX} * P(64*S >= u), u = 0..V, enteros exactos (object array)."""
    c = np.zeros(V, dtype=object); c[0] = 1
    for k in ks:
        w = DEN >> k
        nueva = np.zeros(V, dtype=object)
        j = 1
        while w * 2 ** j < V:
            sh = w * 2 ** j
            nueva[sh:] += c[:V - sh] * (1 << (J - j))
            j += 1
        c = nueva
    tot = 1 << (J * len(ks))
    menor = np.concatenate([[0], np.cumsum(c)])      # menor[u] = 2^{J n} P(64 S < u)
    T = (tot - menor) * (1 << (J * (LMAX - len(ks))))
    return T

t0 = time.time()
TT = {ks: colas(ks) for ks in vecs}
print("  colas calculadas en %.1f s" % (time.time() - t0))
th = {ks: tuple(F(1, 2 ** k) for k in ks) for ks in vecs}
domin = []
for a in vecs:
    for b in vecs:
        if a == b: continue
        if np.all(TT[a] <= TT[b]):
            domin.append((a, b))
viol2 = viol3 = viol3f = 0; iguales = 0
for a, b in domin:
    d2 = e(th[b], 2) - e(th[a], 2); d3 = e(th[b], 3) - e(th[a], 3)
    if d2 < 0: viol2 += 1
    if d2 == 0:
        iguales += 1
        if d3 < 0: viol3 += 1
    if d3 < 0: viol3f += 1
neg2 = sum(1 for a in vecs for b in vecs if a != b and e(th[b], 2) < e(th[a], 2))
print("  pares que dominan hasta 2^9:", len(domin), "; con Delta e2 = 0:", iguales,
      "; pares con Delta e2 < 0 en total:", neg2)
chk("ningún par que domina tiene Delta e2 < 0", viol2 == 0)
chk("ningún par que domina tiene Delta e2 = 0 y Delta e3 < 0", viol3 == 0)
chk("versión fuerte: ningún par que domina tiene Delta e3 < 0", viol3f == 0)
# ejemplo de la línea 182
A4 = (1, 2, 3, 3); B4 = (2, 2, 2, 2)
chk("(1/2,1/4,1/8,1/8) vs (1/4)^4: Delta e_k >= 0 para todo k y no domina",
    all(e(th[B4], k) >= e(th[A4], k) for k in range(1, 5)) and (A4, B4) not in domin)
A5 = (1, 3, 3, 3, 3); B5 = (2, 2, 2, 3, 3)
chk("A=(1/2,1/8^4) <=st B=(1/4^3,1/8^2) hasta 2^9", (A5, B5) in domin)

# ---------------------------------------------------------------- R2
print("R2. g y h3: fórmula cerrada vs enumeración")
@lru_cache(None)
def Qk(k, t):          # P(Y1+..+Yk >= t), P(Y=2^g) = 2^-(g+1)
    if t <= 0: return F(1)
    if k == 0: return F(0)
    s = F(0); g = 0
    while 2 ** g < t:
        s += F(1, 2 ** (g + 1)) * Qk(k - 1, t - 2 ** g); g += 1
    return s + F(1, 2 ** g)
@lru_cache(None)
def qk(k, t):          # P(Y1+..+Yk = t)
    if k == 0: return F(1) if t == 0 else F(0)
    if t <= 0: return F(0)
    s = F(0); g = 0
    while 2 ** g <= t:
        s += F(1, 2 ** (g + 1)) * qk(k - 1, t - 2 ** g); g += 1
    return s
import math
def ceil_log2_frac(x):  # ceil(log2 x) exacto para Fraction x > 0
    c = 0
    while F(2) ** c < x: c += 1
    while F(2) ** (c - 1) >= x: c -= 1
    return c
malg = malh = 0; nh = 0
for L in range(4, 11):
    p = F(1, 2 ** L)
    for t in range(2 ** (L - 1) + 1, 2 ** L + 1):
        f = F(t, 2 ** (L - 1))
        gx = Qk(2, t) - 2 * Qk(1, t)
        if f == 2: Jj = 0
        else:
            Jj = 0
            while F(1, 2 ** (Jj + 1)) >= f - 1: Jj += 1
        Jj = min(Jj, L - 1)
        if gx != p * p * (2 ** (Jj + 2) - 4): malg += 1
        if f > F(3, 2):
            h = 3 * Qk(1, t) - 3 * Qk(2, t) + Qk(3, t)
            eta = f - F(3, 2)
            pred = p ** 3 * (24 * F(2) ** (-ceil_log2_frac(eta)) - 40)
            nh += 1
            if h != pred or h < 8 * p ** 3: malh += 1
chk("g(t) = p^2 (2^{J+2} - 4) exacto en todo t de (2^{L-1}, 2^L], L = 4..10", malg == 0)
chk("h3(t) = p^3 (24*2^{-ceil log2(f-3/2)} - 40) >= 8 p^3 en f in (3/2, 2]", malh == 0, "(%d umbrales)" % nh)

# ---------------------------------------------------------------- R3
print("R3. Umbrales de la prueba del Teorema 6")
def popc(x): return bin(x).count("1")
minp2 = minp3 = 99
for n in range(1, 64):
    s = n.bit_length()          # 2^s > n
    L = s + 6
    v2 = 2 ** (L - 1) + 2 ** (L - 3) + 2 ** (L - 4) + 2 ** s
    v3 = 2 ** (L - 1) + 2 ** (L - 2) + 2 ** (L - 3) + 2 ** (L - 4) + 2 ** s
    minp2 = min(minp2, min(popc(v2 - c) for c in range(n + 1)))
    minp3 = min(minp3, min(popc(v3 - c) for c in range(n + 1)))
    assert v2 + 1 <= 2 ** (L - 1) + 2 ** (L - 2) and F(v3 + 1, 2 ** (L - 1)) > F(3, 2)
print("  mínimo popcount de v - c (0 <= c <= n, n < 64): orden 2 ->", minp2, "; orden 3 ->", minp3)
chk("orden 2: v - c tiene siempre >= 4 unos (la línea 179 dice 3; con 3 unos v - c SÍ es suma de 3 potencias)", minp2 == 4)
chk("orden 3: v - c tiene >= 5 unos", minp3 >= 5)

def prob_ge(ws, U):
    """P(sum w_i 2^{J_i} >= U) exacto, J_i >= 1 iid P(J=j) = 2^-j, w_i enteros."""
    ws = tuple(sorted(ws, reverse=True))
    @lru_cache(None)
    def rec(i, U):
        if U <= 2 * sum(ws[i:]): return F(1)
        if i == len(ws): return F(0)
        w = ws[i]; s = F(0); j = 1
        while w * 2 ** j < U:
            s += F(1, 2 ** j) * rec(i + 1, U - w * 2 ** j); j += 1
        return s + F(1, 2 ** (j - 1))   # P(J >= j) = 2^{1-j}
    return rec(0, U)

def desarrollo(ka, kb, ms, orden):
    n = max(len(ka), len(kb)); s = n.bit_length(); L = s + 6
    if orden == 2: v = 2 ** (L - 1) + 2 ** (L - 3) + 2 ** (L - 4) + 2 ** s
    else: v = 2 ** (L - 1) + 2 ** (L - 2) + 2 ** (L - 3) + 2 ** (L - 4) + 2 ** s
    t = v + 1; Dsc = 2 ** max(ka + kb)
    wa = [Dsc >> k for k in ka]; wb = [Dsc >> k for k in kb]
    ta = [F(1, 2 ** k) for k in ka]; tb = [F(1, 2 ** k) for k in kb]
    d2 = e(tb, 2) - e(ta, 2); d3 = e(tb, 3) - e(ta, 3)
    g = Qk(2, t) - 2 * Qk(1, t); h3 = 3 * Qk(1, t) - 3 * Qk(2, t) + Qk(3, t)
    out = []
    for m in ms:
        eps = F(1, 2 ** (m + 1)); U = Dsc * v * 2 ** (m + 1)
        D = prob_ge(wb, U) - prob_ge(wa, U)
        pred = 4 * eps ** 2 * d2 * g + 8 * eps ** 3 * d3 * h3
        out.append((m, D, pred, eps))
    return out, d2, d3, g, h3

pares = [((1, 3, 3, 3, 3), (2, 2, 2, 3, 3)), ((1, 2, 3, 3), (2, 2, 2, 2)), ((2, 2, 2, 2), (1, 2, 3, 3)),
         ((1, 1), (1, 2, 2)), ((1, 2, 2), (1, 1))]
for ka, kb in pares:
    for orden in (2, 3):
        out, d2, d3, g, h3 = desarrollo(ka, kb, [6, 8, 10, 12], orden)
        lead = [float(D / eps ** orden) for m, D, pr, eps in out]
        print("  %s vs %s orden %d: De2=%s De3=%s  D/eps^%d (m=6,8,10,12) = %s ; pred %.6g" % (
            ka, kb, orden, d2, d3, orden, ["%.6g" % x for x in lead],
            float((4 * d2 * g) if orden == 2 else 8 * d3 * h3)))
        # el resto (D - pred)/eps^{orden+1} debe quedar acotado
        resto = [abs(float((D - pr) / eps ** (orden + 1))) for m, D, pr, eps in out]
        chk("   resto (D - desarrollo)/eps^%d acotado (máx %.3g)" % (orden + 1, max(resto)), max(resto) < 1e3)
        if orden == 3:
            chk("   orden 3: g(t) = 0 exacto en el umbral", g == 0)

# ---------------------------------------------------------------- R4
print("R4. Versión fuerte: Delta e3 >= 0 sin pedir Delta e2 = 0")
cand = [(a, b) for a in vecs for b in vecs if a != b and len(a) <= 6 and len(b) <= 6
        and e(th[b], 2) - e(th[a], 2) > 0 and e(th[b], 3) - e(th[a], 3) < 0]
print("  pares del barrido R1 (largo <= 6) con Delta e2 > 0 y Delta e3 < 0:", len(cand),
      "-> la versión fuerte no es vacía recién con profundidad 4 y largo 8:")
if True:
    ka, kb = (1, 3, 4, 4, 4, 4, 4, 4), (2, 2, 2, 2)   # (1/2, 1/8, (1/16)^6) vs (1/4)^4
    out, d2, d3, g, h3 = desarrollo(ka, kb, [3, 4, 5], 3)
    print("  par", ka, "vs", kb, " De2 =", d2, " De3 =", d3)
    for m, D, pr, eps in out:
        print("    m=%d  D/eps^3 = %.6g  (pred 8 De3 h3 = %.6g)  D<0: %s" % (m, float(D / eps ** 3), float(8 * d3 * h3), D < 0))
    chk("testigo exacto de no dominancia en el umbral de orden 3 (D < 0) pese a Delta e2 > 0", out[-1][1] < 0)
    chk("   Delta e2 > 0 y Delta e3 < 0 en ese par", d2 > 0 and d3 < 0)

# ---------------------------------------------------------------- R5
print("R5. Lema 9 (identidad de redondeo)")
def trunc_prob(R, m, lo, hi):
    """P(todos w X <= 2^m, lo <= S_R < hi), R de enteros diádicos."""
    dist = {0: F(1)}
    for w in R:
        nuevo = {}
        j = 1
        while w * 2 ** j <= 2 ** m:
            pj = F(1, 2 ** j)
            for s_, ps in dist.items():
                nuevo[s_ + w * 2 ** j] = nuevo.get(s_ + w * 2 ** j, 0) + ps * pj
            j += 1
        dist = nuevo
    return sum((p for s_, p in dist.items() if lo <= s_ < hi), F(0))

def lema9(MIX, m, v, u0, corregido):
    eps = F(1, 2 ** (m + 1)); B = 2 ** (m + 1)
    G = lambda u: sum(b * prob_ge(M, u) for b, M in MIX)
    lhs = G(v * B + u0)
    rhs = G((v + 1) * B)
    nmax = max(len(M) for b, M in MIX)
    for k in range(1, nmax + 1):
        Gk = lambda t: sum(b * sum(prod(M[i] for i in idx) * prob_ge([M[i] for i in range(len(M)) if i not in idx], t)
                                   for idx in combinations(range(len(M)), k)) for b, M in MIX)
        rhs += qk(k, v) * (2 * eps) ** k * (Gk(u0) - Gk(B))
        cs = range(1, nmax + 1) if corregido else [1]
        for c in cs:
            Fkc = sum(b * sum(prod(2 * eps * M[i] for i in idx) *
                              trunc_prob([M[i] for i in range(len(M)) if i not in idx], m, c * B + u0,
                                         (c + 1) * B if corregido else 10 ** 30)
                              for idx in combinations(range(len(M)), k)) for b, M in MIX)
            rhs += qk(k, v - c) * Fkc
    return lhs - rhs

random.seed(2)
NUC = [(1, (2, 2, 2, 1)), (-1, (4, 1, 1, 1))]
peor = 0
for _ in range(30):
    m = random.randint(3, 6); L = 4
    v = random.randint(2 ** (L - 1), 2 ** L - 1); u0 = random.randint(1, 2 ** (m + 1) - 1)
    peor = max(peor, abs(lema9(NUC, m, v, u0, False)))
chk("Lema 9 tal como está: diferencia exacta 0 en 30 casos del núcleo (|M| = 4)", peor == 0)
MIX5 = [(1, (2, 2, 1, 1, 1, 1)), (-1, (4, 1, 1, 1, 1))]
malos = 0; peor_c = 0; ej = None
for _ in range(30):
    m = random.randint(3, 6); L = 4
    v = random.choice([2 ** (L - 1) + 2, 2 ** (L - 1) + 3, 2 ** (L - 1) + random.randint(0, 2 ** (L - 1) - 1)])
    u0 = random.randint(1, 2 ** (m + 1) - 1)
    d = lema9(MIX5, m, v, u0, False)
    if d != 0:
        malos += 1
        if ej is None: ej = (m, v, u0, d)
    peor_c = max(peor_c, abs(lema9(MIX5, m, v, u0, True)))
print("  mezcla con |M| = 5, 6: casos con diferencia != 0 en la forma del texto:", malos, "de 30; ejemplo (m, v, u0, dif) =", ej)
chk("Lema 9 literal falla si algún |M_j| >= 5 (faltan c >= 2 y la cota S_R < 2^{m+2})", malos > 0)
chk("forma corregida (suma sobre c >= 1 con ventana [c 2^{m+1}+u0, (c+1) 2^{m+1})): diferencia 0", peor_c == 0)

print()
print("RESULTADO:", "TODO OK" if all(OK) else "HAY FALLAS", "(%d chequeos)" % len(OK))
