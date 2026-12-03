"""Revisión independiente de los niveles c = 6 y c = 7 (teorema_niveles.md).  Ver ../revision_niveles_6_7.md.

Código propio, escrito de cero para esta revisión: NO importa ninguna función del autor (exp65/67/76/78/80/83/84)
ni de revisiones anteriores.  Sólo LEE los registros del autor (exp77_c<c>_registro_exp83.txt.gz) como datos.
Única excepción, marcada: la parte de control X80 importa exp65/exp80 para COMPARAR su hay_mejora con la propia;
no interviene en CAT ni en ARB.

Partes:
  CAT  catálogo de clases de pares (G) y (B) por enumeración de multiconjuntos de pares (x_i, y_i) != (0,0)
       con Σ-CM (sumas de subconjuntos por bitset), independiente de n; control contra fuerza bruta en {0..3}^n
       para n chico; comparación con las clases del registro.
  ARB  por clase: presentes (R4 propia), tipos permitidos T (R1-R3 propias), y verificación de TODO el árbol:
       cada hoja (certificado de Farkas en Q sobre vivos(T, E) con R3 propagada propia), cada nodo interno
       (incompatible con R5 propia, disjunto de E, todos los hijos E ∪ {t} registrados), raíz registrada.
  SHA  sha256 de los registros usados.
Uso:  python revision_niveles_6_7.py c [procesos<=2] [partes]     (por ejemplo:  ... 6 2 CAT ARB SHA)
"""
import ast, hashlib, itertools, os, re, sys, time
from fractions import Fraction
from multiprocessing import Pool

AQUI = os.path.dirname(os.path.abspath(__file__))
FALLAS = []

def check(cond, msg):
    print(("OK  " if cond else "MAL ") + msg, flush=True)
    if not cond: FALLAS.append(msg)

# =========================================================== objetivo, mejoras (propio)
def valor(sumas, c):
    return (sum(s - c for s in sumas if s > c), sum(s * s for s in sumas))

def estados(pts):
    """Vectores de sumas alcanzables permutando cada coordenada entre los puntos.  El conjunto es cerrado por
    permutación de los puntos (estado inicial simétrico y cada paso suma todas las permutaciones de la columna),
    así que se guardan ordenados."""
    m = len(pts); est = {(0,) * m}
    for col in zip(*pts):
        if min(col) == max(col):
            est = {tuple(a + col[0] for a in e) for e in est}; continue
        perms = set(itertools.permutations(col))
        est = {tuple(sorted(a + b for a, b in zip(e, pm))) for e in est for pm in perms}
    return est

def mejora(pts, c):
    v0 = valor([sum(p) for p in pts], c)
    return any(valor(e, c) < v0 for e in estados(pts))

def mejora_bruta(pts, c):
    v0 = valor([sum(p) for p in pts], c)
    for elec in itertools.product(*[list(itertools.permutations(col)) for col in zip(*pts)]):
        if valor([sum(e[k] for e in elec) for k in range(len(pts))], c) < v0: return True
    return False

def sumas_sub(deltas):
    """Bitset de sumas de subconjuntos (desplazado en OFF)."""
    OFF = 64; b = 1 << OFF
    for d in deltas:
        if d > 0: b |= b << d
        elif d < 0: b |= b >> (-d)
    return b, OFF

def mejora_par(v, q):
    """Par: hay intercambio de bloque que mejora sii alguna suma de bloque de delta = q - v cae estrictamente
    entre 0 y D = S(q) - S(v) (las sumas nuevas quedan estrictamente adentro; f_c convexa, S^2 estricta)."""
    D = sum(q) - sum(v)
    if D == 0: return False
    b, OFF = sumas_sub([b_ - a for a, b_ in zip(v, q) if a != b_])
    lo, hi = (0, D) if D > 0 else (D, 0)
    for s in range(lo + 1, hi):
        if (b >> (s + OFF)) & 1: return True
    return False

def scm(x, y):
    return not mejora_par(x, y)

# =========================================================== CAT: catálogo
PARES = [(a, b) for a in range(4) for b in range(4) if (a, b) != (0, 0)]

