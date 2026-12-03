"""Intento 51: nivel c = 4 con la regla R5 (exp71, sin modificarlo) en las clases que el motor de exp65 deja abiertas.
Uso: exp75_c4_R5.py maxpts prof "x1,x2,..;y1,y2,.." ...  (semántica pi-barra, extremos, 4 <= mu <= 5)."""
import sys
import exp71_incompatibles as X
if __name__ == "__main__":
    mp = int(sys.argv[1]); prof = int(sys.argv[2])
    orig = X.incompatibles
    X.incompatibles = lambda est, T, triples=True: orig(est, T, triples, maxpts=mp)
    for arg in sys.argv[3:]:
        xs, ys = arg.split(";")
        x = tuple(int(v) for v in xs.split(",")); y = tuple(int(v) for v in ys.split(","))
        print("c=4 x=%s y=%s maxpts=%d ->" % (x, y, mp), X.probar(4, x, y, maxprof=prof), flush=True)
        for r in X.REGISTRO: print("    ", r, flush=True)
