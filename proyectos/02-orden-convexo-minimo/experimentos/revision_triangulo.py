"""Revisión independiente de triangulo_uniformes.md (proyecto 02). Revisión asistida por IA (agente independiente).
Código propio (no importa tri_comun). Acoplamiento: LP HiGHS con objetivo aleatorio sobre los puntos con suma admitida
(sólo propone un soporte); el sistema de marginales se re-resuelve en Fraction con eliminación propia y se verifica exacto.
Partes:  T  (T) n = 3, todas las ternas <= N, par e impar.     P  Prop. 15 con n = 4, 5 (muestra).
         D  coeficientes del caso 1 de la prueba de PRL (arXiv v3).   R  Lema R, chequeo combinatorio propio.
         A  (A2-3) y (A2-4*): muestra de certificados exactos y LP infactible fuera de (N)."""
import itertools, random, sys
from fractions import Fraction as Fr
import numpy as np
from scipy.optimize import linprog

def unif(k): return {v: Fr(1, k + 1) for v in range(k + 1)}
def mezcla(lam, a, b):
    p = {}
    for v in range(a + 1): p[v] = p.get(v, 0) + lam / (a + 1)
    for v in range(b + 1): p[v] = p.get(v, 0) + (1 - lam) / (b + 1)
    return p

def resolver_exacto(rows, rhs, ncol):
    M = [r[:] + [b] for r, b in zip(rows, rhs)]; piv = []; i = 0
    for c in range(ncol):
        p = next((r for r in range(i, len(M)) if M[r][c] != 0), None)
        if p is None: continue
        M[i], M[p] = M[p], M[i]; f = M[i][c]; M[i] = [x / f for x in M[i]]
        for r in range(len(M)):
            if r != i and M[r][c] != 0:
                g = M[r][c]; M[r] = [x - g * y for x, y in zip(M[r], M[i])]
        piv.append(c); i += 1
    if any(all(x == 0 for x in r[:-1]) and r[-1] != 0 for r in M): return None
    z = [Fr(0)] * ncol
    for r, c in enumerate(piv): z[c] = M[r][-1]
    return z

def acoplar(margs, sumas, semilla=0):
    sumas = set(sumas); n = len(margs)
    sops = [sorted(m) for m in margs]
    pts = [x for x in itertools.product(*sops) if sum(x) in sumas]
    if not pts: return None, 'sin puntos'
    filas = [(i, v) for i in range(n) for v in sops[i]]
    A = np.zeros((len(filas), len(pts)))
    for j, x in enumerate(pts):
        for i in range(n): A[filas.index((i, x[i])), j] = 1
    rng = np.random.default_rng(semilla)
    r = linprog(rng.random(len(pts)), A_eq=A, b_eq=[float(margs[i][v]) for i, v in filas], bounds=(0, None), method='highs')
    if r.status != 0: return None, 'LP infactible'
    sop = [j for j in range(len(pts)) if r.x[j] > 1e-10]
    rows = [[Fr(int(A[f, j])) for j in sop] for f in range(len(filas))]
    z = resolver_exacto(rows, [margs[i][v] for i, v in filas], len(sop))
    if z is None or any(w < 0 for w in z): return None, 'falla exacta'
    pi = {pts[j]: w for j, w in zip(sop, z) if w}
    ok = all(sum(w for x, w in pi.items() if x[i] == v) == margs[i][v] for i in range(n) for v in sops[i])
    ok &= all(sum(x) in sumas for x in pi) and sum(pi.values()) == 1
    return (pi if ok else None), ('certificado' if ok else 'falla verificacion')

