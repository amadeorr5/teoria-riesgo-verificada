"""En p = 1/2: todo par empatado (|Win - 1/2| < tol) tiene la misma longitud
y el mismo conjunto de bordes? Y margen minimo de los pares no empatados."""
import sys
import numpy as np
from carrera import Familia, todos
from exp04_orden1 import bordes

Lmax = int(sys.argv[1]); T0 = int(sys.argv[2])
pats = todos(Lmax)
F = Familia(pats)
M = F.win(0.5, T0)
print("error max |M+M^T-1| =", np.abs(M + M.T - 1).max())
clave = [(len(s), bordes(s)) for s in pats]
D = np.abs(M - 0.5)
n = len(pats)
malos = 0; margen = np.inf; maxmismo = 0.0
for i in range(n):
    for j in range(i + 1, n):
        if clave[i] == clave[j]:
            maxmismo = max(maxmismo, D[i, j])
        else:
            margen = min(margen, D[i, j])
            if D[i, j] < 1e-8:
                malos += 1
                if malos <= 10:
                    print("empate entre clases:", "".join(map(str, pats[i])), "".join(map(str, pats[j])), D[i, j])
print(f"L<={Lmax}: {n} patrones; pares misma clase max|Win-1/2| = {maxmismo:.2e}; "
      f"pares de clases distintas: min|Win-1/2| = {margen:.3e}; empates entre clases = {malos}")
