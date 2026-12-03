"""Revisión independiente del Proyecto 30 (estables positivas y la clase super Cauchy).  Ver ../revision.md.

Código propio (no importa los experimentos del autor).  Un solo proceso.  mpmath (50 dígitos) y, para controles en
doble precisión, scipy.

Partes:
  A  dirección del orden y del criterio: casos que Müller prueba (Fréchet y |Cauchy| super Cauchy; |Cauchy| NO super
     Fréchet) y un caso que no es super Cauchy (normal).
  B  alpha = 24/25 y 97/100: G por (i) la serie de 1 - G con cota de cola rigurosa propia y (ii) la integral de Kanter
     (P(Z <= s) = (1/pi) int_0^pi exp(-A(u) s^{-alpha/(1-alpha)}) du), independiente; control con alpha = 1/2 (forma
     cerrada) y de la normalización E e^{-tZ} = e^{-t^alpha} (transformada de Laplace de la G calculada).
     Cuerda - K(s2) en los puntos del autor.
  C  S(1,1): G por (i) la integral de Nolan (Teorema 3.3) y (ii) inversión de Gil-Pelaez de la función
     característica de Müller (parametrización 1), independiente; cuerda en x = 3, 8, 20.  Además beta = 0.05
     contra beta = 1 (la conjetura restringida a beta > 0).
  D  Lévy: la desigualdad x - 3/x <= 4 pi phi cot(2 pi Phibar) en una grilla y los lemas usados.
  E  hipótesis (M) y cotas de la Proposición 3 con código propio (Kanter), varianza de log Z.
  F  umbral alpha* (control numérico de r monótona a ambos lados).
Uso: python revision.py [A B C D E F]
"""
import sys, time
import mpmath as mp

mp.mp.dps = 50
FALLAS = []
def check(cond, msg):
    print(("OK  " if cond else "MAL ") + msg, flush=True)
    if not cond: FALLAS.append(msg)

def Kc(G):  # F_C^{-1}(G) = tan(pi G - pi/2) = -cot(pi G)
    return -mp.cot(mp.pi * G)

def cuerda(K1, K2, K3, s1, s2, s3):
    """interpolación lineal en s2 menos K(s2): > 0 contradice concavidad."""
    return ((s3 - s2) * K1 + (s2 - s1) * K3) / (s3 - s1) - K2

# ------------------------------------------------------------------ A
def parte_A():
    # Fréchet G = e^{-1/x}: Müller prueba K = F_C^{-1}(G) cóncava.  |Cauchy| G = 2 arctan(x)/pi: super Cauchy, no super Fréchet.
    def segunda_max(Kf, xs):
        h = mp.mpf("1e-6"); return max((Kf(x + h) - 2 * Kf(x) + Kf(x - h)) / h ** 2 for x in xs)
    xs = [mp.mpf(k) / 20 for k in range(2, 400)]
    fre = segunda_max(lambda x: Kc(mp.e ** (-1 / x)), xs)
    hc = segunda_max(lambda x: Kc(2 * mp.atan(x) / mp.pi), xs)
    # |Cauchy| contra Fréchet: F_Fr^{-1}(G) = -1/log(G), G = 2 arctan(x)/pi; Müller: no cóncava para x grande
    hcF = segunda_max(lambda x: -1 / mp.log(2 * mp.atan(x) / mp.pi), [mp.mpf(x) for x in (5, 10, 20, 50)])
    check(fre <= 0 and hc <= 0, f"A: Fréchet y |Cauchy| tienen K = -cot(pi G) cóncava en (0.1, 20) (máx K'' = {mp.nstr(fre,3)}, {mp.nstr(hc,3)}): super Cauchy, como prueba Müller")
    check(hcF > 0, f"A: |Cauchy| respecto de Fréchet: F_Fr^-1(G) tiene K'' > 0 para x grande ({mp.nstr(hcF,3)}): no super Fréchet, como prueba Müller")
    # normal: no super Cauchy (cuerda positiva en algún trío)
    G = lambda x: mp.ncdf(x)
    d = cuerda(Kc(G(1)), Kc(G(2)), Kc(G(3)), 1, 2, 3)
    check(d > 0, f"A: normal estándar: cuerda - K en (1,2,3) = {mp.nstr(d,5)} > 0 (no super Cauchy, control negativo)")

