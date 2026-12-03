# exp06 (2026-12-03): (i) inf de RVaR bajo DFR con media 1 y E X^2 = m2 (beta < 1): rama g_{c,u}, c en (y_a, y_b);
# (ii) certificado KKT del inf; (iii) monotonia de M en las ramas; (iv) beta = 1 (TVaR), sup con varianza vs SLSQP.
import os, sys
import numpy as np
from scipy.optimize import brentq, minimize
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from exp01_media_dfr import yq, kappa, R_gc

def r_fun(c, a, b):
    if b == 1.0:
        ya = yq(a); return np.exp(c) * (1 + ya - c) if c <= ya else 1 / (1 - a)
    return np.exp(c) * R_gc(c, a, b)
def rp_fun(c, a, b, h=1e-6): return (r_fun(c + h, a, b) - r_fun(c - h, a, b)) / (2 * h)
def ubar(c, Dv, Dpv):
    E = np.exp(c); return (c * Dpv - Dv) / (Dv * (E - 1) - 2 * Dpv * (E - 1 - c))
def Q(c, u): return 2 + 2 * c * u + 2 * u * u * (np.exp(c) - 1 - c)
def ustar(c, m2):
    A = np.exp(c) - c - 1.0
    return min(1.0, (-c + np.sqrt(c * c + 2 * A * (m2 - 2))) / (2 * A))

def inf_1d(a, b, m2, n=4001):
    k = kappa(a, b); ya, yb = yq(a), yq(b)
    if m2 >= 2 / (1 - b): return 0.0, yb, 1.0
    cs = np.linspace(0.0 + 1e-9, yb, n)
    vals = [k - ustar(c, m2) * max(k - r_fun(c, a, b), 0) for c in cs]
    i = int(np.argmin(vals)); lo, hi = cs[max(i-1,0)], cs[min(i+1,n-1)]
    from scipy.optimize import minimize_scalar
    rr = minimize_scalar(lambda c: k - ustar(c, m2) * max(k - r_fun(c, a, b), 0), bounds=(lo, hi), method='bounded', options={'xatol':1e-12})
    return rr.fun, rr.x, ustar(rr.x, m2)

def psi_min_inf(a, b, m2, c1, u):
    """min de psi (debe ser >= 0) para el candidato del inf; multiplicadores por tangencia en c1."""
    k = kappa(a, b); th0, th1 = 1 - u, u * np.exp(c1)
    eta2 = -rp_fun(c1, a, b) / (th0 + th1)
    lam = r_fun(c1, a, b) + eta2 * (th0 * (2 + c1) + 2 * th1)
    xs = np.linspace(0, 25, 50001)
    r = np.array([r_fun(x, a, b) for x in xs])
    Ks = th0 * (2 + xs) + th1 * np.exp(xs - np.maximum(xs, c1)) * (2 + np.abs(xs - c1))
    return ((r - lam + eta2 * Ks) * np.exp(-xs)).min(), eta2 / 2

