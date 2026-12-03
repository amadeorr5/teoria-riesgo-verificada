r"""Intento 65c (bis): ¿cómo son los cuerpos de las mínimas JHW por cuantiles (exp93)?  Para cada familia con cola, toma
el primer t que funciona en exp93 y mira las piezas de cuerpo: anchos, si son no crecientes (o tienen el primer átomo
cortado por debajo del siguiente) y si cumplen la condición de media (W) de Wang–Wang/D_L, con s = c - Σ a_i.
Uso: exp94_cuerpos_jhw.py L n N semilla"""
import sys, random
from fractions import Fraction as Fr
from exp85_L4_lp import pmf_dec, T
from exp93_jhw_cuantil import analizar, pieza
L, n, N, sem = map(int, sys.argv[1:5]); rnd = random.Random(sem); vistos = 0; cnt = {}
while vistos < N:
    margs = []
    for _ in range(n):
        m = pmf_dec(rnd, L, 12); lam = Fr(rnd.randint(1, 4), 4)
        margs.append([lam * x + (1 - lam) * (1 if v == 0 else 0) for v, x in enumerate(m)])
    if not T(margs) > 1: continue
    vistos += 1; res, info = analizar(margs)
    if not res.startswith("jhw"): cnt[res] = cnt.get(res, 0) + 1; continue
    c, t = info[0], [Fr(x) for x in info[1]]; cp = sum(t)
    cu = [pieza(margs[i], cp - t[i], 1 - t[i]) for i in range(n)]
    a = [next(v for v, w in enumerate(q) if w > 0) for q in cu]; b = [max(v for v, w in enumerate(q) if w > 0) for q in cu]
    q = [[w / (1 - cp) for w in x[a[i]:b[i] + 1]] for i, x in enumerate(cu)]
    mono = all(all(qi[v] >= qi[v + 1] for v in range(len(qi) - 1)) for qi in q)
    mu = sum(sum(v * w for v, w in enumerate(qi)) for qi in q); s = c - sum(a)
    W = mu >= max(b[i] - a[i] for i in range(n))
    clave = "%s mono=%s W=%s anchos<=c:%s" % (res, mono, W, all(b[i] - a[i] <= c for i in range(n)))
    cnt[clave] = cnt.get(clave, 0) + 1
    if not W: print("sin (W): c=%d s=%d mu_cuerpo=%.3f anchos=%s" % (c, s, float(mu), [b[i] - a[i] for i in range(n)]), [[str(x) for x in qi] for qi in q], flush=True)
print("L=%d n=%d, %d familias:" % (L, n, vistos), flush=True)
for k, v in sorted(cnt.items()): print("  ", k, v, flush=True)
