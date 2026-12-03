"""Experimento 71 (intento 49): regla R5 de incompatibilidad entre tipos permitidos.
Dos (o tres) tipos permitidos son INCOMPATIBLES si, para TODA ubicación relativa de sus valores genéricos
(coordenadas genéricas compartidas o no), los puntos materializados (junto con un presente, opcionalmente)
admiten una mejora lexicográfica (hay_mejora).  En el lexicográfico óptimo no pueden coexistir.
Nodo cerrado si el MILP  {w ley sobre tipos con las restricciones de primal(), z binarias, w_t <= z_t,
sum_{t in I} z_t <= |I|-1 para cada incompatible I}  es infactible.
No modifica exp65: lo importa."""
import itertools, sys, time
import numpy as np
from scipy.optimize import milp, LinearConstraint, Bounds
import exp65_prueba_ciclos as M, exp67_mu_mayor_3 as E

def ubicaciones(frs, K):
    """Todas las materializaciones (salvo simetría) de varios multisets genéricos en coordenadas K, K+1, ...
    Cada multiset ocupa coordenadas distintas entre sí; entre multisets pueden compartir."""
    res = []
    def rec(i, usadas, acc):
        if i == len(frs):
            res.append(list(acc)); return
        fr = frs[i]
        # coordenadas posibles: las ya usadas (0..usadas-1) o nuevas (usadas, usadas+1, ...), en forma canónica
        def asignar(j, ocup, nuevas, asig):
            if j == len(fr):
                rec(i + 1, usadas + nuevas, acc + [tuple(asig)]); return
            for cpos in list(range(usadas)) + [usadas + nuevas]:
                if cpos in ocup: continue
                asignar(j + 1, ocup | {cpos}, nuevas + (cpos == usadas + nuevas), asig + [(cpos, fr[j])])
        asignar(0, frozenset(), 0, [])
    rec(0, 0, [])
    return res

def materializa_juntos(tipos, K):
    frs = [t[1] for t in tipos]
    for ub in ubicaciones(frs, K):
        G = 1 + max([c for asig in ub for c, _ in asig], default=-1)
        pts = []
        for t, asig in zip(tipos, ub):
            v = [0] * G
            for c, val in asig: v[c] = val
            pts.append(tuple(t[0]) + tuple(v))
        yield pts

def incompatible(tipos, extra, K):
    for pts in materializa_juntos(tipos, K):
        G = len(pts[0]) - K
        todos = pts + [tuple(e) + (0,) * G for e in extra]
        if not M.hay_mejora(todos): return False
    return True

def incompatibles(est, T, triples=True, maxpts=4):
    """Conjuntos de 2 o 3 tipos libres que, junto con a lo sumo (maxpts - tamaño) presentes, son incompatibles."""
    pres = [(p, ()) for p in est.presentes]
    libres = [t for t in T if t not in pres]
    I = []
    def prueba(S):
        for r in range(0, maxpts - len(S) + 1):
            for extra in itertools.combinations(est.presentes, r):
                if incompatible(list(S), list(extra), est.K): return True
        return False
    for a, b in itertools.combinations(libres, 2):
        if prueba((a, b)): I.append((a, b))
    if triples:
        par = set(I)
        for a, b, c in itertools.combinations(libres, 3):
            if (a, b) in par or (a, c) in par or (b, c) in par: continue
            if prueba((a, b, c)): I.append((a, b, c))
    return I

def milp_factible(est, T, I, U=1e4):
    """Versión cónica: w >= 0 sin normalizar, w_presente >= 1, w_t <= U z_t.  Guía (no prueba): la prueba final
    es un certificado de Farkas exacto por cada conjunto independiente maximal."""
    N = len(T); K = est.K
    rows = []; lo = []; hi = []
    def add(r, l, h): rows.append(list(r) + [0] * (2 * N - len(r))); lo.append(l); hi.append(h)
    for k in range(K):
        for v in range(3):
            add([(t[0][k] == v + 1) - (t[0][k] == v) for t in T], -np.inf, 0)
    for v in (1, 2):
        add([t[1].count(v + 1) - t[1].count(v) for t in T], -np.inf, 0)
    if M.MEDIA is not None: add([M.MEDIA - sum(t[0]) - sum(t[1]) for t in T], -np.inf, 0)
    if M.MEDIA_SUP is not None: add([sum(t[0]) + sum(t[1]) - M.MEDIA_SUP for t in T], -np.inf, 0)
    for p in est.presentes:
        add([1.0 if t == (p, ()) else 0 for t in T], 1, np.inf)
    for i in range(N):   # w_i - U z_i <= 0
        r = [0] * (2 * N); r[i] = 1; r[N + i] = -U; rows.append(r); lo.append(-np.inf); hi.append(0)
    idx = {t: i for i, t in enumerate(T)}
    for S in I:
        r = [0] * (2 * N)
        for t in S: r[N + idx[t]] = 1
        rows.append(r); lo.append(-np.inf); hi.append(len(S) - 1)
    integ = [0] * N + [1] * N
    ub = [U] * N + [1] * N
    res = milp(np.zeros(2 * N), constraints=LinearConstraint(np.array(rows, float), lo, hi),
               integrality=integ, bounds=Bounds(0, ub), options={"time_limit": 600})
    if res.status == 0:
        tot = sum(res.x[:N])
        return [(T[i], round(res.x[i] / tot, 4)) for i in range(N) if res.x[i] > 1e-9]
    return res.message

