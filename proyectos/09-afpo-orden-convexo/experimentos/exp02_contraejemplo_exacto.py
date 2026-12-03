"""exp02: contraejemplo exacto en racionales a la Conjetura 5.3 de Niakh.
v1(x)=x^2/2, v2(x)=x^3/3 (sigma1=1, sigma2=2=2*sigma1, la familia de la Prop. 5.4).
Borch: alpha1*h1 = alpha2*h2^2; con a = alpha1/alpha2: h1 = h2^2/a, h1+h2 = s."""
from fractions import Fraction as F
S  = {F(2): F(1,4), F(12): F(7,10), F(72): F(1,20)}
St = {F(2): F(17,20), F(72): F(3,20)}
a, at = F(1), F(25,12)
h2  = {F(2): F(1), F(12): F(3), F(72): F(8)}
h2t = {F(2): F(5,4), F(72): F(45,4)}
E = lambda d, f: sum(p*f(x) for x, p in d.items())
assert sum(S.values()) == 1 and sum(St.values()) == 1
assert E(S, lambda x: x) == E(St, lambda x: x) == F(25,2)
# Borch + reparto total
for s, u in h2.items():  assert u > 0 and u*u/a + u == s and s - u > 0
for s, u in h2t.items(): assert u > 0 and u*u/at + u == s and s - u > 0
# justicia actuarial: E h2 = E X2 = 11/4, E h1 = E X1 = 39/4
assert E(S, lambda s: h2[s]) == E(St, lambda s: h2t[s]) == F(11,4)
assert E(S, lambda s: s - h2[s]) == E(St, lambda s: s - h2t[s]) == F(39,4)
# S <=cx S~: 12 = (6/7)*2 + (1/7)*72 y los pesos cierran
assert F(6,7)*2 + F(1,7)*72 == 12
assert S[F(2)] + S[F(12)]*F(6,7) == St[F(2)] and S[F(72)] + S[F(12)]*F(1,7) == St[F(72)]
# stop-loss en los quiebres (control redundante)
for t in [F(2), F(12), F(72)]:
    assert E(S, lambda x: max(x-t, 0)) <= E(St, lambda x: max(x-t, 0))
# Falla participante 2: g(x) = (5/4 - x)_+
g = lambda x: max(F(5,4) - x, 0)
print('participante 2: E g(h2(S)) =', E(S, lambda s: g(h2[s])), ' E g(h2~(S~)) =', E(St, lambda s: g(h2t[s])))
# Falla participante 1: g(x) = (x - 243/4)_+
g1 = lambda x: max(x - F(243,4), 0)
print('participante 1: E g(h1(S)) =', E(S, lambda s: g1(s-h2[s])), ' E g(h1~(S~)) =', E(St, lambda s: g1(s-h2t[s])))
print('h1(S) en', [str(s-u) for s,u in h2.items()], ' h1~(S~) en', [str(s-u) for s,u in h2t.items()])
print('OK: todas las comprobaciones exactas pasan')
