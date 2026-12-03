"""Proyecto 20 (R19): chequeo exacto del contraejemplo atomless.

Omega = [0,1) partido en tres celdas A, B, C; P1 y P2 tienen densidad constante en cada celda.
Lambda_1 = 0.2 en [0,1], 0.1 en [10,11], 0.01 fuera; Lambda_2 = 0.2 en [0,1], 0.1 en [100,101], 0.01 fuera.

(1) Con fracciones exactas: costo minimo c_E(u) = min{P2(E \\ F) : F subset E, P1(F) <= u} para E = A, B, Omega
    (Neyman-Pearson por celdas) y la tabla de niveles (Lambda_1, Lambda_2) que cubren cada conjunto.
(2) Cotas superiores: las asignaciones explicitas de TEOREMA.md.
(3) Cotas inferiores: busqueda al azar de asignaciones en una discretizacion fina de Omega
    (control de cordura; la cota inferior esta probada en TEOREMA.md).
"""
from fractions import Fraction as Fr
import random

F = Fr
P1 = {"A": F(1, 4), "B": F(2, 5), "C": F(7, 20)}
P2 = {"A": F(1, 2), "B": F(1, 4), "C": F(1, 4)}
assert sum(P1.values()) == 1 and sum(P2.values()) == 1
EPS = F(1, 100)
LEV = [F(1, 5), F(1, 10), EPS]


def Lam1(y):
    if 0 <= y <= 1:
        return F(1, 5)
    if 10 <= y <= 11:
        return F(1, 10)
    return EPS


def Lam2(y):
    if 0 <= y <= 1:
        return F(1, 5)
    if 100 <= y <= 101:
        return F(1, 10)
    return EPS


def costo(cells, u):
    """min P2(E \\ F) sobre F subset E con P1(F) <= u (E union de celdas): llenar F por cociente P2/P1 decreciente."""
    orden = sorted(cells, key=lambda c: P2[c] / P1[c], reverse=True)
    resto = sum(P2[c] for c in cells)
    for c in orden:
        t = min(u, P1[c])
        resto -= P2[c] * t / P1[c]
        u -= t
        if u == 0:
            break
    return resto


print("c_E(u) exactos:")
for nombre, cells in [("A", ["A"]), ("B", ["B"]), ("Omega", ["A", "B", "C"])]:
    print(" ", nombre, {str(u): str(costo(cells, u)) for u in LEV})

print("niveles (Lambda1, Lambda2) que cubren cada conjunto:")
cubre = {}
for nombre, cells in [("A", ["A"]), ("B", ["B"]), ("Omega", ["A", "B", "C"])]:
    cubre[nombre] = [(str(a), str(b)) for a in LEV for b in LEV if costo(cells, a) <= b]
    print(" ", nombre, cubre[nombre])
assert cubre["A"] == [("1/5", "1/5"), ("1/5", "1/10")]
assert cubre["B"] == [("1/5", "1/5"), ("1/10", "1/5")]
assert cubre["Omega"] == []

# superlevel sets: Lambda1 >= 1/5 en [0,1]; >= 1/10 en [0,1]u[10,11]; Lambda2 >= 1/10 en [0,1]u[100,101]
# S_A = [0,1]+([0,1]u[100,101]) = [0,2]u[100,102];  S_B = ([0,1]u[10,11])+[0,1] = [0,2]u[10,12]
print("S_A = [0,2] u [100,102],  S_B = [0,2] u [10,12]  -> no anidados")

# (2) cotas superiores exactas
# X = 100.5 + 1/2 1_A : E1 subset A con P1(E1)=1/5 (fraccion 4/5 de A), E2 = resto, P2(E2) = 1/2 * 1/5
assert P2["A"] * (1 - F(4, 5)) == F(1, 10) and Lam1(F(1, 2)) >= F(1, 5) and Lam2(100) >= F(1, 10)
# X = 10.5 + 1/2 1_B : E1 subset B con P1(E1)=1/10 (fraccion 1/4), P2(E2) = 1/4 * 3/4
assert P2["B"] * (1 - F(1, 4)) <= F(1, 5) and Lam1(10) >= F(1, 10) and Lam2(F(1, 2)) >= F(1, 5)
print("cotas superiores: rho(100.5+1/2 1_A) <= 100.5, rho(10.5+1/2 1_B) <= 10.5  OK")

# (3) control al azar: Omega discretizado en K subceldas por celda; asignaciones al azar X1 = X - X2
K = 8
sub = [(c, j) for c in "ABC" for j in range(K)]
p1 = {s: P1[s[0]] / K for s in sub}
p2 = {s: P2[s[0]] / K for s in sub}


def lvar(Xi, p, Lam):
    # inf{x : p(Xi > x) <= Lam(x)}; Lam es escalonada, los candidatos son valores de Xi y bordes de tramos
    cands = sorted(set(list(Xi.values()) + [F(0), F(1), F(10), F(11), F(100), F(101)]))
    best = None
    for x in cands:
        for xx in (x,):
            if sum(p[s] for s in sub if Xi[s] > xx) <= Lam(xx):
                best = xx if best is None or xx < best else best
    return best


def rho(X, trials=3000, seed=1):
    rnd = random.Random(seed)
    best = None
    for _ in range(trials):
        sh = F(rnd.choice(["0", "1/2", "1", "10", "21/2", "11", "100", "201/2", "101", "-5"]))
        X2 = {s: sh + (F(rnd.choice(["0", "1", "2", "-1", "1/2"])) / 2 if rnd.random() < 0.5 else 0) for s in sub}
        X1 = {s: X[s] - X2[s] for s in sub}
        a, b = lvar(X1, p1, Lam1), lvar(X2, p2, Lam2)
        if a is not None and b is not None:
            v = a + b
            best = v if best is None or v < best else best
    return best


for c, S in [(F(21, 2), "A"), (F(201, 2), "B")]:
    X = {s: c + (F(1, 2) if s[0] == S else 0) for s in sub}
    r = rho(X)
    print(f"azar: rho({float(c)} + 1/2 1_{S}) aprox >= {float(r)} (cota probada: {float(c) + 0.5})")
    assert r >= c + F(1, 2)
