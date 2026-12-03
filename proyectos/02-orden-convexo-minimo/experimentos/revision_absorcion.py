"""Revisión independiente del Lema de absorción (a2_bases.md §7) y su Corolario.

Todo en Fraction, sin reutilizar código del autor.
  Parte 1: descomposición por bloques de W (identidad exacta), para todo 0 <= a < b <= BMAX, t en 1..d-1.
  Parte 2: construcción por ramas (Pólya) y chequeo exacto de marginales, ley de la suma, forma lambda' U_{a+k} + (1-lambda') U_b
           con el mismo t, y "no creciente <=> k + a + t <= b" (también para k + a + t > b, sobre la fórmula de dos bloques).
  Parte 3: Corolario. Enumeración de (A2-4*) (3 uniformes k1<=k2<=k3<b, W, (N), k3+a+t<b): absorber cada U_{k_i} da (A2-3) válida.
  Parte 4: levantamiento por pegado condicional, exacto: acoplamiento de la (A2-3) reducida (LP HiGHS -> soporte -> sistema
           resuelto en racionales) pegado con el de absorción; se verifican las 4 marginales y suma = M en todo el soporte.
Uso: python revision_absorcion.py [BMAX=20] [KMAX_cor=12] [BMAX_cor=16] [BMAX_pegado=9]
"""
import sys, time, itertools
from fractions import Fraction as Fr
from math import comb

BMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 20
KC = int(sys.argv[2]) if len(sys.argv) > 2 else 12
BC = int(sys.argv[3]) if len(sys.argv) > 3 else 16
BP = int(sys.argv[4]) if len(sys.argv) > 4 else 9

FALLAS = []
def check(c, msg):
    print(("OK  " if c else "MAL ") + msg, flush=True)
    if not c: FALLAS.append(msg)

def unif(lo, hi):  # pmf de Unif[lo..hi] como dict
    n = hi - lo + 1
    return {v: Fr(1, n) for v in range(lo, hi + 1)}

def mezcla(*pares):
    out = {}
    for w, p in pares:
        for v, q in p.items():
            out[v] = out.get(v, 0) + w * q
    return {v: q for v, q in out.items() if q != 0}

def polya(p, q):  # ley conjunta del Lema P, escrita de nuevo
    return {(x, y): Fr(comb(p, x) * comb(q, y), (p + q + 1) * comb(p + q, x + y))
            for x in range(p + 1) for y in range(q + 1)}

def marg(joint, f):
    out = {}
    for key, w in joint.items():
        v = f(key); out[v] = out.get(v, 0) + w
    return {v: q for v, q in out.items() if q != 0}

def W_law(a, b, t):
    d = b - a; lam = 1 - Fr(t, d)
    return mezcla((lam, unif(0, a)), (1 - lam, unif(0, b)))

def no_creciente(p, top):
    vals = [p.get(v, 0) for v in range(top + 1)]
    return all(vals[i] >= vals[i + 1] for i in range(top))

# ---------------------------------------------------------------- Parte 1 y 2
def absorcion(k, a, b, t):
    """Acoplamiento exacto de (X ~ U_k, V ~ W) por las dos ramas; devuelve dict (x, v) -> prob."""
    omega = Fr(t, b + 1); J = {}
    for (x, v), w in polya(k, a).items():
        J[(x, v)] = J.get((x, v), 0) + (1 - omega) * w
    d = b - a
    for (x, s), w in polya(k, d - 1 - k).items():
        v = b - (x + s); J[(x, v)] = J.get((x, v), 0) + omega * w
    return J