# ------------------------------------------------------------------ B
def G_serie(al, s, cola_rig=True):
    """1 - G(s) = (1/pi) sum (-1)^{n+1} Gamma(n al)/n! sin(n pi al) s^{-n al}; suma hasta que la cota de cola
    propia (|término n| <= x^n / (pi n) para n al >= 1.4617, x = s^-al < 1) sea < 10^-45."""
    x = s ** (-al); tot = mp.mpf(0); n = 0
    while True:
        n += 1
        tot += (-1) ** (n + 1) * mp.gamma(n * al) / mp.factorial(n) * mp.sin(n * mp.pi * al) * x ** n
        if n * al >= 2 and x < 1:
            cola = x ** (n + 1) / (mp.pi * (n + 1) * (1 - x))
            if cola < mp.mpf(10) ** -45: break
        if n > 5000: raise RuntimeError("serie")
    return 1 - tot / mp.pi, cola, n

def A_kanter(al, u):
    return (mp.sin(al * u) / mp.sin(u)) ** (1 / (1 - al)) * mp.sin((1 - al) * u) / mp.sin(al * u)

def G_kanter(al, s):
    e = al / (1 - al)
    return mp.quad(lambda u: mp.exp(-A_kanter(al, u) * s ** (-e)), [0, mp.pi / 4, mp.pi / 2, 3 * mp.pi / 4, mp.pi]) / mp.pi

def parte_B():
    # control alpha = 1/2: E e^{-tZ} = e^{-sqrt t} <=> Z = 1/(4 Gamma(1/2)) ... cdf = erfc(1/(2 sqrt s))
    al = mp.mpf(1) / 2
    errs = [abs(G_kanter(al, s) - mp.erfc(1 / (2 * mp.sqrt(s)))) for s in (mp.mpf("0.3"), 1, 3, 10)]
    errs2 = [abs(G_serie(al, s)[0] - mp.erfc(1 / (2 * mp.sqrt(s)))) for s in (mp.mpf("1.5"), 3, 10)]
    check(max(errs) < 1e-30 and max(errs2) < 1e-30, f"B: alpha = 1/2: Kanter y serie = erfc(1/(2 sqrt s)) (err {mp.nstr(max(errs),3)}, {mp.nstr(max(errs2),3)})")
    for al, pts in ((mp.mpf(24) / 25, (mp.mpf(5) / 4, mp.mpf(7) / 5, mp.mpf(31) / 20)),
                    (mp.mpf(97) / 100, (mp.mpf(6) / 5, mp.mpf(3) / 2, mp.mpf(2)))):
        # normalización por momentos de Mellin: con E e^{-tZ} = e^{-t^al} vale E Z^u = Gamma(1-u/al)/Gamma(1-u).
        # Por Kanter Z = (A(U)/E)^{1/k}: E Z^u = Gamma(1-u/k) E[A(U)^{u/k}] (integral simple).
        k = al / (1 - al)
        for u in (mp.mpf(-1), mp.mpf(1) / 2):
            EA = mp.quad(lambda th: A_kanter(al, th) ** (u / k), [0, mp.pi / 2, mp.pi]) / mp.pi
            lhs = mp.gamma(1 - u / k) * EA; rhs = mp.gamma(1 - u / al) / mp.gamma(1 - u)
            check(abs(lhs / rhs - 1) < 1e-20, f"B: alpha = {mp.nstr(al,4)}: E Z^{mp.nstr(u,2)} por Kanter = {mp.nstr(lhs,15)} = Gamma(1-u/alpha)/Gamma(1-u) = {mp.nstr(rhs,15)} (normalización E e^-tZ = e^-t^alpha)")
        Gs, Gk = [], []
        for s in pts:
            g1, cola, n = G_serie(al, s); g2 = G_kanter(al, s)
            Gs.append(g1); Gk.append(g2)
            print(f"    alpha={mp.nstr(al,4)} s={mp.nstr(s,6)}: G_serie={mp.nstr(g1,25)} (n={n}, cola<{mp.nstr(cola,2)}), G_Kanter={mp.nstr(g2,25)}, dif={mp.nstr(abs(g1-g2),3)}", flush=True)
        d1 = cuerda(*[Kc(g) for g in Gs], *pts); d2 = cuerda(*[Kc(g) for g in Gk], *pts)
        check(max(abs(a - b) for a, b in zip(Gs, Gk)) < 1e-15 and d1 > 0 and d2 > 0,   # Kanter por cuadratura: >= 20 dígitos
              f"B: alpha = {mp.nstr(al,4)}: cuerda - K(s2) = {mp.nstr(d1,12)} (serie) / {mp.nstr(d2,12)} (Kanter) > 0: K no cóncava, Z no super Cauchy")
    # cota de la cola: Gamma(n al) <= Gamma(n) si n al >= 1.4617 (mínimo de Gamma en 1.46163...)
    xmin = mp.findroot(mp.digamma, 1.46)
    check(1.4616 < xmin < 1.4617, f"B: mínimo de Gamma en {mp.nstr(xmin,10)} (Gamma creciente desde ahí: la cota de cola del autor vale)")

