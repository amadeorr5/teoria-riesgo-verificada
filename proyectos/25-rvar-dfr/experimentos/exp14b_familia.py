"""exp14b: familia cerrada sugerida por el LP de exp14 para NWU (lambda = 1 por homogeneidad).

psi(y) = min(c + (y - a), V) para y >= a, con V = c + t;  g(y) = 0 si y < a;
g(y) = max_{1<=j<=y/a} j psi(y/j) = max_j min(j(c-a) + y, jV).
g es superaditiva: si y1 se parte en j1 trozos >= a y y2 en j2, y1+y2 queda partido en j1+j2 trozos,
así que g(y1)+g(y2) <= g(y1+y2). Es no decreciente y g(0) = 0. Por la §3.9 (NWU <=> g superaditiva),
X = g(Y) es NWU.
g es lineal a trozos; los quiebres están entre j a, j(a+t) y los cruces jV = i(c-a) + y.
Las integrales con e^{-y} se hacen en forma exacta por tramos (aritmética de 'num', float o mpmath).
Cola y > Y: g(y) <= (y/a) V (cada trozo vale <= V), y E[Y 1{Y>Y}] = (Y+1)e^{-Y}.
"""
import sys
import mpmath as mp
from scipy.optimize import minimize

def make(num):
    exp, log = (mp.exp, mp.log) if num is mp.mpf else (__import__('math').exp, __import__('math').log)
    def g(y, a, c, t):
        if y < a:
            return num(0)
        J = int(y / a + 1e-12)
        return max(min(j * (c - a) + y, j * (c + t)) for j in range(1, J + 1))
    def quiebres(a, c, t, Y):
        J = int(Y / a) + 1
        V = c + t
        P = {num(0), Y}
        for j in range(1, J + 1):
            P.add(j * a); P.add(j * (a + t))
            for i in range(1, J + 1):
                P.add(j * V - i * (c - a))
        return sorted(p for p in P if 0 <= p <= Y)
    def int_lin(u, v, gu, gv):
        # integral exacta de la recta por (u,gu),(v,gv) contra e^{-y}
        q = (gv - gu) / (v - u); p = gu - q * u
        F = lambda y: -exp(-y) * (p + q * (y + 1))
        return F(v) - F(u)
    def integra(a, c, t, lo, hi, P):
        pts = [lo] + [p for p in P if lo < p < hi] + [hi]
        s = num(0)
        for u, v in zip(pts[:-1], pts[1:]):
            if v - u <= 1e-13 * (1 + abs(v)):
                continue
            s += int_lin(u, v, glim(u, v, a, c, t, 0), glim(u, v, a, c, t, 1))
        return s
    def glim(u, v, a, c, t, lado):
        # valores límite dentro del tramo (g es lineal en (u,v)): extrapolación desde dos puntos interiores
        y1 = u + (v - u) / 3; y2 = u + 2 * (v - u) / 3
        g1, g2 = g(y1, a, c, t), g(y2, a, c, t)
        q = (g2 - g1) / (y2 - y1)
        return g1 + q * ((u if lado == 0 else v) - y1)
    def ratio(al, be, c, t, Ymult=40):
        al, be, c, t = num(al), num(be), num(c), num(t)
        a, b = -log(1 - al), -log(1 - be)
        Y = a * Ymult
        P = quiebres(a, c, t, Y)
        rv = integra(a, c, t, a, b, P) / (be - al)
        me = integra(a, c, t, a, Y, P)
        cola = (c + t) / a * (Y + 1) * exp(-Y)
        return rv / me, rv / (me + cola)
    return ratio

def sup_dfra(al, be, num=float):
    lg = mp.log if num is mp.mpf else __import__('math').log
    al, be = num(al), num(be)
    a, b = -lg(1 - al), -lg(1 - be)
    d = (1 - be) * (b - a) / (be - al)
    return (1 + a - d) / ((1 - al) * (1 + a))

if __name__ == "__main__":
    import math
    al, be = float(sys.argv[1]), float(sys.argv[2])
    a = -math.log(1 - al)
    rf = make(float)
    print(f"(alpha,beta)=({al},{be})  a={a:.6f}  b/a={-math.log(1-be)/a:.4f}  sup_DFRA={sup_dfra(al, be):.8f}")
    print(f"  control rayo DFRA (c=a, t=inf): {rf(al, be, a, 1e3 * a, max(12, 25 / a))[0]:.8f}")
    obj = lambda p: -rf(al, be, abs(p[0]), abs(p[1]), max(12, 25 / a))[0]
    mejor = None
    for c0 in (0.3 * a, a, 2 * a):
        for t0 in (0.2 * a, 0.6 * a, 1.0 * a, 2 * a):
            r = minimize(obj, [c0, t0], method="Nelder-Mead", options={"xatol": 1e-9, "fatol": 1e-12, "maxiter": 4000})
            if mejor is None or r.fun < mejor.fun:
                mejor = r
    c, t = abs(mejor.x[0]), abs(mejor.x[1])
    mp.mp.dps = 30
    rm = make(mp.mpf)
    r0, r1 = rm(al, be, mp.mpf(c), mp.mpf(t), max(40, 40 / a))
    print(f"  optimo de la familia: c={c:.8f} t={t:.8f}  (c/a={c/a:.6f}, t/a={t/a:.6f}, V={c+t:.6f})")
    print(f"  RVaR/media (mpmath 30 dig, con cola acotada) = {mp.nstr(r1, 15)}")
    print(f"  exceso sobre sup_DFRA = {mp.nstr(r1 - sup_dfra(al, be, mp.mpf), 8)}")
