"""Revisión independiente del Teorema C3 (nivel c = 3, mu en [3,4)).  Ver ../revision_c3.md.

Código propio: no usa las funciones del autor para verificar.  Las únicas excepciones, marcadas, son
(i) la parte G16/B, donde se CORRE el motor del autor (exp65/exp67) para obtener las hojas, que después se
verifican con código propio; (ii) el control de la parte E, que prueba la función `incompatible` del autor
(junto con la propia) sobre óptimos reales.

Partes:
  A  catálogo de pares (G: 19 clases, B: 7) por fuerza bruta propia.
  M  la DP de "hay reordenamiento que mejora" contra fuerza bruta.
  D1 clases x = 3e_m (exp71): tipos permitidos (R1-R3 propias), incompatibles (R5 propia, con ubicaciones por
     particiones restringidas), los 2646 certificados de Farkas en Q, y cobertura del árbol de exclusiones.
  D2 clases G16 y B (exp72): se corre el motor del autor, se reconstruye cada hoja (presentes, exclusiones de rama)
     y se verifica con código propio; además se verifica que el árbol (+t / -t) es completo.
  E  numérica: LP lexicográfico (f_3, S^2), máx P(S no en {3,4}) en la cara óptima; control de R5 en óptimos reales.
Uso:  python revision_c3.py [A M D1 D2 E]   (sin argumentos corre todo)
"""
import ast, itertools, os, random, re, sys, time
from fractions import Fraction
import numpy as np

AQUI = os.path.dirname(os.path.abspath(__file__))
FALLAS = []

def check(cond, msg):
    print(("OK  " if cond else "MAL ") + msg, flush=True)
    if not cond: FALLAS.append(msg)

# ------------------------------------------------------------------ objetivo y mejoras (propio)
def valor(sumas, c=3):
    return (sum(max(s - c, 0) for s in sumas), sum(s * s for s in sumas))

def sumas_alcanzables(pts):
    """Vectores de sumas alcanzables permutando cada coordenada entre los puntos (DP)."""
    m = len(pts); est = {(0,) * m}
    for col in zip(*pts):
        if len(set(col)) == 1:
            est = {tuple(a + col[0] for a in e) for e in est}; continue
        perms = set(itertools.permutations(col))
        est = {tuple(a + b for a, b in zip(e, pm)) for e in est for pm in perms}
    return est

def mejora(pts, c=3):
    v0 = valor([sum(p) for p in pts], c)
    return any(valor(e, c) < v0 for e in sumas_alcanzables(pts))

def mejora_bruta(pts, c=3):
    v0 = valor([sum(p) for p in pts], c)
    cols = list(zip(*pts))
    for elec in itertools.product(*[list(itertools.permutations(col)) for col in cols]):
        sumas = [sum(e[k] for e in elec) for k in range(len(pts))]
        if valor(sumas, c) < v0: return True
    return False

def scm(x, y):
    d = [b - a for a, b in zip(x, y)]
    for r in range(1, len(d)):
        for I in itertools.combinations(range(len(d)), r):
            a = sum(d[i] for i in I); b = sum(d) - a
            if a * b > 0: return False
    return True

# ------------------------------------------------------------------ A: catálogo
def canon(x, y):
    return tuple(sorted(((a, b) for a, b in zip(x, y) if (a, b) != (0, 0)), reverse=True))

def catalogo(sx, sy, nmax=7):
    out = set()
    for n in range(1, nmax + 1):
        # x con a lo sumo 3 coordenadas no nulas (S(x) <= 3); se enumeran x ordenados y luego y libre
        for xs in itertools.product(range(4), repeat=min(n, 3)):
            if sum(xs) not in sx: continue
            x = tuple(xs) + (0,) * (n - len(xs))
            for y in itertools.product(range(4), repeat=n):
                if sum(y) in sy and scm(x, y): out.add(canon(x, y))
    return out

