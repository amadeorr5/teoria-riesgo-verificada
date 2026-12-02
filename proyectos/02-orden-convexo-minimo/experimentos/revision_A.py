"""Revisión independiente del Teorema A (teorema_L2.md).

Escrito sin mirar verifica_lema_P*.py. Cuatro partes:

  1. Certificados de (U) y (L): se reimplementa la partición en casos de las
     secciones 1.3 y 1.4 tal como está escrita, se chequea que todo (G, c, m)
     caiga en algún caso y que la desigualdad puntual valga en todos los estados
     del superconjunto, en aritmética exacta (Fraction).
  2. LP directo sobre la ley conjunta en {0,1,2}^n restringida a S en
     {floor mu, ceil mu} (o S = mu si mu es entero), con pmf racionales
     aleatorias y adversariales, n <= 6. La solución de HiGHS se rehace en
     aritmética exacta resolviendo el sistema sobre su soporte.
  3. Lema P "para cualquier beta": se toma una ley de beta extrema (vértice de
     un LP con objetivo aleatorio) con P(i en beta) = q_i y |beta| en {G, G+1},
     se rehace exacta, y se chequean (U) y (L) para todo J en aritmética exacta,
     comparando con la factibilidad del flujo resuelta por LP.
  4. Control: sin r >= p (sólo p >= q) el mismo LP tiene que encontrar fallas.

Uso:  .venv/Scripts/python experimentos/revision_A.py [semilla]
"""
from __future__ import annotations

import itertools
import math
import random
import sys
from fractions import Fraction as F

import numpy as np
from scipy.optimize import linprog

# ---------------------------------------------------------------------------
# Parte 1: certificados
# ---------------------------------------------------------------------------


def estados_U(G, m):
    for b in (G, G + 1):
        for s in range(0, min(m, b) + 1):
            yield b, s, b - s


def estados_L(G, mp):
    for b in (G, G + 1):
        for t in range(0, min(mp, b) + 1):
            yield b, b - t, t


def cert_U(G, c, m):
    """Devuelve (lista de (lambda, atomo)), nu) según la sección 1.3, o None."""
    if m <= 2 * c - 4 * G - 2:
        return [(F(1), "A")], F(0)
    if m >= c + 1 - G:
        return [(F(1), "B")], F(0)
    if c == 3 * G + 1 and m == 2 * G + 1:
        return [(F(2 * G + 2, 2 * G + 3), "A"), (F(1, 2 * G + 3), "B")], F(0)
    if c == 3 * G and m == 2 * G:
        return [(F(G + 1, G + 2), "A"), (F(1, G + 2), "B")], F(0)
    if c == 3 * G and m == 2 * G - 1 and G >= 3:
        return [(F(2 * G + 2, 2 * G + 3), "A"), (F(1, 2 * G + 3), "B")], F(0)
    if (G, c, m) == (1, 3, 1):
        return [(F(1), "A2")], F(1)
    if (G, c, m) == (2, 6, 3):
        return [(F(1), "A2")], F(3)
    return None


def cert_L(G, c, mp):
    if mp >= c - G:
        return [(F(1), "L1")], F(0)
    if mp <= 2 * c - 4 * G - 4:
        return [(F(1), "L2")], F(0)
    if c == 3 * G + 2 and mp == 2 * G + 1:
        return [(F(G + 1, G + 3), "L1"), (F(2, G + 3), "L2")], F(0)
    if c == 3 * G + 1 and mp == 2 * G and G >= 2:
        return [(F(1), "L6")], F(0)
    if c == 3 * G + 1 and mp == 2 * G - 1 and G >= 3:
        return [(F(1), "L2")], F(3, 2)
    if c == 3 * G and mp == 2 * G - 1:
        return [(F(1), "L6")], F(0)
    if c == 3 * G and mp == 2 * G - 2 and G >= 3:
        return [(F(1), "L2")], F(3, 2)
    if c == 3 * G and mp == 2 * G - 3 and G >= 4:
        return [(F(1), "L2")], F(3, 4)
    sueltos = {
        (0, 1, 0): ([(F(1), "L4")], F(0)),
        (1, 4, 2): ([(F(1, 3), "L1"), (F(2, 3), "L2")], F(0)),
        (1, 4, 1): ([(F(2, 3), "L3"), (F(1, 3), "L7")], F(0)),
        (2, 7, 3): ([(F(1), "L7")], F(0)),
        (1, 3, 0): ([(F(1), "L1")], F(0)),
        (2, 6, 2): ([(F(1), "L3")], F(2)),
        (2, 6, 1): ([(F(1), "L3")], F(1)),
        (3, 9, 3): ([(F(1), "L3")], F(3, 2)),
    }
    return sueltos.get((G, c, mp))


