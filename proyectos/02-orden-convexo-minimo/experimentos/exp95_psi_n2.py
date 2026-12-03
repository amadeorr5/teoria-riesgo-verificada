r"""Intento 67: Conjetura Ψ con n = 2, EXACTA y exhaustiva en una grilla.

Con n = 2 la suma mínima es la contramonótona: φ_k = ∫_0^1 (g(u) - k)_+ du, con g(u) = F_1^{-1}(u) + F_2^{-1}(1-u),
en Q (g es escalonada).  ψ_k: vértices exactos (exp93.vertices).  Además se mira si g es "en U" a cada nivel k: el
conjunto {g > k} es unión de un intervalo inicial y uno final de (0,1) (salvo medida 0).  Eso basta para ψ_k = φ_k
(Prop. 2 con A = {U < p_2} ∪ {U > 1 - p_1}); los tramos con g = k son comodines.
Teorema 3 de JHW_discreto.md: g <= max(g(u1), g(u3)) + 1 si u1 < u2 < u3, así que nunca hay patrón estricto (<k, >k, <k).
Grilla: pmf no crecientes en {0..L} = Σ_k (w_k/Q) U_k, w entero (todas las composiciones de Q), pares no ordenados.
Uso: exp95_psi_n2.py L Q"""
import sys, itertools
from fractions import Fraction as Fr
from exp93_jhw_cuantil import vertices

def pmf(w, L, Q): return [sum(Fr(w[j], Q * (j + 1)) for j in range(v, L + 1)) for v in range(L + 1)]
def comps(Q, partes):
    if partes == 1: yield (Q,); return
    for a in range(Q + 1):
        for r in comps(Q - a, partes - 1): yield (a,) + r

def tramos(m1, m2):
    """g en tramos (u0, u1, valor)."""
    c1 = [sum(m1[:v + 1], Fr(0)) for v in range(len(m1))]          # F1(v)
    c2 = [1 - sum(m2[:v + 1], Fr(0)) for v in range(len(m2))]      # 1 - F2(v): F2^{-1}(1-u) cambia ahí
    cortes = sorted(set([Fr(0), Fr(1)] + c1 + c2)); out = []
    for a, b in zip(cortes, cortes[1:]):
        if a == b: continue
        u = (a + b) / 2
        x = next(v for v in range(len(m1)) if c1[v] > u)
        y = next(v for v in range(len(m2)) if sum(m2[:v + 1], Fr(0)) > 1 - u)
        out.append((a, b, x + y))
    return out

if __name__ == "__main__":
    L, Q = map(int, sys.argv[1:3])
    ps = [pmf(w, L, Q) for w in comps(Q, L + 1)]
    tot = brechas = no_u = 0; peor = None
    for i in range(len(ps)):
        for j in range(i, len(ps)):
            m1, m2 = ps[i], ps[j]; tr = tramos(m1, m2); V = vertices([m1, m2])
            for k in range(0, 2 * L):
                phi = sum(((b - a) * (val - k) for a, b, val in tr if val > k), Fr(0))
                psi = max([Fr(0)] + [g - k * c for g, c, p in V])
                tot += 1
                # tramos con g = k son comodines (pueden ir o no en A); "en U" <=> no hay subsecuencia estricta (<k, >k, <k)
                estr = [("1" if val > k else "0") for a, b, val in tr if val != k]
                comp = "".join(estr)
                while "11" in comp or "00" in comp: comp = comp.replace("11", "1").replace("00", "0")
                enU = "010" not in comp
                if not enU: no_u += 1
                if psi != phi:
                    brechas += 1
                    if peor is None or phi - psi > peor[0]: peor = (phi - psi, k, m1, m2, comp)
                    if brechas <= 5: print("BRECHA k=%d φ=%s ψ=%s enU=%s" % (k, phi, psi, enU), [str(x) for x in m1], [str(x) for x in m2], flush=True)
    print("L=%d Q=%d: %d pmf, %d pares (k incluidos: %d); brechas exactas ψ<φ: %d; niveles no en U: %d" % (L, Q, len(ps), len(ps) * (len(ps) + 1) // 2, tot, brechas, no_u), flush=True)
    if peor: print("peor brecha", peor[0], "k", peor[1], [str(x) for x in peor[2]], [str(x) for x in peor[3]], peor[4], flush=True)
