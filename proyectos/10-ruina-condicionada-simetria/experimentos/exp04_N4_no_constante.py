"""exp04: N = 4 con p(1) = p(3), r(1) = r(3) y r(2) distinto (r no constante).
Leyes exactas (fractions) de W_{0:i:4} para (p,q) y (q,p), n <= 40, i = 1, 2, 3."""
from fractions import Fraction as F
def wtab(N, p, q, nmax):
    w = [F(1) if i == N else F(0) for i in range(N+1)]; out = [w[:]]
    for _ in range(nmax):
        w = [F(0)] + [p[k]*w[k+1] + q[k]*w[k-1] + (1-p[k]-q[k])*w[k] for k in range(1, N)] + [F(0)]
        out.append(w[:])
    return out
N = 4
p = [0, F(1,5), F(1,7), F(1,5), 0]
r = [0, F(2), F(1,3), F(2), 0]     # r(2) != r(1) = r(3)
q = [r[k]*p[k] for k in range(N+1)]
A, B = wtab(N, p, q, 40), wtab(N, q, p, 40)
for i in (1, 2, 3):
    # ley condicional truncada: comparar w(n,i)/w'(n,i) (si la ley es simetrica, el cociente es constante en n)
    ratios = {A[n][i]/B[n][i] for n in range(41) if B[n][i] != 0}
    print('i=%d: cocientes w/w\' distintos en n<=40: %d  %s' % (i, len(ratios), '(cociente constante => ley simetrica)' if len(ratios) == 1 else '(ley NO simetrica)'))
