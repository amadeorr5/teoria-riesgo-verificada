"""exp17: desigualdad tipo Harnack c(a) = min_{a/2 <= a' <= a} v_{a'} / v_a. Si inf_a c(a) = c > 0, el Lema 7
da v_a <= (2^{1+s} C'/c) a^{-1-s}. Se reporta min sobre bloques diádicos [2^k, 2^{k+1})."""
import numpy as np
from exp05_supersolucion import vcoef

n = 2 ** 15
for p in [0.4, 0.45, 0.49, 0.499]:
    t = p * (1 - p)
    v = vcoef(t, n)
    # mínimo móvil por la izquierda: m[a] = min v[a//2 .. a]
    c = np.empty(n)
    from collections import deque
    dq = deque()
    for a in range(n):
        while dq and v[dq[-1]] >= v[a]:
            dq.pop()
        dq.append(a)
        while dq[0] < a // 2:
            dq.popleft()
        c[a] = v[dq[0]] / v[a]
    bloques = [c[2 ** k: 2 ** (k + 1)].min() for k in range(1, 15)]
    print(f"p={p}: min c(a) por bloque diádico k=1..14:", np.round(bloques, 4).tolist())