def atomo(nombre, G, c, m, mp, b, s, t):
    K = c + 1 - 2 * b
    return {
        "A": lambda: F(m - s, 2),
        "A2": lambda: F(2 * m, 3) - s,
        "B": lambda: F(K - t),
        "L1": lambda: F(s),
        "L2": lambda: c - 2 * b - F(mp - t, 2),
        "L3": lambda: c - 2 * b - (F(2 * mp, 3) - t),
        "L4": lambda: 1 - b - F(mp - t, 2),
        "L6": lambda: b - F(mp - t, 2),
        "L7": lambda: b - (F(2 * mp, 3) - t),
    }[nombre]()


def Ph(G, c, b):
    return F(c + 1 - 3 * G, 3) - (b - G)


def chequear_certificados(Gmax=60, extra_c=12):
    fallas, sin_caso, chequeos = [], [], 0
    for G in range(0, Gmax + 1):
        cmin = max(3 * G, 2 * G + 1)  # (F4) y (F5)
        for c in range(cmin, 3 * G + extra_c + 1):
            for m in range(0, 2 * c + 8):  # (U) con |J| = m
                cert = cert_U(G, c, m)
                if cert is None:
                    sin_caso.append(("U", G, c, m))
                    continue
                lam, nu = cert
                for b, s, t in estados_U(G, m):
                    K = c + 1 - 2 * b
                    assert K >= 0
                    izq = F(min(m - s, K))
                    der = sum(l * atomo(a, G, c, m, None, b, s, t) for l, a in lam) + nu * Ph(G, c, b)
                    chequeos += 1
                    if izq < der:
                        fallas.append(("U", G, c, m, b, s, izq, der))
            for mp in range(0, 2 * c + 8):  # (L) con |J^c| = m'
                cert = cert_L(G, c, mp)
                if cert is None:
                    sin_caso.append(("L", G, c, mp))
                    continue
                lam, nu = cert
                for b, s, t in estados_L(G, mp):
                    W = F(max(c - 2 * b - mp + t, 0))
                    der = sum(l * atomo(a, G, c, None, mp, b, s, t) for l, a in lam) - nu * Ph(G, c, b)
                    chequeos += 1
                    if W > der:
                        fallas.append(("L", G, c, mp, b, t, W, der))
    return chequeos, fallas, sin_caso


def chequear_esperanzas_atomos(rng, N=3000):
    """Chequea en ejemplos concretos E[atomo] >= P_J (U) / <= P_J (L) y E Ph > 0,
    con beta de arcos de Bernoulli calculado exactamente."""
    malos = 0
    for _ in range(N):
        n = rng.randint(2, 6)
        f = [pmf_aleatoria(rng) for _ in range(n)]
        P = sum(x[1] for x in f); Q = sum(x[2] for x in f)
        T = P + Q; mu = P + 2 * Q
        if T <= 1 or mu.denominator == 1:
            continue
        c = math.floor(mu); G = math.floor(Q)
        ley = ley_arcos([x[2] for x in f])
        for J in subconjuntos(n):
            Jc = [i for i in range(n) if i not in J]
            m, mp = len(J), len(Jc)
            PJ = sum(f[i][1] for i in J)
            E = {k: F(0) for k in ["A", "A2", "B", "L1", "L2", "L3", "L4", "L6", "L7"]}
            EPh = F(0)
            for beta, pr in ley.items():
                b = len(beta); s = len(beta & set(J)); t = b - s
                for k in E:
                    E[k] += pr * atomo(k, G, c, m, mp, b, s, t)
                EPh += pr * Ph(G, c, b)
            for k in ["A", "A2", "B"]:
                if E[k] < PJ:
                    malos += 1
            for k in ["L1", "L2", "L3", "L6", "L7", "L4"]:
                if E[k] > PJ:
                    malos += 1
            if EPh <= 0:
                malos += 1
    return malos


# ---------------------------------------------------------------------------
# Utilidades exactas
# ---------------------------------------------------------------------------


def subconjuntos(n):
    for r in range(n + 1):
        yield from itertools.combinations(range(n), r)


