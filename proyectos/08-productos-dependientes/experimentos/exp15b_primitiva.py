"""exp15b — Forma cerrada del Teorema 6 sin depender de `integrate` (revisión 4).
1. Calcula una primitiva G(m) del integrando racional R(m) (parametrización racional de la elipse) y la guarda en
   exp15b_primitiva.txt; si el archivo ya existe, la lee (srepr) en vez de recalcularla.
2. Verifica simbólicamente G'(m) - R(m) = 0 (identidad racional en m, t y √7).
3. Verifica que G(m0) - G(1) + β⁴/4 es la forma cerrada de TEOREMA.md: los arcotangentes se reemplazan por símbolos,
   y se comparan con `cancel` la parte racional y los coeficientes. Los dos arcotangentes de G se combinan en
   arctan(√7(2t-1)/5) con atan x - atan y = atan((x-y)/(1+xy)), válido porque 1 + xy > 0
   (revisión 5, R4: antes decía tan(x+y); acá se comprueba la fórmula de tan y el signo de 1 + xy)."""
import os, sympy as sp
from sympy import *  # para sympify del srepr
t, m = sp.symbols('t m', positive=True)
a = (m**2*t - 2*m*t - 2*m - t + 4)/(t*(m**2 - m + 2))
b = 2*(-m**2 - 2*m*t + 2*m + t)/(t*(m**2 - m + 2))
f1 = lambda x: (1 + t*x)/2
p3 = 2*a - 1 + t*(1 - a**2)
R = sp.cancel(sp.together(a*b*p3*(f1(b)*sp.diff(b, m) + f1(-a)*sp.diff(a, m))))
if os.path.exists('exp15b_primitiva.txt'):
    G = eval(open('exp15b_primitiva.txt', encoding='utf-8').read().split('\n\n')[0])
    print("1. primitiva leída de exp15b_primitiva.txt")
else:
    G = sp.integrate(sp.apart(R, m), m)
    open('exp15b_primitiva.txt', 'w', encoding='utf-8', newline='\n').write(sp.srepr(G) + '\n\n' + str(G) + '\n')
    print("1. primitiva guardada en exp15b_primitiva.txt (srepr y texto)")
dif = sp.cancel(sp.together(sp.expand(sp.diff(G, m) - R)))
print("2. G'(m) - R(m) =", dif); assert dif == 0
m0 = (4 - 3*t)/(t + 2); s7 = sp.sqrt(7)
# G = Q(m) + C·atan((2m-1)/√7): se separa el único arcotangente
ats = list(G.atoms(sp.atan)); assert len(ats) == 1; AT = ats[0]
assert sp.simplify(AT.args[0] - (2*m - 1)/s7) == 0
C = sp.cancel(sp.expand(G).coeff(AT)); Q = sp.cancel(sp.expand(G) - C*AT)
assert sp.cancel(C - 4*s7*(t**2 - t + 1)*(7*t**2 - 7*t + 8)**2/(2401*t**4)) == 0
print("3. G = Q(m) + C(t)·atan((2m-1)/√7), C = 4√7(t²-t+1)(7t²-7t+8)²/(2401t⁴)")
# orientación: a va de 1 (m = m0) a β (m = 1), así que M3 = G(m0) - G(1) + β⁴/4
rac = ((1 - t)**4/(4*t**4) + (2*t - 1)*(287*t**4 - 574*t**3 + 4128*t**2 - 3841*t + 1937)/(5145*t**4))
dr = sp.cancel(Q.subs(m, m0) - Q.subs(m, 1) + ((1 - t)/t)**4/4 - rac)
print("   parte racional: Q(m0) - Q(1) + β⁴/4 - [forma cerrada] =", dr); assert dr == 0
# parte arcotangente: atan(x) - atan(y) con x = (2m0-1)/√7, y = 1/√7; 1 + xy > 0 y tan(x - y) = -√7(2t-1)/5
x_ = (2*m0 - 1)/s7; y_ = 1/s7
tg = sp.cancel(sp.radsimp((x_ - y_)/(1 + x_*y_)))
print("   tan(atan x - atan y) =", tg, "; 1 + xy =", sp.factor(sp.cancel(1 + x_*y_)))
assert sp.cancel(tg + s7*(2*t - 1)/5) == 0
print("   => C·(atan x - atan y) = -C·atan(√7(2t-1)/5) (1 + xy = (6+2m0)/7 > 0, así que la resta está en (-π/2, π/2))")
print("   FORMA CERRADA VERIFICADA (primitiva comprobada derivando; evaluación en los extremos exacta)")
