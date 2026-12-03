"""Intento 59: L = 4, búsqueda sobre los VÉRTICES del cono de pmf no crecientes (uniformes en {0..k}) y sobre
mezclas ralas de vértices (2 vértices, pesos j/q).  Toda pmf no creciente en {0..L} es mezcla de las uniformes
U_k en {0..k}, k = 0..L; los casos extremos son los candidatos naturales a contraejemplo.
Para cada familia: (a) si mu >= 2, masa máxima en {floor mu, floor mu + 1}; (b) si T > 1, gap t* de existencia.
Uso: exp87_L4_vertices.py modo n_max [L] [q]   modo = vert | mezcla"""
import sys, itertools
from fractions import Fraction as Fr
from exp85_L4_lp import masa_dos_puntos, media, T
from lp_comun import gap

def U(k, L): return [Fr(1, k + 1) if v <= k else Fr(0) for v in range(L + 1)]
def mezcla(a, b, t, L): return [t * x + (1 - t) * y for x, y in zip(U(a, L), U(b, L))]

def revisar(margs, etiqueta):
    mu = media(margs); out = []
    if mu >= 2:
        c = int(mu); m2 = masa_dos_puntos(margs, c)
        if m2 < 1 - 1e-9: out.append("DOS-FALLA c=%d masa=%.6f" % (c, m2))
    if T(margs) > 1:
        t = gap(margs)[0]
        if t > 1e-9: out.append("SIN-MINIMO gap=%.3e" % t)
    print("%s mu=%s=%.4f T=%.3f %s" % (etiqueta, mu, float(mu), float(T(margs)), " ".join(out) or "ok"), flush=True)

if __name__ == "__main__":
    modo = sys.argv[1]; nmax = int(sys.argv[2]); L = int(sys.argv[3]) if len(sys.argv) > 3 else 4
    q = int(sys.argv[4]) if len(sys.argv) > 4 else 4
    if modo == "vert":
        for n in range(2, nmax + 1):
            for ks in itertools.combinations_with_replacement(range(1, L + 1), n):
                revisar([U(k, L) for k in ks], "U%s" % (ks,))
    else:
        piezas = [(a, b, Fr(j, q)) for a in range(0, L + 1) for b in range(a + 1, L + 1) for j in range(1, q)]
        for n in range(2, nmax + 1):
            for fam in itertools.combinations_with_replacement(piezas, n):
                revisar([mezcla(a, b, t, L) for a, b, t in fam], "M%s" % ([(a, b, str(t)) for a, b, t in fam],))