def ley_arcos(q):
    """Ley exacta de beta por arcos consecutivos de largo q_i en el círculo."""
    cortes = [F(0)]
    for x in q:
        cortes.append(cortes[-1] + x)
    puntos = sorted({x - math.floor(x) for x in cortes} | {F(0), F(1)})
    ley = {}
    for a, b in zip(puntos, puntos[1:]):
        if a == b:
            continue
        u = (a + b) / 2
        beta = frozenset(i for i in range(len(q)) if any(cortes[i] <= u + k < cortes[i + 1] for k in range(0, len(q) + 2)))
        ley[beta] = ley.get(beta, F(0)) + (b - a)
    return ley


def resolver_exacto(A, bvec):
    """Resuelve A x = b exacto (Gauss-Jordan sobre Fraction). Devuelve x o None si
    es inconsistente. Variables libres en 0."""
    A = [[F(v) for v in fila] + [F(bv)] for fila, bv in zip(A, bvec)]
    filas, cols = len(A), len(A[0]) - 1
    piv_cols, r = [], 0
    for col in range(cols):
        p = next((i for i in range(r, filas) if A[i][col] != 0), None)
        if p is None:
            continue
        A[r], A[p] = A[p], A[r]
        pv = A[r][col]
        A[r] = [v / pv for v in A[r]]
        for i in range(filas):
            if i != r and A[i][col] != 0:
                fct = A[i][col]
                A[i] = [vi - fct * vr for vi, vr in zip(A[i], A[r])]
        piv_cols.append(col)
        r += 1
        if r == filas:
            break
    for i in range(r, filas):
        if A[i][-1] != 0:
            return None
    x = [F(0)] * cols
    for i, col in enumerate(piv_cols):
        x[col] = A[i][-1]
    return x


# ---------------------------------------------------------------------------
# Generación de pmf
# ---------------------------------------------------------------------------


def pmf_aleatoria(rng, den=None):
    """(r, p, q) racional con r >= p >= q >= 0. Mezcla de los vértices
    (1,0,0), (1/2,1/2,0), (1/3,1/3,1/3) del conjunto de pmf no crecientes."""
    den = den or rng.choice([6, 12, 60, 997, 1000, 7919])
    a, b = sorted(rng.randint(0, den) for _ in range(2))
    w = [F(a, den), F(b - a, den), F(den - b, den)]  # pesos de los 3 vértices
    if rng.random() < 0.3:  # empujar hacia bordes
        k = rng.randrange(3)
        w = [F(1) if j == k else F(0) for j in range(3)] if rng.random() < 0.3 else w
    r = w[0] + w[1] / 2 + w[2] / 3
    p = w[1] / 2 + w[2] / 3
    q = w[2] / 3
    return (r, p, q)


def escalar(f, lam):
    """(1-eps) f + eps delta_0 con 1-eps = lam <= 1."""
    return [(1 - lam * (p + q), lam * p, lam * q) for (r, p, q) in f]


def instancia_adversarial(rng):
    n = rng.randint(2, 6)
    f = [pmf_aleatoria(rng) for _ in range(n)]
    P = sum(x[1] for x in f); Q = sum(x[2] for x in f)
    T, mu = P + Q, P + 2 * Q
    if T <= 1:
        return None
    modo = rng.choice(["T", "mu-", "mu+", "mu=", "mu+-"])
    d = F(1, rng.choice([1000, 10 ** 6, 10 ** 9]))
    if modo == "T":
        lam = (1 + d) / T
    else:
        enteros = [k for k in range(1, math.floor(mu) + 1)]
        k = rng.choice(enteros)
        tgt = {"mu-": k - d, "mu+": k + d, "mu=": F(k), "mu+-": k + F(1, 2)}[modo]
        if tgt <= 0:
            return None
        lam = tgt / mu
    if lam > 1:
        return None
    g = escalar(f, lam)
    if sum(x[1] + x[2] for x in g) <= 1:
        return None
    return g


# ---------------------------------------------------------------------------
# Parte 2: LP sobre la ley conjunta
# ---------------------------------------------------------------------------