def catalogo_multiconjuntos(sx_rango, sy_rango):
    """Clases = multiconjuntos de pares (x_i, y_i) != (0,0) con S(x) en sx_rango, S(y) en sy_rango y Σ-CM.
    Cada par aporta >= 1 a S(x)+S(y), así que la cantidad de coordenadas es <= max sx + max sy: lista finita,
    independiente de n (las coordenadas (0,0) no cambian nada)."""
    sxmax, symax = max(sx_rango), max(sy_rango); out = set()
    def rec(i, sx, sy, cur):
        if i == len(PARES):
            if sx in sx_rango and sy in sy_rango:
                x = [a for a, b in cur]; y = [b for a, b in cur]
                if scm(x, y): out.add(tuple(sorted(cur, reverse=True)))
            return
        a, b = PARES[i]; k = 0
        while sx + k * a <= sxmax and sy + k * b <= symax:
            rec(i + 1, sx + k * a, sy + k * b, cur + [(a, b)] * k)
            k += 1
            if a == 0 and b == 0: break
    rec(0, 0, 0, [])
    return out

def canon(x, y):
    return tuple(sorted(((a, b) for a, b in zip(x, y) if (a, b) != (0, 0)), reverse=True))

def catalogo_bruto(sx_rango, sy_rango, n):
    out = set()
    for x in itertools.product(range(4), repeat=n):
        if sum(x) not in sx_rango or list(x) != sorted(x, reverse=True): continue
        for y in itertools.product(range(4), repeat=n):
            if sum(y) in sy_rango and scm(x, y): out.add(canon(x, y))
    return out

def lee_clases(c):
    import gzip
    f = os.path.join(AQUI, f"exp77_c{c}_registro_exp83.txt.gz")   # el registro versionado (sha256 en exp83_registros_sha256.txt)
    clases = []; actual = None
    for l in gzip.open(f, "rt", encoding="utf-8"):
        m = re.match(r"^([GB])(\d+) x=(\(.*?\)) y=(\(.*?\)): (.*)$", l)
        if m:
            actual = dict(parte=m.group(1), idx=int(m.group(2)), x=ast.literal_eval(m.group(3)),
                          y=ast.literal_eval(m.group(4)), cab=m.group(5), hojas={}, internos={}, otras=[])
            clases.append(actual); continue
        e = ast.literal_eval(l.strip())
        if e[1] == "nodo interno":
            E = frozenset(e[0])
            if E in actual["internos"] or E in actual["hojas"]: actual["otras"].append(("duplicado", e))
            actual["internos"][E] = (frozenset(e[2]), tuple(e[3]))
        elif e[1] == "Farkas exacto":
            E = frozenset(e[0])
            if E in actual["internos"] or E in actual["hojas"]: actual["otras"].append(("duplicado", e))
            actual["hojas"][E] = e[2]
        else:
            actual["otras"].append(e)
    return clases

def parte_CAT(c):
    t0 = time.time()
    G = catalogo_multiconjuntos(range(0, c + 1), range(c + 2, c + 7))
    B = catalogo_multiconjuntos(range(0, c), range(c + 1, c + 2))
    clases = lee_clases(c)
    Ga = {canon(k["x"], k["y"]) for k in clases if k["parte"] == "G"}
    Ba = {canon(k["x"], k["y"]) for k in clases if k["parte"] == "B"}
    nG = sum(1 for k in clases if k["parte"] == "G"); nB = sum(1 for k in clases if k["parte"] == "B")
    check(len(Ga) == nG and len(Ba) == nB, f"CAT c={c}: el registro trae {nG} (G) + {nB} (B) clases, sin repetidas")
    check(G == Ga, f"CAT c={c}: catálogo (G) propio = {len(G)} clases; registro {len(Ga)}; "
                   f"faltan en el registro {len(G - Ga)}, sobran {len(Ga - G)}")
    check(B == Ba, f"CAT c={c}: catálogo (B) propio = {len(B)} clases; registro {len(Ba)}; "
                   f"faltan en el registro {len(B - Ba)}, sobran {len(Ba - B)}")
    for s in sorted(G - Ga)[:5]: print("    falta G:", s)
    for s in sorted(B - Ba)[:5]: print("    falta B:", s)
    # propiedades estructurales: D = S(y) - S(x) <= 3, cantidad de coordenadas, en coordenadas x=0 vale y >= D
    Dmax = max(sum(b for a, b in k) - sum(a for a, b in k) for k in G | B)
    ncoord = max(len(k) for k in G | B)
    ok = all(b >= sum(bb for aa, bb in k) - sum(aa for aa, bb in k) for k in G | B for a, b in k if a == 0)
    check(Dmax <= 3 and ok, f"CAT c={c}: D <= 3 en todas las clases (máx {Dmax}); en coordenadas con x_i = 0 vale y_i >= D; "
                            f"a lo sumo {ncoord} coordenadas no nulas")
    # control de la enumeración por multiconjuntos contra fuerza bruta en {0..3}^n, restringida a <= n coordenadas
    nb = c + 1   # = máximo de coordenadas no nulas de las clases (7 para c=6, 8 para c=7): la fuerza bruta cubre todo
    for nombre, cat, sx, sy in (("G", G, range(0, c + 1), range(c + 2, c + 7)), ("B", B, range(0, c), range(c + 1, c + 2))):
        bruto = catalogo_bruto(sx, sy, nb)
        sub = {k for k in cat if len(k) <= nb}
        check(bruto == sub, f"CAT c={c} {nombre}: fuerza bruta en {{0..3}}^{nb} = clases propias con <= {nb} coordenadas ({len(bruto)})")
    print(f"    (CAT {time.time()-t0:.0f}s)", flush=True)
    return clases