def parte_A():
    G = catalogo(range(0, 4), range(5, 13), nmax=6)
    B = catalogo(range(0, 3), [4], nmax=6)
    autorG = ["(1,1,0)(1,1,3)", "(1,1,1,0)(1,1,0,3)", "(1,1,1,0)(1,1,1,2)", "(1,1,1,0)(1,1,1,3)", "(1,1,1)(3,1,1)",
              "(2,1,0,0)(0,1,2,2)", "(2,1,0)(0,3,2)", "(2,1,0)(1,1,3)", "(2,0)(2,3)", "(2,1,0)(2,0,3)", "(2,1,0)(2,1,2)",
              "(2,1,0)(2,1,3)", "(2,1)(2,3)", "(3,0,0)(0,3,2)", "(3,0,0)(0,3,3)", "(3,0,0)(1,2,2)",
              "(3,0)(2,3)", "(3,0)(3,2)", "(3,0)(3,3)"]
    autorB = ["(1,0)(1,3)", "(1,1,0)(1,0,3)", "(1,1,0)(1,1,2)", "(1,1)(3,1)", "(2,0,0)(0,2,2)", "(2,0)(1,3)", "(2,0)(2,2)"]
    def lee(s):
        a, b = re.findall(r"\(([^)]*)\)", s)
        return canon(tuple(map(int, a.split(","))), tuple(map(int, b.split(","))))
    check(G == {lee(s) for s in autorG}, f"A: catálogo (G) propio = 19 clases del autor ({len(G)} clases)")
    check(B == {lee(s) for s in autorB}, f"A: catálogo (B) propio = 7 clases del autor ({len(B)} clases)")
    # con n hasta 7 no aparecen clases nuevas (el argumento de coordenadas vivas da <= 6)
    G7 = catalogo(range(2, 4), range(5, 7), nmax=7)
    check(G7 <= G, "A: n = 7 no agrega clases en (G)")
    return G, B

# ------------------------------------------------------------------ M: DP contra fuerza bruta
def parte_M(N=3000):
    rng = random.Random(7); malos = 0
    for _ in range(N):
        m = rng.choice([2, 3, 4]); L = rng.choice([2, 3, 4])
        pts = [tuple(rng.randrange(4) for _ in range(L)) for _ in range(m)]
        c = rng.choice([2, 3, 4])
        if mejora(pts, c) != mejora_bruta(pts, c): malos += 1
    check(malos == 0, f"M: DP de mejoras = fuerza bruta en {N} casos al azar")

# ------------------------------------------------------------------ tipos, reglas R1-R4 (propias)
def tipos_todos(K, smin, smax):
    frs = [()]
    for r in range(1, smax + 1):
        for comb in itertools.combinations_with_replacement((3, 2, 1), r):
            if sum(comb) <= smax: frs.append(comb)
    return [(sp, fr) for sp in itertools.product(range(4), repeat=K) for fr in frs if smin <= sum(sp) + sum(fr) <= smax]

def vec(t): return tuple(t[0]) + tuple(t[1])
def pad(p, L): return tuple(p) + (0,) * (L - len(p))
def tipo_de(v, K): return (tuple(v[:K]), tuple(sorted((a for a in v[K:] if a), reverse=True)))

def swaps(a, b):
    idx = [i for i in range(len(a)) if a[i] != b[i]]
    for r in range(1, len(idx)):
        for I in itertools.combinations(idx, r):
            a2, b2 = list(a), list(b)
            for i in I: a2[i], b2[i] = b[i], a[i]
            yield tuple(a2), tuple(b2)

def cierre(P, smin, smax, c=3):
    """R4 propia.  Devuelve (lista de presentes cerrada, contradicción?)."""
    P = list(dict.fromkeys(P)); i = 0
    cambio = True
    while cambio:
        cambio = False
        for a, b in itertools.combinations(list(P), 2):
            v0 = valor([sum(a), sum(b)], c)
            for a2, b2 in swaps(a, b):
                v1 = valor([sum(a2), sum(b2)], c)
                if v1 < v0: return P, True
                if v1 == v0:
                    for z in (a2, b2):
                        if not (smin <= sum(z) <= smax): return P, True
                        if z not in P: P.append(z); cambio = True
        if len(P) > 40: break
    for r in (3, 4):
        for g in itertools.combinations(P, r):
            if mejora(list(g), c): return P, True
    return P, False

