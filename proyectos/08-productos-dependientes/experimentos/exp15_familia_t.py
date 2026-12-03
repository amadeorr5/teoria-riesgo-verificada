"""exp15 — Familia θ = (t, -t, 0), t ∈ (1/2, 1] (Teorema 6). Controles de la prueba analítica:
(1) sympy: la ecuación del camino p1|n3| = |n1|p3, escrita en a = |n1|, b = p1, factoriza como (a+b)/2 · H(a,b),
    con H la elipse t(2a²-ab+b²) - 4a + 2b + 2 - 2t; H(a,a) = 2(a-1)(ta+t-1); D(a,b) (masa de la pata A) explícito.
(2) mpmath: M3(t) = ∫_β^1 a φ(a) p3(a) [f1(φ)φ' + f1(-a)] da + β⁴/4 en varios t.
(3) LP multimarginal (exp02) con n = 30, 45 y extrapolación C/n², contra el valor de la estructura.
(4) mínimo del dual g en una grilla 41³ para t = 0,75 (control; la prueba es analítica)."""
import sympy as sp, mpmath as mp, numpy as np
a, b, t = sp.symbols('a b t', real=True)
f1 = lambda x: (1 + t * x) / 2
F1 = lambda x: (x + 1) / 2 + t * (x**2 - 1) / 4
B = F1(-a); A = 1 - F1(b) - F1(-a)
p3 = sp.expand(1 - 4 * B); n3abs = sp.expand(1 - 2 * A)
G = sp.expand(b * n3abs - a * p3)
H = t * (2 * a**2 - a * b + b**2) - 4 * a + 2 * b + 2 - 2 * t
assert sp.expand(G - (a + b) * H / 2) == 0
assert sp.factor(H.subs(b, a)) in (sp.factor(2 * (a - 1) * (t * a + t - 1)),) or sp.expand(H.subs(b, a) - 2 * (a - 1) * (t * a + t - 1)) == 0
print("(1) camino: G = (a+b)/2 · H, H = t(2a²-ab+b²) - 4a + 2b + 2 - 2t;  H(a,a) = 2(a-1)(ta+t-1)")
Ha, Hb = sp.diff(H, a), sp.diff(H, b)
print("    H_a =", sp.expand(Ha), "  H_b =", sp.expand(Hb))
D = sp.expand((1 + t * b) * (-Ha) - (1 - t * a) * Hb)
print("    D = f1(b)(-H_a) - f1(-a)H_b, por 2:", D, " = 2 - ta + 3tb - 2t²ab + t²(b²-a²)")
assert sp.expand(D - (2 - t * a + 3 * t * b - 2 * t**2 * a * b + t**2 * (b**2 - a**2))) == 0
assert sp.expand(p3 - (2 * a - 1 + t * (1 - a**2))) == 0
print("    phi'(1) = (4-3t)/(t+2) < 1  <=>  t > 1/2:", sp.simplify((-Ha / Hb).subs({a: 1, b: 1})))
mp.mp.dps = 30
def M3(tv):
    tv = mp.mpf(tv); beta = (1 - tv) / tv
    def phi(x):
        B1 = 2 - tv * x; C = 2 * tv * x**2 - 4 * x + 2 - 2 * tv
        return (-B1 + mp.sqrt(B1**2 - 4 * tv * C)) / (2 * tv)
    def dphi(x):
        y = phi(x); return (4 - 4 * tv * x + tv * y) / (2 + 2 * tv * y - tv * x)
    g1 = lambda x: (1 + tv * x) / 2
    q3 = lambda x: 2 * x - 1 + tv * (1 - x * x)
    I = mp.quad(lambda x: x * phi(x) * q3(x) * (g1(phi(x)) * dphi(x) + g1(-x)), [beta, (1 + beta) / 2, 1])
    return I + beta**4 / 4, phi
print("(2) M3(t) con la estructura:")
for tv in ['0.5', '0.55', '0.6', '0.75', '0.9', '0.99', '1']:
    print("    t = %-5s M3 = %s" % (tv, mp.nstr(M3(tv)[0], 15)))
# (3) LP
import exp02_lp_continuo as e
print("(3) LP multimarginal (n = 30, 45, extrapolado):", flush=True)
for tv in (0.6, 0.75, 0.9):
    v = [e.resolver((tv, -tv, 0.0), n, +1)[0] for n in (30, 45)]
    ext = v[1] + (v[1] - v[0]) * (1 / 45**2) / (1 / 30**2 - 1 / 45**2)
    print("    t = %.2f  LP %.6f %.6f  extrap %.6f   estructura %.6f" % (tv, v[0], v[1], ext, float(M3(tv)[0])), flush=True)