# =========================================================== tipos, R4, R1-R3 (propios)
def tipo_de(v, K):
    return (tuple(v[:K]), tuple(sorted((a for a in v[K:] if a), reverse=True)))

def vec(t): return tuple(t[0]) + tuple(t[1])
def pad(p, L): return tuple(p) + (0,) * (L - len(p))

def tipos_universo(K, smin, smax):
    frs = [()]
    for r in range(1, smax + 1):
        for comb in itertools.combinations_with_replacement((3, 2, 1), r):
            if sum(comb) <= smax: frs.append(comb)
    porsuma = {}
    for fr in frs: porsuma.setdefault(sum(fr), []).append(fr)
    out = []
    for sp in itertools.product(range(4), repeat=K):
        s0 = sum(sp)
        if s0 > smax: continue
        for s in range(max(smin - s0, 0), smax - s0 + 1):
            for fr in porsuma.get(s, []): out.append((sp, fr))
    return out

def swaps_todos(a, b):
    idx = [i for i in range(len(a)) if a[i] != b[i]]
    for r in range(1, len(idx)):
        for I in itertools.combinations(idx, r):
            a2, b2 = list(a), list(b)
            for i in I: a2[i], b2[i] = b[i], a[i]
            yield tuple(a2), tuple(b2)

def cierre_R4(P, smin, smax, c):
    """Presentes: cierre por intercambios neutros entre presentes; contradicción si hay mejora o un producto neutro
    fuera de [smin, smax], o una mejora en 3 o 4 presentes."""
    P = list(dict.fromkeys(P)); cambio = True
    while cambio:
        cambio = False
        for a, b in itertools.combinations(list(P), 2):
            v0 = valor([sum(a), sum(b)], c)
            for a2, b2 in swaps_todos(a, b):
                v1 = valor([sum(a2), sum(b2)], c)
                if v1 < v0: return P, True
                if v1 == v0:
                    for z in (a2, b2):
                        if not (smin <= sum(z) <= smax): return P, True
                        if z not in P: P.append(z); cambio = True
        if len(P) > 60: break
    for r in (3, 4):
        for g in itertools.combinations(P, r):
            if mejora(list(g), c): return P, True
    return P, False

def productos_neutros(t, P, K, c):
    """Tipos producidos por intercambios de bloque NEUTROS entre (un punto de) el tipo t y un presente.
    Coordenadas genéricas de t agrupadas por valor (el presente vale 0 allí): sólo importa cuántas se cambian."""
    sp, fr = t; out = set()
    gvals = sorted(set(fr)); gcnt = [fr.count(g) for g in gvals]
    S_t = sum(sp) + sum(fr)
    for q in P:
        D = sum(q) - S_t
        dif = [i for i in range(K) if sp[i] != q[i]]
        tot_dif = len(dif) + len(fr)
        for r in range(len(dif) + 1):
            for I in itertools.combinations(dif, r):
                dI = sum(q[i] - sp[i] for i in I)
                for ks in itertools.product(*[range(n + 1) for n in gcnt]):
                    m = r + sum(ks)
                    if m == 0 or m == tot_dif: continue
                    d = dI - sum(k * g for k, g in zip(ks, gvals))
                    if d != 0 and d != D: continue
                    a_sp = list(sp); b_sp = list(q)
                    for i in I: a_sp[i], b_sp[i] = q[i], sp[i]
                    a_fr = []; b_fr = []
                    for g, n, k in zip(gvals, gcnt, ks):
                        a_fr += [g] * (n - k); b_fr += [g] * k
                    out.add((tuple(a_sp), tuple(sorted(a_fr, reverse=True))))
                    out.add((tuple(b_sp), tuple(sorted(b_fr, reverse=True))))
    return out

