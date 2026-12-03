r"""Intento 65b: forma JHW "por cuantiles" (umbrales en el nivel uniforme, no en el valor), en el retículo.

exp91 pedía umbrales en VALORES (b_i <= x_i <= a_i en el cuerpo, x_i >= a_i el grande, x_j <= b_j los chicos) y fallaba
en 8 de 500 familias.  En el retículo los átomos se parten: la versión natural usa los cuantiles.  Con X_i = F_i^{-1}(V_i):
  cola   = {exactamente un i con V_i > 1 - t_i  (grande), y V_j < c' - t_j para los demás (chicos)},  c' = Σ t_i;
  cuerpo = {c' - t_i <= V_i <= 1 - t_i para todo i},  con S en {c, c+1}.
Para t dado, cada pmf se parte en tres piezas (chica: cuantiles [0, c'-t_i]; cuerpo; grande: [1-t_i, 1]) y se pide, por LP:
  β (cuerpo, S en {c,c+1}) con marginales = piezas de cuerpo;  τ_i (cola con grande i, S >= c+2) con marginal i = pieza
  grande de i y Σ_{i != j} (marginal j de τ_i) = pieza chica de j;  y β + Σ τ_i con E(S-k)_+ = φ_k para todo k.
Los t candidatos salen de los maximizadores EXACTOS de la cota ψ_{c+1} (exp92) con Σ p = c' : es lo que fuerza la igualdad
φ_{c+1} = ψ_{c+1} en cualquier acoplamiento mínimo (ver JHW_discreto.md §2).
Uso: exp93_jhw_cuantil.py archivo   (líneas "NO JHW c=.. mu=.. [[...],...]" de exp91)  |  exp93_jhw_cuantil.py azar L n N semilla"""
import sys, ast, itertools, random
from fractions import Fraction as Fr
import numpy as np
from scipy import optimize
from lp_comun import armar, mk_todos
from exp92_cota_jhw import top, bot

def vertices(margs):
    """(Γ, c, p) en los vértices del arreglo de quiebres (como exp92.candidatos, pero guardando p)."""
    n = len(margs)
    colas = [sorted(set(sum(m[v:], Fr(0)) for v in range(len(m) + 1))) for m in margs]
    cums = [sorted(set(sum(m[:v], Fr(0)) for v in range(len(m) + 1))) for m in margs]
    op = [[("t", t) for t in colas[i]] + [("b", b) for b in cums[i]] for i in range(n)]
    out = {}
    def agregar(p, c):
        if 0 <= c <= 1 and all(0 <= x <= c for x in p):
            out[(tuple(p), c)] = sum(top(margs[i], p[i]) + bot(margs[i], c - p[i]) for i in range(n))
    for el in itertools.product(*op):
        nb = sum(e[0] == "b" for e in el)
        if nb == 1: continue
        c = (sum((e[1] for e in el if e[0] == "t"), Fr(0)) - sum((e[1] for e in el if e[0] == "b"), Fr(0))) / (1 - nb)
        agregar([e[1] if e[0] == "t" else c - e[1] for e in el], c)
    cs = {Fr(1)} | {t for col in colas for t in col} | {b for cu in cums for b in cu}
    for c in cs:
        if c <= 0: continue
        for libre in range(n):
            for el in itertools.product(*[op[i] for i in range(n) if i != libre]):
                p, it = [], iter(el)
                for i in range(n):
                    if i == libre: p.append(None)
                    else: e = next(it); p.append(e[1] if e[0] == "t" else c - e[1])
                p[libre] = c - sum(x for x in p if x is not None)
                agregar(p, c)
    return [(g, c, p) for (p, c), g in out.items()]

def pieza(m, lo, hi):
    """masa de F^{-1}(V) con V en [lo, hi], por valor."""
    out, acc = [], Fr(0)
    for v, w in enumerate(m):
        a, b = acc, acc + w; acc = b
        out.append(max(Fr(0), min(b, hi) - max(a, lo)))
    return out

