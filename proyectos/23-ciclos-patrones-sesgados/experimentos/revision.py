"""Revisión independiente de PRUEBA.md (proyecto 23).  Racionales exactos; no usa código del proyecto.
Ver ../revision.md.

Partes:
  F  la f.g. Σ f(t) z^t = z^L / (z^L + (1-z) Ĉ(z)) contra el autómata KMP (p = 1/2 y p = 1/3), L <= 8.
  V  P(V = v) por cálculo funcional:  P(V=v) = α^T G(M) M^v r, con M la matriz transitoria del autómata de dos
     etapas (W1 + W2), G(z) = z^{L-1}/D(z) la f.g. de W3 corrida en uno; control contra sumas truncadas.
  D  derivada exacta de Win(X>Y) en p = 1/2 por la cadena producto (h' = (I-Q)^{-1}(c' + Q' h)) contra
     Σ_b 2^b q_b (d_b(X) - d_b(Y)), para TODOS los pares de cada clase con L <= 6; mismo perfil ⇒ Win ≡ 1/2.
  E  re-ejecución propia de exp07 para L <= 10: g inyectivo por clase, orden de g = lexicográfico, conteos y
     separación mínima comparados con exp07_salida.txt; Lema Q (monotonía de P(V=v) en [0,L]) de paso.
  C  Lema C: constantes de la prueba y peor cociente negativos/A con pesos 2^{b-m}, L <= 14.
Uso: python revision.py [F V D E C]
"""
import itertools, os, re, sys
from fractions import Fraction as Fr

AQUI = os.path.dirname(os.path.abspath(__file__))
FALLAS = []
def check(c, msg):
    print(("OK  " if c else "MAL ") + msg, flush=True)
    if not c: FALLAS.append(msg)

HALF = Fr(1, 2)

# ------------------------------------------------------------------ patrones
def delta(X):
    L = len(X); tab = {}
    for i in range(L):
        for a in "01":
            s = X[:i] + a
            k = min(len(s), L)
            while k > 0 and s[len(s) - k:] != X[:k]: k -= 1
            tab[(i, a)] = k
    return tab

def bordes(X):
    return [b for b in range(1, len(X) + 1) if X[:b] == X[len(X) - b:]]

def d(X, b): return 2 * X[:b].count("1") - b

def perfil(X):
    B = bordes(X); return (len(X), tuple(B), tuple(d(X, b) for b in B))

# ------------------------------------------------------------------ álgebra exacta
def matmul(A, B):
    n, m, k = len(A), len(B), len(B[0])
    Bt = list(zip(*B))
    return [[sum(A[i][l] * Bt[j][l] for l in range(m) if A[i][l]) for j in range(k)] for i in range(n)]

def ident(n): return [[Fr(int(i == j)) for j in range(n)] for i in range(n)]
def add(A, B, s=1): return [[a + s * b for a, b in zip(ra, rb)] for ra, rb in zip(A, B)]
def scal(A, c): return [[c * a for a in r] for r in A]

def inversa(A):
    n = len(A); M = [list(r) + [Fr(int(i == j)) for j in range(n)] for i, r in enumerate(A)]
    for c in range(n):
        p = next(i for i in range(c, n) if M[i][c] != 0)
        M[c], M[p] = M[p], M[c]
        pv = M[c][c]; M[c] = [v / pv for v in M[c]]
        for i in range(n):
            if i != c and M[i][c] != 0:
                f = M[i][c]; M[i] = [a - f * b for a, b in zip(M[i], M[c])]
    return [r[n:] for r in M]

def resolver(A, b):
    Ai = inversa(A); return [sum(x * y for x, y in zip(r, b)) for r in Ai]

# ------------------------------------------------------------------ ley de W por el autómata
def f_automata(X, p, T):
    L = len(X); dl = delta(X); P = {"1": p, "0": 1 - p}
    dist = {0: Fr(1)}; f = [Fr(0)] * (T + 1)
    for t in range(1, T + 1):
        nd = {}
        for i, m in dist.items():
            for a in "01":
                j = dl[(i, a)]
                if j == L: f[t] += m * P[a]
                else: nd[j] = nd.get(j, 0) + m * P[a]
        dist = nd
    return f

