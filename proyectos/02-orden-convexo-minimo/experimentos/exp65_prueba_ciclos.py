"""Experimento 65 (intentos 44-): prueba mecánica de GAP(3,2) en el caso S_min = 2, para TODO n.

Contexto (lema_sigma_cm.md). pi* = minimizante lexicográfico de (E f_2, E S^2), pmf decrecientes en {0..3},
S >= 2 c.s. Se quiere: no hay a la vez x con S(x) = 2 e y con S(y) >= 4. Por el Lema 5, (x, y) cae en una de 8
clases; cada clase es una raíz del árbol de búsqueda.

Abstracción independiente de n. Coordenadas "especiales" (las de x, y y las de los puntos que se agregan),
y coordenadas "genéricas" (todas las demás, en cualquier cantidad). Un TIPO es (valores en especiales,
multiconjunto de valores no nulos en genéricas distintas). Todo punto del soporte tiene 2 <= S <= 5 (Lema 5,
frente a x).

Reglas (todas válidas para cualquier acoplamiento lexicográficamente óptimo cuyo soporte contenga al
conjunto PRESENTE de puntos concretos):
  R1  un tipo t que con algún presente q admite un intercambio de bloque que mejora (E f_2, E S^2)
      lexicográficamente no puede estar en el soporte;
  R2  ídem con reordenamientos de t y dos presentes (ciclos de 3 puntos);
  R3  si un intercambio entre t y un presente q es NEUTRO (mismas sumas), el acoplamiento pi' que resulta
      también es óptimo y contiene al conjunto presente, a t, t' y q'; si t' o q' están excluidos, t también;
  R4  los presentes se cierran por intercambios neutros entre ellos (se agregan los puntos nuevos), y si
      entre presentes hay una mejora (pares, ciclos de 3 o de 4), la rama es imposible.
Certificado de hoja (Farkas): multiplicadores lambda >= 0 en las desigualdades de monotonía
  especiales c:  p_c(v) - p_c(v+1) >= 0, v = 0, 1, 2;
  genéricas:     sum_j [p_j(v) - p_j(v+1)] >= 0, sólo v = 1, 2 (con v = 0 aparecería un término que crece con n);
tales que la columna de cada tipo permitido sea <= 0 y la suma de las columnas de los presentes sea <= -1
(cada presente tiene masa > 0, así que alguna columna presente es < 0). Entonces sum_t pi_t col(t) < 0,
contra la suma de desigualdades >= 0. El certificado se verifica en aritmética EXACTA (Fraction).
Si no hay certificado, se ramifica sobre un tipo t: (a) t excluido; (b) t presente (sus coordenadas
genéricas pasan a ser especiales nuevas)."""
import itertools, sys
from fractions import Fraction
import numpy as np
from scipy.optimize import linprog

SMIN, SMAX = 2, 5
MONO = "completa"   # "p0p1" para el control negativo
MEDIA = None        # si es un número c0, se puede usar también mu >= c0: sum_t pi_t (S(t) - c0) >= 0
MEDIA_SUP = None    # si es un número c1, se puede usar también mu <= c1: sum_t pi_t (c1 - S(t)) >= 0

def f2(s): return max(s - 2, 0)

def mejora_o_neutro(viejos, nuevos):
    """Compara (sum f2, sum S^2): devuelve 'mejora', 'neutro' o None."""
    a = (sum(f2(s) for s in viejos), sum(s * s for s in viejos))
    b = (sum(f2(s) for s in nuevos), sum(s * s for s in nuevos))
    if b < a: return "mejora"
    if b == a: return "neutro"
    return None

def materializar(t, K):
    """Tipo -> vector concreto: especiales + una coordenada genérica nueva por cada valor fresco."""
    spec, fresh = t
    return tuple(spec) + tuple(fresh)

def tipo_de(vec, K):
    """Vector sobre K especiales + extras -> tipo (los extras son genéricas)."""
    return (tuple(vec[:K]), tuple(sorted((v for v in vec[K:] if v), reverse=True)))

