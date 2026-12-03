"""Experimento 69 (intento 49): ¿hay contraejemplo a GAP(3,3) en las clases duras con n chico?
MILP (exp57) con k = 3, n = 4 o 5, pmf decrecientes, x e y forzados en el soporte del lexicográfico (f_3, S^2),
opcionalmente mu <= 4 - eps."""
import sys
from exp57_hueco_general import resolver
casos = {"A": ((3, 0, 0, 0), (2, 3, 0, 0)), "B": ((3, 0, 0, 0), (3, 2, 0, 0)), "C": ((3, 0, 0, 0), (3, 3, 0, 0))}
if __name__ == "__main__":
    n = int(sys.argv[1]); mu = float(sys.argv[2]) if len(sys.argv) > 2 else 99
    for nom, (x, y) in casos.items():
        x = x + (0,) * (n - 4); y = y + (0,) * (n - 4)
        st, msg, sop, m = resolver(n, L=3, k=3, forzar=[x, y], alto=False, mu_max=mu, usarT=False, tlim=1500)
        print(nom, x, y, "->", "FACTIBLE (contraejemplo)" if sop else msg, flush=True)
        if sop:
            for p, w in sop: print("     ", p, sum(p), round(w, 5))
            print("     marginales:", [[round(v, 4) for v in mm] for mm in m], flush=True)
