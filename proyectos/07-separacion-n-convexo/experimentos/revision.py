"""Revisión independiente del contraejemplo R13 (Proyecto 07).

No usa ningún script ni JSON del autor: los datos se copian a mano de TEOREMA.md
y todo se verifica en aritmética exacta (sympy, racionales y números algebraicos).

Partes:
  A. momentos de X e Y;
  B. X <=_{4-wcx} Y para todo t real (análisis polinomial a trozos, raíces exactas);
  C. Psi <= 0 en todo R (máximo exacto en cada trozo);
  D. cota E Psi(Z) >= 1467/2000000 término a término, con el signo de cada restricción;
     identidad del Lema 2 verificada simbólicamente;
  E. LP en grilla (HiGHS) con la familia completa de restricciones: debe ser infactible;
     LP de control: sin el orden 3-cx el LP es factible (Z = Y), y sin el confinamiento
     del orden 4-cx también, para ver que cada bloque de restricciones importa.
  F. chequeos extra: X no es <=_{3-cx} Y (si lo fuera, Z = Y serviría).
"""
from fractions import Fraction as Fr
import sympy as sp

R = sp.Rational
z, t = sp.symbols("z t", real=True)

X = {0: R(3, 50), 2: R(11, 20), 3: R(1, 100), 4: R(19, 50)}
Y = {1: R(111, 400), 3: R(119, 200), 4: R(1, 20), 5: R(31, 400)}

ok_all = True


def check(cond, msg):
    global ok_all
    print(("OK   " if cond else "FALLA") + "  " + msg)
    ok_all &= bool(cond)


def E(D, f):
    return sp.nsimplify(sum(p * f(x) for x, p in D.items()))


def pp(a):
    return sp.Max(a, 0)


# ---------------- A. momentos ----------------
print("== A. momentos ==")
check(sum(X.values()) == 1 and sum(Y.values()) == 1, "masas suman 1")
check(all(p >= 0 for p in list(X.values()) + list(Y.values())), "probabilidades >= 0")
mX = [E(X, lambda x, k=k: R(x) ** k) for k in range(4)]
mY = [E(Y, lambda x, k=k: R(x) ** k) for k in range(4)]
print("  momentos X:", mX, " Y:", mY)
check(mX[1] == mY[1] == R(53, 20), "E X = E Y = 53/20")
check(mX[2] == mY[2] == R(837, 100), "E X^2 = E Y^2 = 837/100")
check(mX[3] == R(2899, 100) and mY[3] == R(2923, 100), "E X^3 = 2899/100 < E Y^3 = 2923/100")


# ---------------- utilidades exactas ----------------
def poly_min_on(P, a, b):
    """Mínimo exacto de un polinomio P(var) en [a, b] (a, b racionales o +-oo)."""
    P = sp.Poly(sp.expand(P), P.free_symbols.pop() if P.free_symbols else z)
    cands = []
    if a != -sp.oo:
        cands.append(P.eval(a))
    if b != sp.oo:
        cands.append(P.eval(b))
    dP = P.diff()
    if dP.degree() >= 1:
        for r in sp.real_roots(dP):
            if (a == -sp.oo or r >= a) and (b == sp.oo or r <= b):
                cands.append(P.eval(r))
    # comportamiento en infinito
    lc, deg = P.LC(), P.degree()
    if b == sp.oo and deg >= 1:
        cands.append(sp.oo if lc > 0 else -sp.oo)
    if a == -sp.oo and deg >= 1:
        cands.append(sp.oo if (lc > 0) == (deg % 2 == 0) else -sp.oo)
    return min(cands, key=lambda v: sp.N(v, 50) if v not in (sp.oo, -sp.oo) else (10**100 if v == sp.oo else -10**100))


def piece(expr_fn, var, bps, a, b):
    """Polinomio de expr en el trozo (a,b) entre puntos de quiebre: reemplaza Max por la rama activa."""
    mid = (a + b) / 2 if a != -sp.oo and b != sp.oo else (a + 1 if b == sp.oo else b - 1)
    e = expr_fn(var)
    reps = {}
    for m in e.atoms(sp.Max):
        arg = [u for u in m.args if u != 0][0]
        reps[m] = arg if arg.subs(var, mid) > 0 else 0
    return sp.expand(e.xreplace(reps))


# ---------------- B. orden 4-wcx ----------------
print("== B. X <=_{4-wcx} Y para todo t real ==")
d = lambda tt: E(Y, lambda y: pp(y - tt) ** 3) - E(X, lambda x: pp(x - tt) ** 3)
bps = [-sp.oo, 0, 1, 2, 3, 4, 5, sp.oo]
mins = []
for a, b in zip(bps[:-1], bps[1:]):
    P = piece(d, t, bps, a, b)
    # verificación cruzada del polinomio de trozo en puntos interiores
    for s in ([a + R(1, 3), a + R(2, 3)] if a != -sp.oo and b != sp.oo else [b - 7] if a == -sp.oo else [a + 7]):
        assert sp.simplify(P.subs(t, s) - d(s)) == 0
    m = poly_min_on(P if P.free_symbols else P + 0 * t, a, b) if P.free_symbols else P
    mins.append(m)
    print(f"  t en [{a},{b}]: d(t) = {P};  min = {m} ~ {sp.N(m, 6)}")
