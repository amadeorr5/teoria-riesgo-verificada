"""exp71 sobre la clase x = 3e_m, y = 3e_m + 2e_i con incompatibles de hasta maxpts puntos (argv[1]).
Comando del registro exp71_claseB_5.txt:  python -u exp71_claseB.py 5 30 > exp71_claseB_5.txt
(la profundidad tiene que ser >= 19: con 16 la búsqueda termina ABIERTA)."""
import sys
import exp71_incompatibles as X
if __name__ == "__main__":
    mp = int(sys.argv[1]) if len(sys.argv) > 1 else 5
    prof = int(sys.argv[2]) if len(sys.argv) > 2 else 30   # hace falta prof >= 19; con 16 queda ABIERTA
    orig = X.incompatibles
    X.incompatibles = lambda est, T, triples=True: orig(est, T, triples, maxpts=mp)
    print("maxpts", mp, "->", X.probar(3, (3, 0), (3, 2), maxprof=prof), flush=True)
    for r in X.REGISTRO: print("    ", r, flush=True)
