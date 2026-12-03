# Proyecto 28: robustez del contraejemplo con covarianzas definidas positivas (lam = 19/10).
# Sigma_delta = (1+delta) I, Sigma_i = lam^2 u_i u_i^T + delta I, p_i = 1/3. (1.5) con bloques completos:
# Gamma >= 0 (6x6), Gamma_ii = Sigma_i, (1/9) sum_ij Gamma_ij >= Sigma_delta.
# Dual (Farkas): Lambda = I, Y = diag(Y_1, Y_2, Y_3), Y_i = (y/lam^2) u_i u_i^T + 5 v_i v_i^T (v_i perpendicular a u_i),
# y = lam^2/6 + eta, eta = (2 - lam^2/2)/6. Si Y - (1/9)(J (x) I) >= 0 y sum_i tr(Y_i Sigma_i) < tr(Sigma_delta), (1.5) falla.
# Verificación exacta en Q(sqrt3) con sympy (menores principales) y cota en delta.
import sympy as sp
lam = sp.Rational(19, 10); s3 = sp.sqrt(3)
U = [sp.Matrix([1, 0]), sp.Matrix([sp.Rational(1, 2), s3/2]), sp.Matrix([-sp.Rational(1, 2), s3/2])]
V = [sp.Matrix([-u[1], u[0]]) for u in U]
eta = (2 - lam**2/2)/6; y = lam**2/6 + eta
Yb = [(y/lam**2)*u*u.T + 5*v*v.T for u, v in zip(U, V)]
Y = sp.zeros(6, 6)
for i in range(3): Y[2*i:2*i+2, 2*i:2*i+2] = Yb[i]
K = sp.zeros(6, 6)
for i in range(3):
    for j in range(3): K[2*i:2*i+2, 2*j:2*j+2] = sp.eye(2)/9
D = (Y - K).applyfunc(sp.nsimplify)
menores = [sp.nsimplify(sp.simplify(D[:k, :k].det())) for k in range(1, 7)]
print('menores principales líderes de Y - (1/9) J(x)I:', [sp.N(m, 8) for m in menores])
print('todos > 0 (exacto):', all(sp.simplify(m) > 0 for m in menores))
import numpy as np
print('autovalor mínimo ~', min(np.linalg.eigvalsh(np.array(D.evalf(30).tolist(), dtype=float))))
d = sp.symbols('delta', nonnegative=True)
lhs = sum((Yb[i]*(lam**2*U[i]*U[i].T + d*sp.eye(2))).trace() for i in range(3)); rhs = 2*(1 + d)
cota = sp.solve(sp.Eq(sp.simplify(lhs), rhs), d)
print('sum tr(Y_i Sigma_i) =', sp.simplify(lhs), '  tr(Sigma_delta) =', rhs, '  certificado estricto para delta <', cota, '~', [sp.N(c, 6) for c in cota])
