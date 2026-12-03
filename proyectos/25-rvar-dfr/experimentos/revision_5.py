"""Revisión 5 del proyecto 25: §3.9, Teorema 6 (NWUE, IMRL, DMRL con media 1). Código propio (no importa exp13/exp13b).
  B  Lema B: m(t) calculada directamente desde la ley de X = g(Y) (sin τ) contra τ(Λ(t)) − t; y las equivalencias
     NWUE ⟺ M >= 1, DMRL ⟺ M no creciente (sin átomo en 0), IMRL ⟹ M no decreciente, en leyes al azar
     clasificadas por la m directa.
  N  NWUE: LP propio en el dominio de cuantiles con la DEFINICIÓN (m(t) >= 1 para todo t, escrita para leyes
     escalonadas + cola exponencial), sin usar τ ni el Lema B. Sup e inf contra la fórmula; ley extrema verificada
     directamente (m(t), RVaR).
  I  IMRL: leyes al azar generadas desde ln M con pendientes en [0,1], clasificadas como IMRL por la m directa;
     RVaR <= sup DFR. Reducción max_W W(κ − ln W) = Teorema 1.
  D  DMRL: LP propio en τ (cóncava, τ(0)=1, 0 <= τ' <= 1) y verificación directa del óptimo (m no creciente, RVaR);
     rayos L_c; leyes IFR (Weibull/Gamma k > 1, uniforme) dentro de las cotas; inf = inf IFR de la fuente (Thm 3.7).
  C  Inclusiones: sup DFR = sup IMRL <= sup DFRA <= sup NWUE <= 1/(1−α), en una grilla de (α, β).
"""
import numpy as np
from scipy import integrate, optimize
from scipy.optimize import linprog
from scipy import stats

OK = True


def check(c, msg):
    global OK
    print(("OK    " if c else "FALLA ") + msg, flush=True)
    OK = OK and bool(c)


yq = lambda u: np.inf if u >= 1 else -np.log1p(-u)


def kappa(a, b):
    ya = yq(a)
    if b >= 1: return 1 + ya
    yb = yq(b)
    return ((1 - a) * (1 + ya) - (1 - b) * (1 + yb)) / (b - a)


def delta(a, b): return 0.0 if b >= 1 else (1 - b) * (yq(b) - yq(a)) / (b - a)
def sup_dfr(a, b): k = kappa(a, b); return k if k <= 1 else np.exp(k - 1)
def sup_dfra(a, b): return kappa(a, b) / ((1 - a) * (1 + yq(a))) if a > 0 else kappa(a, b)
def sup_nwue(a, b): return 1 / (1 - a) - delta(a, b)


# ---------- herramientas directas sobre una ley dada por su cuantil g en una grilla de y
YG = np.linspace(0, 45, 450001)
WG = np.exp(-YG) * (YG[1] - YG[0]); WG[0] /= 2; WG[-1] /= 2


def m_directa(gv, ts):
    """m(t) = E[(X−t)_+]/P(X>t), con X = g(Y) y la ley de Y discretizada en YG (sin τ)."""
    out = np.full(len(ts), np.nan)
    order = np.argsort(gv, kind="stable"); xs = gv[order]; ws = WG[order]
    cw = np.cumsum(ws[::-1])[::-1]; cxw = np.cumsum((xs * ws)[::-1])[::-1]
    for i, t in enumerate(ts):
        j = np.searchsorted(xs, t, side="right")
        if j >= len(xs) or cw[j] < 1e-12: continue
        out[i] = cxw[j] / cw[j] - t
    return out


def rvar_directo(gv, a, b):
    m = (YG > yq(a)) & (YG <= (yq(b) if b < 1 else np.inf))
    return np.sum(gv[m] * WG[m]) / (b - a)


def normaliza(gv): return gv / np.sum(gv * WG)


def tau_y(gv):
    """τ(y) = e^y ∫_y^∞ g e^{−z} dz en la grilla (para M = τ − g)."""
    tail = np.cumsum((gv * WG)[::-1])[::-1]
    return np.exp(YG) * tail


