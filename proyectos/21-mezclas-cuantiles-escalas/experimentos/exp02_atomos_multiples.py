"""R4 (iii), n = 2. Región de vectores de masas atómicas (P(T=c_1),...,P(T=c_k)) alcanzables en
D_2(G1, G2) con densidades constantes por celdas de ancho h y átomos en la grilla: LP exacto en masas
por celda. Compara la función soporte de la región para (aF, bF) contra (F, F).
Si izq > der para algún peso w, hay una ley en D_2(aF,bF) que no está en D_2(F,F)."""
import numpy as np, itertools, sys
from scipy.optimize import linprog
rng = np.random.default_rng(int(sys.argv[1]) if len(sys.argv) > 1 else 0)

def cellmass(levels, cuts, scale, M, h):
    # masa por celda [j h,(j+1)h) de la ley de scale*Z, Z con densidad escalonada levels en cuts
    out = np.zeros(M)
    for k in range(len(levels)):
        lo, hi = cuts[k]*scale, cuts[k+1]*scale
        for j in range(M):
            a, b = max(lo, j*h), min(hi, (j+1)*h)
            if b > a: out[j] += levels[k]/scale*(b-a)
    return out

def support(m1, m2, atoms, w):
    # variables n[i,j]: masa en átomo i con X en celda j (Y en celda atoms[i]-j-1)
    M = len(m1); k = len(atoms); var = []
    for i, c in enumerate(atoms):
        for j in range(M):
            jj = c - j - 1
            if 0 <= jj < M and m1[j] > 0 and m2[jj] > 0: var.append((i, j, jj))
    if not var: return 0.0
    A = np.zeros((2*M, len(var)))
    for t, (i, j, jj) in enumerate(var): A[j, t] += 1; A[M+jj, t] += 1
    cost = -np.array([w[i] for (i, j, jj) in var])
    r = linprog(cost, A_ub=A, b_ub=np.concatenate([m1, m2]), bounds=(0, None), method='highs')
    return -r.fun

best = []
for trial in range(400):
    K = 12  # celdas por unidad
    h = 1.0/K
    nst = rng.integers(1, 4)
    cuts = np.concatenate([[0], np.sort(rng.choice(np.arange(1, K), nst-1, replace=False))/K, [1]])
    lv = np.sort(rng.uniform(0.05, 1, nst))[::-1]; lv = lv/np.sum(lv*np.diff(cuts))
    p = rng.integers(1, K)          # a = p/K... necesitamos cortes de aF y bF en la grilla:
    a = p/K; b = 2 - a
    # grilla fina común: h = 1/(K*K) asegura cortes a*cut y b*cut en la grilla
    hf = 1.0/(K*K); M = int(round(2/hf))
    mR = cellmass(lv, cuts, 1.0, M, hf); mL1 = cellmass(lv, cuts, a, M, hf); mL2 = cellmass(lv, cuts, b, M, hf)
    for rep in range(6):
        k = rng.integers(1, 4)
        atoms = np.sort(rng.choice(np.arange(1, 2*K), k, replace=False))*K  # en unidades de hf
        w = rng.uniform(0, 1, k)
        sL = support(mL1, mL2, atoms, w); sR = support(mR, mR, atoms, w)
        best.append((sL - sR, a, cuts.tolist(), lv.round(4).tolist(), (atoms*hf).tolist(), w.round(3).tolist()))
best.sort(key=lambda r: -r[0])
for r in best[:10]: print(r)
