"""Revisión independiente de reduccion_niveles.md (Teorema R) y de los motores exp76 (R5 perezosa) y exp78 (R3
propagada a las exclusiones de rama).  Ver ../revision_niveles.md.

Reutiliza sólo código propio de la revisión anterior (revision_c3.py: mejoras, tipos, R1-R4, R5, ubicaciones).
El código del autor se CORRE en una sola parte, marcada (X78), para obtener un árbol que después se verifica con
código propio.
Partes:
  P   aritmética del Lema 3 y de los ejemplos sin partición; cota E X <= 3/2; T > 1 automático.
  L   pegado (Lemas 1-2) construido explícitamente y verificado en marginales y soporte (LP por partes).
  N   LP: familias al azar con n <= 7 y mu >= 8 admiten un acoplamiento con S en {floor mu, floor mu + 1}.
  X76 c = 4: todas las hojas y nodos internos de G23 (exp76) + G21,G22,G24-G27,G30; muestra de G29 (.gz).
  X78 c = 3, clase G13 con exp78: hojas verificadas con R3 propagada propia.
Uso: python revision_niveles.py [P L N X76 X78]
"""
import ast, gzip, itertools, os, random, re, sys, time
from fractions import Fraction
import numpy as np

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
import revision_c3 as R   # código propio (revisión de c = 3)

FALLAS = []
def check(cond, msg):
    print(("OK  " if cond else "MAL ") + msg, flush=True)
    if not cond: FALLAS.append(msg)

# ------------------------------------------------------------------ P: aritmética
def parte_P():
    # E X <= 3/2 para pmf no crecientes en {0..3}: los extremos son las uniformes en {0..k}, de media k/2
    rng = random.Random(1); peor = Fraction(0)
    for _ in range(20000):
        w = sorted([Fraction(rng.randint(0, 50)) for _ in range(4)], reverse=True)
        if sum(w) == 0: continue
        p = [v / sum(w) for v in w]
        peor = max(peor, sum(i * p[i] for i in range(4)))
    check(peor <= Fraction(3, 2), f"P: E X <= 3/2 en 20000 pmf no crecientes racionales (máx {float(peor)})")
    # Lema 3 voraz: con mu >= 15/2 y mu_i <= 3/2 (en cualquier orden) la partición sale con ambas partes >= 3
    malos = 0
    for _ in range(20000):
        n = rng.randint(5, 14)
        mus = [Fraction(rng.randint(0, 150), 100) for _ in range(n)]
        if sum(mus) < Fraction(15, 2): continue
        rng.shuffle(mus); J = 0; k = 0
        while J < 3: J += mus[k]; k += 1
        if not (J >= 3 and sum(mus) - J >= 3 and J < Fraction(9, 2)): malos += 1
    check(malos == 0, "P: Lema 3 (voraz) da mu_J en [3, 9/2) y mu_Jc >= 3 en todas las familias con mu >= 15/2")
    # borde: mu = 15/2 exacto con cinco uniformes (1.5 x 5): J = {1,2} da 3 y 4.5
    def sin_particion(mus, lo, hi):
        n = len(mus)
        return not any(lo <= sum(mus[i] for i in J) <= hi for r in range(1, n) for J in itertools.combinations(range(n), r))
    ej1 = [Fraction(14, 10)] * 4 + [Fraction(7, 10)]; ej2 = [Fraction(145, 100)] * 5
    check(sin_particion(ej1, 3, sum(ej1) - 3) and sin_particion(ej2, 3, sum(ej2) - 3),
          "P: los ejemplos (1.4 x4, 0.7) y (1.45 x5) no admiten partición con ambas partes >= 3")
    # ¿hace falta N_7?  mu en [7, 7.5): cinco uniformes casi completas (1.45 x5) ya muestran que sí, con esta vía.
    # T > 1 automático: mu <= 3 T con igualdad sólo si X en {0,3}; con pmf no creciente eso fuerza X = 0.
    malos = 0
    for _ in range(20000):
        n = rng.randint(2, 6); T = Fraction(0); mu = Fraction(0)
        for _ in range(n):
            w = sorted([Fraction(rng.randint(0, 20)) for _ in range(4)], reverse=True)
            if sum(w) == 0: w = [Fraction(1), 0, 0, 0]
            p = [v / sum(w) for v in w]; T += 1 - p[0]; mu += p[1] + 2 * p[2] + 3 * p[3]
        if mu >= 3 and T <= 1: malos += 1
    check(malos == 0, "P: mu >= 3 implica T > 1 (20000 familias racionales)")