# ------------------------------------------------------------------ C
def G_nolan_11(x):
    """Nolan (2020) Teorema 3.3, alpha = 1, beta = 1 (S1 = S0 con gamma = 1)."""
    # puntos extra cerca de pi/2, donde está la transición abrupta del integrando para x grande
    return G_nolan_1b(x, mp.mpf(1), [-mp.pi / 2, -1, 0, 1, mp.mpf("1.4"), mp.mpf("1.5"), mp.mpf("1.54"), mp.mpf("1.56"),
                                     mp.mpf("1.567"), mp.mpf("1.5705"), mp.pi / 2])

def G_gilpelaez(x, beta=1):
    """F(x) = 1/2 - (1/pi) int_0^inf Im(e^{-iux} phi(u))/u du, phi(u) = exp(-u (1 + 2 i beta/pi log u)) para u > 0
    (función característica de Müller / Nolan parametrización 1, alpha = 1)."""
    def f(u):
        if u == 0: return mp.mpf(0)
        ph = mp.exp(-u * (1 + 2j * beta / mp.pi * mp.log(u)))
        return mp.im(mp.exp(-1j * u * x) * ph) / u
    with mp.workdps(18):   # 18 dígitos alcanzan para comparar con encierros de ancho >= 5e-6
        return mp.mpf(1) / 2 - mp.quad(f, [0, mp.mpf(1) / 4, 1] + list(range(2, 41)) + [mp.inf]) / mp.pi

def parte_C():
    with mp.workdps(30):
        xs = (mp.mpf(3), mp.mpf(8), mp.mpf(20)); Gn, Gg = [], []
        for x in xs:
            a = G_nolan_11(x); b = G_gilpelaez(x); Gn.append(a); Gg.append(b)
            print(f"    S(1,1) x={x}: G_Nolan={mp.nstr(a,18)}  G_GilPelaez={mp.nstr(b,18)}  dif={mp.nstr(abs(a-b),3)}", flush=True)
        try:
            from scipy.stats import levy_stable
            sc = [levy_stable.cdf(float(x), 1.0, 1.0) for x in xs]
            print(f"    scipy levy_stable (S1): {sc}", flush=True)
        except Exception as ex:
            sc = None; print("    scipy no disponible:", ex)
        d1 = cuerda(*[Kc(g) for g in Gn], *xs); d2 = cuerda(*[Kc(g) for g in Gg], *xs)
        check(max(abs(a - b) for a, b in zip(Gn, Gg)) < 1e-10 and d1 > 0 and d2 > 0,
              f"C: S(1,1): cuerda - K(8) = {mp.nstr(d1,10)} (Nolan) / {mp.nstr(d2,10)} (Gil-Pelaez) > 0: S(1,1) no super Cauchy")
        # Riemann: V creciente => integrando decreciente: la suma izquierda y derecha encierran G
        th = [-mp.pi / 2 + mp.pi * k / 400 for k in range(1, 400)]
        def V(t):
            p = mp.pi / 2 + t; return (2 / mp.pi) * p / mp.cos(t) * mp.exp(p * mp.tan(t))
        check(all(V(th[i]) < V(th[i + 1]) for i in range(len(th) - 1)), "C: V(theta) creciente en una grilla de 399 puntos (y (log V)' > 0 se verifica a mano)")
        # beta = 0.05 contra beta = 1: S(1, 0.05) <=_skew S(1,1) exige F_b^{-1}(G_1(x)) cóncava
        b = mp.mpf("0.05")
        def Finv(p):
            return mp.findroot(lambda z: G_gilpelaez(z, b) - p, mp.tan(mp.pi * (p - mp.mpf(1) / 2)))
        Kb = [Finv(g) for g in Gg]
        d3 = cuerda(*Kb, *xs)
        check(d3 > 0, f"C: beta = 0.05 contra beta = 1: F_0.05^-1(G_1) en (3,8,20), cuerda - valor = {mp.nstr(d3,8)} > 0: S(1,0.05) no <=_skew S(1,1) [N]")

