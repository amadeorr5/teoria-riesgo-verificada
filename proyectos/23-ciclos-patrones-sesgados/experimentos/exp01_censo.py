import sys, time
import numpy as np
from carrera import Familia, todos, ciclos

Lmax = int(sys.argv[1]); T0 = int(sys.argv[2])
ps = [float(x) for x in sys.argv[3].split(",")] if len(sys.argv) > 3 else None
pats = todos(Lmax)
F = Familia(pats)
s = lambda t: "".join(map(str, t))
if ps is None:
    ps = np.round(np.arange(0.5025, 0.9, 0.0025), 6)
t0 = time.time()
for p in ps:
    M = F.win(p, T0)
    err = np.abs(M + M.T - 1).max()
    cnt, cyc = ciclos(M)
    ej = "; ".join(f"{s(pats[i])}>{s(pats[j])}>{s(pats[k])}" for i, j, k in cyc[:3])
    print(f"p={p:.4f} err={err:.1e} ciclos={int(cnt)} {ej}", flush=True)
print("tiempo", time.time() - t0)
