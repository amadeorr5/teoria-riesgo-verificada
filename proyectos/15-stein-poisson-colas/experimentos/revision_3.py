"""Revisión 3 del proyecto 15: PRUEBA §9 (Prop. 12, Teorema 13, término A) y §10 (lean/Borde.lean).

Código propio; no importa exp13/exp14.
  P  Prop. 12: para k = 2..200, G(.,k) en (k-1,k): cambios de signo en grilla de 400 puntos + raíz a 40 dígitos;
     c_k; y verificación PROPIA con intervalos para k en {2,3,5,10,20,40,100,200}:
     Fm > 0 en [k-1, l*-d], Fm < 0 en [l*+d, k], Fm' < 0 en [l*-d, l*+d] (d = 1e-6), con s y r encerrados
     (s suma finita; r suma parcial + cota de la cola) y aritmética de intervalos directa.
  T  Teorema 13: c_inf, el cero de f, G/lam - f(t) = O(lam^{-1/2}) para lam hasta 1e6 (gammainc, 40 dígitos).
  A  A = -t_inf pi/((pi-2) sqrt(2 pi)) = pi(3pi-8)/(6 sqrt(2pi)(pi-2)^2); sqrt(k)(c_inf - c_k) -> A.
  W  theta_n de Ramanujan: 1/3 < theta_n < 1/2 y theta_n = 1/3 + 4/(135(n + k_n)) con 2/21 < k_n < 8/45 (n <= 2000) [N].
Uso: python revision_3.py
"""
import time

import mpmath as mp
import sympy as sp
from mpmath import iv, mpf

OK = True


def check(c, msg):
    global OK
    print(("OK   " if c else "FALLA ") + msg, flush=True)
    OK = OK and bool(c)


mp.mp.dps = 40


def Gval(lam, x):
    lam = mpf(lam)
    a = mp.gammainc(x + 1, lam, mp.inf, regularized=True)       # P(Y <= x)
    b = mp.gammainc(x + 1, 0, lam, regularized=True)            # P(Y >= x+1)
    m = mp.exp(-lam + x * mp.log(lam) - mp.loggamma(x + 1))
    c = x * (x + 1) - lam**2
    return c * a * b - lam * m * (x * a - lam * b), m


def ck(k):
    x = k - 1
    f = lambda l: Gval(l, x)[0]
    # bisección robusta + refinamiento
    lo, hi = mpf(x) + mpf("1e-9"), mpf(k) - mpf("1e-9")
    assert f(lo) > 0 and f(hi) < 0
    r = mp.findroot(f, (lo, hi), solver="anderson")
    return k - r, r


# ------------------------------------------------------------------ P
print("== P: Prop. 12 ==")
t0 = time.time()
mal = []; cks = {}
for k in range(2, 201):
    x = k - 1
    N = 400
    vals = [Gval(x + mpf(i) / N, x)[0] for i in range(1, N)]
    cambios = sum(1 for i in range(len(vals) - 1) if (vals[i] > 0) != (vals[i + 1] > 0))
    if cambios != 1 or not vals[0] > 0 or not vals[-1] < 0:
        mal.append(k)
    cks[k] = ck(k)[0]
check(not mal, f"k = 2..200: G > 0 cerca de k-1, G < 0 cerca de k y exactamente un cambio de signo en 400 puntos ({time.time()-t0:.0f} s)")
ref = {2: "0.60245", 3: "0.64233", 5: "0.67991", 10: "0.71524", 20: "0.73883", 40: "0.75489", 100: "0.76878", 200: "0.77566"}
for k, v in ref.items():
    check(mp.nstr(cks[k], 5) == v, f"c_{k} = {mp.nstr(cks[k], 12)} (PRUEBA: {v}…; coincide redondeando a 5 cifras"
          + ("" if mp.nstr(cks[k], 12)[:7] == v else ", NO truncando") + ")")
