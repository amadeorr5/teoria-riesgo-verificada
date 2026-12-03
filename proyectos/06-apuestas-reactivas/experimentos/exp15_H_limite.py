"""exp15: (i) chequeo de la fórmula H_j = V_e V [a(1 - tV) - b(1 - t y V)], con a, b las partes par/impar de pi_j;
(ii) margen min H_j/(E_j V) para j grande (¿tiende a un límite positivo?), t = 1/4 y t = 0.2499.
Convoluciones directas."""
import numpy as np
from exp05_supersolucion import vcoef

def cv(f, g, m):
    return np.convolve(f[:m], g[:m])[:m]

n = 4096
for t in [0.2499, 0.25]:
    v = vcoef(t, 2 * n); ve, vo = v[0::2], v[1::2]
    pi = np.zeros(2 * n); pi[0] = 1.0
    res = []
    for j in range(25):
        W = cv(pi, v, 2 * n); E, O = W[0::2], W[1::2]
        H = cv(E, v, n) - cv(O, v, n)
        if j < 4:
            a, b = pi[0::2], pi[1::2]
            one = np.zeros(n); one[0] = 1.0
            tV = t * v[:n]; ytV = np.concatenate([[0.0], tV[:-1]])
            Hf = cv(cv(ve, v, n), cv(a, one - tV, n) - cv(b, one - ytV, n), n)
            assert np.abs(Hf - H).max() <= 1e-9 * np.abs(cv(E, v, n)).max(), j
        r = H / cv(E, v, n)
        res.append(r[: n // 2].min())
        pi = np.zeros(2 * n); pi[:n] = E
    print(f"t={t}: fórmula OK (j<4); min H_j/(E_jV), j=0..24:", np.round(res, 4), flush=True)
