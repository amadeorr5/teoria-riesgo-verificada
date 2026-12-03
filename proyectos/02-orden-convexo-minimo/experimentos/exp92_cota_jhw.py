r"""Intento 64b: cota inferior de cuantiles a la Jakobsons–Han–Wang, en el retículo, calculada EXACTA en Q.

Para cualquier acoplamiento, cualquier c en [0,1] y cualquier p con Σ p_i = c, 0 <= p_i <= c:
    ∫_{1-c}^1 F_S^{-1}  >=  Γ(p, c) := Σ_i [ Top_i(p_i) + Bot_i(c - p_i) ],
    Top_i(q) = ∫_{1-q}^1 F_i^{-1},   Bot_i(q) = ∫_0^q F_i^{-1}.
(A = unión de eventos "top p_i" de cada X_i, agrandada hasta probabilidad c; E[S 1_A] <= ∫_{1-c}^1 F_S^{-1};
 E[X_i 1_{top}] = Top_i(p_i); E[X_i 1_{A \ top}] >= Bot_i(c - p_i).)  Como E(S-k)_+ = sup_c (∫_{1-c}^1 F_S^{-1} - k c):
    φ_k  >=  ψ_k := sup_{c, p} [ Γ(p, c) - k c ].
Γ - kc es lineal a trozos en (p, c); el sup está en un vértice del arreglo de quiebres: cada p_i en un quiebre de
Top_i (p_i = cola F̄_i(v)) o de Bot_i (c - p_i = F_i(v)), o en un borde (0, c); con Σ p = c.  Se enumeran.
Uso: exp92_cota_jhw.py azar|sube|gen L n N semilla | contra   (contra: contraejemplos de exp90; sube: ascenso sobre φ_k - ψ_k; gen: control con pmf cualesquiera)"""
import sys, random, itertools
from fractions import Fraction as Fr
import numpy as np
from scipy import optimize
from lp_comun import armar

def top(m, q):   # ∫_{1-q}^1 F^{-1}: masa q tomada desde arriba
    tot, r = Fr(0), q
    for v in range(len(m) - 1, -1, -1):
        t = min(r, m[v]); tot += t * v; r -= t
        if r == 0: break
    return tot
def bot(m, q):   # ∫_0^q F^{-1}
    tot, r = Fr(0), q
    for v in range(len(m)):
        t = min(r, m[v]); tot += t * v; r -= t
        if r == 0: break
    return tot

_cache = {}
def psi(margs, k):
    clave = tuple(tuple(m) for m in margs)
    if clave not in _cache: _cache[clave] = candidatos(margs)
    return max([Fr(0)] + [g - k * c for g, c in _cache[clave]])

def candidatos(margs):
    """Pares (Γ(p,c), c) en todos los vértices del arreglo (se calculan una vez y sirven para todo k)."""
    n = len(margs); vistos = set(); out = []
    colas = [sorted(set(sum(m[v:], Fr(0)) for v in range(len(m) + 1))) for m in margs]     # F̄(v-) : quiebres de Top
    cums = [sorted(set(sum(m[:v], Fr(0)) for v in range(len(m) + 1))) for m in margs]      # F(v-) : quiebres de Bot
    opciones = [[("t", t) for t in colas[i]] + [("b", b) for b in cums[i]] for i in range(n)]
    for elec in itertools.product(*opciones):
        # Σ p_i = c, con p_i = t_i (tipo t) o p_i = c - b_i (tipo b):  c (1 - #b) = Σ t - Σ b
        nb = sum(1 for e in elec if e[0] == "b")
        st = sum((e[1] for e in elec if e[0] == "t"), Fr(0)); sb = sum((e[1] for e in elec if e[0] == "b"), Fr(0))
        if nb == 1:
            continue          # degenerado: c libre; lo cubre la enumeración con c en un borde (abajo)
        c = (st - sb) / (1 - nb)
        cand = [c]
        for c in cand:
            if not (0 <= c <= 1): continue
            p = [e[1] if e[0] == "t" else c - e[1] for e in elec]
            if any(not (0 <= x <= c) for x in p): continue
            if (tuple(p), c) not in vistos:
                vistos.add((tuple(p), c)); out.append((sum(top(margs[i], p[i]) + bot(margs[i], c - p[i]) for i in range(n)), c))
    # vértices con un p_i libre y c en un quiebre "global": c = 1, o c igual a algún t / b combinado
    cs = {Fr(1)} | {t for col in colas for t in col} | {b for cu in cums for b in cu}
    for c in cs:
        if not (0 < c <= 1): continue
        for libre in range(n):
            otras = [opciones[i] for i in range(n) if i != libre]
            for elec in itertools.product(*otras):
                p = []; it = iter(elec)
                for i in range(n):
                    if i == libre: p.append(None)
                    else:
                        e = next(it); p.append(e[1] if e[0] == "t" else c - e[1])
                resto = c - sum(x for x in p if x is not None)
                p[libre] = resto
                if any(not (0 <= x <= c) for x in p): continue
                if (tuple(p), c) not in vistos:
                    vistos.add((tuple(p), c)); out.append((sum(top(margs[i], p[i]) + bot(margs[i], c - p[i]) for i in range(n)), c))
    return out