check(all(m >= 0 for m in mins), "d(t) = E(Y-t)+^3 - E(X-t)+^3 >= 0 en todo R")
check(sp.nsimplify(d(-10)) == mY[3] - mX[3] + 0 and mY[3] - mX[3] == R(6, 25), "d(t) = 6/25 para t <= 0")

# ---------------- C. Psi <= 0 ----------------
print("== C. Psi <= 0 en todo R ==")
l0, l1, l2, l3 = R(99, 100), R(-9379, 5000), R(10753, 10000), R(-1947, 10000)
m1, m2, k1, k2, t1 = R(3069, 5000), R(1931, 5000), R(300), R(1), R(51, 50)
Psi = lambda zz: (l0 + l1 * zz + l2 * zz ** 2 + l3 * zz ** 3 + m1 * pp(zz - R(5, 2)) ** 2
                  + m2 * pp(zz - 3) ** 2 - k1 * pp(t1 - zz) ** 3 - k2 * pp(zz - 5) ** 3)
zb = [-sp.oo, t1, R(5, 2), 3, 5, sp.oo]
psimax = []
for a, b in zip(zb[:-1], zb[1:]):
    P = piece(Psi, z, zb, a, b)
    M = -poly_min_on(-P, a, b)
    psimax.append(M)
    print(f"  z en [{a},{b}]: max Psi = {sp.N(M, 12)}")
check(all(M <= 0 for M in psimax), "Psi <= 0 en todo R")
print("  sup Psi =", sp.N(max(psimax, key=lambda v: sp.N(v, 50)), 12))

# ---------------- D. la cota de Farkas ----------------
print("== D. E Psi(Z) >= cota > 0 ==")
# Lema 2: (t - z)+^3 = (z - t)+^3 - (z - t)^3 para todo z, t
for zz in [R(-3), R(0), t1, R(1), R(2), R(7, 3)]:
    for tt in [R(-1), R(1), t1, R(5, 2), R(5)]:
        assert pp(tt - zz) ** 3 == pp(zz - tt) ** 3 - (zz - tt) ** 3
check(True, "identidad del Lema 2 (casos z<t, z=t, z>t); por linealidad E(t-Z)+^3 = E(Z-t)+^3 - E(Z-t)^3")
# Lema 2 en el sentido correcto: Z <=_{4-cx} Y => E(t-Z)+^3 <= E(t-Y)+^3 (signo de -k1 coherente: k1 > 0)
check(k1 > 0 and k2 > 0 and m1 > 0 and m2 > 0, "signos: m1,m2 > 0 multiplican cotas inferiores; k1,k2 > 0 multiplican cotas superiores con signo -")
polyY = l0 + l1 * mY[1] + l2 * mY[2] + l3 * mY[3]
A1 = E(X, lambda x: pp(x - R(5, 2)) ** 2)
A2 = E(X, lambda x: pp(x - 3) ** 2)
L1 = E(Y, lambda y: pp(t1 - y) ** 3)
L2 = E(Y, lambda y: pp(y - 5) ** 3)
bound = polyY + m1 * A1 + m2 * A2 - k1 * L1 - k2 * L2
print(f"  E poly(Y) = {polyY}, E(X-5/2)+^2 = {A1}, E(X-3)+^2 = {A2}, E(t1-Y)+^3 = {L1}, E(Y-5)+^3 = {L2}")
print("  cota =", bound)
check(bound == R(1467, 2000000) and bound > 0, "cota = 1467/2000000 > 0")
# comprobación cruzada: la versión de Lean usa h4cx en t1 (cola derecha) via psi_eq
SY_t1 = E(Y, lambda y: pp(y - t1) ** 3)
check(SY_t1 == R(541388711, 50000000), "SY(51/50) = 541388711/50000000 (valor usado en Lean)")
check(A1 == R(343, 400) and A2 == R(19, 50), "AX(5/2) = 343/400, AX(3) = 19/50 (valores de Lean)")
# psi_eq del Lean: reescritura exacta
c0, c1, c2, c3 = R(-793431, 2500), R(4672421, 5000), R(-9169247, 10000), R(2998053, 10000)
alt = lambda zz: (c0 + c1 * zz + c2 * zz ** 2 + c3 * zz ** 3 + m1 * pp(zz - R(5, 2)) ** 2
                  + m2 * pp(zz - 3) ** 2 - 300 * pp(zz - t1) ** 3 - pp(zz - 5) ** 3)
