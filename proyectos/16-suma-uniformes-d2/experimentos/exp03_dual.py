"""Exp03 (R5): certificado dual phi del LP: phi(s) = sum_j lam_j (s - x_j)^+ + afin.
Imprime los nudos de phi (masa de phi'') frente a los umbrales xi_l."""
import sys, numpy as np
from scipy.optimize import linprog
from exp01_escaleras import armar, xis
m = int(sys.argv[1]); fac = int(sys.argv[2]); eta = [int(a) / m for a in sys.argv[3].split(',')]
M = m * fac; A, b, Aeq, beq, bnd = armar(M); n = 2 * M
N = np.zeros(n)
for x in xis(eta): N[round(x * M):] += 1
r = linprog(-N / M, A_ub=A, b_ub=b, A_eq=Aeq, b_eq=beq, bounds=bnd, method='highs')
B = 2 * sum(1 - e for e in eta)
lam = -r.ineqlin.marginals
print("umbrales*m", [round(e * m) for e in eta], " xi*m", [round(x * m, 3) for x in xis(eta)])
print("valor", -r.fun, " B", B, " margen", B + r.fun)
print("nudos de phi (x*m, masa*m):", [(round(j * m / M, 3), round(l * m, 3)) for j, l in zip(range(1, n), lam) if l > 1e-9])
g = r.x; cambios = [round(i * m / M, 3) for i in range(1, n) if abs(g[i] - g[i - 1]) > 1e-6]
print("g en celdas (x*m donde cambia):", cambios)
print("valores de g:", sorted(set(np.round(g, 3))))
