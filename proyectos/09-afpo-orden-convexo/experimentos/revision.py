"""Revisión independiente del proyecto 09 (Niakh, Conj. 5.3). No reutiliza código del autor.

R1. Teorema 1 exacto (fractions + raíces exactas): pesos de Borch resueltos desde cero (bisección
    sobre la condición de justicia con la regla de Borch resuelta numéricamente, y luego exacta),
    justicia, S <=_cx S~ (por primas stop-loss en todos los puntos de quiebre), y falla para i=1,2
    (comparando E(x-t)_+ y E(t-x)_+ en todos los t relevantes).
R2. Versión §3 (Supuestos 2.1-2.2): medias, máximos, psi C^1, y que la regla de Borch con la v'
    modificada en los átomos coincide (resolviendo la ecuación con la v' modificada).
R3. Teorema 2: pools al azar con mismos extremos y potencias sigma_1 != sigma_2 -> falla para ambos.
R4. Corolario 2': el ejemplo numérico (X1 en {1,3}, X2 en {1,2,3}, X2~ en {1,3}).
R5. Teorema 3: (i) con el mismo sigma la conclusión vale en pools al azar; (ii) con v' no potencia
    (v1' = x, v2' = x + x^3) la construcción de (a)=>(b) produce una falla.
"""
from fractions import Fraction as Fr
import itertools
import math
import numpy as np
from scipy.optimize import brentq

rng = np.random.default_rng(20261202)


# ------------------------------------------------------------ utilidades de leyes finitas
def mean(law):
    return sum(p * x for x, p in law)


def sl(law, t):  # E (X - t)_+
    return sum(p * max(x - t, 0) for x, p in law)


def sl_low(law, t):  # E (t - X)_+
    return sum(p * max(t - x, 0) for x, p in law)


def cx_le(A, B, tol=0):
    """A <=_cx B para leyes finitas: medias iguales y E(X-t)_+ menor en todos los átomos de ambas."""
    if abs(mean(A) - mean(B)) > tol:
        return False, "medias"
    ts = sorted(set([x for x, _ in A] + [x for x, _ in B]))
    for t in ts:
        if sl(A, t) > sl(B, t) + tol:
            return False, t
    return True, None


def push(law, f):
    out = {}
    for x, p in law:
        y = f(x)
        out[y] = out.get(y, 0) + p
    return list(out.items())


# ------------------------------------------------------------ Borch general (n = 2)
def borch_h2(s, lam, g1, g2):
    """h2 en (0,s) con lam*g1(s-h) = g2(h)."""
    if s <= 0:
        return 0.0
    f = lambda h: lam * g1(s - h) - g2(h)
    return brentq(f, 0.0, s, xtol=1e-15, rtol=1e-15, maxiter=500)


def afpo_lambda(law, EX2, g1, g2):
    F = lambda L: sum(p * borch_h2(x, math.exp(L), g1, g2) for x, p in law) - EX2
    return math.exp(brentq(F, -60, 60, xtol=1e-14))


