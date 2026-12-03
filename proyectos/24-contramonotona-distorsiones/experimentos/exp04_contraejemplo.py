"""exp04: contraejemplo exacto (aritmética racional) a "□⁻ = min(J, S)" con n = 2.
Datos del caso 1 de exp03 (semilla 11, volcado en exp04_caso1_semilla11.json), pasados a racionales
con denominador <= D (argumento; por defecto 10000).
Calcula, todo con Fraction:
  - la asignación (X_1, X_2) = (f(X), X − f(X)) de la permutación (4, 12, 8, 7, 28), chequea que sea
    contramonótona (en todos los pares de átomos) y su costo ρ_{h1}(X_1) + ρ_{h2}(X_2);
  - J = mínimo jackpot y S = mínimo scapegoat sobre las 2^5 asignaciones de átomos (por el Teorema 1 de
    PRUEBA.md son los mínimos sobre todas las asignaciones jackpot y scapegoat, con cualquier m);
  - el mínimo sobre las 5! permutaciones de bloques (fórmula C(q) de PRUEBA.md §3)."""
from fractions import Fraction as Fr
import itertools

def lineal(pts):
    def h(t):
        for (a, fa), (b, fb) in zip(pts, pts[1:]):
            if a <= t <= b: return fa + (fb - fa) * (t - a) / (b - a)
        raise ValueError(t)
    return h

import json, sys
D = int(sys.argv[1]) if len(sys.argv) > 1 else 10000
ARCH = sys.argv[2] if len(sys.argv) > 2 else 'exp04_caso1_semilla11.json'
dat = json.load(open(ARCH))
r = lambda v: Fr(v).limit_denominator(D)
H1 = [(r(a), r(b)) for a, b in zip(*dat['h1'])]; H2 = [(r(a), r(b)) for a, b in zip(*dat['h2'])]
H1[0] = H2[0] = (Fr(0), Fr(0)); H1[-1] = H2[-1] = (Fr(1), Fr(1))
h1, h2 = lineal(H1), lineal(H2)
for H in (H1, H2):  # cóncava: pendientes decrecientes
    pend = [(fb - fa) / (b - a) for (a, fa), (b, fb) in zip(H, H[1:])]
    assert all(s > t for s, t in zip(pend, pend[1:])), pend
x = [Fr(int(v)) for v in dat['x']]
p = [r(v) for v in dat['p']]; K = len(p); g = max(range(K), key=lambda k: p[k]); p[g] = 1 - sum(p) + p[g]
print("D =", D, "| h1:", [(str(a), str(b)) for a, b in H1], "| h2:", [(str(a), str(b)) for a, b in H2])
print("x =", [str(v) for v in x], "| p =", [str(v) for v in p])
assert sum(p) == 1 and all(q > 0 for q in p)

def rho(h, ley):  # ley: dict valor -> prob; ρ_h(Y) = ∫ Y d(h∘P), con P(Y ≥ y)
    v = sorted(ley); S = [sum(ley[w] for w in v if w >= u) for u in v]
    return v[0] * h(Fr(1)) + sum((v[j] - v[j - 1]) * h(S[j]) for j in range(1, len(v)))

def ley(vals, probs):
    d = {}
    for a, b in zip(vals, probs): d[a] = d.get(a, 0) + b
    return d

def costo_perm(perm):
    vals = [x[k] for k in perm]; X1 = [vals[0]]
    for a, b in zip(vals, vals[1:]): X1.append(X1[-1] + max(b - a, 0))
    X2 = [v - y for v, y in zip(vals, X1)]
    pr = [p[k] for k in perm]
    return rho(h1, ley(X1, pr)) + rho(h2, ley(X2, pr)), X1, X2

perm = tuple(dat['perm'])
c, X1, X2 = costo_perm(perm)
at = list(perm)
for i, j in itertools.combinations(range(K), 2):
    assert (X1[i] - X1[j]) * (X2[i] - X2[j]) <= 0
print("valores de X en orden de U:", [str(x[k]) for k in perm])
print("X_1 =", [str(v) for v in X1], " X_2 =", [str(v) for v in X2], " (contramonótona: sí)")
print("costo de la asignación =", c, "=", float(c))

def JS():
    J = S = None
    for sig in itertools.product(range(2), repeat=K):
        hs = (h1, h2)
        j = x[0] + sum((x[k] - x[k - 1]) * sum(hs[i](sum((p[l] for l in range(k, K) if sig[l] == i), Fr(0))) for i in range(2)) for k in range(1, K))
        s = x[K - 1] - sum((x[k] - x[k - 1]) * sum(1 - hs[i](1 - sum((p[l] for l in range(k) if sig[l] == i), Fr(0))) for i in range(2)) for k in range(1, K))
        J = j if J is None or j < J else J; S = s if S is None or s < S else S
    return J, S
J, S = JS()
print("J =", J, "=", float(J)); print("S =", S, "=", float(S))
print("min ρ_{h_i}(X) =", float(min(rho(h, ley(x, p)) for h in (h1, h2))))
print("min(J, S) − costo =", min(J, S) - c, "=", float(min(J, S) - c), "> 0:", min(J, S) > c)
mejor = min((costo_perm(q)[0], q) for q in itertools.permutations(range(K)))
print("mínimo sobre las K! permutaciones:", float(mejor[0]), "en", [str(x[k]) for k in mejor[1]])