# (4) dual en grilla, t = 0,75
tv = 0.75; beta = (1 - tv) / tv; _, phi = M3(tv)
aa = np.linspace(beta, 1, 4001); bb = np.array([float(phi(x)) for x in aa]); pp3 = 2 * aa - 1 + tv * (1 - aa**2)
PP = aa * bb * pp3
# phi1' en x: negativo x = -a -> -b p3 ; positivo x = b -> a p3 ; bloque x|x|
xs_n, ds_n = -aa[::-1], (-(bb * pp3))[::-1]
xs_p, ds_p = bb, aa * pp3
xb = np.linspace(-beta, beta, 401)
X1 = np.concatenate([xs_n, xb[1:-1], xs_p]); D1 = np.concatenate([ds_n, xb[1:-1] * np.abs(xb[1:-1]), ds_p])
o = np.argsort(X1); X1, D1 = X1[o], D1[o]
Phi1 = np.concatenate([[0], np.cumsum((D1[1:] + D1[:-1]) / 2 * np.diff(X1))])
p1f = lambda x: np.interp(x, X1, Phi1)
p2f = lambda x: np.interp(-x, X1, Phi1)            # φ2(x) = φ1(-x)
# coordenada 3: negativo x = -(1-2A) con nivel P -> P/x ; positivo x = p3 -> P/p3 = a b
A_ = 1 - ((bb + 1) / 2 + tv * (bb**2 - 1) / 4) - ((-aa + 1) / 2 + tv * (aa**2 - 1) / 4)
n3 = -(1 - 2 * A_)
X3 = np.concatenate([n3, xb[1:-1], pp3]); D3 = np.concatenate([PP / n3, xb[1:-1] * np.abs(xb[1:-1]), aa * bb])
o = np.argsort(X3); X3, D3 = X3[o], D3[o]
Phi3 = np.concatenate([[0], np.cumsum((D3[1:] + D3[:-1]) / 2 * np.diff(X3))])
p3f = lambda x: np.interp(x, X3, Phi3)
c = -(p1f(1.0) + p2f(-1.0) + p3f(-1.0) - 1.0)      # g = 0 en el comienzo (1,-1,-1) de la pata (+,-,-)
gr = np.linspace(-1, 1, 41)
X, Y, Z = np.meshgrid(gr, gr, gr, indexing='ij')
g = p1f(X) + p2f(Y) + p3f(Z) + c - X * Y * Z
print("(4) t = 0,75: min g en la grilla 41³ = %.2e ; g(1,1,1) = %.4f ; g(-1,-1,1) = %.2e ; g(-1,1,-1) = %.4f" %
      (g.min(), p1f(1) + p2f(1) + p3f(1) + c - 1, p1f(-1) + p2f(-1) + p3f(1) + c - 1, p1f(-1) + p2f(1) + p3f(-1) + c - 1))
# (5) forma cerrada: la elipse se parametriza racionalmente con la pendiente m de la cuerda desde (1,1);
#     el integrando es racional en m con denominador t^4 (m^2-m+2)^7, así que M3(t) es elemental.
def M3_cerrada(tv):
    tv = mp.mpf(tv); s7 = mp.sqrt(7)
    return ((1 - tv)**4 / (4 * tv**4) + (2 * tv - 1) * (287 * tv**4 - 574 * tv**3 + 4128 * tv**2 - 3841 * tv + 1937) / (5145 * tv**4)
            - 4 * s7 * (tv**2 - tv + 1) * (7 * tv**2 - 7 * tv + 8)**2 * mp.atan(s7 * (2 * tv - 1) / 5) / (2401 * tv**4))
tt, mm = sp.symbols('tt mm', positive=True)
am = (mm**2*tt - 2*mm*tt - 2*mm - tt + 4)/(tt*(mm**2 - mm + 2)); bm = 2*(-mm**2 - 2*mm*tt + 2*mm + tt)/(tt*(mm**2 - mm + 2))
assert sp.simplify(H.subs({a: am, b: bm, t: tt})) == 0
print("(5) parametrización racional verificada; forma cerrada contra la cuadratura:")
for tv in ['0.5', '0.55', '0.6', '0.75', '0.9', '0.99', '1']:
    d = M3_cerrada(tv) - M3(tv)[0]
    print("    t = %-5s cerrada %s  diferencia %.1e" % (tv, mp.nstr(M3_cerrada(tv), 16), float(d))); assert abs(d) < 1e-20