def todos_los_tipos(K):
    out = []
    frescos = [()]
    for r in range(1, SMAX + 1):
        for c in itertools.combinations_with_replacement((3, 2, 1), r):
            if sum(c) <= SMAX: frescos.append(tuple(c))
    for spec in itertools.product(range(4), repeat=K):
        s0 = sum(spec)
        if s0 > SMAX: continue
        for fr in frescos:
            s = s0 + sum(fr)
            if SMIN <= s <= SMAX: out.append((spec, fr))
    return out

def swaps_par(a, b):
    """Todos los intercambios de bloque entre vectores a, b (misma longitud): (a', b')."""
    idx = [i for i in range(len(a)) if a[i] != b[i]]
    for r in range(1, len(idx)):
        for I in itertools.combinations(idx, r):
            a2 = list(a); b2 = list(b)
            for i in I: a2[i], b2[i] = b[i], a[i]
            yield tuple(a2), tuple(b2)

def reordenamientos(pts):
    """Reordenamientos coordenada a coordenada de una lista de vectores (sin el trivial)."""
    cols = list(zip(*pts))
    vivas = [c for c in range(len(cols)) if len(set(cols[c])) > 1]
    opciones = [sorted(set(itertools.permutations(cols[c]))) for c in vivas]
    for elec in itertools.product(*opciones):
        nuevos = [list(p) for p in pts]
        for c, perm in zip(vivas, elec):
            for k in range(len(pts)): nuevos[k][c] = perm[k]
        yield [tuple(p) for p in nuevos]

def hay_mejora(pts):
    """¿Algún reordenamiento coordenada a coordenada mejora (E f_2, E S^2)?  Sólo importan las sumas nuevas:
    programación dinámica sobre las coordenadas con estado = vector de sumas parciales (equivale a recorrer
    todos los reordenamientos, como hace reordenamientos(), pero en tiempo polinomial)."""
    S = [sum(p) for p in pts]
    estados = {tuple([0] * len(pts))}
    for col in zip(*pts):
        perms = set(itertools.permutations(col))
        estados = {tuple(a + b for a, b in zip(e, pm)) for e in estados for pm in perms}
    return any(mejora_o_neutro(S, list(e)) == "mejora" for e in estados)

def hay_mejora_lento(pts):
    S = [sum(p) for p in pts]
    for nuevos in reordenamientos(pts):
        if mejora_o_neutro(S, [sum(p) for p in nuevos]) == "mejora": return True
    return False

def pad(p, K): return tuple(p) + (0,) * (K - len(p))

class Estado:
    def __init__(self, K, presentes, excluidos):
        self.K = K
        self.presentes = [pad(p, K) for p in presentes]
        self.excluidos = list(excluidos)   # lista de (K_viejo, tipo)
    def excluido_por_rama(self, t):
        spec, fr = t
        for K0, (s0, f0) in self.excluidos:
            # proyección al sistema viejo: los valores en especiales nuevos pasan a frescos
            if tuple(spec[:K0]) != s0: continue
            if tuple(sorted([v for v in spec[K0:] if v] + list(fr), reverse=True)) == f0: return True
        return False

def cerrar_presentes(est, tope=40):
    """R4: cierre por neutros entre presentes; devuelve False si hay contradicción (mejora)."""
    P = list(dict.fromkeys(est.presentes))
    cambio = True
    while cambio:
        cambio = False
        for a, b in itertools.combinations(P, 2):
            for a2, b2 in swaps_par(a, b):
                r = mejora_o_neutro([sum(a), sum(b)], [sum(a2), sum(b2)])
                if r == "mejora": return False
                if r == "neutro":
                    for z in (a2, b2):
                        if z not in P and SMIN <= sum(z) <= SMAX:
                            P.append(z); cambio = True
                        elif not (SMIN <= sum(z) <= SMAX): return False
            if len(P) > tope: break
        if len(P) > tope: break
    for r in (3, 4):
        for grupo in itertools.combinations(P, r):
            if hay_mejora(list(grupo)): return False
    est.presentes = P
    return True

