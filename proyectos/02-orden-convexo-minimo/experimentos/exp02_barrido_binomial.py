"""Experimento 02: barrido de tres binomiales Bin(m_i, p_i) buscando casos SIN mínimo en orden convexo.

Para cada terna mide t* = min_pi max_k [E_pi(S-k)_+ - m_k] (ver lp_comun.py).
t* > UMBRAL marca un candidato a contraejemplo, que después se certifica con aritmética exacta (exp03).

Uso: ../../../.venv/Scripts/python exp02_barrido_binomial.py [mmax] [paso_p]
"""
import itertools, json, sys, time
from fractions import Fraction
from lp_comun import binom_pmf_frac, gap

MMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 3
DEN = int(sys.argv[2]) if len(sys.argv) > 2 else 10
UMBRAL = 1e-7

opciones = [(m, Fraction(a, DEN)) for m in range(1, MMAX + 1) for a in range(1, DEN)]
t0 = time.time()
res, n, gmax, tmax = [], 0, -1.0, None
for terna in itertools.combinations_with_replacement(opciones, 3):
    if all(m == 1 for m, _ in terna):
        continue  # Bernoulli: siempre existe (control ya hecho)
    margs = [binom_pmf_frac(m, p) for m, p in terna]
    t, mk, w, _ = gap(margs)
    n += 1
    if t > gmax:
        gmax, tmax = t, [(m, str(p)) for m, p in terna]
    if t > UMBRAL:
        res.append({"terna": [(m, str(p)) for m, p in terna], "gap": t,
                    "pesos": {k: v for k, v in w.items() if v > 1e-9}})
        print(f"CANDIDATO {[(m, str(p)) for m, p in terna]}  gap={t:.3e}", flush=True)
print(f"{n} ternas en {time.time()-t0:.0f}s; {len(res)} candidatos; gap maximo {gmax:.2e} en {tmax}")
res.sort(key=lambda r: -r["gap"])
with open(f"exp02_resultados_m{MMAX}_d{DEN}.json", "w", encoding="utf-8") as f:
    json.dump({"ternas": n, "umbral": UMBRAL, "gap_maximo": gmax, "terna_gap_maximo": tmax, "candidatos": res}, f, indent=1)
