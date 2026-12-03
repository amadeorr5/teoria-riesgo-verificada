"""Verificador independiente del certificado de genera.py.

No importa genera.py ni comun.py. Reconstruye la matriz con su propio código (binomiales con
math.comb), compara el hash con el del certificado, y rehace cada
tramo entre puntos de control y_a -> y_{a+K} con una combinación exacta en enteros de Python
(sin pisos anidados). Al final recalcula la cota con Fraction y comprueba que es > 1.
Uso: python verifica.py certificado.npz [procesos]"""
import sys, os, hashlib, tempfile
from math import comb, isqrt
from fractions import Fraction
import numpy as np
import scipy.sparse as sp
from multiprocessing import Pool

S, W = 48, 160

def banda(f, F):
    b = isqrt(81 * f // 4) + 1
    return list(range(max(1, f - b), min(2 * f, f + b, F) + 1))

def matriz(t, F):
    # índice de estados en el mismo orden canónico: f creciente, fp creciente
    pos = {}
    for f in range(1, F + 1):
        for fp in banda(f, F):
            pos[(fp, f)] = len(pos)
    q4 = 4 * t
    tau4 = [(q4.numerator ** k << W) // q4.denominator ** k for k in range(F + 1)]
    filas = [[] for _ in range(len(pos))]
    src = np.zeros(len(pos), dtype=np.int64)
    for (fp, f), i in pos.items():
        n0 = 2 * f + fp
        src[i] = comb(n0, 2 * fp) * tau4[fp] >> (n0 + 2 * fp + W - S)
    for (fp, f), i in pos.items():
        for fpp in banda(fp, F):
            n, k = 2 * f + fp - fpp, 2 * fp - fpp
            filas[i].append((pos[(fpp, fp)], comb(n, k) * tau4[fp] >> (n + W - S)))
    indptr = np.zeros(len(pos) + 1, dtype=np.int64)
    for i, fl in enumerate(filas):
        indptr[i + 1] = indptr[i] + len(fl)
    indices = np.fromiter((j for fl in filas for j, _ in fl), dtype=np.int32, count=int(indptr[-1]))
    data = np.fromiter((v for fl in filas for _, v in fl), dtype=np.int64, count=int(indptr[-1]))
    return pos, indptr, indices, data, src

def tramo(args):
    d, a, b, ya = args
    indptr = np.load(os.path.join(d, "indptr.npy"), mmap_mode="r")
    indices = np.load(os.path.join(d, "indices.npy"), mmap_mode="r")
    data = np.load(os.path.join(d, "data.npy"), mmap_mode="r")
    src = np.load(os.path.join(d, "src.npy"))
    n = len(src)
    A1 = sp.csr_matrix((np.asarray(data) >> 24, np.asarray(indices), np.asarray(indptr)), shape=(n, n))
    A0 = sp.csr_matrix((np.asarray(data) & 0xFFFFFF, np.asarray(indices), np.asarray(indptr)), shape=(n, n))
    srco = src.astype(object)
    y = ya.copy()
    for _ in range(a, b):
        y1, y0 = y >> 24, y & 0xFFFFFF
        tot = ((A1 @ y1).astype(object) << 48) + ((A1 @ y0 + A0 @ y1).astype(object) << 24) + (A0 @ y0).astype(object)
        y = np.array(srco + (tot >> 48), dtype=np.int64)
    return a, b, y

if __name__ == "__main__":
    cert = np.load(sys.argv[1])
    nproc = int(sys.argv[2]) if len(sys.argv) > 2 else 4
    pn, pd = (int(x) for x in cert["p"])
    F, r, K = int(cert["F"]), int(cert["r"]), int(cert["K"])
    p = Fraction(pn, pd); t = p * (1 - p)
    pos, indptr, indices, data, src = matriz(t, F)
    h = hashlib.sha256(data.tobytes() + src.tobytes() + indices.tobytes() + indptr.tobytes()).hexdigest()
    print("hash matriz coincide:", h == str(cert["sha_matriz"]), flush=True)
    d = tempfile.mkdtemp()
    for nm, arr in [("indptr", indptr), ("indices", indices), ("data", data), ("src", src)]:
        np.save(os.path.join(d, nm + ".npy"), arr)
    puntos = sorted(int(k[1:]) for k in cert.files if k.startswith("y"))
    assert puntos[0] == 0 and not cert["y0"].any() and puntos[-1] == r
    tareas = [(d, a, b, cert[f"y{a}"]) for a, b in zip(puntos, puntos[1:])]
    ok = True
    with Pool(nproc) as pool:
        for a, b, y in pool.imap_unordered(tramo, tareas):
            igual = np.array_equal(y, cert[f"y{b}"])
            ok &= igual
            print(f"tramo {a}->{b}: {'OK' if igual else 'DISTINTO'}", flush=True)
    yr = cert[f"y{r}"]
    g = t + t * t * (1 + Fraction(8 * int(yr[pos[(1, 1)]]) + 16 * int(yr[pos[(2, 1)]]), 2 ** S))
    print(f"p = {pn}/{pd}: N(2^{r + 1}) >= {float(g):.12f}; > 1: {g > 1}; todo verificado: {ok and g > 1}")