def permitidos(est):
    K = est.K; P = est.presentes
    tipos = [t for t in todos_los_tipos(K) if not est.excluido_por_rama(t)]
    pres_tipos = {(p, ()) for p in P}
    ok = {}
    for t in tipos:
        if t in pres_tipos: ok[t] = True; continue
        v = materializar(t, K); L = len(v); malo = False
        for q in P:
            if hay_mejora([v, pad(q, L)]): malo = True; break   # R1 (pares = intercambios de bloque)
        if not malo:
            for q1, q2 in itertools.combinations(P, 2):
                if hay_mejora([v, pad(q1, L), pad(q2, L)]): malo = True; break
        ok[t] = not malo
    # R3: punto fijo con intercambios neutros. Se precalculan, para cada tipo vivo, los tipos que producen sus
    # intercambios neutros con los presentes; después el punto fijo es barato.
    productos = {}
    for t in tipos:
        if not ok.get(t) or t in pres_tipos: continue
        v = materializar(t, K); L = len(v); prods = set()
        for q in P:
            qq = pad(q, L)
            for a2, b2 in swaps_par(v, qq):
                if mejora_o_neutro([sum(v), sum(qq)], [sum(a2), sum(b2)]) == "neutro":
                    prods.add(tipo_de(a2, K)); prods.add(tipo_de(b2, K))
        productos[t] = prods - pres_tipos
    cambio = True
    while cambio:
        cambio = False
        for t, prods in productos.items():
            if ok.get(t) and any(not ok.get(tz, False) for tz in prods):
                ok[t] = False; cambio = True
    return [t for t in tipos if ok.get(t)]

def columna(t, K, lam_s, lam_g):
    spec, fr = t
    def h(lam, v):  # coeficiente de p(v) en sum_v lam_v (p(v) - p(v+1))
        return (lam[v] if v < 3 else 0) - (lam[v - 1] if v >= 1 else 0)
    c = sum(h(lam_s[k], spec[k]) for k in range(K))
    c += sum(h(lam_g, v) for v in fr)
    return c

