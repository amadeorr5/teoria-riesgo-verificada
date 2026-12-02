"""Experimento 06: el contraejemplo unimodal más chico y la clase de pmf decrecientes.

(a) Picos con soporte {0..L}, L = 2..5, n = 3: moda con peso alto, colas planas de peso 1.
    Búsqueda exhaustiva sobre (posición de la moda, peso de la moda) en una grilla chica.
(b) pmf decrecientes (moda en 0): picos en 0 y decrecientes al azar. Análogo discreto de
    Bernard, Jiang & Wang (2014), que prueban existencia con densidades decrecientes.
Todo candidato se certifica en exacto.
"""
import itertools, json, random, sys
from fractions import Fraction as Fr
from lp_comun import gap
from certificado import certificar, verificar


def norm(ws):
    s = sum(ws)
    return [Fr(x) / s for x in ws]


def pico(L, moda, alto):
    return norm([alto if j == moda else 1 for j in range(L + 1)])


def probar(margs):
    t, mk, w, _ = gap(margs)
    if t > 1e-7 and sum(v > 1e-7 for v in w.values()) >= 2:
        c = certificar(margs, w)
        if c["valido"]:
            return verificar(margs, c), c
    return None, None


if __name__ == "__main__":
    salida = {"picos": {}, "decrecientes": {}}
    altos = [2, 3, 4, 5, 8, 10, 20, 50, 100]
    for L in range(2, 6):
        hallados = []
        opciones = [(m, a) for m in range(L + 1) for a in altos]
        for terna in itertools.combinations_with_replacement(opciones, 3):
            margs = [pico(L, m, a) for m, a in terna]
            margen, c = probar(margs)
            if margen:
                hallados.append({"terna": terna, "margen": str(margen), "pesos": {k: str(v) for k, v in c["w"].items()}})
        hallados.sort(key=lambda h: -Fr(h["margen"]))
        salida["picos"][L] = {"ternas": len(list(itertools.combinations_with_replacement(opciones, 3))),
                              "contraejemplos": len(hallados), "mejores": hallados[:5]}
        print(f"picos L={L}: {len(hallados)} contraejemplos certificados", hallados[:2], flush=True)
    rng = random.Random(5)
    for L in (3, 4, 5, 6):
        n_ok = 0
        for _ in range(400):
            margs = []
            for _ in range(3):
                if rng.random() < 0.5:
                    margs.append(pico(L, 0, rng.choice(altos)))
                else:
                    ws = sorted((rng.randint(1, 30) for _ in range(L + 1)), reverse=True)
                    margs.append(norm(ws))
            margen, _ = probar(margs)
            n_ok += margen is not None
        salida["decrecientes"][L] = {"probados": 400, "contraejemplos": n_ok}
        print(f"decrecientes L={L}: {n_ok} contraejemplos en 400", flush=True)
    with open("exp06_resultados.json", "w", encoding="utf-8") as f:
        json.dump(salida, f, indent=1, default=str)
