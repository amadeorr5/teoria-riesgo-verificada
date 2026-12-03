# Proyecto 30, PRUEBA_3: control numérico de la expansión de la cola izquierda de S(1,beta) (parametrización 1):
#   T(y) = P(X <= -y) = (1-beta)/(pi y) - (2 beta (1-beta)/pi^2) log(y)/y^2 + O(1/y^2),
# y de D(-y) = K(-y) + y/(1-beta) ~ -(2 beta/(pi (1-beta))) log y -> -infinito.  [N, scipy levy_stable S1]
import numpy as np
from scipy.stats import levy_stable
levy_stable.parameterization = 'S1'
for b in (0.2, 0.5, 0.8):
    print(f'beta = {b}')
    for y in (10, 30, 100, 300, 1000):
        T = levy_stable.cdf(-y, 1.0, b)
        lead = (1-b)/(np.pi*y)
        coef = (lead - T)*y**2/np.log(y)
        D = -1/np.tan(np.pi*T) + y/(1-b)
        print(f'  y = {y:5d}: T = {T:.6e}, (lead - T) y^2/log y = {coef:.4f} (predicho {2*b*(1-b)/np.pi**2:.4f}), D(-y) = {D:.4f}, -(2b/(pi(1-b))) log y = {-2*b/(np.pi*(1-b))*np.log(y):.4f}')