# ------------------------------------------------------------------ D
def parte_D():
    phi = lambda x: mp.npdf(x); Pb = lambda x: 1 - mp.ncdf(x)
    peor = mp.inf; xs = [mp.mpf(k) / 200 for k in range(1, 2000)]
    for x in xs:
        v = 4 * mp.pi * phi(x) * mp.cot(2 * mp.pi * Pb(x)) - (x - 3 / x)
        peor = min(peor, v)
    check(peor >= 0, f"D: Lévy: 4 pi phi cot(2 pi Phibar) - (x - 3/x) >= 0 en x en (0, 10] (mín {mp.nstr(peor,5)})")
    # Z = 1/N^2 y E e^{-tZ} = e^{-sqrt t}: la misma ley salvo escala (1/N^2 = 2 * Z_{1/2}... chequeo de cdf)
    s = mp.mpf("1.7"); a = 2 * Pb(1 / mp.sqrt(s)); b = mp.erfc(1 / (2 * mp.sqrt(s / 2)))
    check(abs(a - b) < 1e-40, "D: 1/N^2 =_d 2 Z_{1/2} (cdf iguales): la versión de la prueba es la Lévy salvo escala")
    yy = [mp.mpf(k) / 100 for k in range(1, 158)]
    check(all(mp.cot(y) >= 1 / y - y / 2 for y in yy), "D: cot y >= 1/y - y/2 en (0, pi/2] (grilla)")
    xq = mp.findroot(lambda x: Pb(x) - mp.mpf(1) / 4, 0.67)
    check(abs(xq - mp.mpf("0.6744897501960817")) < 1e-12, f"D: x_q = {mp.nstr(xq,10)}")

# ------------------------------------------------------------------ E
def dens_kanter(al, s):
    """densidad de Z (E e^{-tZ} = e^{-t^al}) derivando la integral de Kanter bajo el signo integral."""
    e = al / (1 - al)
    return mp.quad(lambda u: A_kanter(al, u) * e * s ** (-e - 1) * mp.exp(-A_kanter(al, u) * s ** (-e)),
                   [0, mp.pi / 2, mp.pi]) / mp.pi

def parte_E():
    with mp.workdps(20):
        for al in (mp.mpf("0.1"), mp.mpf("0.25"), mp.mpf("0.4"), mp.mpf("0.5")):
            # moda de Y = log Z: máximo de s g(s), es decir de y -> e^y g(e^y)
            h = lambda y: mp.e ** y * dens_kanter(al, mp.e ** y)
            ys = [mp.mpf(k) / 4 for k in range(-40, 81)]
            vals = [h(y) for y in ys]; k = max(range(len(ys)), key=lambda i: vals[i])
            ym = mp.findroot(lambda y: mp.diff(h, y), ys[k])
            Fm = G_kanter(al, mp.e ** ym); fmax = h(ym)
            sig = mp.sqrt(mp.pi ** 2 / 6 * (al ** -2 - 1))
            check(Fm <= mp.mpf(1) / 2 and fmax <= 1 / sig,
                  f"E: alpha = {mp.nstr(al,3)}: F~(y_m) = {mp.nstr(Fm,6)} <= 1/2 [(M)], f~max = {mp.nstr(fmax,4)} <= 1/sigma = {mp.nstr(1/sig,4)}")
        # varianza de log Z por la transformada de Mellin E Z^u = Gamma(1-u/al)/Gamma(1-u)
        al = mp.mpf("0.3")
        M = lambda u: mp.log(mp.gamma(1 - u / al) / mp.gamma(1 - u))
        v = mp.diff(M, 0, 2)
        check(abs(v - mp.pi ** 2 / 6 * (al ** -2 - 1)) < 1e-10, f"E: Var log Z = (pi^2/6)(alpha^-2 - 1) (alpha = 0.3: {mp.nstr(v,10)})")
        # w(p) = 1/p - 2 pi cot(pi p) creciente; w(0.5136) * sqrt(2)/pi <= 1
        w = lambda p: 1 / p - 2 * mp.pi * mp.cot(mp.pi * p)
        ps = [mp.mpf(k) / 1000 for k in range(1, 1000)]
        check(all(w(ps[i]) < w(ps[i + 1]) for i in range(len(ps) - 1)) and w(mp.mpf("0.5136")) * mp.sqrt(2) / mp.pi <= 1,
              f"E: w creciente; w(1/2) = {mp.nstr(w(mp.mpf(1)/2),5)}; w(0.5136) sqrt2/pi = {mp.nstr(w(mp.mpf('0.5136'))*mp.sqrt(2)/mp.pi,6)} <= 1")

