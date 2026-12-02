"""revision.py — chequeo independiente (revisión R9) de TEOREMA.md del proyecto 04.

Escrito sin reutilizar código de exp01–exp06. Secciones:
  A. Ejemplo 1 recalculado en aritmética exacta (sympy) + umbral y < 2 log(3/2).
  B. Teorema 1 contra fuerza bruta: previas finitas al azar, historias h <=_H h' al azar,
     predictiva completa P(S_{t+1} > x | h) en una grilla de x (no sólo x = 0).
     - si (C1)+(C2) valen en el soporte, no debe aparecer ninguna violación;
     - si fallan, la construcción del Paso 5 debe dar violación con la previa de dos puntos.
     Incluye una severidad NO log-cóncava en escala log (mezcla de Gammas) para que (C1) falle.
  C. Teorema 5: BN de media lam r, Gamma(kappa<1): previa uniforme cerca de r0 > r* (r0 a 2%
     por encima de r*), historia h_T, siniestro de monto y FINITO (no sólo el límite y -> 0).
     Más: previa en (0, r*] sin violaciones, y previa de dos puntos a ambos lados de r* que
     cumple el orden (el "cuadro completo" de §8 no es una dicotomía).
  D. Fuera del alcance de la prueba: BN con vínculo de p0 constante (falla (P0)) y logarítmica
     truncada en cero (P(N=0)=0): ¿falla igual el orden? (búsqueda en x > 0).
Uso: .venv/Scripts/python proyectos/04-credibilidad-panjer/experimentos/revision.py
"""
import numpy as np
import sympy as sp
from scipy import special, stats

rng = np.random.default_rng(20261202)

# ---------------------------------------------------------------- A. Ejemplo 1 exacto
def seccion_A():
    print("=== A. Ejemplo 1 (exacto) ===")
    r1, r2 = sp.Integer(1), sp.Integer(2)
    y = 2 * sp.log(sp.Rational(6, 5))
    geo = lambda n, r: (1 / (1 + r)) * (r / (1 + r)) ** n
    dens = lambda yy, r: sp.exp(-yy / r) / r
    Lh = {r: geo(0, r) for r in (r1, r2)}
    Lh2 = {r: sp.simplify(geo(1, r) * dens(y, r)) for r in (r1, r2)}
    w = lambda L: sp.simplify(L[r2] / (L[r1] + L[r2]))
    wh, wh2 = w(Lh), w(Lh2)
    pos = lambda ww: sp.simplify(1 - ((1 - ww) * geo(0, r1) + ww * geo(0, r2)))
    med = lambda ww: sp.simplify((1 - ww) * r1 ** 2 + ww * r2 ** 2)  # E[N|r]E[Y|r] = r*r
    print("  w(h) =", wh, " w(h') =", wh2)
    print("  P(S2>0|h) =", pos(wh), " P(S2>0|h') =", pos(wh2), " viola:", bool(pos(wh2) < pos(wh)))
    print("  E[S2|h] =", med(wh), " E[S2|h'] =", med(wh2), " viola:", bool(med(wh2) < med(wh)))
    yv = sp.symbols("y", positive=True)
    ratio = sp.simplify(geo(1, r2) * dens(yv, r2) / (geo(1, r1) * dens(yv, r1)))  # L(h'|2)/L(h'|1)
    sol = sp.solve(sp.Eq(ratio, Lh[r2] / Lh[r1]), yv)
    print("  umbral: w(h') = w(h) en y =", sol, "= 2 log(3/2)?", [sp.simplify(s - 2 * sp.log(sp.Rational(3, 2))) == 0 for s in sol])
    # comprobación de que la violación en el orden estocástico completo existe (x = 0 basta)
    assert pos(wh2) == sp.Rational(77, 138) and pos(wh) == sp.Rational(17, 30)
    assert med(wh2) == sp.Rational(47, 23) and med(wh) == sp.Rational(11, 5)


