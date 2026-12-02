"""exp05: operadores de arriba hacia abajo.
N(z) = (T_{b_{K-1}} ... T_{b_0} w)(1), T_b f(c) = sum_{a<=c} v_a f(2(c-a)+b), w(c) = v_c.
h = lim T_0^K w (h(0) = 1, h(1) = g). Si T_1 h <= h, entonces h es supersolución y N(z) <= g para todo z >= 1.
Aquí: h aproximada (truncación c <= C, por debajo) y chequeo numérico de T_1 h <= h."""
import sys
import numpy as np

def vcoef(t, n):
    v = np.zeros(n); v[0] = 1.0
    for a in range(1, n):
        m = a - 1
        i = np.arange(0, m // 2 + 1)
        v[a] = t * np.dot(v[i], v[m - 2 * i])
    return v

def ops(t, C):
    v = vcoef(t, C + 1)
    def T(f, b):
        out = np.zeros(C + 1)
        for c in range(C + 1):
            a = np.arange(0, c + 1)
            idx = 2 * (c - a) + b
            ok = idx <= C
            out[c] = np.dot(v[a[ok]], f[idx[ok]])
        return out
    return v, T

if __name__ == "__main__":
    C = int(sys.argv[1]) if len(sys.argv) > 1 else 600
    for t in [0.15, 0.2, 0.24, 0.249]:
        v, T = ops(t, C)
        h = v.copy()
        for it in range(400):
            hn = T(h, 0)
            if np.max(np.abs(hn - h)) < 1e-14: break
            h = hn
        r = T(h, 1)
        c_lim = C // 4
        dif = (r - h)[: c_lim]
        print(f"t={t}: g~h(1)={h[1]:.6f}, h(0)={h[0]:.3f}, max_(c<{c_lim}) [T1 h - h](c) = {dif.max():.3e} en c={int(dif.argmax())}; "
              f"h(2..6)={np.round(h[2:7],4)}, T1h(1..4)={np.round(r[1:5],4)}")