check(all(sp.simplify(Psi(s) - alt(s)) == 0 for s in [R(-2), R(0), R(1), t1, R(2), R(11, 4), R(7, 2), R(6)]),
      "psi_eq (forma con cola derecha) coincide con Psi")

# ---------------- E. LP en grilla ----------------
print("== E. LP de existencia de Z en grilla ==")
import numpy as np
from scipy.optimize import linprog


def lp(Kz, Kt, use3=True, use4=True, lo=-1.0, hi=7.0):
    zs = np.linspace(lo, hi, Kz + 1)
    ts = np.linspace(-1.0, 7.0, Kt + 1)
    Xa = np.array([float(k) for k in X]); Xp = np.array([float(v) for v in X.values()])
    Ya = np.array([float(k) for k in Y]); Yp = np.array([float(v) for v in Y.values()])
    Aeq = [np.ones_like(zs)] + [zs ** k for k in (1, 2, 3)]
    beq = [1.0] + [float(mY[k]) for k in (1, 2, 3)]
    Aub, bub = [], []
    for tt in ts:
        if use3:  # E(Z-t)+^2 >= E(X-t)+^2
            Aub.append(-np.maximum(zs - tt, 0) ** 2); bub.append(-np.dot(Xp, np.maximum(Xa - tt, 0) ** 2))
        if use4:  # E(Z-t)+^3 <= E(Y-t)+^3
            Aub.append(np.maximum(zs - tt, 0) ** 3); bub.append(np.dot(Yp, np.maximum(Ya - tt, 0) ** 3))
    # se minimiza la violación máxima s >= 0 (variable extra) para medir la distancia a la factibilidad
    n = len(zs)
    Aub2 = [np.append(r, -1.0) for r in Aub]
    Aeq2 = [np.append(r, 0.0) for r in Aeq]
    c = np.zeros(n + 1); c[-1] = 1.0
    res = linprog(c, A_ub=np.array(Aub2), b_ub=np.array(bub), A_eq=np.array(Aeq2), b_eq=np.array(beq),
                  bounds=[(0, None)] * (n + 1), method="highs")
    return res.status, res.fun


for Kz, Kt in [(80, 80), (400, 400), (1600, 800)]:
    st, viol = lp(Kz, Kt)
    print(f"  Z en grilla de {Kz+1} pts de [-1,7], t en {Kt+1} pts: min violación máxima = {viol:.3e}")
    check(viol > 1e-6, f"grilla {Kz}: infactible (violación mínima > 0)")
st, viol = lp(400, 400, use3=False)
print(f"  control sin 3-cx: violación = {viol:.3e} (factible esperado, Z = Y)")
check(viol < 1e-9, "control: sin el orden 3-cx el LP es factible")
st, viol = lp(400, 400, use4=False)
print(f"  control sin 4-cx: violación = {viol:.3e}")

# ---------------- F. extras ----------------
print("== F. extras ==")
g = lambda tt: E(Y, lambda y: pp(y - tt) ** 2) - E(X, lambda x: pp(x - tt) ** 2)
vals = {s: g(s) for s in [R(0), R(1, 2), R(1), R(2), R(5, 2), R(3), R(4)]}
print("  E(Y-t)+^2 - E(X-t)+^2:", {str(k): str(v) for k, v in vals.items()})
check(any(v < 0 for v in vals.values()), "X no es <=_{3-cx} Y (si lo fuera Z = Y serviría)")
# soporte: E(1-Y)+^3 = 0 y E(Y-5)+^3 = 0 fuerzan Z en [1,5]
check(E(Y, lambda y: pp(1 - y) ** 3) == 0 and L2 == 0, "Lema 2 en t=1 y t=5 confina Z a [1,5]")

# "Lectura del certificado" (TEOREMA.md l. 61): momentos + 3-cx en t=5/2,3 + soporte [1,5] alcanzan.
Psi0 = lambda zz: l0 + l1 * zz + l2 * zz ** 2 + l3 * zz ** 3 + m1 * pp(zz - R(5, 2)) ** 2 + m2 * pp(zz - 3) ** 2
mx = []
for a, b in [(R(1), R(5, 2)), (R(5, 2), R(3)), (R(3), R(5))]:
    P = piece(Psi0, z, None, a, b)
    mx.append(-poly_min_on(-P, a, b))
b0 = polyY + m1 * A1 + m2 * A2
print(f"  Psi0 (sin términos kappa) max en [1,5] = {sp.N(max(mx, key=lambda v: sp.N(v, 50)), 8)}, cota = {b0}")
check(all(M < 0 for M in mx) and b0 > 0, "momentos + 3-cx en 5/2 y 3 + Z en [1,5] ya son incompatibles")

print("\nRESULTADO GLOBAL:", "TODO OK" if ok_all else "HAY FALLAS")
