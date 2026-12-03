"""car03: control numérico de la construcción del Teorema C (k = n-1).
F = (1/n) sum_l Unif[x_l - h, x_l + h]. Acoplamiento: permutación uniforme sigma y X_i = x_sigma(i) + h <u_sigma(i), xi>, xi uniforme en S^2
(Arquímedes: <u, xi> ~ Unif[-|u|, |u|]). Con sum u_l = 0 es una JM; rotando un poco los u_l (longitud 1) sale otro acoplamiento.
Valor exacto: E f(S_K) = (1/n) sum_l E f(y_l + h <T - u_l, xi>) con y_l = c - x_l, T = sum u_l; y E f(y + h<w,xi>) es el promedio de f
en [y - h|w|, y + h|w|] (cuadratura de alta precisión). La JM da (1/n) sum_l prom_{[y_l - h, y_l + h]} f, igual para TODA JM."""
import numpy as np
from mpmath import mp, quad, mpf, exp, cosh
mp.dps = 30

def prom(f, y, r):
    if r < mpf(10) ** -25: return f(y)
    return quad(f, [y - r, y + r]) / (2 * r)

def delta(f, ys, h, eps, n):
    ang = [2 * np.pi * l / n for l in range(n)]
    U = [np.array([np.cos(a), np.sin(a)]) for a in ang]                       # JM: polígono regular
    phi1 = None
    # rotar los u_l para que dT apunte a +-u_0: theta_l elegidos por mínimos cuadrados
    Jrot = lambda v: np.array([-v[1], v[0]])
    A = np.array([Jrot(u) for u in U]).T                                       # 2 x n
    th = np.linalg.lstsq(A, U[0], rcond=None)[0]
    best = None
    for s in (1, -1):
        V = [np.array([np.cos(a + s * eps * t), np.sin(a + s * eps * t)]) for a, t in zip(ang, th)]
        T = sum(V)
        alt = sum(prom(f, mpf(ys[l]), h * mpf(float(np.linalg.norm(T - V[l])))) for l in range(n)) / n
        best = alt if best is None else min(best, alt)
    jm = sum(prom(f, mpf(ys[l]), mpf(h)) for l in range(n)) / n
    return best - jm, jm

if __name__ == "__main__":
    fs = {"exp": lambda t: exp(t), "cosh": lambda t: cosh(t), "x^4": lambda t: t ** 4, "(x)_+^3": lambda t: max(t, 0) ** 3,
          "x^2 (control)": lambda t: t * t}
    for n in (3, 4, 5):
        for name, f in fs.items():
            ys = [mpf(1)] + [mpf(0)] * (n - 1) if name != "(x)_+^3" else [mpf(1)] + [mpf(-1)] * (n - 1)
            if name in ("cosh", "x^4"): ys = [mpf(2)] + [mpf(0)] * (n - 1)
            out = []
            for h, eps in ((mpf('0.1'), 0.2), (mpf('0.03'), 0.2), (mpf('0.01'), 0.2)):
                d, jm = delta(f, ys, h, eps, n)
                out.append(f"h={float(h)}: {mp.nstr(d, 5)}")
            print(f"n={n} f={name} y={[float(y) for y in ys]}: alt - JM = " + "; ".join(out), flush=True)
