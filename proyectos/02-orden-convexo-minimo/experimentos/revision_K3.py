"""Revisión independiente del Teorema K3 / Lema 8 (lema_sigma_cm.md, exp65). No importa código del autor.

  D. Re-verificación exacta (Fraction) de cada certificado de Farkas de exp65_registro.txt:
     se reconstruyen las exclusiones de rama desde la ruta, se recalcula el cierre de presentes por
     intercambios neutros y el conjunto de tipos NO excluidos con reglas propias:
       R1  intercambio de bloque con un presente que mejora (E f2, E S^2)  [enumeración directa de subconjuntos]
       R2  reordenamiento coordenada a coordenada de (t, q1, q2) que mejora [enumeración de sumas alcanzables]
       R3  intercambio neutro con un presente que produce un tipo excluido (punto fijo)
     y se verifica col(t) <= 0 en todos los tipos no excluidos y sum col(presentes) <= -1.
     Variante D': lo mismo pero SIN usar exclusiones de rama dentro de R3 ni en los presentes agregados por
     cierre (semántica "cualquier π* óptimo que contenga a los presentes"; ver revision_K3.md, punto (a)).
  E. Catálogo del Lema 5 por fuerza bruta (n <= 5): las 8 raíces y el caso S(x) = 1.
  F. Numérica independiente: instancias al azar con n <= 6, pmf decrecientes en {0..3}, T > 1, mu < 3.
     LP lexicográfico (E f2, luego E S^2) y después  max  P(S notin {1,2,3})  sobre TODA la cara óptima.
Uso: python revision_K3.py [n_instancias]
"""
import ast, itertools, re, sys, os
from fractions import Fraction
import numpy as np
from scipy.optimize import linprog

AQUI = os.path.dirname(os.path.abspath(__file__))
ok_all = True


def check(c, msg):
    global ok_all
    print(("OK   " if c else "FALLA") + "  " + msg, flush=True)
    ok_all &= bool(c)


def f2(s): return max(s - 2, 0)
def val(sums): return (sum(f2(s) for s in sums), sum(s * s for s in sums))


# ---------- tipos ----------
SMIN, SMAX = 2, 5
FRESCOS = [()] + [c for r in range(1, 6) for c in itertools.combinations_with_replacement((3, 2, 1), r) if sum(c) <= SMAX]


def tipos(K):
    out = []
    for spec in itertools.product(range(4), repeat=K):
        for fr in FRESCOS:
            if SMIN <= sum(spec) + sum(fr) <= SMAX: out.append((spec, fr))
    return out


def vec(t):  # materialización: una coordenada genérica fresca por valor
    return tuple(t[0]) + tuple(t[1])


def pad(p, L): return tuple(p) + (0,) * (L - len(p))


def tipo(v, K): return (tuple(v[:K]), tuple(sorted((a for a in v[K:] if a), reverse=True)))


# ---------- movimientos ----------
def block_swaps(a, b):
    d = [i for i in range(len(a)) if a[i] != b[i]]
    for r in range(1, len(d)):
        for I in itertools.combinations(d, r):
            a2, b2 = list(a), list(b)
            for i in I: a2[i], b2[i] = b[i], a[i]
            yield tuple(a2), tuple(b2)


def mejora_par(a, b):
    old = val([sum(a), sum(b)])
    return any(val([sum(a2), sum(b2)]) < old for a2, b2 in block_swaps(a, b))


def mejora_trio(a, b, c):
    old = val([sum(a), sum(b), sum(c)])
    reach = {(0, 0, 0)}
    for col in zip(a, b, c):
        ps = set(itertools.permutations(col))
        reach = {(r[0] + p[0], r[1] + p[1], r[2] + p[2]) for r in reach for p in ps}
    return any(val(list(r)) < old for r in reach)


def neutros(a, b):
    old = sorted([sum(a), sum(b)])
    return [(a2, b2) for a2, b2 in block_swaps(a, b) if sorted([sum(a2), sum(b2)]) == old]


def proy_excluido(t, K, excl):
    spec, fr = t
    for K0, (s0, f0) in excl:
        if tuple(spec[:K0]) == tuple(s0) and tuple(sorted([v for v in spec[K0:] if v] + list(fr), reverse=True)) == tuple(f0):
            return True
    return False


def cierre(P):
    P = list(dict.fromkeys(P)); i = 0
    cambio = True
    while cambio:
        cambio = False
        for a, b in itertools.combinations(list(P), 2):
            for a2, b2 in neutros(a, b):
                for z in (a2, b2):
                    if z not in P: P.append(z); cambio = True
    return P


