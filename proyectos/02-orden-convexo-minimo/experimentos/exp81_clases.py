"""Como exp77_nivel.py, pero sólo para algunas clases del catálogo (por nombre o rango) o para las que faltan
en una salida previa de exp77.  Mismo motor (MOTOR_R5), misma salida y registro con nodos internos.
Uso: [MOTOR_R5=exp80_motor] exp81_clases.py c procesos maxprof etiqueta (--faltan salida_exp77.txt | G68 B0-B40 ...)"""
import sys, re, os
from multiprocessing import Pool
from exp77_nivel import una

if __name__ == "__main__":
    import exp67_mu_mayor_3 as E
    c, np_, mp, etq = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]), sys.argv[4]
    G = E.catalogo(c, range(0, c + 1), range(c + 2, c + 7)); B = E.catalogo(c, range(0, c), [c + 1])
    todas = [(p, i, cl) for p, L in (("G", G), ("B", B)) for i, cl in enumerate(L)]
    if sys.argv[5] == "--faltan":
        hechas = set(re.findall(r"^  ([GB]\d+)", open(sys.argv[6], encoding="utf-8").read(), re.M))
        excl = set(sys.argv[7:])
        elegidas = [t for t in todas if "%s%d" % t[:2] not in hechas and "%s%d" % t[:2] not in excl]
    else:
        quiero = set()
        for a in sys.argv[5:]:
            m = re.fullmatch(r"([GB])(\d+)-[GB](\d+)", a)
            if m: quiero |= {"%s%d" % (m.group(1), k) for k in range(int(m.group(2)), int(m.group(3)) + 1)}
            else: quiero.add(a)
        elegidas = [t for t in todas if "%s%d" % t[:2] in quiero]
    tareas = [(c, p, i, tuple(a for a, b in cl), tuple(b for a, b in cl), mp) for p, i, cl in elegidas]
    print("c=%d: %d clases (%s)" % (c, len(tareas), " ".join("%s%d" % (t[1], t[2]) for t in tareas)), flush=True)
    ok_todas = True
    with Pool(np_) as pool, open("exp81_c%d_%s_registro.txt" % (c, etq), "w", encoding="utf-8") as fh:
        for parte, i, x, y, r, reg, seg in pool.imap_unordered(una, tareas):
            ok = r.startswith("CERRADA"); ok_todas &= ok
            print("  %s%-3d x=%s y=%s: %s [%ds]" % (parte, i, x, y, r, seg), flush=True)
            fh.write("%s%d x=%s y=%s: %s" % (parte, i, x, y, r) + chr(10))
            for e in reg: fh.write("    %s" % (e,) + chr(10))
            fh.flush()
    print("c=%d: %s" % (c, "TODAS CERRADAS" if ok_todas else "QUEDAN ABIERTAS"), flush=True)
