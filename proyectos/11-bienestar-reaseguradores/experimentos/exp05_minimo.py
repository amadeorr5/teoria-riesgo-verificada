"""exp05: (i) phi creciente en x (coeficientes); (ii) tasa(t) - m = cuadrado * positivo:
phi es el minimizador global en t > 0 (verifica la mejor respuesta del paper)."""
import sympy as sp
d0, di, k, x, t, h = sp.symbols('delta0 delta_i k x t h', positive=True)
phi = lambda x, k: ((d0 + 2*di)*x**2 + (1 + k)*d0*di*x) / (2*x**2 + ((1 + 2*k)*d0 + 2*k*di)*x + k*(1 + k)*d0*di)
n, d = sp.fraction(sp.factor(sp.together(phi(x + h, k) - phi(x, k))))
P = sp.Poly(sp.expand(n), d0, di, k, h, x)
print('phi(x+h)-phi(x): numerador coef', 'todos > 0' if all(c > 0 for c in P.coeffs()) else 'MIXTOS')
D = d0*t + d0*x + 2*t*x
pi = d0*x/D; pj = d0*t/D
rate = -di*(t*pi**2 - k*x*pj**2) + sp.Rational(1, 2)*di**2*(pi - k*pj)**2
B = d0*(1 + k) + 2*x; C = d0*di*(1 + k) + 2*(d0 + di)*x
m = -d0**2*di*x**2/(2*B*C)
e = sp.factor(sp.together(rate - m))
print('tasa - m =', e)