def permitidos(K, P, smin, smax, c):
    """R1 (par con un presente), R2 (trío con dos presentes), R3 (producto neutro con un presente que no es
    permitido) -> punto fijo.  Devuelve (T, productos de R3 para los tipos no presentes de T)."""
    pres = {(p, ()) for p in P}
    vivos = []
    for t in tipos_universo(K, smin, smax):
        if t in pres: vivos.append(t); continue
        v = vec(t); L = len(v)
        if any(mejora_par(v, pad(q, L)) for q in P): continue
        if any(mejora([v, pad(q1, L), pad(q2, L)], c) for q1, q2 in itertools.combinations(P, 2)): continue
        vivos.append(t)
    vivo = {t: True for t in vivos}
    prods = {t: productos_neutros(t, P, K, c) - pres for t in vivos if t not in pres}
    cambio = True
    while cambio:
        cambio = False
        for t, s in prods.items():
            if vivo[t] and any(not vivo.get(z, False) for z in s): vivo[t] = False; cambio = True
    T = [t for t in vivos if vivo[t]]
    return T, {t: prods[t] for t in T if t in prods}

def vivos_R3(T, E, prods):
    ok = {t: t not in E for t in T}; cambio = True
    while cambio:
        cambio = False
        for t, s in prods.items():
            if ok[t] and any(not ok.get(z, False) for z in s): ok[t] = False; cambio = True
    return [t for t in T if ok[t]]

# =========================================================== Farkas (propio)
def columna(t, K, lam, c):
    """lam: 3k+v (especial k, desigualdad p_k(v) >= p_k(v+1), v = 0,1,2); 3K, 3K+1 (genéricas agregadas, v = 1, 2);
    3K+2: mu >= c, es decir sum pi (S - c) >= 0; 3K+3: mu <= c+1, es decir sum pi (c+1-S) >= 0."""
    sp, fr = t; s = Fraction(0)
    for k in range(K):
        v = sp[k]
        if v < 3: s += lam[3 * k + v]
        if v >= 1: s -= lam[3 * k + v - 1]
    for v in fr:
        if v in (1, 2): s += lam[3 * K + v - 1]
        if v in (2, 3): s -= lam[3 * K + v - 2]
    S = sum(sp) + sum(fr)
    return s + lam[3 * K + 2] * (S - c) + lam[3 * K + 3] * (c + 1 - S)

def verifica_farkas(K, P, tipos, lam, c):
    lam = [Fraction(v) for v in lam]
    if len(lam) != 3 * K + 4 or any(l < 0 for l in lam): return False, None
    if not all(columna(t, K, lam, c) <= 0 for t in tipos): return False, None
    if not all((p, ()) in set(tipos) for p in P): return False, None
    usa_mu = (lam[3 * K + 2] > 0, lam[3 * K + 3] > 0)
    return sum(columna((p, ()), K, lam, c) for p in P) < 0, usa_mu

# =========================================================== R5 (propia)
def ubicaciones(frs):
    """Asignaciones de coordenadas genéricas, salvo renombre, a los valores genéricos de varios tipos: particiones
    de los ítems (tipo, valor) con ítems de un mismo tipo en coordenadas distintas (restricted growth strings)."""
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

def incompatible(S, P, maxpts, c):
    """Existe extras ⊆ presentes (|extras| <= maxpts - |S|) tal que para toda ubicación hay mejora."""
    ubs = list(ubicaciones([t[1] for t in S]))
    for r in range(0, maxpts - len(S) + 1):
        for extra in itertools.combinations(P, r):
            if all(mejora([tuple(t[0]) + tuple(g) for t, g in zip(S, gs)] + [tuple(e) + (0,) * G for e in extra], c)
                   for gs, G in ubs):
                return True
    return False