def f_gf(X, p, T):
    """coeficientes de z^L / D(z), D = z^L + (1-z) Σ_b z^{L-b}/π_b."""
    L = len(X); B = bordes(X)
    C = [Fr(0)] * (L + 1)
    for b in B:
        m = X[:b].count("1"); pib = p ** m * (1 - p) ** (b - m); C[L - b] += 1 / pib
    Dp = [Fr(0)] * (L + 2)
    Dp[L] += 1
    for k, c in enumerate(C): Dp[k] += c; Dp[k + 1] -= c
    # serie de z^L / D
    inv = [Fr(0)] * (T + 1); inv[0] = 1 / Dp[0]
    for n in range(1, T + 1):
        s = sum(Dp[k] * inv[n - k] for k in range(1, min(n, len(Dp) - 1) + 1))
        inv[n] = -s / Dp[0]
    return [inv[t - L] if t >= L else Fr(0) for t in range(T + 1)]

def parte_F():
    malos = 0; n = 0
    for L in range(1, 9):
        for X in ("".join(s) for s in itertools.product("01", repeat=L)):
            for p in (HALF, Fr(1, 3)):
                T = 4 * L + 8; n += 1
                malos += f_automata(X, p, T) != f_gf(X, p, T)
    check(malos == 0, f"F: f.g. de Guibas-Odlyzko = autómata KMP, coeficiente a coeficiente, en {n} casos (L <= 8, p = 1/2 y 1/3)")

# ------------------------------------------------------------------ P(V = v) por cálculo funcional
def PV(X, vmax):
    """[P(V=v) for v in 0..vmax], V = W1 + W2 - W3, las tres con la ley de W_X en p = 1/2."""
    L = len(X); dl = delta(X); n = 2 * L
    idx = lambda s, i: s * L + i
    M = [[Fr(0)] * n for _ in range(n)]; r = [Fr(0)] * n
    for s in (0, 1):
        for i in range(L):
            for a in "01":
                j = dl[(i, a)]
                if j == L:
                    if s == 0: M[idx(0, i)][idx(1, 0)] += HALF
                    else: r[idx(1, i)] += HALF
                else: M[idx(s, i)][idx(s, j)] += HALF
    B = bordes(X)
    pot = [ident(n)]
    for _ in range(L): pot.append(matmul(pot[-1], M))
    C = [[Fr(0)] * n for _ in range(n)]
    for b in B: C = add(C, scal(pot[L - b], Fr(2) ** b))
    Dm = add(pot[L], matmul(add(ident(n), M, -1), C))
    G = matmul(pot[L - 1], inversa(Dm))
    fila = G[idx(0, 0)]                       # α^T G(M)
    out = []
    vec = list(r)                             # M^v r
    for v in range(vmax + 1):
        out.append(sum(a * b for a, b in zip(fila, vec)))
        vec = [sum(M[i][j] * vec[j] for j in range(n) if M[i][j]) for i in range(n)]
    return out

def parte_V():
    # control: sumas truncadas Σ_t f(t) u(t+v) con colas despreciables
    import math
    malos = 0
    for X in ("0", "1", "01", "00", "010", "011", "0110"):
        L = len(X); T = 40 * L + 80
        f = [float(x) for x in f_automata(X, HALF, 2 * T + L)]
        u = [sum(f[s] * f[t - s] for s in range(t + 1)) for t in range(2 * T + L + 1)]
        ex = PV(X, L)
        for v in range(L + 1):
            tr = sum(f[t] * u[t + v] for t in range(T + 1))
            malos += abs(float(ex[v] - tr)) > 1e-12
    check(malos == 0, "V: P(V=v) por cálculo funcional coincide con sumas truncadas (error < 1e-12) en 7 patrones")

