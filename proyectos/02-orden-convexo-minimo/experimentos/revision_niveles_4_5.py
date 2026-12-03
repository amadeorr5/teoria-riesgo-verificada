"""Revisión independiente de los niveles c = 4 y c = 5 (teorema_niveles.md).  Ver ../revision_niveles_4_5.md.

Código propio: reutiliza sólo funciones de las revisiones anteriores (revision_c3.py: mejoras por DP, tipos,
R1-R4, R5 con ubicaciones; revision_niveles.py: certificados con multiplicadores de media para c general).
El código del autor se importa sólo en dos lugares, marcados: (A) para comparar su catálogo con el propio, y
(H) para comparar la hay_mejora acelerada (exp80) con la original (exp65) y con la DP propia.
Partes:
  A  catálogo (G) y (B) por fuerza bruta propia, sólo con Σ-CM del par, para n hasta la cota del argumento
     (y una más en c = 4); comparación con exp67.catalogo y con las cabeceras del registro.
  H  exp80: hay_mejora acelerada = original = DP propia en estados al azar (k <= 5 puntos, d <= 6 columnas).
  X  registro exp83 del nivel c: por clase, raíz (presentes y |T|) con reglas propias; TODAS las hojas
     (certificado de Farkas en Q sobre vivos(T, excl) con R3 propagada propia); TODOS los nodos internos
     (incompatible con R5 propia, disjunto de excl, hijos registrados); ninguna ABIERTA.
  S  sha256 de los registros.
Uso: python revision_niveles_4_5.py c [A H X S]
"""
import ast, gzip, hashlib, itertools, os, random, re, sys, time
from fractions import Fraction

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
import revision_c3 as R          # propio
import revision_niveles as RN    # propio (verifica: certificados con mu en [c, c+1])

FALLAS = []
def check(cond, msg):
    print(("OK  " if cond else "MAL ") + msg, flush=True)
    if not cond: FALLAS.append(msg)

# ------------------------------------------------------------------ A: catálogo
def scm_rapido(x, y):
    """Σ-CM del par: ningún subconjunto de coordenadas con suma de delta estrictamente entre 0 y D."""
    d = [b - a for a, b in zip(x, y)]; D = sum(d)
    sumas = {0}
    for v in d:
        if v: sumas |= {s + v for s in sumas}
    lo, hi = min(0, D), max(0, D)
    return not any(lo < s < hi for s in sumas)

def catalogo_bruto(c, parte, n):
    """Todos los pares (x, y) en {0..3}^n con x no creciente (sin pérdida: se permutan coordenadas del par)."""
    out = set()
    for x in itertools.product(range(3, -1, -1), repeat=n):
        if any(x[i] < x[i + 1] for i in range(n - 1)): continue
        sx = sum(x)
        if parte == "G" and sx > c: continue
        if parte == "B" and sx > c - 1: continue
        for y in itertools.product(range(4), repeat=n):
            sy = sum(y)
            if parte == "G" and sy < c + 2: continue
            if parte == "B" and sy != c + 1: continue
            if scm_rapido(x, y): out.add(R.canon(x, y))
    return out

def parte_A(c):
    import exp67_mu_mayor_3 as E   # del AUTOR: sólo para comparar
    cota = c + (c + 3) // 2        # |J_x| <= S(x) <= c, |J'| <= S(y)/2 <= (c+3)/2
    autor = {"G": {R.canon(tuple(a for a, b in cl), tuple(b for a, b in cl)) for cl in E.catalogo(c, range(0, c + 1), range(c + 2, c + 7))},
             "B": {R.canon(tuple(a for a, b in cl), tuple(b for a, b in cl)) for cl in E.catalogo(c, range(0, c), [c + 1])}}
    nmax = cota + 1 if c == 4 else cota
    for parte in ("G", "B"):
        prev = set(); t0 = time.time(); hist = []
        for n in range(1, nmax + 1):
            cur = prev | catalogo_bruto(c, parte, n)
            hist.append(len(cur)); prev = cur
        check(prev == autor[parte],
              f"A c={c} ({parte}): fuerza bruta n <= {nmax}: {len(prev)} clases; autor {len(autor[parte])}; iguales: {prev == autor[parte]} "
              f"(acumulado por n: {hist}) [{time.time()-t0:.0f}s]")
        # estructura que usa el argumento: |J_x| <= c, y_j >= D en coordenadas nuevas, D <= 3
        ok = True
        for cl in prev:
            x = [a for a, b in cl]; y = [b for a, b in cl]; D = sum(y) - sum(x)
            ok &= 2 <= D <= 3 and all(b >= D for a, b in cl if a == 0) and sum(1 for a in x if a) <= c and len(cl) <= cota
        check(ok, f"A c={c} ({parte}): todas las clases cumplen 2 <= D <= 3, y_j >= D si x_j = 0, |J_x| <= c, coordenadas <= {cota}")
    # cabeceras del registro = catálogo propio
    clases_reg = {}
    for linea in abrir_registro(c):
        m = re.match(r"^([GB])(\d+) x=(\(.*?\)) y=(\(.*?\)): (\w+)", linea)
        if m: clases_reg.setdefault(m.group(1), set()).add(R.canon(ast.literal_eval(m.group(3)), ast.literal_eval(m.group(4))))
    check(clases_reg.get("G") == autor["G"] and clases_reg.get("B") == autor["B"],
          f"A c={c}: las clases del registro exp83 son exactamente el catálogo ({len(clases_reg.get('G', ()))} G + {len(clases_reg.get('B', ()))} B)")

