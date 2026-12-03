"""Revisión independiente del Proyecto 22 (Laudagé–Liebrich, arXiv:2509.24747v2, medidas v-Meyer).
No importa código del proyecto. v con R_v(x) = -sqrt(1+x^2), es decir v' = exp(L), L(x) = (x sqrt(1+x^2) + asinh x)/2.

  1. Lema 3.2 (PRUEBA §3): reproduce exp01 con implementación propia.
     (a) ningún paso único A+s vs δ_{z+s} sirve; (b) cada paso local T_j es ≤_v δ_{g_j} tras trasladar a la ventana;
     (c) la cadena llega en n finito a P(b) ≥ 1/2. Además: con otra grilla (paso = ε exacto) también termina.
  2. Lema auxiliar (para (b)): para B de dos puntos y y entre ellos, B ≤_v δ_y ⟺ E v(B) ≤ v(y) (u' = v'h, h ↓);
     se prueba contra 2000 u ∈ U_v al azar.
  3. Lema 3.2' (PRUEBA_SUP): π_s y CE_γ(S_s) contra Taylor; cadena uniforme s = 0.05 (exp02).
  4. Proposición de PRUEBA_SUP §3 con β = 0 y una v suave con R_v(0) = 1: -E viola la v-consistencia.
  5. Ataque en un espacio de DOS puntos equiprobables (no atómico NO): ρ = -Φ con
     Φ(x1,x2) = x2 - C((x2-x1)/2), C(d) = ∫_0^d 2/(e^{2L(t)}+1) dt.
     Se chequea que ρ es monetaria y v-Meyer (pares anidados en el borde de ≤_v, con todas las traslaciones)
     y que viola la (-1)-SD-consistencia (y la γ-SD para γ ∈ [-1.05, -1]) en A = ±4.
Uso: python revision.py"""
import numpy as np
from scipy.integrate import quad
from scipy.optimize import brentq, minimize_scalar

ok_all = True
def check(c, msg):
    global ok_all
    print(("OK   " if c else "FALLA") + "  " + msg, flush=True); ok_all &= bool(c)

L = lambda x: 0.5 * (x * np.sqrt(1 + x * x) + np.arcsinh(x))
Rv = lambda x: -np.sqrt(1 + x * x)
gl_x, gl_w = np.polynomial.legendre.leggauss(80)

def logint(a, b, s):
    """log ∫_a^b e^{L(t+s)} dt (Gauss-Legendre en log-escala)."""
    if b <= a: return -np.inf
    t = 0.5 * (b - a) * gl_x + 0.5 * (a + b)
    f = L(t + s); m = f.max()
    return m + np.log(0.5 * (b - a) * np.sum(gl_w * np.exp(f - m)))

def dv(a, b, s=0.0):
    """v(b+s) - v(a+s) relativo (exp de logint)."""
    return np.exp(logint(a, b, s))

def CE_gamma(vals, probs, g):
    """CE_γ = 𝔢_γ^{-1}(E 𝔢_γ(X)) = -(1/γ) log E e^{-γX} (media si γ = 0), estable."""
    vals, probs = np.asarray(vals, float), np.asarray(probs, float)
    if g == 0: return float(probs @ vals)
    k = -g; m = (k * vals).max()
    return (m + np.log(probs @ np.exp(k * vals - m))) / k

# ---------------- 1. Lema 3.2: reproducción de exp01 ----------------
gam = -1.05; k = -gam; eps = np.sqrt(gam ** 2 - 1); d = 4.0
CEA = np.log(np.cosh(k * d)) / k
check(abs(CEA - CE_gamma([-d, d], [.5, .5], gam)) < 1e-12 and abs(CEA - 3.340074) < 1e-6,
      f"CE_γ(±4) = {CEA:.6f} con γ = -1.05; ventana R_v ≥ γ en [-ε, ε], ε = {eps:.4f}")
