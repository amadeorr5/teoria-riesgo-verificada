"""exp71 sobre la clase x = 3e_m, y = 3e_m + 2e_i con incompatibles de hasta maxpts puntos (argv[1])."""
import sys
import exp71_incompatibles as X
if __name__ == "__main__":
    mp = int(sys.argv[1]) if len(sys.argv) > 1 else 5
    prof = int(sys.argv[2]) if len(sys.argv) > 2 else 16
    orig = X.incompatibles
    X.incompatibles = lambda est, T, triples=True: orig(est, T, triples, maxpts=mp)
    print("maxpts", mp, "->", X.probar(3, (3, 0), (3, 2), maxprof=prof), flush=True)
    for r in X.REGISTRO: print("    ", r, flush=True)
