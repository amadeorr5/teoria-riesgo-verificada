"""exp03: N = 4, arranque i = 1, simbolico. Coeficientes en z del numerador de
G(z)/G(1) - G'(z)/G'(1) (G = f.g.p. de T en {X_T = 4}), con q_k = r_k p_k."""
import sympy as sp
z = sp.symbols('z')
p1, p2, p3, r1, r2, r3 = sp.symbols('p1 p2 p3 r1 r2 r3', positive=True)
def G1(p, q):
    g1, g2, g3 = sp.symbols('g1 g2 g3')
    s = [None] + [1 - p[k] - q[k] for k in (1, 2, 3)]
    eqs = [g1 - z*(p[1]*g2 + s[1]*g1), g2 - z*(p[2]*g3 + q[2]*g1 + s[2]*g2), g3 - z*(p[3] + q[3]*g2 + s[3]*g3)]
    return sp.solve(eqs, [g1, g2, g3], dict=True)[0][g1]
p = [0, p1, p2, p3]; q = [0, r1*p1, r2*p2, r3*p3]
A, B = G1(p, q), G1(q, p)
num = sp.expand(sp.numer(sp.together(A*B.subs(z, 1) - B*A.subs(z, 1))))
co = sp.Poly(num, z).all_coeffs()[::-1]
for k, c in enumerate(co):
    if c != 0: print('z^%d:' % k, sp.factor(c))
print('--- con r3 = r1 (impuesto por el coeficiente de z^3):')
for k, c in enumerate(co):
    c2 = sp.factor(c.subs(r3, r1))
    if c2 != 0: print('z^%d:' % k, c2)
