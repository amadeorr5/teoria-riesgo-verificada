"""Intento 53: un nivel c completo con R5 perezosa (exp76) en TODAS las clases del catálogo de exp67 (G y B).
Hipótesis de la búsqueda (sobre pi-barra): extremos, c <= mu <= c+1.  Paralelo por clases.
Uso: [MOTOR_R5=exp78_r5_r3] exp77_nivel.py c [procesos] [maxprof]  -> resumen en pantalla y registro completo en exp77_c<c>_registro.txt"""
import sys, time
from multiprocessing import Pool

def una(args):
    c, parte, idx, x, y, maxprof = args
    import importlib, os
    P = importlib.import_module(os.environ.get("MOTOR_R5", "exp76_r5_perezoso"))
    t = time.time()
    r = P.probar(c, x, y, 5, maxprof)
    return (parte, idx, x, y, r, list(P.REG), round(time.time() - t))

if __name__ == "__main__":
    import os
    import exp67_mu_mayor_3 as E
    c = int(sys.argv[1]); np_ = int(sys.argv[2]) if len(sys.argv) > 2 else 4
    mp = int(sys.argv[3]) if len(sys.argv) > 3 else 40
    G = E.catalogo(c, range(0, c + 1), range(c + 2, c + 7)); B = E.catalogo(c, range(0, c), [c + 1])
    tareas = []
    for parte, cl in (("G", G), ("B", B)):
        for i, cls in enumerate(cl):
            tareas.append((c, parte, i, tuple(a for a, b in cls), tuple(b for a, b in cls), mp))
    print("c=%d: %d clases G, %d clases B" % (c, len(G), len(B)), flush=True)
    todas = True
    with Pool(np_) as pool, open("exp77_c%d_registro%s.txt" % (c, os.environ.get("SUFIJO", "")), "w", encoding="utf-8") as fh:
        for parte, i, x, y, r, reg, seg in pool.imap_unordered(una, tareas):
            ok = r.startswith("CERRADA"); todas &= ok
            print("  %s%-3d x=%s y=%s: %s [%ds]" % (parte, i, x, y, r, seg), flush=True)
            fh.write("%s%d x=%s y=%s: %s" % (parte, i, x, y, r) + chr(10))
            for e in reg: fh.write("    %s" % (e,) + chr(10))
            fh.flush()
    print("c=%d: %s" % (c, "TODAS CERRADAS" if todas else "QUEDAN ABIERTAS"), flush=True)