def clase(c, x, y, triples=True):
    # mismos ajustes que exp67 'c G media extremos': x = punto de suma mínima, y = de suma máxima
    M.f2 = E.fk(c); M.MEDIA = c; M.MEDIA_SUP = c + 1
    M.SMIN = max(sum(y) - 3, sum(x)); M.SMAX = min(sum(x) + 3, sum(y))
    est = M.Estado(len(x), [tuple(x), tuple(y)], [])
    if not M.cerrar_presentes(est): return "cerrada: mejora entre presentes"
    T = M.permitidos(est)
    if any((p, ()) not in T for p in est.presentes): return "cerrada: presente excluido por R1-R3"
    t0 = time.time(); I = incompatibles(est, T, triples)
    print(f"   K={est.K} presentes={est.presentes} |T|={len(T)} incompatibles={len(I)} ({time.time()-t0:.0f}s)", flush=True)
    return milp_factible(est, T, I)

if __name__ == "__main__":
    c = 3
    for x, y in [((3, 0), (2, 3)), ((3, 0), (3, 2)), ((3, 0), (3, 3))]:
        print(x, y, "->", clase(c, x, y, triples=("sin3" not in sys.argv)), flush=True)


# ---------------------------------------------------------------------------------------------------------------
# Prueba exacta: ramificación sobre los conjuntos incompatibles, con hojas de Farkas exactas (M.certificado).
# Nodo = conjunto de tipos excluidos (hipótesis sobre pi-barra: ningún punto de ese tipo en su soporte).
# Si no hay certificado, se toma una solución primal y un incompatible I contenido en su soporte; como no todos los
# tipos de I pueden estar en supp(pi-barra), se ramifica: excluir I[0] | excluir I[1] | ... (cubre todos los casos).
REGISTRO = []

def primal_sobre(est, tipos):
    return M.primal(est, tipos)

VISTOS = {}

def bb(est, T, I, excl=frozenset(), prof=0, maxprof=12, ruta=()):
    """Memoizado por el conjunto de excluidos (el orden de las exclusiones no importa)."""
    if excl in VISTOS: return VISTOS[excl]
    r = bb_(est, T, I, excl, prof, maxprof, ruta)
    VISTOS[excl] = r
    return r

def bb_(est, T, I, excl, prof, maxprof, ruta):
    tipos = [t for t in T if t not in excl]
    pres = [(p, ()) for p in est.presentes]
    if any(p in excl for p in pres):
        REGISTRO.append((ruta, "presente excluido")); return True
    cert = M.certificado(est, tipos)
    if cert is not None and cert != "inexacto":
        REGISTRO.append((ruta, "Farkas exacto", [str(v) for v in cert])); return True
    if prof >= maxprof:
        REGISTRO.append((ruta, "ABIERTA")); return False
    w = M.primal(est, tipos)
    if w is None:
        REGISTRO.append((ruta, "ABIERTA (primal infactible sin certificado)")); return False
    sop = {t for t, v in zip(tipos, w) if v > 1e-9} | set(pres)
    cand = [S for S in I if all(t in sop for t in S) and not any(t in excl for t in S)]
    if not cand:
        REGISTRO.append((ruta, "ABIERTA (sin incompatible en el soporte)", sorted(sop))); return False
    S = min(cand, key=len)
    # nodo interno: se registra E (excluidos) y el incompatible I elegido, para certificar el árbol sin re-ejecutar
    REGISTRO.append((ruta, "nodo interno", sorted(excl), S))
    ok = True
    for t in S:
        ok &= bb(est, T, I, excl | {t}, prof + 1, maxprof, ruta + (t,))
        if not ok: return False
    return True

def probar(c, x, y, maxprof=12):
    M.f2 = E.fk(c); M.MEDIA = c; M.MEDIA_SUP = c + 1
    M.SMIN = max(sum(y) - 3, sum(x)); M.SMAX = min(sum(x) + 3, sum(y))
    est = M.Estado(len(x), [tuple(x), tuple(y)], [])
    if not M.cerrar_presentes(est): return "CERRADA (mejora entre presentes)"
    T = M.permitidos(est)
    if any((p, ()) not in T for p in est.presentes): return "CERRADA (presente excluido por R1-R3)"
    I = incompatibles(est, T, True)
    REGISTRO.clear(); VISTOS.clear()
    ok = bb(est, T, I, maxprof=maxprof)
    nint = sum(1 for r in REGISTRO if r[1] == "nodo interno")
    return ("CERRADA" if ok else "ABIERTA") + f" (hojas {len(REGISTRO) - nint}, nodos internos {nint}, |T|={len(T)}, |I|={len(I)})"