def proy_excl(t, excl):
    sp, fr = t
    for K0, (s0, f0) in excl:
        if tuple(sp[:K0]) == tuple(s0) and tuple(sorted([v for v in sp[K0:] if v] + list(fr), reverse=True)) == tuple(f0):
            return True
    return False

def permitidos(K, P, excl, smin, smax, c=3):
    tipos = [t for t in tipos_todos(K, smin, smax) if not proy_excl(t, excl)]
    pres = {(p, ()) for p in P}
    vivo = {}
    for t in tipos:
        if t in pres: vivo[t] = True; continue
        v = vec(t); L = len(v)
        malo = any(mejora([v, pad(q, L)], c) for q in P) or \
               any(mejora([v, pad(q1, L), pad(q2, L)], c) for q1, q2 in itertools.combinations(P, 2))
        vivo[t] = not malo
    prods = {}
    for t in tipos:
        if not vivo[t] or t in pres: continue
        v = vec(t); L = len(v); s = set()
        for q in P:
            qq = pad(q, L); v0 = valor([sum(v), sum(qq)], c)
            for a2, b2 in swaps(v, qq):
                if valor([sum(a2), sum(b2)], c) == v0: s.add(tipo_de(a2, K)); s.add(tipo_de(b2, K))
        prods[t] = s - pres
    cambio = True
    while cambio:
        cambio = False
        for t, s in prods.items():
            if vivo[t] and any(not vivo.get(z, False) for z in s): vivo[t] = False; cambio = True
    return [t for t in tipos if vivo[t]]

def columna(t, K, lam, media):
    """lam en el orden del registro: 3k+v (especial k, v=0..2), 3K+0, 3K+1 (genéricas v=1,2), [3K+2: mu>=3, 3K+3: mu<=4]."""
    sp, fr = t; c = Fraction(0)
    for k in range(K):
        v = sp[k]
        if v < 3: c += lam[3 * k + v]
        if v >= 1: c -= lam[3 * k + v - 1]
    for v in fr:
        if v in (1, 2): c += lam[3 * K + v - 1]
        if v in (2, 3): c -= lam[3 * K + v - 2]
    if media:
        S = sum(sp) + sum(fr)
        c += lam[3 * K + 2] * (S - 3) + lam[3 * K + 3] * (4 - S)
    elif len(lam) > 3 * K + 2:
        assert all(l == 0 for l in lam[3 * K + 2:]), "multiplicador de media no nulo en variante sin mu"
    return c

def verifica_cert(K, P, tipos, lam, media):
    lam = [Fraction(s) for s in lam]
    if any(l < 0 for l in lam): return False
    if not all(columna(t, K, lam, media) <= 0 for t in tipos): return False
    return sum(columna((p, ()), K, lam, media) for p in P) < 0

# ------------------------------------------------------------------ R5 propia
def ubicaciones(frs):
    """Todas las asignaciones de coordenadas genéricas (salvo renombre) a los valores de varios multiconjuntos:
    particiones de los ítems con la restricción de que los de un mismo tipo van a coordenadas distintas."""
    items = [(i, v) for i, fr in enumerate(frs) for v in fr]
    def rec(k, lab, nlab):
        if k == len(items):
            yield list(lab), nlab; return
        i = items[k][0]
        usados = {lab[j] for j in range(k) if items[j][0] == i}
        for l in range(nlab + 1):
            if l in usados: continue
            lab.append(l); yield from rec(k + 1, lab, max(nlab, l + 1)); lab.pop()
    for lab, G in rec(0, [], 0):
        pts = []
        for i, fr in enumerate(frs):
            g = [0] * G
            for (ii, v), l in zip(items, lab):
                if ii == i: g[l] = v
            pts.append(g)
        yield pts, G

