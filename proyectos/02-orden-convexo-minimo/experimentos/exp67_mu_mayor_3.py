"""Experimento 67 (intentos 46-): vía para mu >= 3 con el motor de exp65, nivel c fijo.
pi*_c = minimizante lexicográfico de (E f_c, E S^2), f_c(s) = (s-c)_+, pmf decrecientes en {0..3}.
 (G) GAP(3,c): pi*_c no tiene a la vez x con S(x) <= c e y con S(y) >= c+2.  (No usa mu.)
 (B) cota inferior: si además mu >= c, pi*_c no tiene x con S(x) <= c-1. Como mu >= c hay un punto con S >= c+1, y por (G)
     es S(y) = c+1 y todo el soporte tiene S <= c+1.
Con (G) y (B), para mu en [c, c+1) el soporte de pi*_c está en {c, c+1}: es la suma mínima de dos puntos.
Raíces: catálogo de pares (x, y) módulo permutación, que cumplen Σ-CM y no admiten mejora de par (se calcula acá).
Rango de sumas de todo punto: [S(y) - 3, S(x) + 3] (Σ-CM frente a x y frente a y), además S <= c+1 en (B).
Opción "extremos": se elige x de suma MÍNIMA e y de suma MÁXIMA en el soporte (sigue siendo un par del catálogo,
porque min <= c y max >= c+2), y entonces todo el soporte tiene S en [S(x), S(y)].
Semántica (revisión de K3, revision_K3.md): todas las hipótesis de la búsqueda (presentes, exclusiones de rama,
'extremos': x de suma mínima e y de suma máxima del soporte) se refieren a un acoplamiento pi-barra en el
interior relativo de la cara lexicográficamente óptima; su soporte contiene al de todo óptimo, así que R3/R4
pueden usar exclusiones de rama y las conclusiones pasan a todo pi* por inclusión de soportes.
"""
import itertools, sys
import exp65_prueba_ciclos as M

def fk(c): return lambda s: max(s - c, 0)

def particiones(total_max, vmax=3):
    """Multiconjuntos de valores en 1..3 (ordenados desc) con suma <= total_max."""
    out = [()]
    for r in range(1, total_max + 1):
        for comb in itertools.combinations_with_replacement(range(vmax, 0, -1), r):
            if sum(comb) <= total_max: out.append(comb)
    return out

def par_valido(x, y):
    """Sin intercambio de bloque que mejore lexicográficamente (incluye Σ-CM)."""
    for a2, b2 in M.swaps_par(x, y):
        if M.mejora_o_neutro([sum(x), sum(y)], [sum(a2), sum(b2)]) == "mejora": return False
    return True

def catalogo(c, sx_rango, sy_rango):
    clases = set()
    for xs in particiones(max(sx_rango)):
        if sum(xs) not in sx_rango: continue
        k = len(xs)
        for yx in itertools.product(range(4), repeat=k):          # valores de y en las coordenadas de x
            for extra in particiones(max(sy_rango)):               # valores de y en coordenadas nuevas
                if any(v < 2 for v in extra): continue             # en coordenadas nuevas delta >= D >= 2
                x = tuple(xs) + (0,) * len(extra); y = tuple(yx) + tuple(extra)
                if sum(y) not in sy_rango: continue
                if par_valido(x, y):
                    clases.add(tuple(sorted(zip(x, y), reverse=True)))
    return sorted(clases)

def correr(c, parte, maxprof=10, media=False, extremos=False, solo=None):
    M.f2 = fk(c)
    if parte == "G":
        cl = catalogo(c, range(0, c + 1), range(c + 2, c + 7))
    else:
        cl = catalogo(c, range(0, c), [c + 1])
    print("c=%d parte %s: %d clases de pares" % (c, parte, len(cl))); sys.stdout.flush()
    todas = True
    for idx, cls in enumerate(cl):
        if solo is not None and idx not in solo: continue
        x = tuple(a for a, b in cls); y = tuple(b for a, b in cls)
        M.SMIN = max(sum(y) - 3, 0); M.SMAX = sum(x) + 3
        if parte == "B": M.SMAX = min(M.SMAX, c + 1)
        if extremos:  # x = punto de suma MÍNIMA del soporte, y = de suma MÁXIMA: todo el soporte en [S(x), S(y)]
            M.SMIN = max(M.SMIN, sum(x)); M.SMAX = min(M.SMAX, sum(y))
        M.MEDIA = c if media else None   # mu >= c (en G y en B: interesa mu en [c, c+1))
        M.MEDIA_SUP = (c + 1) if (media and parte == "G") else None   # en G, mu < c+1
        M.ESTAD.update(hojas=0, nodos=0, abiertas=[]); M.REG.clear()
        ok = M.buscar(M.Estado(len(x), [x, y], []), 0, [], maxprof)
        todas &= ok
        print("   x=%s y=%s: %s nodos %d hojas %d" % (x, y, "CERRADA" if ok else "ABIERTA", M.ESTAD["nodos"], M.ESTAD["hojas"]))
        if REGISTRO_ARCHIVO:   # hojas con sus lambda exactos (opción registro=archivo)
            with open(REGISTRO_ARCHIVO, "a", encoding="utf-8") as fh:
                fh.write("c=%d parte %s x=%s y=%s: %s" % (c, parte, x, y, "CERRADA" if ok else "ABIERTA") + chr(10))
                for r in M.REG: fh.write("   hoja %s" % (r,) + chr(10))
        if not ok: print("      abiertas:", M.ESTAD["abiertas"][:1])
        sys.stdout.flush()
    print("c=%d parte %s: %s" % (c, parte, "TODAS CERRADAS" if todas else "QUEDAN ABIERTAS"))

REGISTRO_ARCHIVO = None

if __name__ == "__main__":
    c = int(sys.argv[1]); parte = sys.argv[2]; media = "media" in sys.argv[3:]
    otros = sys.argv[3:]
    mp = next((int(a[5:]) for a in otros if a.startswith("prof=")), 10)
    REGISTRO_ARCHIVO = next((a[9:] for a in otros if a.startswith("registro=")), None)
    solo = next((set(map(int, a[5:].split(","))) for a in otros if a.startswith("solo=")), None)
    correr(c, parte, maxprof=mp, media=media, extremos="extremos" in otros, solo=solo)
