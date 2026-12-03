"""Intento 55: variante de exp78 (R5 + R3 con exclusiones) que ELIGE el conjunto incompatible por peso primal:
entre los pares (y luego tríos) incompatibles del soporte primal, el de mayor peso mínimo w.  Misma regla,
mismas hojas (Farkas exacto sobre vivos(T, excl)); sólo cambia el orden de ramificación.  Usa exp80 (hay_mejora
acelerada).  Uso: exp83_peso.py c prof "x;y" ..."""
import itertools, sys
import exp80_rapido
import exp65_prueba_ciclos as M, exp67_mu_mayor_3 as E
import exp76_r5_perezoso as P
import exp78_r5_r3 as Q

REG = []; VISTOS = {}

def bb(est, T, prods, excl, prof, maxprof, maxpts, ruta):
    if excl in VISTOS: return VISTOS[excl]
    pres = [(p, ()) for p in est.presentes]
    tipos = Q.vivos(T, excl, prods)
    if any(p not in tipos for p in pres):
        REG.append((ruta, "presente excluido (R3 con exclusiones)")); VISTOS[excl] = True; return True
    cert = M.certificado(est, tipos)
    if cert is not None and cert != "inexacto":
        REG.append((ruta, "Farkas exacto", [str(v) for v in cert])); VISTOS[excl] = True; return True
    if prof >= maxprof:
        REG.append((ruta, "ABIERTA")); return False
    w = M.primal(est, tipos)
    if w is None:
        REG.append((ruta, "ABIERTA (primal infactible sin certificado)")); return False
    peso = {t: v for t, v in zip(tipos, w) if v > 1e-9 and t not in pres}
    sop = sorted(peso)
    S = None
    for k in (2, 3):
        cands = sorted(itertools.combinations(sop, k), key=lambda cd: -min(peso[t] for t in cd))
        for cand in cands:
            if k == 3 and any(P.es_incompatible(est, par, maxpts) for par in itertools.combinations(cand, 2)): continue
            if P.es_incompatible(est, cand, maxpts): S = cand; break
        if S: break
    if S is None:
        REG.append((ruta, "ABIERTA (sin incompatible en el soporte)", sop)); return False
    REG.append((ruta, "nodo interno", sorted(excl), S))
    ok = True
    for t in S:
        ok &= bb(est, T, prods, excl | {t}, prof + 1, maxprof, maxpts, ruta + (t,))
        if not ok: break
    VISTOS[excl] = ok
    return ok

def probar(c, x, y, maxpts=5, maxprof=150):
    M.f2 = E.fk(c); M.MEDIA = c; M.MEDIA_SUP = c + 1
    M.SMIN = max(sum(y) - 3, sum(x)); M.SMAX = min(sum(x) + 3, sum(y))
    est = M.Estado(len(x), [tuple(x), tuple(y)], [])
    if not M.cerrar_presentes(est): return "CERRADA (mejora entre presentes)"
    T = M.permitidos(est)
    if any((p, ()) not in T for p in est.presentes): return "CERRADA (presente excluido por R1-R3)"
    REG.clear(); VISTOS.clear(); P.CACHE.clear()
    prods = Q.productos_neutros(est, T)
    ok = bb(est, T, prods, frozenset(), 0, maxprof, maxpts, ())
    nint = sum(1 for r in REG if r[1] == "nodo interno")
    return ("CERRADA" if ok else "ABIERTA") + f" (hojas {len(REG) - nint}, nodos internos {nint}, |T|={len(T)}, presentes {len(est.presentes)})"

if __name__ == "__main__":
    c = int(sys.argv[1]); prof = int(sys.argv[2])
    for arg in sys.argv[3:]:
        xs, ys = arg.split(";")
        x = tuple(int(v) for v in xs.split(",")); y = tuple(int(v) for v in ys.split(","))
        print("c=%d x=%s y=%s (exp83, elección por peso primal) ->" % (c, x, y), probar(c, x, y, 5, prof), flush=True)
        for r in REG: print("    ", r, flush=True)