# ------------------------------------------------------------------ H: hay_mejora acelerada
def parte_H(N=6000):
    import exp65_prueba_ciclos as M, exp67_mu_mayor_3 as E   # del AUTOR: lo que se controla
    import exp80_rapido as F
    rng = random.Random(45); malos = 0; malos_propia = 0; positivos = 0
    for _ in range(N):
        c = rng.choice([3, 4, 5, 6, 7]); M.f2 = E.fk(c)
        k = rng.choice([2, 3, 4, 5]); d = rng.randint(1, 6 if k <= 4 else 4)
        pts = [tuple(rng.choice([0, 0, 1, 2, 3]) for _ in range(d)) for _ in range(k)]
        if rng.random() < 0.3:  # sumas cerca de c, que es donde importa f_c
            pts = [p for p in pts if c - 3 <= sum(p) <= c + 4] or pts
        a = F.hay_mejora_rapido(pts); b = F.ORIGINAL(pts); p = R.mejora(pts, c)
        malos += a != b; malos_propia += b != p; positivos += b
    # dos veces lo mismo (pega en la memo) y orden de puntos permutado
    malos_memo = 0
    for _ in range(2000):
        c = rng.choice([4, 5]); M.f2 = E.fk(c)
        k = rng.choice([2, 3, 4]); d = rng.randint(1, 5)
        pts = [tuple(rng.choice([0, 1, 2, 3]) for _ in range(d)) for _ in range(k)]
        q = pts[:]; rng.shuffle(q)
        cols = list(zip(*q)); rng.shuffle(cols); q = [tuple(col[i] for col in cols) for i in range(k)]
        malos_memo += F.hay_mejora_rapido(pts) != F.ORIGINAL(q) or F.hay_mejora_rapido(q) != F.ORIGINAL(pts)
    check(malos == 0 and malos_propia == 0 and malos_memo == 0,
          f"H: exp80 = original = DP propia en {N} estados al azar ({positivos} con mejora); "
          f"discrepancias {malos}/{malos_propia}; memo con puntos y columnas permutados: {malos_memo} de 2000")

# ------------------------------------------------------------------ X: registro
def abrir_registro(c):
    f = os.path.join(AQUI, f"exp77_c{c}_registro_exp83.txt")
    return open(f, encoding="utf-8") if os.path.exists(f) else gzip.open(f + ".gz", "rt", encoding="utf-8")

def lee_clases(c):
    clases = []; act = None
    for linea in abrir_registro(c):
        m = re.match(r"^([GB]\d+) x=(\(.*?\)) y=(\(.*?\)): (.*)$", linea)
        if m:
            act = {"nombre": m.group(1), "x": ast.literal_eval(m.group(2)), "y": ast.literal_eval(m.group(3)),
                   "cab": m.group(4), "ent": []}
            clases.append(act); continue
        if linea.strip(): act["ent"].append(ast.literal_eval(linea.strip()))
    return clases

def prods_propios(T, P, K, c):
    pres = {(p, ()) for p in P}; prods = {}
    for t in T:
        if t in pres: continue
        v = R.vec(t); L = len(v); s = set()
        for q in P:
            qq = R.pad(q, L); v0 = R.valor([sum(v), sum(qq)], c)
            for a2, b2 in R.swaps(v, qq):
                if R.valor([sum(a2), sum(b2)], c) == v0: s.add(R.tipo_de(a2, K)); s.add(R.tipo_de(b2, K))
        prods[t] = s - pres
    return prods

