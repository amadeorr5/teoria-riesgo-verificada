"""Revisión independiente de DL.md (Teorema D_L).  Ver ../revision_DL.md.  Código propio: no importa nada del autor.

Partes:
  S  el conjunto de pmf no crecientes en {0..L} es el símplex de vértices U_0..U_L (descomposición exacta, al azar).
  V  vértices de P_c = C^n ∩ {c <= mu <= c+1} por enumeración EXACTA de bases (subconjuntos de restricciones
     activas), para (n, L) = (2, 2..4), (3, 2..4), (4, 2): todo vértice es (A1) o (A2).
  E  enumeración propia de las familias irreducibles (A1) y (A2) para L = 2..5, con una cota de búsqueda MÁS
     GRANDE que la del argumento (para comprobar que no aparecen irreducibles por encima de la cota).
  X  para cada familia irreducible, un acoplamiento EXACTO (Fraction) con S en las sumas admitidas: el LP en
     flotante sólo propone un soporte; los pesos se obtienen por eliminación gaussiana exacta propia y se
     verifican marginales, no negatividad y sumas.
  R  reducción por pares, de punta a punta: familias de vértices con pares repetidos (no irreducibles) se
     acoplan por la construcción del Lema 3 (pares contramonótonos + familia irreducible) y se verifica exacto.
  N  LP numérico: familias al azar de pmf no crecientes con L = 4, 5, mu >= L, n <= 6.
Uso: python revision_DL.py [S V E X R N] [Lmax]
"""
import itertools, random, sys, time
from fractions import Fraction as Fr
import numpy as np
from scipy.optimize import linprog

FALLAS = []
def check(cond, msg):
    print(("OK  " if cond else "MAL ") + msg, flush=True)
    if not cond: FALLAS.append(msg)

def U(k, L): return [Fr(1, k + 1) if v <= k else Fr(0) for v in range(L + 1)]
def media(p): return sum(v * x for v, x in enumerate(p))

# ------------------------------------------------------------------ S
def parte_S(N=3000):
    rng = random.Random(1); malos = 0
    for _ in range(N):
        L = rng.randint(1, 7)
        w = sorted([Fr(rng.randint(0, 30)) for _ in range(L + 1)], reverse=True)
        if sum(w) == 0: continue
        p = [x / sum(w) for x in w] + [Fr(0)]
        coef = [(k + 1) * (p[k] - p[k + 1]) for k in range(L + 1)]
        rec = [sum(coef[k] * U(k, L)[v] for k in range(L + 1)) for v in range(L + 1)]
        malos += not (all(c >= 0 for c in coef) and sum(coef) == 1 and rec == p[:L + 1])
    # independencia afín: la matriz de U_0..U_L es triangular con diagonal no nula
    check(malos == 0, f"S: {N} pmf no crecientes = combinación convexa exacta de U_0..U_L (U_k afínmente independientes: matriz triangular)")

# ------------------------------------------------------------------ V
def rref_resolver(A, b):
    """Resuelve A x = b exacto (Fraction).  Devuelve (x con libres = 0, rango) o (None, rango) si es inconsistente."""
    m = len(A); n = len(A[0]) if A else 0
    M = [list(A[i]) + [b[i]] for i in range(m)]
    piv = []; r = 0
    for col in range(n):
        f = next((i for i in range(r, m) if M[i][col] != 0), None)
        if f is None: continue
        M[r], M[f] = M[f], M[r]
        inv = 1 / M[r][col]; M[r] = [x * inv for x in M[r]]
        for i in range(m):
            if i != r and M[i][col] != 0:
                fac = M[i][col]; M[i] = [x - fac * y for x, y in zip(M[i], M[r])]
        piv.append(col); r += 1
        if r == m: break
    if any(all(x == 0 for x in M[i][:n]) and M[i][n] != 0 for i in range(m)): return None, r
    x = [Fr(0)] * n
    for i, col in enumerate(piv): x[col] = M[i][n]
    return x, r