# =========================================================== ARB: una clase
def verifica_clase(args):
    c, k = args
    t0 = time.time()
    x, y = tuple(k["x"]), tuple(k["y"]); K = len(x)
    smin, smax = max(sum(y) - 3, sum(x)), min(sum(x) + 3, sum(y))
    P, contra = cierre_R4([x, y], smin, smax, c)
    res = dict(nombre=f"{k['parte']}{k['idx']}", x=x, y=y, fallas=[])
    m = re.search(r"\|T\|=(\d+), presentes (\d+)", k["cab"])
    if contra:
        res["fallas"].append("R4 da contradicción en la raíz pero el registro tiene árbol"); return res
    T, prods = permitidos(K, P, smin, smax, c)
    res["T"] = len(T); res["P"] = len(P)
    if not m or int(m.group(1)) != len(T) or int(m.group(2)) != len(P):
        res["fallas"].append(f"|T| o presentes distintos: propio {len(T)}, {len(P)}; registro {k['cab']}")
    if not k["cab"].startswith("CERRADA") or k["otras"]:
        res["fallas"].append(f"cabecera/entradas no cerradas: {k['cab']} {k['otras'][:2]}")
    Tset = set(T); pres = {(p, ()) for p in P}
    hojas, internos = k["hojas"], k["internos"]
    nodos = set(hojas) | set(internos)
    if frozenset() not in nodos: res["fallas"].append("raíz no registrada")
    # nodos internos
    cache = {}; usa = [0, 0, 0]
    for E, (E2, S) in internos.items():
        if E2 != E: res["fallas"].append(f"ruta != exclusiones en {sorted(E)}"); continue
        if set(S) & E: res["fallas"].append(f"S no disjunto de E en {sorted(E)}")
        if not set(S) <= Tset - pres: res["fallas"].append(f"S fuera de T o con presentes: {S}")
        for t in S:
            if (E | {t}) not in nodos: res["fallas"].append(f"hijo no registrado: E={sorted(E)} t={t}")
        key = tuple(sorted(S))
        if key not in cache: cache[key] = incompatible(key, P, 5, c)
        if not cache[key]: res["fallas"].append(f"no incompatible (R5 propia): {key}")
    # hojas
    for E, lam in hojas.items():
        if not E <= Tset - pres: res["fallas"].append(f"hoja con exclusión fuera de T∖P: {sorted(E)}")
        viv = vivos_R3(T, E, prods)
        ok, um = verifica_farkas(K, P, viv, lam, c)
        if not ok: res["fallas"].append(f"Farkas falla en hoja E={sorted(E)}")
        else:
            usa[0] += um[0]; usa[1] += um[1]; usa[2] += 1
    res.update(hojas=len(hojas), internos=len(internos), incomp=len(cache), usa_mu=usa,
               prof=max((len(E) for E in nodos), default=0), seg=round(time.time() - t0))
    return res

def parte_ARB(c, clases, procesos):
    t0 = time.time(); tot = dict(hojas=0, internos=0, fallas=0); usa = [0, 0, 0]; out = []
    with Pool(procesos) as pool:
        for r in pool.imap_unordered(verifica_clase, [(c, k) for k in clases]):
            out.append(r)
            if r["fallas"]:
                print(f"  MAL {r['nombre']} x={r['x']} y={r['y']}: {r['fallas'][:3]}", flush=True)
            tot["hojas"] += r.get("hojas", 0); tot["internos"] += r.get("internos", 0); tot["fallas"] += len(r["fallas"])
            if "usa_mu" in r: usa = [a + b for a, b in zip(usa, r["usa_mu"])]
    out.sort(key=lambda r: (r["nombre"][0], int(r["nombre"][1:])))
    for r in out:
        if r.get("internos"):
            print(f"    {r['nombre']:5s} x={r['x']} y={r['y']}: |T|={r['T']} P={r['P']} hojas={r['hojas']} "
                  f"internos={r['internos']} incompatibles={r['incomp']} prof={r['prof']} [{r['seg']}s]", flush=True)
    check(tot["fallas"] == 0,
          f"ARB c={c}: {len(out)} clases; presentes y |T| propios = registro; {tot['hojas']} hojas con Farkas verificado en Q "
          f"sobre vivos(T,E) propios; {tot['internos']} nodos internos con incompatible confirmado por R5 propia, "
          f"hijos registrados y exclusiones crecientes; fallas {tot['fallas']}")
    print(f"    hojas que usan mu >= {c}: {usa[0]}; que usan mu <= {c+1}: {usa[1]} (de {usa[2]})   (ARB {time.time()-t0:.0f}s)", flush=True)
    return out