# ------------------------------------------------------------------ LP de dos puntos
def lp_dos_puntos(ps, c):
    """Acoplamiento con S en {c, c+1}: devuelve dict vector -> masa, o None."""
    from scipy.optimize import linprog
    n = len(ps)
    X = [x for x in itertools.product(range(4), repeat=n) if sum(x) in (c, c + 1)]
    if not X: return None
    A = np.zeros((4 * n, len(X))); b = np.concatenate([np.asarray(p, float) for p in ps])
    for j, x in enumerate(X):
        for i, v in enumerate(x): A[4 * i + v, j] = 1
    r = linprog(np.zeros(len(X)), A_eq=A, b_eq=b, bounds=(0, None), method="highs")
    if r.status != 0: return None
    return {x: m for x, m in zip(X, r.x) if m > 1e-13}

def pmf_rica(rng, conc):
    """pmf no creciente = mezcla de uniformes en {0..k} con pesos Dirichlet(conc)."""
    w = rng.dirichlet(conc)
    return np.array([sum(w[k] / (k + 1) for k in range(v, 4)) for v in range(4)])

def media(p): return float(np.dot(p, range(4)))

# ------------------------------------------------------------------ L: pegado explícito
def pegar(pi1, pi2):
    """Lema 2: (V1, V2) contramonótono, después cada grupo según su condicional."""
    def ley(pi):
        d = {}
        for x, m in pi.items(): d[sum(x)] = d.get(sum(x), 0) + m
        return d
    l1, l2 = ley(pi1), ley(pi2)
    # contramonótono sobre la recta: cuantiles opuestos
    def cuantiles(l, inv):
        ks = sorted(l, reverse=inv); acc = 0; out = []
        for k in ks: out.append((acc, acc + l[k], k)); acc += l[k]
        return out
    q1 = cuantiles(l1, False); q2 = cuantiles(l2, True); conj = {}
    for a0, a1, v1 in q1:
        for b0, b1, v2 in q2:
            m = max(0.0, min(a1, b1) - max(a0, b0))
            if m > 0: conj[(v1, v2)] = conj.get((v1, v2), 0) + m
    out = {}
    for (v1, v2), m in conj.items():
        for x1, m1 in pi1.items():
            if sum(x1) != v1: continue
            for x2, m2 in pi2.items():
                if sum(x2) != v2: continue
                z = x1 + x2; out[z] = out.get(z, 0) + m * (m1 / l1[v1]) * (m2 / l2[v2])
    return out

def parte_L(N=60):
    rng = np.random.default_rng(5); hechos = 0; malos = 0; intentos = 0
    while hechos < N and intentos < 20000:
        intentos += 1
        n = int(rng.integers(6, 9))
        ps = [pmf_rica(rng, np.array([0.3, 0.3, 0.6, 4.0])) for _ in range(n)]
        mus = [media(p) for p in ps]; mu = sum(mus)
        if mu < 7.5: continue
        orden = list(range(n)); J = []; s = 0
        for i in orden:
            if s >= 3: break
            J.append(i); s += mus[i]
        K = [i for i in range(n) if i not in J]
        c1, c2 = int(s), int(mu - s)
        if s >= 4.5 or mu - s < 3: malos += 1; continue
        pi1 = lp_dos_puntos([ps[i] for i in J], c1); pi2 = lp_dos_puntos([ps[i] for i in K], c2)
        if pi1 is None or pi2 is None: continue   # el nivel N_c de una parte no se usa como hipótesis acá
        pi = pegar(pi1, pi2); hechos += 1
        perm = J + K
        sop = {sum(z) for z, m in pi.items() if m > 1e-12}
        err = 0.0
        for pos, i in enumerate(perm):
            for v in range(4):
                err = max(err, abs(sum(m for z, m in pi.items() if z[pos] == v) - ps[i][v]))
        cm = int(np.floor(mu + 1e-12))
        if err > 1e-8 or not sop <= {cm, cm + 1}: malos += 1
    check(malos == 0 and hechos >= N // 2,
          f"L: pegado explícito (Lemas 1-2) en {hechos} familias con mu >= 7.5, n = 6..8: marginales exactas (err <= 1e-8) y S en {{floor mu, floor mu + 1}}")

