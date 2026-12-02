"""Experimento 12: apilado puro de 2n arcos (F_i de largo alpha_i, G_i de largo q_i) en algún orden.
Condición por riesgo: (inicio(G_i) - inicio(F_i)) mod 1 en [0, p_i]  (G_i plegado dentro de F_i).
Si se cumple, X_i = 1{F_i} + 1{G_i} tiene ley (r_i, p_i, q_i) y S = cobertura del apilado en {floor mu, ceil mu}.
Busca un orden válido por fuerza bruta (n <= 4) y prueba reglas candidatas.
"""
import itertools, random, sys
from fractions import Fraction as Fr

def valido(pq, orden):
    pos, ini = Fr(0), {}
    for tipo, i in orden:
        ini[(tipo, i)] = pos
        pos += (pq[i][0] + pq[i][1]) if tipo == "F" else pq[i][1]
    return all((ini[("G", i)] - ini[("F", i)]) % 1 <= pq[i][0] for i in range(len(pq)) if pq[i][1] > 0)

def busca(pq):
    n = len(pq)
    arcs = [("F", i) for i in range(n)] + [("G", i) for i in range(n)]
    for perm in itertools.permutations(arcs[1:]):
        o = (arcs[0],) + perm
        if valido(pq, o):
            return o
    return None

if __name__ == "__main__":
    rng = random.Random(int(sys.argv[1]) if len(sys.argv) > 1 else 5)
    for n in (2, 3, 4):
        sin, prob = 0, 0
        N = 200 if n < 4 else 60
        while prob < N:
            pq = []
            for _ in range(n):
                w = sorted([rng.randint(0, 20) for _ in range(3)], reverse=True)
                if sum(w) == 0: w[0] = 1
                s = sum(w); pq.append((Fr(w[1], s), Fr(w[2], s)))
            if sum(p + q for p, q in pq) <= 1:
                continue
            prob += 1
            o = busca(pq)
            if o is None:
                sin += 1
                if sin <= 3: print("SIN ORDEN", [(str(p), str(q)) for p, q in pq])
        print(f"n={n}: {sin}/{N} sin apilado válido", flush=True)
