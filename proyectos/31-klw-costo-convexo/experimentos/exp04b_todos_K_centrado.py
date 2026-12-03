"""exp04b: M = todo 2^[n] con F centrada (soporte con negativos) y f no monótona; también exponenciales racionales.
Si F >= 0 y f es creciente, la JM es trivialmente óptima con M = todo: S_K <= S_[n] = c, así que E f(S_K) <= f(c) <= E f(S_[n]) para todo acoplamiento."""
import numpy as np
from exp04_todos_K import lp
fams = [(f"(x-{t})_+", (lambda t: lambda x: max(0.0, x - t))(t)) for t in np.arange(-4, 4.5, 0.5)]
fams += [(f"|x-{t}|", (lambda t: lambda x: abs(x - t))(t)) for t in np.arange(-3, 3.5, 0.5)]
fams += [(f"exp({t}x)", (lambda t: lambda x: float(np.exp(t * x)))(t)) for t in (-1, -0.5, 0.5, 1, 2)]
fams += [("2^x", lambda x: 2.0 ** x), ("3^x", lambda x: 3.0 ** x), ("x^4", lambda x: x ** 4), ("(x)_+^3", lambda x: max(0, x) ** 3)]
casos = [(3, [-1, 0, 1], [1/3] * 3), (3, [-2, -1, 0, 1, 2], [.2] * 5), (4, [-1.5, -.5, .5, 1.5], [.25] * 4), (4, [-1, 0, 1], [1/3] * 3),
         (3, [-1, 0, 2], [1/3] * 3), (5, [-1, 0, 1], [0.2, 0.6, 0.2]), (4, [0, 1, 2, 3], [.25] * 4)]
for n, vals, p in casos:
    c = n * sum(a * b for a, b in zip(vals, p))
    for KSname, KS in (("todos los K", list(range(1, n + 1))),) + tuple((f"|K|={k}", [k]) for k in range(2, n)):
        gaps = []
        for name, f in fams:
            a = lp(n, vals, p, f, KS, False, c); b = lp(n, vals, p, f, KS, True, c)
            if b - a > 1e-7 * max(1, abs(b)): gaps.append(f"{name}: {a:.6f} < {b:.6f}")
        print(f"n={n} soporte={vals} {KSname}: {len(gaps)} brechas de {len(fams)}" + ("" if not gaps else "  ->  " + "; ".join(gaps)), flush=True)