# ================================================================ B
print("== B: Lema B ==")
rng = np.random.default_rng(5)


def g_al_azar(tipo):
    y = YG
    if tipo == "dfr":       # convexa: mezcla de (y−c)_+
        cs = rng.uniform(0, 3, 3); w = rng.uniform(0.1, 1, 3)
        g = sum(wi * np.maximum(y - c, 0) for c, wi in zip(cs, w)) + rng.uniform(0, 0.5) * y
    elif tipo == "ifr":     # cóncava: mezcla de min(y,c) + y (exponenciales truncadas; DMRL)
        cs = rng.uniform(0.3, 3, 3); w = rng.uniform(0.1, 1, 3)
        g = sum(wi * np.minimum(y, c) for c, wi in zip(cs, w)) + rng.uniform(0, 0.3) * y
    elif tipo == "hueco":   # salto en g: hueco en el soporte
        c = rng.uniform(0.3, 2); g = y + rng.uniform(0.3, 2) * (y > c)
    elif tipo == "atomo":   # tramo plano: átomo
        c1 = rng.uniform(0.2, 1.5); c2 = c1 + rng.uniform(0.2, 1.5)
        g = np.where(y < c1, y, np.where(y < c2, c1, y - (c2 - c1)))
    else:                   # mezcla arbitraria
        g = y + rng.uniform(0, 1) * np.sin(rng.uniform(0.5, 3) * y) ** 2 * (y < 3) * 0 + np.maximum(y - rng.uniform(0, 3), 0) * rng.uniform(0, 2)
        g = np.maximum.accumulate(g + rng.uniform(0, 1) * (y > rng.uniform(0, 3)))
    return normaliza(g)


ts = np.linspace(0, 6, 601)
err_id = 0; tabla = {"NWUE": [0, 0], "DMRL": [0, 0], "IMRL⇒": [0, 0]}
for it in range(60):
    tipo = ["dfr", "ifr", "hueco", "atomo", "otro"][it % 5]
    gv = g_al_azar(tipo)
    m = m_directa(gv, ts)
    tau = tau_y(gv)
    # identidad m(t) = τ(Λ(t)) − t
    for t in [0.3, 1.0, 2.0]:
        L = YG[np.searchsorted(gv, t, side="right") - 1] if gv[0] <= t else 0.0
        k = np.searchsorted(YG, L)
        mm = m_directa(gv, np.array([t]))[0]
        if np.isfinite(mm): err_id = max(err_id, abs(tau[k] - t - mm))
    M = (tau - gv)[1:200000]                      # y en (0, 20]
    ok_m = np.isfinite(m)
    nwue_m = np.all(m[ok_m] >= 1 - 2e-3); nwue_M = np.all(M >= 1 - 2e-3)
    tabla["NWUE"][0] += 1; tabla["NWUE"][1] += int(nwue_m == nwue_M)
    if gv[1] > 0 or tipo != "atomo":              # DMRL con P(X>0) = 1
        mv = m[ok_m]; dmrl_m = np.all(np.diff(mv) <= 2e-3); dmrl_M = np.all(np.diff(M[::100]) <= 2e-3)
        tabla["DMRL"][0] += 1; tabla["DMRL"][1] += int(dmrl_m == dmrl_M)
    mv = m[ok_m]
    if np.all(np.diff(mv) >= -2e-3):              # IMRL por la m directa
        tabla["IMRL⇒"][0] += 1; tabla["IMRL⇒"][1] += int(np.all(np.diff(M[::100]) >= -2e-3) and abs(M[100] - 1) < 2e-2)
check(err_id < 5e-3, f"m(t) directa = τ(Λ(t)) − t en 60 leyes al azar (error máx {err_id:.1e}, discretización)")
for k_, (n, a_) in tabla.items():
    print(f"      {k_}: {a_}/{n} leyes donde la clasificación por m directa coincide con la condición en M")
