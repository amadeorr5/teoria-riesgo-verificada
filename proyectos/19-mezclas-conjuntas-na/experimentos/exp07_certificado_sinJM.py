"""exp07: certificado exacto (racionales) del control sin JM.
G en {0,1,2}^2 simétrica con diagonal nula: G(0,1)=G(1,0)=a, G(1,2)=G(2,1)=a, G(0,2)=G(2,0)=b, 4a+2b=1.
X = (Y1,Y2,Y3,Y4) con (Y1,Y2), (Y3,Y4) iid ~ G. Se verifica: G NA (2 coordenadas), X NA (criterio
completo por superiores, exacto), marginales iguales, X^Π no NA (testigo exacto)."""
from fractions import Fraction as Fr
from na import peor_cov, simetrizar, marginales
import sys
a = Fr(sys.argv[1]) if len(sys.argv) > 1 else Fr(1, 5)
b = (1 - 4 * a) / 2
G = {(0, 1): a, (1, 0): a, (1, 2): a, (2, 1): a, (0, 2): b, (2, 0): b}
X = {}
for x, p in G.items():
    for y, q in G.items():
        X[x + y] = X.get(x + y, 0) + p * q
print("a =", a, " b =", b)
print("marginales:", [dict((k, str(v)) for k, v in m.items()) for m in marginales(X)])
cG = peor_cov(G)[0]; print("G: máx cov =", cG, "-> NA" if cG <= 0 else "-> NO NA")
cX = peor_cov(X)[0]; print("X: máx cov =", cX, "-> NA" if cX <= 0 else "-> NO NA")
c, (A, B, U, V) = peor_cov(simetrizar(X))
print("X^Π: máx cov =", c, f"({float(c):.6g})", "-> NO NA" if c > 0 else "-> NA")
print("testigo: A =", A, " B =", B)
print("  U =", sorted(U)); print("  V =", sorted(V))