# ------------------------------------------------------------------ N: mu >= 8 por LP
def parte_N(N=80):
    rng = np.random.default_rng(11); hechos = {6: 0, 7: 0}; fallan = 0; intentos = 0
    while sum(hechos.values()) < N and intentos < 100000:
        intentos += 1
        n = int(rng.choice([6, 7]))
        ps = [pmf_rica(rng, np.array([0.2, 0.2, 0.4, rng.uniform(2, 8)])) for _ in range(n)]
        mu = sum(media(p) for p in ps)
        if mu < 8: continue
        c = int(np.floor(mu)); hechos[n] += 1
        if lp_dos_puntos(ps, c) is None: fallan += 1; print("    sin dos puntos:", n, mu)
    check(fallan == 0, f"N: {hechos} familias con mu >= 8 (n = 6, 7): todas admiten S en {{floor mu, floor mu + 1}} (LP)")

# ------------------------------------------------------------------ certificados para c general
def columna(t, K, lam, c):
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

def verifica(K, P, tipos, lam, c):
    lam = [Fraction(v) for v in lam]
    if len(lam) != 3 * K + 4 or any(l < 0 for l in lam): return False
    return all(columna(t, K, lam, c) <= 0 for t in tipos) and sum(columna((p, ()), K, lam, c) for p in P) < 0

def lee_registro(lineas):
    hojas = {}; internos = {}; cab = None
    for l in lineas:
        if not l.startswith("     ("):
            if "->" in l: cab = l.strip()
            continue
        e = ast.literal_eval(l.strip())
        if e[1] == "nodo interno": internos[frozenset(e[0])] = (frozenset(e[2]), tuple(e[3]))
        else: hojas[frozenset(e[0])] = e
    return cab, hojas, internos

def clase_c4(x, y, c=4):
    smin, smax = max(sum(y) - 3, sum(x)), min(sum(x) + 3, sum(y))
    K = len(x); P, contra = R.cierre([tuple(x), tuple(y)], smin, smax, c)
    T = R.permitidos(K, P, [], smin, smax, c)
    return K, P, contra, T

def verifica_arbol(nombre, cab, hojas, internos, K, P, T, c, muestra_h=None, muestra_i=None, rng=None, maxpts=5):
    Tset = set(T); pres = {(p, ()) for p in P}
    # estructura: raíz presente; cada hijo de un nodo interno es nodo registrado (memo: registrado en otra parte)
    nodos = set(hojas) | set(internos)
    estr = frozenset() in nodos
    for E, (E2, S) in internos.items():
        if E2 != E or set(S) & E or not set(S) <= Tset - pres: estr = False; break
        if not all((E | {t}) in nodos for t in S): estr = False; break
    hs = list(hojas.items()); ins = list(internos.items())
    if muestra_h and len(hs) > muestra_h: hs = rng.sample(hs, muestra_h)
    if muestra_i and len(ins) > muestra_i: ins = rng.sample(ins, muestra_i)
    malas = sum(1 for E, e in hs if e[1] != "Farkas exacto" or not verifica(K, P, [t for t in T if t not in E], e[2], c))
    cache = {}; malI = 0
    for E, (_, S) in ins:
        S = tuple(sorted(S))
        if S not in cache: cache[S] = R.incompatible(S, P, maxpts, c)
        malI += not cache[S]
    check(estr and malas == 0 and malI == 0,
          f"{nombre}: |T| = {len(T)}, {len(P)} presentes; árbol bien formado ({len(internos)} internos, {len(hojas)} hojas); "
          f"{len(hs)} hojas verificadas en Q, {len(ins)} nodos internos con incompatible propio ({len(cache)} conjuntos distintos)")

