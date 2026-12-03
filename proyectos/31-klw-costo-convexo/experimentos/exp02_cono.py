"""exp02: n=3, F uniforme en {0,1,2}, k=2. Cono de las f convexas (en {0..4}, módulo afines) para las que la JM es óptima.
f = afín + d1 (x-1)_+ + d2 (x-2)_+ + d3 (x-3)_+, d >= 0. La media de S_2 es 2 siempre, así que la parte afín no importa.
La propiedad vale sii d.(a(v) - a_JM) >= 0 para todo vértice v, con a_j(L) = E_L (S-j)_+.
Se listan las desigualdades no redundantes y los rayos extremos (exacto)."""
import itertools
from fractions import Fraction as Fr
from exp01_vertices import orbitas, vertices, ley_mezcla
n, m, k = 3, 3, 2
orbs = orbitas(n, m); V = vertices(orbs, m)
a = lambda L: tuple(sum(p * max(0, s - j) for s, p in L.items()) for j in (1, 2, 3))
aJ = (Fr(1), Fr(1, 3), Fr(0))
G = sorted({tuple(x - y for x, y in zip(a(ley_mezcla(v, orbs, k)), aJ)) for v in V})
G = [g for g in G if any(g)]
G += [(1, 0, 0), (0, 1, 0), (0, 0, 1)]
def det3(A):
    return (A[0][0]*(A[1][1]*A[2][2]-A[1][2]*A[2][1]) - A[0][1]*(A[1][0]*A[2][2]-A[1][2]*A[2][0]) + A[0][2]*(A[1][0]*A[2][1]-A[1][1]*A[2][0]))
def cross(u, v): return (u[1]*v[2]-u[2]*v[1], u[2]*v[0]-u[0]*v[2], u[0]*v[1]-u[1]*v[0])
rays = set()
for g, h in itertools.combinations(G, 2):
    r = cross(g, h)
    if not any(r): continue
    for s in (1, -1):
        rr = tuple(s * x for x in r)
        if all(sum(x * y for x, y in zip(rr, gg)) >= 0 for gg in G):
            mx = max(abs(x) for x in rr); rays.add(tuple(Fr(x) / mx for x in rr))
print("desigualdades g.d >= 0 (g = a(v) - a_JM), distintas:", len(G))
for g in G: print("  ", tuple(str(x) for x in g))
print("rayos extremos del cono (d1,d2,d3):")
for r in sorted(rays): print("  ", tuple(str(x) for x in r))