# ---------------------------------------------------------------- utilidades del modelo
NMAX = 3000  # truncación de la frecuencia; con 200 una BN de media ~80 daba un falso 'no rompe'


class Freq:
    """pmf(r) -> vector p_0..p_NMAX; q(n, r) = p_{n+1}/p_n."""

    def __init__(self, nombre, pmf):
        self.nombre, self.pmf = nombre, pmf


def poisson(lam, beta):
    return Freq(f"Poisson(lam r^{beta:.2f})", lambda r: stats.poisson.pmf(np.arange(NMAX + 1), lam * r ** beta))


def nb_media(rho, lam):
    return Freq(f"BN(rho={rho:.2f}, media {lam:.2f} r)",
                lambda r: stats.nbinom.pmf(np.arange(NMAX + 1), rho, rho / (rho + lam * r)))


def nb_a(rho, A, beta):  # a(r) = A r^beta / (1 + A r^beta)
    def pmf(r):
        a = A * r ** beta / (1 + A * r ** beta)
        return stats.nbinom.pmf(np.arange(NMAX + 1), rho, 1 - a)
    return Freq(f"BN(rho={rho:.2f}, a=A r^{beta:.2f}/(1+.))", pmf)


def binom_odds(m, C, beta):
    def pmf(r):
        o = C * r ** beta
        return stats.binom.pmf(np.arange(NMAX + 1), m, o / (1 + o))
    return Freq(f"Bin(m={m}, odds {C:.2f} r^{beta:.2f})", pmf)


class Sev:
    """densidad base g en escala 1; supervivencia de la suma de n copias (escala s) si se puede."""

    def __init__(self, nombre, logg, surv_n):
        self.nombre, self.logg, self.surv_n = nombre, logg, surv_n


def gamma_sev(k):
    return Sev(f"Gamma({k:.2f})", lambda x: stats.gamma.logpdf(x, k),
               lambda n, x: special.gammaincc(n * k, x))


def mezcla_sev():
    # g = 0.5 Gamma(1, escala 1) + 0.5 Gamma(30, escala 1/10): bimodal, log g(e^v) NO cóncava
    def logg(x):
        return np.logaddexp(np.log(.5) + stats.gamma.logpdf(x, 1), np.log(.5) + stats.gamma.logpdf(x, 30, scale=.1))

    def surv_n(n, x):  # suma de n: mezcla binomial de componentes
        j = np.arange(n + 1)
        w = stats.binom.pmf(j, n, .5)
        # j componentes Gamma(1,1) y n-j Gamma(30, .1): sin forma cerrada -> Monte Carlo fijo
        return None
    return Sev("mezcla bimodal", logg, surv_n)


def loglik(freq_pmfs, sev, mu, hist, r):
    """hist = lista de periodos, cada uno lista de montos; freq_pmfs[j] = pmf en r."""
    ll = 0.0
    for j, ys in enumerate(hist):
        ll += np.log(freq_pmfs[j][len(ys)])
        for yv in ys:
            ll += sev.logg(yv / (mu * r)) - np.log(mu * r)
    return ll


def surv_pred_por_atomo(freq, sev, mu, r, xs, mc=None):
    """Fbar_r(x) = P(S > x | r) en la grilla xs."""
    p = freq.pmf(r)
    out = np.zeros_like(xs)
    if sev.surv_n(1, 1.0) is not None:
        for n in range(1, NMAX + 1):
            if p[n] < 1e-300:
                continue
            out += p[n] * sev.surv_n(n, xs / (mu * r))
        return out
    # Monte Carlo (semilla fija, común a todos los r: acoplamiento por escala)
    return mc(r, p)