crec = all(cks[k] < cks[k + 1] for k in range(2, 200))
check(crec and cks[200] < (3 * mp.pi - 4) / (6 * mp.pi - 12), "c_k crece en k = 2..200 y c_200 < c_inf [N]")
check(1 + (mpf(1) / 2 - 1) < 2 and 2 - cks[2] < mpf("1.5") < 2, f"k = 2: falla en lambda in ({mp.nstr(2 - cks[2], 8)}, 2), y 3/2 cae adentro")

# intervalos propios
iv.dps = 40


def enc(u, v, x):
    """Encierros de s, r en lambda in [u, v] (u, v > 0): s decrece y r crece en lambda."""
    def s_at(p):
        L = iv.mpf(p); s = iv.mpf(1); t = iv.mpf(1)
        for j in range(1, x + 1):
            t = t * (x - j + 1) / L; s = s + t
        return s
    def r_at(p):
        L = iv.mpf(p); r = iv.mpf(0); t = iv.mpf(1); J = 3 * x + 80
        for j in range(1, J + 1):
            t = t * L / (x + j); r = r + t
        q = L / (x + J + 1)
        tail = t * q / (1 - q)
        return iv.mpf([r.a, (r + tail).b])
    su, sv = s_at(u), s_at(v); ru, rv = r_at(u), r_at(v)
    return iv.mpf([sv.a, su.b]), iv.mpf([ru.a, rv.b])


def Fm_and_d(u, v, x):
    L = iv.mpf([u, v]); s, r = enc(u, v, x)
    c = x * (x + 1) - L * L
    Fm = r * (L * L + c * s) - L * x * s
    d = (x - L) / L
    rp = 1 - r * d; sp_ = -1 - s * d
    dF = rp * (L * L + c * s) + r * (2 * L - 2 * L * s + c * sp_) - x * s - L * x * sp_
    return Fm, dF


def signo_en(a, b, x, que):
    pila = [(a, b)]; n = 0
    while pila:
        u, v = pila.pop(); n += 1
        Fm, dF = Fm_and_d(u, v, x)
        okb = (Fm.a > 0) if que == "pos" else (Fm.b < 0) if que == "neg" else (dF.b < 0)
        if okb: continue
        if v - u < mpf(10) ** -14:
            return False, n
        m = (u + v) / 2; pila += [(u, m), (m, v)]
    return True, n


for k in [2, 3, 5, 10, 20, 40, 100, 200]:
    x = k - 1; ls = k - cks[k]; d = mpf(10) ** -6
    t0 = time.time()
    ok1, n1 = signo_en(mpf(x), ls - d, x, "pos")
    ok2, n2 = signo_en(ls + d, mpf(k), x, "neg")
    ok3, n3 = signo_en(ls - d, ls + d, x, "der")
    check(ok1 and ok2 and ok3, f"k={k}: intervalos propios: G>0 en [k-1, l*-1e-6], G<0 en [l*+1e-6, k], (G/m^2)'<0 en el medio "
                              f"({n1}+{n2}+{n3} cajas, {time.time()-t0:.0f} s)")

# ------------------------------------------------------------------ T
print("== T: Teorema 13 ==")
cinf = (3 * mp.pi - 4) / (6 * mp.pi - 12)
check(abs(cinf - mpf("0.791989")) < 1e-6, f"c_inf = {mp.nstr(cinf, 12)}")
t = sp.symbols("t")
f = (2 * t + 1) / 4 - (t + sp.Rational(2, 3)) / sp.pi
tinf = sp.solve(f, t)[0]
check(sp.simplify(tinf - (8 - 3 * sp.pi) / (6 * sp.pi - 12)) == 0 and sp.simplify(1 + tinf - (3 * sp.pi - 4) / (6 * sp.pi - 12)) == 0,
      "cero de f(t) = (2t+1)/4 - (t+2/3)/pi: t_inf = (8-3pi)/(6pi-12), 1 + t_inf = c_inf")