z = CEA + 0.01
# (a) CE_v de A+s, menos s: el mínimo sobre s (CE_v(A+s) - s = c resuelve v(s+c) - v(s-d) = v(s+d) - v(s+c))
def ce_shift(s):
    G = lambda c: logint(-d, c, s) - logint(c, d, s)
    return brentq(G, -d + 1e-9, d - 1e-9, xtol=1e-12)
res = minimize_scalar(ce_shift, bounds=(-6, 6), method="bounded", options={"xatol": 1e-9})
grid_min = min(ce_shift(s) for s in np.linspace(-30, 30, 601))
check(abs(res.fun - grid_min) < 1e-3 and abs(res.fun - z - 0.0578) < 5e-4,
      f"(a) min_s CE_v(A+s)-s = {res.fun:.4f} en s = {res.x:.3f}: supera z por {res.fun - z:.4f} (exp01: 0.0578)")

def chain(g, start, pi, target_p):
    M = len(g) - 1; Lw = np.zeros(M + 1); Lw[start] = 1.0; n = 0
    while Lw[M] < target_p and n < 10 ** 7:
        N = np.zeros_like(Lw); N[0] += Lw[0]; N[M] += Lw[M]
        N[2:] += Lw[1:M] * pi[1:M]; N[:M - 1] += Lw[1:M] * (1 - pi[1:M])
        Lw = N; n += 1
    return n, Lw

phi = lambda x: np.exp(k * x)   # 𝔢_γ salvo afín positiva (γ = -1.05 < 0)
for nombre, frac in (("exp01 (paso 0.9ε)", 0.9), ("paso = ε", 1.0)):
    n1 = int(np.ceil((z + d) / (frac * eps))); n2 = int(np.ceil((d - z) / (frac * eps)))
    g = np.concatenate([np.linspace(-d, z, n1 + 1)[:-1], np.linspace(z, d, n2 + 1)])
    M = len(g) - 1; pi = np.zeros(M + 1)
    for j in range(1, M):
        pi[j] = (phi(g[j]) - phi(g[j - 1])) / (phi(g[j + 1]) - phi(g[j - 1]))
    # (b) cada T_j trasladado a la ventana centrada en 0: E v(T_j) ≤ v(g_j)
    worst = -np.inf
    for j in range(1, M):
        lo, hi = g[j - 1] - g[j], g[j + 1] - g[j]
        worst = max(worst, np.log(pi[j]) + logint(0, hi, 0) - (np.log(1 - pi[j]) + logint(lo, 0, 0)))
    n, Lw = chain(g, n1, pi, 0.5)
    pinf = (phi(z) - phi(-d)) / (phi(d) - phi(-d))
    check(np.diff(g).max() <= eps + 1e-12 and worst < 0 and Lw[M] >= 0.5 and pinf > 0.5,
          f"(b,c) {nombre}: {M - 1} pasos locales con log[π(v(hi)-v(0))/((1-π)(v(0)-v(lo)))] ≤ {worst:.3e} < 0; "
          f"n = {n}, P(b) = {Lw[M]:.6f}, masa interior {1 - Lw[0] - Lw[M]:.3f}, p_∞ = {pinf:.6f}")

# ---------------- 2. B ≤_v δ_y ⟺ E v(B) ≤ v(y), contra u ∈ U_v al azar ----------------
rng = np.random.default_rng(22)
bad = 0; tested = 0
tt = np.linspace(-1, 1, 4001)
for _ in range(2000):
    lo, hi = -rng.uniform(0.01, 0.6), rng.uniform(0.01, 0.6)
    # π tal que E v(B) = v(0) exactamente, y luego algo menor (B ≤_v δ_0)
    a1, a2 = dv(lo, 0), dv(0, hi); pi_eq = a1 / (a1 + a2); p = pi_eq * rng.uniform(0.5, 1.0)
    # u' = v'·h, h ↓ > 0 al azar (escalones suavizados)
    cuts = np.sort(rng.uniform(lo, hi, 3)); jumps = rng.uniform(0, 3, 3)
    logh = -sum(j * 0.5 * (1 + np.tanh((tt - c) / 0.01)) for c, j in zip(cuts, jumps))
    up = np.exp(L(tt) + logh)
    U = np.concatenate([[0], np.cumsum(0.5 * (up[1:] + up[:-1]) * np.diff(tt))])
    u = lambda x: np.interp(x, tt, U)
    tested += 1
    if p * u(hi) + (1 - p) * u(lo) > u(0) + 1e-12: bad += 1
