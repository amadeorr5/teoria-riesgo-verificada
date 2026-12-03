"""Revisión 4 (independiente): Teorema 6 de INMERSION_INFCONV.md.  Todo en racionales exactos, sin código del
proyecto.  Ver ../revision_4.md.

Partes:
  S   calculadora exacta de S_E para E = L' ∪ R' (l = |L'|, r = |R'|): F ⊆ E sólo importa por
      (α, β) = (|F∩L'|, |F∩R'|) ∈ [0,l]×[0,r] (densidades constantes, Lebesgue no atómica); u = α+β,
      v' = (l-α)/2 + 3(r-β)/2.  Se recorta el polígono de (α,β) y se minimiza u+v' en los vértices.
      Comprueba el Lema 8 (forma exacta y unicidad del reparto) y que TODO S_E es semirrecta, ℝ o ∅.
  T   eventos de prueba C_a, O_a: (H), forma de S, valores de ρ por el Lema 7, y el encadenamiento final.
  A   asignaciones explícitas (Ω discretizado en N celdas) evaluadas con un ΛVaR exacto propio: cotas
      superiores alcanzadas; asignaciones al azar nunca bajan de los valores del Lema 7 (control de cotas inferiores).
  U   sin la muesca (Λ2 = Λ1) O_a pasa a ser cerrado: la muesca es esencial.
  V   la muesca cambia ρ2 en la convención del paper (≤), y es invisible con desigualdad estricta.
"""
import itertools, random, sys
from fractions import Fraction as Fr

D = Fr(1, 100); M = Fr(7, 20); Y0 = Fr(-9, 40); V0 = Fr(9, 40); MUESCA = Fr(9, 80)
FALLAS = []
def check(c, msg):
    print(("OK  " if c else "MAL ") + msg, flush=True)
    if not c: FALLAS.append(msg)

def Lam1(y):
    if y <= -M: return M
    if y >= -D: return D
    return -y

def Lam2(y, muesca=True):
    return MUESCA if (muesca and y == Y0) else Lam1(y)

# ------------------------------------------------------------------ conjuntos de nivel
def nivel(i, p, estricta=False, muesca=True):
    """{Λ_i >= p} (o {Λ_i > p}): 'R' (ℝ), 'E' (vacío) o (t, cerrado, punto_quitado)."""
    if not estricta:
        if p <= D: return "R"
        if p > M: return "E"
        t, cer = -p, True
        quit = Y0 if (i == 2 and muesca and p > MUESCA and Y0 <= t) else None
    else:
        if p < D: return "R"
        if p >= M: return "E"
        t, cer = -p, False
        quit = Y0 if (i == 2 and muesca and p >= MUESCA and Y0 < t) else None
    return (t, cer, quit)

# chequeo de nivel() contra Λ en puntos de prueba
def parte_nivel():
    pts = sorted({Fr(k, 400) for k in range(-400, 101)} | {Y0, -M, -D, -V0})
    ps = sorted({Fr(k, 400) for k in range(0, 401)} | {D, M, MUESCA, V0})
    malos = 0
    for i in (1, 2):
        for est in (False, True):
            for p in ps:
                L = nivel(i, p, est)
                for y in pts:
                    lam = Lam1(y) if i == 1 else Lam2(y)
                    dentro = lam > p if est else lam >= p
                    if L == "R": f = True
                    elif L == "E": f = False
                    else:
                        t, cer, q = L; f = (y < t or (cer and y == t)) and y != q
                    malos += f != dentro
    check(malos == 0, "nivel: conjuntos de nivel (≥ y >) de Λ1, Λ2 coinciden con la definición puntual")

# ------------------------------------------------------------------ polígonos exactos
def recortar(poli, a, b, c):
    """poli ∩ {a·α + b·β <= c} (Sutherland-Hodgman, exacto)."""
    out = []
    n = len(poli)
    for k in range(n):
        P, Q = poli[k], poli[(k + 1) % n]
        fp = a * P[0] + b * P[1] - c; fq = a * Q[0] + b * Q[1] - c
        if fp <= 0: out.append(P)
        if (fp < 0 < fq) or (fq < 0 < fp):
            t = fp / (fp - fq); out.append((P[0] + t * (Q[0] - P[0]), P[1] + t * (Q[1] - P[1])))
    res = []
    for p in out:
        if not res or res[-1] != p: res.append(p)
    if len(res) > 1 and res[0] == res[-1]: res.pop()
    return res

def uv(l, r, p):
    a, b = p; return a + b, (l - a) / 2 + 3 * (r - b) / 2

