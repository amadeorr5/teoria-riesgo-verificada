"""exp14: sup RVaR_{alpha,beta} con media 1 bajo NWU (g superaditiva), cotas rigurosas por LP.

X = g(Y), Y ~ Exp(1), g no decreciente, superaditiva, g(0)=0, E g(Y) = 1.
Grilla h = a/N (a = y_alpha), nodos ih, i = 0..K.

(U) Cota SUPERIOR (relajación válida): L_i = g(ih). Cumple L_0 = 0, L no decreciente,
    L_{i+j} >= L_i + L_j. En la celda [ih,(i+1)h) vale L_i <= g <= L_{i+1}, y g >= L_K después de Kh.
    max sum_i L_{i+1} w_i  s.a.  sum_{i<K} L_i m_i + L_K e^{-Kh} <= 1.
(F) Cota INFERIOR (factible): g escalonada, g = G_i en [ih,(i+1)h). Es superaditiva si y sólo si
    G es no decreciente y G_{i+j} >= G_i + G_j (porque floor((y1+y2)/h) es i+j o i+j+1).
    Se resuelve el LP hasta K y después se extiende G con la envolvente superaditiva mínima
    G_n = max_{i+j=n} (G_i + G_j), n > K, hasta 3K; se suma la media exacta de esa cola, más una
    cota de lo que queda (G_n <= (n/K + 1) G_K... se usa G_n <= ceil(n/K) G_{K}' con G' la extensión),
    y se renormaliza. El valor resultante es el RVaR de una ley NWU concreta.
"""
import sys
import numpy as np
from scipy.optimize import linprog
from scipy.sparse import coo_matrix

def pesos(al, be, h, K):
    a, b = -np.log(1 - al), -np.log(1 - be)
    lo = np.arange(K) * h; hi = lo + h
    m = np.exp(-lo) - np.exp(-hi)
    l2 = np.clip(lo, a, b); h2 = np.clip(hi, a, b)
    w = (np.exp(-l2) - np.exp(-h2)) / (be - al)
    return m, w

def restr_superad(K):
    rows, cols, vals = [], [], []
    r = 0
    for i in range(1, K + 1):
        for j in range(i, K + 1 - i):
            # G_i + G_j - G_{i+j} <= 0
            rows += [r, r, r]; cols += [i, j, i + j]; vals += [1.0 if i != j else 2.0, 1.0 if i != j else 0.0, -1.0]
            r += 1
    for i in range(K):  # monotonía G_i - G_{i+1} <= 0
        rows += [r, r]; cols += [i, i + 1]; vals += [1.0, -1.0]; r += 1
    A = coo_matrix((vals, (rows, cols)), shape=(r, K + 1)).tocsr()
    A.eliminate_zeros()
    return A

def resolver(al, be, N, Ymult):
    a = -np.log(1 - al)
    h = a / N; K = int(round(Ymult * N))
    m, w = pesos(al, be, h, K)
    A = restr_superad(K)
    bnd = [(0, 0)] + [(0, None)] * K
    # (U)
    c = np.zeros(K + 1); c[1:] = -w
    mean = np.zeros(K + 1); mean[:K] = m; mean[K] += np.exp(-K * h)
    from scipy.sparse import vstack, csr_matrix
    AU = vstack([A, csr_matrix(mean)])
    bU = np.r_[np.zeros(A.shape[0]), 1.0]
    rU = linprog(c, A_ub=AU, b_ub=bU, bounds=bnd, method="highs")
    up = -rU.fun
    # (F): objetivo con G_i en la celda i; media sin cola (se agrega después)
    c2 = np.zeros(K + 1); c2[:K] = -w
    mean2 = np.zeros(K + 1); mean2[:K] = m
    AF = vstack([A, csr_matrix(mean2)])
    rF = linprog(c2, A_ub=AF, b_ub=bU, bounds=bnd, method="highs")
    G = rF.x.copy()
    # extensión superaditiva mínima hasta 3K
    Gx = list(G)
    for n in range(K + 1, 3 * K + 1):
        Gx.append(max(Gx[i] + Gx[n - i] for i in range(1, n // 2 + 1)))
    Gx = np.array(Gx)
    mm, ww = pesos(al, be, h, 3 * K)
    media = float(Gx[:3 * K] @ mm)
    # cola más allá de 3Kh: g(y) <= G_{3K} * (y/(3Kh) + 1) por superaditividad inversa? usamos una cota cruda:
    # g superaditiva con g(3Kh)=G3: la extensión minimal cumple g(y) <= (y/h) * max_i G_i/i ... se acota con s* = max_n Gx[n]/n
    s = max(Gx[n] / n for n in range(1, 3 * K + 1))
    Y3 = 3 * K * h
    cola = s / h * (Y3 + 1) * np.exp(-Y3)  # >= E[ g(Y) 1{Y>=Y3} ] si g(y) <= s*y/h+... (cota grosera, ver texto)
    val = float(Gx[:3 * K] @ ww)
    low = val / (media + cola)
    return up, low, h, K, G

def sup_dfra(al, be):
    a, b = -np.log(1 - al), -np.log(1 - be)
    d = (1 - be) * (b - a) / (be - al)
    return (1 + a - d) / ((1 - al) * (1 + a))

if __name__ == "__main__":
    al, be = float(sys.argv[1]), float(sys.argv[2])
    Ymult = float(sys.argv[3]) if len(sys.argv) > 3 else 5.0
    print(f"(alpha,beta)=({al},{be})  sup_DFRA={sup_dfra(al, be):.6f}")
    for N in [int(x) for x in sys.argv[4:]] or [20, 40]:
        up, low, h, K, G = resolver(al, be, N, Ymult)
        print(f"  N={N} h={h:.4f} K={K}:  cota inf (ley NWU concreta) = {low:.6f}   cota sup (relajación) = {up:.6f}")
        np.save(f"exp14_G_{al}_{be}_N{N}.npy", G)
        sys.stdout.flush()
