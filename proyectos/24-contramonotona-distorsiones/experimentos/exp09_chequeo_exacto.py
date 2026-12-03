"""exp09: chequeo exacto (Fraction) de casos volcados por exp08: datos pasados a racionales con denominador ≤ D,
concavidad, número EXACTO de cruces de h_1 − h_2 (lineales por tramos: signo en la unión de quiebres),
costo exacto de la asignación del orden dado (ρ calculadas sobre las leyes de X_1, X_2; contramonotonía
chequeada en todos los pares) y J, S exactos (2^K asignaciones de átomos).
uso: exp09_chequeo_exacto.py archivo.json D"""
import json, sys, itertools
from fractions import Fraction as Fr
casos = json.load(open(sys.argv[1])); D = int(sys.argv[2])
if isinstance(casos, dict): casos = [casos]

def lineal(pts):
    def h(t):
        for (a, fa), (b, fb) in zip(pts, pts[1:]):
            if a <= t <= b: return fa + (fb - fa) * (t - a) / (b - a)
        raise ValueError(t)
    return h

def rho(h, ley):
    v = sorted(ley); S = [sum(ley[w] for w in v if w >= u) for u in v]
    return v[0] + sum((v[j] - v[j - 1]) * h(S[j]) for j in range(1, len(v)))

def ley(vals, probs):
    d = {}
    for a, b in zip(vals, probs): d[a] = d.get(a, 0) + b
    return d

for idx, dat in enumerate(casos):
    r = lambda v: Fr(v).limit_denominator(D)
    H = []
    for clave in ('h1', 'h2'):
        pts = [(r(a), r(b)) for a, b in zip(*dat[clave])]; pts[0] = (Fr(0), Fr(0)); pts[-1] = (Fr(1), Fr(1)); H.append(pts)
    ok = all(all(s > t for s, t in zip(pd, pd[1:])) for pd in ([(fb - fa) / (b - a) for (a, fa), (b, fb) in zip(P, P[1:])] for P in H))
    h1, h2 = lineal(H[0]), lineal(H[1])
    nodos = sorted(set([a for a, _ in H[0]] + [a for a, _ in H[1]]))
    signos = [h1(t) - h2(t) for t in nodos[1:-1]]; signos = [s for s in signos if s != 0]
    cruces = sum(1 for s, t in zip(signos, signos[1:]) if (s > 0) != (t > 0))
    x = [Fr(int(v)) for v in dat['x']]; K = len(x)
    p = [r(v) for v in dat['p']]; g = max(range(K), key=lambda k: p[k]); p[g] = 1 - sum(p) + p[g]
    perm = dat['perm']; vals = [x[k] for k in perm]; X1 = [vals[0]]
    for a, b in zip(vals, vals[1:]): X1.append(X1[-1] + max(b - a, 0))
    X2 = [v - y for v, y in zip(vals, X1)]; pr = [p[k] for k in perm]
    contra = all((X1[i] - X1[j]) * (X2[i] - X2[j]) <= 0 for i, j in itertools.combinations(range(K), 2))
    costo = rho(h1, ley(X1, pr)) + rho(h2, ley(X2, pr))
    J = S = None
    for s in itertools.product(range(2), repeat=K):
        hs = (h1, h2)
        j = x[0] + sum((x[k] - x[k - 1]) * sum(hs[i](sum((p[l] for l in range(k, K) if s[l] == i), Fr(0))) for i in range(2)) for k in range(1, K))
        sc = x[-1] - sum((x[k] - x[k - 1]) * sum(1 - hs[i](1 - sum((p[l] for l in range(k) if s[l] == i), Fr(0))) for i in range(2)) for k in range(1, K))
        J = j if J is None or j < J else J; S = sc if S is None or sc < S else S
    gap = min(J, S) - costo
    print(f"caso {idx}: D={D} cóncavas={ok} cruces exactos={cruces} contramonótona={contra} K={K} orden={[str(v) for v in vals]}")
    print(f"   h1={[(str(a), str(b)) for a, b in H[0]]}\n   h2={[(str(a), str(b)) for a, b in H[1]]}\n   p={[str(v) for v in p]}")
    print(f"   costo={float(costo):.9f} J={float(J):.9f} S={float(S):.9f} min(J,S)−costo={gap} ({float(gap):.3e}) > 0: {gap > 0}", flush=True)
