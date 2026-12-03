"""Revisión independiente del proyecto 31 (KLW, pregunta 4). Revisión asistida por IA (agente independiente).
Formulación propia, distinta de exp05: grilla completa {soporte}^n (sin órbitas), marginal por coordenada (sin imponer
simetría), una restricción por cada subconjunto K de M (todos los |K| = k, o los 2^n subconjuntos con K vacío incluido).
  primal:  min t  s.a.  sum_x w(x) f(S_K(x)) <= t  para K en M,  marginales de w = F en cada coordenada, w >= 0.
  dual:    max sum_i sum_a p_a phi_i(a)  s.a.  sum_i phi_i(x_i) <= sum_K lam_K f(S_K(x))  en la grilla,  lam >= 0, sum lam = 1.
HiGHS sólo propone soluciones; los certificados se hacen exactos (Fraction) resolviendo el sistema de las restricciones
activas con eliminación exacta propia y se verifican en aritmética racional: primal factible con valor V_P, dual factible
con valor V_D, V_P == V_D. Para "mejor JM" se restringe la grilla a sum x = n * media (y las desigualdades duales también)."""
import itertools, sys
from fractions import Fraction as Fr
import numpy as np
from scipy.optimize import linprog

def rref_resolver(A, b, guess):
    """Resuelve A z = b exacto (Fraction); variables libres fijadas al valor racionalizado de guess."""
    rows = [list(r) + [bb] for r, bb in zip(A, b)]
    nv = len(guess); piv = []; r = 0
    for c in range(nv):
        p = next((i for i in range(r, len(rows)) if rows[i][c] != 0), None)
        if p is None: continue
        rows[r], rows[p] = rows[p], rows[r]
        pv = rows[r][c]; rows[r] = [x / pv for x in rows[r]]
        for i in range(len(rows)):
            if i != r and rows[i][c] != 0:
                fct = rows[i][c]; rows[i] = [x - fct * y for x, y in zip(rows[i], rows[r])]
        piv.append(c); r += 1
        if r == len(rows): break
    if any(all(x == 0 for x in row[:-1]) and row[-1] != 0 for row in rows): return None
    z = [None] * nv
    libres = [c for c in range(nv) if c not in piv]
    for c in libres: z[c] = Fr(guess[c]).limit_denominator(1000)
    for i, c in enumerate(piv):
        z[c] = rows[i][-1] - sum(rows[i][cc] * z[cc] for cc in libres)
    return z