def parte_X76():
    rng = random.Random(3); c = 4
    for g in ("G21", "G22", "G23", "G24", "G25", "G26", "G27", "G30"):
        lineas = open(os.path.join(AQUI, f"exp76_c4_{g}.txt"), encoding="utf-8").read().splitlines()
        cab, hojas, internos = lee_registro(lineas)
        m = re.search(r"x=\(([^)]*)\) y=\(([^)]*)\).*\|T\|=(\d+), presentes (\d+)", cab)
        x = tuple(int(v) for v in m.group(1).split(",")); y = tuple(int(v) for v in m.group(2).split(","))
        K, P, contra, T = clase_c4(x, y, c)
        if contra or len(T) != int(m.group(3)) or len(P) != int(m.group(4)):
            check(False, f"X76 {g}: |T| o presentes no coinciden ({len(T)} vs {m.group(3)}, {len(P)} vs {m.group(4)})"); continue
        t0 = time.time()
        verifica_arbol(f"X76 c=4 {g} x={x} y={y}", cab, hojas, internos, K, P, T, c)
        print(f"    ({time.time()-t0:.0f}s)", flush=True)
    # G29: estructura completa, muestra de hojas y de nodos internos
    t0 = time.time()
    lineas = gzip.open(os.path.join(AQUI, "exp76_c4_G29.txt.gz"), "rt", encoding="utf-8").read().splitlines()
    cab, hojas, internos = lee_registro(lineas)
    m = re.search(r"x=\(([^)]*)\) y=\(([^)]*)\).*\|T\|=(\d+), presentes (\d+)", cab)
    x = tuple(int(v) for v in m.group(1).split(",")); y = tuple(int(v) for v in m.group(2).split(","))
    K, P, contra, T = clase_c4(x, y, c)
    check(not contra and len(T) == int(m.group(3)) and len(P) == int(m.group(4)), f"X76 G29: |T| = {len(T)}, presentes {len(P)} (registro {m.group(3)}, {m.group(4)})")
    check(len(hojas) == 162597 and len(internos) == 318839, f"X76 G29: {len(hojas)} hojas y {len(internos)} nodos internos leídos del .gz")
    verifica_arbol("X76 c=4 G29 (muestra)", cab, hojas, internos, K, P, T, c, muestra_h=3000, muestra_i=400, rng=rng)
    print(f"    ({time.time()-t0:.0f}s)", flush=True)

# ------------------------------------------------------------------ X78: R3 propagada
def vivos_propios(T, E, P, K, c):
    """R3 propagada, implementación propia: t muere si un intercambio de bloque NEUTRO con un presente produce un
    tipo (no presente) muerto o fuera de T.  Válido para pi-barra (soporte maximal en la cara óptima)."""
    pres = {(p, ()) for p in P}; Tset = set(T); vivo = {t: t not in E for t in T}
    prods = {}
    for t in T:
        if t in pres: continue
        v = R.vec(t); L = len(v); s = set()
        for q in P:
            qq = R.pad(q, L); v0 = R.valor([sum(v), sum(qq)], c)
            for a2, b2 in R.swaps(v, qq):
                if R.valor([sum(a2), sum(b2)], c) == v0: s.add(R.tipo_de(a2, K)); s.add(R.tipo_de(b2, K))
        prods[t] = s - pres
    cambio = True
    while cambio:
        cambio = False
        for t, s in prods.items():
            if vivo[t] and any(not vivo.get(z, False) for z in s): vivo[t] = False; cambio = True
    return [t for t in T if vivo[t]]

def parte_X78():
    import exp78_r5_r3 as X   # se CORRE el motor del autor para obtener el árbol
    c = 3; x, y = (3, 0, 0), (0, 3, 2)
    t0 = time.time(); r = X.probar(c, x, y, 5, 150)
    print(f"    exp78 c=3 G13 x={x} y={y}: {r} ({time.time()-t0:.0f}s)", flush=True)
    hojas = {}; internos = {}
    for e in X.REG:
        if e[1] == "nodo interno": internos[frozenset(e[0])] = (frozenset(e[2]), tuple(e[3]))
        else: hojas[frozenset(e[0])] = e
    K, P, contra, T = clase_c4(x, y, c)
    malas = 0; pres = {(p, ()) for p in P}
    for E, e in hojas.items():
        viv = vivos_propios(T, E, P, K, c)
        if e[1].startswith("presente excluido"):
            malas += all(p in viv for p in pres); continue
        malas += e[1] != "Farkas exacto" or not verifica(K, P, viv, e[2], c)
    nodos = set(hojas) | set(internos)
    estr = frozenset() in nodos and all(all((E | {t}) in nodos for t in S) and not set(S) & E for E, (_, S) in internos.items())
    cache = {}
    for _, (_, S) in internos.items():
        S = tuple(sorted(S))
        if S not in cache: cache[S] = R.incompatible(S, P, 5, c)
    check(r.startswith("CERRADA") and malas == 0 and estr and all(cache.values()),
          f"X78 c=3 G13: {len(hojas)} hojas verificadas con R3 propagada propia, {len(internos)} internos, "
          f"{len(cache)} incompatibles confirmados con R5 propia")

if __name__ == "__main__":
    partes = sys.argv[1:] or ["P", "L", "N", "X76", "X78"]
    t0 = time.time()
    for p in partes: globals()["parte_" + p]()
    print(f"RESULTADO: {'TODO OK' if not FALLAS else 'FALLAS: ' + str(len(FALLAS))}  ({time.time()-t0:.0f}s)")