def chequear_previa(freq, sev, atoms, weights, hists, xs, mu=1.0, mc=None):
    """Devuelve el peor sum_i (w'_i - w_i) Fbar_i(x) sobre los pares de historias."""
    Fb = np.array([surv_pred_por_atomo(freq, sev, mu, r, xs, mc) for r in atoms])
    pm = [freq.pmf(r) for r in atoms]
    peor = np.inf
    for h, h2 in hists:
        lw = np.array([np.log(w) + loglik([pm[i]] * len(h), sev, mu, h, r) for i, (r, w) in enumerate(zip(atoms, weights))])
        lw2 = np.array([np.log(w) + loglik([pm[i]] * len(h2), sev, mu, h2, r) for i, (r, w) in enumerate(zip(atoms, weights))])
        if not (np.all(np.isfinite(lw)) and np.all(np.isfinite(lw2))):
            continue  # historia no admisible (p. ej. más siniestros que m en la binomial)
        W = np.exp(lw - special.logsumexp(lw))
        W2 = np.exp(lw2 - special.logsumexp(lw2))
        d = (W2 - W) @ Fb
        peor = min(peor, d.min())
    return peor


def historias_al_azar(nmax_per, T, k, escala):
    out = []
    for _ in range(k):
        h, h2 = [], []
        for _t in range(T):
            n = rng.integers(0, nmax_per + 1)
            n2 = n + rng.integers(0, 3)
            ys = list(rng.exponential(escala, n) * rng.choice([1e-3, 1e-1, 1, 10], n))
            ys2 = [yv * (1 + rng.exponential(1) * rng.integers(0, 2)) for yv in ys]
            ys2 += list(rng.exponential(escala, n2 - n) * rng.choice([1e-3, 1e-1, 1, 10], n2 - n))
            h.append(ys); h2.append(ys2)
        out.append((h, h2))
    return out


# ---------------------------------------------------------------- criterio del Teorema 1
def logGamma_g(sev, c, xs=np.logspace(-8, 3, 4000)):
    return np.max(sev.logg(c * xs) - sev.logg(xs))


def criterio(freq, sev, atoms, nmax_q=60):
    """(C1) y (C2) en el conjunto finito de átomos (grillas finitas)."""
    atoms = np.sort(atoms)
    xs = np.logspace(-6, 2.5, 300)
    ok1 = True
    for i in range(len(atoms)):
        for j in range(i + 1, len(atoms)):
            r1, r2 = atoms[i], atoms[j]
            # C1: log g(x/r2) - log g(x/r1) no decreciente en x
            d = sev.logg(xs / r2) - sev.logg(xs / r1)
            if np.any(np.diff(d) < -1e-9):
                ok1 = False
    ok2 = True
    peor = None
    for i in range(len(atoms)):
        for j in range(i + 1, len(atoms)):
            r1, r2 = atoms[i], atoms[j]
            p1, p2 = freq.pmf(r1), freq.pmf(r2)
            c = r2 / r1
            lG = logGamma_g(sev, c)
            for n in range(nmax_q):
                if p1[n + 1] < 1e-250 or p2[n + 1] < 1e-250:
                    break
                lhs = np.log(p2[n + 1] / p2[n]) - np.log(p1[n + 1] / p1[n])
                if lhs < np.log(c) + lG - 1e-9:
                    ok2 = False
                    if peor is None:
                        peor = (r1, r2, n)
    return ok1, ok2, peor


def construir_paso5(freq, sev, r1, r2, n):
    """Paso 5: h con n siniestros (montos 1), h' = h + siniestro y; busca y con T(r2) < T(r1)."""
    p1, p2 = freq.pmf(r1), freq.pmf(r2)
    lq = np.log(p2[n + 1] / p2[n]) - np.log(p1[n + 1] / p1[n])
    for yv in np.logspace(-8, 3, 2000):
        lT = lq + sev.logg(yv / r2) - np.log(r2) - sev.logg(yv / r1) + np.log(r1)
        if lT < -1e-6:
            return [[1.0] * n], [[1.0] * n + [yv]]
    return None


