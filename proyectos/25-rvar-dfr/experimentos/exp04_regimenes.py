# exp04 (2026-12-03): chequeo de los regimenes del Teorema 2 (media 1, E X^2 = m2, DFR, beta < 1).
#  - regimen u=1: c = ln(m2/2) en [kappa-2, kappa-1]  ->  V = (m2/2)(kappa - ln(m2/2))
#  - regimen mixto (kappa > 2, 2 < m2 < 2 e^{kappa-2}): curva parametrica en c
#       u(c) = (c D' - D) / (D (e^c - 1) - 2 D' (e^c - 1 - c)),  M(c) = 2 + 2 c u + 2 u^2 (e^c - 1 - c),
#       V = kappa + u D,  D(c) = e^c (kappa - c) - kappa
#  - certificado KKT: psi(c) <= 0 en una grilla fina de [0, 30]
import os, sys
import numpy as np
from scipy.optimize import brentq
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from exp01_media_dfr import yq, kappa, R_gc
from exp03_reduccion_1d import sup_mv

def D(c, k):  return np.exp(c) * (k - c) - k
def Dp(c, k): return np.exp(c) * (k - c - 1)
def u_par(c, k):
    return (c * Dp(c, k) - D(c, k)) / (D(c, k) * (np.exp(c) - 1) - 2 * Dp(c, k) * (np.exp(c) - 1 - c))
def M_par(c, k):
    u = u_par(c, k)
    return 2 + 2 * c * u + 2 * u * u * (np.exp(c) - 1 - c)

def formula2(a, b, m2):
    k = kappa(a, b)
    if k <= 1 or m2 >= 2 * np.exp(k - 1):
        return (max(k, np.exp(k - 1)) if k > 1 else k), 'solo media'
    cm = np.log(m2 / 2)
    if cm >= k - 2:
        return (m2 / 2) * (k - cm), 'u=1'
    # mixto: raiz de M(c) = m2 en (kappa-2, c0), c0: u(c0)=0
    c0 = brentq(lambda c: c * Dp(c, k) - D(c, k), k - 2 + 1e-9, k - 1 - 1e-12)
    c = brentq(lambda c: M_par(c, k) - m2, k - 2 + 1e-9, c0 - 1e-12)
    return k + u_par(c, k) * D(c, k), f'mixto c={c:.4f} u={u_par(c, k):.4f}'

def psi_max(a, b, m2):
    """max de psi en [0,30] para el optimo 1-D, con multiplicadores de la condicion de contacto."""
    s, c1, u = sup_mv(a, b, m2)
    th0, th1 = 1 - u, u * np.exp(c1)
    k = kappa(a, b)
    if u >= 1 - 1e-9 and abs(2*np.exp(c1) - m2) > 1e-6:   # restriccion de varianza no activa
        return None
    # Psi(c) = r(c) - lam - 2 eta [th0 (2+c) + th1 e^{c-max(c,c1)} (2+|c-c1|)]; Psi(c1)=Psi'(c1)=0
    eta2 = Dp(c1, k) / (th0 + th1)                         # 2 eta = r'(c1)/(th0+th1)
    lam = np.exp(c1) * (k - c1) - eta2 * (th0 * (2 + c1) + th1 * 2)
    cs = np.linspace(0, 30, 300001)
    r = np.exp(cs) * np.array([R_gc(c, a, b) for c in cs]) if False else None
    ya, yb = yq(a), yq(b)
    r = np.where(cs <= ya, np.exp(cs) * (k - cs),
         np.where(cs < yb, (1 - (1 - b) * (yb - cs + 1) * np.exp(np.minimum(cs, yb))) / (b - a), 0.0))
    Ksum = th0 * (2 + cs) + th1 * np.exp(cs - np.maximum(cs, c1)) * (2 + np.abs(cs - c1))
    Psi = r - lam - eta2 * Ksum
    psi = Psi * np.exp(-cs)
    return psi.max(), Psi[0], eta2 / 2

if __name__ == '__main__':
    casos = [(0.5, 0.9), (0.8, 0.95), (0.9, 0.99), (0.95, 0.995), (0.99, 0.999), (0.7, 0.75)]
    for a, b in casos:
        k = kappa(a, b)
        print(f"== RVaR({a},{b}); kappa={k:.4f}; umbrales m2: 2e^(k-2)={2*np.exp(k-2):.4f}, 2e^(k-1)={2*np.exp(k-1):.4f}")
        for m2 in [2.05, 2.3, 2.5, 3.0, 4.0, 5.0, 8.0, 10.0, 20.0]:
            f, reg = formula2(a, b, m2)
            s, c, u = sup_mv(a, b, m2)
            pm = psi_max(a, b, m2)
            ptxt = '' if pm is None else f"  max psi={pm[0]:+.1e}  Psi(0)={pm[1]:+.1e}  eta={pm[2]:.3f}"
            print(f"   m2={m2:5.2f}: formula={f:.6f} [{reg}]  1-D={s:.6f}  dif={f - s:+.1e}{ptxt}")
        if k > 2:
            cc = np.linspace(k - 2 + 1e-6, k - 1 - 1e-6, 4001)
            c0 = brentq(lambda c: c * Dp(c, k) - D(c, k), k - 2 + 1e-9, k - 1 - 1e-12)
            cc = cc[cc < c0]
            Ms = M_par(cc, k)
            print(f"   rama mixta: c en ({k-2:.4f}, c0={c0:.4f}); M monotona decreciente: {bool(np.all(np.diff(Ms) < 0))}; "
                  f"M(k-2)={Ms[0]:.4f}, M(c0-)={Ms[-1]:.4f}")