def main():
    out = []

    def P(*a):
        s = " ".join(str(x) for x in a)
        print(s); out.append(s)

    # ================= R1
    P("== R1. Teorema 1 ==")
    S = [(Fr(2), Fr(1, 4)), (Fr(12), Fr(7, 10)), (Fr(72), Fr(1, 20))]
    St = [(Fr(2), Fr(17, 20)), (Fr(72), Fr(3, 20))]
    P("sumas de probabilidades:", sum(p for _, p in S), sum(p for _, p in St), "| E S, E S~:", mean(S), mean(St))
    g1 = lambda x: x          # v1' (v1 = x^2/2)
    g2 = lambda x: x * x      # v2' (v2 = x^3/3)
    EX2 = Fr(11, 4)
    lamS = afpo_lambda([(float(x), float(p)) for x, p in S], float(EX2), g1, g2)
    lamSt = afpo_lambda([(float(x), float(p)) for x, p in St], float(EX2), g1, g2)
    P(f"peso de Borch lambda = alpha1/alpha2 resuelto numéricamente: S {lamS:.12f}, S~ {lamSt:.12f} "
      f"(TEOREMA: a = 1 y 25/12 = {25/12:.12f})")
    # exacto: con a = lambda, Borch es a*h1 = h2^2 -> h2^2 + a h2 - a s = 0
    def h2ex(a, s):
        # raíz racional esperada; se verifica la ecuación exacta
        disc = a * a + 4 * a * s
        num, den = disc.numerator, disc.denominator
        rn, rd = math.isqrt(num), math.isqrt(den)
        assert rn * rn == num and rd * rd == den, ("no racional", a, s)
        return (Fr(rn, rd) - a) / 2
    for a, law, nm in [(Fr(1), S, "S"), (Fr(25, 12), St, "S~")]:
        rows = []
        for s, _ in law:
            h2 = h2ex(a, s); h1 = s - h2
            assert a * h1 == h2 * h2 and 0 < h2 < s
            rows.append((s, h2, h1))
        Eh2 = sum(p * h2 for (s, p), (_, h2, _) in zip(law, rows))
        Eh1 = sum(p * h1 for (s, p), (_, _, h1) in zip(law, rows))
        P(f"  {nm}: a = {a}: (s, h2, h1) = {[(str(s), str(b), str(c)) for s, b, c in rows]}; E h2 = {Eh2}, E h1 = {Eh1}")
    ok, why = cx_le(S, St)
    P("S <=_cx S~:", ok, "| primas stop-loss en t=2,12,72:", [(str(sl(S, t)), str(sl(St, t))) for t in (2, 12, 72)])
    h2S = push(S, lambda s: h2ex(Fr(1), s)); h2St = push(St, lambda s: h2ex(Fr(25, 12), s))
    h1S = push(S, lambda s: s - h2ex(Fr(1), s)); h1St = push(St, lambda s: s - h2ex(Fr(25, 12), s))
    P("h2(S) <=_cx h2~(S~):", cx_le(h2S, h2St), "| testigo E(5/4 - x)_+ :", sl_low(h2S, Fr(5, 4)), "vs", sl_low(h2St, Fr(5, 4)))
    P("h1(S) <=_cx h1~(S~):", cx_le(h1S, h1St), "| testigo E(x - 243/4)_+ :", sl(h1S, Fr(243, 4)), "vs", sl(h1St, Fr(243, 4)))
    P("min/max: h2(S) min", min(x for x, _ in h2S), "h2~ min", min(x for x, _ in h2St),
      "| h1(S) max", max(x for x, _ in h1S), "h1~ max", max(x for x, _ in h1St))
    # máximos de X_i en la versión con X_i proporcionales
    P("no-ripoff con X_i proporcionales: max X1 =", Fr(39, 50) * 72, "< h1(72) = 64 -> el ejemplo base viola h_i <= max X_i;"
      " la versión §3 lo arregla")

    # ================= R2
    P("\n== R2. Versión §3 (Supuestos 2.1-2.2) ==")
    # pool S: S=72 -> (72,0) 1/40, (0,72) 1/40; S in {2,12}: X2 = 19/178 S
    jS = [((Fr(72), Fr(0)), Fr(1, 40)), ((Fr(0), Fr(72)), Fr(1, 40))]
    for s, p in [(Fr(2), Fr(1, 4)), (Fr(12), Fr(7, 10))]:
        x2 = Fr(19, 178) * s; jS.append(((s - x2, x2), p))
    jSt = [((Fr(72), Fr(0)), Fr(1, 8)), ((Fr(0), Fr(72)), Fr(1, 40))]
    x2 = Fr(19, 34) * 2; jSt.append(((2 - x2, x2), Fr(17, 20)))
    for nm, j, law in [("S", jS, S), ("S~", jSt, St)]:
        EX1 = sum(p * a for (a, b), p in j); EX2_ = sum(p * b for (a, b), p in j)
        mx1 = max(a for (a, b), p in j); mx2 = max(b for (a, b), p in j)
        mn = all(a >= 0 and b >= 0 for (a, b), p in j)
        lawS = {}
        for (a, b), p in j:
            lawS[a + b] = lawS.get(a + b, 0) + p
        P(f"  {nm}: total prob {sum(p for _, p in j)}; E X1 = {EX1}, E X2 = {EX2_}; max X1 = {mx1}, max X2 = {mx2}; "
          f"no negativos {mn}; ley de la suma = ley de {nm}: {sorted(lawS.items()) == sorted(law)}")
    psi = lambda x: 1e300 if x >= 72 else (max(x - 65, 0) ** 2) / (72 - x)
    dpsi = lambda x: 0.0 if x <= 65 else (2 * (x - 65) * (72 - x) + (x - 65) ** 2) / (72 - x) ** 2
    P("  psi: C^1 en 65 (derivadas laterales):", dpsi(65 - 1e-9), dpsi(65 + 1e-9), "| psi(71.999) =", psi(71.999))
    G1 = lambda x: x + psi(x); G2 = lambda x: x * x + psi(x)
    for lam, law, nm in [(1.0, S, "S"), (25 / 12, St, "S~")]:
        hs = [borch_h2(float(s), lam, G1, G2) for s, _ in law]
        P(f"  Borch con v' modificada, {nm}, lambda={lam:.6f}: h2 = {[round(h, 12) for h in hs]}")
    lamS2 = afpo_lambda([(float(x), float(p)) for x, p in S], 2.75, G1, G2)
    lamSt2 = afpo_lambda([(float(x), float(p)) for x, p in St], 2.75, G1, G2)
    P(f"  pesos AFPO con v' modificada: {lamS2:.12f}, {lamSt2:.12f}")

    # ================= R3
    P("\n== R3. Teorema 2 (mismos extremos, potencias distintas) ==")
    nfail = [0, 0]; ntot = 0; nonly = 0
    for _ in range(200):
        s1, s2 = rng.choice([0.5, 1, 2, 3]), rng.choice([0.5, 1, 2, 3])
        if s1 == s2:
            continue
        g1 = (lambda s: (lambda x: x ** s))(s1); g2 = (lambda s: (lambda x: x ** s))(s2)
        m, M = rng.uniform(0.5, 3), rng.uniform(5, 30)
        # S: m, y, M ; S~: dispersión completa de y a {m, M}
        y = rng.uniform(m + 0.1, M - 0.1)
        pm, py = rng.uniform(0.05, 0.5), rng.uniform(0.05, 0.5)
        pM = 1 - pm - py
        if pM <= 0.02:
            continue
        th = (M - y) / (M - m)
        A = [(m, pm), (y, py), (M, pM)]
        B = [(m, pm + py * th), (M, pM + py * (1 - th))]
        ES = mean(A); EX2 = rng.uniform(0.1, 0.9) * ES
        lA = afpo_lambda(A, EX2, g1, g2); lB = afpo_lambda(B, EX2, g1, g2)
        hA2 = [borch_h2(x, lA, g1, g2) for x, _ in A]; hB2 = [borch_h2(x, lB, g1, g2) for x, _ in B]
        f2 = min(hB2) > min(hA2) + 1e-10 or max(hB2) < max(hA2) - 1e-10   # extremo que viola cx
        hA1 = [x - h for (x, _), h in zip(A, hA2)]; hB1 = [x - h for (x, _), h in zip(B, hB2)]
        f1 = min(hB1) > min(hA1) + 1e-10 or max(hB1) < max(hA1) - 1e-10
        ntot += 1; nfail[0] += f1; nfail[1] += f2; nonly += (f1 and f2)
    P(f"  {ntot} pares: falla para 1 en {nfail[0]}, para 2 en {nfail[1]}, para ambos en {nonly}")

    # ================= R4
    P("\n== R4. Corolario 2' (ejemplo de exp04) ==")
    # sigma? TEOREMA no lo fija en el texto; se prueban (1,2) y (1,3)
    X1 = [(1, .5), (3, .5)]
    X2 = [(1, .25), (2, .5), (3, .25)]
    X2t = [(1, .5), (3, .5)]
    conv = lambda A, B: push([(a + b, p * q) for (a, p), (b, q) in itertools.product(A, B)], lambda z: z)
    for (s1, s2) in [(1, 2), (1, 3)]:
        g1 = (lambda s: (lambda x: x ** s))(s1); g2 = (lambda s: (lambda x: x ** s))(s2)
        A, B = conv(X1, X2), conv(X1, X2t)
        EX2 = mean(X2)
        lA = afpo_lambda(A, EX2, g1, g2); lB = afpo_lambda(B, EX2, g1, g2)
        hA2 = [borch_h2(x, lA, g1, g2) for x, _ in A]; hB2 = [borch_h2(x, lB, g1, g2) for x, _ in B]
        hA1 = [x - h for (x, _), h in zip(A, hA2)]; hB1 = [x - h for (x, _), h in zip(B, hB2)]
        P(f"  sigma=({s1},{s2}): S<=cx S~ {cx_le(A, B, 1e-12)[0]}; min h2 {min(hA2):.5f} vs {min(hB2):.5f}; "
          f"max h1 {max(hA1):.5f} vs {max(hB1):.5f}")

    # ================= R5
    P("\n== R5. Teorema 3 ==")
    viol = 0
    for _ in range(100):
        sg = rng.choice([0.5, 1, 2]); c2 = rng.uniform(0.2, 5)
        g1 = (lambda s: (lambda x: x ** s))(sg); g2 = (lambda s, c: (lambda x: c * x ** s))(sg, c2)
        k = int(rng.integers(2, 5)); xs = np.sort(rng.uniform(0.5, 20, k)); ps = rng.dirichlet(np.ones(k))
        A = list(zip(xs, ps))
        # S~: dispersión media-preservante de un átomo interior
        B = list(A)
        j = int(rng.integers(0, k)); x0, p0 = B.pop(j)
        lo, hi = x0 * rng.uniform(0.1, 0.9), x0 + rng.uniform(0.1, 5); th = (hi - x0) / (hi - lo)  # lo > 0
        B += [(lo, p0 * th), (hi, p0 * (1 - th))]
        EX2 = rng.uniform(0.1, 0.9) * mean(A)
        lA = afpo_lambda(A, EX2, g1, g2); lB = afpo_lambda(B, EX2, g1, g2)
        for idx in (1, 2):
            fa = [borch_h2(x, lA, g1, g2) for x, _ in A]; fb = [borch_h2(x, lB, g1, g2) for x, _ in B]
            if idx == 1:
                fa = [x - h for (x, _), h in zip(A, fa)]; fb = [x - h for (x, _), h in zip(B, fb)]
            LA = list(zip(fa, [p for _, p in A])); LB = list(zip(fb, [p for _, p in B]))
            if not cx_le(LA, LB, 1e-9)[0]:
                viol += 1
    P(f"  mismo sigma (reglas proporcionales): violaciones en 100 pares al azar x 2 participantes = {viol}")
    g1 = lambda x: x; g2 = lambda x: x + x ** 3
    x, y, z = 1.0, 3.0, 9.0; th = (z - y) / (z - x)
    A = [(x, .3), (y, .4), (z, .3)]; B = [(x, .3 + .4 * th), (z, .3 + .4 * (1 - th))]
    lam0 = 1.0; EX2 = sum(p * borch_h2(s, lam0, g1, g2) for s, p in A)
    lA = afpo_lambda(A, EX2, g1, g2); lB = afpo_lambda(B, EX2, g1, g2)
    hA2 = [borch_h2(s, lA, g1, g2) for s, _ in A]; hB2 = [borch_h2(s, lB, g1, g2) for s, _ in B]
    P(f"  v1'=x, v2'=x+x^3: lambda(S)={lA:.6f} (=lam0), lambda(S~)={lB:.6f}; "
      f"min h2 {min(hA2):.6f} vs {min(hB2):.6f}; max h1 {max(s-h for (s,_),h in zip(A,hA2)):.6f} vs "
      f"{max(s-h for (s,_),h in zip(B,hB2)):.6f}")
    return out


if __name__ == "__main__":
    main()
