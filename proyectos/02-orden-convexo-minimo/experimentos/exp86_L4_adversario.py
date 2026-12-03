"""Intento 59: búsqueda ADVERSARIA (no sólo al azar) para L = 4.
Marginales no crecientes en {0..L} con pesos enteros sobre D (exactas).  Movida: pasar 1/D de masa entre dos
valores de una marginal manteniendo la monotonía.  Ascenso con reinicios (y aceptación de empates).
 objetivo "dos": minimizar max P(S in {c, c+1}) con mu en [c, c+1) fijo el nivel c  -> busca fallas de N_c;
 objetivo "gap": maximizar el gap t* de existencia (lp_comun.gap) con T > 1           -> busca contraejemplos a C3.
Uso: exp86_L4_adversario.py objetivo c_o_0 n reinicios pasos semilla [L] [D]"""
import sys, random
from fractions import Fraction as Fr
from exp85_L4_lp import masa_dos_puntos, media, T
from lp_comun import gap

def dec(p): return all(p[j] >= p[j + 1] for j in range(len(p) - 1)) and min(p) >= 0

def vecino(rnd, W):
    while True:
        i = rnd.randrange(len(W)); a, b = rnd.sample(range(len(W[i])), 2)
        p = list(W[i]); p[a] -= 1; p[b] += 1
        if dec(p): W2 = [list(w) for w in W]; W2[i] = p; return W2

def margs_de(W, D): return [[Fr(v, D) for v in w] for w in W]

def valor(obj, W, D, c):
    m = margs_de(W, D); mu = media(m)
    if obj == "dos":
        if not (c <= mu < c + 1): return None
        return -masa_dos_puntos(m, c)          # maximizar = minimizar la masa en {c, c+1}
    if T(m) <= 1: return None
    return gap(m)[0]

def inicial(rnd, n, L, D, obj, c):
    for _ in range(100000):
        W = []
        for _ in range(n):
            cortes = sorted(rnd.randint(0, D) for _ in range(L))
            w = sorted([cortes[0]] + [cortes[j] - cortes[j - 1] for j in range(1, L)] + [D - cortes[-1]], reverse=True)
            W.append(w)
        if valor(obj, W, D, c) is not None: return W

if __name__ == "__main__":
    obj = sys.argv[1]; c, n, reinicios, pasos, sem = map(int, sys.argv[2:7])
    L = int(sys.argv[7]) if len(sys.argv) > 7 else 4; D = int(sys.argv[8]) if len(sys.argv) > 8 else 24
    rnd = random.Random(sem); mejor_global = None
    for r in range(reinicios):
        W = inicial(rnd, n, L, D, obj, c); v = valor(obj, W, D, c)
        for s in range(pasos):
            W2 = vecino(rnd, W); v2 = valor(obj, W2, D, c)
            if v2 is not None and v2 >= v: W, v = W2, v2
        print("reinicio %d: valor %.9f  W=%s (D=%d)" % (r, v, W, D), flush=True)
        if mejor_global is None or v > mejor_global[0]: mejor_global = (v, W)
    print("MEJOR: valor %.9f W=%s (D=%d)" % (mejor_global[0], mejor_global[1], D), flush=True)
