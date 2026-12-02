"""exp12 — Re-derivación por computadora del Teorema 6 y de la Proposición 7 (independiente de la prueba en papel).

Para pares diádicos (theta, phi) elegidos al azar (Kraft, k<=4, largo<=6) se calcula EXACTO (enteros, diad.py)
D(u) = P(S_phi >= u) - P(S_theta >= u) en los umbrales de la prueba:
  orden 2: v = 2^{L-1}+2^{L-3}+2^{L-4}+2^s,  orden 3: v = 2^{L-1}+2^{L-2}+2^{L-3}+2^{L-4}+2^s,
con u = v*2^{m+1} (unidades 1/16, todos los pesos enteros), y se compara D/eps^2 con 4*Delta e2*g(v+1), donde g se
calcula EXACTO por enumeración (no con la fórmula cerrada). Si Delta e2 < 0, el D exacto negativo es un testigo exacto
de no dominancia.
"""
from fractions import Fraction as F
from itertools import combinations, combinations_with_replacement
import random
from diad import colas_ge

def e(t, k):
    s = F(0)
    for c in combinations(t, k):
        p = F(1)
        for a in c: p *= a
        s += p
    return s

def Q(k, t, G=40):
    # P(Y_1+...+Y_k >= t), Y = 2^G, P(G=g) = 2^-(g+1); exacto truncando G <= Gmax con cola exacta
    # enumeración recursiva exacta: P(sum >= t)
    if t <= 0: return F(1)
    if k == 0: return F(0)
    tot = F(0); g = 0
    while 2 ** g < t:
        tot += F(1, 2 ** (g + 1)) * Q(k - 1, t - 2 ** g)
        g += 1
    tot += F(1, 2 ** g)  # Y >= t
    return tot

def kraft(K, L):
    pesos = [F(1, 2 ** k) for k in range(K + 1)]
    return [c for n in range(1, L + 1) for c in combinations_with_replacement(pesos, n) if sum(c) == 1]

random.seed(1)
V = kraft(4, 6)
pares = random.sample([(a, b) for a in V for b in V if a != b and e(a, 2) != e(b, 2)], 8)
s, L = 3, 9        # 2^s > n = 6? usamos s=3 (8 > 6), L = s+6
UNIT = 16          # pesos * 16 enteros
for th, ph in pares:
    de2 = e(ph, 2) - e(th, 2)
    v = 2 ** (L - 1) + 2 ** (L - 3) + 2 ** (L - 4) + 2 ** s
    g = Q(2, v + 1) - 2 * Q(1, v + 1)
    res = []
    for m in [6, 8, 10]:
        # u en unidades 1/16: x = v*2^{m+1}/16 ; usamos la red de diad con D_comun = 16
        x_units = v * 2 ** (m + 1)
        ymax = x_units // UNIT + 2
        A, Ea = colas_ge(th, ymax, UNIT); B, Eb = colas_ge(ph, ymax, UNIT)
        D = F(B[x_units], 2 ** Eb) - F(A[x_units], 2 ** Ea)
        eps = F(UNIT, 2 ** (m + 1))      # eps en unidades de x: 2^{-(m+1)} * 16
        res.append((m, float(D / eps ** 2), D < 0))
    print([str(a) for a in th], "vs", [str(b) for b in ph], " pred 4*de2*g =", float(4 * de2 * g), " exacto D/eps^2:", res)