def incompatible(S, P, maxpts, c=3):
    """∃ extras ⊆ P (|extras| <= maxpts-|S|) ∀ ubicación: hay mejora."""
    ubs = list(ubicaciones([t[1] for t in S]))
    for r in range(0, maxpts - len(S) + 1):
        for extra in itertools.combinations(P, r):
            if all(mejora([tuple(t[0]) + tuple(g) for t, g in zip(S, gs)] + [tuple(e) + (0,) * G for e in extra], c)
                   for gs, G in ubs):
                return True
    return False

def incompatibles(T, P, maxpts):
    pres = {(p, ()) for p in P}
    libres = [t for t in T if t not in pres]
    I = [frozenset(s) for s in itertools.combinations(libres, 2) if incompatible(s, P, maxpts)]
    pares = set(I)
    for s in itertools.combinations(libres, 3):
        if any(frozenset(q) in pares for q in itertools.combinations(s, 2)): continue
        if incompatible(s, P, maxpts): I.append(frozenset(s))
    return I

# ------------------------------------------------------------------ D1: clases x = 3e_m
def cubre(hojas_ok, I, ps):
    """Juego de cobertura: E cubierto si E es (contiene) una hoja verificada o existe I incompatible disjunto de E
    con todos los hijos E ∪ {t} cubiertos.  Los hijos candidatos se restringen a conjuntos que aparecen como
    prefijo de alguna ruta, con un nivel de holgura (ver abajo)."""
    memo = {}
    hojas = [frozenset(h) for h in hojas_ok]
    # Un nodo explorado cuyos hijos fueron todos aciertos de memo no deja hojas propias en el registro: por eso
    # se admite un nivel de holgura (nodo fuera de ps cuyos hijos están todos en ps).
    def cub(E, holgura=True):
        clave = (E, holgura)
        if clave in memo: return memo[clave]
        memo[clave] = False
        if any(h <= E for h in hojas): memo[clave] = True; return True
        for S in I:
            if S & E: continue
            hijos = [E | {t} for t in S]
            if not all(h in ps or holgura for h in hijos): continue
            if all(cub(h, h in ps) for h in hijos): memo[clave] = True; return True
        return False
    return cub(frozenset(), True)