check(bad == 0, f"para B de dos puntos y δ_y interior, alcanza testear u = v: {tested} u ∈ U_v al azar, 0 violaciones")

# ---------------- 3. Lema 3.2' (PRUEBA_SUP) ----------------
def pi_s(x0, s):
    a1, a2 = dv(x0 - s, x0), dv(x0, x0 + s)    # π a2 = (1-π) a1
    return a1 / (a1 + a2)
okT = True; filas = []
for g_ in (-1.2, -1.05, -1.01):
    for s in (0.2, 0.1, 0.05, 0.02, 0.01):
        p = pi_s(0.0, s); ce = CE_gamma([-s, s], [1 - p, p], g_); ratio = ce / (s * s * (Rv(0) - g_) / 2)
        filas.append((g_, s, ratio))
        okT &= abs(p - (0.5 + Rv(0) * s / 4)) < s ** 2
        if s <= 0.02: okT &= ce > 0 and abs(ratio - 1) < 0.1
print("     CE_γ(S_s) / [s²(R_v(0)-γ)/2]: " + "; ".join(f"γ={a}, s={b}: {c:.3f}" for a, b, c in filas))
p05 = pi_s(0.0, 0.05); ce05 = CE_gamma([-.05, .05], [1 - p05, p05], -1.05)
check(okT, f"π_s = 1/2 + R_v(x0)s/4 + o(s) y CE_γ(S_s) ≈ s²(R_v(x0)-γ)/2 > 0; γ=-1.05, s=0.05: {ce05:.4e} vs {0.05**2*0.05/2:.4e}")
s = 0.05; p = p05
ja = int(np.ceil((-d - z) / s)); jb = int(np.ceil((d - z) / s))     # a' = z + ja s ≥ a, b' = z + jb s ≥ b
g = z + s * np.arange(ja, jb + 1); M = len(g) - 1
pi = np.full(M + 1, p)
n, Lw = chain(g, -ja, pi, 0.5)
check(g[0] >= -d and g[-1] >= d and Lw[M] >= 0.5,
      f"cadena uniforme s = 0.05: a' = {g[0]:.4f}, b' = {g[-1]:.4f}, n = {n}, P(b') = {Lw[M]:.6f} (exp02: 2269, 0.500016)")
# submartingala en escala γ, homogénea: E φ(y+S) - φ(y) = e^{ky}(E φ(S) - 1) > 0 para todo y
check(p * np.exp(k * s) + (1 - p) * np.exp(-k * s) > 1, "φ_γ(Z_n) es submartingala (paso homogéneo, un solo s para toda la cadena)")

# ---------------- 4. Proposición PRUEBA_SUP §3 (β = 0) ----------------
# v suave con R_v(x) = e^{-x²} (R_v(0) = 1 > 0): S_s ≤_v δ_0 (Pratt), pero E[S_s] > 0 ⇒ -E(S_s) < -E(δ_0)
from math import erf, sqrt, pi as PI
Lb = lambda x: -sqrt(PI) / 2 * erf(x)          # (log v')' = -R_v
def dvb(a, b): return quad(lambda t: np.exp(Lb(t)), a, b, epsabs=1e-14, epsrel=1e-13)[0]
okP = True
for s in (0.2, 0.1, 0.05):
    a1, a2 = dvb(-s, 0), dvb(0, s); p = a1 / (a1 + a2); m = (2 * p - 1) * s
    okP &= m > 0 and abs(m / (s * s / 2) - 1) < 0.1