# ------------------------------------------------------------------ F
def parte_F():
    """r = sin^2(pi G)/(pi g) no decreciente <=> K cóncava.  Barrido de cuerdas en s en [1.2, 1.7] (zona del mínimo)."""
    with mp.workdps(25):
        for al, esperado in ((mp.mpf("0.95"), False), (mp.mpf("0.956"), True)):
            ss = [mp.mpf("1.2") + mp.mpf(k) / 40 for k in range(0, 21)]
            Ks = [Kc(G_serie(al, s)[0]) for s in ss]
            peor = max(cuerda(Ks[i - 1], Ks[i], Ks[i + 1], ss[i - 1], ss[i], ss[i + 1]) for i in range(1, len(ss) - 1))
            check((peor > 0) == esperado, f"F: alpha = {al}: máx (cuerda - K) en tríos consecutivos de [1.2, 1.7] = {mp.nstr(peor,5)} "
                                          f"({'no cóncava' if peor > 0 else 'cóncava en la grilla'}) [N, umbral alpha* ~ 0.9553]")

# ------------------------------------------------------------------ G (PRUEBA_2): Lema 5 y Teorema 6
def parte_G():
    with mp.workdps(20):
        # Lema 5: k log Z = log A(U) + Gumbel; densidad de log Z <= k/e.  Control: máximo de f~ (Kanter) vs k/e.
        for al in (mp.mpf("0.2"), mp.mpf("0.35"), mp.mpf("0.5")):
            k = al / (1 - al)
            h = lambda y: mp.e ** y * dens_kanter(al, mp.e ** y)
            ys = [mp.mpf(j) / 4 for j in range(-60, 81)]
            fmax = max(h(y) for y in ys)
            check(fmax <= k / mp.e, f"G: alpha = {al}: máx f~ (grilla) = {mp.nstr(fmax,6)} <= k/e = {mp.nstr(k/mp.e,6)}")
        # Kanter: P(Z <= s) = E exp(-A(U) s^-k) <=> Z = (A(U)/E)^{1/k}; Gumbel -log E tiene densidad exp(-z-e^-z), máx 1/e
        gum = max(mp.e ** (-z - mp.e ** (-z)) for z in [mp.mpf(j) / 100 for j in range(-300, 300)])
        check(abs(gum - 1 / mp.e) < 1e-10, "G: la densidad de -log E tiene máximo 1/e (en z = 0)")
        # c = sup_{x in (0,1/2)} [x/(1-x) + 2 pi x cot(pi x)]
        q = lambda x: x / (1 - x) + 2 * mp.pi * x * mp.cot(mp.pi * x)
        xs = [mp.mpf(j) / 20000 for j in range(1, 10000)]
        jm = max(range(len(xs)), key=lambda i: q(xs[i]))
        xm = mp.findroot(lambda x: mp.diff(q, x), xs[jm]); c = q(xm)
        a = 2 * mp.pi ** 2 / 3 - 2
        check(c <= 2 + 1 / (4 * a) and abs(c - mp.mpf("2.04532")) < 1e-5,
              f"G: c = {mp.nstr(c,8)} (en x = {mp.nstr(xm,6)}); cota analítica 2 + 1/(4(2pi^2/3-2)) = {mp.nstr(2+1/(4*a),6)}; 1/c = {mp.nstr(1/c,6)}, 1/cota = {mp.nstr(1/(2+1/(4*a)),6)}")
        # z cot z <= 1 - z^2/3 en (0, pi/2]; x/(1-x) <= x + 2x^2 en (0, 1/2]
        ok = all(z * mp.cot(z) <= 1 - z ** 2 / 3 for z in [mp.mpf(j) / 100 for j in range(1, 158)]) and              all(x / (1 - x) <= x + 2 * x ** 2 for x in [mp.mpf(j) / 100 for j in range(1, 51)])
        check(ok, "G: z cot z <= 1 - z^2/3 y x/(1-x) <= x + 2x^2 (grillas)")
        # caso 4 con alpha = 1/c: alpha * S (S/(1-S) + ...) <= 1; con alpha = 1/2 se pasa (2.3 %)
        check(c / 2 > 1, f"G: con alpha = 1/2, alpha c = {mp.nstr(c/2,5)} > 1 (el Teorema 6 no cubre 1/2; lo cubre la Prop. 2)")