def parte_D1():
    reg = {}
    actual = None
    for linea in open(os.path.join(AQUI, "exp71_prueba.txt"), encoding="utf-8"):
        m = re.match(r"^\(3, 0\) \((\d), (\d)\) -> .*\|T\|=(\d+), \|I\|=(\d+)", linea)
        if m: actual = (int(m.group(1)), int(m.group(2))); reg[actual] = {"T": int(m.group(3)), "I": int(m.group(4)), "hojas": [], "mp": 4}; continue
        if actual and linea.startswith("     ("): reg[actual]["hojas"].append(ast.literal_eval(linea.strip()))
    actual = None
    for linea in open(os.path.join(AQUI, "exp71_claseB_5.txt"), encoding="utf-8"):
        m = re.match(r"^maxpts 5 -> CERRADA \(hojas (\d+), \|T\|=(\d+), \|I\|=(\d+)", linea)
        if m: actual = (3, 2); reg[actual] = {"T": int(m.group(2)), "I": int(m.group(3)), "hojas": [], "mp": 5, "nh": int(m.group(1))}; continue
        if actual and linea.startswith("     ("): reg[actual]["hojas"].append(ast.literal_eval(linea.strip()))
    total = 0
    for y, d in sorted(reg.items()):
        x = (3, 0); smin, smax = max(sum(y) - 3, 3), min(6, sum(y))
        P, contra = cierre([x, tuple(y)], smin, smax)
        check(not contra and len(P) == 2, f"D1 y={y}: presentes cerrados = {{x, y}}, sin mejora")
        T = permitidos(2, P, [], smin, smax)
        check(len(T) == d["T"], f"D1 y={y}: |T| propio = {len(T)} (registro {d['T']})")
        t0 = time.time(); I = incompatibles(T, P, d["mp"])
        check(len(I) == d["I"], f"D1 y={y}: incompatibles propios (≤{d['mp']} puntos) = {len(I)} (registro {d['I']}), {time.time()-t0:.0f}s")
        if "nh" in d: check(len(d["hojas"]) == d["nh"], f"D1 y={y}: {len(d['hojas'])} hojas leídas (registro {d['nh']})")
        malas = 0; Tset = set(T)
        for ruta, motivo, lam in d["hojas"]:
            E = set(ruta)
            if motivo != "Farkas exacto" or not E <= Tset or not verifica_cert(2, P, [t for t in T if t not in E], lam, True):
                malas += 1
        total += len(d["hojas"])
        check(malas == 0, f"D1 y={y}: {len(d['hojas']) - malas}/{len(d['hojas'])} certificados de Farkas verificados en Q")
        # cada exclusión de rama tiene que provenir de un incompatible: cobertura del árbol con R5 propia
        ps = set()
        for ruta, _, _ in d["hojas"]:
            for k in range(len(ruta) + 1): ps.add(frozenset(ruta[:k]))
        cub = cubre([r for r, _, _ in d["hojas"]], I, ps)
        if y != (3, 2):
            check(cub, f"D1 y={y}: el árbol de exclusiones cubre la raíz con incompatibles propios")
        else:  # con memo, hay cadenas de nodos sin hojas propias en el registro: lo decide D1T (árbol re-ejecutado)
            print(f"    D1 y={y}: cobertura inferida sólo del registro: {cub} (no concluyente; ver D1T)")
        # variante: ¿qué hojas usan los multiplicadores de media?
        nu = sum(1 for _, _, lam in d["hojas"] if any(Fraction(s) != 0 for s in lam[-2:]))
        print(f"    y={y}: hojas que usan mu>=3 o mu<=4: {nu}/{len(d['hojas'])}")
    print(f"    D1: {total} hojas en total")

def parte_D1T():
    """Se vuelve a CORRER la búsqueda del autor (exp71) para la clase y = 3e_m + 2e_i, interceptando cada llamada a bb
    (incluidos los aciertos de memo) para reconstruir el árbol completo.  Después, con código propio: cada nodo
    interno ramifica exactamente sobre un incompatible PROPIO disjunto de sus exclusiones, y cada hoja tiene un
    certificado de Farkas verificado en Q."""
    sys.path.insert(0, AQUI)
    import exp71_incompatibles as X
    orig_inc = X.incompatibles
    X.incompatibles = lambda est, T, triples=True: orig_inc(est, T, triples, maxpts=5)
    hijos = {}; pila = [None]; orig_bb = X.bb
    def bb_espia(est, T, I, excl=frozenset(), prof=0, maxprof=12, ruta=()):
        hijos.setdefault(pila[-1], set()).add(excl); hijos.setdefault(excl, set())
        pila.append(excl)
        try: return orig_bb(est, T, I, excl, prof, maxprof, ruta)
        finally: pila.pop()
    X.bb = bb_espia
    # el registro tiene hojas de profundidad 19: con el default de exp71_claseB.py (16) la búsqueda queda ABIERTA
    t0 = time.time(); r = X.probar(3, (3, 0), (3, 2), maxprof=30)
    print(f"    exp71 re-ejecutado: {r} ({time.time()-t0:.0f}s)")
    x, y = (3, 0), (3, 2); smin, smax = 3, 5
    P, _ = cierre([x, y], smin, smax); T = permitidos(2, P, [], smin, smax)
    I = set(incompatibles(T, P, 5))
    hojas = {frozenset(ruta): (motivo, rest) for ruta, motivo, *rest in X.REGISTRO}
    malos = 0; internos = 0
    for E, ch in hijos.items():
        if E is None: continue
        if E in hojas:
            motivo, rest = hojas[E]
            if motivo != "Farkas exacto" or not rest or not verifica_cert(2, P, [t for t in T if t not in E], rest[0], True): malos += 1
            continue
        internos += 1
        S = frozenset(t for c in ch for t in c - E)
        if not all(len(c - E) == 1 and E < c for c in ch) or S not in I or S & E: malos += 1
    regist = {}
    for linea in open(os.path.join(AQUI, "exp71_claseB_5.txt"), encoding="utf-8"):
        if linea.startswith("     ("): ruta, motivo, lam = ast.literal_eval(linea.strip()); regist[frozenset(ruta)] = lam
    igual = regist == {E: (rest[0] if rest else None) for E, (m, rest) in hojas.items()}
    check(malos == 0 and igual, f"D1T y=(3,2): árbol completo re-ejecutado: {internos} nodos internos con incompatible propio, "
          f"{len(hojas)} hojas con Farkas verificado; coincide con exp71_claseB_5.txt: {igual}")

