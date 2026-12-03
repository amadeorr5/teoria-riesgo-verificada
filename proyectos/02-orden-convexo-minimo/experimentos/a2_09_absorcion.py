# Proyecto 02, a2_bases.md §7: Lema de absorción (movida m3), construcción explícita y verificación EXACTA.
# Lema: sea W = lam U_a + (1-lam) U_b, d = b-a, t = (1-lam) d, y k >= 0 con k + a + t <= b.
#   Hay un acoplamiento de X ~ U_k y V ~ W con X + V ~ W' = lam' U_{a+k} + (1-lam') U_b, mismo t
#   (lam' = 1 - t/(d-k); si k+a+t = b, W' = U_b).
# Construcción: W = (1-w) U_a + w Unif[a+1..b] con w = t/(b+1) (partición por bloques).
#   Rama 1 (peso 1-w): (X, V) Pólya de U_k y U_a: X+V ~ U_{a+k}.
#   Rama 2 (peso w): (X, V) pieza de borde de U_k y Unif[a+1..b] con X+V ~ Unif[a+k+1..b]
#            (V = a+1 + (d-1) - (X' + Z'), Polya en (X, ...)); se arma como Polya reflejada.
# Además: para toda familia (A2-4*) del rango, absorber cualquier U_{k_i} en W deja una (A2-3) válida.
import sys
from fractions import Fraction as Fr
from math import comb

def polya(p, q):
    return {(x, y): Fr(comb(p, x) * comb(q, y), (p + q + 1) * comb(p + q, x + y))
            for x in range(p + 1) for y in range(q + 1)}

def W(a, b, t):
    d = b - a; lam = Fr(d - t, d)
    return [(lam / (a + 1) if v <= a else 0) + (1 - lam) / (b + 1) for v in range(b + 1)]

def absorcion(k, a, b, t):
    """Devuelve dict (x, v) -> peso."""
    w = Fr(t, b + 1); d = b - a
    out = {}
    for (x, v), p in polya(k, a).items():                       # rama 1
        out[(x, v)] = out.get((x, v), 0) + (1 - w) * p
    # rama 2: X ~ U_k, S = X+V ~ Unif[a+k+1..b] (largo d-1-k), V ~ Unif[a+1..b] (largo d-1).
    # Polya de (X, S') con S' ~ U_{d-1-k}: X + S' ~ U_{d-1}; V = (a+1) + (d-1) - (X + S') ... da X+V = a+d - S'
    # = b - S' ~ Unif[a+k+1..b].  (V uniforme en [a+1..b] porque X+S' ~ U_{d-1}.)
    for (x, sp), p in polya(k, d - 1 - k).items():
        v = a + 1 + (d - 1) - (x + sp)
        out[(x, v)] = out.get((x, v), 0) + w * p
    return out

def verificar(k, a, b, t):
    ac = absorcion(k, a, b, t)
    if any(p < 0 for p in ac.values()): return 'negativo'
    mx = [Fr(0)] * (k + 1); mv = [Fr(0)] * (b + 1); ms = [Fr(0)] * (b + 1)
    for (x, v), p in ac.items():
        if not (0 <= v <= b and 0 <= x + v <= b): return 'rango'
        mx[x] += p; mv[v] += p; ms[x + v] += p
    if any(m != Fr(1, k + 1) for m in mx): return 'marginal X'
    if mv != W(a, b, t): return 'marginal V'
    obj = W(a + k, b, t) if k + a + t < b else [Fr(1, b + 1)] * (b + 1)
    if ms != obj: return 'suma'
    return None

def valida_A23(A, B, a, b, t, M):
    return (A + B + a + t == 2 * M and 1 <= t <= b - a - 1 and
            max(A, B, b) <= M <= min(A + B, A + b, B + b))

if __name__ == '__main__':
    Nb = int(sys.argv[1]); K = int(sys.argv[2])
    tot = 0; malos = []
    for b in range(1, Nb + 1):
        for a in range(b):
            for t in range(1, b - a):
                for k in range(0, b - a - t + 1):
                    tot += 1
                    r = verificar(k, a, b, t)
                    if r: malos.append((k, a, b, t, r))
    print(f'Absorción, b <= {Nb}: {tot} casos (k + a + t <= b), fallas: {len(malos)} {malos[:5]}')
    # (A2-4*) -> (A2-3)
    fam = 0; malos2 = []
    for b in range(1, K + 4):
        for a in range(b):
            for t in range(1, b - a):
                for k3 in range(b):
                    for k2 in range(k3 + 1):
                        for k1 in range(k2 + 1):
                            if (k1 + k2 + k3 + a + t) % 2: continue
                            M = (k1 + k2 + k3 + a + t) // 2
                            S = k1 + k2 + k3 + b
                            if not all(l <= M <= S - l for l in (k1, k2, k3, b)): continue
                            if k1 + k2 + b <= 2 * M or k3 > K: continue
                            fam += 1
                            for i, ks in enumerate(((k2, k3, k1), (k1, k3, k2), (k1, k2, k3))):
                                A_, B_, ki = ks
                                if not valida_A23(A_, B_, a + ki, b, t, M):
                                    malos2.append((k1, k2, k3, a, b, t, M, i))
    print(f'(A2-4*) con k <= {K}, b <= {K + 3}: {fam} familias; absorber cualquier U_k da (A2-3) válida: '
          f'{"sí, en todas" if not malos2 else malos2[:5]}')