def resolver(n, vals, p, f, Ks, solo_jm):
    vals = [Fr(v) for v in vals]; p = [Fr(v) for v in p]; m = len(vals)
    c = n * sum(a * b for a, b in zip(vals, p))
    pts = [x for x in itertools.product(range(m), repeat=n) if not solo_jm or sum(vals[a] for a in x) == c]
    cost = {(x, K): f(sum((vals[x[i]] for i in K), Fr(0))) for x in pts for K in Ks}
    N = len(pts); nK = len(Ks)
    # ---- primal (HiGHS) ----
    Aeq = []; beq = []
    for i in range(n):
        for a in range(m):
            Aeq.append([1.0 if x[i] == a else 0.0 for x in pts] + [0.0]); beq.append(float(p[a]))
    Aub = [[float(cost[x, K]) for x in pts] + [-1.0] for K in Ks]
    r = linprog([0] * N + [1], A_ub=Aub, b_ub=[0] * nK, A_eq=Aeq, b_eq=beq,
                bounds=[(0, None)] * N + [(None, None)], method='highs')
    if r.status != 0: return dict(estado='infactible' if r.status == 2 else r.message)
    sop = [j for j in range(N) if r.x[j] > 1e-9]
    act = [k for k in range(nK) if abs(Aub[k] @ r.x if False else sum(Aub[k][j] * r.x[j] for j in sop) - r.x[N]) < 1e-9]
    # sistema exacto: variables w_sop y t
    A = []; b = []
    for i in range(n):
        for a in range(m):
            A.append([Fr(1) if pts[j][i] == a else Fr(0) for j in sop] + [Fr(0)]); b.append(p[a])
    for k in act:
        A.append([cost[pts[j], Ks[k]] for j in sop] + [Fr(-1)]); b.append(Fr(0))
    z = rref_resolver(A, b, [r.x[j] for j in sop] + [r.x[N]])
    w = {pts[j]: z[q] for q, j in enumerate(sop)}
    ok_P = z is not None and all(v >= 0 for v in w.values())
    for i in range(n):
        for a in range(m):
            ok_P &= sum(v for x, v in w.items() if x[i] == a) == p[a]
    VP = max(sum(v * cost[x, K] for x, v in w.items()) for K in Ks)
    # ---- dual (HiGHS): variables phi_{i,a}, lam_K ----
    nv = n * m + nK
    obj = [-float(p[a]) for i in range(n) for a in range(m)] + [0.0] * nK
    Ad = []
    for x in pts:
        row = [0.0] * nv
        for i in range(n): row[i * m + x[i]] += 1
        for k, K in enumerate(Ks): row[n * m + k] = -float(cost[x, K])
        Ad.append(row)
    rd = linprog(obj, A_ub=Ad, b_ub=[0] * len(pts), A_eq=[[0.0] * (n * m) + [1.0] * nK], b_eq=[1.0],
                 bounds=[(None, None)] * (n * m) + [(0, None)] * nK, method='highs')
    lamsop = [k for k in range(nK) if rd.x[n * m + k] > 1e-9]
    tight = [t for t, x in enumerate(pts) if abs(sum(Ad[t][j] * rd.x[j] for j in range(nv))) < 1e-9]
    vars_ = list(range(n * m)) + [n * m + k for k in lamsop]
    A = []; b = []
    for t in tight:
        x = pts[t]; row = [Fr(0)] * len(vars_)
        for i in range(n): row[i * m + x[i]] += 1
        for q, k in enumerate(lamsop): row[n * m + q] = -cost[x, Ks[k]]
        A.append(row); b.append(Fr(0))
    A.append([Fr(0)] * (n * m) + [Fr(1)] * len(lamsop)); b.append(Fr(1))
    z = rref_resolver(A, b, [rd.x[j] for j in vars_])
    phi = [[z[i * m + a] for a in range(m)] for i in range(n)]
    lam = {Ks[k]: z[n * m + q] for q, k in enumerate(lamsop)}
    ok_D = all(l >= 0 for l in lam.values())
    hol = min(sum(l * cost[x, K] for K, l in lam.items()) - sum(phi[i][x[i]] for i in range(n)) for x in pts)
    ok_D &= hol >= 0
    VD = sum(p[a] * phi[i][a] for i in range(n) for a in range(m))
    return dict(estado='ok', VP=VP, VD=VD, cert=ok_P and ok_D and VP == VD, w=w, lam=lam, phi=phi, hol=hol)

def subconj(n, ks):
    return [K for k in ks for K in itertools.combinations(range(n), k)]

def caso(nombre, n, vals, f, ks, esperado=None):
    m = len(vals); p = [Fr(1, m)] * m
    Ks = subconj(n, ks)
    A = resolver(n, vals, p, f, Ks, False); J = resolver(n, vals, p, f, Ks, True)
    print(f"== {nombre}: n={n}, F=U{[str(Fr(v)) for v in vals]}, |K| en {ks} ({len(Ks)} subconjuntos)")
    for tag, R in (("todos", A), ("JM", J)):
        if R['estado'] != 'ok': print(f"  [{tag}] {R['estado']}"); continue
        print(f"  [{tag}] V_P={R['VP']} V_D={R['VD']} certificado={'SI' if R['cert'] else 'NO'} soporte={len(R['w'])} "
              f"lam={{{', '.join(f'{K}:{l}' for K, l in R['lam'].items() if l)}}}")
    if A['estado'] == 'ok' and J['estado'] == 'ok':
        res = (A['VP'], J['VP'])
        ok = A['cert'] and J['cert']
        cmp = '' if esperado is None else (' | coincide con la tabla' if res == tuple(Fr(e) for e in esperado) else f' | DIFIERE de la tabla {esperado}')
        print(f"  => optimo {A['VP']}, mejor JM {J['VP']}, brecha {J['VP'] - A['VP']}{' (certificada)' if ok else ' (SIN CERTIFICAR)'}{cmp}", flush=True)
        return res, ok
    return None, False

pos = lambda t: (lambda x: max(Fr(0), x - Fr(t)))
pot = lambda r: (lambda x: Fr(r) ** int(x) if x == int(x) else None)