def certificado(est, tipos):
    """LP: lam_s[k][v] >= 0 (v=0..2), lam_g[1], lam_g[2] >= 0 (lam_g[0] = 0); col(t) <= 0, col(x) <= -1."""
    K = est.K; base = 3 * K + 2; nv = base + 2
    def fila(t):
        spec, fr = t; r = np.zeros(nv)
        r[base] = sum(spec) + sum(fr) - (MEDIA or 0)
        r[base + 1] = (MEDIA_SUP or 0) - sum(spec) - sum(fr)
        for k in range(K):
            v = spec[k]
            if v < 3: r[3 * k + v] += 1
            if v >= 1: r[3 * k + v - 1] -= 1
        for v in fr:
            if v in (1, 2): r[3 * K + v - 1] += 1
            if v in (2, 3): r[3 * K + v - 2] -= 1
        return r
    A = [fila(t) for t in tipos]; b = [0.0] * len(tipos)
    pres = [(p, ()) for p in est.presentes]
    A.append(sum(fila(p) for p in pres)); b.append(-1.0)   # suma de columnas de los presentes <= -1
    A = np.array(A); b = np.array(b)
    cotas = [(0, None)] * nv
    if MEDIA is None: cotas[base] = (0, 0)
    if MEDIA_SUP is None: cotas[base + 1] = (0, 0)
    if MONO == "p0p1":  # control negativo: sólo p_c(0) >= p_c(1) en especiales, nada en genéricas
        cotas = [(0, None) if (i < 3 * K and i % 3 == 0) else (0, 0) for i in range(nv)]
        cotas[base] = (0, None) if MEDIA is not None else (0, 0)
        cotas[base + 1] = (0, None) if MEDIA_SUP is not None else (0, 0)
    r = linprog(np.ones(nv), A_ub=A, b_ub=b, bounds=cotas, method="highs")  # vértice
    if r.status != 0: return None
    def verifica(lam):
        lam = [max(v, Fraction(0)) for v in lam]
        lam_s = [lam[3 * k: 3 * k + 3] for k in range(K)]; lam_g = [Fraction(0), lam[3 * K], lam[3 * K + 1]]
        nu = lam[base] if MEDIA is not None else 0
        nu2 = lam[base + 1] if MEDIA_SUP is not None else 0
        col = lambda t: (columna(t, K, lam_s, lam_g) + nu * (sum(t[0]) + sum(t[1]) - (MEDIA or 0))
                         + nu2 * ((MEDIA_SUP or 0) - sum(t[0]) - sum(t[1])))
        return all(col(t) <= 0 for t in tipos) and sum(col(p) for p in pres) < 0
    for den in (10 ** 3, 10 ** 6, 10 ** 9):
        lam = [Fraction(v).limit_denominator(den) for v in r.x]
        if verifica(lam): return lam
    # reconstrucción exacta del vértice: filas activas (restricciones y cotas) y eliminación gaussiana en Q
    filas = []
    holg = b - A @ r.x
    for a_, b_, h_ in zip(A, b, holg):
        if abs(h_) < 1e-7: filas.append(([Fraction(int(round(v))) for v in a_], Fraction(int(round(b_)))))
    for i in range(nv):
        if r.x[i] < 1e-9:
            e = [Fraction(0)] * nv; e[i] = Fraction(1); filas.append((e, Fraction(0)))
    # elegir nv filas independientes
    base = []; M = []
    for fila_, rhs in filas:
        cand = M + [fila_ + [rhs]]
        if rango(cand, nv) > len(M): M.append(fila_ + [rhs])
        if len(M) == nv: break
    if len(M) < nv: return "inexacto"
    lam = resolver_exacto(M, nv)
    if lam is not None and verifica(lam): return lam
    return "inexacto"

def rango(M, nv):
    M = [list(f[:nv]) for f in M]; r = 0
    for c in range(nv):
        piv = next((i for i in range(r, len(M)) if M[i][c] != 0), None)
        if piv is None: continue
        M[r], M[piv] = M[piv], M[r]
        for i in range(len(M)):
            if i != r and M[i][c] != 0:
                f = M[i][c] / M[r][c]; M[i] = [a - f * b_ for a, b_ in zip(M[i], M[r])]
        r += 1
    return r

def resolver_exacto(M, nv):
    M = [list(f) for f in M]
    for c in range(nv):
        piv = next((i for i in range(c, nv) if M[i][c] != 0), None)
        if piv is None: return None
        M[c], M[piv] = M[piv], M[c]
        for i in range(nv):
            if i != c and M[i][c] != 0:
                f = M[i][c] / M[c][c]; M[i] = [a - f * b_ for a, b_ in zip(M[i], M[c])]
    return [M[i][nv] / M[i][i] for i in range(nv)]

def primal(est, tipos, eps=1e-6):
    """Ley sobre tipos con monotonía (genéricas agregadas) y presentes con masa >= eps: guía la ramificación."""
    K = est.K; N = len(tipos); Aub = []; bub = []
    for k in range(K):
        for v in range(3):
            Aub.append([(t[0][k] == v + 1) - (t[0][k] == v) for t in tipos]); bub.append(0)
    for v in (1, 2):
        Aub.append([t[1].count(v + 1) - t[1].count(v) for t in tipos]); bub.append(0)
    if MEDIA is not None:      # mu >= MEDIA
        Aub.append([MEDIA - sum(t[0]) - sum(t[1]) for t in tipos]); bub.append(0)
    if MEDIA_SUP is not None:  # mu <= MEDIA_SUP
        Aub.append([sum(t[0]) + sum(t[1]) - MEDIA_SUP for t in tipos]); bub.append(0)
    for p in est.presentes:
        if (p, ()) in tipos:
            Aub.append([-1.0 if t == (p, ()) else 0 for t in tipos]); bub.append(-eps)
    r = linprog(np.zeros(N), A_ub=np.array(Aub, float), b_ub=bub, A_eq=[np.ones(N)], b_eq=[1], bounds=(0, None), method="highs")
    return None if r.status != 0 else r.x

