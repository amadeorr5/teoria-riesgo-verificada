"""Intento 63b: Φ' = fórmula de particiones CERRADA POR REFLEXIÓN.

Para un bloque B (en orientación o, con X_i o M_i - X_i) y un k, Λ(B,k) es una cota inferior de E(Σ_B X - k)_+:
  k <= 0           : μ_B - k (exacto, porque X >= 0)
  |B| = 1          : E(X - k)_+ (exacto)
  |B| = 2          : valor contramonótono (exacto)
  |B| >= 3         : máximo de
      partir B en >= 2 bloques: Σ Λ(B_j, k)                      (superaditividad, k >= 0)
      reflejar:  μ_B - k + Λ(B reflejado, M_B - k)               ((s-k)_+ = s-k + (k-s)_+, y k - s = s' - k')
                 (no se refleja dos veces seguidas el mismo bloque)
      [UMBRAL=1] truncar: para B = B1 ∪ B2 y umbrales t_j:  Λ(B1, k - Σ t_j) - Σ_{B2} E(t_j - X_j)_+
Todas son cotas válidas, así que Λ(todo, k) <= φ_k.  Conjetura Φ': igualdad para pmf no crecientes.
Uso: exp90_psi_reflejada.py vert L nmax | azar L n N semilla | gen L n N semilla (pmf cualesquiera: control)"""
import sys, itertools, random, os
UMBRAL = os.environ.get('UMBRAL', '0') == '1'   # regla de truncamiento (intento 63c)
from functools import lru_cache
from exp90_phi_adversario import pmf_de_pesos, phis, ESk, mu, contra, particiones

def lam_familia(margs):
    M = [max(v for v, p in enumerate(m) if p > 1e-15) for m in margs]
    ref = [list(reversed(m[:M[i] + 1])) for i, m in enumerate(margs)]
    def comp(i, o): return margs[i] if o == 0 else ref[i]
    @lru_cache(maxsize=None)
    def lam(B, k, o, recien):
        B = tuple(B)
        if k <= 0: return float(sum(mu(comp(i, o)) for i in B)) - k
        if len(B) == 1: return float(ESk(comp(B[0], o), k))
        if len(B) == 2: return contra(comp(B[0], o), comp(B[1], o), k)
        mb = float(sum(mu(comp(i, o)) for i in B)); best = max(0.0, mb - k)
        for P in particiones(list(B)):
            if len(P) >= 2: best = max(best, sum(lam(tuple(b), k, o, False) for b in P))
        if not recien: best = max(best, mb - k + lam(B, sum(M[i] for i in B) - k, 1 - o, True))
        if UMBRAL:
            # truncar por abajo: sum_{B2} x_j >= sum t_j - sum (t_j - x_j)_+  =>  Λ(B1, k - Σt) - Σ E(t_j - X_j)_+
            for r in range(1, len(B)):
                for B2 in itertools.combinations(B, r):
                    B1 = tuple(i for i in B if i not in B2)
                    for ts in itertools.product(*[range(1, (M[j] if o == 0 else M[j]) + 1) for j in B2]):
                        pen = sum(float(sum(max(t - v, 0) * q for v, q in enumerate(comp(j, o)))) for j, t in zip(B2, ts))
                        best = max(best, lam(B1, k - sum(ts), o, False) - pen)
        return best
    return lambda k: lam(tuple(range(len(margs))), k, 0, False)

if __name__ == "__main__":
    modo, L = sys.argv[1], int(sys.argv[2]); cuenta = cand = 0; peor = (0.0, None)
    def probar(margs, etq):
        global cuenta, cand, peor
        ph = phis(margs); lam = lam_familia(margs); cuenta += 1
        for k, v in ph.items():
            g = v - lam(k)
            if g > peor[0]: peor = (g, k)
            if g > 1e-7: cand += 1; print("CANDIDATA", etq, "k=%d brecha=%.3e" % (k, g), [[round(float(x), 4) for x in m] for m in margs], flush=True); break
    if modo == "vert":
        for n in range(2, int(sys.argv[3]) + 1):
            for ks in itertools.combinations_with_replacement(range(1, L + 1), n):
                probar([pmf_de_pesos([1.0 if j == k else 0.0 for j in range(L + 1)], L) for k in ks], "vert %s" % (ks,))
    else:
        n, N, sem = int(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5]); rnd = random.Random(sem)
        for _ in range(N):
            if modo == "gen":
                margs = []
                for _ in range(n):
                    w = [rnd.choice([0, 0, 0, 1, 2, 5, 13]) for _ in range(L + 1)]
                    if sum(w) == 0: w[0] = 1
                    margs.append([x / sum(w) for x in w])
            else:
                margs = []
                for _ in range(n):
                    w = [0.0] * (L + 1)
                    for _ in range(rnd.choice([1, 2, 2, 3])): w[rnd.randint(1, L)] += rnd.random()
                    if rnd.random() < 0.5: w[0] += rnd.random() * 0.5
                    s = sum(w); margs.append(pmf_de_pesos([x / s for x in w], L))
            probar(margs, modo)
    print("UMBRAL=%d Φ' modo" % UMBRAL + "=%s L=%d: %d familias, %d candidatas; peor brecha %.3e (k=%s)" % (modo, L, cuenta, cand, peor[0], peor[1]), flush=True)
    if False: print("Φ' modo=%s L=%d: %d familias, %d candidatas; peor brecha %.3e (k=%s)" % (modo, L, cuenta, cand, peor[0], peor[1]), flush=True)