def S_E(l, r, muesca=True):
    """S_E exacto para E con |E∩L| = l, |E∩R| = r.  Devuelve 'R', 'E' o (a, cerrado, minimizadores)."""
    caja = [(Fr(0), Fr(0)), (l, Fr(0)), (l, r), (Fr(0), r)]
    # u = α+β ;  v' = l/2 + 3r/2 - α/2 - 3β/2
    def h_u_le(c): return (1, 1, c)
    def h_u_ge(c): return (-1, -1, -c)
    k = l / 2 + 3 * r / 2
    def h_v_le(c): return (Fr(-1, 2), Fr(-3, 2), c - k)
    def h_v_ge(c): return (Fr(1, 2), Fr(3, 2), k - c)
    def corta(hs):
        P = caja
        for h in hs:
            if not P: break
            P = recortar(P, *h)
        return P
    if corta([h_u_le(D), h_v_le(M)]) or corta([h_u_le(M), h_v_le(D)]): return "R"
    P = corta([h_u_ge(D), h_u_le(M), h_v_ge(D), h_v_le(M)])
    if not P: return "E"
    vals = [sum(uv(l, r, p)) for p in P]; m = min(vals)
    cara = [p for p, v in zip(P, vals) if v == m]
    # puntos de la cara minimizante (vértice o segmento) que cumplen u > δ, v' > δ (aporte no vacío)
    muestras = cara if len(cara) == 1 else [tuple(cara[0][j] + t * (cara[-1][j] - cara[0][j]) for j in (0, 1))
                                             for t in [Fr(s, 8) for s in range(9)]]
    buenos = [p for p in muestras if uv(l, r, p)[0] > D and uv(l, r, p)[1] > D]
    if not buenos:
        # el ínfimo sólo se acerca: aún así sup = -m si Q es denso en el polígono cerrado (área > 0)
        return (-m, False, cara)
    cerrado = any(uv(l, r, p)[1] != V0 or not muesca for p in buenos)
    return (-m, cerrado, cara)

def parte_S():
    # Lema 8 en una grilla de eventos que cumplen (H)
    malos = 0; nH = 0; unic = 0
    grid = [Fr(k, 80) for k in range(0, 41)]
    for l in grid:
        for r in grid:
            v = l / 2
            H = D < r <= M and D < v <= M and v + Fr(3, 2) * r > M + Fr(3, 2) * D and l + r > M + 2 * D
            S = S_E(l, r)
            if S in ("R", "E"):
                if H: malos += 1
                continue
            a, cer, cara = S
            if H:
                nH += 1
                if a != -(r + v) or cer != (v != V0): malos += 1
                if cara != [(Fr(0), r)]: unic += 1      # minimizador único: F = R' (α = 0, β = r)
    check(malos == 0 and unic == 0, f"S: Lema 8 en {nH} eventos (H) de la grilla 1/80: S_E = (-∞, -(r+v)] salvo v = v0, abierto; reparto óptimo único F = R'")
    # Ω nunca aceptable; S_∅ = ℝ; y el caso límite de (H): u <= δ o v' <= δ no aportan
    check(S_E(Fr(1, 2), Fr(1, 2)) == "E" and S_E(Fr(0), Fr(0)) == "R", "S: S_Ω = ∅ (Ω nunca aceptable) y S_∅ = ℝ")
    # (H) es suficiente pero el borde importa: eventos que violan sólo v + 3r/2 > M + 3δ/2 tienen S_E = ℝ
    l, r = Fr(0), Fr(3, 40)    # v = 0: u = 0 deja v' = 9/80 <= M y A = ℝ
    check(S_E(l, r) == "R", "S: sin (H) (p. ej. E ⊆ R chico) S_E = ℝ: la forma exacta del Lema 8 necesita (H)")

# ------------------------------------------------------------------ eventos de prueba
def C(a): return (Fr(2, 5), -a - Fr(1, 5))
def O(a): return (Fr(9, 20), -a - Fr(9, 40))

def rho_lema7(E, c, k, muesca=True):
    S = S_E(*E, muesca=muesca)
    if S == "R": return c
    if S == "E": return c + k
    a, cer, _ = S
    return c if (c < a or (cer and c == a)) else c + k

def H(E):
    l, r = E; v = l / 2
    return 0 <= l <= Fr(1, 2) and 0 <= r <= Fr(1, 2) and D < r <= M and D < v <= M and v + Fr(3, 2) * r > M + Fr(3, 2) * D and l + r > M + 2 * D

def parte_T():
    As = [Fr(-1, 2) + Fr(k, 400) for k in range(0, 21)]   # [-1/2, -9/20]
    ok = True; cadena = True
    for a in As:
        ok &= H(C(a)) and H(O(a))
        sc, so = S_E(*C(a)), S_E(*O(a))
        ok &= sc[0] == a and sc[1] and so[0] == a and not so[1]
        k = Fr(1, 10)
        ok &= rho_lema7(C(a), a, k) == a and rho_lema7(O(a), a, a + k - a) == a + k
    for a1, a in itertools.combinations(As, 2):      # a1 < a
        c = (a1 + a) / 2; k = a - c
        cadena &= rho_lema7(O(a), c, k) == c and rho_lema7(C(a1), c, k) == c + k
    check(ok, f"T: para {len(As)} valores a ∈ [-1/2, -9/20]: C_a y O_a cumplen (H), S_C = (-∞,a], S_O = (-∞,a), ρ(a+k1_C) = a, ρ(a+k1_O) = a+k")
    check(cadena, f"T: para {len(As)*(len(As)-1)//2} pares a' < a, c ∈ (a',a), c+k = a: ρ(c+k1_O_a) = c y ρ(c+k1_C_a') = c+k")

