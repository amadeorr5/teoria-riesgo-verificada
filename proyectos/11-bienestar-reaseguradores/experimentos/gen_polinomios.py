"""Genera los numeradores (con coeficientes positivos) que usa lean/Bienestar.lean."""
import sympy as sp
a, d, k, x, h = sp.symbols('a d k x h', positive=True)   # a = delta0, d = delta_i
Num = lambda x, k: (a + 2*d)*x**2 + (1 + k)*a*d*x
Den = lambda x, k: 2*x**2 + ((1 + 2*k)*a + 2*k*d)*x + k*(1 + k)*a*d
B = lambda x, k: a*(1 + k) + 2*x
C = lambda x, k: a*d*(1 + k) + 2*(a + d)*x
def num(expr, den):
    n = sp.expand(sp.cancel(sp.together(expr)*den))
    P = sp.Poly(n, a, d, k, x, h)
    assert all(c > 0 for c in P.coeffs()), expr
    return n
out = {}
out['phi_x'] = num(Num(x+h, k)/Den(x+h, k) - Num(x, k)/Den(x, k), Den(x, k)*Den(x+h, k))
out['phi_k'] = num(Num(x, k)/Den(x, k) - Num(x, k+h)/Den(x, k+h), Den(x, k)*Den(x, k+h))
out['phi_div'] = num(Num(x, k)/(x*Den(x, k)) - Num(x+h, k)/((x+h)*Den(x+h, k)), Den(x, k)*Den(x+h, k))
m = lambda x, k: -a**2*d*x**2/(2*B(x, k)*C(x, k))
out['m_k'] = num(m(x, k+h) - m(x, k), 2*B(x, k)*C(x, k)*B(x, k+h)*C(x, k+h))
out['m_x'] = num(m(x, k) - m(x+h, k), 2*B(x, k)*C(x, k)*B(x+h, k)*C(x+h, k))
for key, v in out.items():
    print(key, ':', str(sp.factor(v)).replace('**', '^'))
