"""exp18: H_0 = V_e V (1 - tV) y su forma combinatoria H_0(a) = (v_{2a+1} - v_{2a+2}) / t.
Condición suficiente por bloques: con z = t^2 y V(y)^2, V_e = 1/(1-z) = (1+...+z^{k-1})/(1-z^k), así que
alcanza con Q_k = (1 + z + ... + z^{k-1}) V (1 - tV) >= 0 coef. a coef. Se busca el menor k (rango a < n)."""
import numpy as np
from exp05_supersolucion import vcoef

n = 8192
for t in [0.2, 0.24, 0.249, 0.25]:
    v = vcoef(t, 2 * n + 4)
    ve = v[0::2][:n]
    W = v[:n] - t * np.convolve(v[:n], v[:n])[:n]
    H0 = np.convolve(ve, W)[:n]
    comb = (v[1:2 * n:2] - v[2:2 * n + 1:2])[:n] / t
    err = np.abs(H0 - comb).max() / np.abs(comb).max()
    z = np.zeros(n); z[1:] = t * t * np.convolve(v[:n], v[:n])[:n - 1]
    S = np.zeros(n); S[0] = 1.0; zp = S.copy(); k_ok = None
    for k in range(1, 12):
        Q = np.convolve(S, W)[:n]
        if Q.min() >= 0:
            k_ok = k; break
        zp = np.convolve(zp, z)[:n]; S = S + zp
    print(f"t={t}: err identidad combinatoria {err:.1e}; min (v_(2m+1)-v_(2m+2))/v_(2m+1) = {((v[1:2*n:2]-v[2:2*n+1:2])/v[1:2*n:2]).min():.4f}; "
          f"menor k con Q_k >= 0 (a<{n}): {k_ok}", flush=True)