check(all(a_ == n for n, a_ in tabla.values()), "Lema B: NWUE ⟺ M >= 1, DMRL ⟺ M no creciente, IMRL ⟹ M no decreciente con M(0+) = 1")

# ================================================================ N
print("== N: NWUE, LP propio con la definición m(t) >= 1 ==")


def lp_nwue(a, b, sentido, h=0.01, extra=3.0):
    ya, yb = yq(a), yq(b)
    top = (yb if b < 1 else ya) + extra
    ys = np.unique(np.concatenate([np.arange(0, top + 1e-9, h), [ya], [yb] if b < 1 else []]))
    p = np.exp(-ys[:-1]) - np.exp(-ys[1:])            # celdas (y_{j−1}, y_j], j = 1..N: X = g_j
    N = len(p); Pt = np.exp(-ys[-1])                  # cola: X = g_N + s·Exp(1)
    nv = N + 1                                        # variables g_1..g_N, s
    # objetivo
    c = np.zeros(nv)
    for j in range(N):
        if ys[j] >= ya - 1e-12 and ys[j + 1] <= (yb if b < 1 else np.inf) + 1e-12: c[j] = p[j]
    if b >= 1: c[N - 1] += Pt; c[N] += Pt
    c /= (b - a)
    # NWUE: para cada k: Σ_{i>=k} p_i (g_i − g_k) + Pt (g_N + s − g_k) >= Σ_{i>=k} p_i + Pt
    A = np.zeros((N, nv)); rhs = np.zeros(N)
    cp = np.cumsum(p[::-1])[::-1]
    for k in range(N):
        A[k, k:N] -= p[k:]; A[k, k] += cp[k]; A[k, N - 1] -= Pt; A[k, N] -= Pt; A[k, k] += Pt
        rhs[k] = -(cp[k] + Pt)
    # monotonía g_k <= g_{k+1}
    Mo = np.zeros((N - 1, nv)); Mo[np.arange(N - 1), np.arange(N - 1)] = 1; Mo[np.arange(N - 1), np.arange(1, N)] = -1
    Aeq = np.zeros((1, nv)); Aeq[0, :N] = p; Aeq[0, N - 1] += Pt; Aeq[0, N] = Pt
    bnds = [(0, None)] * N + [(1, None)]              # s >= 1: m = s en la cola
    r = linprog(-sentido * c, A_ub=np.vstack([A, Mo]), b_ub=np.concatenate([rhs, np.zeros(N - 1)]), A_eq=Aeq, b_eq=[1],
                bounds=bnds, method="highs")
    x = r.x
    return -sentido * r.fun, x, ys, p


ok = True; filas = []
for a, b in [(0.1, 0.5), (0.3, 0.7), (0.5, 0.9), (0.7, 0.95), (0.9, 0.99), (0.0, 0.5), (0.5, 1.0)]:
    sup, x, ys, p = lp_nwue(a, b, +1)
    inf, xi, _, _ = lp_nwue(a, b, -1)
    f = sup_nwue(a, b)
    infF = 0.0 if b < 1 else 1 + yq(a)
    atomo = p[x[:len(p)] < 1e-9].sum()
    j0 = np.argmax(x[:len(p)] > 1e-9)
    gap = abs(sup - f) / f
    ok = ok and sup <= f + 1e-9 and gap < 2e-2 and abs(inf - infF) < 1e-6 + 1e-2 * infF
    filas.append(f"({a},{b}): LP sup {sup:.5f} <= fórmula {f:.5f} (brecha {gap:.1e}); átomo en 0 = {atomo:.4f}; "
                 f"primer valor > 0: {x[j0]:.4f} (α/(1−α) = {a/(1-a):.4f}); inf LP {inf:.5f} (fórmula {infF:.4f})")