if __name__ == '__main__':
    print("(i)-(ii) INF con varianza, beta < 1")
    slsqp = {(0.5, 0.9): {2.2: 1.23624, 3.0: 1.07425, 5.0: 0.80513, 10.0: 0.36937},
             (0.8, 0.95): {2.2: 2.08348, 3.0: 1.90947, 5.0: 1.63639, 10.0: 1.20606}}
    for (a, b) in [(0.5, 0.9), (0.8, 0.95), (0.9, 0.99), (0.3, 0.6)]:
        ya, yb = yq(a), yq(b)
        print(f"== RVaR({a},{b}); kappa={kappa(a,b):.5f}; y_a={ya:.4f} y_b={yb:.4f} y_b-1={yb-1:.4f}; 2/(1-a)={2/(1-a):.3f} 2/(1-b)={2/(1-b):.2f}")
        for m2 in [2.2, 3.0, 5.0, 10.0, 15.0, 30.0, 100.0, 250.0]:
            v, c1, u = inf_1d(a, b, m2)
            ref = slsqp.get((a, b), {}).get(m2)
            txt = '' if ref is None else f" SLSQP={ref:.5f} dif={v-ref:+.1e}"
            if v > 0:
                pm, eta = psi_min_inf(a, b, m2, c1, u)
                txt += f"  min psi={pm:+.1e} eta={eta:.3f}  c>=y_b-1: {c1 >= yb - 1 - 1e-9}  c>y_a: {c1 > ya}"
            print(f"   m2={m2:6.1f}: inf 1-D={v:.5f} c={c1:.4f} u={u:.4f}{txt}")
        # rama mixta del inf: c con ubar_-(c) en (0,1), c en [max(y_a, y_b-1), y_b)
        k = kappa(a, b); lo = max(ya, yb - 1) + 1e-6
        cs = np.linspace(lo, yb - 1e-6, 20001)
        ub = np.array([ubar(c, k - r_fun(c, a, b), -rp_fun(c, a, b)) for c in cs])
        ok = (ub > 0) & (ub < 1)
        Ms = np.array([Q(c, x) for c, x in zip(cs[ok], ub[ok])])
        if ok.any():
            print(f"   rama mixta inf: c en [{cs[ok][0]:.4f}, {cs[ok][-1]:.4f}] (contigua: {bool(np.all(np.diff(np.where(ok)[0])==1))}), "
                  f"ubar de {ub[ok][0]:.3f} a {ub[ok][-1]:.3f}, M de {Ms[0]:.4f} a {Ms[-1]:.4f}, monotona: {bool(np.all(np.diff(Ms)>0) or np.all(np.diff(Ms)<0))}")

    print("\n(iv) beta = 1: sup TVaR con varianza; Teorema 2 con kappa = 1 + y_a, contra SLSQP (rayos en [0,10])")
    for a in [0.5, 0.8, 0.95]:
        ya = yq(a); k = 1 + ya
        Cn = np.linspace(0, 10, 101); m = np.exp(-Cn)
        G = np.exp(-np.maximum.outer(Cn, Cn)) * (2 + np.abs(np.subtract.outer(Cn, Cn)))
        Rv = np.array([np.exp(-c) * r_fun(c, a, 1.0) for c in Cn])
        for m2 in [2.5, 4.0, 8.0, 30.0]:
            # formula Teorema 2 con kappa = 1 + y_a
            if m2 >= 2 * np.exp(k - 1): f = np.exp(k - 1); reg = 'solo media'
            elif np.log(m2 / 2) >= k - 2: f = (m2 / 2) * (k - np.log(m2 / 2)); reg = 'u=1'
            else:
                D = lambda c: np.exp(c) * (k - c) - k; Dp = lambda c: np.exp(c) * (k - c - 1)
                ub_ = lambda c: ubar(c, D(c), Dp(c))
                c0 = brentq(lambda c: c * Dp(c) - D(c), k - 2 + 1e-9, k - 1 - 1e-12)
                cc = brentq(lambda c: Q(c, ub_(c)) - m2, k - 2 + 1e-9, c0 - 1e-12)
                f = k + ub_(cc) * D(cc); reg = f'mixto c={cc:.3f}'
            th0 = np.zeros(101); th0[0] = 1
            res = minimize(lambda t: -(Rv @ t), th0, jac=lambda t: -Rv, method='SLSQP', bounds=[(0, None)] * 101,
                           constraints=[{'type': 'eq', 'fun': lambda t: m @ t - 1, 'jac': lambda t: m},
                                        {'type': 'ineq', 'fun': lambda t: m2 - t @ G @ t, 'jac': lambda t: -2 * G @ t}],
                           options={'maxiter': 2000, 'ftol': 1e-14})
            print(f"   alpha={a}, m2={m2:5.1f}: formula={f:.5f} [{reg}]  SLSQP={-res.fun:.5f}  dif={f + res.fun:+.1e}", flush=True)
