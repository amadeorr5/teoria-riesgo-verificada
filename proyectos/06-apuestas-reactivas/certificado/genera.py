"""Genera el certificado: construye la matriz entera (cotas inferiores exactas) y hace r iteraciones
exactas con aritmética de enteros de 64 bits partida en "limbs" de 24 bits (sin overflow: filas de largo
<= 2B+1 <= 330, productos < 2^48, sumas < 2^57). Guarda puntos de control cada K iteraciones.
Uso: python genera.py p_num p_den F r K salida.npz"""
import sys, time, hashlib
import numpy as np
import scipy.sparse as sp
from fractions import Fraction
from math import comb
from comun import S, W, banda, estados, taus, cota_final

def construir(t, F):
    idx = estados(F)
    n = len(idx)
    tau = taus(t, F)
    indptr = [0]
    indices = []
    data = []
    src = np.zeros(n, dtype=np.int64)
    orden = sorted(idx.items(), key=lambda kv: kv[1])
    for (fp, f), i in orden:
        src[i] = (comb(2 * f + fp, 2 * fp) * tau[fp]) >> (2 * f + 3 * fp + W - S)
        for fpp in banda(fp, F):
            j = idx[(fpp, fp)]
            nn = 2 * f + fp - fpp
            kk = 2 * fp - fpp
            data.append((comb(nn, kk) * tau[fp]) >> (nn + W - S))
            indices.append(j)
        indptr.append(len(indices))
    data = np.array(data, dtype=np.int64)
    assert data.max() <= 2 ** S and src.max() <= 2 ** S
    return idx, np.array(indptr, dtype=np.int64), np.array(indices, dtype=np.int32), data, src

def paso(A1, A0, src, y):
    y1 = y >> 24
    y0 = y & ((1 << 24) - 1)
    P11 = A1 @ y1
    P10 = A1 @ y0 + A0 @ y1
    P00 = A0 @ y0
    return src + P11 + ((P10 + (P00 >> 24)) >> 24)

if __name__ == "__main__":
    pn, pd, F, r, K, out = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5]), sys.argv[6]
    p = Fraction(pn, pd)
    t = p * (1 - p)
    t0 = time.time()
    idx, indptr, indices, data, src = construir(t, F)
    n = len(idx)
    print(f"estados {n}, no nulos {len(data)}, construcción {time.time() - t0:.0f}s", flush=True)
    A1 = sp.csr_matrix((data >> 24, indices, indptr), shape=(n, n))
    A0 = sp.csr_matrix((data & ((1 << 24) - 1), indices, indptr), shape=(n, n))
    y = np.zeros(n, dtype=np.int64)
    checks = {0: y.copy()}
    for k in range(1, r + 1):
        y = paso(A1, A0, src, y)
        assert y.max() < 2 ** 62
        if k % K == 0 or k == r:
            checks[k] = y.copy()
            print(f"iter {k}: g_k ~ {float(cota_final(t, int(y[idx[(1, 1)]]), int(y[idx[(2, 1)]]))):.9f} ({time.time() - t0:.0f}s)", flush=True)
    g = cota_final(t, int(y[idx[(1, 1)]]), int(y[idx[(2, 1)]]))
    h = hashlib.sha256(data.tobytes() + src.tobytes() + indices.tobytes() + indptr.tobytes()).hexdigest()
    np.savez_compressed(out, p=np.array([pn, pd]), F=F, r=r, K=K, sha_matriz=h,
                        **{f"y{k}": v for k, v in checks.items()})
    print(f"p = {pn}/{pd}, F = {F}, r = {r}: N(2^{r + 1}) >= g_r = {float(g):.12f}  ({'> 1' if g > 1 else '<= 1'})")
    print("g_r exacto:", g.numerator, "/", g.denominator)
    print("sha256 matriz:", h)
