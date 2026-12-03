"""exp19 — Certificado por intervalos de la desigualdad reducida que da la condición C (m_j > 0) en la fase 2 con una θ
positiva y las otras dos distintas (Lema C de la sección 9 de TEOREMA.md).
Con τ_i = θ_i a_i = t ∈ [0,1), τ_j = -s (s ≤ 1) y τ_k ≤ -x*, donde 2x* + w x*² = 2t - w t², la suma de los defectos es
     Φ(w,t,s) = term(t; -s) + term(-x*; -s),   term(τ; τ_v) = ρ(τ - τ_v)(1 + ρτ)/((1 - τ_v)(1 - wτ)(2 - wτ)),  ρ = 1 - w,
creciente en s, así que basta s = 1. Se prueba Φ(w,t,1) < 1 en  R = {t ∈ [0,1), 0 ≤ w ≤ min(1, 4(1-t)/(2-t))}:
  (A) t ∈ [0, 1/2], w ∈ [0, 1]: Φ ≤ 0,7 por intervalos;
  (B) t ∈ [1/2, 1], w ∈ [0, min(1, 4(1-t)/(2-t))]: ∂Φ/∂w ≤ 0,1 por intervalos; con Φ(0,t,1) = (1+t²)/2 queda
      1 - Φ ≥ (1-t)[(1+t)/2 - 0,4/(2-t)] ≥ 0,35 (1-t) > 0.
(C) control: identidad term(τ;τ_v) = 1 - f(u;v) con u = (2-w)τ/(2-wτ) (sympy)."""
import sympy as sp
from mpmath import iv
iv.dps = 25
w, t, s, tv, tau = sp.symbols('w t s tv tau', real=True)
rho = 1 - w
term = lambda a_, b_: rho * (a_ - b_) * (1 + rho * a_) / ((1 - b_) * (1 - w * a_) * (2 - w * a_))
# (C) control de la identidad
U = lambda z: (2 - w) * z / (2 - w * z)
uu, vv = U(tau), U(tv)
f = (1 - uu) * (1 + rho - vv + rho * uu) / ((1 - vv) * (1 + rho - (1 - rho) * uu))
assert sp.simplify(1 - f - term(tau, tv)) == 0
print("(C) 1 - f(u;v) = ρ(τ-τ_v)(1+ρτ)/((1-τ_v)(1-wτ)(2-wτ)) con u = (2-w)τ/(2-wτ)  [sympy]")
x = (2 * t - w * t**2) / (1 + sp.sqrt(1 + w * (2 * t - w * t**2)))
assert sp.simplify((2 * x + w * x**2) - (2 * t - w * t**2)) == 0
Phi = term(t, -1) + term(-x, -1)
dPhi = sp.diff(Phi, w)
ns = {'sqrt': iv.sqrt}
fPhi = eval('lambda w, t: ' + str(Phi), ns); fd = eval('lambda w, t: ' + str(dPhi), ns)
def cubrir(f, t0, t1, wmaxf, cota, nt, nw, prof=0):
    """verifica f(W,T).b <= cota en [t0,t1] x [0, wmaxf(t0)] subdividiendo"""
    malas = 0; cajas = 0
    for k in range(nt):
        a, b = t0 + (t1 - t0) * k / nt, t0 + (t1 - t0) * (k + 1) / nt
        Wm = wmaxf(a)
        pila = [(iv.mpf([a, b]), iv.mpf([0, Wm]), 0)]
        while pila:
            T, Wb, p = pila.pop(); v = f(Wb, T); cajas += 1
            if v.b <= cota: continue
            assert p < 22, ("no cierra", T, Wb, v)
            tm = (T.a + T.b) / 2; wm = (Wb.a + Wb.b) / 2
            for TT in (iv.mpf([T.a, tm]), iv.mpf([tm, T.b])):
                for WW in (iv.mpf([Wb.a, wm]), iv.mpf([wm, Wb.b])):
                    pila.append((TT, WW, p + 1))
    return cajas
nA = cubrir(fPhi, 0.0, 0.5, lambda a: 1.0, 0.7, 50, 1)
print("(A) Φ(w,t,1) ≤ 0,7 en [0, 1/2] × [0, 1]: %d cajas" % nA)
wB = lambda a: min(1.0, 4 * (1 - a) / (2 - a)) if a < 1 else 0.0
nB = cubrir(fd, 0.5, 1.0, wB, 0.1, 200, 1)
print("(B) ∂Φ/∂w ≤ 0,1 en t ∈ [1/2, 1], w ∈ [0, 4(1-t)/(2-t)]: %d cajas" % nB)
print("    => 1 - Φ ≥ (1-t²)/2 - 0,1·4(1-t)/(2-t) ≥ (1-t)(3/4 - 0,4) > 0 para t ∈ [1/2, 1)")
