"""Experimento 68 (intento 48): GAP(3,3) en instancias al azar con n entre 4 y 7 y mu en [3,4)."""
import sys
from exp59_hueco_aleatorio import gap_test
from exp58_afirmacion_Z import dec, rng
if __name__ == "__main__":
    tab = {}; malos = []
    for it in range(int(sys.argv[1]) if len(sys.argv) > 1 else 150):
        n = rng.randint(4, 7); ms = [dec(rng.randint(1, 3)) for _ in range(n)]
        mu = sum(j * v for m in ms for j, v in enumerate(m))
        if not 3 <= mu < 4: continue
        ok, lo, hi = gap_test(ms, k=3)
        tab[ok] = tab.get(ok, 0) + 1
        if not ok and len(malos) < 3: malos.append(([[round(v, 3) for v in m] for m in ms], lo, hi))
        print(it, ok, flush=True)
    print("GAP(3,3), mu en [3,4):", tab, malos)
