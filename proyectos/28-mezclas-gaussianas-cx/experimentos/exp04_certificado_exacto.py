# Proyecto 28, Q1. Certificado de Farkas exacto (aritmética racional) de que (1.5) es infactible para el ejemplo racional:
# Sigma = diag(1, 1/3), p = (1/3,1/3,1/3), Sigma_i = lam^2 v_i v_i^T, v = (1,0), (1/2,1/2), (-1/2,1/2), lam = 19/10.
# (1.5) <=> existe R de correlación 3x3 con W R W^T >= Sigma (W = [p_i v_i]); Gamma tiene bloques de rango uno.
# Certificado: Lambda = diag(1,3) >= 0, y = (lam^2/6)(1,1,1) con diag(y) - W^T Lambda W >= 0 y sum(y) < tr(Lambda Sigma).
# Entonces para toda R de correlación: tr(Lambda (W R W^T - Sigma)) <= sum(y) - tr(Lambda Sigma) < 0, y W R W^T - Sigma no es PSD.
from fractions import Fraction as Fr
import sympy as sp
lam = Fr(19, 10); p = [Fr(1, 3)]*3
v = [(Fr(1), Fr(0)), (Fr(1, 2), Fr(1, 2)), (Fr(-1, 2), Fr(1, 2))]
W = [[p[i]*lam*v[i][d] for i in range(3)] for d in range(2)]   # 2x3
Lam = [[Fr(1), Fr(0)], [Fr(0), Fr(3)]]; Sig = [[Fr(1), Fr(0)], [Fr(0), Fr(1, 3)]]
M = [[sum(W[a][i]*Lam[a][b]*W[b][j] for a in range(2) for b in range(2)) for j in range(3)] for i in range(3)]
y = [lam**2/6]*3
D = sp.Matrix(3, 3, lambda i, j: sp.Rational((y[i] if i == j else 0) - M[i][j]))
print('diag(y) - W^T Lam W =', D.tolist())
print('autovalores:', D.eigenvals(), ' menores principales:', [D[:k, :k].det() for k in (1, 2, 3)])
print('PSD (sympy):', D.is_positive_semidefinite)
print('sum y =', sum(y), ' tr(Lam Sigma) =', sum(Lam[a][b]*Sig[b][a] for a in range(2) for b in range(2)), ' brecha =', sum(Lam[a][b]*Sig[b][a] for a in range(2) for b in range(2)) - sum(y))
# Condición del lado positivo: lam >= pi/sqrt(3)  <=>  (lam*sqrt(3))^2 >= pi^2: 3*lam^2 = 10.83 >= pi^2 < 9.87
print('3 lam^2 =', 3*lam**2, '>= 9.87 > pi^2:', 3*lam**2 >= Fr(987, 100), ' (pi^2 < 9.8697)')
