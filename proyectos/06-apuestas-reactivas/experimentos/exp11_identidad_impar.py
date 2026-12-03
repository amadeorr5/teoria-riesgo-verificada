"""exp11: identidad N(z+1) = t sum_i v_i N(z-2i) para z par (de V_o = t V V_e), y la desigualdad
suficiente para la Conjetura B con j = 0:  M(y) := t sum_i v_i N(y-i) <= N(y) para todo y >= 0."""
import numpy as np
from exp04_cota_popcount import Nser, Vser, mul

K = 15
n = 2 ** K
for t in [0.1, 0.2, 0.24, 0.249, 0.25]:
    N = Nser(t, K); V = Vser(t, n)
    err = 0.0
    for z in range(0, 400, 2):
        rhs = t * sum(V[i] * N[z - 2 * i] for i in range(z // 2 + 1))
        err = max(err, abs(N[z + 1] - rhs) / N[z + 1])
    M = t * mul(V, N, n)
    r = M / N
    print(f"t={t}: error rel. identidad (z<400) = {err:.1e}; max_y M(y)/N(y) = {r.max():.5f} en y={int(r.argmax())} ({bin(int(r.argmax()))})")
