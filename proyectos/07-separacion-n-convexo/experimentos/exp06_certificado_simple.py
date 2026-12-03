"""exp06 — Certificado de Farkas con racionales chicos para el contraejemplo n = 4 (verificación independiente con sympy).

X = (3/50, 0, 11/20, 1/100, 19/50, 0) y Y = (0, 111/400, 0, 119/200, 1/20, 31/400) en {0,...,5}.
psi(z) = l0 + l1 z + l2 z^2 + l3 z^3 + m1 (z - 5/2)_+^2 + m2 (z - 3)_+^2.
Se redondea el certificado de exp05 (KT = 2) a denominador D, se fija l0 para que max_{[1,5]} psi = 0 (exacto, sympy),
y se verifica con sympy, de forma independiente de exp05:
 (a) X <=_{4-wcx} Y: E X = E Y, E X^2 = E Y^2, E Y^3 > E X^3, y d(t) >= 0 en [0,5] (raíces reales exactas por tramo);
 (b) psi <= 0 en [1,5] (máximo exacto por tramo: extremos y raíces de psi');
 (c) val = E psi(Y) + sum m_i [E(X - t_i)_+^2 - E(Y - t_i)_+^2] > 0.
"""
import sympy as sp, json, sys
R = sp.Rational
X = [R(3,50), 0, R(11,20), R(1,100), R(19,50), 0]
Y = [0, R(111,400), 0, R(119,200), R(1,20), R(31,400)]
z, t = sp.symbols('z t', real=True)
E = lambda P, f: sum(P[i] * f(i) for i in range(6))
pos = lambda e: sp.Max(e, 0)
# (a)
assert sum(X) == 1 and sum(Y) == 1
assert E(X, lambda i: i) == E(Y, lambda i: i) and E(X, lambda i: i**2) == E(Y, lambda i: i**2)
print("E X^3 =", E(X, lambda i: i**3), " E Y^3 =", E(Y, lambda i: i**3))
okd = True
for j in range(5):
    d = sum((Y[i] - X[i]) * (i - t)**3 for i in range(j + 1, 6))
    pts = [R(j), R(j + 1)] + [r for r in sp.real_roots(sp.Poly(sp.diff(d, t), t)) if j < r < j + 1] if sp.Poly(sp.diff(d, t), t).degree() > 0 else [R(j), R(j+1)]
    mn = min(sp.N(d.subs(t, p), 30) for p in pts)
    okd &= mn >= 0
    print("  tramo [%d,%d]: min d = %s" % (j, j + 1, sp.N(mn, 8)))
print("(a) X <=_{4-wcx} Y:", okd)
# certificado
D = int(sys.argv[1]) if len(sys.argv) > 1 else 1000
cert = {"l1": -1.8758301139765525, "l2": 1.0752590315311834, "l3": -0.19474093531803868, "m1": 0.6137832976928103, "m2": 0.3862167023071898}
c = {k: sp.nsimplify(v, rational=True, tolerance=1.0 / D) for k, v in cert.items()}
c = {k: R(round(float(v) * D), D) for k, v in cert.items()}
psi0 = c["l1"] * z + c["l2"] * z**2 + c["l3"] * z**3
pieces = [(R(1), R(5, 2), psi0), (R(5, 2), R(3), psi0 + c["m1"] * (z - R(5, 2))**2),
          (R(3), R(5), psi0 + c["m1"] * (z - R(5, 2))**2 + c["m2"] * (z - 3)**2)]
mx = None
for a, b, f in pieces:
    cand = [a, b] + [r for r in sp.real_roots(sp.Poly(sp.diff(f, z), z)) if a < r < b]
    for p in cand:
        v = f.subs(z, p)
        if mx is None or sp.N(v - mx, 50) > 0: mx = v
l0 = -sp.nsimplify(mx) if mx.is_Rational else None
# l0 racional: redondeo hacia abajo del -max con denominador D^2
l0 = R(sp.floor(-sp.N(mx, 60) * D**2), D**2)
psi_max = max(sp.N(f.subs(z, p) + l0, 40) for a, b, f in pieces for p in [a, b] + [r for r in sp.real_roots(sp.Poly(sp.diff(f, z), z)) if a < r < b])
print("(b) max psi en [1,5] =", psi_max, " <= 0:", psi_max <= 0)
val = l0 + E(Y, lambda i: c["l1"] * i + c["l2"] * i**2 + c["l3"] * i**3) \
    + c["m1"] * E(X, lambda i: max(i - R(5, 2), 0)**2) + c["m2"] * E(X, lambda i: max(i - 3, 0)**2)
print("(c) val =", val, "=", sp.N(val), " > 0:", val > 0)
print("certificado: l0 =", l0, ", l1..l3 =", c["l1"], c["l2"], c["l3"], ", mu(5/2) =", c["m1"], ", mu(3) =", c["m2"])