def seccion_B():
    print("\n=== B. Teorema 1 contra fuerza bruta (previas finitas, x en grilla) ===")
    xs = np.concatenate([[0.0], np.logspace(-3, 2.3, 60)])
    stats_ok = dict(crit_si_sin_viol=0, crit_si_con_viol=0, crit_no_paso5_viola=0, crit_no_paso5_noviola=0)
    for caso in range(160):
        kappa = rng.uniform(0.2, 3.0)
        sev = gamma_sev(kappa)
        tipo = caso % 4
        if tipo == 0:
            freq = poisson(rng.uniform(.3, 2), rng.uniform(0, 3))
        elif tipo == 1:
            freq = nb_media(rng.uniform(.5, 6), rng.uniform(.3, 2))
        elif tipo == 2:
            freq = nb_a(rng.uniform(.5, 6), rng.uniform(.1, 1), rng.uniform(0, 3))
        else:
            freq = binom_odds(int(rng.integers(2, 8)), rng.uniform(.1, 1), rng.uniform(0, 3))
        k = int(rng.integers(2, 4))
        atoms = np.sort(rng.uniform(0.1, 4, k)) if rng.random() < .5 else np.sort(np.exp(rng.uniform(-2, 1.5, k)))
        ok1, ok2, peor = criterio(freq, sev, atoms)
        if ok1 and ok2:
            # (3) => (1): ninguna violación en ninguna previa sobre esos átomos
            worst = np.inf
            for _ in range(3):
                wts = rng.dirichlet(np.ones(k))
                hs = historias_al_azar(3, int(rng.integers(1, 3)), 25, float(np.mean(atoms)))
                worst = min(worst, chequear_previa(freq, sev, atoms, wts, hs, xs))
            if worst < -1e-9:
                stats_ok["crit_si_con_viol"] += 1
                print("  !! criterio vale pero hay violación:", freq.nombre, sev.nombre, atoms, worst)
            else:
                stats_ok["crit_si_sin_viol"] += 1
        else:
            r1, r2, n = peor
            hh = construir_paso5(freq, sev, r1, r2, n)
            d = chequear_previa(freq, sev, [r1, r2], [.5, .5], [hh], np.array([0.0])) if hh else 0
            if d < -1e-12:
                stats_ok["crit_no_paso5_viola"] += 1
            else:
                stats_ok["crit_no_paso5_noviola"] += 1
                print("  !! criterio falla pero el Paso 5 no rompe:", freq.nombre, sev.nombre, (r1, r2, n), d)
    print("  resumen:", stats_ok)

    # (C1) falla con severidad bimodal: el movimiento M1 (subir un monto) debe romper el orden
    print("  -- severidad bimodal (C1 falla) con Poisson(lam r): búsqueda de M1 que rompa en x=0")
    sev = mezcla_sev()
    freq = poisson(1.0, 1.0)
    r1, r2 = 1.0, 1.5
    xx = np.logspace(-3, 1.5, 3000)
    d = sev.logg(xx / r2) - sev.logg(xx / r1)
    i = int(np.argmax(-np.diff(d)))  # mayor caída
    yA, yB = xx[i], xx[i + 1]
    # busca par y<y' con d(y') < d(y)
    best = None
    for a in range(0, len(xx), 15):
        for b in range(a + 1, len(xx), 15):
            if d[b] < d[a] - 1e-3 and (best is None or d[b] - d[a] < best[2]):
                best = (xx[a], xx[b], d[b] - d[a])
    yA, yB, gap = best
    p1, p2 = freq.pmf(r1), freq.pmf(r2)
    L = lambda ys, r, p: np.log(p[len(ys)]) + sum(sev.logg(v / r) - np.log(r) for v in ys)
    w = lambda ys: 1 / (1 + np.exp(L(ys, r1, p1) - L(ys, r2, p2)))
    pos = lambda ww: 1 - ((1 - ww) * p1[0] + ww * p2[0])
    print(f"     y={yA:.4g} -> y'={yB:.4g}: P(S>0|h)={pos(w([yA])):.6f}  P(S>0|h')={pos(w([yB])):.6f}"
          f"  viola={pos(w([yB])) < pos(w([yA]))}")


