# Proyecto 30: alpha = 1, beta = 1 (Nolan, parametrización 1). Fórmula integral (Nolan 2020, Teorema 3.3; Zolotarev):
#   G(x) = (1/pi) int_{-pi/2}^{pi/2} exp(-c V(th)) dth,  c = e^{-pi x/2},  V(th) = (2/pi) (pi/2 + th)/cos th * exp((pi/2 + th) tan th),
#   g(x) = (pi/2) c (1/pi) int V e^{-c V} dth.   Criterio de Müller (6): r = sin^2(pi G)/(pi g) no decreciente.  [N, doble precisión]
import numpy as np
from scipy.integrate import quad
import math
def logV(th):
    return math.log(2/math.pi) + math.log(math.pi/2+th) - math.log(math.cos(th)) + (math.pi/2+th)*math.tan(th)
def e0(th, lc):   # exp(-c V)
    z = lc + logV(th)
    return 0.0 if z > 700 else math.exp(-math.exp(z))
def e1(th, lc):   # c V exp(-c V)
    z = lc + logV(th)
    return 0.0 if z > 700 else math.exp(z - math.exp(z))
def Gg(x):
    lc = -math.pi*x/2; a, b = -math.pi/2+1e-15, math.pi/2-1e-15
    G = quad(e0, a, b, args=(lc,), limit=400, epsabs=1e-14, epsrel=1e-12)[0]/math.pi
    g = math.pi/2*quad(e1, a, b, args=(lc,), limit=400, epsabs=1e-14, epsrel=1e-12)[0]/math.pi
    return G, g
h = 1e-5
for x0 in (0.0, 1.0, 3.0):
    print(f'control x={x0}: g = {Gg(x0)[1]:.10f}, dG/dx num = {(Gg(x0+h)[0]-Gg(x0-h)[0])/(2*h):.10f}')
xs = np.linspace(-1.5, 12, 271); rs = []
for x in xs:
    G, g = Gg(x); rs.append(np.sin(np.pi*G)**2/(np.pi*g))
rs = np.array(rs); d = np.diff(rs)
bajas = np.where(d < -1e-9*rs[:-1])[0]
print('tramos donde r baja (x, G):', [(round(xs[i],3), round(Gg(xs[i])[0],4)) for i in bajas[:40]])
for i in range(0, len(xs), 15): print(f'x = {xs[i]:6.2f}  G = {Gg(xs[i])[0]:.6f}  r = {rs[i]:.8f}')
