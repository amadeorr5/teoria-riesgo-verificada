"""Lema Q (verificacion exacta): P(V = v) es creciente en 0 <= v <= L para toda clase
(L, B), V = W1 + W2 - W3 en p = 1/2; se informa max/min de P(V = v) en [0, L]
y el maximo de q_b / q_m con b < m."""
import sys, itertools
sys.path.insert(0, ".")
from exp07_exacto import q_de_clase, bordes
for L in range(2, int(sys.argv[1]) + 1):
    Bs = set(bordes(s) for s in itertools.product((0,1), repeat=L))
    mono = True; worst = 0.0; worstq = 0.0
    for B in Bs:
        try:
            PV = q_de_clase(L, B)
        except AssertionError:
            print("  (no libre de cuadrados)", B); continue
        P = [PV(v) for v in range(0, L + 1)]
        if any(P[i+1] < P[i] for i in range(L)): mono = False
        worst = max(worst, float(max(P) / min(P)))
        q = [P[b] + P[b-1] for b in range(1, L+1)]
        worstq = max(worstq, max(float(q[i]/q[j]) for i in range(L) for j in range(i+1, L)))
    print(L, len(Bs), "P(V=v) creciente en [0,L]:", mono, " max P/min P:", worst, " max q_b/q_m (b<m):", worstq, flush=True)
