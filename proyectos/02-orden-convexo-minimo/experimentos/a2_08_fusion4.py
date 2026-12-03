# Proyecto 02, a2_bases.md §7: fusiones que conservan la clase "no creciente" para las bases (A2-4*).
# Familia (A2-4*): U_k1, U_k2, U_k3 (k1<=k2<=k3<b) y W = lam U_a + (1-lam) U_b, (N), k1+k2+b > 2M.
# Pregunta: ¿hay un par de componentes y un corrimiento s >= 0, con un acoplamiento pi del par tal que
# (X1+X2) - s tiene ley NO CRECIENTE r en {0..K}, K <= M - s, y la terna resultante (r, resto) cumple
# max L <= M - s? (Si vale WW-disc para n = 3, eso prueba la familia por pegado condicional.)
# LP de factibilidad (HiGHS) sobre pi; se reporta, para cada familia, si hay alguna fusión así.
import sys, numpy as np
from fractions import Fraction as Fr
from scipy import optimize

def U(k): return [1.0 / (k + 1)] * (k + 1)
def Wp(a, b, t):
    d = b - a; lam = (d - t) / d
    return [(lam / (a + 1) if v <= a else 0) + (1 - lam) / (b + 1) for v in range(b + 1)]

def fusion_ok(p, q, s, Kmax):
    """¿Existe pi con marginales p, q tal que X+Y-s ~ r no creciente en {0..K}, K <= Kmax?"""
    P, Q = len(p), len(q)
    if Kmax < 0: return False
    n = P * Q
    idx = lambda x, y: x * Q + y
    Aeq = []; beq = []
    for x in range(P):
        row = [0.0] * n
        for y in range(Q): row[idx(x, y)] = 1
        Aeq.append(row); beq.append(p[x])
    for y in range(Q):
        row = [0.0] * n
        for x in range(P): row[idx(x, y)] = 1
        Aeq.append(row); beq.append(q[y])
    ub = [(0, None)] * n
    for x in range(P):
        for y in range(Q):
            v = x + y - s
            if v < 0 or v > Kmax: ub[idx(x, y)] = (0, 0)
    Aub = []; bub = []
    for v in range(0, Kmax):
        row = [0.0] * n   # r(v+1) - r(v) <= 0
        for x in range(P):
            for y in range(Q):
                w = x + y - s
                if w == v + 1: row[idx(x, y)] += 1
                elif w == v: row[idx(x, y)] -= 1
        Aub.append(row); bub.append(0)
    r = optimize.linprog(np.zeros(n), A_ub=np.array(Aub) if Aub else None, b_ub=np.array(bub) if bub else None,
                         A_eq=np.array(Aeq), b_eq=np.array(beq), bounds=ub, method='highs')
    return r.status == 0

def familias(K, Nb):
    for b in range(1, Nb + 1):
        for a in range(b):
            for t in range(1, b - a):
                for k3 in range(b):
                    for k2 in range(k3 + 1):
                        for k1 in range(k2 + 1):
                            if (k1 + k2 + k3 + a + t) % 2: continue
                            M = (k1 + k2 + k3 + a + t) // 2
                            S = k1 + k2 + k3 + b
                            ls = [k1, k2, k3, b]
                            if not all(l <= M <= S - l for l in ls): continue
                            if k1 + k2 + b <= 2 * M: continue
                            yield k1, k2, k3, a, b, t, M

if __name__ == '__main__':
    K, Nb = int(sys.argv[1]), int(sys.argv[2])
    tot = ok = 0; malos = []; tipos = {}
    for k1, k2, k3, a, b, t, M in familias(K, Nb):
        tot += 1
        comps = [('U%d' % k1, U(k1)), ('U%d' % k2, U(k2)), ('U%d' % k3, U(k3)), ('W', Wp(a, b, t))]
        hallada = None
        for i in range(4):
            for j in range(i + 1, 4):
                resto = [len(c[1]) - 1 for m, c in enumerate(comps) if m not in (i, j)]
                for s in range(0, M + 1):
                    Kmax = M - s
                    if max(resto) > Kmax: break
                    if fusion_ok(comps[i][1], comps[j][1], s, Kmax):
                        hallada = (comps[i][0], comps[j][0], s); break
                if hallada: break
            if hallada: break
        if hallada:
            ok += 1; clave = hallada[0][0] + hallada[1][0]; tipos[clave] = tipos.get(clave, 0) + 1
        else: malos.append((k1, k2, k3, a, b, t, M))
    print(f'K={K}, Nb={Nb}: familias (A2-4*) = {tot}; con fusión no creciente = {ok}; por tipo de par = {tipos}')
    for m in malos[:15]: print('  sin fusión:', m)
