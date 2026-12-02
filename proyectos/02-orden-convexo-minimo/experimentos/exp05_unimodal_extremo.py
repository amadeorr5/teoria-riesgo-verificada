"""Experimento 05: búsqueda dura de contraejemplos UNIMODALES (y log-cóncavos).

Generadores con formas extremas:
  pico      moda con casi toda la masa y colas planas largas (imita "átomos + huecos")
  meseta    escalones con mesetas de pesos iguales
  geom      pesos geométricos con cocientes al azar en [1/20, 20], ordenados para ser unimodales
Además n = 4 con soporte chico. Todo candidato se certifica en exacto (certificado.py).

Uso: ../../../.venv/Scripts/python exp05_unimodal_extremo.py [N] [L] [n] [semilla]
"""
import json, random, sys, time
from fractions import Fraction as Fr
from lp_comun import gap
from certificado import certificar, verificar

N = int(sys.argv[1]) if len(sys.argv) > 1 else 500
L = int(sys.argv[2]) if len(sys.argv) > 2 else 6
NV = int(sys.argv[3]) if len(sys.argv) > 3 else 3
rng = random.Random(int(sys.argv[4]) if len(sys.argv) > 4 else 11)


def norm(ws):
    s = sum(ws)
    return [Fr(x) / s for x in ws]


def a_unimodal(ws, moda):
    izq = sorted(ws[:moda]); der = sorted(ws[moda + 1:], reverse=True)
    top = max(ws)
    return izq + [top] + der


def es_unimodal(p):
    i = 0
    while i + 1 < len(p) and p[i + 1] >= p[i]:
        i += 1
    return all(p[j + 1] <= p[j] for j in range(i, len(p) - 1))


def pico():
    moda = rng.randrange(L + 1)
    cola = rng.choice([1, 1, 2])
    ws = [cola] * (L + 1)
    ws[moda] = rng.choice([5, 20, 100, 1000])
    return norm(ws)


def meseta():
    moda = rng.randrange(L + 1)
    ws = [0] * (L + 1)
    niveles = sorted(rng.sample(range(1, 30), 3))
    ws[moda] = niveles[-1]
    for j in range(moda - 1, -1, -1):
        ws[j] = rng.choice([v for v in niveles if v <= ws[j + 1]])
    for j in range(moda + 1, L + 1):
        ws[j] = rng.choice([v for v in niveles if v <= ws[j - 1]])
    return norm(ws)


def geom():
    ws = [Fr(1)]
    for _ in range(L):
        ws.append(ws[-1] * Fr(rng.randint(1, 20), rng.randint(1, 20)))
    return norm(a_unimodal(ws, rng.randrange(L + 1)))


def logc():
    r = sorted((Fr(rng.randint(1, 40), rng.randint(1, 40)) for _ in range(L)), reverse=True)
    ps = [Fr(1)]
    for x in r:
        ps.append(ps[-1] * x)
    return norm(ps)


if __name__ == "__main__":
    salida, t0 = {}, time.time()
    for nombre, gen in [("pico", pico), ("meseta", meseta), ("geom", geom), ("logc", logc)]:
        cert, cand, gmax = [], 0, 0.0
        for _ in range(N):
            margs = [gen() for _ in range(NV)]
            assert all(es_unimodal(m) for m in margs)
            t, mk, w, _ = gap(margs)
            gmax = max(gmax, t)
            if t > 1e-6 and sum(v > 1e-6 for v in w.values()) >= 2:
                cand += 1
                c = certificar(margs, w)
                if c["valido"]:
                    verificar(margs, c)
                    cert.append({"margs": [[str(v) for v in m] for m in margs], "margen": str(c["margen"])})
                    print("CONTRAEJEMPLO UNIMODAL", cert[-1], flush=True)
        salida[nombre] = {"probados": N, "candidatos": cand, "certificados": len(cert), "gap_max": gmax, "ejemplos": cert[:5]}
        print(f"{nombre:7s}: {N} probados (L={L}, n={NV}), {cand} candidatos, {len(cert)} certificados, gap max {gmax:.1e}", flush=True)
    print(f"{time.time()-t0:.0f}s")
    with open(f"exp05_resultados_L{L}_n{NV}.json", "w", encoding="utf-8") as f:
        json.dump(salida, f, indent=1)
