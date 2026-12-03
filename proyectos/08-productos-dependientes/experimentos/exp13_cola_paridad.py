"""exp13 — Cola final del régimen de paridad (Teorema 5.2), θ = (0,99; -0,99; 0).
Con la simetría (x1,x2,x3) -> (-x2,-x1,x3) se tiene B = C, n2 = -p1, p2 = -n1, y el camino principal se reduce a UNA
ecuación en (A,B): p1 |n3| = |n1| p3, con n1 = Q1(B), p1 = Q1(1-A-B), n3 = Q3(A), p3 = Q3(1-2B).
Termina exactamente cuando p1 = n2 = p3 = 0 (B = F3(0)... ver TEOREMA.md), con P = 0. Queda una cola de masa F1(0) - 1/4:
  X1 en [n1*, 0], X2 en [0, -n1*], X3 en [n3*, 0], todas con signos (-,+,-) y producto >= 0.
Conjetura: en la cola los módulos son comonótonos. Control: LP fino del resto a partir de un corte s0 (módulos ~ 0,03)."""
import numpy as np
from scipy.optimize import brentq, linprog
TH = [0.99, -0.99, 0.0]
def Q(i, u):
    th = TH[i]; u = min(max(u, 0.0), 1.0)
    return 2 * u - 1 if th == 0 else (-1 + np.sqrt(max(0.0, 1 - th * (2 - th - 4 * u)))) / th
F = lambda i, x: (x + 1) / 2 + TH[i] * (x * x - 1) / 4
f = lambda i, x: (1 + TH[i] * x) / 2
# fin exacto del camino
Bf = (1 - F(2, 0)) / 2; Af = 1 - F(0, 0) - Bf
print("fin del camino: A* = %.6f, B* = C* = %.6f; n1* = %.6f, n3* = %.6f, masa de la cola = %.6f"
      % (Af, Bf, Q(0, Bf), Q(2, Af), 1 - Af - 2 * Bf))
# camino principal parametrizado por B: resolver A
def A_de(B):
    h = lambda A: Q(0, 1 - A - B) * abs(Q(2, A)) - abs(Q(0, B)) * Q(2, 1 - 2 * B)
    return brentq(h, 1e-15, 1 - F(0, 0) - B, xtol=1e-15)
for B in [0.1, 0.2, 0.24, 0.249, 0.2499]:
    A = A_de(B); print("B=%.4f A=%.6f  p1=%.5f n1=%.5f n3=%.5f p3=%.5f  P=%.3e" % (B, A, Q(0, 1 - A - B), Q(0, B), Q(2, A), Q(2, 1 - 2 * B), Q(0, 1 - A - B) * Q(1, 1 - B) * Q(2, 1 - 2 * B)))
# LP del resto desde un corte B0
B0 = 0.235; A0 = A_de(B0); m = 1 - A0 - 2 * B0
iv_ = [(Q(0, B0), Q(0, 1 - A0 - B0)), (Q(1, A0 + B0), Q(1, 1 - B0)), (Q(2, A0), Q(2, 1 - 2 * B0))]
print("corte B0 = %.3f: intervalos restantes" % B0, [tuple(round(v, 4) for v in t) for t in iv_], " masa", m)
n = 50
def atomos(i):
    lo, hi = F(i, iv_[i][0]), F(i, iv_[i][1]); e = np.linspace(lo, hi, n + 1)
    xs = [Q(i, (e[k] + e[k + 1]) / 2) for k in range(n)]; return np.array(xs)
at = [atomos(i) for i in range(3)]
c = np.einsum('i,j,k->ijk', *at).ravel(); Aeq = []
for ax in range(3):
    for i in range(n):
        M = np.zeros((n, n, n)); idx = [slice(None)] * 3; idx[ax] = i; M[tuple(idx)] = 1; Aeq.append(M.ravel())
r = linprog(-c, A_eq=np.array(Aeq), b_eq=np.full(3 * n, m / n), bounds=(0, None), method='highs')
Vlp = -r.fun
# valor de la estructura conjeturada en el resto: camino principal de B0 a B* más cola comonótona (por celdas)
Bs = np.linspace(B0, Bf, 20001)[:-1]; As = np.array([A_de(B) for B in Bs]); s = As + 2 * Bs
Ps = np.array([Q(0, 1 - a - b) * Q(1, 1 - b) * Q(2, 1 - 2 * b) for a, b in zip(As, Bs)])
Vcam = np.trapezoid(np.concatenate([Ps, [0]]), np.concatenate([s, [1 - (1 - Af - 2 * Bf)]]))
mc = 1 - Af - 2 * Bf; u = np.linspace(0, 1, 200001)
w1 = np.array([-Q(0, F(0, 0) - t * mc) for t in u]); w2 = np.array([Q(1, F(1, 0) + t * mc) for t in u]); w3 = np.array([-Q(2, F(2, 0) - t * mc) for t in u])
Vcola = mc * np.trapezoid(w1 * w2 * w3, u)
print("resto: LP (n=%d) = %.6e ; camino + cola comonótona = %.6e (camino %.6e, cola %.3e)" % (n, Vlp, Vcam + Vcola, Vcam, Vcola))
P = r.x.reshape(n, n, n); idx = np.argwhere(P > 1e-12)
sig = {}
for i, j, k in idx:
    key = tuple(int(np.sign(a)) for a in (at[0][i], at[1][j], at[2][k])); sig[key] = sig.get(key, 0) + P[i, j, k]
print("masa por patrón de signos en el LP del resto:", {k: round(v, 6) for k, v in sig.items()})
