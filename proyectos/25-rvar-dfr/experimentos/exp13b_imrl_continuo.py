"""exp13b: chequeo del Teorema 6(b) (IMRL) con leyes continuas.
La parte (2) de exp13 usaba leyes discretas equiprobables, que tienen huecos y por lo tanto
no son IMRL ni DMRL; sus 'violaciones' son artefactos. Aca: w = M con ln w por tramos de
pendiente en [0,1] (w(0)=1, M no decreciente), tau = 1 + int w, g = tau - w (continua, g(0)=0),
y el RVaR se integra directo de g (sin usar la formula en dos puntos)."""
import numpy as np
rng = np.random.default_rng(5)
y = np.linspace(0, 60, 600001); dy = y[1] - y[0]
ya = lambda u: -np.log1p(-u)
def kap(al, be):
    a, b = ya(al), ya(be); return ((1-al)*(1+a) - (1-be)*(1+b))/(be-al)
def supdfr(al, be):
    k = kap(al, be); return k if k <= 1 else np.exp(k-1)
PARES = [(0.5, 0.9), (0.9, 0.99), (0.1, 0.5), (0.3, 0.7), (0.7, 0.95)]
worst = {p: -np.inf for p in PARES}
for it in range(300):
    br = np.cumsum(rng.exponential(1.0, 6))
    sl = np.zeros_like(y); prev = 0
    for i, e in enumerate(br):
        if i % 2 == 0:
            sl += ((y > prev) & (y <= e))*rng.uniform(0, 1)
        prev = e
    lw = np.concatenate([[0], np.cumsum((sl[1:]+sl[:-1])/2*dy)])
    w = np.exp(lw); tau = 1 + np.concatenate([[0], np.cumsum((w[1:]+w[:-1])/2*dy)])
    g = tau - w
    assert np.all(np.diff(g) > -1e-9)
    f = g*np.exp(-y); mean = np.trapezoid(f, y)
    for al, be in PARES:
        a, b = ya(al), ya(be); m = (y >= a) & (y <= b)
        r = np.trapezoid(f[m], y[m])/(be-al)/mean
        worst[(al, be)] = max(worst[(al, be)], r - supdfr(al, be))
for p, e in worst.items():
    print(f"{p}: max (RVaR - sup_DFR) sobre 300 leyes IMRL continuas = {e:+.2e}")