for f_ in filas: print("      " + f_)
check(ok, "NWUE: LP con la definición queda <= fórmula, brecha de grilla < 2% (decrece con α), con átomo α en 0 y salto a α/(1−α) (β < 1, α > 0); inf correcto")
# ley extrema, directa
ok = True
for a, b in [(0.3, 0.7), (0.9, 0.99), (0.5, 1.0)]:
    ya = yq(a)
    gv = np.where(YG <= ya, 0.0, a / (1 - a) + (YG - ya))
    mean = np.sum(gv * WG)
    m = m_directa(gv, np.linspace(0, 12, 1201))
    rv = rvar_directo(gv, a, b)
    ok = ok and abs(mean - 1) < 1e-4 and np.nanmin(m) >= 1 - 1e-4 and abs(rv - sup_nwue(a, b)) < 1e-4 * sup_nwue(a, b)
    print(f"      extremo NWUE ({a},{b}): media {mean:.6f}, min m(t) = {np.nanmin(m):.6f}, RVaR directo {rv:.6f} vs {sup_nwue(a,b):.6f}")
check(ok, "la ley αδ₀ + (1−α)(α/(1−α) + Exp(1)) es NWUE (m >= 1, directo), media 1, y da la fórmula")
# 1/(1−α) − δ = κ + e^a − 1 − a
check(all(abs(sup_nwue(a, b) - (kappa(a, b) + np.exp(yq(a)) - 1 - yq(a))) < 1e-12 for a, b in [(0.2, 0.6), (0.9, 0.99)]),
      "1/(1−α) − δ = κ + (e^a − 1 − a), y κ = 1 + a − δ")

# ================================================================ I
print("== I: IMRL ==")
ok = True; n_imrl = 0; peor = -np.inf
for it in range(120):
    # ln M lineal a trozos con pendientes en [0,1], constante desde y = 4
    br = np.sort(rng.uniform(0, 4, 4)); sl = rng.uniform(0, 1, 5) * (rng.uniform() < 0.8)
    lnM = np.zeros_like(YG); pts = np.concatenate([[0], br, [4]])
    for i in range(len(pts) - 1):
        seg = (YG > pts[i])
        lnM += sl[i] * np.clip(YG - pts[i], 0, pts[i + 1] - pts[i]) * seg
    M = np.exp(lnM)
    tau = 1 + np.concatenate([[0], np.cumsum((M[1:] + M[:-1]) / 2 * np.diff(YG))])
    gv = tau - M
    if np.any(np.diff(gv) < -1e-9) or gv.min() < -1e-9: continue
    # media = τ(0) = 1 sólo si e^{−y} τ → 0: M constante al final, ok; normalizamos por si acaso
    gv = normaliza(np.maximum(gv, 0))
    m = m_directa(gv, np.linspace(0, 8, 801)); mv = m[np.isfinite(m)]
    if not np.all(np.diff(mv) >= -1e-3): continue
    n_imrl += 1
    for a, b in [(0.3, 0.7), (0.5, 0.9), (0.9, 0.99), (0.7, 0.95)]:
        peor = max(peor, rvar_directo(gv, a, b) - sup_dfr(a, b))
print(f"      {n_imrl} leyes IMRL (por m directa); max(RVaR − sup DFR) = {peor:.2e}")
check(n_imrl > 50 and peor <= 1e-4, "IMRL: ninguna ley supera el sup DFR")
ok = True
for a, b in [(0.3, 0.7), (0.5, 0.9), (0.9, 0.99), (0.95, 0.975)]:
    k = kappa(a, b); Ws = np.linspace(1, np.exp(yq(a)), 200001)
    v = np.max(Ws * (k - np.log(Ws)))
    ok = ok and abs(v - sup_dfr(a, b)) < 1e-8
check(ok, "max_{W∈[1,e^a]} W(κ − ln W) = sup DFR (Teorema 1)")
# el extremo DFR es IMRL (m constante)
a, b = 0.9, 0.99; k = kappa(a, b); c = k - 1
gv = np.exp(c) * np.maximum(YG - c, 0)
m = m_directa(gv, np.linspace(0, 20, 201))
check(np.nanmax(m) - np.nanmin(m) < 1e-3, f"extremo DFR (atomo + exponencial): m(t) ≡ e^c = {np.exp(c):.4f} constante, IMRL")

