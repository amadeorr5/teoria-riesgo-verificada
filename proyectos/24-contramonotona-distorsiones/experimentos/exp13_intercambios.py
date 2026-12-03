"""exp13: ¿qué movida sirve para un argumento de intercambio? Para cada orden π con ≥ 3 extremos interiores
(todas las K! con K = 6, 7), se busca π' con MENOS extremos y C(π') ≤ C(π), dentro de cada familia:
  B: mover un bloque a otra posición;  R: invertir un segmento contiguo;  S: mover un segmento contiguo;
  B+R+S: cualquiera de las tres.
Se reporta la fracción de π (con ≥ 3 extremos) para la que la familia NO tiene tal π' (fallas).
uso: exp13_intercambios.py casos semilla K"""
import numpy as np, itertools, sys
import exp07_dp_cruces as E
C = int(sys.argv[1]); E.rng = rng = np.random.default_rng(int(sys.argv[2])); K = int(sys.argv[3])

def costo(h1, h2, x, p, q):
    T = 1.0; c = x[q[0]]
    for j in range(len(q) - 1): T -= p[q[j]]; c += E.paso(h1, h2, x[q[j + 1]] - x[q[j]], T)
    return c

def vecinos(q):
    n = len(q); B, R, S = set(), set(), set()
    for i in range(n):
        r = q[:i] + q[i + 1:]
        for j in range(n):
            if j != i: B.add(tuple(r[:j] + (q[i],) + r[j:]))
    for i in range(n):
        for j in range(i + 2, n + 1):
            R.add(tuple(q[:i] + q[i:j][::-1] + q[j:]))
            seg = q[i:j]; r = q[:i] + q[j:]
            for k in range(len(r) + 1):
                if k != i: S.add(tuple(r[:k] + seg + r[k:]))
    return {'B': B, 'R': R, 'S': S}

tot = 0; fallas = {'B': 0, 'R': 0, 'S': 0, 'B+R+S': 0}; ejemplos = []
for c in range(C):
    while True:
        h1, h2 = E.h_azar([None, 0.3, 0.1][c % 3]), E.h_azar([None, 0.3, 0.1][c % 3])
        if E.cruces(h1, h2) >= 1: break
    x = np.sort(rng.choice(40, K, replace=False)).astype(float); p = rng.dirichlet(np.ones(K))
    perms = list(itertools.permutations(range(K)))
    cost = {q: costo(h1, h2, x, p, q) for q in perms}; ext = {q: E.extremos([x[k] for k in q]) for q in perms}
    for q in perms:
        if ext[q] < 3: continue
        tot += 1; v = vecinos(q); ok_any = False
        for f in ('B', 'R', 'S'):
            ok = any(ext[r] < ext[q] and cost[r] <= cost[q] + 1e-12 for r in v[f])
            fallas[f] += not ok; ok_any |= ok
        fallas['B+R+S'] += not ok_any
        if not ok_any and len(ejemplos) < 5: ejemplos.append((c, [int(x[k]) for k in q]))
    print(f"caso {c}: acumulado {tot} órdenes con ≥ 3 extremos; fallas {fallas}", flush=True)
print("fallas por familia:", {f: f"{v}/{tot}" for f, v in fallas.items()}); print("ejemplos sin movida:", ejemplos)
