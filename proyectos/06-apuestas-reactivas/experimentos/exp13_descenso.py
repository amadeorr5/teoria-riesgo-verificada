"""exp13: reformulación de la Conjetura B_j.
pi_0 = 1, R_j = pi_j V = E_j(x^2) + x O_j(x^2), pi_{j+1} = E_j. Como P = V P(x^2):
   N(2^{j+1} w) = (E_j P)(w),   N(2^{j+1} w + 2^j) = (O_j P)(w).
Por lo tanto B_j  <=>  D_j P >= 0 coeficiente a coeficiente, con D_j = E_j - O_j.
Descenso: G P = (G V) P(x^2), así que G P >= 0 si las partes par e impar de G V son >= 0 coef. a coef.
Acá se mira el primer nivel: H_j = D_j V, partes par/impar, en todo el rango calculado."""
import numpy as np
from exp04_cota_popcount import Nser, Vser, mul

K = 16; n = 2 ** K
for t in [0.1, 0.2, 0.24, 0.249, 0.25]:
    V = Vser(t, n); N = Nser(t, K)
    pi = np.zeros(n); pi[0] = 1.0
    for j in range(5):
        W = mul(pi, V, n); E, O = W[0::2], W[1::2]
        m = len(E); D = E - O
        lhs = mul(D, N[:m], m)
        w = np.arange(0, min(m, n >> (j + 1)))
        dif = N[(w << (j + 1))] - N[(w << (j + 1)) + (1 << j)]
        err = np.abs(lhs[w] - dif).max() / N[w << (j + 1)].max()
        H = mul(D, V[:m], m); He, Ho = H[0::2], H[1::2]
        mh = m // 4  # zona sin efecto de truncamiento
        print(f"t={t} j={j}: err ident {err:.1e}; min D_jP/N(2^(j+1)w) = {(lhs[w] / N[w << (j + 1)]).min():.4f}; "
              f"D_j<0 en {int((D[:mh] < 0).sum())}/{mh}; H par<0 en {int((He[:mh//2] < 0).sum())}, H impar<0 en {int((Ho[:mh//2] < 0).sum())}"
              f" (min rel {min((He[:mh//2]/np.abs(W[0:mh:2][:mh//2]+1e-300)).min(), 0):.2e})")
        pi = E