# =========================================================== controles de las piezas propias
def parte_CTRL():
    import random
    rng = random.Random(11); malos = 0
    for _ in range(3000):
        m = rng.choice([2, 3, 4]); L = rng.choice([2, 3, 4]); c = rng.choice([3, 5, 6, 7])
        pts = [tuple(rng.randrange(4) for _ in range(L)) for _ in range(m)]
        if mejora(pts, c) != mejora_bruta(pts, c): malos += 1
        if m == 2 and mejora_par(pts[0], pts[1]) != mejora_bruta(pts, c): malos += 1
    check(malos == 0, "CTRL: DP de mejoras (estados ordenados) y test de pares por bitset = fuerza bruta en 3000 casos")
    # productos neutros agrupados = enumeración directa de bloques
    malos = 0
    for _ in range(400):
        K = rng.randint(2, 4); c = rng.choice([5, 6, 7])
        sp = tuple(rng.randrange(4) for _ in range(K)); fr = tuple(sorted((rng.randint(1, 3) for _ in range(rng.randint(0, 3))), reverse=True))
        q = tuple(rng.randrange(4) for _ in range(K))
        t = (sp, fr); v = vec(t); qq = pad(q, len(v)); direct = set()
        v0 = valor([sum(v), sum(qq)], c)
        for a2, b2 in swaps_todos(v, qq):
            if valor([sum(a2), sum(b2)], c) == v0: direct.add(tipo_de(a2, K)); direct.add(tipo_de(b2, K))
        if direct != productos_neutros(t, [q], K, c): malos += 1
    check(malos == 0, "CTRL: productos neutros (genéricas agrupadas) = enumeración directa de bloques en 400 casos")
    # catálogo c = 3 por multiconjuntos = 19 + 7 clases (revisadas en revision_c3.md)
    G3 = catalogo_multiconjuntos(range(0, 4), range(5, 10)); B3 = catalogo_multiconjuntos(range(0, 3), range(4, 5))
    check(len(G3) == 19 and len(B3) == 7, f"CTRL: catálogo c=3 por multiconjuntos = {len(G3)} (G) + {len(B3)} (B) (revisado: 19 + 7)")