def lp_conjunto(f):
    """Factibilidad de un acoplamiento con S en {floor mu, ceil mu}. Devuelve
    ('exacta'|'float'|'infactible', info)."""
    n = len(f)
    mu = sum(x[1] + 2 * x[2] for x in f)
    permit = {math.floor(mu), math.ceil(mu)}
    outs = [x for x in itertools.product(range(3), repeat=n) if sum(x) in permit]
    filas, rhs = [], []
    filas.append([1] * len(outs)); rhs.append(F(1))
    for i in range(n):
        for v in (1, 2):
            filas.append([1 if o[i] == v else 0 for o in outs]); rhs.append(f[i][v])
    A = np.array(filas, dtype=float)
    bb = np.array([float(x) for x in rhs])
    res = linprog(np.zeros(len(outs)), A_eq=A, b_eq=bb, bounds=(0, None), method="highs")
    if res.status == 2:
        # confirmar con fase 1 (mínima violación L1)
        k = len(rhs)
        A2 = np.hstack([A, np.eye(k), -np.eye(k)])
        c2 = np.concatenate([np.zeros(len(outs)), np.ones(2 * k)])
        r2 = linprog(c2, A_eq=A2, b_eq=bb, bounds=(0, None), method="highs")
        return "infactible", r2.fun
    if res.status != 0:
        return "error", res.message
    sop = [j for j, v in enumerate(res.x) if v > 1e-11]
    x = resolver_exacto([[fila[j] for j in sop] for fila in filas], rhs)
    if x is not None and all(v >= 0 for v in x):
        # verificación final exacta
        for fila, bv in zip(filas, rhs):
            assert sum(fila[j] * v for j, v in zip(sop, x)) == bv
        assert all(sum(outs[j]) in permit for j in sop)
        return "exacta", len(sop)
    return "float", float(np.max(np.abs(A @ res.x - bb)))


# ---------------------------------------------------------------------------
# Parte 3: Lema P con beta arbitraria (vértice)
# ---------------------------------------------------------------------------


def beta_extrema(q, rng):
    n = len(q)
    Q = sum(q); G = math.floor(Q)
    tam = {G, G + 1} if Q != G else {G}
    subs = [frozenset(s) for s in subconjuntos(n) if len(s) in tam]
    filas = [[1] * len(subs)] + [[1 if i in s else 0 for s in subs] for i in range(n)]
    rhs = [F(1)] + list(q)
    res = linprog(np.array([rng.random() for _ in subs]), A_eq=np.array(filas, float),
                  b_eq=np.array([float(v) for v in rhs]), bounds=(0, None), method="highs")
    if res.status != 0:
        return None
    sop = [j for j, v in enumerate(res.x) if v > 1e-11]
    x = resolver_exacto([[fila[j] for j in sop] for fila in filas], rhs)
    if x is None or any(v < 0 for v in x):
        return None
    return {subs[j]: v for j, v in zip(sop, x) if v > 0}


def hoffman_UL(f, ley):
    n = len(f)
    mu = sum(x[1] + 2 * x[2] for x in f)
    c = math.floor(mu)
    peor = None
    for J in subconjuntos(n):
        Jset = set(J)
        PJ = sum(f[i][1] for i in J)
        EU = sum(pr * min(len(Jset - b), c + 1 - 2 * len(b)) for b, pr in ley.items())
        EL = sum(pr * max(c - 2 * len(b) - len(set(range(n)) - Jset - b), 0) for b, pr in ley.items())
        hol = min(EU - PJ, PJ - EL)
        if peor is None or hol < peor[0]:
            peor = (hol, J)
    return peor


def flujo_lp(f, ley):
    n = len(f)
    mu = sum(x[1] + 2 * x[2] for x in f)
    c = math.floor(mu)
    estados = list(ley)
    var = [(i, k) for k, b in enumerate(estados) for i in range(n) if i not in b]
    Aeq = [[1.0 if v[0] == i else 0.0 for v in var] for i in range(n)]
    beq = [float(f[i][1]) for i in range(n)]
    Aub, bub = [], []
    for k, b in enumerate(estados):
        K = c + 1 - 2 * len(b); pr = float(ley[b])
        fila = [1.0 if v[1] == k else 0.0 for v in var]
        Aub.append(fila); bub.append(pr * K)
        Aub.append([-x for x in fila]); bub.append(-pr * max(K - 1, 0))
    ub = [float(ley[estados[k]]) for (_, k) in var]
    res = linprog(np.zeros(len(var)), A_eq=np.array(Aeq), b_eq=np.array(beq),
                  A_ub=np.array(Aub) if Aub else None, b_ub=np.array(bub) if bub else None,
                  bounds=list(zip([0.0] * len(var), ub)), method="highs")
    return res.status == 0


# ---------------------------------------------------------------------------


