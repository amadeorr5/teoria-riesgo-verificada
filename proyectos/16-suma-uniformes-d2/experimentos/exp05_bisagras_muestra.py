"""Exp05 (R5): como exp04 pero con escaleras al azar (r >= 2) en la grilla 1/m."""
import sys, numpy as np
from exp04_bisagras import mejor
m, k, cant = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]); rng = np.random.default_rng(11)
malos = 0; peor = 9
for _ in range(cant):
    r = int(rng.integers(2, min(m - 1, 9) + 1))
    eta = sorted(rng.choice(np.arange(1, m), size=r, replace=False) / m)
    v = mejor(eta, k, rng); peor = min(peor, v)
    if v < -1e-4: malos += 1; print("sin certificado:", [round(e * m) for e in eta], round(v, 5), flush=True)
print(f"m={m} bisagras={k}: {cant - malos}/{cant} certificadas; peor margen {peor:.5f}")
