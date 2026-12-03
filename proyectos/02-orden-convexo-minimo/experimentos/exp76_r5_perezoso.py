"""Intento 53: R5 'perezosa'. Misma regla y misma ramificación que exp71 (que no se modifica), pero los
incompatibles se calculan sólo entre los tipos del soporte de la solución primal de cada nodo (con caché),
en vez de precalcular todos los pares y tríos. Sirve para clases con muchos tipos (|T| ~ 100).
La solidez es la de exp71: un conjunto incompatible (∃ presentes ∀ ubicaciones: mejora) no puede estar
entero en supp(pi-barra); las ramas 'excluir t' para t en I cubren todos los casos.
Uso: exp76_r5_perezoso.py c maxpts prof "x;y"   -> registro con hojas (Farkas exacto) y nodos internos (E, I)."""
import itertools, sys
import exp65_prueba_ciclos as M, exp67_mu_mayor_3 as E
import exp71_incompatibles as X

REG = []; VISTOS = {}; CACHE = {}

def es_incompatible(est, S, maxpts):
    S = tuple(sorted(S))
    if S not in CACHE:
        res = False
        for r in range(0, maxpts - len(S) + 1):
            for extra in itertools.combinations(est.presentes, r):
                if X.incompatible(list(S), list(extra), est.K): res = True; break
            if res: break
        CACHE[S] = res
    return CACHE[S]

def bb(est, T, excl, prof, maxprof, maxpts, ruta):
    if excl in VISTOS: return VISTOS[excl]
    tipos = [t for t in T if t not in excl]
    pres = [(p, ()) for p in est.presentes]
    cert = M.certificado(est, tipos)
    if cert is not None and cert != "inexacto":
        REG.append((ruta, "Farkas exacto", [str(v) for v in cert])); VISTOS[excl] = True; return True
    if prof >= maxprof:
        REG.append((ruta, "ABIERTA")); return False
    w = M.primal(est, tipos)
    if w is None:
        REG.append((ruta, "ABIERTA (primal infactible sin certificado)")); return False
    sop = [t for t, v in zip(tipos, w) if v > 1e-9 and t not in pres]
    S = None
    for k in (2, 3):
        for cand in itertools.combinations(sorted(sop), k):
            if k == 3 and any(es_incompatible(est, par, maxpts) for par in itertools.combinations(cand, 2)): continue
            if es_incompatible(est, cand, maxpts): S = cand; break
        if S: break
    if S is None:
        REG.append((ruta, "ABIERTA (sin incompatible en el soporte)", sorted(sop))); return False
    REG.append((ruta, "nodo interno", sorted(excl), S))
    ok = True
    for t in S:
        ok &= bb(est, T, excl | {t}, prof + 1, maxprof, maxpts, ruta + (t,))
        if not ok: break
    VISTOS[excl] = ok
    return ok

def probar(c, x, y, maxpts=5, maxprof=40):
    M.f2 = E.fk(c); M.MEDIA = c; M.MEDIA_SUP = c + 1
    M.SMIN = max(sum(y) - 3, sum(x)); M.SMAX = min(sum(x) + 3, sum(y))
    est = M.Estado(len(x), [tuple(x), tuple(y)], [])
    if not M.cerrar_presentes(est): return "CERRADA (mejora entre presentes)"
    T = M.permitidos(est)
    if any((p, ()) not in T for p in est.presentes): return "CERRADA (presente excluido por R1-R3)"
    REG.clear(); VISTOS.clear(); CACHE.clear()
    ok = bb(est, T, frozenset(), 0, maxprof, maxpts, ())
    nint = sum(1 for r in REG if r[1] == "nodo interno")
    return ("CERRADA" if ok else "ABIERTA") + f" (hojas {len(REG) - nint}, nodos internos {nint}, |T|={len(T)}, presentes {len(est.presentes)})"

if __name__ == "__main__":
    c = int(sys.argv[1]); mp = int(sys.argv[2]); prof = int(sys.argv[3])
    for arg in sys.argv[4:]:
        xs, ys = arg.split(";")
        x = tuple(int(v) for v in xs.split(",")); y = tuple(int(v) for v in ys.split(","))
        print("c=%d x=%s y=%s maxpts=%d ->" % (c, x, y, mp), probar(c, x, y, mp, prof), flush=True)
        for r in REG: print("    ", r, flush=True)
