"""Intento 54: R5 perezosa (exp76) + propagación de R3 a las exclusiones de rama.
En cada nodo, con E = tipos excluidos (hipótesis sobre pi-barra), se quita además todo tipo t que tenga un
intercambio neutro con un presente cuyo producto sea un tipo excluido o no permitido: el producto estaría en
supp(pi-barra) (Lema 1 con epsilon < min, soporte maximal de pi-barra). Es la misma R3 del motor de exp65, que
la revisión de K3 validó con la elección de pi-barra. No modifica exp65/exp71/exp76.
Uso: exp78_r5_r3.py c maxpts prof "x;y" ..."""
import itertools, sys
import exp65_prueba_ciclos as M, exp67_mu_mayor_3 as E
import exp76_r5_perezoso as P

REG = []; VISTOS = {}

def productos_neutros(est, T):
    K = est.K; pres_tipos = {(p, ()) for p in est.presentes}; prods = {}
    for t in T:
        if t in pres_tipos: continue
        v = M.materializar(t, K); L = len(v); s = set()
        for q in est.presentes:
            qq = M.pad(q, L)
            for a2, b2 in M.swaps_par(v, qq):
                if M.mejora_o_neutro([sum(v), sum(qq)], [sum(a2), sum(b2)]) == "neutro":
                    s.add(M.tipo_de(a2, K)); s.add(M.tipo_de(b2, K))
        prods[t] = s - pres_tipos
    return prods

def vivos(T, excl, prods):
    ok = {t: (t not in excl) for t in T}
    cambio = True
    while cambio:
        cambio = False
        for t, s in prods.items():
            if ok.get(t) and any(not ok.get(tz, False) for tz in s):
                ok[t] = False; cambio = True
    return [t for t in T if ok[t]]

def bb(est, T, prods, excl, prof, maxprof, maxpts, ruta):
    if excl in VISTOS: return VISTOS[excl]
    pres = [(p, ()) for p in est.presentes]
    tipos = vivos(T, excl, prods)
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
    sop = [t for t, v in zip(tipos, w) if v > 1e-9 and t not in pres]
    S = None
    for k in (2, 3):
        for cand in itertools.combinations(sorted(sop), k):
            if k == 3 and any(P.es_incompatible(est, par, maxpts) for par in itertools.combinations(cand, 2)): continue
            if P.es_incompatible(est, cand, maxpts): S = cand; break
        if S: break
    if S is None:
        REG.append((ruta, "ABIERTA (sin incompatible en el soporte)", sorted(sop))); return False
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
    prods = productos_neutros(est, T)
    ok = bb(est, T, prods, frozenset(), 0, maxprof, maxpts, ())
    nint = sum(1 for r in REG if r[1] == "nodo interno")
    return ("CERRADA" if ok else "ABIERTA") + f" (hojas {len(REG) - nint}, nodos internos {nint}, |T|={len(T)}, presentes {len(est.presentes)})"

if __name__ == "__main__":
    c = int(sys.argv[1]); mp = int(sys.argv[2]); prof = int(sys.argv[3])
    for arg in sys.argv[4:]:
        xs, ys = arg.split(";")
        x = tuple(int(v) for v in xs.split(",")); y = tuple(int(v) for v in ys.split(","))
        print("c=%d x=%s y=%s maxpts=%d ->" % (c, x, y, mp), probar(c, x, y, mp, prof), flush=True)
        for r in REG: print("    ", r, flush=True)
