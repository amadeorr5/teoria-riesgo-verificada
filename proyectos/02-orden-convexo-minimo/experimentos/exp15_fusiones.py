"""Experimento 15: inducción por fusiones para marginales decrecientes en {0,1,2}.
Fusión excluyente  Z = X_i + X_j          ({X_i>=1} y {X_j>=1} disjuntos), válida si r_i + r_j >= 1 y Z decreciente.
Fusión complementaria Z = X_i + X_j - 1   (sin pares (0,0) ni (2,2)), Z decreciente; se elige por LP.
Estado terminal: un solo riesgo cuya ley vive en dos enteros consecutivos ({0,1} o {1,2}), o en uno solo.
Busca (DFS) una secuencia de fusiones que llegue a un terminal.
"""
import itertools, random, sys
from fractions import Fraction as Fr
import numpy as np
from scipy import optimize

def dec(z, tol=1e-12):
    r, p, q = z
    return r + tol >= p and p + tol >= q and min(z) >= -tol

def excl(a, b):
    ra, pa, qa = a; rb, pb, qb = b
    if ra + rb < 1 - 1e-12:  # hace falta P(X_i>=1)+P(X_j>=1) <= 1
        return None
    z = (ra + rb - 1, pa + pb, qa + qb)
    return z if dec(z) else None

CELDAS = [(x, y) for x in range(3) for y in range(3) if (x, y) not in ((0, 0), (2, 2))]

def compl(a, b, objetivo):
    """LP sobre el acople 3x3 sin (0,0),(2,2); Z = x + y - 1 decreciente; objetivo: vector sobre (rZ,pZ,qZ)."""
    nv = len(CELDAS)
    A_eq, b_eq = [], []
    for v in range(3):
        A_eq.append([1.0 if x == v else 0 for x, y in CELDAS]); b_eq.append(float(a[v]))
        A_eq.append([1.0 if y == v else 0 for x, y in CELDAS]); b_eq.append(float(b[v]))
    Zrow = lambda z: np.array([1.0 if x + y - 1 == z else 0 for x, y in CELDAS])
    A_ub = [-(Zrow(0) - Zrow(1)), -(Zrow(1) - Zrow(2))]
    cobj = -sum(o * Zrow(z) for z, o in enumerate(objetivo))
    r = optimize.linprog(cobj, A_ub=np.array(A_ub), b_ub=[0, 0], A_eq=np.array(A_eq), b_eq=b_eq, bounds=(0, None), method="highs")
    if r.status != 0:
        return None
    z = tuple(float(Zrow(k) @ r.x) for k in range(3))
    return z

def terminal(ms):
    return len(ms) == 1 and (ms[0][2] < 1e-12 or ms[0][0] < 1e-12)

def dfs(ms, prof=0):
    if terminal(ms):
        return True
    if len(ms) == 1:
        return False
    n = len(ms)
    for i, j in itertools.combinations(range(n), 2):
        resto = [ms[k] for k in range(n) if k not in (i, j)]
        z = excl(ms[i], ms[j])
        cands = [z] if z else []
        for obj in [(0, 1, 2), (0, 0, 1), (0, 1, 0), (1, 0, 0), (0, 1, 1)]:
            z2 = compl(ms[i], ms[j], obj)
            if z2: cands.append(z2)
        for z in cands:
            if dfs(resto + [z], prof + 1):
                return True
    return False

if __name__ == "__main__":
    rng = random.Random(int(sys.argv[1]) if len(sys.argv) > 1 else 7)
    for n in (2, 3, 4, 5):
        prob = sin = 0
        while prob < 150:
            ms = []
            for _ in range(n):
                w = sorted([rng.randint(0, 20) for _ in range(3)], reverse=True)
                if sum(w) == 0: w[0] = 1
                ms.append(tuple(x / sum(w) for x in w))
            if sum(m[1] + m[2] for m in ms) <= 1:
                continue
            prob += 1
            if not dfs(ms):
                sin += 1
                if sin <= 3: print("SIN", [tuple(round(x, 3) for x in m) for m in ms], flush=True)
        print(f"n={n}: {sin}/150 sin secuencia de fusiones", flush=True)