# ------------------------------------------------------------------ derivada de Win por la cadena producto
def win_y_derivada(X, Y, p=HALF):
    L1, L2 = len(X), len(Y); dx, dy = delta(X), delta(Y)
    est = [(i, j) for i in range(L1) for j in range(L2)]; ix = {s: k for k, s in enumerate(est)}
    n = len(est)
    P = {"1": p, "0": 1 - p}; dP = {"1": 1, "0": -1}
    A = ident(n); Ad = [[Fr(0)] * n for _ in range(n)]; c = [Fr(0)] * n; cd = [Fr(0)] * n
    for (i, j), k in ix.items():
        for a in "01":
            for b in "01":
                pr = P[a] * P[b]; dpr = dP[a] * P[b] + P[a] * dP[b]
                i2, j2 = dx[(i, a)], dy[(j, b)]
                if i2 == L1 and j2 == L2: c[k] += pr / 2; cd[k] += dpr / 2
                elif i2 == L1: c[k] += pr; cd[k] += dpr
                elif j2 == L2: pass
                else:
                    A[k][ix[(i2, j2)]] -= pr; Ad[k][ix[(i2, j2)]] -= dpr
    Ai = inversa(A)
    h = [sum(x * y for x, y in zip(rw, c)) for rw in Ai]
    rhs = [cd[k] - sum(Ad[k][l] * h[l] for l in range(n) if Ad[k][l]) for k in range(n)]
    hd = [sum(x * y for x, y in zip(rw, rhs)) for rw in Ai]
    return h[ix[(0, 0)]], hd[ix[(0, 0)]]

def clases(L):
    cl = {}
    for X in ("".join(s) for s in itertools.product("01", repeat=L)):
        cl.setdefault(tuple(bordes(X)), []).append(X)
    return cl

def g_de(X, q):
    return sum(Fr(2) ** b * q[b] * d(X, b) for b in bordes(X))

def qs(X):
    L = len(X); P = PV(X, L)
    return {b: P[b] + P[b - 1] for b in range(1, L + 1)}, P

def parte_D(Lmax=6):
    pares = 0; malos = 0; mismos = 0; malm = 0
    for L in range(1, Lmax + 1):
        for B, Xs in clases(L).items():
            q, _ = qs(Xs[0])
            reps = {}
            for X in Xs: reps.setdefault(perfil(X), []).append(X)
            for X, Y in itertools.combinations(Xs, 2):
                w, wd = win_y_derivada(X, Y)
                pares += 1
                if w != HALF: malos += 1
                if wd != g_de(X, q) - g_de(Y, q): malos += 1
                if perfil(X) == perfil(Y):
                    mismos += 1
                    for p in (Fr(1, 3), Fr(3, 5), Fr(9, 10)):
                        if win_y_derivada(X, Y, p)[0] != HALF: malm += 1
    check(malos == 0, f"D: {pares} pares de la misma clase (L <= {Lmax}): Win = 1/2 en p = 1/2 y d/dp Win = Σ 2^b q_b Δd_b exacto")
    check(malm == 0, f"D: {mismos} pares de igual perfil: Win = 1/2 exacto en p = 1/3, 3/5, 9/10 (border-equivalence, Prop. 15)")
    # entre clases distintas: Win ≠ 1/2 en p = 1/2 y gana el de menor E[W]
    malc = 0; nc = 0
    for L1 in range(1, 5):
        for L2 in range(1, 5):
            for X in ("".join(s) for s in itertools.product("01", repeat=L1)):
                for Y in ("".join(s) for s in itertools.product("01", repeat=L2)):
                    if (L1, tuple(bordes(X))) == (L2, tuple(bordes(Y))): continue
                    w, _ = win_y_derivada(X, Y); nc += 1
                    ex, ey = sum(2 ** b for b in bordes(X)), sum(2 ** b for b in bordes(Y))
                    malc += not ((w > HALF) == (ex < ey) and w != HALF)
    check(malc == 0, f"D: {nc} pares de clases distintas (L <= 4): Win ≠ 1/2 en p = 1/2 y gana el de menor E[W] = Σ 2^b")

