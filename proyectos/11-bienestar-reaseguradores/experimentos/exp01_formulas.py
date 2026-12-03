"""exp01: verificacion simbolica de las formulas de Liang-Xia-Zou (arXiv:2405.06235).
Notacion: k = lambda_j es el parametro de competencia que aparece en el problema del reasegurador i
(asi lo escribe el paper en (3.4)-(3.8)). Se verifica:
 (a) la mejor respuesta phi_i(x) de (3.5) es el punto critico de la tasa de f_i;
 (b) la tasa de f_i en el equilibrio, comparada con la formula (4.1) del paper."""
import sympy as sp
d0, di, k, x, ti, s = sp.symbols('delta0 delta_i k x theta_i sigma', positive=True)
D = d0*ti + d0*x + 2*ti*x
pi = d0*x/D; pj = d0*ti/D          # p_i usa theta_j = x en el numerador
drift = s**2*(ti*pi**2 - k*x*pj**2)
vol = s*(pi - k*pj)
rate = -di*drift + sp.Rational(1, 2)*di**2*vol**2   # f_i' = -(esto); f_i(t) = rate*(T-t)
dr = sp.together(sp.diff(rate, ti))
num = sp.factor(sp.numer(dr))
print('numerador de d(tasa)/d(theta_i):', num)
phi = ((d0 + 2*di)*x**2 + (1 + k)*d0*di*x) / (2*x**2 + ((1 + 2*k)*d0 + 2*k*di)*x + k*(1 + k)*d0*di)
print('phi_i anula la derivada?', sp.simplify(num.subs(ti, phi)) == 0)
# (b) tasa en el equilibrio
mine = s**2*di*d0**2*(x - k*ti)/D**2 * (-ti*x + sp.Rational(1, 2)*di*(x - k*ti))
paper = s**2*d0*di*(x - k*ti)/D**2 * (-d0*ti*x + sp.Rational(1, 2)*di*(x - k*ti))
print('tasa == formula derivada aca?', sp.simplify(rate - mine) == 0)
print('tasa == formula (4.1) del paper?', sp.simplify(rate - paper) == 0)
print('diferencia tasa - (4.1):', sp.factor(sp.simplify(rate - paper)))