if __name__ == "__main__":
    parte = sys.argv[1] if len(sys.argv) > 1 else "T"
    if parte in ("T", "todo"):
        print("### Parte T: filas de la tabla del README")
        caso("(x-2)+", 3, [0, 1, 2], pos(2), [2], ("2/9", "1/3"))
        caso("(x-2)+ + x^2/4", 3, [0, 1, 2], lambda x: max(Fr(0), x - 2) + x * x / 4, [2], ("13/9", "3/2"))
        caso("(x-2)+", 4, [0, 1, 2, 3], pos(2), [2], ("13/12", "10/9"))
        caso("3^x", 4, [0, 1, 2, 3], pot(3), [3], ("531/2", "270"))
        caso("2^x", 3, [-2, -1, 0, 1, 2], pot(2), [2], ("179/120", "31/20"))
        caso("3^x", 3, [-2, -1, 0, 1, 2], pot(3), [2], ("307/135", "121/45"))
        caso("|x|, M = todo 2^[n]", 3, [-1, 0, 2], abs, [0, 1, 2, 3], ("10/9", "4/3"))
        caso("(x-3/2)+, M = todo 2^[n]", 4, [Fr(-3, 2), Fr(-1, 2), Fr(1, 2), Fr(3, 2)], pos(Fr(3, 2)), [0, 1, 2, 3, 4], ("1/14", "1/12"))
    if parte in ("Q", "todo"):
        print("### Parte Q: control f = x^2 (Teorema 4: alguna JM es optima)")
        sq = lambda x: x * x
        caso("x^2", 3, [0, 1, 2], sq, [2]); caso("x^2", 4, [0, 1, 2, 3], sq, [2]); caso("x^2", 4, [0, 1, 2, 3], sq, [3])
        caso("x^2", 3, [-2, -1, 0, 1, 2], sq, [2]); caso("x^2, M = todo", 3, [-1, 0, 2], sq, [0, 1, 2, 3])
        caso("x^2, M = todo", 4, [Fr(-3, 2), Fr(-1, 2), Fr(1, 2), Fr(3, 2)], sq, [0, 1, 2, 3, 4])
    if parte in ("Q", "todo"):
        print("### Parte Q2: valor teorico de las JM con f = x^2 y correlacion -1/(n-1): k^2 mu^2 + k sigma^2 (1 - (k-1)/(n-1))")
        for n, vals, k in ((3, [0, 1, 2], 2), (4, [0, 1, 2, 3], 2), (4, [0, 1, 2, 3], 3), (3, [-2, -1, 0, 1, 2], 2)):
            vals = [Fr(v) for v in vals]; mu = sum(vals) / len(vals); s2 = sum(v * v for v in vals) / len(vals) - mu * mu
            print(f"  n={n} F=U{[str(v) for v in vals]} k={k}: {k * k * mu * mu + k * s2 * (1 - Fr(k - 1, n - 1))}")
    if parte in ("C", "todo"):
        print("### Parte C: caracterizacion n=3, F=U{0,1,2}, |K|=2; f = afin + d1 (x-1)+ + d2 (x-2)+ + d3 (x-3)+")
        import random
        def fd(d): return lambda x: sum(dj * max(Fr(0), x - j) for dj, j in zip(d, (1, 2, 3)))
        rayos = [(1, 0, 0), (1, 1, 0), (0, 1, 1), (0, 0, 1)]
        for d in rayos:
            (o, jm), ok = caso(f"rayo d={d}", 3, [0, 1, 2], fd([Fr(v) for v in d]), [2])
        print("  (rayos con brecha 0 => JM optima en todo el cono d2 <= d1 + d3, porque la brecha JM - opt es convexa, >= 0 y homogenea)")
        random.seed(31); malos = 0
        for _ in range(60):
            d = [Fr(random.randint(0, 12), random.randint(1, 4)) for _ in range(3)]
            R = resolver(3, [0, 1, 2], [Fr(1, 3)] * 3, fd(d), subconj(3, [2]), False)
            Jv = d[0] + d[1] / 3                                     # toda JM: X_i + X_j ~ U{1,2,3}
            pred_opt = Jv if d[1] <= d[0] + d[2] else None
            brecha = Jv - R['VP']
            ok = R['cert'] and ((brecha == 0) == (d[1] <= d[0] + d[2]))
            # cota superior explicita por wstar: JM - wstar = (d2 - d1 - d3)/9
            if not ok: malos += 1; print("  FALLA", d, R['VP'], Jv)
        print(f"  60 d al azar: {60 - malos}/60 cumplen [brecha 0 <=> d2 <= d1 + d3] con certificados exactos")
        w = {}
        for o in ((0, 0, 2), (0, 2, 2), (1, 1, 1)):
            perms = set(itertools.permutations(o))
            for q in perms: w[q] = Fr(1, 3) / len(perms)
        for j in (1, 2, 3):
            print(f"  E_wstar (X_0+X_1-{j})+ = {sum(v * max(0, q[0] + q[1] - j) for q, v in w.items())}")