def vertices_Pc(n, L, c):
    """Variables w[i][k] (peso de U_k en la componente i).  Igualdades: sum_k w_ik = 1.  Desigualdades:
    w_ik >= 0, mu >= c, mu <= c+1, con mu = sum w_ik k/2.  Vértice = punto factible con n(L+1) restricciones
    activas linealmente independientes (incluidas las n igualdades)."""
    nv = n * (L + 1)
    eq = []
    for i in range(n):
        eq.append(([Fr(1) if j // (L + 1) == i else Fr(0) for j in range(nv)], Fr(1)))
    mu = [Fr(j % (L + 1), 2) for j in range(nv)]
    ineq = [([Fr(1) if j == t else Fr(0) for j in range(nv)], Fr(0)) for t in range(nv)] + [(mu, Fr(c)), (mu, Fr(c + 1))]
    verts = set()
    need = nv - n
    for S in itertools.combinations(range(len(ineq)), need):
        A = [e[0] for e in eq] + [ineq[s][0] for s in S]; b = [e[1] for e in eq] + [ineq[s][1] for s in S]
        x, r = rref_resolver(A, b)
        if x is None or r < nv: continue
        if any(v < 0 for v in x): continue
        m = sum(a * v for a, v in zip(mu, x))
        if not (c <= m <= c + 1): continue
        verts.add(tuple(x))
    return verts

def tipo_vertice(x, n, L):
    comps = [x[i * (L + 1):(i + 1) * (L + 1)] for i in range(n)]
    mixtas = [w for w in comps if sum(1 for v in w if v != 0) > 1]
    m = sum(Fr(k, 2) * w[k] for w in comps for k in range(L + 1))
    if not mixtas: return "A1"
    if len(mixtas) == 1 and sum(1 for v in mixtas[0] if v != 0) == 2 and m.denominator == 1: return "A2"
    return "otro"

def parte_V():
    tot = {"A1": 0, "A2": 0, "otro": 0}
    for n, L in ((2, 2), (2, 3), (2, 4), (3, 2), (3, 3), (4, 2), (3, 4)):
        for c in range(L, n * L // 2 + 1):
            t0 = time.time(); vs = vertices_Pc(n, L, c)
            for x in vs: tot[tipo_vertice(x, n, L)] += 1
            # y al revés: todo punto (A1)/(A2) de la lista teórica es vértice
            teor = set()
            for ks in itertools.product(range(L + 1), repeat=n):
                if c <= Fr(sum(ks), 2) <= c + 1:
                    teor.add(tuple(Fr(1) if k == ks[i] else Fr(0) for i in range(n) for k in range(L + 1)))
            for i in range(n):
                for ks in itertools.product(range(L + 1), repeat=n - 1):
                    for a in range(L + 1):
                        for b in range(a + 1, L + 1):
                            mu_rest = Fr(sum(ks), 2)
                            for M in (c, c + 1):
                                d = M - mu_rest
                                if Fr(a, 2) < d < Fr(b, 2):
                                    lam = (Fr(b, 2) - d) / Fr(b - a, 2)
                                    w = [Fr(0)] * (L + 1); w[a] = lam; w[b] = 1 - lam
                                    comps = list(ks[:i]) + [None] + list(ks[i:])
                                    x = []
                                    for j, kk in enumerate(comps):
                                        x += w if kk is None else [Fr(1) if k == kk else Fr(0) for k in range(L + 1)]
                                    teor.add(tuple(x))
            check(vs == teor, f"V n={n} L={L} c={c}: {len(vs)} vértices por enumeración de bases = lista (A1)+(A2) teórica ({len(teor)}) [{time.time()-t0:.1f}s]")
    check(tot["otro"] == 0, f"V: tipos de vértices {tot}")

# ------------------------------------------------------------------ E
def multisets(L, smax):
    def rec(vmax, resto):
        yield ()
        for v in range(min(vmax, resto), 0, -1):
            for t in rec(v, resto - v): yield (v,) + t
    yield from rec(L, smax)

def irreducible(ks, M, L):
    return all(M - v < L for v in set(ks) if ks.count(v) >= 2)

def familias(L, smax):
    A1, A2 = [], []
    for ks in multisets(L, smax):
        m = Fr(sum(ks), 2)
        if m >= L and irreducible(ks, m, L): A1.append(ks)
        for a in range(0, L + 1):
            for b in range(a + 1, L + 1):
                for M in range(L, int(m + Fr(b, 2)) + 1):
                    if m + Fr(a, 2) < M < m + Fr(b, 2) and irreducible(ks, M, L):
                        A2.append((ks, a, b, M))
    return A1, A2

def parte_E(Lmax):
    esperado = {2: (8, 3), 3: (24, 36), 4: (64, 207), 5: (148, 894)}
    res = {}
    for L in range(2, Lmax + 1):
        cota = max(4 * L - 1, L * (L + 1) // 2)
        t0 = time.time(); A1, A2 = familias(L, cota)
        A1g, A2g = familias(L, cota + 2 * L + 4)   # búsqueda más grande
        check((len(A1), len(A2)) == esperado.get(L, (len(A1), len(A2))) and (len(A1g), len(A2g)) == (len(A1), len(A2)),
              f"E L={L}: (A1) {len(A1)}, (A2) {len(A2)} irreducibles (autor {esperado.get(L)}); "
              f"con cota {cota + 2*L + 4} en vez de {cota}: {len(A1g)}, {len(A2g)} [{time.time()-t0:.0f}s]")
        res[L] = (A1, A2)
    return res

# ------------------------------------------------------------------ X
def puntos(margs, objetivos):
    sops = [[v for v, p in enumerate(m) if p > 0] for m in margs]
    mx = [max(s) for s in sops]; suf = [sum(mx[i:]) for i in range(len(mx) + 1)]
    lo, hi = min(objetivos), max(objetivos); out = []
    def rec(i, pref, s):
        if i == len(margs):
            if s in objetivos: out.append(tuple(pref))
            return
        for v in sops[i]:
            if s + v <= hi and s + v + suf[i + 1] >= lo: rec(i + 1, pref + [v], s + v)
    rec(0, [], 0)
    return out

def acoplamiento_exacto(margs, objetivos):
    pts = puntos(margs, objetivos)
    if not pts: return None
    filas = [(i, v) for i, m in enumerate(margs) for v, p in enumerate(m) if p > 0]
    A = np.array([[1.0 if x[i] == v else 0.0 for x in pts] for i, v in filas])
    b = np.array([float(margs[i][v]) for i, v in filas])
    for metodo in ("highs-ds", "highs-ipm", "highs"):
        r = linprog(np.zeros(len(pts)), A_eq=A, b_eq=b, bounds=(0, None), method=metodo)
        if r.status != 0: return None
        sop = [j for j, v in enumerate(r.x) if v > 1e-10]
        Ae = [[Fr(1) if pts[j][i] == v else Fr(0) for j in sop] for i, v in filas]
        be = [margs[i][v] for i, v in filas]
        x, _ = rref_resolver(Ae, be)
        if x is not None and all(t >= 0 for t in x):
            pi = {pts[j]: t for j, t in zip(sop, x) if t != 0}
            if verifica(pi, margs, objetivos): return pi
    return None

def verifica(pi, margs, objetivos):
    if any(w <= 0 for w in pi.values()) or any(sum(x) not in objetivos for x in pi): return False
    for i, m in enumerate(margs):
        for v, p in enumerate(m):
            if sum(w for x, w in pi.items() if x[i] == v) != p: return False
    return sum(pi.values()) == 1

def objetivos_A1(ks):
    m = Fr(sum(ks), 2)
    return {int(m)} if m.denominator == 1 else {int(m), int(m) + 1}

def mixta(a, b, L, lam): return [lam * x + (1 - lam) * y for x, y in zip(U(a, L), U(b, L))]
def lam_de(ks, a, b, M): return (Fr(b, 2) - (M - Fr(sum(ks), 2))) / Fr(b - a, 2)

def parte_X(fams):
    for L, (A1, A2) in sorted(fams.items()):
        t0 = time.time(); f1 = f2 = 0; tam = 0
        for ks in A1:
            pi = acoplamiento_exacto([U(k, L) for k in ks], objetivos_A1(ks)); f1 += pi is None
            tam = max(tam, len(ks))
        for ks, a, b, M in A2:
            lam = lam_de(ks, a, b, M); assert 0 < lam < 1
            pi = acoplamiento_exacto([U(k, L) for k in ks] + [mixta(a, b, L, lam)], {M}); f2 += pi is None
        check(f1 == 0 and f2 == 0, f"X L={L}: acoplamiento exacto verificado en {len(A1) - f1}/{len(A1)} (A1) y {len(A2) - f2}/{len(A2)} (A2) [{time.time()-t0:.0f}s]")

# ------------------------------------------------------------------ R
def acoplar_por_reduccion(ks, extra, objetivo_de, L):
    """Lema 3 de punta a punta: mientras haya un v repetido con media - v >= L, se saca el par; la familia
    irreducible se acopla exacto; después se agrega cada par con X' = v - X (independiente del resto)."""
    ks = list(ks); pares = []
    def med(): return Fr(sum(ks), 2) + (media(extra) if extra else 0)
    cambio = True
    while cambio:
        cambio = False
        for v in sorted(set(ks), reverse=True):
            if ks.count(v) >= 2 and med() - v >= L:
                ks.remove(v); ks.remove(v); pares.append(v); cambio = True; break
    margs = [U(k, L) for k in ks] + ([extra] if extra else [])
    base = acoplamiento_exacto(margs, objetivo_de(med()))
    if base is None: return None, ks, pares
    pi = base
    for v in pares:
        nuevo = {}
        for x, w in pi.items():
            for t in range(v + 1):
                nuevo[x + (t, v - t)] = nuevo.get(x + (t, v - t), 0) + w * Fr(1, v + 1)
        pi = nuevo
    return pi, ks, pares

def parte_R(Lmax, N=300):
    rng = random.Random(5); malos = 0; hechos = 0
    for _ in range(N):
        L = rng.randint(2, min(Lmax, 4))
        n = rng.randint(3, 9)
        ks = tuple(sorted((rng.randint(1, L) for _ in range(n)), reverse=True))
        m = Fr(sum(ks), 2)
        if m < L: continue
        if rng.random() < 0.5:
            obj = lambda mm: {int(mm)} if mm.denominator == 1 else {int(mm), int(mm) + 1}
            pi, red, pares = acoplar_por_reduccion(ks, None, obj, L)
            margs = [U(k, L) for k in red] + [U(v, L) for v in pares for _ in (0, 1)]
            ok = pi is not None and verifica(pi, margs, obj(m))
        else:
            a = rng.randint(0, L - 1); b = rng.randint(a + 1, L)
            Ms = [M for M in range(L, int(m) + L + 1) if m + Fr(a, 2) < M < m + Fr(b, 2)]
            if not Ms: continue
            M = rng.choice(Ms); lam = lam_de(ks, a, b, M); ex = mixta(a, b, L, lam)
            pi, red, pares = acoplar_por_reduccion(ks, ex, lambda mm: {int(mm)}, L)
            margs = [U(k, L) for k in red] + [ex] + [U(v, L) for v in pares for _ in (0, 1)]
            ok = pi is not None and verifica(pi, margs, {M})
        hechos += 1; malos += not ok
    check(malos == 0, f"R: {hechos} familias de vértices (con pares repetidos) acopladas por la reducción del Lema 3 y verificadas exacto")

# ------------------------------------------------------------------ N
def pmf_rand(rng, L):
    w = rng.dirichlet(np.ones(L + 1) * 0.6)
    w = w * np.linspace(0.3, 1.0, L + 1) ** 3   # sesgo a k grandes
    w = w / w.sum()
    return [sum(w[k] / (k + 1) for k in range(v, L + 1)) for v in range(L + 1)]

def lp_dos(ps, c):
    n = len(ps); L = len(ps[0]) - 1
    pts = [x for x in itertools.product(range(L + 1), repeat=n) if sum(x) in (c, c + 1)]
    A = np.zeros((n * (L + 1), len(pts)))
    for j, x in enumerate(pts):
        for i, v in enumerate(x): A[i * (L + 1) + v, j] = 1
    b = np.concatenate(ps)
    r = linprog(np.zeros(len(pts)), A_eq=A, b_eq=b, bounds=(0, None), method="highs")
    return r.status == 0

def parte_N(N=150):
    rng = np.random.default_rng(2026); hechos = {}; fallan = 0; t0 = time.time()
    for L in (4, 5):
        for n in range(2, 7):
            k = 0; intentos = 0
            cuota = N // 5 if not (L == 5 and n == 6) else N // 15
            while k < cuota and intentos < 200000:
                intentos += 1
                ps = [np.array(pmf_rand(rng, L)) for _ in range(n)]
                mu = sum(float(np.dot(p, range(L + 1))) for p in ps)
                if mu < L: continue
                k += 1
                if not lp_dos(ps, int(np.floor(mu))): fallan += 1; print("   sin dos puntos:", L, n, mu)
            hechos[(L, n)] = k
    check(fallan == 0, f"N: familias al azar con mu >= L: {hechos}; todas admiten S en {{floor mu, floor mu + 1}} (LP) [{time.time()-t0:.0f}s]")
    # control: con mu en [L-1, L) aparecen fallas (el umbral importa)
    neg = tot = 0
    for _ in range(4000):
        L = 4; n = int(rng.integers(2, 5)); ps = [np.array(pmf_rand(rng, L)) for _ in range(n)]
        mu = sum(float(np.dot(p, range(L + 1))) for p in ps)
        if not (L - 1 <= mu < L): continue
        tot += 1; neg += not lp_dos(ps, int(np.floor(mu)))
        if tot >= 150: break
    check(neg > 0, f"N: control con mu en [L-1, L), L=4: {neg}/{tot} sin dos puntos (el LP detecta fallas)")

if __name__ == "__main__":
    args = sys.argv[1:]
    Lmax = int(args[-1]) if args and args[-1].isdigit() else 5
    partes = [a for a in args if not a.isdigit()] or ["S", "V", "E", "X", "R", "N"]
    t0 = time.time(); fams = None
    for p in partes:
        if p == "E" or (p == "X" and fams is None): fams = parte_E(Lmax)
        if p == "S": parte_S()
        elif p == "V": parte_V()
        elif p == "X": parte_X(fams)
        elif p == "R": parte_R(Lmax)
        elif p == "N": parte_N()
    print(f"RESULTADO: {'TODO OK' if not FALLAS else 'FALLAS: ' + str(len(FALLAS))}  ({time.time()-t0:.0f}s)")
