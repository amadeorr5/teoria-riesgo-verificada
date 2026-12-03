# exp07 (2026-12-03): condiciones del certificado del inf (Teorema 3) en una grilla de (alpha, beta), beta < 1.
# Rama mixta: c con ubar_-(c) in (0,1); se chequea c > y_a, c >= y_b - 1, contiguidad, M_- monotona, cubre (2, 2e^{c1}).
# Rama u=1: c in [c1, y_b): Gamma(c) = e^c (kappa - r) + r' (2e^c - 2 - c) >= 0 (equivale a psi(0) >= 0).
import numpy as np
def yq(u): return -np.log1p(-u)
def run():
    malos = 0; n = 0; peor_gamma = np.inf
    for a in np.linspace(0.0, 0.98, 50):
        for b in np.linspace(a + 0.01, 0.999, 40):
            if b >= 0.9995 or b <= a: continue
            ya, yb = yq(a), yq(b)
            k = ((1 - a) * (1 + ya) - (1 - b) * (1 + yb)) / (b - a)
            c = np.linspace(ya + 1e-7, yb - 1e-7, 6001)
            E = np.exp(c)
            r = (1 - (1 - b) * (yb - c + 1) * E) / (b - a)
            rp = -(1 - b) * E * (yb - c) / (b - a)
            D, Dp = k - r, -rp
            N = c * Dp - D; Den = D * (E - 1) - 2 * Dp * (E - 1 - c)
            ub = N / Den
            ok = (ub > 0) & (ub < 1) & (Den > 0)
            n += 1
            if not ok.any(): malos += 1; print('sin rama', a, b); continue
            idx = np.where(ok)[0]
            cont = np.all(np.diff(idx) == 1)
            cb = c[idx]; u = ub[idx]
            M = 2 + 2 * cb * u + 2 * u * u * (np.exp(cb) - 1 - cb)
            mono = np.all(np.diff(M) < 0)
            c1 = cb[0]
            i0 = idx[0]
            # extremo izquierdo: ubar = 1 <=> Den - N = 0; debe haber cambio de signo de Den - N entre c[i0-1] y c[i0]
            dn = Den - N
            borde = i0 > 0 and dn[i0 - 1] <= 0 < dn[i0]
            cond = cont and mono and c1 >= yb - 1 - 1e-9 and M[-1] < 2.05 and borde  # M -> 2 en c0 (tolerancia por la grilla)
            G = E * (k - r) + rp * (2 * E - 2 - c)
            g1 = G[c >= c1].min() * np.exp(-c1)
            peor_gamma = min(peor_gamma, g1)
            if not cond or g1 < -1e-9:
                malos += 1
                print(f"falla a={a:.3f} b={b:.3f}: contigua={cont} monotona={mono} c1={c1:.4f} y_b-1={yb-1:.4f} Mfin={M[-1]:.4f} Gamma_min={g1:.2e}")
    print(f"pares (alpha,beta): {n}; fallas: {malos}; min Gamma e^-c1 en la rama u=1: {peor_gamma:.3e}")
run()

# alpha = 0 (y_a = 0): no hay rama mixta; se chequea Gamma >= 0 en (0, y_b), es decir regimen u = 1 desde m2 = 2.
def alfa0():
    peor = np.inf
    for b in np.linspace(0.01, 0.999, 400):
        yb = yq(b); k = (1 - (1 - b) * (1 + yb)) / b
        c = np.linspace(1e-6, yb - 1e-9, 4001); E = np.exp(c)
        r = (1 - (1 - b) * (yb - c + 1) * E) / b; rp = -(1 - b) * E * (yb - c) / b
        G = (E * (k - r) + rp * (2 * E - 2 - c)) * np.exp(-c)
        peor = min(peor, (G / c**2).min())
    print(f"alpha = 0: min de Gamma(c) e^-c / c^2 en (0, y_b), 400 valores de beta: {peor:.3e} (>= 0: regimen u = 1 en todo 2 < m2 < 2/(1-beta))")
alfa0()