# ------------------------------------------------------------------ H (PRUEBA_2): S(1,1/5) y S(1,1/2)
def G_nolan_1b(x, b, pts=None):
    """Nolan Teorema 3.3, alpha = 1: G(x) = (1/pi) int exp(-e^{-pi x/(2b)} V(theta)) dtheta. Se trabaja con log V
    y se corta exp(-e^L) = 0 si L > 12 (e^{-e^12} < 1e-70000), para no calcular exponenciales gigantes."""
    lc = -mp.pi * x / (2 * b)
    def integrando(th):
        p = mp.pi / 2 + b * th
        if p <= 0 or mp.cos(th) <= 0: return mp.mpf(0) if th > 0 else mp.mpf(1)
        L = lc + mp.log(2 / mp.pi * p / mp.cos(th)) + p * mp.tan(th) / b
        return mp.mpf(0) if L > 12 else mp.exp(-mp.exp(L))
    return mp.quad(integrando, pts or mp.linspace(-mp.pi / 2, mp.pi / 2, 9)) / mp.pi

def parte_H():
    with mp.workdps(30):
        for b, xs, encl in ((mp.mpf(1) / 2, (-4, mp.mpf(-5) / 2, -1), ((0.036677, 0.036697), (0.059115, 0.059135), (0.165434, 0.165454))),
                            (mp.mpf(1) / 5, (-5, -3, -1), ((0.0489997, 0.0490047), (0.0805428, 0.0805478), (0.2154727, 0.2154777)))):
            xs = [mp.mpf(x) for x in xs]
            Gn = [G_nolan_1b(x, b) for x in xs]; Gg = [G_gilpelaez(x, b) for x in xs]
            for x, a1, a2, (lo, hi) in zip(xs, Gn, Gg, encl):
                print(f"    S(1,{mp.nstr(b,2)}) x={mp.nstr(x,3)}: Nolan {mp.nstr(a1,15)}  Gil-Pelaez {mp.nstr(a2,15)}  encierro del autor [{lo}, {hi}]", flush=True)
            dentro = all(lo <= a <= hi for a, (lo, hi) in zip(Gg, encl))
            d1 = cuerda(*[Kc(g) for g in Gn], *xs); d2 = cuerda(*[Kc(g) for g in Gg], *xs)
            check(dentro and max(abs(a - c) for a, c in zip(Gn, Gg)) < 1e-10 and d1 > 0 and d2 > 0,
                  f"H: S(1,{mp.nstr(b,2)}): G de Gil-Pelaez dentro de los encierros del autor; cuerda - K = {mp.nstr(d1,8)} / {mp.nstr(d2,8)} > 0")
        # V(theta; beta) creciente (AM-GM) en grilla para varios beta
        ok = True
        for b in (mp.mpf("0.05"), mp.mpf("0.2"), mp.mpf("0.5"), mp.mpf(1)):
            def V(th):
                p = mp.pi / 2 + b * th; return (2 / mp.pi) * p / mp.cos(th) * mp.exp(p * mp.tan(th) / b)
            th = [-mp.pi / 2 + mp.pi * j / 300 for j in range(1, 300)]
            ok &= all(V(th[i]) < V(th[i + 1]) for i in range(len(th) - 1))
        check(ok, "H: V(theta; beta) creciente en grillas para beta = 0.05, 0.2, 0.5, 1")