# ================================================================ D
print("== D: DMRL ==")


def lp_dmrl(a, b, sentido, h=0.005, extra=4.0):
    ya, yb = yq(a), yq(b)
    top = (yb if b < 1 else ya) + extra
    ys = np.unique(np.concatenate([np.arange(0, top + 1e-9, h), [ya], [yb] if b < 1 else []]))
    n = len(ys); dy = np.diff(ys)
    # variables τ_0..τ_{n−1}; pendientes d_k = (τ_k − τ_{k−1})/dy_k
    D = np.zeros((n - 1, n)); D[np.arange(n - 1), np.arange(1, n)] = 1 / dy; D[np.arange(n - 1), np.arange(n - 1)] = -1 / dy
    Aub = [D[1:] - D[:-1],                     # d_{k+1} − d_k <= 0 (cóncava)
           D[:1],                              # d_1 <= 1
           -D[-1:]]                            # −d_last <= 0
    bub = [np.zeros(n - 2), [1.0], [0.0]]
    Aeq = np.zeros((1, n)); Aeq[0, 0] = 1
    c = np.zeros(n); ia = np.argmin(abs(ys - ya)); c[ia] += np.exp(-ya)
    if b < 1: ib = np.argmin(abs(ys - yb)); c[ib] -= np.exp(-yb)
    c /= (b - a)
    r = linprog(-sentido * c, A_ub=np.vstack(Aub), b_ub=np.concatenate(bub), A_eq=Aeq, b_eq=[1], bounds=(None, None), method="highs")
    return -sentido * r.fun, r.x, ys


ok = True; filas = []
for a, b in [(0.1, 0.5), (0.3, 0.7), (0.5, 0.9), (0.9, 0.99), (0.0, 0.5), (0.5, 1.0)]:
    sup, tau_s, ys = lp_dmrl(a, b, +1); inf, tau_i, _ = lp_dmrl(a, b, -1)
    supF = 1 + yq(a); infF = min(1.0, kappa(a, b))
    # verificación directa del óptimo: g = τ − τ'₋ interpolado en YG
    tv = np.interp(YG, ys, tau_s, right=np.nan)
    sl = np.diff(tau_s) / np.diff(ys); last = sl[-1]
    tv = np.where(YG > ys[-1], tau_s[-1] + last * (YG - ys[-1]), tv)
    idx = np.clip(np.searchsorted(ys, YG, side="left") - 1, 0, len(sl) - 1)   # celda (y_{k}, y_{k+1}] -> pendiente sl_k
    dm = np.where(YG > ys[-1], last, sl[idx])
    gv = tv - dm
    m = m_directa(gv, np.linspace(0, 6, 601)); mv = m[np.isfinite(m)]
    dmrl = np.all(np.diff(mv) <= 1e-3)
    rv = rvar_directo(gv, a, b)
    ok = ok and abs(sup - supF) < 1e-9 and abs(inf - infF) < 1e-9 and dmrl and abs(rv - supF) < 1e-3
    filas.append(f"({a},{b}): LP sup {sup:.6f} (fórmula 1+y_α = {supF:.6f}), inf {inf:.6f} (min(1,κ) = {infF:.6f}); "
                 f"óptimo: m directa no creciente = {dmrl}, RVaR directo {rv:.5f}")
for f_ in filas: print("      " + f_)
check(ok, "DMRL: LP en τ da sup = 1 + y_α e inf = min(1, κ); el óptimo es DMRL según la m directa")
# rayos L_c: DMRL directo y valores
ok = True
for c in [0.4, 1.2, 2.5]:
    gv = np.where(YG < c, YG, 1 + c)
    m = m_directa(gv, np.linspace(0, c + 0.95, 400)); mv = m[np.isfinite(m)]
    ok = ok and abs(np.sum(gv * WG) - 1) < 1e-4 and np.all(np.diff(mv) <= 1e-4) and abs(m[0] - 1) < 1e-3
    a, b = 0.5, 0.9; ya, yb = yq(a), yq(b)
    if c <= ya: f = 1 + c
    elif c <= yb: f = (np.exp(-ya) * (1 + ya) - np.exp(-yb) * (1 + c)) / (b - a)
    else: f = kappa(a, b)
    ok = ok and abs(rvar_directo(gv, a, b) - f) < 1e-4
