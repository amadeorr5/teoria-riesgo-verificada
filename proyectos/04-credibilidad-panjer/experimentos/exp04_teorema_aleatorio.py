"""exp04 — Prueba aleatoria del Teorema 1 (caracterización para toda previa).

Criterio predicho (ver ../TEOREMA.md): con severidad de familia de escala g, B(v) = log g(e^v) cóncava,
nu = 1 + lim_{x->0} x g'(x)/g(x), el orden de credibilidad completo vale para TODA previa con
soporte en el conjunto finito Rset si y sólo si, para todo n con p_n > 0 y p_{n+1} > 0,
    r -> q_n(r) / r^nu   es no decreciente en Rset,   q_n = p_{n+1}/p_n.
(nu = +inf: falla siempre que Rset tenga dos puntos.)

Parte A (dirección "vale"): casos donde el criterio se cumple; previas aleatorias en Rset,
  pares aleatorios h <=_H h' con t en {1,2}; se compara la supervivencia predictiva completa de S_{t+1}
  en una grilla de x (severidad Gamma: fórmula cerrada con la Gamma incompleta). Debe dar 0 violaciones.
Parte B (dirección "falla"): casos donde el criterio falla; se construye la previa de dos puntos de la
  demostración y un monto y chico, y se verifica la violación en x = 0.
Numérico en punto flotante (doble precisión), no es una prueba.
"""
import numpy as np
from scipy.special import gammaincc, gammaln
from scipy.stats import poisson, nbinom, binom

rng = np.random.default_rng(20261202)
NMAX = 80


# ---------- frecuencias: devuelven vector p_n(r), n = 0..NMAX ----------
def f_poisson(lam, beta):
    return lambda r: poisson.pmf(np.arange(NMAX + 1), lam * r ** beta)


def f_binom(m, c, beta):  # odds = c r^beta
    def f(r):
        o = c * r ** beta
        return binom.pmf(np.arange(NMAX + 1), m, o / (1 + o))
    return f


def f_nb_mean(rho, lam):  # BN de media lam*r: a = lam r/(rho+lam r)
    def f(r):
        a = lam * r / (rho + lam * r)
        return nbinom.pmf(np.arange(NMAX + 1), rho, 1 - a)
    return f


def f_nb_a(rho, c, beta):  # a(r) = c r^beta  (requiere c r^beta < 1 en Rset)
    def f(r):
        a = c * r ** beta
        return nbinom.pmf(np.arange(NMAX + 1), rho, 1 - a)
    return f


def f_zm_poisson(lam, beta, z):  # (a,b,1): p0 = z(r), resto Poisson cero-truncada
    def f(r):
        L = lam * r ** beta
        p = poisson.pmf(np.arange(NMAX + 1), L)
        p[0] = 0
        p = p / p.sum() * (1 - z(r))
        p[0] = z(r)
        return p
    return f


# ---------- severidades de escala: log g(x) y nu ----------
SEV = {
    "gamma0.5": (lambda x: -0.5 * np.log(x) - x - gammaln(0.5), 0.5),
    "gamma1": (lambda x: -x, 1.0),
    "gamma3": (lambda x: 2 * np.log(x) - x - gammaln(3), 3.0),
    "weibull0.7": (lambda x: np.log(0.7) - 0.3 * np.log(x) - x ** 0.7, 0.7),
    "weibull2": (lambda x: np.log(2) + np.log(x) - x ** 2, 2.0),
    "lomax2": (lambda x: np.log(2) - 3 * np.log1p(x), 1.0),
    "lognormal": (lambda x: -np.log(x) - np.log(x) ** 2 / 2, np.inf),
    "invgamma2": (lambda x: -3 * np.log(x) - 1 / x, np.inf),
}


def criterio(freq, nu, Rset):
    """True si q_n(r)/r^nu es no decreciente en Rset para todo n relevante."""
    if np.isinf(nu):
        return False
    P = np.array([freq(r) for r in Rset])
    ok = True
    for n in range(NMAX - 1):
        if np.all(P[:, n] > 1e-300) and np.all(P[:, n + 1] > 1e-300):
            phi = P[:, n + 1] / P[:, n] / Rset ** nu
            if np.any(np.diff(phi) < -1e-12 * np.abs(phi[:-1])):
                ok = False
    return ok


def loglik(h, r, freq, logg):
    """h = lista de periodos, cada uno una lista de montos; mu_t = 1."""
    p = freq(r)
    ll = 0.0
    for ys in h:
        ll += np.log(p[len(ys)])
        for y in ys:
            ll += logg(y / r) - np.log(r)
    return ll


def surv_pred(post, Rset, freq, kappa, xs):
    """P(S > x) bajo la previa post, severidad Gamma(kappa, escala r)."""
    out = np.zeros_like(xs)
    for w, r in zip(post, Rset):
        p = freq(r)
        n = np.arange(1, NMAX + 1)
        Q = gammaincc(np.outer(n * kappa, np.ones_like(xs)), np.outer(np.ones_like(n), xs / r))
        S = p[1:] @ Q
        S[xs == 0] = 1 - p[0]
        out += w * S
    return out