def main():
    seed = int(sys.argv[1]) if len(sys.argv) > 1 else 20261202
    rng = random.Random(seed)
    print(f"semilla {seed}")

    print("\n[1] certificados de (U) y (L), exacto, G <= 60, c <= 3G+12")
    chequeos, fallas, sin_caso = chequear_certificados()
    print(f"    desigualdades puntuales chequeadas: {chequeos}")
    print(f"    (G,c,m) sin caso asignado: {len(sin_caso)}  {sin_caso[:10]}")
    print(f"    fallas: {len(fallas)}  {fallas[:10]}")

    print("\n[1b] E[átomo] contra P_J en ejemplos concretos (beta de arcos, exacto)")
    print(f"    violaciones: {chequear_esperanzas_atomos(rng, 1500)}")

    print("\n[2] LP de la ley conjunta con S en {floor mu, ceil mu}")
    cont = {"exacta": 0, "float": 0, "infactible": 0, "error": 0}
    malos = []
    total, intentos = 0, 0
    minT, mus_cerca = None, 0
    while total < 1500 and intentos < 200000:
        intentos += 1
        if rng.random() < 0.6:
            f = instancia_adversarial(rng)
        else:
            n = rng.randint(2, 6)
            f = [pmf_aleatoria(rng) for _ in range(n)]
            if sum(x[1] + x[2] for x in f) <= 1:
                f = None
        if f is None:
            continue
        T = sum(x[1] + x[2] for x in f)
        mu = sum(x[1] + 2 * x[2] for x in f)
        assert all(r >= p >= q >= 0 and r + p + q == 1 for r, p, q in f)
        minT = T if minT is None else min(minT, T)
        if abs(mu - round(mu)) < F(1, 1000):
            mus_cerca += 1
        est, info = lp_conjunto(f)
        cont[est] += 1
        total += 1
        if est in ("infactible", "error"):
            malos.append((f, est, info))
    print(f"    instancias: {total}  resultado: {cont}")
    print(f"    min T - 1 = {float(minT - 1):.3e}; con |mu - entero| < 1e-3: {mus_cerca}")
    for f, est, info in malos[:5]:
        print("    CONTRAEJEMPLO?", est, info, f)

    print("\n[3] Lema P con beta extrema arbitraria: (U),(L) exactos vs. LP de flujo")
    n_ok = n_inf = n_desac = n_tot = 0
    peor_hol = None
    while n_tot < 600:
        n = rng.randint(2, 6)
        f = [pmf_aleatoria(rng) for _ in range(n)]
        if rng.random() < 0.5:
            g = instancia_adversarial(rng)
            if g is not None:
                f = g
        n = len(f)
        T = sum(x[1] + x[2] for x in f); mu = sum(x[1] + 2 * x[2] for x in f)
        if T <= 1 or mu.denominator == 1:
            continue
        ley = beta_extrema([x[2] for x in f], rng)
        if ley is None:
            continue
        n_tot += 1
        hol, J = hoffman_UL(f, ley)
        fl = flujo_lp(f, ley)
        peor_hol = hol if peor_hol is None else min(peor_hol, hol)
        if hol >= 0:
            n_ok += 1
        else:
            n_inf += 1
            print("    FALLA (U)/(L):", hol, J, f, ley)
        if (hol >= 0) != fl:
            n_desac += 1
            print("    DESACUERDO Hoffman vs LP:", float(hol), fl, f)
    print(f"    casos {n_tot}: (U),(L) valen en {n_ok}, fallan en {n_inf}; desacuerdos con LP: {n_desac}; holgura mínima {float(peor_hol):.3e}")

    print("\n[4] Control: pmf con p >= q pero sin r >= p")
    fallas_ctrl = tot_ctrl = 0
    while tot_ctrl < 300:
        n = rng.randint(2, 5)
        f = []
        for _ in range(n):
            den = 60
            q = F(rng.randint(0, 20), den)
            p = F(rng.randint(q.numerator, 60 - q.numerator), den) if q * 2 <= 1 else q
            if p + q > 1:
                continue
            f.append((1 - p - q, p, q))
        if len(f) < 2 or sum(x[1] + x[2] for x in f) <= 1:
            continue
        tot_ctrl += 1
        est, _ = lp_conjunto(f)
        fallas_ctrl += est == "infactible"
    print(f"    infactibles: {fallas_ctrl}/{tot_ctrl} (se espera > 0: el LP detecta fallas)")


if __name__ == "__main__":
    main()
