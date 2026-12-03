"""car04: control numérico de la construcción del Teorema D (2 <= k <= n-1).
Dos centros: el cúmulo 1 en x1 y los cúmulos 2..n en x2. F = (1/n)[Unif[x1-h,x1+h] + (n-1) Unif[x2-h,x2+h]].
Acoplamiento: X_i = x_sigma(i) + h<u_sigma(i), xi>, xi uniforme en S^2, sigma permutación uniforme; u_2..u_n unitarios en el plano
con suma w de largo r, y u_1 = -w/|w|. Con r = 1 es una JM (y toda JM tiene el mismo término de segundo orden).
Valor exacto: promedio sobre k-subconjuntos K' de cúmulos del promedio de f en [s - h|sum_K' u|, s + h|sum_K' u|], s = sum_K' x."""
import itertools, math
import numpy as np
from mpmath import mp, quad, mpf, exp, cosh
mp.dps = 25

def vectores(n, r):
    m = n - 1
    if m % 2 == 0:
        c = r / m; th = math.acos(max(-1, min(1, c)))
        us = [np.array([math.cos(th), s * math.sin(th)]) for _ in range(m // 2) for s in (1, -1)]
    else:
        c = (r - 1) / (m - 1); th = math.acos(max(-1, min(1, c)))
        us = [np.array([1.0, 0.0])] + [np.array([math.cos(th), s * math.sin(th)]) for _ in range((m - 1) // 2) for s in (1, -1)]
    w = sum(us)
    assert abs(np.linalg.norm(w) - r) < 1e-12
    return [-w / np.linalg.norm(w)] + us

def valor(f, n, k, x, h, r):
    U = vectores(n, r); tot = mpf(0); cnt = 0
    for K in itertools.combinations(range(n), k):
        s = mpf(sum(x[i] for i in K)); rad = h * mpf(float(np.linalg.norm(sum(U[i] for i in K))))
        tot += f(s) if rad < mpf(10) ** -20 else quad(f, [s - rad, s + rad]) / (2 * rad); cnt += 1
    return tot / cnt

if __name__ == "__main__":
    fs = {"exp": lambda t: exp(t), "cosh": lambda t: cosh(t), "x^4": lambda t: t ** 4, "(x)_+^3": lambda t: max(t, 0) ** 3, "x^2 (control)": lambda t: t * t}
    for n, k in ((3, 2), (4, 2), (4, 3), (5, 2), (5, 3), (6, 3)):
        for name, f in fs.items():
            a, b = 1.0, 0.0                      # A = f''(a) en x1+(k-1)x2, B = f''(b) en k x2
            if name == "(x)_+^3": a, b = 1.0, -1.0
            x2 = b / k; x1 = a - (k - 1) * x2
            x = [x1] + [x2] * (n - 1)
            res = []
            for h in (mpf('0.05'), mpf('0.01')):
                jm = valor(f, n, k, x, h, 1.0)
                mejor = min(valor(f, n, k, x, h, r) for r in [0.6, 0.8, 0.9, 1.1, 1.2, 1.3, 1.5, 1.8])
                res.append(f"h={float(h)}: {mp.nstr(mejor - jm, 5)}")
            print(f"n={n} k={k} f={name}: min_r alt - JM = " + "; ".join(res), flush=True)
