"""Revisión 2 (proyecto 23): re-certificación exacta propia de exp07 para L = 2..20, sin pedir que D* sea libre de
cuadrados.  Ver ../revision_2.md.

Método (el de revision.py, optimizado):
  P(V = v) = α^T G(M) M^v r, con M la matriz transitoria (2L x 2L, entradas 0 o 1/2) del autómata KMP en dos
  etapas (ley de W1 + W2), G(z) = z^{L-1}/D(z), D(z) = z^L + (1-z) Σ_{b∈B} 2^b z^{L-b}.  Es cálculo funcional:
  los autovalores de M están en el disco unidad abierto y D no se anula en el disco cerrado.
  D(M) se arma por Horner multiplicando por M (rala, <= 2 entradas por fila); y^T = α^T M^{L-1} D(M)^{-1} se obtiene
  resolviendo y^T D(M) = α^T M^{L-1} en ℚ (eliminación gaussiana exacta).  q_b = P(V=b) + P(V=b-1),
  g(perfil) = Σ_b 2^b q_b d_b.  Se chequea en cada clase con >= 2 perfiles: g inyectivo y orden de g = orden
  lexicográfico de (d_L, d_{b_k}, ..., d_{b_1}).  Se compara con exp07_salida.txt (conteos y separación mínima).
Uso: python revision_2.py Lmin Lmax      (salida una línea por L; al final RESULTADO)
"""
import itertools, os, re, sys, time
from fractions import Fraction as Fr

AQUI = os.path.dirname(os.path.abspath(__file__))
HALF = Fr(1, 2)

def prefijo(bits):
    """función de prefijos (KMP) de una lista de bits."""
    L = len(bits); pi = [0] * L
    for i in range(1, L):
        k = pi[i - 1]
        while k and bits[i] != bits[k]: k = pi[k - 1]
        if bits[i] == bits[k]: k += 1
        pi[i] = k
    return pi

def bordes_de(bits, pi):
    L = len(bits); B = [L]; k = pi[L - 1]
    while k: B.append(k); k = pi[k - 1]
    return tuple(sorted(B))

def automata(bits):
    L = len(bits); pi = prefijo(bits); dl = {}
    for i in range(L):
        for a in (0, 1):
            k = i
            while True:
                if k < L and bits[k] == a: dl[(i, a)] = k + 1; break
                if k == 0: dl[(i, a)] = 0; break
                k = pi[k - 1]
    return dl

def PV(bits, B):
    L = len(bits); dl = automata(bits); n = 2 * L
    filas = [dict() for _ in range(n)]; r = [Fr(0)] * n          # M rala: filas[i] = {j: valor}
    for s in (0, 1):
        for i in range(L):
            for a in (0, 1):
                j = dl[(i, a)]; f = s * L + i
                if j == L:
                    if s == 0: filas[f][L] = filas[f].get(L, 0) + HALF
                    else: r[f] += HALF
                else: filas[f][s * L + j] = filas[f].get(s * L + j, 0) + HALF
    # coeficientes de D(z): z^L + (1 - z) Σ 2^b z^{L-b}
    dco = [Fr(0)] * (L + 1); dco[L] += 1
    for b in B:
        dco[L - b] += Fr(2) ** b; dco[L - b + 1] -= Fr(2) ** b
    # Horner: P <- P·M + d_k I, desde k = L
    P = [[Fr(0)] * n for _ in range(n)]
    for i in range(n): P[i][i] = dco[L]
    for k in range(L - 1, -1, -1):
        Q = [[Fr(0)] * n for _ in range(n)]
        for i in range(n):
            Pi = P[i]; Qi = Q[i]
            for l in range(n):
                v = Pi[l]
                if v:
                    for j, m in filas[l].items(): Qi[j] += v * m
            Qi[i] += dco[k]
        P = Q
    # lado derecho: α^T M^{L-1}
    vec = [Fr(0)] * n; vec[0] = Fr(1)
    for _ in range(L - 1):
        nv = [Fr(0)] * n
        for l in range(n):
            if vec[l]:
                for j, m in filas[l].items(): nv[j] += vec[l] * m
        vec = nv
    # resolver y^T P = vec^T  <=>  P^T y = vec
    A = [[P[j][i] for j in range(n)] + [vec[i]] for i in range(n)]
    for c in range(n):
        p = next(i for i in range(c, n) if A[i][c] != 0)
        A[c], A[p] = A[p], A[c]
        piv = A[c][c]
        for i in range(c + 1, n):
            if A[i][c] != 0:
                f = A[i][c] / piv; Ai = A[i]; Ac = A[c]
                for j in range(c, n + 1): Ai[j] -= f * Ac[j]
    y = [Fr(0)] * n
    for i in range(n - 1, -1, -1):
        y[i] = (A[i][n] - sum(A[i][j] * y[j] for j in range(i + 1, n))) / A[i][i]
    # P(V = v) = y^T M^v r
    out = []; w = list(r)
    for v in range(L + 1):
        out.append(sum(a * b for a, b in zip(y, w) if a and b))
        w = [sum(m * w[j] for j, m in filas[i].items()) for i in range(n)]
    return out

