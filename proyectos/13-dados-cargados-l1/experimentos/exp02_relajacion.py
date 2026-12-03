"""Proyecto 13, exp02: relajación por bloques.
r_0 = xz, r_{2n-2} = yw, r_{n-1} = xw + yz + lM, r(L) = x t + z s + lL, r(R) = y t + w s + lR,
con x=p_0, y=p_{n-1}, z=q_0, w=q_{n-1}, s=1-x-y, t=1-z-w, lL+lM+lR = s t (masa de p'*q').
Cota: ||r-u||_1 >= F = |r0-u|+|rE-u|+|rM-u|+|rL-(n-2)u|+|rR-(n-2)u|. ¿min F >= u?"""
import numpy as np
from scipy.optimize import linprog, minimize

def Fmin_lambda(x, y, z, w, n):
    m = 2*n-1; u = 1/m; s = 1-x-y; t = 1-z-w
    if s < -1e-12 or t < -1e-12: return np.inf
    base = np.array([x*w+y*z, x*t+z*s, y*t+w*s]); tgt = np.array([u, (n-2)*u, (n-2)*u])
    # min sum |base_i + l_i - tgt_i| con l >= 0, sum l = s t: se llenan primero los déficits
    D = np.clip(tgt-base, 0, None).sum(); Ex = np.clip(base-tgt, 0, None).sum()
    val = Ex + abs(D - max(s*t, 0))
    return abs(x*z-u) + abs(y*w-u) + val

rng = np.random.default_rng(1)
for n in [3, 4, 5, 6, 8, 10, 20, 50, 200]:
    u = 1/(2*n-1); best = (np.inf, None)
    def f(v):
        x, y, z, w = np.clip(v, 0, 1)
        if x+y > 1 or z+w > 1: return 10
        return Fmin_lambda(x, y, z, w, n)
    for k in range(300):
        a = rng.dirichlet(np.ones(3)); b = rng.dirichlet(np.ones(3))
        v0 = np.array([a[0], a[1], b[0], b[1]])
        r = minimize(f, v0, method='Nelder-Mead', options={'xatol': 1e-10, 'fatol': 1e-13, 'maxiter': 4000})
        if r.fun < best[0]: best = (r.fun, r.x)
    print(f"n={n:3d}  min F = {best[0]:.8f}   u = {u:.8f}   F/u = {best[0]/u:.6f}   (x,y,z,w) = {np.round(best[1],5)}", flush=True)
