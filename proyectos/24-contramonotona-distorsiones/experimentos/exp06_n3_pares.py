"""exp06: n = 3. Por PRUEBA.md (Teoremas 1 y 3), con X discreta
    □⁻ = min{ J_3, S_3, min_{i<j} P_ij },  P_ij = mínimo sobre las K! permutaciones de C_ij(π)
(asignaciones con a lo sumo dos componentes no degeneradas). ¿Cuán seguido el término de pares es
estrictamente menor que min(J_3, S_3)?  (a) h_i al azar; (b) los contraejemplos exactos de n = 2 (exp04: K = 5 con D = 100, y K = 4 limpio)
con un tercer agente h_3(t) = min(1, t/ε), en aritmética racional.
uso: exp06_n3_pares.py casos semilla"""
import numpy as np, itertools, sys
from fractions import Fraction as Fr
C = int(sys.argv[1]); rng = np.random.default_rng(int(sys.argv[2]))

def h_azar(eps=None):
    k = rng.integers(1, 4); xs = np.concatenate([[0], np.sort(rng.random(k)), [1]]); seg = np.diff(xs)
    pend = np.sort(rng.random(k + 1) * 3)[::-1] + 0.05
    if eps is not None: pend = 1 + eps * (pend - pend.mean())
    pend = np.sort(pend)[::-1]; pend /= (pend * seg).sum(); ys = np.concatenate([[0], np.cumsum(pend * seg)])
    return lambda t: np.interp(t, xs, ys)

def C_perm(h1, h2, xv, pv, perm, uno=1.0):
    v = [xv[k] for k in perm]; T = []; acc = uno
    for k in perm: acc = acc - pv[k]; T.append(acc)
    c = v[0]
    for j in range(len(v) - 1):
        d = v[j + 1] - v[j]
        if d > 0: c += d * h1(T[j])
        elif d < 0: c += d * (uno - h2(uno - T[j]))
    return c

def JS(hs, xv, pv, uno=1.0, cero=0.0):
    K = len(xv); n = len(hs); J = S = None
    for s in itertools.product(range(n), repeat=K):
        j = xv[0] + sum((xv[k] - xv[k - 1]) * sum(hs[i](sum((pv[l] for l in range(k, K) if s[l] == i), cero)) for i in range(n)) for k in range(1, K))
        sc = xv[-1] - sum((xv[k] - xv[k - 1]) * sum(uno - hs[i](uno - sum((pv[l] for l in range(k) if s[l] == i), cero)) for i in range(n)) for k in range(1, K))
        J = j if J is None or j < J else J; S = sc if S is None or sc < S else S
    return J, S

if C > 0:
    gana = 0
    for c in range(C):
        K = int(rng.integers(4, 6)); hs = [h_azar([None, 0.3, 0.05][c % 3]) for _ in range(3)]
        xv = list(np.sort(rng.choice(np.arange(0, 30), K, replace=False)).astype(float)); pv = list(rng.dirichlet(np.ones(K)))
        J, S = JS(hs, xv, pv)
        P = min(C_perm(hs[i], hs[j], xv, pv, q) for i in range(3) for j in range(3) if i != j for q in itertools.permutations(range(K)))
        F = min(J, S); gana += P < F - 1e-9
        print(f"caso {c}: K={K}: J3={J:.6f} S3={S:.6f} pares={P:.6f}  pares − min(J3,S3) = {P - F:.2e}{'  <-- PAR GANA' if P < F - 1e-9 else ''}", flush=True)
    print(f"el término de pares gana estrictamente en {gana}/{C}")

# (b) contraejemplo exacto con tercer agente
def lineal(pts):
    def h(t):
        for (a, fa), (b, fb) in zip(pts, pts[1:]):
            if a <= t <= b: return fa + (fb - fa) * (t - a) / (b - a)
    return h
DATOS = {
 'K5': ([(Fr(0), Fr(0)), (Fr(35, 96), Fr(39, 98)), (Fr(1), Fr(1))], [(Fr(0), Fr(0)), (Fr(3, 92), Fr(3, 77)), (Fr(32, 77), Fr(8, 19)), (Fr(1), Fr(1))],
        [Fr(4), Fr(7), Fr(8), Fr(12), Fr(28)], [Fr(2, 71), Fr(15, 59), Fr(28, 99), Fr(1329313, 3317688), Fr(3, 88)], (0, 3, 2, 1, 4)),
 'K4': ([(Fr(0), Fr(0)), (Fr(1, 3), Fr(2, 5)), (Fr(1), Fr(1))], [(Fr(0), Fr(0)), (Fr(1, 20), Fr(3, 40)), (Fr(4, 5), Fr(21, 25)), (Fr(1), Fr(1))],
        [Fr(0), Fr(22), Fr(23), Fr(24)], [Fr(1, 20), Fr(7, 12), Fr(1, 3), Fr(1, 30)], (0, 2, 1, 3))}
for nombre, (H1, H2, x, p, perm) in DATOS.items():
  assert sum(p) == 1
  for eps in (Fr(1, 100), Fr(1, 1000)):
      H3 = [(Fr(0), Fr(0)), (eps, Fr(1)), (Fr(1), Fr(1))]
      hs = [lineal(H1), lineal(H2), lineal(H3)]
      J, S = JS(hs, x, p, Fr(1), Fr(0)); P = C_perm(hs[0], hs[1], x, p, perm, Fr(1))
      print(f"(b) {nombre}: h_3 = min(1, t/ε), ε = {eps}: J3 = {float(J):.9f}, S3 = {float(S):.9f}, par (1,2) con π = {[str(x[k]) for k in perm]}: {float(P):.9f}; "
            f"min(J3,S3) − par = {min(J, S) - P} ({float(min(J, S) - P):.3e}) > 0: {min(J, S) > P}")