# ------------------------------------------------------------------ D2: G16 y B (motor del autor, verificación propia)
def parte_D2():
    sys.path.insert(0, AQUI)
    import exp65_prueba_ciclos as M   # se CORRE el motor del autor sólo para obtener las hojas
    M.f2 = lambda s: max(s - 3, 0); M.MEDIA = None; M.MEDIA_SUP = None
    G, B = parte_A_silenciosa()
    duras = {canon((3, 0), (2, 3)), canon((3, 0), (3, 2)), canon((3, 0), (3, 3))}
    for parte, cl in (("G", sorted(G - duras)), ("B", sorted(B))):
        hojas_tot = 0; malas = 0; incompletos = 0
        for cls in cl:
            x = tuple(a for a, b in cls); y = tuple(b for a, b in cls)
            smin = max(sum(y) - 3, sum(x)); smax = min(sum(x) + 3, sum(y))
            if parte == "B": smax = min(smax, 4)
            M.SMIN, M.SMAX = smin, smax
            M.ESTAD.update(hojas=0, nodos=0, abiertas=[]); M.REG.clear()
            ok = M.buscar(M.Estado(len(x), [x, y], []), 0, [], 10)
            if not ok: malas += 1; print("    abierta:", cls); continue
            rutas = []
            for ruta, motivo, datos in M.REG:
                hojas_tot += 1; rutas.append(tuple(ruta))
                K = len(x); P = [x, y]; excl = []
                for s, t in ruta:
                    if s == "+": P = [pad(p, K + len(t[1])) for p in P] + [vec(t)]; K += len(t[1])
                    else: excl.append((K, t))
                P = [pad(p, K) for p in P]
                Pc, contra = cierre(P, smin, smax)
                if motivo.startswith("mejora"):
                    if not contra: malas += 1; print("    no reproduce mejora:", cls, ruta)
                    continue
                if contra: malas += 1; print("    contradicción inesperada:", cls, ruta); continue
                T = permitidos(K, Pc, excl, smin, smax)
                if motivo.startswith("presente excluido"):
                    if all((p, ()) in T for p in Pc): malas += 1; print("    no reproduce exclusión:", cls, ruta)
                    continue
                K2, P2, nT, lam = datos
                if K2 != K or set(P2) != set(Pc) or nT != len(T) or not verifica_cert(K, Pc, T, lam, False):
                    malas += 1; print("    hoja no verificada:", cls, ruta, K2, K, len(P2), len(Pc), nT, len(T))
            # árbol completo: cada '+t' tiene su '-t' hermano y viceversa
            R = set(rutas); pref = {r[:k] for r in R for k in range(len(r) + 1)}
            for r in pref:
                for k in range(len(r)):
                    s, t = r[k]; otro = r[:k] + (("-" if s == "+" else "+", t),)
                    if otro not in pref: incompletos += 1
        check(malas == 0 and incompletos == 0,
              f"D2 ({parte}): {len(cl)} clases, {hojas_tot} hojas reconstruidas y verificadas con reglas propias (sin mu); árbol completo")

