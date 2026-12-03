"""Chequeo numerico independiente del Teorema 6 (INMERSION_INFCONV.md).

Aritmetica entera exacta en unidades U = 1/1600. Omega = [0,1) se discretiza
por las masas que el agente 1 toma de L' y de R' (pasos de 1/400), sin usar
la regla de la mochila: se enumeran todos los repartos F de la grilla. E es
aceptable en x si hay F y x1 (grilla de 1/800, mas el punto x - y0) con
P1(F) <= Lambda1(x1) y P2(E - F) <= Lambda2(x - x1).
Luego rho(c + k 1_E) = inf((S_E cap [c, c+k)) u {c+k}) (Lema 7), en grilla de x.
"""
import numpy as np

U = 1600                      # unidades por 1
D, M = 16, 560                # delta = 1/100, M = 7/20
Y0, DIP = -360, 180           # y0 = -9/40, Lambda2(y0) = 9/80

def lam1(y):
    return np.clip(-y, D, M)

def lam2(y):
    v = np.clip(-y, D, M)
    return np.where(y == Y0, DIP, v)

def aceptable(l, r, x):
    """l, r en unidades; x en unidades. Devuelve (bool, mejor holgura)."""
    fL = np.arange(0, l + 1, 4)[:, None, None]
    fR = np.arange(0, r + 1, 4)[None, :, None]
    x1 = np.arange(-800, 161, 2)
    x1 = np.unique(np.concatenate([x1, [x - Y0]]))[None, None, :]
    p1F = fL + fR                                   # P1(F)
    p2rest = (l - fL) // 2 + 3 * (r - fR) // 2       # P2(E \ F), exacto (pasos pares)
    ok = (p1F <= lam1(x1)) & (p2rest <= lam2(x - x1))
    return bool(ok.any())

def rho(l, r, c, k):
    for x in range(c, c + k, 2):
        if aceptable(l, r, x):
            return x
    return c + k

out = []
for a_frac in [(-19, 40), (-1, 2)]:            # a = -0.475 y a = -0.5
    a = a_frac[0] * U // a_frac[1]
    C = (640, -a - 320)                        # v = 1/5 -> l = 2/5
    O = (720, -a - 360)                        # v = 9/40 -> l = 9/20
    out.append(f"a = {a/U}: C_a (l, r) = {C[0]/U, C[1]/U}, O_a = {O[0]/U, O[1]/U}")
    for nombre, (l, r) in [("C_a", C), ("O_a", O)]:
        acc = {dx: aceptable(l, r, a + dx) for dx in (-2, 0, 2)}
        out.append(f"  {nombre}: aceptable en a-1/800, a, a+1/800: {acc[-2]}, {acc[0]}, {acc[2]}")
        k = 40
        for c in (a - 40, a):
            out.append(f"  {nombre}: rho({c/U} + {k/U}*1_E) = {rho(l, r, c, k)/U}")
    # Omega nunca aceptable (l = 1/2 completo, r = 1/2 completo), en algunos x
    out.append(f"  Omega aceptable en algun x de [-1, 0.1]: {any(aceptable(800, 800, x) for x in range(-1600, 161, 40))}")
print("\n".join(out))
