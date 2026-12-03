"""Proyecto 14, exp04: caso (b) uniforme (+h por siniestro, Poisson). w_j(λ) = Σ_n a_{j,n} λ^n con
w_{j+1} = Σ_{d=0}^{j} c_d w_{j-d}, c_d = Σ_{k >= ceil((d+1)/h)} λ^k/k!. Si a_{j,n} es TP2 en (j,n),
la MLR sale por composición con λ^n (TP2). Se chequea en racionales exactos."""
from fractions import Fraction as F
from math import factorial
import sys
J, NMAX = 12, 40
for h in (1, 2, 3):
    def c(d):
        m = -(-(d+1)//h)
        return [F(0)]*m + [F(1, factorial(k)) for k in range(m, NMAX+1)]
    w = [[F(1)] + [F(0)]*NMAX]
    for j in range(J):
        s = [F(0)]*(NMAX+1)
        for d in range(j+1):
            cd = c(d); wv = w[j-d]
            for a in range(NMAX+1):
                if wv[a] == 0: continue
                for b in range(NMAX+1-a):
                    s[a+b] += wv[a]*cd[b]
        w.append(s)
    malos = 0; total = 0
    for j in range(J):
        for n in range(NMAX-12):   # los coeficientes altos están truncados
            x = w[j][n]*w[j+1][n+1] - w[j+1][n]*w[j][n+1]
            total += 1
            if x < 0: malos += 1
    print(f"h={h}: pares (j,n) con menor 2x2 negativo: {malos} de {total}")