def parte_E(Lmax=10):
    ref = {}
    for l in open(os.path.join(AQUI, "exp07_salida.txt"), encoding="utf-8"):
        m = re.match(r"L=(\d+): (\d+) clases.*min separacion = ([\d.e+-]+)", l)
        if m: ref[int(m.group(1))] = (int(m.group(2)), float(m.group(3)))
    ok = True; lemaQ = True; tot_cl = 0
    for L in range(2, Lmax + 1):
        ncl = 0; sep = None
        for B, Xs in clases(L).items():
            perfiles = {}
            for X in Xs: perfiles.setdefault(perfil(X), X)
            q, P = qs(Xs[0])
            lemaQ &= all(P[v] <= P[v + 1] for v in range(L))
            if len(perfiles) < 2: continue
            ncl += 1
            gs = sorted((g_de(X, q), X) for X in perfiles.values())
            if len({g for g, _ in gs}) != len(gs): ok = False
            # clave lexicográfica (d_L, d_{b_k}, ..., d_{b_1})
            clave = lambda X: tuple(d(X, b) for b in sorted(bordes(X), reverse=True))
            if [clave(X) for _, X in gs] != sorted(clave(X) for _, X in gs): ok = False
            s = min(float(b[0] - a[0]) for a, b in zip(gs, gs[1:]))
            sep = s if sep is None else min(sep, s)
        tot_cl += ncl
        cmp_ = ref.get(L)
        ok &= cmp_ is not None and cmp_[0] == ncl and abs(cmp_[1] - sep) / sep < 1e-3
        print(f"    L={L}: {ncl} clases con >= 2 perfiles, separación mínima {sep:.3e} (exp07: {cmp_})", flush=True)
    check(ok, f"E: L <= {Lmax}: g inyectivo en cada clase, orden de g = lexicográfico (d_L, d_bk, ..., d_b1); conteos y separaciones = exp07")
    check(lemaQ, f"E: Lema Q (P(V=v) no decreciente en 0 <= v <= L) en todas las clases con L <= {Lmax}")

def parte_C(Lmax=14):
    # constantes de la prueba
    nop = max((pi - 2) * Fr(2) ** (2 - pi) + Fr(2) ** (1 - pi) for pi in range(2, 60))
    per = max(6 * (pi - 2) * Fr(2) ** (-pi) + Fr(4) ** (1 - pi) for pi in range(2, 60))
    check(nop == Fr(3, 4) and per == Fr(13, 16) and 2 / per > Fr(246, 100),
          f"C: constantes: caso no periódico {nop}, periódico {per}; 2/(13/16) = {float(2/per):.4f} > 2.46")
    # peor cociente negativos/A con pesos 2^{b-m} (ρ = 1), sobre pares de prefijos con iguales bordes
    peor = Fr(0)
    for L in range(2, Lmax + 1):
        grupos = {}
        for X in ("".join(s) for s in itertools.product("01", repeat=L)):
            grupos.setdefault(tuple(bordes(X)), {}).setdefault(tuple(d(X, b) for b in bordes(X)), X)
        for B, perf in grupos.items():
            ds = list(perf.keys())
            for dx, dy in itertools.permutations(ds, 2):
                D = [a - b for a, b in zip(dx, dy)]
                k = max(i for i, v in enumerate(D) if v != 0)
                if D[k] < 0: continue
                m = B[k]; A = D[k]
                neg = sum(Fr(2) ** (B[i] - m) * (-D[i]) for i in range(k) if D[i] < 0)
                peor = max(peor, neg / A)
    check(peor < Fr(13, 32), f"C: peor (negativos/A) con pesos 2^(b-m), L <= {Lmax}: {peor} = {float(peor):.4f} (cota de la prueba 13/32·ρ)")

if __name__ == "__main__":
    partes = sys.argv[1:] or ["F", "V", "D", "E", "C"]
    for p in partes: globals()["parte_" + p]()
    print("RESULTADO:", "TODO OK" if not FALLAS else f"FALLAS: {len(FALLAS)}")
