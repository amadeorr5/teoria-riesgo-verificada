"""Experimento 17: inducción en c por fusiones complementarias Z = X_i + X_j - 1 (leyes arbitrarias en {0,1,2}).
Terminal (mu <= 2): caracterización exacta de c = 1:  T >= 1  y  alpha_k + sum_{j != k} q_j <= 1  para todo k.
"""
import itertools, random, sys
import numpy as np
from scipy import optimize

CELDAS = [(x, y) for x in range(3) for y in range(3) if (x, y) not in ((0, 0), (2, 2))]

def c1_ok(ms, tol=1e-9):
    al = [m[1] + m[2] for m in ms]; q = [m[2] for m in ms]
    T = sum(al); Q = sum(q)
    return T >= 1 - tol and all(al[k] + Q - q[k] <= 1 + tol for k in range(len(ms)))

def compl(a, b, obj):
    A_eq, b_eq = [], []
    for v in range(3):
        A_eq.append([1.0 if x == v else 0 for x, y in CELDAS]); b_eq.append(a[v])
        A_eq.append([1.0 if y == v else 0 for x, y in CELDAS]); b_eq.append(b[v])
    Zrow = lambda z: np.array([1.0 if x + y - 1 == z else 0 for x, y in CELDAS])
    r = optimize.linprog(-sum(o * Zrow(z) for z, o in enumerate(obj)), A_eq=np.array(A_eq), b_eq=b_eq, bounds=(0, None), method="highs")
    if r.status != 0: return None
    return tuple(float(Zrow(k) @ r.x) for k in range(3))

OBJS = [(0, 1, 0), (1, 0, 0), (0, 0, -1), (1, 0, -1), (0, 1, -1), (-1, 1, 0), (1, 1, -2)]

def dfs(ms):
    mu = sum(m[1] + 2 * m[2] for m in ms)
    if mu <= 2 + 1e-12:
        return c1_ok(ms)
    for i, j in itertools.combinations(range(len(ms)), 2):
        resto = [ms[k] for k in range(len(ms)) if k not in (i, j)]
        vistos = set()
        for obj in OBJS:
            z = compl(ms[i], ms[j], obj)
            if z is None: continue
            key = tuple(round(t, 9) for t in z)
            if key in vistos: continue
            vistos.add(key)
            if dfs(resto + [z]): return True
    return False

if __name__ == "__main__":
    rng = random.Random(int(sys.argv[1]) if len(sys.argv) > 1 else 9)
    for n in (3, 4, 5, 6):
        prob = sin = 0; N = 150 if n <= 4 else 60
        while prob < N:
            ms = []
            for _ in range(n):
                w = sorted([rng.randint(0, 20) for _ in range(3)], reverse=True)
                if sum(w) == 0: w[0] = 1
                ms.append(tuple(x / sum(w) for x in w))
            if sum(m[1] + m[2] for m in ms) <= 1 or sum(m[1] + 2*m[2] for m in ms) <= 2: continue
            prob += 1
            if not dfs(ms):
                sin += 1
                if sin <= 2: print("SIN", [tuple(round(x, 3) for x in m) for m in ms], flush=True)
        print(f"n={n}: {sin}/{N} sin cadena de fusiones hasta c=1", flush=True)