# ------------------------------------------------------------------ I (PRUEBA_3): Teorema 7
def parte_I():
    """(H1) en funciones características (simbólico en t > 0 y t < 0), (H2) por la transformada de Laplace de la cdf de
    Nolan, (H1) en cdf por convolución, y D(-y) = K(-y) + y/(1-b) decreciente como -(2b/(pi(1-b))) log y [N]."""
    import sympy as sp
    t, b = sp.symbols("t b", positive=True)
    L = sp.log
    for sg in (1, -1):
        u = sg * t   # |u| = t, sgn u = sg
        lhs = -(1 - b) * t - b * t * (1 + sp.I * sp.Rational(2) / sp.pi * sg * L(b * t))          # (1-b)C + bY
        rhs = -t * (1 + sp.I * b * sp.Rational(2) / sp.pi * sg * L(t)) + sp.I * u * (-(2 / sp.pi) * b * L(b))  # X - s
        check(sp.simplify(sp.expand_log(lhs - rhs, force=True)) == 0,
              f"I: (H1) exponentes iguales para sgn u = {sg}: (1-b)C + bY =d X - (2/pi) b log b, es decir X =d (1-b)C + bY + (2/pi) b log b")
    with mp.workdps(15):
        FY = lambda v: G_nolan_11(v)
        for g in (mp.mpf("0.5"), mp.mpf(2)):
            Lg = g * mp.quad(lambda v: mp.e ** (-g * v) * FY(v), [-8, -3, -1, 0, 2, 10, mp.inf])
            check(abs(Lg - mp.e ** (2 / mp.pi * g * mp.log(g))) < 1e-8,
                  f"I: (H2) E e^(-gY) = {mp.nstr(Lg,12)} vs exp((2/pi) g log g) = {mp.nstr(mp.e**(2/mp.pi*g*mp.log(g)),12)} (g = {g})")
        bb = mp.mpf("0.5"); s = 2 / mp.pi * bb * mp.log(bb)
        fC = lambda v: 1 / (mp.pi * (1 + v * v))
        def T(y):   # P(X <= -y) = E g(y' + bY), g(w) = F_C(-w/(1-b)); por partes con F_Y
            yp = y + s
            return bb / (1 - bb) * mp.quad(lambda v: FY(v) * fC(-(yp + bb * v) / (1 - bb)),
                                           [-8, -3, 0, yp / 4, yp, 4 * yp, mp.inf])
        x0 = mp.mpf(-2)
        tconv = T(-x0); tgp = G_gilpelaez(x0, bb)
        check(abs(tconv - tgp) < 1e-8, f"I: (H1) en cdf: F_X(-2) por convolución = {mp.nstr(tconv,12)}, Gil-Pelaez = {mp.nstr(tgp,12)} (beta = 1/2)")
        Ds = []
        for y in (mp.mpf(10), mp.mpf(100), mp.mpf(1000), mp.mpf(10000)):
            Ty = T(y); D = -mp.cot(mp.pi * Ty) + y / (1 - bb); Ds.append(D)
            print(f"    beta=1/2  y={mp.nstr(y,6)}: T={mp.nstr(Ty,12)}  (lead-T) y^2/log y={mp.nstr(((1-bb)/(mp.pi*y)-Ty)*y**2/mp.log(y),5)}  D(-y)={mp.nstr(D,8)}", flush=True)
        pend = [(Ds[i + 1] - Ds[i]) / mp.log(10) for i in range(len(Ds) - 1)]
        check(all(Ds[i + 1] < Ds[i] for i in range(len(Ds) - 1)),
              f"I: D(-y) decrece (y = 10..10^4); pendiente en log y = {[mp.nstr(p,4) for p in pend]} vs -(2b/(pi(1-b))) = {mp.nstr(-2*bb/(mp.pi*(1-bb)),4)} [N]")