def parte_A_silenciosa():
    return catalogo(range(0, 4), range(5, 13), nmax=6), catalogo(range(0, 3), [4], nmax=6)

# ------------------------------------------------------------------ E: numérica
def pmf_decreciente(rng, escala):
    w = sorted(rng.dirichlet(np.ones(4)), reverse=True)
    if rng.random() < 0.5:  # mezcla con delta_0 para bajar la media
        a = rng.uniform(0.2, 1.0); w = [a * w[0] + (1 - a)] + [a * v for v in w[1:]]
    return np.array(w)

def lex_lp(ps, c, tol=1e-9):
    from scipy.optimize import linprog
    n = len(ps); X = list(itertools.product(range(4), repeat=n)); N = len(X)
    S = np.array([sum(x) for x in X], float)
    A = np.zeros((4 * n, N)); b = np.zeros(4 * n)
    for j, x in enumerate(X):
        for i, v in enumerate(x): A[4 * i + v, j] = 1
    for i in range(n): b[4 * i:4 * i + 4] = ps[i]
    f = np.maximum(S - c, 0)
    r1 = linprog(f, A_eq=A, b_eq=b, bounds=(0, None), method="highs"); m1 = r1.fun
    for t in (tol, 1e-8, 1e-7):   # tolerancia adaptativa (HiGHS falla a veces con 1e-9)
        r2 = linprog(S * S, A_ub=[f], b_ub=[m1 + t], A_eq=A, b_eq=b, bounds=(0, None), method="highs")
        if r2.status == 0: break
    m2 = r2.fun
    return X, S, A, b, f, m1 + t, m2, r2.x

def max_fuera(ps, c=3, tol=1e-9):
    from scipy.optimize import linprog
    X, S, A, b, f, m1, m2, x2 = lex_lp(ps, c, tol)
    g = np.array([0.0 if s in (c, c + 1) else 1.0 for s in S])
    r3 = linprog(-g, A_ub=[f, S * S], b_ub=[m1, m2 + 10 * tol * max(1.0, m2)], A_eq=A, b_eq=b, bounds=(0, None), method="highs")
    return -r3.fun