def phi(margs, k):
    pts, S, A, b = armar(margs)
    r = optimize.linprog(np.maximum(S - k, 0).astype(float), A_eq=A, b_eq=b, bounds=(0, None), method="highs")
    return r.fun

def comparar(margs, etq):
    L = max(len(m) for m in margs) - 1; peor = 0.0; ks = []
    for k in range(1, sum(len(m) - 1 for m in margs)):
        ph, ps = phi(margs, k), psi(margs, k)
        assert ps <= ph + 1e-9, ("cota violada", etq, k, ph, ps)
        if ph - float(ps) > 1e-9: ks.append((k, round(ph - float(ps), 6)))
    return ks

if __name__ == "__main__" and sys.argv[1] in ("contra", "azar"):
    if sys.argv[1] == "contra":
        U = lambda k: [Fr(1, k + 1)] * (k + 1)
        for ks in [(1, 1, 6), (2, 2, 6)]:
            print("U%s:" % (ks,), "brechas φ_k - ψ_k:", comparar([U(x) for x in ks], ks) or "ninguna (ψ = φ en todos los k)", flush=True)
        import exp90_exacto as E          # reconstruye los contraejemplos a Φ'' (imprime su propio informe)
        for nombre, mg in [("L=6 (Φ'')", E.margs), ("L=4 (Φ'')", E.margs4)]:
            print(nombre, "brechas φ_k - ψ_k:", comparar(mg, nombre) or "ninguna (ψ = φ en todos los k)", flush=True)
    else:
        from exp85_L4_lp import pmf_dec, media, T
        L, n, N, sem = map(int, sys.argv[2:6]); rnd = random.Random(sem); vistos = igual = 0; malos = []
        while vistos < N:
            margs = []
            for _ in range(n):
                m = pmf_dec(rnd, L, 12); lam = Fr(rnd.randint(1, 4), 4)
                margs.append([lam * x + (1 - lam) * (1 if v == 0 else 0) for v, x in enumerate(m)])
            if not T(margs) > 1: continue
            vistos += 1
            ks = comparar(margs, vistos)
            if ks: malos.append(ks); print("BRECHA mu=%.3f" % float(media(margs)), ks, [[str(p) for p in m] for m in margs], flush=True)
            else: igual += 1
        print("L=%d n=%d: %d familias (T>1), ψ_k = φ_k para todo k en %d" % (L, n, vistos, igual), flush=True)

def brecha_max(margs):
    ks = range(1, sum(len(m) - 1 for m in margs))
    return max(phi(margs, k) - float(psi(margs, k)) for k in ks)

def pmf_de_unidades(w, L, Q):      # w: enteros >= 0 que suman Q, pesos sobre U_0..U_L
    return [sum(Fr(w[j], Q * (j + 1)) for j in range(v, L + 1)) for v in range(L + 1)]

if __name__ == "__main__" and sys.argv[1] in ("sube", "gen"):
    L, n, N, sem = map(int, sys.argv[2:6]); rnd = random.Random(sem); Q = 24; peor = 0.0; cand = 0; cuenta = 0
    if sys.argv[1] == "gen":     # control: pmf cualesquiera (la cota de JHW sólo es justa para densidades decrecientes)
        for _ in range(N):
            margs = []
            for _ in range(n):
                w = [rnd.choice([0, 0, 1, 2, 5]) for _ in range(L + 1)]
                if sum(w) == 0: w[0] = 1
                margs.append([Fr(x, sum(w)) for x in w])
            g = brecha_max(margs); cuenta += 1
            if g > 1e-9: cand += 1
            peor = max(peor, g)
        print("gen L=%d n=%d: %d familias, ψ < φ en %d; peor brecha %.4g" % (L, n, cuenta, cand, peor), flush=True)
    else:                        # ascenso sobre pesos enteros (múltiplos de 1/Q) en los vértices U_k
        for _ in range(N):
            ws = []
            for _ in range(n):
                w = [0] * (L + 1)
                for _ in range(Q): w[rnd.choice([0] + list(range(1, L + 1)) * 2)] += 1
                ws.append(w)
            g = brecha_max([pmf_de_unidades(w, L, Q) for w in ws]); cuenta += 1
            for _ in range(80):
                nuevo = [list(w) for w in ws]; i = rnd.randrange(n); a, b = rnd.randrange(L + 1), rnd.randrange(L + 1)
                t = min(nuevo[i][a], rnd.randint(1, 4))
                if t == 0 or a == b: continue
                nuevo[i][a] -= t; nuevo[i][b] += t
                g2 = brecha_max([pmf_de_unidades(w, L, Q) for w in nuevo]); cuenta += 1
                if g2 >= g: ws, g = nuevo, g2
            peor = max(peor, g)
            print("ascenso terminado: brecha %.4g" % g, flush=True)
            if g > 1e-9: cand += 1; print("BRECHA %.4g" % g, ws, flush=True)
        print("sube L=%d n=%d: %d evaluaciones, %d ascensos terminan con ψ < φ; peor brecha %.4g" % (L, n, cuenta, cand, peor), flush=True)
