"""exp09: cota inferior "segura" de N(2^r) en p0, para certificar N > 1 (y por lo tanto p* < p0).
Mismo cálculo que exp08 (acarreos <= F, banda c0*sqrt(f)+1; toda configuración retenida tiene peso >= 0,
así que la suma retenida es <= N(2^r)), pero:
  - entradas y fuente multiplicadas por (1 - 1e-9), que cubre el error de gammaln/exp;
  - cada iteración multiplicada por (1 - 1e-12), que cubre el redondeo de la suma (filas de largo <= ~650,
    gamma_650 ~ 7e-14 << 1e-12);
  - número fijo de iteraciones r; la suma retenida tras r iteraciones es <= N(2^{r+1}) (chequeado contra la FFT: coincide con N(2^{r+1}) si F es grande).
NO es un certificado formal: depende de la exactitud de la libm de punto flotante. Ver INTENTOS."""
import sys
import numpy as np
from exp08_g_escalado import construir

def cota(p, F, r, c0=4.5):
    t = p * (1 - p)
    T, ls, i1, src = construir(t, F, c0)
    T = T * (1 - 1e-9)
    src = src * (1 - 1e-9)
    D = np.zeros(T.shape[0])
    for it in range(r):
        D = (src + T @ D) * (1 - 1e-12)
    g = t + t * t * (1.0 + np.sum(np.exp(ls[i1]) * D[i1]) * (1 - 1e-12))
    return g * (1 - 1e-12)

if __name__ == "__main__":
    p, F, r = float(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
    print(f"p={p} F={F} r={r}: N(2^{r + 1}) >= {cota(p, F, r):.9f}", flush=True)
