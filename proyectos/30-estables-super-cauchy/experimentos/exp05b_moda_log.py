# Proyecto 30: hipótesis (M) de la Prop. 3 en doble precisión (scipy): F~(y_m) = G(s1), s1 = argmax s g(s) (moda de log Z),
# y f~max = s1 g(s1) contra 1/sigma.  Integral de Zolotarev-Kanter.  [N]
import math
from scipy.integrate import quad
from scipy.optimize import minimize_scalar
def make(a):
    k = a/(1-a)
    lA = lambda u: (1/(1-a))*(math.log(math.sin(a*u))-math.log(math.sin(u))) + math.log(math.sin((1-a)*u)) - math.log(math.sin(a*u))
    def I(m, lt):
        def f(u):
            z = lt + lA(u)
            return 0.0 if z > 700 else math.exp(m*z - math.exp(z))
        return quad(f, 1e-12, math.pi-1e-12, limit=400, epsabs=1e-15, epsrel=1e-12)[0]/math.pi
    G = lambda y: I(0, -k*y)            # y = log s, t = s^{-k}
    ft = lambda y: k*I(1, -k*y)         # densidad de log Z: s g(s) = k t (1/pi) int A e^{-tA}
    return G, ft
print(' alpha   y_m = log s1   F~(y_m)   f~max    1/sigma')
for a in [0.05, 0.1, 0.15, 0.2, 0.25, 0.3, 0.35, 0.4, 0.45, 0.5]:
    G, ft = make(a)
    r = minimize_scalar(lambda y: -ft(y), bracket=(-3, 0, 3), tol=1e-10)
    ym = r.x; sig = math.sqrt(math.pi**2/6*(1/a**2-1))
    print(f' {a:5.2f}   {ym:12.6f}   {G(ym):8.6f}   {ft(ym):7.5f}   {1/sig:7.5f}', flush=True)
print('control alpha=1/2: F~(y_m) exacto = 2*Phibar(sqrt2) =', math.erfc(1.0))