def posterior(prior, Rset, h, freq, logg):
    ll = np.array([loglik(h, r, freq, logg) for r in Rset])
    w = np.log(prior) + ll
    w = np.exp(w - w.max())
    return w / w.sum()


def random_pair(freq_support):
    t = rng.integers(1, 3)
    h, hp = [], []
    for _ in range(t):
        n = rng.integers(0, 4)
        npl = n + rng.integers(0, 3)
        npl = min(npl, freq_support)
        n = min(n, npl)
        ys = list(rng.exponential(1.0, n) * rng.choice([0.01, 1, 5]))
        ysp = [y + rng.exponential(0.5) * rng.integers(0, 2) for y in ys]
        ysp += list(rng.exponential(1.0, npl - n) * rng.choice([0.001, 0.1, 2]))
        h.append(ys); hp.append(ysp)
    return h, hp


CASOS = [
    ("poisson lam r^1", f_poisson(1.0, 1.0), None, 20),
    ("poisson lam r^2", f_poisson(0.5, 2.0), None, 20),
    ("poisson lam r^0.5", f_poisson(1.0, 0.5), None, 20),
    ("binom m=4 odds r", f_binom(4, 1.0, 1.0), None, 4),
    ("binom m=3 odds r^3", f_binom(3, 0.5, 3.0), None, 3),
    ("BN rho=2 media r", f_nb_mean(2.0, 1.0), None, 20),
    ("BN rho=1.5 a=0.3 r^1 (r<3)", f_nb_a(1.5, 0.3, 1.0), 3.0, 20),
    ("BN rho=1.5 a=0.1 r^3 (r<2)", f_nb_a(1.5, 0.1, 3.0), 2.0, 20),
    ("ZM-Poisson p0=1/(1+r^2)", f_zm_poisson(1.0, 1.0, lambda r: 1 / (1 + r ** 2)), None, 20),
    ("ZM-Poisson p0=1/(1+r)", f_zm_poisson(1.0, 1.0, lambda r: 1 / (1 + r)), None, 20),
]

if __name__ == "__main__":
    xs = np.concatenate([[0.0], np.linspace(0.05, 30, 120)])
    resumen = []
    for nombre, freq, rcap, sup in CASOS:
        for sname, (logg, nu) in SEV.items():
            rmax = rcap if rcap else 6.0
            Rset = np.sort(rng.uniform(0.05, rmax * 0.999, 6))
            pred = criterio(freq, nu, Rset)
            viol_A = 0; nA = 0; viol_B = None
            if pred and sname.startswith("gamma"):
                kappa = nu
                for _ in range(150):
                    k = rng.integers(2, 7)
                    idx = np.sort(rng.choice(len(Rset), k, replace=False))
                    prior = rng.dirichlet(np.ones(k))
                    h, hp = random_pair(sup)
                    a = surv_pred(posterior(prior, Rset[idx], h, freq, logg), Rset[idx], freq, kappa, xs)
                    b = surv_pred(posterior(prior, Rset[idx], hp, freq, logg), Rset[idx], freq, kappa, xs)
                    nA += 1
                    if np.any(b < a - 1e-10):
                        viol_A += 1
            elif pred:
                # severidad sin fórmula cerrada: sólo x = 0 y la media de N (que también ordena S en x=0)
                for _ in range(150):
                    k = rng.integers(2, 7)
                    idx = np.sort(rng.choice(len(Rset), k, replace=False))
                    prior = rng.dirichlet(np.ones(k))
                    h, hp = random_pair(sup)
                    P0 = np.array([freq(r)[0] for r in Rset[idx]])
                    a = 1 - posterior(prior, Rset[idx], h, freq, logg) @ P0
                    b = 1 - posterior(prior, Rset[idx], hp, freq, logg) @ P0
                    nA += 1
                    if b < a - 1e-12:
                        viol_A += 1
            else:
                # construir el testigo de la demostración: previa en dos puntos, agregar un siniestro chico
                viol_B = False
                for i in range(len(Rset)):
                    for j in range(i + 1, len(Rset)):
                        r1, r2 = Rset[i], Rset[j]
                        p1, p2 = freq(r1), freq(r2)
                        for n in range(0, min(sup, 6)):
                            if p1[n + 1] <= 0 or p2[n + 1] <= 0:
                                continue
                            for y in [10.0 ** (-e) for e in range(1, 9)]:
                                h = [[1.0] * n]; hp = [[1.0] * n + [y]]
                                pr = np.array([0.5, 0.5]); RR = np.array([r1, r2])
                                P0 = np.array([p1[0], p2[0]])
                                a = 1 - posterior(pr, RR, h, freq, logg) @ P0
                                b = 1 - posterior(pr, RR, hp, freq, logg) @ P0
                                if b < a - 1e-13:
                                    viol_B = True; break
                            if viol_B: break
                        if viol_B: break
                    if viol_B: break
            linea = f"{nombre:30s} {sname:11s} criterio={'VALE ' if pred else 'FALLA'} " + \
                (f"violaciones {viol_A}/{nA}" if pred else f"testigo de violación hallado: {viol_B}")
            print(linea); resumen.append(linea)