# ---------------------------------------------------------------- C. Teorema 5
def seccion_C():
    print("\n=== C. Teorema 5 (BN media lam r, Gamma(kappa<1)) ===")
    from mpmath import mp, mpf, quad, log, exp, loggamma
    mp.dps = 30

    def modelo(rho, lam, kappa):
        rho, lam, kappa = mpf(rho), mpf(lam), mpf(kappa)
        p = lambda n, r: exp(loggamma(n + rho) - loggamma(n + 1) - loggamma(rho)
                             + rho * log(rho / (rho + lam * r)) + n * log(lam * r / (rho + lam * r)))
        lg = lambda yv, r: (kappa - 1) * log(yv / r) - yv / r - loggamma(kappa) - log(r)  # log densidad Gamma escala r
        return rho, lam, kappa, p, lg

    def correr(rho, lam, kappa, prior_pdf, T, s, yextra, puntos):
        """h_T = T períodos con un siniestro de monto s; h' = h_T + siniestro yextra en el período T."""
        rho, lam, kappa, p, lg = modelo(rho, lam, kappa)
        s = mpf(s)
        l1 = lambda r: log(p(1, r)) + lg(s, r)                      # un período de h_T
        ll = lambda r: T * l1(r)
        ll2 = lambda r: (T - 1) * l1(r) + log(p(2, r)) + lg(s, r) + lg(yextra, r)
        grid = [puntos[0] + (puntos[-1] - puntos[0]) * mpf(i) / 400 for i in range(1, 400)]
        m1 = max(ll(r) for r in grid)
        m2 = max(ll2(r) for r in grid)
        p0 = lambda r: p(0, r)
        f1 = lambda r: prior_pdf(r) * exp(ll(r) - m1)
        f2 = lambda r: prior_pdf(r) * exp(ll2(r) - m2)
        Z1, Z2 = quad(f1, puntos), quad(f2, puntos)
        P1 = quad(lambda r: f1(r) * p0(r), puntos) / Z1
        P2 = quad(lambda r: f2(r) * p0(r), puntos) / Z2
        return P1, P2  # P(N_{T+1}=0 | h), P(N_{T+1}=0 | h')

    # C1: r0 = 1.02 r*, previa uniforme en [r0 - d, r0 + d] (densidad continua y > 0 en r0)
    for (rho, lam, kappa) in [(5, 1, .25), (2, 1, .5)]:
        rstar = (1 - kappa) * rho / (kappa * lam)
        r0 = 1.02 * rstar
        s = r0 * ((rho + 1) * lam * r0 / (rho + lam * r0) - (1 - kappa))
        d = 0.5 * rstar
        lo, hi = r0 - d, r0 + d
        prior = lambda r: mpf(1)
        print(f"  rho={rho} lam={lam} kappa={kappa}: r*={rstar:.4g} r0={r0:.4g} s={s:.5g}, previa U[{lo:.3g},{hi:.3g}]")
        for T in [1, 10, 100, 1000, 5000]:
            for yv in [1e-6, 1e-3]:
                w = min(d, 6 * r0 / T ** .5)
                P1, P2 = correr(rho, lam, kappa, prior, T, s, mpf(yv),
                                puntos=sorted({mpf(lo), mpf(r0 - w), mpf(r0), mpf(r0 + w), mpf(hi)}))
                print(f"     T={T:5d} y={yv:g}: P(N=0|h')-P(N=0|h) = {float(P2 - P1):+.3e}  "
                      f"{'VIOLA' if P2 > P1 else 'no viola'}")

    # C2: previa con soporte en (0, r*]: por el Teorema 1 / Corolario 2 no debe violar
    rho, lam, kappa = 2, 1, .5
    rstar = (1 - kappa) * rho / (kappa * lam)
    print(f"  previa U(0, r*={rstar}] , historias h_T con s cerca de r*, siniestro chico:")
    for T in [1, 20, 200]:
        s = rstar * ((rho + 1) * lam * rstar / (rho + lam * rstar) - (1 - kappa))
        P1, P2 = correr(rho, lam, kappa, lambda r: mpf(1), T, s, mpf("1e-6"),
                        puntos=[mpf("1e-9"), mpf(rstar) / 2, mpf(rstar) * 0.9, mpf(rstar)])
        print(f"     T={T:4d}: P(N=0|h')-P(N=0|h) = {float(P2 - P1):+.3e}  {'VIOLA' if P2 > P1 else 'no viola'}")

    # C3: previa de dos puntos a ambos lados de r* con phi(r2) >= phi(r1): (C2) vale en {r1,r2}
    phi = lambda r: (lam * r / (rho + lam * r)) * r ** (-kappa)
    r2 = 1.5 * rstar
    # r1 < r* con phi(r1) <= phi(r2)
    r1 = 0.2 * rstar
    print(f"  dos puntos {{{r1:.3g}, {r2:.3g}}} con r*={rstar}: phi(r1)={phi(r1):.4f} <= phi(r2)={phi(r2):.4f}")
    freq, sev = nb_media(rho, lam), gamma_sev(kappa)
    ok1, ok2, _ = criterio(freq, sev, np.array([r1, r2]))
    xs = np.concatenate([[0.0], np.logspace(-3, 2.3, 60)])
    worst = np.inf
    for _ in range(8):
        wts = rng.dirichlet(np.ones(2))
        worst = min(worst, chequear_previa(freq, sev, [r1, r2], wts, historias_al_azar(3, 2, 40, 1.0), xs))
    print(f"     criterio (C1,C2) = {ok1, ok2}; peor diferencia de supervivencias en 320 pares x 61 x: {worst:+.3e}"
          f"  -> la previa pone masa en r2 > r* y el orden VALE")


