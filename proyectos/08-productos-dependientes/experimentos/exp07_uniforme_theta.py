"""exp07 — Verificación uniforme en θ (aritmética de intervalos, mpmath.iv) para marginales idénticas con densidad
f(x) = (1+θx)/2 en [-1,1]. Ver TEOREMA.md, Teorema 3.
Régimen A (θ en [-1, θ1]): para cada caja Θ de θ se certifica
  (a) un corchete [s_lo, s_hi] con E(Θ,s_lo) > 0 > E(Θ,s_hi) y β < 0 (raíz s*(θ) por Bolzano para cada θ en Θ);
  (b) φ'' = b + x b' > 0 y ψ_L' = 2xb + x²b' < 0 en x ∈ [x0, α_hi];
  (c) ψ_R' = a² + 2x a a' > 0 en x ∈ [β_lo, 0];
(g(1,1,1) > 0 ya no se verifica acá: sale de la monotonía de g sobre la diagonal, ver TEOREMA.md.)
Uso: python exp07_uniforme_theta.py [θ1]"""
import sys, mpmath as mp
from mpmath import iv
iv.dps = 25; mp.mp.dps = 25
TH1 = mp.mpf(sys.argv[1]) if len(sys.argv) > 1 else mp.mpf('-0.70')
def sqrt0(d):
    """raíz de un intervalo cuyo valor verdadero es >= 0 (el discriminante es (1+θ)^2 + 4θ(u-1)... >= 0 para u en [0,1])"""
    if d.a < 0:
        assert d.b >= 0, d
        d = iv.mpf([0, d.b])
    return iv.sqrt(d)
def Q(th, u): return (-1 + sqrt0(1 - th * (2 - th - 4 * u))) / th
def F(th, x): return (x + 1) / 2 + th * (x * x - 1) / 4
def f(th, x): return (1 + th * x) / 2
def b(th, x): return Q(th, 1 - F(th, x) / 2)
def db(th, x): return -f(th, x) / (2 * f(th, b(th, x)))
def a(th, x): return Q(th, 2 - 2 * F(th, x))
def da(th, x): return -2 * f(th, x) / f(th, a(th, x))
def Ip(th, v): return (v * iv.log(v) - v) / 2 - th * (v * v * iv.log(v) / 2 - v * v / 4) / 2
def E(th, s):
    al, be = Q(th, s), Q(th, 1 - s / 2)
    return 3 * (Ip(th, -al) - Ip(th, -be)) / (1 - 3 * s / 2) - (2 * iv.log(-al) + iv.log(-be))
# raíz puntual (float) para elegir corchetes
def Ef(th, s):
    th = float(th); s = float(s)
    import math
    Qf = lambda u: (-1 + math.sqrt(1 - th * (2 - th - 4 * u))) / th
    al, be = Qf(s), Qf(1 - s / 2)
    Ipf = lambda v: (v * math.log(v) - v) / 2 - th * (v * v * math.log(v) / 2 - v * v / 4) / 2
    return 3 * (Ipf(-al) - Ipf(-be)) / (1 - 1.5 * s) - (2 * math.log(-al) + math.log(-be))
def sstar(th):
    lo = 1 + float(th) / 2 + 1e-12; hi = 2 / 3 - 1e-12
    for _ in range(200):
        m = (lo + hi) / 2
        if Ef(th, m) > 0: lo = m
        else: hi = m
    return (lo + hi) / 2
def positivo(fn, th, x_lo, x_hi, prof=0):
    """certifica fn(th, X) > 0 en X = [x_lo, x_hi] (bisección adaptativa en x)"""
    v = fn(th, iv.mpf([x_lo, x_hi]))
    if v.a > 0: return 1
    if prof > 22: raise AssertionError((fn.__name__, th, x_lo, x_hi, v))
    m = (x_lo + x_hi) / 2
    return positivo(fn, th, x_lo, m, prof + 1) + positivo(fn, th, m, x_hi, prof + 1)
def phi2(th, x): return b(th, x) + x * db(th, x)
def mpsiL(th, x): return -(2 * x * b(th, x) + x * x * db(th, x))
def psiR(th, x): return a(th, x) ** 2 + 2 * x * a(th, x) * da(th, x)
def cota_g111(th, lim1, lim2, N=400):
    """suma inferior de ∫_{-1}^{lim1} x b + ∫_{lim2}^{1} a² (integrandos crecientes, lim1 ≤ techo, lim2 ≥ piso)"""
    # Se integra min(integrando, 0) en el primer tramo: así extender el tramo hasta un techo de lim1 sólo puede bajar la cota.
    tot = mp.mpf(0)
    for (A, B, g, recorte) in [(mp.mpf(-1), lim1, lambda x: x * b(th, x), True), (lim2, mp.mpf(1), lambda x: a(th, x) ** 2, False)]:
        A, B = iv.mpf(A), iv.mpf(B); h = (B - A) / N
        for i in range(N):
            v = mp.mpf((g(A + i * h) * h).a)
            tot += min(v, 0) if recorte else v
    return tot
# ---------- régimen A ----------
def corchete(th1, th2, prof=0):
    """corchetes de s* en subcajas finas de [th1, th2]; devuelve (min s_lo, max s_hi) o falla"""
    TH = iv.mpf([th1, th2]); s1, s2 = sstar(th1), sstar(th2)
    m = max(mp.mpf('5e-4') * (th2 - th1) / mp.mpf('1e-4'), mp.mpf('2e-5'))
    slo, shi = mp.mpf(min(s1, s2)) - m, mp.mpf(max(s1, s2)) + m
    ok = slo > 1 + th2 / 2 and E(TH, slo).a > 0 and E(TH, shi).b < 0
    if ok: return slo, shi
    if prof > 12: raise AssertionError(("corchete", th1, th2))
    mid = (th1 + th2) / 2
    a1, b1 = corchete(th1, mid, prof + 1); a2, b2 = corchete(mid, th2, prof + 1)
    return min(a1, a2), max(b1, b2)
cajas = 0; th = mp.mpf(-1); W = mp.mpf('0.002'); peor_g = None
while th < TH1:
    w = W
    while True:
        th2 = min(th + w, TH1); TH = iv.mpf([th, th2])
        try:
            slo, shi = mp.mpf(1), mp.mpf(0); t = th; n_f = 20
            for k in range(n_f):
                a_, b_ = corchete(th + (th2 - th) * k / n_f, th + (th2 - th) * (k + 1) / n_f)
                slo, shi = min(slo, a_), max(shi, b_)
            al_hi = Q(TH, shi).b; be_lo = Q(TH, 1 - shi / 2).a; x0_lo = Q(TH, 1 + TH / 2).a; x0_hi = Q(TH, 1 + TH / 2).b
            assert Q(TH, 1 - slo / 2).b < 0, "beta"
            positivo(phi2, TH, x0_lo, al_hi); positivo(mpsiL, TH, x0_lo, al_hi); positivo(psiR, TH, be_lo, mp.mpf(0))
            break
        except AssertionError as ex:
            w = w / 2
            if w < mp.mpf('1e-6'): raise SystemExit("A: se detiene en θ = %s — %s" % (th, str(ex)[:200]))
    cajas += 1; th = th2
    if cajas % 20 == 0: print("A: certificado hasta θ = %s (%d cajas)" % (mp.nstr(th, 8), cajas), flush=True)
print("RÉGIMEN A certificado en [-1, %s] (%d cajas)" % (mp.nstr(th, 10), cajas), flush=True)
# Régimen B: no hace falta nada numérico (g(1,1,1) > 0 sale de la monotonía sobre la diagonal; ver TEOREMA.md).
