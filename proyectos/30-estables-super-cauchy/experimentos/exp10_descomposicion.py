# Proyecto 30, PRUEBA_3: controles numéricos [N] de los dos datos que usa la prueba.
# (1) X ~ S(1,beta) (param. 1) cumple X =d (1-beta) C + beta Y + (2/pi) beta log beta, C Cauchy estándar, Y ~ S(1,1), independientes.
# (2) E exp(-g Y) = exp((2/pi) g log g) para Y ~ S(1,1).
import numpy as np
from scipy.stats import levy_stable
from scipy.integrate import quad
levy_stable.parameterization = 'S1'
fY = lambda u: levy_stable.pdf(u, 1.0, 1.0)
for b in (0.2, 0.5, 0.8):
    s = 2/np.pi*b*np.log(b)
    for x in (-5.0, -1.0, 2.0):
        FC = lambda v: 0.5 + np.arctan(v)/np.pi
        integ = lambda u: FC((x - s - b*u)/(1-b))*fY(u)
        conv = quad(integ, -15, 0, limit=200)[0] + quad(integ, 0, 50, limit=200)[0] + quad(integ, 50, np.inf, limit=200)[0]
        print(f'(1) beta={b}, x={x}: convolucion {conv:.6f}, scipy F_X {levy_stable.cdf(x, 1.0, b):.6f}')
for g in (0.5, 1.0, 2.0):
    lap = quad(lambda u: np.exp(-g*u)*fY(u), -15, 0, limit=200)[0] + quad(lambda u: np.exp(-g*u)*fY(u), 0, np.inf, limit=200)[0]
    print(f'(2) g={g}: E e^(-gY) = {lap:.6f}, formula {np.exp(2/np.pi*g*np.log(g)):.6f}')