def prueba_t(margs, c, t, mk, estricta=True):
    n = len(margs); cp = sum(t); M = [len(m) for m in margs]
    chica = [pieza(margs[i], Fr(0), cp - t[i]) for i in range(n)]
    cuerpo = [pieza(margs[i], cp - t[i], 1 - t[i]) for i in range(n)]
    grande = [pieza(margs[i], 1 - t[i], Fr(1)) for i in range(n)]
    pts = list(itertools.product(*[range(x) for x in M])); S = [sum(x) for x in pts]
    lo_cola = c + 2 if estricta else c + 1
    var = [("b", x, s) for x, s in zip(pts, S) if s in (c, c + 1)]
    for i in range(n):
        if t[i] > 0: var += [("t%d" % i, x, s) for x, s in zip(pts, S) if s >= lo_cola]
    filas, rhs = [], []
    for i in range(n):
        for v in range(M[i]):
            filas.append([1.0 if (tp == "b" and x[i] == v) else 0.0 for tp, x, s in var]); rhs.append(float(cuerpo[i][v]))
            filas.append([1.0 if (tp == "t%d" % i and x[i] == v) else 0.0 for tp, x, s in var]); rhs.append(float(grande[i][v]))
            filas.append([1.0 if (tp.startswith("t") and tp != "t%d" % i and x[i] == v) else 0.0 for tp, x, s in var]); rhs.append(float(chica[i][v]))
    for k, val in mk.items():
        filas.append([float(max(s - k, 0)) for tp, x, s in var]); rhs.append(val)
    r = optimize.linprog(np.zeros(len(var)), A_eq=np.array(filas), b_eq=np.array(rhs), bounds=(0, None), method="highs")
    return r.status == 0

def analizar(margs):
    pts, S, A, b = armar(margs); mk = mk_todos(margs, A, b, S)
    def fact(ok):
        idx = [j for j in range(len(pts)) if ok[j]]
        Aeq = [A[:, idx]] + [np.maximum(S[idx] - k, 0).astype(float)[None, :] for k in mk]
        beq = [b] + [np.array([v]) for v in mk.values()]
        return optimize.linprog(np.zeros(len(idx)), A_eq=np.vstack(Aeq), b_eq=np.concatenate(beq), bounds=(0, None), method="highs").status == 0
    if not fact([True] * len(pts)): return "sin_minimo", None
    c = 0
    while fact([s >= c + 1 for s in S]): c += 1
    if fact([s in (c, c + 1) for s in S]): return "sin_cola", c
    V = vertices(margs); k = c + 1
    best = max([Fr(0)] + [g - k * cc for g, cc, p in V])
    cands = sorted({tuple(p) for g, cc, p in V if g - k * cc == best and cc > 0}, key=lambda p: sum(p))
    for t in cands:
        if prueba_t(margs, c, list(t), mk, True): return "jhw_cuantil", (c, [str(x) for x in t])
    for t in cands:
        if prueba_t(margs, c, list(t), mk, False): return "jhw_cuantil_debil", (c, [str(x) for x in t])
    return "NO", (c, len(cands))

if __name__ == "__main__":
    if sys.argv[1] == "azar":
        from exp85_L4_lp import pmf_dec, T
        L, n, N, sem = map(int, sys.argv[2:6]); rnd = random.Random(sem); cnt = {}; vistos = 0
        while vistos < N:
            margs = []
            for _ in range(n):
                m = pmf_dec(rnd, L, 12); lam = Fr(rnd.randint(1, 4), 4)
                margs.append([lam * x + (1 - lam) * (1 if v == 0 else 0) for v, x in enumerate(m)])
            if not T(margs) > 1: continue
            vistos += 1; res, info = analizar(margs); cnt[res] = cnt.get(res, 0) + 1
            if res in ("NO", "sin_minimo", "jhw_cuantil_debil"): print(res, info, [[str(p) for p in m] for m in margs], flush=True)
        print("azar L=%d n=%d: %d familias con T>1: %s" % (L, n, vistos, cnt), flush=True)
    else:
        for linea in open(sys.argv[1], encoding="utf-8"):
            if "[[" not in linea: continue
            margs = [[Fr(x) for x in m] for m in ast.literal_eval(linea[linea.index("[["):].strip())]
            res, info = analizar(margs)
            print(res, info, linea[linea.index("[["):].strip(), flush=True)
