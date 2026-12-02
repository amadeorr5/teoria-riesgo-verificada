"""Experimento 04: ¿la contramonotonía secuencial alcanza el mínimo en orden convexo?

Construcción: T = X_a (+) X_b contramonótonas; S = T (+) X_c contramonótonas, para cada orden (a,b,c).
Se compara su transformada stop-loss con m_k = min E(S-k)_+ (LP). Todo exacto en Fraction salvo m_k.
Pregunta: en las clases unimodal / log-cóncava, ¿algún orden alcanza m_k para todo k?
"""
import itertools, random, sys
from fractions import Fraction as Fr
from lp_comun import mk_todos, binom_pmf_frac


def contra(p, q):
    """Ley de X+Y con X~p, Y~q contramonótonas (cuantiles en U y 1-U). p,q: dict valor->prob."""
    xs = sorted(p); ys = sorted(q, reverse=True)
    i = j = 0; ra = p[xs[0]]; rb = q[ys[0]]; out = {}
    while True:
        m = min(ra, rb)
        if m > 0:
            out[xs[i] + ys[j]] = out.get(xs[i] + ys[j], 0) + m
        ra -= m; rb -= m
        if ra == 0:
            i += 1
            if i == len(xs): break
            ra = p[xs[i]]
        if rb == 0:
            j += 1
            if j == len(ys): break
            rb = q[ys[j]]
    return out


def stoploss(law, k):
    return sum(w * max(s - k, 0) for s, w in law.items())


def mejor_secuencial(margs):
    d = [{v: Fr(w) for v, w in enumerate(m) if w} for m in margs]
    mk = mk_todos([[float(x) for x in m] for m in margs])
    mejor = None
    for a, b, c in itertools.permutations(range(3)):
        if a > b: continue
        S = contra(contra(d[a], d[b]), d[c])
        exceso = max(float(stoploss(S, k)) - mk[k] for k in mk)
        if mejor is None or exceso < mejor[0]:
            mejor = (exceso, (a, b, c), S)
    return mejor


if __name__ == "__main__":
    sys.path.insert(0, ".")
    from exp03_clases_aleatorias import unimodal, logconcava, positiva  # noqa (usa su rng)
    casos = {"Bin(2,.3)+Bin(3,.5)+Bin(4,.2)": [binom_pmf_frac(m, Fr(p)) for m, p in [(2, "3/10"), (3, "1/2"), (4, "1/5")]],
             "3xBin(4,.2)": [binom_pmf_frac(4, Fr(1, 5))] * 3}
    for n, m in casos.items():
        e, o, _ = mejor_secuencial(m)
        print(f"{n}: exceso de la mejor secuencial = {e:.2e} (orden {o})")
    for nombre, gen in [("logconcava", logconcava), ("unimodal", unimodal), ("positiva", positiva)]:
        alcanza, N = 0, 200
        for _ in range(N):
            e, _, _ = mejor_secuencial([gen() for _ in range(3)])
            alcanza += e < 1e-7
        print(f"{nombre}: la mejor secuencial alcanza el mínimo en {alcanza}/{N}")
