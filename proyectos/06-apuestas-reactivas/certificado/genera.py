"""Genera el certificado (ver comun.py para las definiciones exactas). Iteración exacta en int64 con
limbs de 24 bits (filas de largo <= 330: productos < 2^48, sumas < 2^57). Guarda puntos de control cada K.
Uso: python genera.py p_num p_den F r K salida.npz"""
import sys, time, hashlib
import numpy as np
import scipy.sparse as sp
from fractions import Fraction
from comun import S, banda, estados, tabla_binomial, taus, cota_final

def construir(t, F):
    idx = estados(F)
    n = len(idx)
    Bl = tabla_binomial(3 * F + 2)
    tau = np.array(taus(t, F), dtype=object)
    rows_n, rows_k, rows_fp, indices, indptr = [], [], [], [], [0]
    src_n, src_k, src_fp = np.zeros(n, np.int64), np.zeros(n, np.int64), np.zeros(n, np.int64)
    for (fp, f), i in sorted(idx.items(), key=lambda kv: kv[1]):
        src_n[i], src_k[i], src_fp[i] = 2 * f + fp, 2 * fp, fp
        fpps = np.array(list(banda(fp, F)))
        rows_n.append(2 * f + fp - fpps); rows_k.append(2 * fp - fpps); rows_fp.append(np.full(len(fpps), fp))
        indices.append(np.array([idx[(x, fp)] for x in fpps], dtype=np.int32))
        indptr.append(indptr[-1] + len(fpps))
    nn = np.concatenate(rows_n); kk = np.concatenate(rows_k); ff = np.concatenate(rows_fp)
    b = Bl[nn, kk].astype(object)
    data = np.array((b * tau[ff]) >> 76, dtype=np.int64)
    bs = Bl[src_n, src_k].astype(object)
    src = np.array([int(x) >> (76 + 2 * int(fp)) for x, fp in zip(bs * tau[src_fp], src_fp)], dtype=np.int64)
    assert data.min() >= 0 and data.max() <= 2 ** S and src.max() <= 2 ** S
    return idx, np.array(indptr, dtype=np.int64), np.concatenate(indices), data, src

def paso(A1, A0, src, y):
    y1 = y >> 24
    y0 = y & ((1 << 24) - 1)
    return src + (A1 @ y1) + (((A1 @ y0) + (A0 @ y1) + ((A0 @ y0) >> 24)) >> 24)

if __name__ == "__main__":
    pn, pd, F, r, K, out = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5]), sys.argv[6]
    p = Fraction(pn, pd); t = p * (1 - p)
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
        if k % K == 0 or k == r:
            assert y.max() < 2 ** 50
            checks[k] = y.copy()
            print(f"iter {k}: g_k ~ {float(cota_final(t, int(y[idx[(1, 1)]]), int(y[idx[(2, 1)]]))):.9f} ({time.time() - t0:.0f}s)", flush=True)
    g = cota_final(t, int(y[idx[(1, 1)]]), int(y[idx[(2, 1)]]))
    h = hashlib.sha256(data.tobytes() + src.tobytes() + indices.tobytes() + indptr.tobytes()).hexdigest()
    np.savez_compressed(out, p=np.array([pn, pd]), F=F, r=r, K=K, sha_matriz=h, **{f"y{k}": v for k, v in checks.items()})
    print(f"p = {pn}/{pd}, F = {F}, r = {r}: N(2^{r + 1}) >= g_r = {float(g):.12f}  ({'> 1' if g > 1 else '<= 1'})")
    print("g_r exacto:", g.numerator, "/", g.denominator)
    print("sha256 matriz:", h)
