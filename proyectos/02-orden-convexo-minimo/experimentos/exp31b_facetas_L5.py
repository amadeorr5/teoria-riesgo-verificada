"""Experimento 31b: conjetura H con L mayores (pedido tras R6, X-ray polytope): facetas con coef. > 1?"""
import sys
from exp31_facetas_grandes import facetas
casos = [((5, 4, 3), c) for c in range(2, 11)] + [((6, 5, 2), c) for c in range(2, 12)] + [((5, 5, 4), c) for c in range(2, 7)] + [((6, 6, 6), c) for c in range(3, 10)]
for Ls, c in casos:
    try: coords, fac = facetas(Ls, c)
    except Exception as e: print(Ls, c, "error", str(e)[:50], flush=True); continue
    malos = [f for f in fac if f[0] == "raro" or max(abs(x) for x in f[:-1]) > 1]
    print(Ls, "c=", c, "facetas:", len(fac), "no 0/±1:", len(malos), malos[:2], flush=True)