def nivel(L):
    """clases (por B) con sus perfiles; un representante por perfil."""
    clases = {}
    for x in range(1 << L):
        bits = [(x >> (L - 1 - i)) & 1 for i in range(L)]
        pi = prefijo(bits); B = bordes_de(bits, pi)
        pref = [0]
        for bt in bits: pref.append(pref[-1] + bt)
        dd = tuple(2 * pref[b] - b for b in B)
        clases.setdefault(B, {}).setdefault(dd, bits)
    return clases

def main(Lmin, Lmax):
    ref = {}
    for l in open(os.path.join(AQUI, "exp07_salida.txt"), encoding="utf-8"):
        m = re.match(r"L=(\d+): (\d+) clases.*min separacion = ([\d.e+-]+)", l)
        if m: ref[int(m.group(1))] = (int(m.group(2)), float(m.group(3)))
    todo = True; tot_cl = tot_pf = 0
    for L in range(Lmin, Lmax + 1):
        t0 = time.time(); cl = nivel(L); t1 = time.time()
        ncl = npf = 0; sep = None; iny = lex = mono = True
        for B, perf in cl.items():
            if len(perf) < 2: continue
            ncl += 1; npf += len(perf)
            bits = next(iter(perf.values()))
            P = PV(bits, B)
            mono &= all(P[v] <= P[v + 1] for v in range(L))
            q = {b: P[b] + P[b - 1] for b in B}
            gs = sorted((sum(Fr(2) ** b * q[b] * dv for b, dv in zip(B, dd)), dd) for dd in perf)
            if len({g for g, _ in gs}) != len(gs): iny = False
            claves = [tuple(reversed(dd)) for _, dd in gs]          # (d_L, d_bk, ..., d_b1)
            if claves != sorted(claves): lex = False
            s = min(float(b[0] - a[0]) for a, b in zip(gs, gs[1:]))
            sep = s if sep is None else min(sep, s)
        r = ref.get(L)
        coincide = r is not None and r[0] == ncl and abs(r[1] - sep) / sep < 1e-3
        ok = iny and lex and coincide
        todo &= ok; tot_cl += ncl; tot_pf += npf
        print(f"{'OK ' if ok else 'MAL'} L={L}: {ncl} clases con >=2 perfiles, {npf} perfiles; g inyectivo: {iny}; "
              f"orden = lexicográfico: {lex}; sep. mínima {sep:.4e} (exp07: {r}); Lema Q (monotonía en [0,L]): {mono}; "
              f"[{t1-t0:.0f}s enumerar, {time.time()-t1:.0f}s exacto]", flush=True)
    print(f"RESULTADO L={Lmin}..{Lmax}: {'TODO OK' if todo else 'FALLAS'} ({tot_cl} clases, {tot_pf} perfiles)", flush=True)

if __name__ == "__main__":
    main(int(sys.argv[1]), int(sys.argv[2]))
