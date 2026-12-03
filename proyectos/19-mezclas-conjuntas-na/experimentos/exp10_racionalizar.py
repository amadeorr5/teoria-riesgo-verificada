"""exp10: racionaliza un candidato en coma flotante (n = 4, JM) y lo certifica exacto.
uso: exp10_racionalizar.py archivo.npy vals c denominador"""
import sys, numpy as np, itertools
from fractions import Fraction as Fr
from certificar_n4 import certificar, simetrizar4

f = sys.argv[1]; vals = tuple(int(v) for v in sys.argv[2].split(',')); c = int(sys.argv[3]); D = int(sys.argv[4])
p = np.load(f)
pts = [x for x in itertools.product(vals, repeat=4) if c < 0 or sum(x) == c]
sop = [i for i, w in enumerate(p) if w > 1e-7]
q = {pts[i]: Fr(round(p[i] * D), D) for i in sop}
# corrección exacta de norma mínima para: masa 1 y marginales iguales
filas = [[Fr(1)] * len(sop)] + [[Fr((pts[i][j] == v) - (pts[i][0] == v)) for i in sop] for j in range(1, 4) for v in vals[:-1]]
qv = [q[pts[i]] for i in sop]
r = [Fr(1) - sum(qv)] + [-sum(a * b for a, b in zip(fila, qv)) for fila in filas[1:]]
# resolver (F F^T) y = r por eliminación gaussiana exacta (con filas redundantes)
m = len(filas); M = [[sum(a * b for a, b in zip(filas[i], filas[j])) for j in range(m)] + [r[i]] for i in range(m)]
piv = []; row = 0
for col in range(m):
    k = next((i for i in range(row, m) if M[i][col] != 0), None)
    if k is None: continue
    M[row], M[k] = M[k], M[row]
    for i in range(m):
        if i != row and M[i][col] != 0:
            fct = M[i][col] / M[row][col]; M[i] = [a - fct * b for a, b in zip(M[i], M[row])]
    piv.append(col); row += 1
y = [Fr(0)] * m
for i, col in enumerate(piv): y[col] = M[i][m] / M[i][col]
d = [sum(filas[k][j] * y[k] for k in range(m)) for j in range(len(sop))]
ley = {pts[i]: qv[j] + d[j] for j, i in enumerate(sop)}
assert min(ley.values()) > 0 and sum(ley.values()) == 1
marg = [{v: sum(w for x, w in ley.items() if x[j] == v) for v in vals} for j in range(4)]
assert all(mj == marg[0] for mj in marg)
with open(f.replace('.npy', '_ley_exacta.txt'), 'w', encoding='utf-8') as fh:
    fh.write("# ley exacta de X (n = 4): vector y probabilidad racional" + chr(10))
    for x in sorted(ley): fh.write(f"{x} {ley[x]}" + chr(10))
print("soporte:", len(ley), " marginal:", {v: str(w) for v, w in marg[0].items()})
cX, tX = certificar(ley, vals); print("X: máx cov exacto =", cX, f"({float(cX):.3g})")
cS, tS = certificar(simetrizar4(ley), vals); print("X^Π: máx cov exacto =", cS, f"({float(cS):.3g})")
print("testigo X^Π:", tS[0], tS[1], tS[2]); print("  U =", sorted(tS[3])); print("  V =", sorted(tS[4]))
if cX > 0: print("testigo de la violación en X:", tX[:3])
