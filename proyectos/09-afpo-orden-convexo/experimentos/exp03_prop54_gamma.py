"""exp03: control numerico de la Prop. 5.4 de Niakh (caso Gamma, sigma2 = 2 sigma1, a = (alpha1/alpha2)^(1/sigma1)).
h2(s) = sqrt(a s + a^2/4) - a/2, h1 = s - h2. S ~ Gamma(mu, lam), S~ ~ Gamma(mu~, lam~), misma media, mu >= mu~.
Se compara E(h_i(S) - t)_+ con E(h~_i(S~) - t)_+ en una grilla de t (con medias iguales, eso equivale al orden convexo)."""
import mpmath as mp
mp.mp.dps = 30
def h2(s, a): return mp.sqrt(a*s + a*a/4) - a/2
def E(f, mu, lam):
    dens = lambda s: lam**mu * s**(mu-1) * mp.e**(-lam*s) / mp.gamma(mu)
    return mp.quad(lambda s: f(s)*dens(s), [0, mu/lam, 10*mu/lam, mp.inf])
def solve_a(mu, lam, EX2):
    lo, hi = mp.mpf('1e-8'), mp.mpf('1e8')
    for _ in range(100):
        mid = mp.sqrt(lo*hi)
        if E(lambda s: h2(s, mid), mu, lam) < EX2: lo = mid
        else: hi = mid
    return mp.sqrt(lo*hi)
casos = [(4, 2, 1, 0.3), (4, 0.5, 0.125, 0.3), (2, 0.5, 0.25, 0.7), (10, 1, 0.1, 0.5), (1, 0.2, 0.2, 0.2)]
for (mu, mut, lam_scale, beta) in casos:
    mean = mp.mpf(mu) * 1  # E S = mu/lam con lam = 1
    lam = mp.mpf(1); lamt = mp.mpf(mut)/mean
    EX2 = beta*mean
    a = solve_a(mu, lam, EX2); at = solve_a(mut, lamt, EX2)
    peor = {1: mp.inf, 2: mp.inf}
    for i in (1, 2):
        g = (lambda s, A: s - h2(s, A)) if i == 1 else (lambda s, A: h2(s, A))
        for k in range(0, 41):
            t = mp.mpf(k)/40 * 3*mean
            d = E(lambda s: max(g(s, at)-t, 0), mut, lamt) - E(lambda s: max(g(s, a)-t, 0), mu, lam)
            peor[i] = min(peor[i], d)
    print('mu=%s mu~=%s beta=%s  a=%s a~=%s  min_t [pi~-pi] part1=%s part2=%s' % (mu, mut, beta, mp.nstr(a,6), mp.nstr(at,6), mp.nstr(peor[1],6), mp.nstr(peor[2],6)))