t0 = time.time()
n1 = n2 = n_nc = n_borde = 0; mal1 = []; mal2 = []; mal_nc = []
for b in range(1, BMAX + 1):
    for a in range(0, b):
        d = b - a
        for t in range(1, d):
            W = W_law(a, b, t); omega = Fr(t, b + 1)
            bloques = mezcla((1 - omega, unif(0, a)), (omega, unif(a + 1, b)))
            n1 += 1
            if bloques != W: mal1.append((a, b, t))
            # Parte 2: todos los k con k + a + t <= b
            for k in range(0, b - a - t + 1):
                n2 += 1
                J = absorcion(k, a, b, t)
                okX = marg(J, lambda kv: kv[0]) == unif(0, k)
                okV = marg(J, lambda kv: kv[1]) == W
                S = marg(J, lambda kv: kv[0] + kv[1])
                Wp = mezcla((1 - omega, unif(0, a + k)), (omega, unif(a + k + 1, b)))
                okS = S == Wp and all(w >= 0 for w in J.values())
                if k + a + t < b:
                    lamp = 1 - Fr(t, d - k)
                    forma = 0 < lamp < 1 and S == mezcla((lamp, unif(0, a + k)), (1 - lamp, unif(0, b)))
                    tprima = (1 - lamp) * (b - (a + k)) == t
                else:
                    forma = S == unif(0, b); tprima = True; n_borde += 1
                if not (okX and okV and okS and forma and tprima and no_creciente(S, b)):
                    mal2.append((k, a, b, t, okX, okV, okS, forma, tprima))
            # "no creciente <=> k + a + t <= b" sobre el escalón de dos bloques, para todo k en 0..d-1
            for k in range(0, d):
                Wp = mezcla((1 - omega, unif(0, a + k)), (omega, unif(a + k + 1, b)))
                n_nc += 1
                if no_creciente(Wp, b) != (k + a + t <= b): mal_nc.append((k, a, b, t))
check(not mal1, f"P1: W = (1-w) U_a + w Unif[a+1..b], w = t/(b+1): identidad exacta en {n1} casos (b <= {BMAX}); fallas {mal1[:5]}")
check(not mal2, f"P2: absorción exacta (X ~ U_k, V ~ W, X+V ~ W' = lam' U_(a+k) + (1-lam') U_b con el mismo t; = U_b en el borde) "
                f"en {n2} casos con k+a+t <= b, b <= {BMAX} ({n_borde} de borde); fallas {mal2[:5]}")
check(not mal_nc, f"P2: el escalón de dos bloques es no creciente sii k+a+t <= b, en {n_nc} casos (k = 0..d-1); fallas {mal_nc[:5]}")
print(f"    (P1-P2: {time.time()-t0:.0f}s)", flush=True)

# ---------------------------------------------------------------- Parte 3: Corolario
def condN(ks, b, M):
    ls = list(ks) + [b]; S = sum(ls)
    return max(ls) <= M and all(M <= S - l for l in ls)

t0 = time.time()
fam = []; mal3 = []
for k1 in range(0, KC + 1):
    for k2 in range(k1, KC + 1):
        for k3 in range(k2, KC + 1):
            for b in range(k3 + 1, BC + 1):
                for a in range(0, b):
                    d = b - a
                    for t in range(1, d):
                        if (k1 + k2 + k3 + a + t) % 2: continue
                        M = (k1 + k2 + k3 + a + t) // 2
                        if not condN((k1, k2, k3), b, M): continue
                        if not (k3 + a + t < b): continue
                        # equivalencia con la definición k1+k2+b > 2M
                        if not (k1 + k2 + b > 2 * M): mal3.append(("def", k1, k2, k3, a, b, t))
                        fam.append((k1, k2, k3, a, b, t, M))
                        ks = [k1, k2, k3]
                        for i in range(3):
                            ki = ks[i]; otros = ks[:i] + ks[i + 1:]
                            a2 = a + ki; d2 = b - a2
                            ok = (1 <= t <= d2 - 1                                         # W' es mezcla genuina con el mismo t
                                  and 2 * M == sum(otros) + a2 + t                          # misma M
                                  and max(otros + [b]) <= M <= min(otros[0] + otros[1], otros[0] + b, otros[1] + b))  # (N) de (A2-3)
                            if not ok: mal3.append((k1, k2, k3, a, b, t, M, i))