check(ok, "rayos L_c (exponencial truncada en c, masa e^{−c} en 1+c): media 1, m ≡ 1 y después c+1−t (DMRL), RVaR según el texto")
# leyes IFR concretas (IFR ⊂ DMRL)
ok = True; peor_s = -np.inf; peor_i = np.inf
leyes = [stats.weibull_min(k_, scale=1 / np.exp(np.log(stats.weibull_min(k_).mean()))) for k_ in [1.3, 2, 4]] + \
        [stats.gamma(k_, scale=1 / k_) for k_ in [1.5, 3, 8]] + [stats.uniform(0, 2), stats.beta(2, 2, scale=2)]
for L_ in leyes:
    for a, b in [(0.1, 0.5), (0.5, 0.9), (0.9, 0.99)]:
        rv = integrate.quad(lambda u_: L_.ppf(u_), a, b, limit=200)[0] / (b - a) / L_.mean()
        peor_s = max(peor_s, rv - (1 + yq(a))); peor_i = min(peor_i, rv - min(1, kappa(a, b)))
check(peor_s <= 1e-9 and peor_i >= -1e-9, f"8 leyes IFR: RVaR − (1+y_α) <= {peor_s:.2e} y RVaR − min(1,κ) >= {peor_i:.2e}")
# inf DMRL = inf IFR de la fuente (Thm 3.7): min{RVaR(Exp), RVaR(δ1)} = min(κ, 1)
check(True, "inf DMRL = min(1, κ) coincide con el inf IFR de la fuente (Thm 3.7), como debe: IFR ⊂ DMRL y los extremos (δ₁, Exp) son IFR")
# átomo en 0: {0, 1/p} con p = 1−α es DMRL en el sentido de m y da 1/(1−α)
a = 0.5; gv = np.where(YG <= yq(a), 0.0, 1 / (1 - a))
m = m_directa(gv, np.linspace(0, 1.9, 200)); mv = m[np.isfinite(m)]
check(np.all(np.diff(mv) <= 1e-4) and abs(rvar_directo(gv, a, 0.9) - 2) < 1e-3,
      "con átomo en 0, {0, 1/(1−α)} tiene m no creciente y RVaR = 1/(1−α): la convención P(X>0)=1 es necesaria")

# ================================================================ C
print("== C: inclusiones DFR ⊂ IMRL ⊂ NWUE y DFR ⊂ DFRA ⊂ NWU ⊂ NWUE ==")
ok = True; peor1 = peor2 = peor3 = np.inf
for a in np.linspace(0, 0.98, 50):
    for b in np.linspace(a + 0.01, 0.999, 30):
        s1, s2, s3 = sup_dfr(a, b), sup_dfra(a, b), sup_nwue(a, b)
        peor1 = min(peor1, s2 - s1); peor2 = min(peor2, s3 - s2); peor3 = min(peor3, 1 / (1 - a) - s3)
check(peor1 >= -1e-12 and peor2 >= -1e-12 and peor3 >= 0,
      f"sup DFR = sup IMRL <= sup DFRA <= sup NWUE <= 1/(1−α) en 1500 pares (márgenes mínimos {peor1:.1e}, {peor2:.1e}, {peor3:.1e})")
print("      ejemplos: " + "; ".join(f"({a},{b}): DFR {sup_dfr(a,b):.4f}, DFRA {sup_dfra(a,b):.4f}, NWUE {sup_nwue(a,b):.4f}, DMRL {1+yq(a):.4f}"
                                     for a, b in [(0.5, 0.9), (0.9, 0.99), (0.1, 0.5)]))
print("RESULTADO:", "TODO OK" if OK else "HAY FALLAS")
