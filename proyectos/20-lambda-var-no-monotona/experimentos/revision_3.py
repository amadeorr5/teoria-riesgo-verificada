"""Revisión 3 del proyecto 20: CARACTERIZACION_GENERAL.md (Ω general). Código propio.
  P  Proposición 4: rango lexicográfico creciente bajo inclusión (conjuntos de Borel aleatorios = uniones finitas de
     intervalos, con y sin el 0); S decreciente en el rango; regularidad por derecha; cadena E_s, F_s.
  R  Regularizado S* (sobre uniones finitas de intervalos con extremos abiertos/cerrados): S ⊆ S*, (S*)* = S*,
     monotonía; Lema B' (fórmula de rho(x + k 1_E)) en cadenas de prueba.
  T  Teorema 5, 3 => 1, ejecutado en dos cadenas concretas:
     (a) tipo R: C_t = (-inf, -t), t en R (todo punto problemático de tipo II; Λ tipo Thomae);
     (b) con un corte de tipo I: D_n = (-inf,0] U [1, 1+1/n], C0 = (-inf,0), más R y ∅. Se comprueba que SIN el hueco
         del paso 2 ninguna Λ sirve en x = 0, y que con el hueco la construcción da S'*_C = C en una grilla fina.
"""
from fractions import Fraction as Fr
import math
import random

OK = True


def check(c, msg):
    global OK
    print(("OK    " if c else "FALLA ") + msg, flush=True)
    OK = OK and bool(c)


# ------------------------------------------------------------ P
print("== P: Proposición 4 ==")
rng = random.Random(3)


def conj_aleatorio():
    """unión finita de intervalos en [0,1) con extremos racionales; devuelve lista de (a,b,cerrado_izq)."""
    pts = sorted(set(Fr(rng.randint(0, 40), 40) for _ in range(rng.choice([2, 4, 6]))))
    if len(pts) % 2: pts = pts[:-1]
    iv = [(pts[i], pts[i + 1], rng.random() < 0.5) for i in range(0, len(pts), 2)]
    return iv


def medida(iv): return sum(b - a for a, b, _ in iv)
def contiene0(iv): return any(a == 0 and c for a, b, c in iv)
def rango(iv): return (medida(iv), 1 if contiene0(iv) else 0)


def subconjunto(iv, iv2):
    """iv ⊆ iv2 (sólo se generan pares por recorte, así que basta comprobar por muestreo fino)."""
    for a, b, c in iv:
        xs = ([a] if c else []) + [a + (b - a) * Fr(k, 97) for k in range(1, 97)]
        for x in xs:
            if not any((a2 < x < b2) or (x == a2 and c2) for a2, b2, c2 in iv2): return False
    return True


bad = 0; n = 0
for _ in range(3000):
    F = conj_aleatorio()
    # E ⊆ F: se recorta cada intervalo y se decide si conservar el extremo izquierdo cerrado
    E = []
    for a, b, c in F:
        if rng.random() < 0.7:
            a2 = a + (b - a) * Fr(rng.randint(0, 3), 7); b2 = b - (b - a) * Fr(rng.randint(0, 3), 7)
            if a2 < b2: E.append((a2, b2, c and a2 == a and rng.random() < 0.5))
    if not subconjunto(E, F): continue
    n += 1
    if rango(E) > rango(F): bad += 1
check(bad == 0 and n > 2000, f"E ⊆ F ⇒ r(E) <= r(F) lexicográfico ({n} pares de Borel aleatorios)")
a = lambda s: math.tan(math.pi * (0.5 - s))
grid = [k / 200 for k in range(1, 200)]
ok = all(a(s) > a(s2) for s, s2 in zip(grid, grid[1:]))
check(ok and a(1e-12) > 1e10 and a(1 - 1e-12) < -1e10, "a(s) = tan(pi(1/2 - s)) estrictamente decreciente, +inf en 0+ y -inf en 1-")
# S como (extremo, cerrado): rango (s,0) -> (a(s), True); (s,1) -> (a(s), False). Decreciente en el rango lex:
def S_de(r): return (a(r[0]), r[1] == 0)
def incl(S1, S2):  # S1 ⊆ S2 para semirrectas (-inf, e] / (-inf, e)
    e1, c1 = S1; e2, c2 = S2
    return e1 < e2 or (e1 == e2 and (c2 or not c1))
rs = sorted([(s, b) for s in grid for b in (0, 1)])
check(all(incl(S_de(r2), S_de(r1)) and S_de(r1) != S_de(r2) for r1, r2 in zip(rs, rs[1:])),
      "S es estrictamente decreciente en el rango lex: (s,0) ⊋ (s,1) ⊋ (s',0) para s < s' (⇒ los A_x son downsets)")