# ------------------------------------------------------------------ ΛVaR exacto para variables simples
N = 40
def masas(i):
    return [Fr(1, N)] * N if i == 1 else [Fr(1, 2 * N) if j < N // 2 else Fr(3, 2 * N) for j in range(N)]
P1, P2 = masas(1), masas(2)

def var(i, X, estricta=False, muesca=True):
    P = P1 if i == 1 else P2
    zs = sorted(set(X))
    for j, z in enumerate(zs):
        p = sum(m for x, m in zip(X, P) if x > z)
        z2 = zs[j + 1] if j + 1 < len(zs) else None
        L = nivel(i, p, estricta, muesca)
        if L == "E": continue
        if L == "R": return z
        t, cer, q = L
        if z < t or (cer and z == t):
            if z != q or z < t: return z          # si z es el punto quitado, z+ε está (z < t)
        # z > t (o z = t no incluido): vacío en este tramo
    raise RuntimeError

def evento(l, r):
    """celdas: L = 0..N/2-1, R = N/2..N-1 (cada una 1/N)."""
    nl, nr = int(l * N), int(r * N)
    assert Fr(nl, N) == l and Fr(nr, N) == r
    return set(range(nl)), set(range(N // 2, N // 2 + nr))

def parte_A(n_azar=4000):
    rng = random.Random(4); ok = True; peor = []
    for a in (Fr(-1, 2), Fr(-9, 20)):
        for nombre, E in (("C", C(a)), ("O", O(a))):
            Lp, Rp = evento(*E); Ecel = Lp | Rp; k = Fr(1, 10)
            X = [a + (k if j in Ecel else 0) for j in range(N)]
            esperado = rho_lema7(E, a, k)
            # (1) asignación del Lema 7 con F = R', x1 = -r, x2 = -v en x = a (cota superior)
            r = E[1]; v = E[0] / 2; x1, x2 = -r, -v
            if nombre == "C":
                X1 = [x1 - (a - a) + ((k + 0) if j in Rp else 0) for j in range(N)]
                X2 = [X[j] - X1[j] for j in range(N)]
                val = var(1, X1) + var(2, X2)
                ok &= val <= a
            # (2) asignaciones al azar: nunca bajan del valor exacto del Lema 7
            mejor = None
            for _ in range(n_azar):
                modo = rng.random()
                if modo < 0.6:   # forma del Lema 7 con F al azar cerca de R'
                    F = set(c for c in Ecel if (c in Rp) != (rng.random() < 0.15))
                    x1 = Fr(rng.randint(-160, 20), 400); s = Fr(rng.randint(0, 39), 400)
                    X1 = [x1 - s + ((k + s) if j in F else 0) for j in range(N)]
                else:            # valores al azar en una grilla
                    X1 = [Fr(rng.randint(-200, 200), 400) + (k * rng.randint(0, 1) if j in Ecel else 0) for j in range(N)]
                X2 = [X[j] - X1[j] for j in range(N)]
                val = var(1, X1) + var(2, X2)
                mejor = val if mejor is None else min(mejor, val)
            peor.append((nombre, a, esperado, mejor))
            ok &= mejor >= esperado
    check(ok, "A: asignación explícita del Lema 7 alcanza ρ(a+k1_C_a) <= a; " + "; ".join(
        f"{n}{float(a)}: valor {float(e)}, mínimo al azar {float(m)}" for n, a, e, m in peor))

def parte_U():
    a = Fr(-9, 20)
    s = S_E(*O(a), muesca=False)
    check(s[0] == a and s[1], "U: sin la muesca (Λ2 = Λ1) S_{O_a} = (-∞, a] es cerrado: el encadenamiento C/O desaparece")

def parte_V(n=3000):
    # la muesca cambia ρ2 sola, con la convención del paper
    E = set(range(N // 2, N // 2 + 6))   # ℙ2 = 6·3/80 = 9/40
    assert sum(P2[j] for j in E) == V0
    k = Fr(1, 10); X = [Y0 + (k if j in E else 0) for j in range(N)]
    a, b = var(2, X, muesca=True), var(2, X, muesca=False)
    check(a == Y0 + k and b == Y0, f"V: con ≤ la muesca cambia ρ2(y0 + k1_E), ℙ2(E) = 9/40: {a} (con muesca) vs {b} (sin)")
    rng = random.Random(9); dif = 0
    for _ in range(n):
        X = [Fr(rng.randint(-200, 40), 400) for _ in range(N)]
        if rng.random() < 0.5: X = [Y0 + (k if j in E else 0) + Fr(rng.randint(-2, 2), 400) * (j % 3 == 0) for j in range(N)]
        dif += var(2, X, True, True) != var(2, X, True, False)
    check(dif == 0, f"V: con desigualdad estricta la muesca es invisible: ρ2 con y sin muesca coinciden en {n} variables")

if __name__ == "__main__":
    partes = sys.argv[1:] or ["nivel", "S", "T", "A", "U", "V"]
    for p in partes: globals()["parte_" + p]()
    print("RESULTADO:", "TODO OK" if not FALLAS else f"FALLAS: {len(FALLAS)}")
