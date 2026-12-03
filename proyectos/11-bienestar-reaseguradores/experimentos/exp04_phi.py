"""exp04: propiedades de phi(x; k) usadas en la prueba:
 (i) phi(x;k) - phi(x;k') para k < k' (signo), (ii) phi(x)/x decreciente, (iii) limites."""
import sympy as sp
d0, di, k, kp, x, y = sp.symbols('delta0 delta_i k kp x y', positive=True)
phi = lambda x, k: ((d0 + 2*di)*x**2 + (1 + k)*d0*di*x) / (2*x**2 + ((1 + 2*k)*d0 + 2*k*di)*x + k*(1 + k)*d0*di)
dk = sp.factor(sp.together(sp.diff(phi(x, k), k)))
print('d phi/dk =', dk)
h = sp.symbols('h', positive=True)  # k' = k + h
diff = sp.factor(sp.together(phi(x, k) - phi(x, k + h)))
n, d = sp.fraction(diff)
P = sp.Poly(sp.expand(n), d0, di, k, h, x)
print('phi(x,k) - phi(x,k+h): numerador con coeficientes', 'todos > 0' if all(c > 0 for c in P.coeffs()) else 'MIXTOS', '; factor:', sp.factor(n))
r = sp.factor(sp.together(sp.diff(phi(x, k)/x, x)))
print('d(phi/x)/dx =', r)
print('lim x->0 phi/x =', sp.limit(phi(x, k)/x, x, 0), ';  lim x->oo phi =', sp.limit(phi(x, k), x, sp.oo))