def parte_T(N):
    cnt = {}; disc = []
    for A, B, C in itertools.combinations_with_replacement(range(N + 1), 3):
        s = A + B + C
        if s % 2 == 0: suma = {s // 2}; cond = C <= A + B; tag = 'par'
        else: suma = {(s - 1) // 2, (s + 1) // 2}; cond = C <= A + B + 1; tag = 'impar'
        pi, est = acoplar([unif(A), unif(B), unif(C)], suma)
        cnt[(tag, cond)] = cnt.get((tag, cond), 0) + 1
        if cond != (pi is not None): disc.append((A, B, C, est))
    print(f"T: N={N}: {{{', '.join(f'{t}/{c}: {v}' for (t, c), v in sorted(cnt.items()))}}}; discrepancias = {len(disc)} {disc[:5]}")
    print("   (casos 'no': necesidad a mano -> polígono por el evento {Z = C}, paridad por E S entero; el LP infactible es control)")

def parte_P(muestras):
    random.seed(15); cnt = {}; disc = []
    for n, kmax in ((4, 7), (5, 5)):
        for _ in range(muestras):
            ks = sorted(random.randint(0, kmax) for _ in range(n))
            cond = ks[-1] <= sum(ks) - ks[-1] and sum(ks) % 2 == 0
            if sum(ks) % 2: continue                 # la paridad es necesaria trivialmente; se prueba el polígono
            pi, est = acoplar([unif(k) for k in ks], {sum(ks) // 2}, semilla=len(cnt))
            cnt[(n, cond)] = cnt.get((n, cond), 0) + 1
            if cond != (pi is not None): disc.append((ks, est))
    print(f"P: Prop. 15 con suma par: {{{', '.join(f'n={n}/{c}: {v}' for (n, c), v in sorted(cnt.items()))}}}; discrepancias = {len(disc)} {disc[:5]}")

def parte_D():
    print("D: caso 1 de la prueba de PRL (l1 = l2 = l3 = l par >= 6): balance de masa de la descomposición")
    for l in (6, 8, 10, 12, 20):
        piezas = Fr(6, l + 1) + Fr(2, (l // 2 - 1) * (l + 1))
        papel = piezas + Fr(l - 5, l + 1)               # Y ~ Unif{1..l} con peso (l-5)/(l+1), como en arXiv v3
        # masa que dejan las piezas en cada valor 1..l-1 (0 y l ya completos): 2/((l/2-1)(l+1)) ; falta 1/(l+1) - eso
        falta = Fr(1, l + 1) - Fr(2, (l // 2 - 1) * (l + 1))
        correcto = piezas + (l - 1) * falta
        print(f"   l={l}: peso total segun el texto = {papel} ; residuo correcto: Unif{{1..{l-1}}} con peso {(l - 1) * falta} -> total {correcto}")

def cumpleN(ks, b, M):
    ls = list(ks) + [b]; S = sum(ls)
    return max(ls) <= M and all(M <= S - l for l in ls)

def parte_R(kmax, bmax, nmax):
    tot = falla4 = 0; falla3 = []; base4 = []
    for n in range(3, nmax + 1):
        for ks in itertools.combinations_with_replacement(range(kmax + 1), n):
            for b in range(2, bmax + 1):
                for a in range(0, b - 1):
                    for t in range(1, b - a):
                        if (sum(ks) + a + t) % 2: continue
                        M = (sum(ks) + a + t) // 2
                        if not cumpleN(ks, b, M): continue
                        tot += 1; p, q = ks[0], ks[1]; resto = list(ks[2:])
                        ok = any(cumpleN(sorted(resto + [p + q - 2 * j]), b, M - j) for j in range(0, p + 1))
                        if not ok:
                            if n >= 4: falla4 += 1
                            else: falla3.append((ks, a, b, M))
                        if n == 3 and ks[2] < b and ks[0] + ks[1] + b > 2 * M: base4.append((ks, a, b, M))
    print(f"R: familias (N) con 3..{nmax} uniformes, k<={kmax}, b<={bmax}: {tot}; fusión canónica falla con >=4 uniformes: {falla4}; "
          f"con 3: {len(falla3)}; ¿fallas con 3 ⊆ (A2-4*)? {set(map(str, falla3)) <= set(map(str, base4))} (|A2-4*| = {len(base4)})")
    return base4

def movidas(ks, a, b, M):
    """todas las movidas m1 (cualquier par, cualquier j) y m2 (U_k con W, j <= min(k, a)) que dejan (N)"""
    out = []; ks = list(ks)
    for i1 in range(len(ks)):
        for i2 in range(i1 + 1, len(ks)):
            p, q = sorted((ks[i1], ks[i2])); resto = [k for t, k in enumerate(ks) if t not in (i1, i2)]
            for j in range(p + 1):
                if cumpleN(sorted(resto + [p + q - 2 * j]), b, M - j): out.append(('m1', i1, i2, j))
    for i in range(len(ks)):
        resto = ks[:i] + ks[i + 1:]
        for j in range(min(ks[i], a) + 1):
            if cumpleN(resto, b + ks[i] - 2 * j, M - j): out.append(('m2', i, j))
    return out

def base4_rango(kmax, bmax):
    fam = []
    for ks in itertools.combinations_with_replacement(range(kmax + 1), 3):
        for b in range(ks[2] + 1, bmax + 1):
            for a in range(0, b - 1):
                for t in range(1, b - a):
                    if (sum(ks) + a + t) % 2: continue
                    M = (sum(ks) + a + t) // 2
                    if cumpleN(ks, b, M) and ks[0] + ks[1] + b > 2 * M: fam.append((ks, a, b, M))
    return fam

def parte_S():
    f10 = base4_rango(10, 10); sin = [x for x in f10 if not movidas(*x)]
    f13 = base4_rango(10, 13)
    print(f"S: (A2-4*) con k<=10: b<=10 -> {len(f10)} familias, {len(sin)} sin ninguna movida (m1 cualquier par/j, m2); b<=13 -> {len(f13)} familias")
    print(f"   ejemplos sin movida: {sin[:3]}")
    return f13

def parte_A(base4):
    random.seed(2); res = {}
    casos3 = []
    for A in range(0, 9):
        for B in range(A, 9):
            for b in range(2, 8):
                for a in range(0, b - 1):
                    for t in range(1, b - a):
                        if (A + B + a + t) % 2: continue
                        casos3.append((A, B, a, b, t))
    muestra = random.sample(casos3, 260)
    disc = []
    for A, B, a, b, t in muestra:
        M = (A + B + a + t) // 2; lam = 1 - Fr(t, b - a)
        cond = cumpleN((A, B), b, M)
        pi, est = acoplar([unif(A), unif(B), mezcla(lam, a, b)], {M})
        res[('A2-3', cond)] = res.get(('A2-3', cond), 0) + 1
        if cond != (pi is not None): disc.append((A, B, a, b, M, est))
    fijos = [((3, 3, 3), 0, 5, 5), ((4, 4, 4), 0, 7, 7), ((5, 5, 5), 2, 9, 9)]
    sel = fijos + random.sample([x for x in base4 if x not in fijos], min(40, len(base4)))
    for ks, a, b, M in sel:
        t = 2 * M - sum(ks) - a; lam = 1 - Fr(t, b - a)
        pi, est = acoplar([unif(k) for k in ks] + [mezcla(lam, a, b)], {M})
        res[('A2-4*', True)] = res.get(('A2-4*', True), 0) + 1
        if pi is None: disc.append((ks, a, b, M, est))
        if (ks, a, b, M) in fijos: print(f"   {ks}; a={a} b={b} M={M} lambda={lam}: {est}, soporte {len(pi) if pi else '-'}")
    print(f"A: {{{', '.join(f'{k}/{c}: {v}' for (k, c), v in sorted(res.items()))}}}; discrepancias = {len(disc)} {disc[:5]}")

if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    parte_D()
    parte_T(12)
    parte_P(150)
    parte_R(8, 9, 5)
    b4 = parte_S()
    parte_A(b4)
