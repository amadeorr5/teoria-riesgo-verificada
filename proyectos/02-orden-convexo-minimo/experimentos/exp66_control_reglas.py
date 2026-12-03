"""Experimento 66 (intento 45): controles del motor de prueba exp65.
(1) Control de solidez de las reglas R1-R3: en instancias al azar (n <= 5) se calcula un pi* real (vértice del
    LP lexicográfico) con soporte en S in [2,5]; se toman como presentes dos puntos del soporte, como especiales
    sus coordenadas no nulas y el resto como genéricas; ningún punto del soporte puede quedar excluido.
(2) Control negativo: con monotonía débil (sólo p(0) >= p(1)) GAP es falso (exp56), así que el motor NO debe
    cerrar C6 ni C4."""
import itertools, random, sys
import numpy as np
from scipy.optimize import linprog
import exp65_prueba_ciclos as M
from exp58_afirmacion_Z import dec, rng
def pistar(ms):
    n = len(ms); P = list(itertools.product(*[range(len(m)) for m in ms])); S = np.array([sum(p) for p in P])
    A = []; b = []
    for i in range(n):
        for v in range(len(ms[i])):
            A.append([1.0 if p[i] == v else 0.0 for p in P]); b.append(ms[i][v])
    A = np.array(A); f = np.maximum(S - 2, 0).astype(float)
    m = linprog(f, A_eq=A, b_eq=b, bounds=(0, None), method="highs").fun
    r = linprog((S ** 2).astype(float), A_ub=[f], b_ub=[m + 1e-9], A_eq=A, b_eq=b, bounds=(0, None), method="highs")
    return [tuple(int(v) for v in P[a]) + (0,) * (3 - 3) for a in range(len(P)) if r.x[a] > 1e-9]
if __name__ == "__main__":
    probados = 0; fallas = []
    for it in range(int(sys.argv[1]) if len(sys.argv) > 1 else 150):
        n = rng.randint(2, 5); ms = [dec(rng.randint(1, 3)) + [0.0] * 0 for _ in range(n)]
        ms = [m + [0.0] * (4 - len(m)) for m in ms]
        sop = pistar(ms)
        if not all(2 <= sum(p) <= 5 for p in sop) or len(sop) < 3: continue
        for pres in itertools.combinations(sop, 2):
            # especiales = coordenadas no nulas de los presentes; el resto son genéricas
            esp = [c for c in range(n) if any(q[c] for q in pres)]; gen = [c for c in range(n) if c not in esp]
            K = len(esp)
            est = M.Estado(K, [tuple(q[c] for c in esp) for q in pres], [])
            if not M.cerrar_presentes(est): fallas.append(("presentes", ms, pres)); continue
            perm = set(M.permitidos(est))
            for p in sop:
                t = (tuple(p[c] for c in esp), tuple(sorted((p[c] for c in gen if p[c]), reverse=True)))
                if t not in perm: fallas.append(("excluido", [[round(v, 3) for v in m] for m in ms], pres, p))
            probados += 1
    print("control de solidez: pares probados", probados, "fallas", len(fallas), fallas[:3])
    M.MONO = "p0p1"
    for nom in ("C6", "C4"):
        x, y = M.RAICES[nom]; M.ESTAD.update(hojas=0, nodos=0, abiertas=[])
        ok = M.buscar(M.Estado(len(x), [x, y], []), 0, [], 3)
        print("control negativo", nom, "(debe quedar ABIERTA):", "CERRADA" if ok else "ABIERTA")
