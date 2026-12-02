"""Experimento 21: en los casos de Panjer donde el mínimo no es G, ¿en qué umbrales k el mínimo m_k supera
la cota del Lema psi(k) = max{(mu-k)_+, sum_i E(X_i-a_i-(k-A))_+, mu-k+sum_i E(b_i-X_i-(B-k))_+}?
Si siempre es un solo k (o dos consecutivos), el mínimo es "colas excluyentes + cuerpo en tres puntos"."""
import sys, random, collections
from lp_comun import mk_todos
import exp19_panjer as E
N = int(sys.argv[1]); n = int(sys.argv[2]); E.rng = random.Random(int(sys.argv[3]))
def psi(margs, k):
    a = [next(j for j, v in enumerate(m) if v > 0) for m in margs]; b = [len(m) - 1 for m in margs]
    A, B = sum(a), sum(b); mu = sum(j * v for m in margs for j, v in enumerate(m))
    up = sum(v * max(j - a[i] - (k - A), 0) for i, m in enumerate(margs) for j, v in enumerate(m))
    lo = mu - k + sum(v * max(b[i] - j - (B - k), 0) for i, m in enumerate(margs) for j, v in enumerate(m))
    return max(max(mu - k, 0), up, lo)
patron = collections.Counter(); malos = []
for it in range(N):
    leyes = [E.ley() for _ in range(n)]; margs = [l[1] for l in leyes]
    try: mk = mk_todos(margs)
    except AssertionError: continue
    K = [k for k in mk if mk[k] - psi(margs, k) > 1e-7]
    mu = sum(j * v for m in margs for j, v in enumerate(m))
    rel = tuple(k - int(mu) for k in K)   # posiciones relativas a floor(mu)
    patron[rel] += 1
    if len(K) > 1 and len(malos) < 5: malos.append(([l[0] for l in leyes], K, round(mu, 3)))
print(f"n={n}: patrones (k - floor(mu)) donde m_k > psi(k):")
for p, c in patron.most_common(): print("  ", p, c)
print("varios k:", malos)