def vivos(T, E, prods):
    vivo = {t: t not in E for t in T}; cambio = True
    while cambio:
        cambio = False
        for t, s in prods.items():
            if vivo[t] and any(not vivo.get(z, False) for z in s): vivo[t] = False; cambio = True
    return [t for t in T if vivo[t]]

def una_clase(c, cl):
    x, y = tuple(cl["x"]), tuple(cl["y"]); K = len(x)
    smin, smax = max(sum(y) - 3, sum(x)), min(sum(x) + 3, sum(y))
    P, contra = R.cierre([x, y], smin, smax, c)
    m = re.search(r"\|T\|=(\d+), presentes (\d+)", cl["cab"])
    res = {"nombre": cl["nombre"], "ok": True, "msg": []}
    def mal(s): res["ok"] = False; res["msg"].append(s)
    if not cl["cab"].startswith("CERRADA"): mal("cabecera no CERRADA")
    if contra:
        if m: mal("contradicción propia en la raíz pero el registro trae árbol")
        res.update(h=0, i=0, mu=0, dist=0); return res
    T = R.permitidos(K, P, [], smin, smax, c)
    if not m or int(m.group(1)) != len(T) or int(m.group(2)) != len(P):
        mal(f"raíz: |T| {len(T)} presentes {len(P)} vs cabecera {cl['cab']}")
    hojas = {}; internos = {}; dup = 0
    for e in cl["ent"]:
        E = frozenset(e[0])
        if E in hojas or E in internos: dup += 1
        if e[1] == "nodo interno": internos[E] = (frozenset(e[2]), tuple(e[3]))
        else: hojas[E] = e
    if dup: mal(f"{dup} nodos repetidos")
    mh = re.search(r"hojas (\d+), nodos internos (\d+)", cl["cab"])
    if not mh or int(mh.group(1)) != len(hojas) or int(mh.group(2)) != len(internos): mal("conteos de la cabecera")
    Tset = set(T); pres = {(p, ()) for p in P}; nodos = set(hojas) | set(internos)
    if frozenset() not in nodos: mal("falta la raíz")
    # estructura: todo hijo registrado; todo nodo registrado (salvo la raíz) es hijo de un interno
    hijos = set()
    for E, (E2, S) in internos.items():
        if E2 != E or set(S) & E or not set(S) <= Tset - pres or len(set(S)) != len(S) or not 2 <= len(S) <= 3:
            mal(f"nodo interno mal formado {sorted(E)}"); break
        for t in S:
            if (E | {t}) not in nodos: mal(f"hijo no registrado"); break
            hijos.add(E | {t})
    if nodos - hijos - {frozenset()}: mal(f"{len(nodos - hijos - {frozenset()})} nodos huérfanos")
    prods = prods_propios(T, P, K, c)
    malas = 0; nmu = 0
    for E, e in hojas.items():
        viv = vivos(T, E, prods)
        if e[1].startswith("presente excluido"):
            malas += all(p in viv for p in pres); continue
        if e[1] != "Farkas exacto": malas += 1; continue
        lam = e[2]
        malas += not RN.verifica(K, P, viv, lam, c)
        nmu += any(Fraction(v) != 0 for v in lam[3 * K + 2:])
    if malas: mal(f"{malas} hojas no verificadas")
    cache = {}
    for E, (_, S) in internos.items():
        S = tuple(sorted(S))
        if S not in cache: cache[S] = R.incompatible(S, P, 5, c)
    nmalI = sum(1 for v in cache.values() if not v)
    if nmalI: mal(f"{nmalI} conjuntos no incompatibles con R5 propia")
    res.update(h=len(hojas), i=len(internos), mu=nmu, dist=len(cache), T=len(T), P=len(P))
    return res

