"""Experimento 03: ¿qué hipótesis sobre las marginales garantiza el mínimo en orden convexo?

Marginales aleatorias racionales en {0, ..., L}, n = 3, de tres clases:
  dispersa     2 o 3 átomos en posiciones al azar (control: ahí se conocen contraejemplos)
  arbitraria   pesos enteros al azar (puede haber ceros internos)
  positiva     pesos enteros >= 1 en todo {0..L} (sin huecos, no necesariamente unimodal)
  unimodal     pesos que suben y después bajan, sin ceros internos
  logconcava   p_j = p_{j-1} r_j con cocientes r_j no crecientes (incluye binomial, Poisson, BN)
Cada candidato (gap > 1e-6 con peso dual repartido en >= 2 valores de k) se CERTIFICA en exacto.
Solo cuentan como contraejemplos los certificados.

Uso: ../../../.venv/Scripts/python exp03_clases_aleatorias.py [n_por_clase] [L] [semilla]
"""
import json, random, sys, time
from fractions import Fraction as Fr
from lp_comun import gap
from certificado import certificar, verificar

N = int(sys.argv[1]) if len(sys.argv) > 1 else 300
L = int(sys.argv[2]) if len(sys.argv) > 2 else 4
rng = random.Random(int(sys.argv[3]) if len(sys.argv) > 3 else 1)


def norm(ws):
    s = sum(ws)
    return [Fr(x) / s for x in ws]


def arbitraria():
    while True:
        ws = [rng.choice([0, 0, 1, 2, 3, 5]) for _ in range(L + 1)]
        if sum(ws) and ws[-1]:
            return norm(ws)


def unimodal():
    moda = rng.randrange(L + 1)
    ws = [0] * (L + 1)
    ws[moda] = rng.randint(4, 9)
    for j in range(moda - 1, -1, -1):
        ws[j] = rng.randint(1, ws[j + 1])
    for j in range(moda + 1, L + 1):
        ws[j] = rng.randint(1, ws[j - 1])
    return norm(ws)


def logconcava():
    r = sorted((Fr(rng.randint(1, 12), rng.randint(1, 6)) for _ in range(L)), reverse=True)
    ps = [Fr(1)]
    for x in r:
        ps.append(ps[-1] * x)
    return norm(ps)


def dispersa():
    k = rng.choice([2, 3])
    sop = sorted(rng.sample(range(L + 1), k))
    if 0 not in sop:
        sop[0] = 0
    ws = [0] * (L + 1)
    for j in sop:
        ws[j] = rng.randint(1, 3)
    return norm(ws)


def positiva():
    return norm([rng.randint(1, 9) for _ in range(L + 1)])


import os
_todas = {"dispersa": dispersa, "arbitraria": arbitraria, "positiva": positiva, "unimodal": unimodal, "logconcava": logconcava}
_sel = os.environ.get("CLASES")
clases_ = {k: v for k, v in _todas.items() if not _sel or k in _sel.split(",")}
clases = {"dispersa": dispersa, "arbitraria": arbitraria, "unimodal": unimodal, "logconcava": logconcava}
if __name__ == "__main__":
    salida = {}
    t0 = time.time()
    for nombre, gen in clases_.items():
        cert_ok, cand, gmax = [], 0, 0.0
        for _ in range(N):
            margs = [gen() for _ in range(3)]
            t, mk, w, _ = gap(margs)
            gmax = max(gmax, t)
            if t > 1e-6 and sum(v > 1e-6 for v in w.values()) >= 2:
                cand += 1
                c = certificar(margs, w)
                if c["valido"]:
                    verificar(margs, c)
                    cert_ok.append({"margs": [[str(v) for v in m] for m in margs],
                                    "margen": str(c["margen"]), "margen_float": float(c["margen"]),
                                    "pesos": {k: str(v) for k, v in c["w"].items()}})
        salida[nombre] = {"probados": N, "candidatos": cand, "certificados": len(cert_ok), "gap_max": gmax,
                          "ejemplos": sorted(cert_ok, key=lambda e: -e["margen_float"])[:5]}
        print(f"{nombre:11s}: {N} probados, {cand} candidatos, {len(cert_ok)} contraejemplos certificados, gap max {gmax:.2e}", flush=True)
    print(f"{time.time()-t0:.0f}s")
    with open(f"exp03_resultados_L{L}_{_sel or 'todas'}.json".replace(",", "-"), "w", encoding="utf-8") as f:
        json.dump(salida, f, indent=1)
