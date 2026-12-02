"""Experimento 07: caso HOMOGÉNEO (marginales iguales), el que discuten Bernard, Jiang & Wang (2014, §7).

BJW esperan que la cota sea alcanzable "para todas las densidades unimodales" (caso continuo).
Acá: n copias de una misma pmf unimodal en {0..L}; ¿hay alguna sin suma mínima en orden convexo?
Generadores de exp05 (pico, meseta, geom, logc) y además picos con meseta asimétrica.
Todo candidato se certifica en exacto.

Uso: ../../../.venv/Scripts/python exp07_homogeneo.py [N] [Lmax] [semilla]
"""
import json, random, sys, time
from fractions import Fraction as Fr
from lp_comun import gap
from certificado import certificar, verificar
import exp05_unimodal_extremo as E

N = int(sys.argv[1]) if len(sys.argv) > 1 else 300
LMAX = int(sys.argv[2]) if len(sys.argv) > 2 else 8
rng = random.Random(int(sys.argv[3]) if len(sys.argv) > 3 else 21)


def asim(L):
    """moda alta, meseta de un lado con peso p y del otro con peso q."""
    moda = rng.randrange(L + 1)
    p, q = rng.randint(1, 5), rng.randint(1, 5)
    alto = rng.choice([10, 30, 100, 300])
    return E.norm([alto if j == moda else (p if j < moda else q) for j in range(L + 1)])


if __name__ == "__main__":
    t0 = time.time(); salida = {}
    for n in (3, 4):
        for L in range(3, LMAX + 1):
            if n == 4 and L > 5:
                continue
            E.L = L
            E.rng = rng
            hall, cand = [], 0
            for _ in range(N):
                g = rng.choice([E.pico, E.meseta, E.geom, E.logc, lambda: asim(L)])
                f = g()
                margs = [f] * n
                t, mk, w, _ = gap(margs)
                if t > 1e-7 and sum(v > 1e-7 for v in w.values()) >= 2:
                    cand += 1
                    c = certificar(margs, w)
                    if c["valido"]:
                        verificar(margs, c)
                        hall.append({"f": [str(v) for v in f], "margen": str(c["margen"])})
                        print(f"HOMOGENEO SIN MINIMO n={n} L={L}", hall[-1], flush=True)
            salida[f"n{n}_L{L}"] = {"probados": N, "candidatos": cand, "certificados": len(hall), "ejemplos": hall[:5]}
            print(f"n={n} L={L}: {N} probados, {cand} candidatos, {len(hall)} certificados ({time.time()-t0:.0f}s)", flush=True)
    with open("exp07_resultados.json", "w", encoding="utf-8") as fh:
        json.dump(salida, fh, indent=1)