def permitidos(K, P, excl, usar_rama_en_R3=True):
    T = tipos(K); Pt = {(p, ()) for p in P}
    ex = {}
    for t in T:
        if t in Pt: ex[t] = False; continue
        if proy_excluido(t, K, excl): ex[t] = "rama"; continue
        v = vec(t); L = len(v)
        if any(mejora_par(v, pad(q, L)) for q in P): ex[t] = "R1"; continue
        if any(mejora_trio(v, pad(q1, L), pad(q2, L)) for q1, q2 in itertools.combinations(P, 2)): ex[t] = "R2"; continue
        ex[t] = False
    prods = {}
    for t in T:
        if ex[t] or t in Pt: continue
        v = vec(t); L = len(v); s = set()
        for q in P:
            for a2, b2 in neutros(v, pad(q, L)):
                s.add(tipo(a2, K)); s.add(tipo(b2, K))
        prods[t] = s - Pt
    def malo(z):
        e = ex.get(z, "fuera")
        if e == "fuera": return True
        if e == "rama" and not usar_rama_en_R3: return False
        return bool(e)
    cambio = True
    while cambio:
        cambio = False
        for t, s in prods.items():
            if not ex[t] and any(malo(z) for z in s):
                ex[t] = "R3"; cambio = True
    return [t for t in T if not ex[t]], ex


def col(t, K, lam):
    ls = [lam[3 * k:3 * k + 3] for k in range(K)]; lg = [Fraction(0), lam[3 * K], lam[3 * K + 1]]
    h = lambda l, v: (l[v] if v < 3 else 0) - (l[v - 1] if v >= 1 else 0)
    return sum(h(ls[k], t[0][k]) for k in range(K)) + sum(h(lg, v) for v in t[1])


RAICES = {"C1": ((1, 1, 0), (1, 0, 3)), "C2": ((1, 1, 0), (1, 1, 2)), "C3": ((1, 1), (3, 1)), "C7": ((1, 1, 0), (1, 1, 3)),
          "C4": ((2, 0, 0), (0, 2, 2)), "C5": ((2, 0), (1, 3)), "C6": ((2, 0), (2, 2)), "C8": ((2, 0), (2, 3))}


def parte_D():
    print("== D. certificados de exp65_registro.txt (aritmética exacta) ==")
    txt = open(os.path.join(AQUI, "exp65_registro.txt"), encoding="utf-8").read().splitlines()
    clase = None; nhojas = 0; nok = 0; nok_estricto = 0; dif_cuenta = []
    for line in txt:
        m = re.match(r"(C\d) x=", line)
        if m: clase = m.group(1); continue
        m = re.match(r"\s+hoja (\[.*?\]): certificado de Farkas \(lambda exacto\) (\(.*\))$", line)
        if not m:
            if line.strip(): check(False, "línea no reconocida: " + line[:80])
            continue
        ruta = ast.literal_eval(m.group(1)); K, pres_log, ntip, lam = ast.literal_eval(m.group(2))
        lam = [Fraction(v) for v in lam]
        x, y = RAICES[clase]; Kc = len(x); P = [x, y]; excl = []
        for sg, t in ruta:
            if sg == "-": excl.append((Kc, t))
            else:
                P = [pad(p, Kc + len(t[1])) for p in P] + [vec(t)]; Kc += len(t[1])
        P = cierre([pad(p, Kc) for p in P])   # el motor cierra en cada nodo; el cierre final contiene a esos
        nhojas += 1
        assert Kc == K and len(lam) == 3 * K + 2 and all(l >= 0 for l in lam)
        just = set(map(tuple, pres_log)) <= set(P)
        for estricto in (False, True):
            # D' (estricto): R3 no puede invocar exclusiones de rama
            T, ex = permitidos(K, [tuple(p) for p in pres_log], excl, usar_rama_en_R3=not estricto)
            okc = all(col(t, K, lam) <= 0 for t in T) and sum(col((tuple(p), ()), K, lam) for p in pres_log) <= -1
            if not estricto:
                nok += okc and just
                if len(T) != ntip: dif_cuenta.append((clase, ruta, len(T), ntip))
                if not (okc and just):
                    print("   hoja", clase, ruta, "presentes justificados:", just, "certificado:", okc)
            else:
                nok_estricto += okc
                if not okc:
                    malos = [t for t in T if col(t, K, lam) > 0]
                    print("   D' hoja", clase, ruta, "tipos con col>0 sin exclusión de rama en R3:", malos[:4])
    check(nok == nhojas, f"D: {nok}/{nhojas} certificados verificados en Q con reglas propias (presentes justificados por cierre)")
    check(not dif_cuenta, f"D: cantidad de tipos permitidos coincide con el registro en todas las hojas {dif_cuenta[:3]}")
    print(f"   D': {nok_estricto}/{nhojas} hojas siguen cerrando sin usar exclusiones de rama en R3 (informativo)")


