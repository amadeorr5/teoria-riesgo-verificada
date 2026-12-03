"""Intento 63: valor EXACTO de φ_k en los contraejemplos a Φ y a Φ' (sólo reflexión).
Cota superior: acoplamiento exacto en Fraction (vértice del LP, sistema resuelto en Q).
Cota inferior: potenciales duales racionales u_i verificados en TODA la grilla: Σ u_i(x_i) <= (Σx - k)_+.
Si coinciden, φ_k queda exacto.  Se imprime también la cota Ψ_k (flotante) y la de Φ' sin umbral."""
import itertools
from fractions import Fraction as Fr
import numpy as np
from scipy import optimize
from lp_comun import armar
from certificado import _resolver_exacto
from exp90_phi_adversario import psi
import exp90_psi_reflejada as R

def U(k): return [Fr(1, k + 1)] * (k + 1)

def phi_exacto(margs, k):
    pts, S, A, b = armar(margs)
    c = np.maximum(S - k, 0).astype(float)
    r = optimize.linprog(c, A_eq=A, b_eq=b, bounds=(0, None), method="highs")
    sop = [j for j, v in enumerate(r.x) if v > 1e-12]
    sol = _resolver_exacto(pts, margs, sop, r.x)
    sup = sum(w * max(sum(pts[j]) - k, 0) for j, w in zip(sop, sol))
    y = r.eqlin.marginals; u = []; i = 0
    for m in margs:
        u.append([Fr(y[i + v]).limit_denominator(10**4) for v in range(len(m))]); i += len(m)
    assert all(sum(u[t][x[t]] for t in range(len(margs))) <= max(sum(x) - k, 0) for x in itertools.product(*[range(len(m)) for m in margs]))
    inf = sum(sum(uu * p for uu, p in zip(u[t], margs[t])) for t in range(len(margs)))
    return inf, sup, u

for nombre, ks, k in [("contraejemplo a Φ", (1, 1, 6), 3), ("contraejemplo a Φ' (sin umbral)", (2, 2, 6), 5)]:
    margs = [U(x) for x in ks]
    inf, sup, u = phi_exacto(margs, k)
    print(nombre, "U%s, k=%d: φ_k en [%s, %s]" % (ks, k, inf, sup), "duales:", [[str(x) for x in uu] for uu in u])
    print("   Ψ_k (Φ, flotante) = %.6f" % psi([[float(p) for p in m] for m in margs], k))
    R.UMBRAL = False
    print("   Λ_k (Φ' sin umbral, flotante) = %.6f" % R.lam_familia([[float(p) for p in m] for m in margs])(k))

# --- Contraejemplo a Φ'' (con umbrales), hallado por ascenso (exp90_phi2_sube_L6_n3.txt), L = 6, k = 3 ---
from exp90_phi_adversario import pmf_de_pesos
W = [['0', '193/257', '0', '17/199', '5/944', '0', '41/259'],
     ['292/891', '0', '0', '0', '351/614', '0', '49/487'],
     ['0', '565/936', '119/750', '103/998', '0', '108/803', '0']]
W = [[Fr(x) for x in w] for w in W]; W = [[x / sum(w) for x in w] for w in W]      # pesos exactos, normalizados
margs = [[sum(w[j] / (j + 1) for j in range(v, 7)) for v in range(7)] for w in W]
assert all(sum(m) == 1 and all(m[v] >= m[v + 1] for v in range(6)) for m in margs)
inf, sup, u = phi_exacto(margs, 3)
R.UMBRAL = True
lam = R.lam_familia([[float(p) for p in m] for m in margs])(3)
print("contraejemplo a Φ'' (L=6, n=3, k=3): φ_3 en [%.10f, %.10f] (exacto: %s)" % (inf, sup, inf == sup), " Λ_3 (Φ'', flotante) = %.10f  brecha = %.6f" % (lam, float(inf) - lam))
print("   T = %.4f, μ = %.4f" % (float(sum(1 - m[0] for m in margs)), float(sum(v * p for m in margs for v, p in enumerate(m)))))

# --- Contraejemplo a Φ'' con L = 4 (exp90_phi2_sube_L4_n3.txt), k = 2 ---
W = [['361/596', '0', '113/837', '16/871', '126/523'], ['10/17', '0', '34/735', '179/591', '31/495'], ['0', '16/69', '181/479', '321/1000', '59/852']]
W = [[Fr(x) for x in w] for w in W]; W = [[x / sum(w) for x in w] for w in W]
margs4 = [[sum(w[j] / (j + 1) for j in range(v, 5)) for v in range(5)] for w in W]
assert all(sum(m) == 1 and all(m[v] >= m[v + 1] for v in range(4)) for m in margs4)
inf, sup, u = phi_exacto(margs4, 2)
lam = R.lam_familia([[float(p) for p in m] for m in margs4])(2)
print("contraejemplo a Φ'' (L=4, n=3, k=2): φ_2 en [%.10f, %.10f] (exacto: %s)" % (inf, sup, inf == sup), " Λ_2 (Φ'', flotante) = %.10f  brecha = %.6f" % (lam, float(inf) - lam))
print("   T = %.4f, μ = %.4f" % (float(sum(1 - m[0] for m in margs4)), float(sum(v * p for m in margs4 for v, p in enumerate(m)))))
for i, (uu, m) in enumerate(zip(u, margs4)): print("   X%d pmf" % i, [round(float(p), 4) for p in m], " u =", [str(x) for x in uu])