check(okP, "R_v(0) = 1 > β = 0: E[S_s] ≈ s²/2 > 0 con CE_v(S_s) = 0, así que -E es 0-Meyer pero no v-Meyer")

# ---------------- 5. Espacio de dos puntos equiprobables ----------------
Cfun = lambda dd: quad(lambda t: 2 / (np.exp(2 * L(t)) + 1), 0, dd, epsabs=1e-13)[0]
Phi = lambda x1, x2: x2 - Cfun((x2 - x1) / 2)
PhiA = Phi(-4, 4)
CEm1 = np.log(np.cosh(4.0))
check(PhiA > CEm1 and PhiA > CEA,
      f"Φ(±4) = {PhiA:.6f} > CE_(-1)(A) = {CEm1:.6f} y > CE_(-1.05)(A) = {CEA:.6f}: ρ = -Φ viola la (-1)- y la (-1.05)-SD")
# γ máximo violado: CE_γ(A) < Φ(A) ⟺ γ > γ_c (CE_γ decrece en γ)
gc = brentq(lambda g_: CE_gamma([-4, 4], [.5, .5], g_) - PhiA, -5, -1)
print(f"     ρ = -Φ viola la γ-SD-consistencia en A = ±4 para todo γ > {gc:.4f} (sup R_v = -1)")
# monetaria: Φ(x+c) = Φ(x)+c por construcción; antitonía: 0 ≤ ∂Φ/∂x1 = C'/2 ≤ 1/2 ≤ ∂Φ/∂x2
dd = np.linspace(0, 10, 2001); Cp = 2 / (np.exp(2 * L(dd)) + 1)
check(Cp.min() >= 0 and Cp.max() <= 1 + 1e-12, "ρ = -Φ es antítona (0 ≤ C' ≤ 1) y cash-aditiva (Φ equivariante)")
# v-Meyer: los únicos pares X ≤_v Y no triviales son anidados x1 ≤ y1 ≤ y2 < x2, y (por el §2) X ≤_{v(·+s)} Y
# ⟺ ∫_{x1}^{y1} e^{L(t+s)} ≥ ∫_{y2}^{x2} e^{L(t+s)}. Se toma y2 mínimo admisible (el borde) y se compara Φ.
def best_margin(x1, y1, y2, x2):
    f = lambda s: -(logint(x1, y1, s) - logint(y2, x2, s))
    ss = np.linspace(-12, 12, 97); vals = [f(si) for si in ss]; i = int(np.argmin(vals))
    r = minimize_scalar(f, bounds=(ss[max(i - 1, 0)], ss[min(i + 1, 96)]), method="bounded", options={"xatol": 1e-10})
    return -r.fun
worstPhi = np.inf; nt = 0
for _ in range(300):
    x1 = 0.0; x2 = rng.uniform(0.05, 9.0)
    y1 = x1 + (x2 - x1) * rng.uniform(0, 1) ** 3
    if best_margin(x1, y1, y1, x2) >= 0: y2 = y1         # hasta el punto y1 es alcanzable: borde degenerado
    else:
        lo_, hi_ = y1, x2
        for _ in range(50):                             # y2 mínimo con margen ≥ 0 (en y2 = x2 el margen es +inf)
            mid = 0.5 * (lo_ + hi_)
            if best_margin(x1, y1, mid, x2) >= 0: hi_ = mid
            else: lo_ = mid
        y2 = hi_
    nt += 1
    worstPhi = min(worstPhi, Phi(y1, y2) - Phi(x1, x2))
check(nt > 200 and worstPhi > -1e-7,
      f"v-Meyer: en {nt} pares anidados en el borde de ≤_v (con la mejor traslación), min Φ(Y) - Φ(X) = {worstPhi:.2e} ≥ 0")

print("\nTODO OK" if ok_all else "\nHAY FALLAS")
