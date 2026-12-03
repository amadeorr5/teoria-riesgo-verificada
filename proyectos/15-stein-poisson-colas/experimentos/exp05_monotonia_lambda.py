"""exp05: para x = k-1 fijo, ¿alguna normalización G/w es monótona en λ ∈ (0, x]? Si G/w es decreciente,
G(λ) > 0 se reduce al borde λ = x (k = λ+1, λ entero), que es un problema tipo Ramanujan."""
import numpy as np
from mpmath import mp, mpf, gammainc, exp, log, loggamma
mp.dps = 40

def parts(l, x):
    l = mpf(l)
    a = gammainc(x + 1, l, mp.inf, regularized=True); b = gammainc(x + 1, 0, l, regularized=True)
    m = exp(-l + x * log(l) - loggamma(x + 1))
    G = ((x - l) * (x + l) + x) * a * b - l * m * (x * a - l * b)
    return G, a, b, m

cands = {"G/(ab)": lambda G, a, b, m, l, x: G / (a * b),
         "G/(mb)": lambda G, a, b, m, l, x: G / (m * b),
         "G/m^2": lambda G, a, b, m, l, x: G / m ** 2,
         "G/b": lambda G, a, b, m, l, x: G / b,
         "G/(l b)": lambda G, a, b, m, l, x: G / (l * b),
         "G/(l^2 b)": lambda G, a, b, m, l, x: G / (l * l * b),
         "G/(l m b)": lambda G, a, b, m, l, x: G / (l * m * b)}
for nombre, w in cands.items():
    malos = []
    for x in [1, 2, 3, 5, 8, 13, 21, 40]:
        ls = np.linspace(x / 400, x, 400)
        vals = [w(*parts(l, x), mpf(l), x) for l in ls]
        dec = all(vals[i + 1] <= vals[i] for i in range(len(vals) - 1))
        inc = all(vals[i + 1] >= vals[i] for i in range(len(vals) - 1))
        malos.append("dec" if dec else ("inc" if inc else "no"))
    print(f"{nombre:10s}: x=1,2,3,5,8,13,21,40 -> {malos}", flush=True)