ESTAD = {"hojas": 0, "nodos": 0, "abiertas": []}
REG = []

def buscar(est, prof, ruta, maxprof):
    ESTAD["nodos"] += 1
    if not cerrar_presentes(est):
        ESTAD["hojas"] += 1; REG.append((ruta, "mejora entre presentes", est.presentes)); return True
    tipos = permitidos(est)
    malos = [p for p in est.presentes if (p, ()) not in tipos]
    if malos:
        ESTAD["hojas"] += 1; REG.append((ruta, "presente excluido por R1-R3", (est.presentes, malos))); return True   # un presente quedó excluido: contradicción
    c = certificado(est, tipos)
    if c is not None and c != "inexacto":
        ESTAD["hojas"] += 1
        REG.append((ruta, "certificado de Farkas (lambda exacto)", (est.K, est.presentes, len(tipos), [str(v) for v in c])))
        return True
    if prof >= maxprof:
        ESTAD["abiertas"].append((ruta, est.K, est.presentes)); return False
    x = primal(est, tipos)
    if x is None:
        # el LP primal es infactible pero el certificado falló por redondeo: tratar como abierta
        ESTAD["abiertas"].append((ruta + ["redondeo"], est.K, est.presentes)); return False
    pres = {(p, ()) for p in est.presentes}
    cand = sorted(((w, t) for w, t in zip(x, tipos) if w > 1e-9 and t not in pres), reverse=True)
    if not cand:
        ESTAD["abiertas"].append((ruta + ["sin candidato"], est.K, est.presentes)); return False
    t = cand[0][1]
    # rama (b): t presente
    spec, fr = t; K2 = est.K + len(fr)
    nuevo = tuple(spec) + tuple(fr)
    e2 = Estado(K2, est.presentes + [nuevo], est.excluidos)
    ok_b = buscar(e2, prof + 1, ruta + [("+", t)], maxprof)
    # rama (a): t excluido
    e1 = Estado(est.K, est.presentes, est.excluidos + [(est.K, t)])
    ok_a = buscar(e1, prof + 1, ruta + [("-", t)], maxprof)
    return ok_a and ok_b

RAICES = {  # (x, y) sobre las especiales; x primero
    "C1": ((1, 1, 0), (1, 0, 3)), "C2": ((1, 1, 0), (1, 1, 2)), "C3": ((1, 1), (3, 1)), "C7": ((1, 1, 0), (1, 1, 3)),
    "C4": ((2, 0, 0), (0, 2, 2)), "C5": ((2, 0), (1, 3)), "C6": ((2, 0), (2, 2)), "C8": ((2, 0), (2, 3))}

if __name__ == "__main__":
    if "--control" in sys.argv: MONO = "p0p1"; sys.argv.remove("--control")
    maxprof = int(sys.argv[1]) if len(sys.argv) > 1 else 10
    salida = open("exp65_registro.txt", "w", encoding="utf-8")
    for nom in (sys.argv[2:] or RAICES):
        x, y = RAICES[nom]
        ESTAD.update(hojas=0, nodos=0, abiertas=[]); REG.clear()
        ok = buscar(Estado(len(x), [x, y], []), 0, [], maxprof)
        linea = "%s x=%s y=%s: %s, nodos %d, hojas %d, abiertas %d" % (nom, x, y, "CERRADA" if ok else "ABIERTA",
                                                                    ESTAD["nodos"], ESTAD["hojas"], len(ESTAD["abiertas"]))
        print(linea); sys.stdout.flush(); salida.write(linea + chr(10))
        for ruta, motivo, datos in REG: salida.write("   hoja %s: %s %s" % (ruta, motivo, datos) + chr(10))
    salida.close()
