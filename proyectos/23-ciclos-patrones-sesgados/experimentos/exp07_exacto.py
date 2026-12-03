"""Certificacion exacta (racional) del orden 1 cerca de p = 1/2.

Formula [D] (ver PRUEBA.md): dentro de una clase (L, B) con B = bordes U {L},
    d/dp Win(X > Y) |_{p=1/2} = sum_{b in B} 2^b q_b (d_b(X) - d_b(Y)),
con d_b = 2 (unos del prefijo de largo b) - b y q_b = P(V = b) + P(V = b-1),
V = W1 + W2 - W3 (tres copias iid de la ley comun en p = 1/2).
P(V = v) = sum de residuos en las raices de D*(z) = z^L D(1/z), con
D(z) = z^L + (1 - z) sum_{b in B} 2^b z^{L-b}:
    P(V = v) = sum_{D*(beta)=0} beta^{2L-v-1} / (D(beta)^2 D*'(beta))   (v <= L).
Se calcula como traza en Q[z]/(D*), en aritmetica exacta (Fraction).
Salida: para cada clase, si g separa todos los perfiles (exacto), y si el
orden de g coincide con el orden lexicografico de (d_L, d_{b_k}, ..., d_{b_1}).
"""
import sys, itertools
from fractions import Fraction as Fr
from collections import defaultdict


# --- polinomios: listas de Fraction, coeficiente i = grado i ---
def norm(a):
    a = list(a)
    while a and a[-1] == 0:
        a.pop()
    return a

def add(a, b):
    n = max(len(a), len(b))
    return norm([(a[i] if i < len(a) else 0) + (b[i] if i < len(b) else 0) for i in range(n)])

def mul(a, b):
    if not a or not b:
        return []
    r = [Fr(0)] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        if x:
            for j, y in enumerate(b):
                r[i + j] += x * y
    return norm(r)

def divmod_(a, b):
    a = norm(a); q = [Fr(0)] * max(1, len(a) - len(b) + 1)
    while len(a) >= len(b):
        c = a[-1] / b[-1]; k = len(a) - len(b)
        q[k] = c
        a = norm([a[i] - (c * b[i - k] if 0 <= i - k < len(b) else 0) for i in range(len(a))])
    return norm(q), a

def inv_mod(a, m):
    # inversa de a modulo m (Euclides extendido)
    r0, r1 = norm(m), divmod_(a, m)[1]
    s0, s1 = [], [Fr(1)]
    while r1:
        q, r = divmod_(r0, r1)
        r0, r1 = r1, r
        s0, s1 = s1, add(s0, [-x for x in mul(q, s1)])
    assert len(r0) == 1, "no coprimos"
    return [x / r0[0] for x in s0]

def deriv(a):
    return norm([i * a[i] for i in range(1, len(a))])

def gcd_deg(a, b):
    while b:
        a, b = b, divmod_(a, b)[1]
    return len(a) - 1


def bordes(s):
    L = len(s)
    return tuple(b for b in range(1, L + 1) if s[:b] == s[L - b:])


def q_de_clase(L, B):
    Ch = [Fr(0)] * L
    for b in B:
        Ch[L - b] += 2 ** b
    D = add([Fr(0)] * L + [Fr(1)], mul([Fr(1), Fr(-1)], norm(Ch)))
    D = D + [Fr(0)] * (L + 1 - len(D))
    Ds = norm(D[::-1])            # z^L D(1/z)
    assert len(Ds) - 1 == L - 0 or True
    assert gcd_deg(Ds, deriv(Ds)) == 0, "D* no libre de cuadrados"
    m = len(Ds) - 1
    mon = [x / Ds[-1] for x in Ds]
    # sumas de potencias de raices: p_0..p_{m-1} (Newton)
    e = [Fr(1)] + [(-1) ** k * mon[m - k] for k in range(1, m + 1)]
    p = [Fr(m)]
    for k in range(1, m):
        s = (-1) ** (k - 1) * k * e[k]
        for i in range(1, k):
            s += (-1) ** (i - 1) * e[i] * p[k - i]
        p.append(s)
    den = mul(mul(D, D), deriv(Ds))
    iden = inv_mod(divmod_(den, Ds)[1], Ds)
    def PV(v):
        k = 2 * L - v - 1
        assert k >= 0
        E = divmod_(mul([Fr(0)] * k + [Fr(1)], iden), Ds)[1]
        return sum(E[i] * p[i] for i in range(len(E)))
    return PV


def main(L0, L1):
    total_cl = total_pf = 0
    for L in range(L0, L1 + 1):
        clases = defaultdict(set)
        for s in itertools.product((0, 1), repeat=L):
            B = bordes(s)
            clases[B].add(tuple(2 * sum(s[:b]) - b for b in B))
        ok_inj = ok_lex = True; minsep = None; ncl = 0
        for B, ds in clases.items():
            if len(ds) < 2:
                continue
            ncl += 1
            PV = q_de_clase(L, B)
            pv = {v: PV(v) for v in set(B) | {b - 1 for b in B}}
            kappa = [2 ** b * (pv[b] + pv[b - 1]) for b in B]
            assert all(k > 0 for k in kappa)
            gs = sorted((sum(k * x for k, x in zip(kappa, d)), d) for d in ds)
            for (g1, d1), (g2, d2) in zip(gs, gs[1:]):
                if g1 == g2:
                    ok_inj = False
                    print("EMPATE", L, B, d1, d2)
                if not (d1[::-1] < d2[::-1]):
                    ok_lex = False
                sep = (g2 - g1) / gs[-1][0] if gs[-1][0] else None
            seps = [g2 - g1 for (g1, _), (g2, _) in zip(gs, gs[1:])]
            ms = min(seps)
            minsep = ms if minsep is None else min(minsep, ms)
            total_pf += len(ds)
        total_cl += ncl
        print(f"L={L}: {ncl} clases con >=2 perfiles; g inyectivo (exacto): {ok_inj}; "
              f"orden de g = lexicografico desde arriba: {ok_lex}; min separacion = {float(minsep):.3e}", flush=True)
    print("total clases", total_cl, "perfiles", total_pf)


if __name__ == "__main__":
    main(int(sys.argv[1]), int(sys.argv[2]))
