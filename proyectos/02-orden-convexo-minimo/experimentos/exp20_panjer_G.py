"""Experimento 20: con marginales de Panjer, ¿el mínimo convexo es la ley explícita G (Lema de colas excluyentes)?
Para cada caso: m_k del LP contra la transformada stop-loss de las leyes G (una y dos colas).
Si coincide en todo k, el mínimo es explícito: colas excluyentes + cuerpo en dos enteros."""
import sys, random
from lp_comun import mk_todos
from cota_G import leyes_G, leyes_G2, stoploss
import exp19_panjer as E
N = int(sys.argv[1]); n = int(sys.argv[2])
E.rng = random.Random(int(sys.argv[3]))
si = no = 0; ejemplos = []
for it in range(N):
    leyes = [E.ley() for _ in range(n)]
    margs = [l[1] for l in leyes]
    try: mk = mk_todos(margs)
    except AssertionError: continue
    cand = [l for _, l in leyes_G(margs)] + [l for _, l in leyes_G2(margs)]
    ok = any(all(abs(float(stoploss(g, k)) - mk[k]) < 1e-6 for k in mk) for g in cand)
    if ok: si += 1
    else:
        no += 1
        if len(ejemplos) < 8: ejemplos.append([l[0] for l in leyes])
print(f"n={n}: mínimo = ley G en {si}, distinto en {no}"); print("ejemplos distintos:", ejemplos)