check(not mal3 and len(fam) > 0, f"P3: {len(fam)} familias (A2-4*) con k <= {KC}, b <= {BC}; absorber cualquiera de las 3 uniformes da (A2-3) "
                                  f"válida ((N), mismo M, t <= d'-1); además k3+a+t<b <=> k1+k2+b>2M; fallas {mal3[:5]}")
print(f"    (P3: {time.time()-t0:.0f}s)", flush=True)

# ---------------------------------------------------------------- Parte 4: pegado condicional exacto
import numpy as np
from scipy.optimize import linprog
import sympy as sp

def acoplar_A23(A, B, a, b, t, M):
    """Acoplamiento exacto de (U_A, U_B, W) con suma M: LP (HiGHS simplex) para el soporte, luego sistema exacto."""
    W = W_law(a, b, t)
    pts = [(x, y, M - x - y) for x in range(A + 1) for y in range(B + 1) if M - x - y in W]
    rows, rhs = [], []
    for x in range(A + 1):
        rows.append([1 if p[0] == x else 0 for p in pts]); rhs.append(Fr(1, A + 1))
    for y in range(B + 1):
        rows.append([1 if p[1] == y else 0 for p in pts]); rhs.append(Fr(1, B + 1))
    for v in sorted(W):
        rows.append([1 if p[2] == v else 0 for p in pts]); rhs.append(W[v])
    res = linprog(np.zeros(len(pts)), A_eq=np.array(rows, float), b_eq=np.array([float(r) for r in rhs]),
                  bounds=(0, None), method="highs-ds")
    if res.status != 0: return None
    sup = [i for i, v in enumerate(res.x) if v > 1e-12]
    Mx = sp.Matrix([[r[i] for i in sup] for r in rows]); bb = sp.Matrix([sp.Rational(r.numerator, r.denominator) for r in rhs])
    sol, params = Mx.gauss_jordan_solve(bb)
    if params.shape[0] > 0: sol = sol.subs({p: 0 for p in params})
    J = {pts[i]: Fr(int(sp.fraction(s)[0]), int(sp.fraction(s)[1])) for i, s in zip(sup, sol)}
    if any(w < 0 for w in J.values()): return None
    if Mx * sol != bb: return None
    return J

t0 = time.time()
n4 = 0; mal4 = []
for (k1, k2, k3, a, b, t, M) in fam:
    if b > BP: continue
    ks = [k1, k2, k3]
    for i in range(3):
        n4 += 1
        ki = ks[i]; (A, B) = ks[:i] + ks[i + 1:]
        red = acoplar_A23(A, B, a + ki, b, t, M)
        if red is None: mal4.append(("sin acoplamiento reducido", k1, k2, k3, a, b, t, i)); continue
        Jab = absorcion(ki, a, b, t)
        Ssum = marg(Jab, lambda kv: kv[0] + kv[1])
        # pegado: dado V' = s, (X, V) ~ Jab( . | X+V = s)
        G = {}
        for (y1, y2, s), w in red.items():
            for (x, v), q in Jab.items():
                if x + v == s:
                    key = (y1, y2, x, v); G[key] = G.get(key, 0) + w * q / Ssum[s]
        okm = (marg(G, lambda z: z[0]) == unif(0, A) and marg(G, lambda z: z[1]) == unif(0, B)
               and marg(G, lambda z: z[2]) == unif(0, ki) and marg(G, lambda z: z[3]) == W_law(a, b, t)
               and all(sum(z) == M for z in G) and sum(G.values()) == 1)
        if not okm: mal4.append((k1, k2, k3, a, b, t, i))
check(n4 > 0 and not mal4, f"P4: pegado condicional exacto en {n4} pares (familia (A2-4*) con b <= {BP}, U_k absorbida): "
                            f"marginales U_k1, U_k2, U_k3, W y suma = M en todo el soporte; fallas {mal4[:5]}")
print(f"    (P4: {time.time()-t0:.0f}s)", flush=True)
print("RESULTADO: " + ("TODO OK" if not FALLAS else f"FALLAS: {len(FALLAS)}"))
