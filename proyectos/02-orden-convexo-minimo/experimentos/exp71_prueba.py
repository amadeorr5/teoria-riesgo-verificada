"""Corre la prueba exacta de exp71 (ramificación sobre incompatibles + Farkas exacto) en clases de pares dadas."""
import sys
import exp71_incompatibles as X
if __name__ == "__main__":
    # la clase B ((3,0),(3,2)) necesita incompatibles de 5 puntos: ver exp71_claseB.py (registro exp71_claseB_5.txt)
    for x, y in [((3, 0), (2, 3)), ((3, 0), (3, 3))]:
        print(x, y, "->", X.probar(3, x, y), flush=True)
        for r in X.REGISTRO: print("    ", r, flush=True)
