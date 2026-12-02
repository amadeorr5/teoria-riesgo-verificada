"""Verificación exacta (Fraction) de los certificados puntuales del Lema P (prueba en ../teorema_L2.md).

Estados: b = |beta| in {G, G+1}; para (U) s = |beta ∩ J| in [0, min(m, b)] (t = b - s, sin cota: superconjunto);
para (L) t = |beta ∩ J^c| in [0, min(m', b)].  h = b - G.
(U)  RHS = min(m - s, c + 1 - 2b)  >=  sum_k lam_k * atomo_k + nu * Ph
     átomos con E[·] >= P_J:  A = (m-s)/2,  A2 = 2m/3 - s,  B = c+1-2b-t
(L)  W = (c - 2b - (m'-t))_+  <=  sum_k lam_k * atomo_k - nu * Ph
     átomos con E[·] <= P_J:  L1 = s,  L2 = c-2b-(m'-t)/2,  L3 = c-2b-(2m'/3-t),
                              L4 = 1-b-(m'-t)/2,  L6 = b-(m'-t)/2,  L7 = b-(2m'/3-t)
     Ph = (c+1-3G)/3 - h, con E[Ph] > 0.
Las reglas (qué certificado se usa en cada caso) son las de la prueba escrita."""
from fractions import Fraction as F
import sys

def regla_U(G, c, m):
    if m <= 2 * c - 4 * G - 2: return {"A": 1}, 0
    if m >= c + 1 - G: return {"B": 1}, 0
    if c == 3 * G + 1 and m == 2 * G + 1: return {"A": F(2 * G + 2, 2 * G + 3), "B": F(1, 2 * G + 3)}, 0
    if c == 3 * G and m == 2 * G: return {"A": F(G + 1, G + 2), "B": F(1, G + 2)}, 0
    if c == 3 * G and m == 2 * G - 1 and G >= 3: return {"A": F(2 * G + 2, 2 * G + 3), "B": F(1, 2 * G + 3)}, 0
    if (G, c, m) == (1, 3, 1): return {"A2": 1}, 1
    if (G, c, m) == (2, 6, 3): return {"A2": 1}, 3
    raise ValueError(("U sin regla", G, c, m))

def regla_L(G, c, mp):
    if mp >= c - G: return {"L1": 1}, 0
    if mp <= 2 * c - 4 * G - 4: return {"L2": 1}, 0
    if c == 3 * G + 2 and mp == 2 * G + 1: return {"L1": F(G + 1, G + 3), "L2": F(2, G + 3)}, 0
    if c == 3 * G + 1 and mp == 2 * G and G >= 2: return {"L6": 1}, 0
    if c == 3 * G + 1 and mp == 2 * G - 1 and G >= 3: return {"L2": 1}, F(3, 2)
    if c == 3 * G and mp == 2 * G - 1: return {"L6": 1}, 0
    if c == 3 * G and mp == 2 * G - 2 and G >= 3: return {"L2": 1}, F(3, 2)
    if c == 3 * G and mp == 2 * G - 3 and G >= 4: return {"L2": 1}, F(3, 4)
    esp = {(0, 1, 0): ({"L4": 1}, 0), (1, 4, 2): ({"L1": F(1, 3), "L2": F(2, 3)}, 0),
           (1, 4, 1): ({"L3": F(2, 3), "L7": F(1, 3)}, 0), (2, 7, 3): ({"L7": 1}, 0),
           (1, 3, 0): ({"L1": 1}, 0), (2, 6, 2): ({"L3": 1}, 2), (2, 6, 1): ({"L3": 1}, 1), (3, 9, 3): ({"L3": 1}, F(3, 2))}
    if (G, c, mp) in esp: return esp[(G, c, mp)]
    raise ValueError(("L sin regla", G, c, mp))

def chequea(Gmax, dmax):
    nU = nL = 0
    for G in range(0, Gmax + 1):
        for c in range(max(3 * G, 2 * G + 1), 3 * G + dmax + 1):
            Ph0 = F(c + 1 - 3 * G, 3)
            for m in range(1, c + G + 6):
                lam, nu = regla_U(G, c, m)
                for b in (G, G + 1):
                    for s in range(0, min(m, b) + 1):
                        t = b - s; h = b - G
                        at = {"A": F(m - s, 2), "A2": F(2 * m, 3) - s, "B": c + 1 - 2 * b - t}
                        cota = sum(l * at[k] for k, l in lam.items()) + nu * (Ph0 - h)
                        assert min(m - s, c + 1 - 2 * b) >= cota, ("U", G, c, m, b, s)
                        nU += 1
            for mp in range(0, c + G + 6):
                lam, nu = regla_L(G, c, mp)
                for b in (G, G + 1):
                    for t in range(0, min(mp, b) + 1):
                        s = b - t; h = b - G
                        at = {"L1": F(s), "L2": c - 2 * b - F(mp - t, 2), "L3": c - 2 * b - (F(2 * mp, 3) - t),
                              "L4": 1 - b - F(mp - t, 2), "L6": b - F(mp - t, 2), "L7": b - (F(2 * mp, 3) - t)}
                        cota = sum(l * at[k] for k, l in lam.items()) - nu * (Ph0 - h)
                        assert max(c - 2 * b - (mp - t), 0) <= cota, ("L", G, c, mp, b, t)
                        nL += 1
    return nU, nL

if __name__ == "__main__":
    Gmax = int(sys.argv[1]) if len(sys.argv) > 1 else 40
    print("desigualdades puntuales verificadas (U, L):", chequea(Gmax, 12))