def parte_E(n_inst=60):
    from scipy.optimize import linprog
    rng = np.random.default_rng(2026)
    peor = 0.0; cuenta = {}
    for n in (3, 4, 5, 6):   # con n = 2 y pmf decrecientes, mu <= 3 (= sólo si ambas son uniformes)
        k = 0; intentos = 0
        while k < (n_inst if n < 6 else n_inst // 3) and intentos < 100000:
            intentos += 1
            ps = [pmf_decreciente(rng, 1) for _ in range(n)]
            mu = sum(float(np.dot(p, range(4))) for p in ps)
            if not (3 <= mu < 4): continue
            peor = max(peor, max_fuera(ps)); k += 1
        cuenta[n] = k
    check(peor < 1e-6, f"E: monotonas, mu en [3,4), {cuenta}: máx P(S∉{{3,4}}) en la cara óptima = {peor:.1e}")
    # control negativo: pmf arbitrarias (no monótonas): la prueba debe detectar soportes fuera de {3,4}
    neg = 0; tot = 0
    while tot < 40:
        n = int(rng.integers(2, 5)); ps = [rng.dirichlet(np.ones(4) * 0.4) for _ in range(n)]
        mu = sum(float(np.dot(p, range(4))) for p in ps)
        if not (3 <= mu < 4): continue
        tot += 1; neg += max_fuera(ps) > 1e-4
    check(neg > 0, f"E: control negativo (pmf no monótonas): {neg}/{tot} instancias con P(S∉{{3,4}}) > 0 en la cara óptima")
    # control de R5 sobre soportes reales: ningún conjunto de 2-3 tipos que co-ocurre en un óptimo es incompatible
    sys.path.insert(0, AQUI)
    import exp65_prueba_ciclos as M, exp71_incompatibles as X71   # se PRUEBA la R5 del autor
    probados = 0; falsos = 0; inst = 0; artefactos = 0
    while inst < 40:
        n = int(rng.integers(3, 6))
        ps = [rng.dirichlet(np.ones(4) * 0.5) if rng.random() < 0.6 else pmf_decreciente(rng, 1) for _ in range(n)]
        mu = sum(float(np.dot(p, range(4))) for p in ps); c = int(mu)
        if c < 1: continue
        inst += 1
        Xs, S, A, b, f, m1, m2, x2 = lex_lp(ps, c)
        if x2 is None: continue
        sop = set(j for j in range(len(Xs)) if x2[j] > 1e-7)
        for _ in range(3):   # unión de soportes de varios vértices de la cara óptima
            w = rng.random(len(Xs))
            r = linprog(-w, A_ub=[f, S * S], b_ub=[m1, m2 + 1e-8 * max(1.0, m2)], A_eq=A, b_eq=b, bounds=(0, None), method="highs")
            if r.status == 0: sop |= set(j for j in range(len(Xs)) if r.x[j] > 1e-7)
        pts = [Xs[j] for j in sop]
        M.f2 = (lambda cc: (lambda s: max(s - cc, 0)))(c)
        pares = list(itertools.combinations(pts, 2)); rng.shuffle(pares)
        for x, y in pares[:6]:
            esp = [i for i in range(n) if x[i] or y[i]]; gen = [i for i in range(n) if i not in esp]
            K = len(esp)
            def tp(z): return (tuple(z[i] for i in esp), tuple(sorted((z[i] for i in gen if z[i]), reverse=True)))
            P = [tuple(x[i] for i in esp), tuple(y[i] for i in esp)]
            tipos = sorted({tp(z) for z in pts if z not in (x, y)} - {(p, ()) for p in P})
            conj = [s for r in (2, 3) for s in itertools.combinations(tipos, r)]
            rng.shuffle(conj)
            def reps(t): return [z for z in pts if z not in (x, y) and tp(z) == t]
            for s in conj[:15]:
                # sólo cuentan conjuntos cuyos puntos reales (alguna elección de representantes) no admiten mejora
                # directa con ningún subconjunto de presentes: si la admiten, el "soporte" es un artefacto de la
                # tolerancia del LP (masas ~1e-7 dentro de la holgura del objetivo) y no un óptimo verdadero.
                buena = None
                for elec in itertools.product(*[reps(t) for t in s]):
                    if not any(mejora(list(elec) + list(e), c) for r in range(0, 6 - len(s))
                               for e in itertools.combinations([x, y], r)):
                        buena = elec; break
                if buena is None: artefactos += 1; continue
                probados += 1
                propio = incompatible(s, P, 5, c)
                autor = X71.incompatible(list(s), [], K) or any(X71.incompatible(list(s), list(e), K)
                        for r in range(1, 6 - len(s)) for e in itertools.combinations(P, r))
                if propio or autor: print("    incompatible en soporte real:", c, x, y, s, propio, autor)
                falsos += propio or autor
    check(falsos == 0, f"E: R5 (propia y del autor) en óptimos reales con pmf arbitrarias: {probados} conjuntos que co-ocurren, {falsos} declarados incompatibles ({artefactos} descartados por artefacto numérico)")

if __name__ == "__main__":
    partes = sys.argv[1:] or ["A", "M", "D1", "D1T", "D2", "E"]
    t0 = time.time()
    if "A" in partes: parte_A()
    if "M" in partes: parte_M()
    if "D1" in partes: parte_D1()
    if "D1T" in partes: parte_D1T()
    if "D2" in partes: parte_D2()
    if "E" in partes: parte_E()
    print(f"RESULTADO: {'TODO OK' if not FALLAS else 'FALLAS: ' + str(len(FALLAS))}  ({time.time()-t0:.0f}s)")
