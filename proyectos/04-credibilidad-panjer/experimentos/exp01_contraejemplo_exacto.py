"""exp01 — Contraejemplo exacto al orden de credibilidad completo (R9).

Modelo: efecto común R con previa en dos puntos {1, 2}, mitad y mitad.
  N | R ~ geométrica (binomial negativa con rho = 1) de media R:
      P(N = n | r) = (1/(1+r)) (r/(1+r))^n,  clase (a,b,0) con a = r/(1+r), b = 0.
  Y | R ~ exponencial de media R (Gamma con forma kappa = 1, escala R).
Historias (t = 1):
  h  : n_1 = 0                       (ningún siniestro)
  h' : n_1 = 1, y_{1,1} = y          (un siniestro de monto y)
h <=_H h' (se agrega un siniestro). Se elige y = 2 log(6/5) ~ 0.3646, de modo que
e^{-y/2} = 5/6 y e^{-y} = 25/36: todo queda en racionales.

Se muestra P(S_2 > 0 | h') < P(S_2 > 0 | h), lo que refuta [S_2|h] <=_st [S_2|h'],
y también E[S_2 | h'] < E[S_2 | h] (la prima neta baja).
Aritmética exacta con fractions.Fraction.
"""
from fractions import Fraction as F

r = [F(1), F(2)]
prior = [F(1, 2), F(1, 2)]
E = {F(1): F(25, 36), F(2): F(5, 6)}   # e^{-y/r} con y = 2 log(6/5)


def p(n, rr):  # geométrica de media rr
    return (1 / (1 + rr)) * (rr / (1 + rr)) ** n


def post(lik):
    w = [prior[i] * lik(r[i]) for i in range(2)]
    tot = sum(w)
    return [x / tot for x in w]


L_h = lambda rr: p(0, rr)
L_hp = lambda rr: p(1, rr) * (1 / rr) * E[rr]   # densidad exponencial (1/r) e^{-y/r}

ph, php = post(L_h), post(L_hp)
P0 = lambda w: sum(w[i] * p(0, r[i]) for i in range(2))          # P(N_2 = 0 | historia)
ES = lambda w: sum(w[i] * r[i] * r[i] for i in range(2))         # E[S|r] = E[N|r] E[Y|r] = r^2

print("posterior h  :", ph)
print("posterior h' :", php)
print("P(S_2>0|h)  =", 1 - P0(ph), float(1 - P0(ph)))
print("P(S_2>0|h') =", 1 - P0(php), float(1 - P0(php)))
print("E[S_2|h]    =", ES(ph), float(ES(ph)))
print("E[S_2|h']   =", ES(php), float(ES(php)))
assert 1 - P0(php) < 1 - P0(ph)
assert ES(php) < ES(ph)
print("CONTRAEJEMPLO CONFIRMADO (exacto)")

# Umbral: la violación en x = 0 ocurre exactamente cuando e^{-y/2} > 2/3, o sea y < 2 log(3/2).
