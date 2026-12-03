"""exp01: n = 4, F simétrica en {0,1,2} con masas (q, 1−2q, q).
- JM NA no intercambiable: (Y, 2−Y, Y', 2−Y') con Y, Y' ~ F independientes.
- Fibra intercambiable: w1·orb(2,2,0,0) + w2·orb(2,1,1,0) + w3·orb(1,1,1,1),
  con w1/2 + w2/4 = q y w1 + w2 + w3 = 1; se barre w1 en [max(0, 4q−1), 2q].
Coma flotante; tolerancia 1e-12."""
from fractions import Fraction as Fr
import numpy as np
from na import *

ch = ChequeoNA(4, (0, 1, 2))
def par(q):
    F = {0: q, 1: 1 - 2 * q, 2: q}
    ley = {}
    for y, p in F.items():
        for z, r in F.items():
            k = (y, 2 - y, z, 2 - z); ley[k] = ley.get(k, 0) + p * r
    return ley
O1, O2, O3 = [ch.vector(orbita(v)) for v in [(2, 2, 0, 0), (2, 1, 1, 0), (1, 1, 1, 1)]]
for k in range(1, 20):
    q = k / 40
    cp = ch.max_cov(ch.vector(par(q)))
    cs = ch.max_cov(ch.vector(simetrizar(par(Fr(k, 40)))))
    lo, hi = max(0, 4 * q - 1), 2 * q
    ws = np.linspace(lo, hi, 401)
    vals = [ch.max_cov(w * O1 + (4 * q - 2 * w) * O2 + (1 - w - (4 * q - 2 * w)) * O3) for w in ws]
    ok = [w for w, v in zip(ws, vals) if v <= 1e-12]
    print(f"q={k}/40: par maxcov {cp:.3g}; simetrizado {cs:.3g}; w1∈[{lo:.3f},{hi:.3f}]; "
          f"min_w maxcov {min(vals):.3g} en w1={ws[int(np.argmin(vals))]:.4f}; NA: "
          + (f"[{min(ok):.4f},{max(ok):.4f}]" if ok else "NINGUNO"), flush=True)