def parte_X(c):
    clases = lee_clases(c)
    tot_h = tot_i = tot_mu = 0; t0 = time.time()
    for cl in sorted(clases, key=lambda z: len(z["ent"])):
        t1 = time.time(); r = una_clase(c, cl)
        tot_h += r["h"]; tot_i += r["i"]; tot_mu += r["mu"]
        if not r["ok"] or r["h"] > 1000:
            check(r["ok"], f"X c={c} {r['nombre']}: {r['h']} hojas, {r['i']} internos, {r.get('dist', 0)} incompatibles distintos; "
                  f"hojas con mu: {r['mu']} {'; '.join(r['msg'])} [{time.time()-t1:.0f}s]")
        elif not r["ok"]:
            FALLAS.append(r["nombre"])
    check(len(clases) == {4: 47, 5: 75}[c] and tot_h == {4: 34908, 5: 17701}[c] and tot_i == {4: 36344, 5: 18466}[c],
          f"X c={c}: {len(clases)} clases, {tot_h} hojas y {tot_i} nodos internos verificados (todas), "
          f"{tot_mu} hojas usan los multiplicadores de media [{time.time()-t0:.0f}s]")

# ------------------------------------------------------------------ N: controles negativos
def parte_N(c, n_hojas=300, n_pares=60):
    """El verificador tiene que RECHAZAR: (1) certificados alterados (un multiplicador no nulo puesto en 0);
    (2) el mismo certificado sobre T - excl sin la R3 propagada, cuando vivos != T - excl; y R5 propia tiene que
    declarar compatibles algunos pares de tipos tomados al azar."""
    rng = random.Random(7); clases = lee_clases(c)
    rech = tot = 0; rech_r3 = tot_r3 = 0; compat = totp = 0
    for cl in sorted(clases, key=lambda z: -len(z["ent"]))[:6]:
        x, y = tuple(cl["x"]), tuple(cl["y"]); K = len(x)
        smin, smax = max(sum(y) - 3, sum(x)), min(sum(x) + 3, sum(y))
        P, _ = R.cierre([x, y], smin, smax, c); T = R.permitidos(K, P, [], smin, smax, c); prods = prods_propios(T, P, K, c)
        hojas = [e for e in cl["ent"] if e[1] == "Farkas exacto"]
        for e in rng.sample(hojas, min(len(hojas), n_hojas // 6)):
            E = frozenset(e[0]); viv = vivos(T, E, prods); lam = list(e[2])
            nz = [i for i, v in enumerate(lam) if Fraction(v) != 0]
            i = rng.choice(nz); lam2 = lam[:]; lam2[i] = "0"
            tot += 1; rech += not RN.verifica(K, P, viv, lam2, c)
            sin = [t for t in T if t not in E]
            if len(sin) != len(viv):
                tot_r3 += 1; rech_r3 += not RN.verifica(K, P, sin, lam, c)
        pres = {(p, ()) for p in P}; libres = [t for t in T if t not in pres]
        for _ in range(n_pares // 6):
            S = tuple(sorted(rng.sample(libres, 2))); totp += 1; compat += not R.incompatible(S, P, 5, c)
    check(rech > 0 and compat > 0,
          f"N c={c}: certificados alterados rechazados {rech}/{tot}; sin R3 propagada rechazados {rech_r3}/{tot_r3}; "
          f"pares al azar compatibles según R5 propia {compat}/{totp}")

# ------------------------------------------------------------------ S: sha256
def parte_S(c):
    tabla = {}
    for l in open(os.path.join(AQUI, "exp83_registros_sha256.txt"), encoding="utf-8"):
        m = re.match(r"^([0-9a-f]{64}) \*(\S+)", l)
        if m: tabla[m.group(2)] = m.group(1)
    for f in (f"exp77_c{c}_registro_exp83.txt", f"exp77_c{c}_registro_exp83.txt.gz", f"exp83_nivel_c{c}.txt"):
        ruta = os.path.join(AQUI, f)
        if os.path.exists(ruta):
            h = hashlib.sha256(open(ruta, "rb").read()).hexdigest(); de = ""
        else:  # el texto se borró del disco: se hashea el contenido descomprimido del .gz
            h = hashlib.sha256(gzip.open(ruta + ".gz", "rb").read()).hexdigest(); de = " (descomprimido del .gz)"
        check(tabla.get(f) == h, f"S c={c}: sha256 {f}{de} = {h}")

if __name__ == "__main__":
    c = int(sys.argv[1]); partes = sys.argv[2:] or ["S", "A", "H", "X"]
    t0 = time.time()
    for p in partes:
        if p == "H": parte_H()
        else: globals()["parte_" + p](c)
    print(f"RESULTADO c={c}: {'TODO OK' if not FALLAS else 'FALLAS: ' + str(len(FALLAS))}  ({time.time()-t0:.0f}s)")