# expansión simbólica de G con a = 1/2 + m alpha
lam, m, al = sp.symbols("lambda m alpha", positive=True)
x = lam + t
Gs = ((x - lam) * (x + lam) + x) * (sp.Rational(1, 4) - m**2 * al**2) - lam * m * (t / 2 + m * al * (2 * lam + t))
Gs2 = ((x - lam) * (x + lam) + x) * (sp.Rational(1, 2) + m * al) * (sp.Rational(1, 2) - m * al) - lam * m * (x * (sp.Rational(1, 2) + m * al) - lam * (sp.Rational(1, 2) - m * al))
check(sp.expand(Gs - Gs2) == 0, "x a - lam b = t/2 + m alpha (2 lam + t) y c = lam(2t+1) + t^2 + t")
# G/lam con lam m^2 = 1/(2pi), alpha = 2/3 + t: término principal
lead = sp.expand(Gs / lam).subs(m, 1 / sp.sqrt(2 * sp.pi * lam)).subs(al, sp.Rational(2, 3) + t)
lim = sp.limit(lead, lam, sp.oo)
check(sp.simplify(lim - f) == 0, "lim G/lam (con lam m^2 = 1/2pi, alpha = 2/3 + t) = f(t)")
# numérico: G/lam - f(t) ~ lam^{-1/2}
for K in [100, 10**4, 10**6]:
    errs = []
    for tv in [mpf("-0.9"), mpf("-0.5"), mpf("-0.2"), mpf("-0.05")]:
        l = K - 1 - tv
        g, mm = Gval(l, K - 1)
        errs.append(abs(g / l - ((2 * tv + 1) / 4 - (tv + mpf(2) / 3) / mp.pi)) * mp.sqrt(l))
    check(max(errs) < 0.2, f"k = {K}: max sqrt(lam)|G/lam - f(t)| = {mp.nstr(max(errs), 4)} (acotado)")

# ------------------------------------------------------------------ A
print("== A: corrección de primer orden ==")
Aform = mp.pi * (3 * mp.pi - 8) / (6 * mp.sqrt(2 * mp.pi) * (mp.pi - 2) ** 2)
tinf_n = (8 - 3 * mp.pi) / (6 * mp.pi - 12)
check(abs(Aform - (-tinf_n * mp.pi / ((mp.pi - 2) * mp.sqrt(2 * mp.pi)))) < 1e-35,
      f"A = -t_inf pi/((pi-2) sqrt(2pi)) = {mp.nstr(Aform, 10)} (desplazamiento del cero por -m t/2, f' = 1/2 - 1/pi)")
for K in [10, 100, 1000, 10**4, 10**5, 10**6]:
    c = ck(K)[0] if K > 200 else cks[K]
    v = mp.sqrt(K) * (cinf - c)
    print(f"   k={K}: sqrt(k)(c_inf - c_k) = {mp.nstr(v, 8)},  k(c_k - c_inf + A/sqrt k) = {mp.nstr(K * (c - cinf + Aform / mp.sqrt(K)), 6)}")
c6 = ck(10**6)[0]
check(abs(mp.sqrt(10**6) * (cinf - c6) - Aform) < 1e-3, "sqrt(k)(c_inf - c_k) -> A (k = 1e6, diferencia < 1e-3)")

# ------------------------------------------------------------------ W
print("== W: theta_n ==")
mal = 0; kmin, kmax = mpf(1), mpf(0)
for n in range(1, 2001):
    a = mp.gammainc(n, n, mp.inf, regularized=True)            # P(Y <= n-1), Y ~ Pn(n)
    pn = mp.exp(-n + n * mp.log(n) - mp.loggamma(n + 1))
    th = (mpf(1) / 2 - a) / pn
    if not (mpf(1) / 3 < th < mpf(1) / 2): mal += 1
    kn = 4 / (135 * (th - mpf(1) / 3)) - n
    kmin = min(kmin, kn); kmax = max(kmax, kn)
check(mal == 0, "1/3 < theta_n < 1/2 para n = 1..2000 [N]")
check(mpf(2) / 21 < kmin and kmax < mpf(8) / 45,
      f"k_n en [{mp.nstr(kmin, 6)}, {mp.nstr(kmax, 6)}] subset (2/21, 8/45) = (0.0952, 0.1778): theta_n = 1/3 + O(1/n) [N; teorema de Flajolet–Grabner–Kirschenhofer–Prodinger 1995]")

print("RESULTADO:", "TODO OK" if OK else "HAY FALLAS")
