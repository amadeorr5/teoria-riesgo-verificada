"""Experimento 22: versión discreta de Wang & Wang (2011) para pmf decrecientes.
Pregunta: con pmf decrecientes f_i en {0..L_i}, ¿S ∈ {c, c+1} es alcanzable SII la ley de dos puntos
T_c (en {c,c+1} con media mu) no viola la cota del Lema, es decir E(T_c - k)_+ >= psi(k) para todo k?
(psi = cota de colas excluyentes, superior e inferior.)  Si vale, es el análogo discreto de la
"joint mixability" de densidades monótonas, la pieza que usa JHW 2016 para el cuerpo."""
import sys, random, itertools
import numpy as np
from scipy import optimize
if __name__ == "__main__":
    rng = random.Random(int(sys.argv[3]) if len(sys.argv) > 3 else 1)
    N = int(sys.argv[1]); n = int(sys.argv[2]); LMAX = int(sys.argv[4]) if len(sys.argv) > 4 else 4
def dec(L):
    w = sorted((rng.randint(1, 30) for _ in range(L + 1)), reverse=True); s = sum(w); return [x / s for x in w]
def alcanzable(margs, c):
    pts = [x for x in itertools.product(*[range(len(m)) for m in margs]) if sum(x) in (c, c + 1)]
    if not pts: return False
    A = [[1.0 if x[i] == v else 0 for x in pts] for i, m in enumerate(margs) for v in range(len(m))]
    b = [v for m in margs for v in m]
    r = optimize.linprog(np.zeros(len(pts)), A_eq=A, b_eq=b, bounds=(0, None), method="highs")
    return r.status == 0
def lema_ok(margs, c, mu):
    B = sum(len(m) - 1 for m in margs)
    for k in range(0, B + 1):
        T = (mu - c) * max(c + 1 - k, 0) + (1 - (mu - c)) * max(c - k, 0)
        up = sum(v * max(j - k, 0) for m in margs for j, v in enumerate(m))
        lo = mu - k + sum(v * max(len(m) - 1 - j - (B - k), 0) for m in margs for j, v in enumerate(m))
        if T < max(max(mu - k, 0), up, lo) - 1e-9: return False
    return True
if __name__ == "__main__":
    tabla = {(True, True): 0, (True, False): 0, (False, True): 0, (False, False): 0}; contra = []
    for it in range(N):
        margs = [dec(rng.randint(1, LMAX)) for _ in range(n)]
        mu = sum(j * v for m in margs for j, v in enumerate(m)); c = int(mu)
        a, l = alcanzable(margs, c), lema_ok(margs, c, mu)
        tabla[(a, l)] += 1
        if a != l and len(contra) < 5: contra.append(([[round(v, 3) for v in m] for m in margs], c, round(mu, 3), "alcanzable" if a else "no alcanzable"))
    print(f"n={n} L<={LMAX}: (alcanzable, lema_ok) ->", tabla); print("discrepancias:", contra)
