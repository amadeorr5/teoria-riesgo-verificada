# Proyecto 30, pregunta (3): ¿qué S(1,beta) son super Cauchy? Nolan 2020, Teorema 3.3 (alpha = 1, beta > 0, parametrización 1):
#   G(x) = (1/pi) int_{-pi/2}^{pi/2} exp(-e^{-pi x/(2 beta)} V(th)) dth,  V = (2/pi) (pi/2 + beta th)/cos th * exp((1/beta)(pi/2 + beta th) tan th)
#   g(x) = (pi/(2 beta)) (1/pi) int c V e^{-cV} dth.  Mínimo de (log r)' * escala sobre una grilla de x.  [N, doble precisión]
import math, sys
from scipy.integrate import quad
def make(b):
    def logV(th): return math.log(2/math.pi) + math.log(math.pi/2+b*th) - math.log(math.cos(th)) + (math.pi/2+b*th)*math.tan(th)/b
    def I(m, lc):
        def f(th):
            z = lc + logV(th)
            return 0.0 if z > 700 else math.exp(m*z - math.exp(z))
        return quad(f, -math.pi/2+1e-14, math.pi/2-1e-14, limit=500, epsabs=1e-15, epsrel=1e-12)[0]/math.pi
    def Gg(x):
        lc = -math.pi*x/(2*b)
        return I(0, lc), math.pi/(2*b)*I(1, lc)
    return Gg
def scan(b, xs):
    Gg = make(b); rs = []
    for x in xs:
        G, g = Gg(x); rs.append(math.sin(math.pi*G)**2/(math.pi*g))
    worst = min((rs[i+1]-rs[i])/rs[i] for i in range(len(rs)-1))
    i = min(range(len(rs)-1), key=lambda i: (rs[i+1]-rs[i])/rs[i])
    return worst, xs[i], Gg(xs[i])[0]
if __name__ == '__main__':
    bs = [float(v) for v in sys.argv[1:]] or [0.05, 0.1, 0.2, 0.3, 0.4, 0.5, 0.7, 1.0]
    for b in bs:
        xs = [-3*b - 1 + 0.05*j for j in range(int((12+3*b+20*b)/0.05))]
        w, x, G = scan(b, xs)
        print(f'beta {b:5.3f}: min salto relativo de r en la grilla = {w:+.3e} en x = {x:.2f} (G = {G:.4f})', flush=True)