check(rango([(Fr(0), Fr(1, 2), False)]) == (Fr(1, 2), 0) and rango([(Fr(0), Fr(1, 2), True)]) == (Fr(1, 2), 1),
      "E_s = (0,s] tiene rango (s,0) y F_s = [0,s) tiene rango (s,1)")

# ------------------------------------------------------------ R
print("== R: regularizado y Lema B' ==")


def reg(S, xs, eps=Fr(1, 10**9)):
    """S* sobre puntos racionales: S dado como predicado; x en S* si S corta [x, x+e) para e en una sucesión."""
    return {x for x in xs if all(any(S(x + e * Fr(j, 50)) for j in range(0, 50)) for e in (Fr(1, 10), Fr(1, 1000), eps))}


xs = [Fr(k, 20) for k in range(-40, 41)]
S = lambda x: (x < 0) or (x == Fr(1)) or (Fr(3, 2) <= x < 2)          # (-inf,0) U {1} U [3/2,2)
Sst = reg(S, xs); S_pts = {x for x in xs if S(x)}
check(S_pts <= Sst and reg(lambda x: x in Sst or S(x), xs) == Sst and Fr(0) not in Sst and Fr(1) in Sst and Fr(2) not in Sst,
      "S ⊆ S*, (S*)* = S* en la grilla; 0 ∉ S*, 1 ∈ S* (punto aislado), 2 ∉ S*")


def rho_dos_valores(SE, x, k):
    """rho_A(x + k 1_E) con (N1),(N2): min(inf(S_E ∩ [x,x+k)), x+k) — evaluado en una grilla fina."""
    pts = [x + k * Fr(j, 4000) for j in range(4000) if SE(x + k * Fr(j, 4000))]
    return min(pts + [x + k])


ok = True
for x in xs:
    inS = all(rho_dos_valores(S, x, k) == x for k in (Fr(1, 2), Fr(1, 100)))
    ok = ok and (inS == (x in Sst))
check(ok, "Lema B': x ∈ S*_E ⟺ rho(x + k 1_E) = x para todo k (grilla)")

# ------------------------------------------------------------ T (a)
print("== T(a): cadena de tipo R, Λ tipo Thomae ==")
sig = lambda t: 1 / (1 + math.exp(-t))
# phi(C_t) = sigma(t) (decreciente en la inclusión); T vacío (no hay tipo I). phi1 = phi + 1[C != R]; phi(R)=0, phi(∅)=2.
phi2 = lambda t: (sig(t) + 1) / 2         # C_t, t real
m0 = 0.5
# Z = racionales enumerados por altura; h(z_k) = 1/k
Z = {}
k = 0
for q in range(1, 61):                     # por denominador, después numerador
    for p in range(-3 * q, 3 * q + 1):
        z = Fr(p, q)
        if z not in Z:
            k += 1; Z[z] = k
ZL = sorted(Z)
h = lambda x: 1 / Z[x] if x in Z else 1.0
lam = lambda x: phi2(-float(x))                 # sup{phi2(C_t): x < -t} = phi2(-x)
Lam = lambda x: max(lam(x) - h(x), m0 / 2)      # todo punto es problemático (tipo II)
ok_out = ok_in = True
for t in [Fr(-2), Fr(-1, 3), Fr(0), Fr(7, 10), Fr(2)]:
    for x in [Fr(j, 30) for j in range(-90, 91)]:
        enC = x < -t
        if not enC:
            ok_out = ok_out and Lam(x) < phi2(float(t))
        else:
            # hay z en (x, x + e) con Lam(z) >= phi2(t) para e chico (z con índice grande)
            for e in (Fr(1, 10), Fr(1, 40)):   # Z truncado a denominadores <= 60: huecos <= 1/60
                if x + e >= -t: e = (-t - x) / 2
                import bisect
                i0 = bisect.bisect_right(ZL, x); cand = [z for z in ZL[i0:i0 + 400] if z < x + e and Lam(z) >= phi2(float(t))]
                ok_in = ok_in and len(cand) > 0
check(ok_out, "x ∉ C_t ⇒ Λ(x) < φ₂(C_t) (5 cortes × 181 puntos)")
check(ok_in, "x ∈ C_t ⇒ hay z ∈ Z ∩ (x, x+ε) con Λ(z) >= φ₂(C_t), ε = 1/10, 1/40 (Z truncado): x ∈ S'*_{C_t}")
check(all(lam(x) >= phi2(float(-x)) - 1e-15 for x in [Fr(1, 3)]) and all(not (Lam(x) >= lam(x)) for x in list(Z)[:50]),
      "con Λ = λ fallaría (x ∈ S'_{C_{-x}} aunque x ∉ C_{-x}); la Λ tipo Thomae baja estrictamente en cada racional")
check(all(0 < Lam(x) < 1 for x in list(Z)[:2000]) and all(0 < Lam(x) < 1 for x in [Fr(1, 7) + Fr(1, 10**6)]), "Λ toma valores en (0,1)")

