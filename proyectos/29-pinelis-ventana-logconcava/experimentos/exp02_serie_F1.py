# Desarrollo de P(0<X<delta) en la familia F_1 (densidad prop. a e^{c y} en (-1/2,1/2), estandarizada)
# cerca de la uniforme: f(0), f'(0) en funcion de c, y el minimo en c para delta chico.
import sympy as sp
c, y, d = sp.symbols('c y delta', real=True)
N = 8
g = sp.series(sp.exp(c*y), c, 0, N).removeO()
Z = sp.integrate(g, (y, -sp.Rational(1,2), sp.Rational(1,2)))
m = sp.series(sp.integrate(y*g, (y, -sp.Rational(1,2), sp.Rational(1,2)))/Z, c, 0, N).removeO()
v = sp.series(sp.integrate(y**2*g, (y, -sp.Rational(1,2), sp.Rational(1,2)))/Z - m**2, c, 0, N).removeO()
s = sp.series(sp.sqrt(v), c, 0, N).removeO()
# densidad de X=(Y-m)/s en x: s*e^{c(m+s x)}/Z ; P(0<X<delta)=int_0^delta
x = sp.symbols('x')
fx = s*sp.exp(c*(m + s*x))/Z
P = sp.integrate(sp.series(fx, c, 0, 5).removeO(), (x, 0, d))
P = sp.expand(sp.series(sp.expand(P), c, 0, 4).removeO())
print('P(c,delta) hasta c^3:'); print(sp.collect(sp.expand(P), c))
P2 = sp.expand(P).coeff(c, 2); P1 = sp.expand(P).coeff(c, 1); P0 = sp.expand(P).coeff(c, 0)
print('P0 =', sp.simplify(P0)); print('P1 =', sp.factor(P1)); print('P2 =', sp.factor(P2))
# minimo en c a orden dominante: c* = -P1/(2 P2), valor P0 - P1^2/(4 P2)
cstar = sp.series(-P1/(2*P2), d, 0, 3); val = sp.series(P0 - P1**2/(4*P2), d, 0, 5)
print('c* ~', cstar); print('I_1(delta) ~', val)
