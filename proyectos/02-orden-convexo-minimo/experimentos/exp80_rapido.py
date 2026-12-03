"""Intento 55: aceleración EQUIVALENTE de hay_mejora (exp65) para la búsqueda R5.
hay_mejora(pts) depende sólo de: las sumas S de los puntos (en orden) y el multiconjunto de columnas;
las columnas constantes no cambian bajo permutación, así que sólo suman una constante a cada estado.
Se memoiza por (S, columnas no constantes ordenadas).  Además los estados de la programación dinámica se
guardan ORDENADOS: el conjunto de vectores de sumas alcanzables es cerrado por permutar los puntos (se aplica
la misma permutación a todas las columnas) y el criterio (sum f, sum S^2) es simétrico, así que basta un
representante por órbita.
Se reemplaza M.hay_mejora en tiempo de ejecución (exp65/exp71/exp76/exp78 no se tocan) y se controla
la equivalencia contra la versión original en puntos al azar (control()).
Uso: exp80_rapido.py control | exp80_rapido.py MOTOR c maxpts prof "x;y" ...   (MOTOR = exp78_r5_r3, exp76_r5_perezoso)"""
import itertools, sys, random
import exp65_prueba_ciclos as M

ORIGINAL = M.hay_mejora
_CACHE = {}

def hay_mejora_rapido(pts):
    S = tuple(sum(p) for p in pts)
    cols = [c for c in zip(*pts) if min(c) != max(c)]
    clave = (S, tuple(sorted(cols)))
    r = _CACHE.get(clave)
    if r is None:
        base = [s - sum(c[k] for c in cols) for k, s in enumerate(S)]  # aporte de las columnas constantes
        estados = {tuple(sorted(base))}
        for col in cols:
            perms = set(itertools.permutations(col))
            estados = {tuple(sorted(a + b for a, b in zip(e, pm))) for e in estados for pm in perms}
        r = any(M.mejora_o_neutro(list(S), list(e)) == "mejora" for e in estados)
        if len(_CACHE) > 2_000_000: _CACHE.clear()
        _CACHE[clave] = r
    return r

def control(n=3000, semilla=1):
    import exp67_mu_mayor_3 as E
    rnd = random.Random(semilla); malos = 0
    for i in range(n):
        c = rnd.choice([3, 4, 5, 6, 7]); M.f2 = E.fk(c)
        _CACHE.clear()   # la clave de la caché no incluye c: en el control se vacía en cada caso (el motor usa un solo c por proceso)
        k = rnd.choice([2, 3, 4]); d = rnd.randint(1, 5)
        pts = [tuple(rnd.choice([0, 0, 1, 2, 3]) for _ in range(d)) for _ in range(k)]
        if hay_mejora_rapido(pts) != ORIGINAL(pts): malos += 1
    return malos

M.hay_mejora = hay_mejora_rapido

if __name__ == "__main__":
    if sys.argv[1] == "control":
        print("discrepancias:", control(), "de 3000 (k <= 4 puntos, d <= 5 coordenadas)"); sys.exit()
    import importlib
    P = importlib.import_module(sys.argv[1])
    c = int(sys.argv[2]); mp = int(sys.argv[3]); prof = int(sys.argv[4])
    for arg in sys.argv[5:]:
        xs, ys = arg.split(";")
        x = tuple(int(v) for v in xs.split(",")); y = tuple(int(v) for v in ys.split(","))
        print("c=%d x=%s y=%s maxpts=%d (%s + hay_mejora memoizada) ->" % (c, x, y, mp, sys.argv[1]), P.probar(c, x, y, mp, prof), flush=True)
        for r in P.REG: print("    ", r, flush=True)