# ------------------------------------------------------------------ J (PRUEBA_4): Teorema 8
def parte_J():
    """Intervalos propios (mpmath.iv): 1/(pi sqrt 2) > 1/(2 pi^2/3 - 2); psi(x) <= 2 en [0.2184, 1/2] por cajas (x/(1-x)
    creciente, 2 pi x cot(pi x) decreciente en (0, 1/2]); Lema 9 (varianza de una densidad acotada) con ejemplos; S(y_m)."""
    from mpmath import iv
    iv.dps = 40
    a = 2 * iv.pi ** 2 / 3 - 2
    lo = 1 / (iv.pi * iv.sqrt(2)); hi = 1 / a
    check(lo.a > hi.b, f"J: 1/(pi sqrt2) en {iv.nstr(lo,12)} > 1/(2pi^2/3-2) en {iv.nstr(hi,12)} (intervalos, 40 dígitos); margen {mp.nstr(mp.mpf(lo.a)-mp.mpf(hi.b),5)}")
    # psi <= 2 por cajas en [x0, 1/2], x0 = 0.2184 (< 1/a), cotas superiores válidas por monotonía de cada término
    x0 = iv.mpf("0.2184"); N = 20000; peor = mp.mpf(-10)
    for j in range(N):
        xa = x0 + (iv.mpf(1) / 2 - x0) * j / N; xb = x0 + (iv.mpf(1) / 2 - x0) * (j + 1) / N
        cota = xb / (1 - xb) + 2 * iv.pi * xa * iv.cot(iv.pi * xa)
        peor = max(peor, mp.mpf(cota.b))
    check(peor < 2, f"J: sup psi en [0.2184, 1/2] <= {mp.nstr(peor,8)} < 2 (cajas de intervalos, {N} cajas)")
    # monotonía de los dos términos en (0, 1/2]: d/dx [x cot(pi x)] = cot(pi x) - pi x / sin^2(pi x) < 0
    xs = [mp.mpf(j) / 1000 for j in range(1, 501)]
    check(all(mp.cot(mp.pi * x) - mp.pi * x / mp.sin(mp.pi * x) ** 2 < 0 for x in xs),
          "J: 2 pi x cot(pi x) decreciente en (0, 1/2] (derivada < 0: sin(2u)/2 < u)")
    # Lema 9: densidades acotadas por M: varianza >= 1/(12 M^2), igualdad en la uniforme de ancho 1/M
    ejemplos = {"uniforme(0,1)": (mp.mpf(1), mp.mpf(1) / 12), "exponencial(1)": (mp.mpf(1), mp.mpf(1)),
                "normal(0,1)": (1 / mp.sqrt(2 * mp.pi), mp.mpf(1)), "triangular(-1,1)": (mp.mpf(1), mp.mpf(1) / 6),
                "Gumbel": (1 / mp.e, mp.pi ** 2 / 6)}
    check(all(v >= 1 / (12 * M ** 2) for M, v in ejemplos.values()), "J: Lema 9 en ejemplos (uniforme con igualdad, exponencial, normal, triangular, Gumbel)")
    # S(y_m) >= 1/(pi sqrt(2(1-alpha^2))): numérico con Kanter para alpha = 0.3, 0.45, 0.5; y el límite del hazard
    with mp.workdps(20):
        for al in (mp.mpf("0.3"), mp.mpf("0.45"), mp.mpf("0.5")):
            h = lambda y: mp.e ** y * dens_kanter(al, mp.e ** y)
            ys = [mp.mpf(j) / 4 for j in range(-40, 81)]
            k = max(range(len(ys)), key=lambda i: h(ys[i]))
            ym = mp.findroot(lambda y: mp.diff(h, y), ys[k])
            Sm = 1 - G_kanter(al, mp.e ** ym); cota = 1 / (mp.pi * mp.sqrt(2 * (1 - al ** 2)))
            hz = [h(y) / (1 - G_kanter(al, mp.e ** y)) for y in (ym - 2, ym, ym + 2, ym + 6, ym + 12)]
            check(Sm >= cota and all(hz[i] <= hz[i + 1] <= al for i in range(len(hz) - 1)),
                  f"J: alpha = {al}: S~(y_m) = {mp.nstr(Sm,6)} >= {mp.nstr(cota,6)}; hazard creciente y <= alpha: {[mp.nstr(v,5) for v in hz]} [N]")

if __name__ == "__main__":
    partes = sys.argv[1:] or ["A", "B", "C", "D", "E", "F", "G", "H", "I", "J"]
    t0 = time.time()
    for p in partes:
        t1 = time.time(); globals()["parte_" + p](); print(f"    ({p}: {time.time()-t1:.0f}s)", flush=True)
    print(f"RESULTADO: {'TODO OK' if not FALLAS else 'FALLAS: ' + str(len(FALLAS))} ({time.time()-t0:.0f}s)")