def parte_X80(c, N=4000):
    """CONTROL (única parte que importa código del autor): la hay_mejora acelerada de exp80 contra la fuerza
    bruta propia, con f_c fijado y caché vacía.  No interviene en la verificación ARB, que no usa exp80."""
    import random
    sys.path.insert(0, AQUI)
    import exp65_prueba_ciclos as M65, exp80_rapido as X80
    M65.f2 = lambda s: max(s - c, 0); X80._CACHE.clear()
    rng = random.Random(100 + c); malos = 0; n5 = 0
    for _ in range(N):
        k = rng.choice([2, 3, 4, 5]); d = rng.randint(1, {2: 8, 3: 5, 4: 3, 5: 4}[k])   # fuerza bruta tratable
        pts = [tuple(rng.choice([0, 0, 1, 2, 3]) for _ in range(d)) for _ in range(k)]
        # sumas cerca de c para que f_c importe
        pts = [tuple(min(3, v + (c // d if i == 0 else 0)) for i, v in enumerate(p)) for p in pts]
        ref = mejora_bruta(pts, c) if k <= 4 else mejora(pts, c)
        n5 += k == 5
        if X80.hay_mejora_rapido(pts) != ref or X80.ORIGINAL(pts) != ref: malos += 1
    check(malos == 0, f"X80 c={c}: hay_mejora acelerada (exp80) y original (exp65) = referencia propia en {N} casos "
                      f"({n5} con 5 puntos, contra la DP propia; el resto contra fuerza bruta)")
    # la caché de exp80 no incluye c en la clave: dentro de una corrida de un nivel f_c es fijo, pero el control
    # exp80_rapido.control() mezcla c = 3..7 con la misma caché.  Se muestra si eso puede cambiar respuestas.
    M65.f2 = lambda s: max(s - 3, 0); X80._CACHE.clear()
    distintos = 0
    for _ in range(3000):
        k = rng.choice([2, 3, 4]); d = rng.randint(2, 5)
        pts = [tuple(rng.choice([0, 1, 2, 3]) for _ in range(d)) for _ in range(k)]
        if mejora(pts, 3) != mejora(pts, c): distintos += 1
    print(f"    X80: en 3000 casos al azar la respuesta de 'hay mejora' cambia entre f_3 y f_{c} en {distintos} "
          f"(la clave de caché de exp80 no incluye c: relevante sólo si un proceso mezcla niveles)", flush=True)

def parte_MUT(c, nclases=3):
    """Control de no vacuidad: el verificador rechaza registros adulterados.  En las clases con más nodos internos:
    (1) cada hoja con un lambda perturbado (se pone en 0 la entrada positiva más grande, o se suma 1 a otra);
    (2) hojas verificadas sin la R3 propagada (sobre T∖E) siguen cerrando (debilitar hipótesis no rompe nada) y
        hojas verificadas sobre T completo (sin exclusiones) deben fallar en algún caso;
    (3) pares de tipos del soporte que el autor NO eligió: no todos son incompatibles."""
    import random
    rng = random.Random(5)
    clases = sorted(lee_clases(c), key=lambda k: -len(k["internos"]))[:nclases]
    for k in clases:
        x, y = tuple(k["x"]), tuple(k["y"]); K = len(x)
        smin, smax = max(sum(y) - 3, sum(x)), min(sum(x) + 3, sum(y))
        P, _ = cierre_R4([x, y], smin, smax, c); T, prods = permitidos(K, P, smin, smax, c)
        pres = {(p, ()) for p in P}
        rech = 0; sinE = 0; n = 0
        for E, lam in k["hojas"].items():
            n += 1
            lamF = [Fraction(v) for v in lam]
            j = max(range(len(lamF)), key=lambda i: lamF[i]); mal = list(lamF); mal[j] = Fraction(0)
            ok1, _ = verifica_farkas(K, P, vivos_R3(T, E, prods), mal, c)
            rech += not ok1
            ok2, _ = verifica_farkas(K, P, T, lam, c)
            sinE += not ok2
        libres = [t for t in T if t not in pres]
        elegidos = {tuple(sorted(S)) for _, S in k["internos"].values()}
        muestra = [tuple(sorted(rng.sample(libres, 2))) for _ in range(40)]
        muestra = [s for s in muestra if s not in elegidos]
        noinc = sum(1 for s in muestra if not incompatible(s, P, 5, c))
        check(rech == n and sinE > 0 and noinc > 0,
              f"MUT c={c} {k['parte']}{k['idx']}: {rech}/{n} hojas con lambda adulterado rechazadas; "
              f"{sinE}/{n} certificados fallan si se ignoran las exclusiones; {noinc}/{len(muestra)} pares al azar no elegidos "
              f"no son incompatibles")

def parte_SHA(c):
    for f in (f"exp77_c{c}_registro_exp83.txt", f"exp77_c{c}_registro_exp83.txt.gz", f"exp83_nivel_c{c}.txt"):
        p = os.path.join(AQUI, f)
        if os.path.exists(p):
            h = hashlib.sha256(open(p, "rb").read()).hexdigest()
            dec = open(os.path.join(AQUI, "exp83_registros_sha256.txt"), encoding="utf-8").read()
            check(h in dec, f"SHA {f}: {h} (coincide con exp83_registros_sha256.txt: {h in dec})")

if __name__ == "__main__":
    c = int(sys.argv[1]); procesos = min(int(sys.argv[2]) if len(sys.argv) > 2 else 2, 2)
    partes = sys.argv[3:] or ["CTRL", "SHA", "CAT", "ARB"]
    t0 = time.time(); clases = None
    for p in partes:
        if p == "CTRL": parte_CTRL()
        elif p == "SHA": parte_SHA(c)
        elif p == "X80": parte_X80(c)
        elif p == "MUT": parte_MUT(c)
        elif p == "CAT": clases = parte_CAT(c)
        elif p == "ARB": parte_ARB(c, clases or lee_clases(c), procesos)
    print(f"RESULTADO c={c}: {'TODO OK' if not FALLAS else 'FALLAS: ' + str(len(FALLAS))}  ({time.time()-t0:.0f}s)", flush=True)