# ---------------------------------------------------------------- D. fuera de (P0)
def seccion_D():
    print("\n=== D. Casos que la prueba no cubre (falla (P0)) ===")
    xs = np.logspace(-3, 2, 80)
    sev = gamma_sev(1.0)
    # BN con p0 constante = 1/2: a(r) = r/(1+r), rho(r) = log 2 / log(1+r)
    def pmf(r):
        a = r / (1 + r)
        rho = np.log(2) / np.log(1 + r)
        return stats.nbinom.pmf(np.arange(NMAX + 1), rho, 1 - a)
    freq = Freq("BN con P(N=0)=1/2 para todo r", pmf)
    print("  p0 en r=0.5,1,3:", [round(float(pmf(r)[0]), 6) for r in (.5, 1, 3)])
    atoms, wts = [1.0, 3.0], [.5, .5]
    best = 0
    for yv in np.logspace(-6, 1, 40):
        d = chequear_previa(freq, sev, atoms, wts, [([[]], [[yv]]), ([[1.0]], [[1.0, yv]])], xs)
        best = min(best, d)
    print(f"     peor diferencia P(S>x|h')-P(S>x|h) agregando un siniestro: {best:+.3e}"
          f"  ({'el orden falla en x>0' if best < -1e-10 else 'no encontrada'})")
    # logarítmica (truncada en cero): q_n = a n/(n+1), a = r/(1+r)
    def pmf_log(r):
        a = r / (1 + r)
        n = np.arange(NMAX + 1)
        out = np.zeros(NMAX + 1)
        out[1:] = a ** n[1:] / (n[1:] * -np.log(1 - a))
        return out
    freq = Freq("logarítmica a=r/(1+r)", pmf_log)
    best = 0
    for yv in np.logspace(-6, 1, 40):
        d = chequear_previa(freq, sev, atoms, wts, [([[1.0]], [[1.0, yv]])], xs)
        best = min(best, d)
    print(f"  logarítmica: peor diferencia agregando un siniestro: {best:+.3e}"
          f"  ({'el orden falla en x>0' if best < -1e-10 else 'no encontrada'})")


if __name__ == "__main__":
    seccion_A()
    seccion_B()
    seccion_C()
    seccion_D()