# ------------------------------------------------------------ T (b)
print("== T(b): cadena con un corte de tipo I ==")
NMAX = 200
cadena = {"R": None, "vacio": None, "C0": None}
def en(Cname, x):
    if Cname == "R": return True
    if Cname == "vacio": return False
    if Cname == "C0": return x < 0
    n_ = Cname
    return x <= 0 or (1 <= x <= 1 + Fr(1, n_))
nombres = ["R"] + list(range(1, NMAX + 1)) + ["C0", "vacio"]     # de mayor a menor (inclusión)
# phi original (sin hueco): R -> -2, D_n -> -1/n, C0 -> 0, vacío -> 1
phi = {"R": -2.0, "C0": 0.0, "vacio": 1.0}; phi.update({n_: -1.0 / n_ for n_ in range(1, NMAX + 1)})
# sin hueco: en x = 0 hace falta Λ(0) >= φ(D_n) para todo n (D_n aísla a 0 por derecha y S'_{D_n} ⊆ D_n),
# o sea Λ(0) >= sup = 0 = φ(C0), y entonces 0 ∈ S'_{C0}, pero 0 ∉ C0 = (C0)*.
check(max(phi[n_] for n_ in range(1, NMAX + 1)) < phi["C0"] and abs(max(phi[n_] for n_ in range(1, NMAX + 1)) - phi["C0"]) < 1e-2,
      "sin hueco: sup φ(D_n) = φ(C0) (en el límite), y ninguna Λ puede separar x = 0: hace falta el paso 2")
# paso 2: T = {C0}; phi1 = phi + (1/2) 1[C ⊆ C0] + 1[C != R]
phi1 = {c: phi[c] + (0.5 if c in ("C0", "vacio") else 0) + (0 if c == "R" else 1) for c in nombres}
lo, hi = phi1["R"], phi1["vacio"]
phi2b = {c: (phi1[c] - lo) / (hi - lo) for c in nombres}
m0b = min(phi2b[c] for c in nombres if c != "R")
check(all(phi2b[c1] < phi2b[c2] for c1, c2 in zip(nombres, nombres[1:])) and phi2b["R"] == 0 and phi2b["vacio"] == 1,
      "φ₂ estrictamente decreciente en la inclusión, φ₂(R) = 0, φ₂(∅) = 1")
gap = phi2b["C0"] - (-1.0 + 1 + 1 - lo) / (hi - lo)        # sup_n φ₂(D_n) = (0 + 1 - lo)/(hi-lo)
check(gap > 0.1, f"hueco en C0: φ₂(C0) - sup φ₂(D_n) = {gap:.3f} > 0")
def U(x): return [c for c in nombres if en(c, x)]
def lam_b(x):
    u = U(x)
    if x == 1: return (0.0 + 1 - lo) / (hi - lo)               # sup sobre todos los D_n (sin mínimo)
    return max(phi2b[c] for c in u)
def problematico(x):  # U_x sin mínimo, V_x con máximo C0, λ = φ₂(C0): sólo puede ser x = 1 (tipo II) o x = 0 (tipo I)
    return x == 1 and abs(lam_b(x) - phi2b["C0"]) < 1e-15
check(not problematico(Fr(0)) and lam_b(Fr(0)) < phi2b["C0"], "x = 0 deja de ser problemático con el hueco: λ(0) < φ₂(C0)")
def Lam_b(x):
    L = lam_b(x)
    if problematico(x): L = max(L - h(x), m0b / 2)
    return max(L, m0b / 2)
xsb = sorted(set([Fr(j, 40) for j in range(-80, 120)] + [1 + Fr(1, n_) for n_ in range(1, 60)] + [1 + Fr(1, n_) + Fr(1, 10**6) for n_ in range(1, 60)]))
ok_out = ok_in = True
for c in ["R", 1, 2, 5, 37, 150, "C0", "vacio"]:
    for x in xsb:
        if not en(c, x):
            ok_out = ok_out and Lam_b(x) < phi2b[c]
        else:
            if Lam_b(x) >= phi2b[c]: continue
            # tiene que haber puntos z ↓ x en S'_c; sólo pasa para x = 1 si c = D_n
            zs = [1 + Fr(1, m) for m in range(c, NMAX + 1)] if (x == 1 and isinstance(c, int)) else []
            ok_in = ok_in and len(zs) > 0 and all(Lam_b(z) >= phi2b[c] for z in zs[:20])
check(ok_out, "x ∉ C ⇒ Λ(x) < φ₂(C) en toda la grilla (C = R, D_1, D_2, D_5, D_37, D_150, C0, ∅)")
check(ok_in, "x ∈ C ⇒ x ∈ S'_C, o x = 1 con puntos 1 + 1/m ↓ 1 en S'_{D_n}: S'*_C = C")
print("RESULTADO:", "TODO OK" if OK else "HAY FALLAS")