def parte_E():
    print("== E. catálogo del Lema 5 (raíces del Lema 8), fuerza bruta n <= 5 ==")
    def scm(x, y):
        n = len(x)
        for r in range(1, n):
            for I in itertools.combinations(range(n), r):
                d = sum(y[i] - x[i] for i in I); d2 = sum(y[i] - x[i] for i in range(n) if i not in I)
                if d * d2 > 0: return False
        return True
    clases = set()
    for n in range(1, 6):
        for x in itertools.product(range(4), repeat=n):
            if sum(x) > 2: continue
            for y in itertools.product(range(4), repeat=n):
                if sum(y) >= 4 and scm(x, y):
                    clases.add((sum(x), tuple(sorted((a, b) for a, b in zip(x, y) if (a, b) != (0, 0)))))
    c2 = {c for c in clases if c[0] == 2}
    esperado = {tuple(sorted(zip(x, y))) for x, y in RAICES.values()}
    esperado = {tuple(p for p in c if p != (0, 0)) for c in esperado}
    check({c[1] for c in c2} == esperado, f"Lema 5: con S(x)=2 hay {len(c2)} clases y coinciden con las 8 raíces de exp65")
    check({c for c in clases if c[0] < 2} == {(1, ((0, 3), (1, 1)))}, "Lema 5: S(x)<=1 sólo da x=e_m, y=e_m+3e_i (base del Lema 6)")


# ---------- F: numérica ----------
def lex_lp(ps, rng=None):
    n = len(ps)
    pts = list(itertools.product(range(4), repeat=n)); N = len(pts)
    S = np.array([sum(p) for p in pts], float)
    Aeq = []; beq = []
    for i in range(n):
        for v in range(4):
            Aeq.append([1.0 if p[i] == v else 0.0 for p in pts]); beq.append(ps[i][v])
    Aeq = np.array(Aeq); beq = np.array(beq)
    c1 = np.maximum(S - 2, 0)
    r1 = linprog(c1, A_eq=Aeq, b_eq=beq, bounds=(0, None), method="highs")
    m2 = r1.fun
    A2 = np.vstack([c1]); b2 = [m2 + 1e-10]
    r2 = linprog(S ** 2, A_ub=A2, b_ub=b2, A_eq=Aeq, b_eq=beq, bounds=(0, None), method="highs")
    A3 = np.vstack([c1, S ** 2]); b3 = [m2 + 1e-10, r2.fun + 1e-10]
    fuera = ((S < 1) | (S > 3)).astype(float)
    r3 = linprog(-fuera, A_ub=A3, b_ub=b3, A_eq=Aeq, b_eq=beq, bounds=(0, None), method="highs")
    # además: m_k de cada k, para chequear que la cara óptima alcanza todos a la vez (orden convexo)
    return m2, -r3.fun, r3.x, S


def parte_F(ninst):
    print("== F. LP lexicográfico, n <= 6, máximo de P(S fuera de {1,2,3}) sobre la cara óptima ==")
    rng = np.random.default_rng(20261202)
    peor = 0.0; hechos = 0; cont = {}
    while hechos < ninst:
        n = 2 + hechos % 5          # cuota pareja por n
        ps = []
        for _ in range(n):
            kind = rng.integers(4)
            if kind == 0: w = np.sort(rng.random(4))[::-1]
            elif kind == 1: w = np.array([1, 1, 1, 1.0]) + np.sort(rng.random(4))[::-1] * 0.05
            elif kind == 2: w = np.sort(rng.dirichlet(np.ones(4) * 0.5))[::-1]
            else: w = np.array([1.0, 1.0, 1.0, rng.random()])
            w = w / w.sum()
            al = rng.random() * max(0.0, 1 - 2.5 / n)   # mezcla con delta_0 (sigue decreciente) para que mu < 3 con n grande
            w = (1 - al) * w; w[0] += al
            ps.append(w)
        T = sum(1 - p[0] for p in ps); mu = sum(p @ np.arange(4) for p in ps)
        if not (T > 1 and mu < 3): continue
        m2, fuera, xx, S = lex_lp(ps)
        peor = max(peor, fuera); hechos += 1; cont[n] = cont.get(n, 0) + 1
    check(peor < 1e-7, f"F: {hechos} instancias ({dict(sorted(cont.items()))}): máx P(S∉{{1,2,3}}) sobre la cara óptima = {peor:.1e}")


if __name__ == "__main__":
    parte_E()
    parte_D()
    parte_F(int(sys.argv[1]) if len(sys.argv) > 1 else 300)
    print("\nRESULTADO:", "TODO OK" if ok_all else "HAY FALLAS")
