"""exp13: RVaR con media 1 bajo NWUE, DMRL, IMRL y NWU (chequeos de la §3.9).

(1) NWUE: LP independiente en el dominio t (leyes discretas en una grilla x, restriccion
    pi(x_{k+1}) >= Fbar(x_k), que es m(t) >= 1 en todo t), RVaR via H(alpha) - H(beta)
    con H(beta) = min_t [(1-beta) t + pi(t)] (barrido en t). Compara con la forma cerrada.
(2) DMRL e IMRL: leyes al azar construidas desde tau (concava / convexa), MRL calculada
    directamente desde la ley; chequeo de monotonia y de las cotas.
(3) NWU: LP sobre g superaditiva en grilla y (sin rayos simples); estructura del optimo.
Uso: python exp13_nwue_dmrl.py  (un solo proceso)
"""
import numpy as np
from scipy.optimize import linprog
from scipy.sparse import lil_matrix, csr_matrix

PARES = [(0.5, 0.9), (0.9, 0.99), (0.1, 0.5), (0.3, 0.7), (0.0, 0.5), (0.7, 0.95)]


def ya(u):
    return -np.log1p(-u)


def kappa(al, be):
    a, b = ya(al), ya(be)
    return ((1 - al) * (1 + a) - (1 - be) * (1 + b)) / (be - al)


def sup_nwue(al, be):
    a, b = ya(al), ya(be)
    return (1 - (1 - be) * (1 / (1 - al) + b - a)) / (be - al)


def sup_dfra(al, be):
    return kappa(al, be) / ((1 - al) * (1 + ya(al)))


def sup_dfr(al, be):
    k = kappa(al, be)
    return k if k <= 1 else np.exp(k - 1)


def rvar_discreta(x, p, al, be):
    """RVaR de la ley discreta sum p_i delta_{x_i} (x creciente)."""
    c = np.concatenate([[0.0], np.cumsum(p)])
    tot = 0.0
    for i in range(len(x)):
        lo, hi = max(c[i], al), min(c[i + 1], be)
        if hi > lo:
            tot += x[i] * (hi - lo)
    return tot / (be - al)


# ---------------------------------------------------------------- (1) NWUE LP
def lp_nwue(al, be, h=0.05, xmax=None):
    """Atomos p_i en la grilla x_0..x_{n-1} y una cola p_T con ley xmax + Exp(1) (MRL = 1 desde xmax;
    sin cola ninguna ley de soporte acotado es NWUE). La cola se fuerza dentro del (1-alpha) superior."""
    s = al / (1 - al)
    if xmax is None:
        xmax = s + 2 * (ya(be) - ya(al)) + 8.0
    x = np.arange(0.0, xmax + h / 2, h)
    n = len(x)
    xm = x[-1]
    N = n + 1  # p_0..p_{n-1}, p_T
    # pi(t) = sum p_i (x_i - t)_+ + p_T (xm + 1 - t)  (t <= xm);  Fbar(x_k) = sum_{i>k} p_i + p_T
    def pi_row(t):
        r = np.zeros(N)
        r[:n] = np.maximum(x - t, 0.0)
        r[n] = xm + 1 - t
        return r
    A = np.zeros((n - 1, 2 * N))
    for k in range(n - 1):
        fb = np.zeros(N)
        fb[k + 1:n] = 1
        fb[n] = 1
        A[k, :N] = -(pi_row(x[k + 1]) - fb)
    Aq = np.hstack([-np.eye(N), np.eye(N)])
    A_ub = csr_matrix(np.vstack([A, Aq]))
    b_ub = np.zeros(A_ub.shape[0])
    A_eq = np.zeros((4, 2 * N))
    A_eq[0, :N] = 1
    A_eq[1, :n] = x
    A_eq[1, n] = xm + 1
    A_eq[2, N:] = 1
    A_eq[3, n] = 1
    A_eq[3, N + n] = -1  # q_T = p_T
    b_eq = [1, 1, 1 - al, 0]
    best, arg = -np.inf, None
    for t in x:
        c = np.zeros(2 * N)
        c[N:N + n] = -x
        c[N + n] = -(xm + 1)
        c[:N] = pi_row(t)
        r = linprog(c, A_ub=A_ub, b_ub=b_ub, A_eq=A_eq, b_eq=b_eq, bounds=(0, None), method="highs")
        if r.status == 0:
            val = (-r.fun - (1 - be) * t) / (be - al)
            if val > best:
                best, arg = val, (t, r.x[:N].copy())
    return best, np.append(x, xm + 1), arg


# ---------------------------------------------------------------- (2) DMRL / IMRL
def ley_desde_tau(tau_p, y):
    """g = tau - tau'; devuelve cuantiles g en la grilla y (y equiespaciada)."""
    return None


def mrl_directa(gv, w):
    """Ley discreta: valores gv (crecientes) con pesos w. Devuelve (t, m(t)) en una grilla fina."""
    xs = np.unique(gv)
    ps = np.array([w[gv == v].sum() for v in xs])
    tt = np.linspace(0, xs[-1] * 0.999, 3000)
    m = []
    for t in tt:
        sel = xs > t
        Fb = ps[sel].sum()
        if Fb < 1e-12:
            m.append(np.nan)
            continue
        m.append((ps[sel] * (xs[sel] - t)).sum() / Fb)
    return tt, np.array(m), xs, ps


def chequeo_mrl(rng, tipo, ntest=150):
    """tipo 'DMRL': tau concava con tau'(0)<=1; 'IMRL': tau' (=w) con ln w 0..1-Lipschitz, w(0)=1.
    Usa cuantiles en nodos u_j (ley discreta equiprobable fina), y verifica m(t) directo."""
    J = 4000
    u = (np.arange(J) + 0.5) / J
    yv = -np.log1p(-u)
    viol_mono = 0
    worst = {}
    for _ in range(ntest):
        if tipo == "DMRL":
            # tau' = mezcla de 1{y<c}: w(y) = sum_k pk 1{y<c_k}
            K = rng.integers(1, 4)
            cs = rng.exponential(1.5, K)
            pk = rng.dirichlet(np.ones(K)) * rng.uniform(0.3, 1.0)
            wfun = lambda y: (pk[None, :] * (y[:, None] < cs[None, :])).sum(1)
            Tfun = lambda y: 1 + (pk[None, :] * np.minimum(y[:, None], cs[None, :])).sum(1)
        else:
            # ln w: pendientes en {0,1} por tramos alternados, w(0)=1
            br = np.sort(rng.exponential(1.0, 4).cumsum())
            def wfun(y, br=br):
                lw = np.zeros_like(y)
                prev = 0.0
                for i, e in enumerate(br):
                    if i % 2 == 0:
                        lw += np.clip(y - prev, 0, e - prev)
                    prev = e
                return np.exp(lw)
            yy = np.linspace(0, 40, 400001)
            ww = wfun(yy)
            cum = np.concatenate([[0], np.cumsum((ww[1:] + ww[:-1]) / 2 * np.diff(yy))])
            Tfun = lambda y, yy=yy, cum=cum: 1 + np.interp(y, yy, cum)
        gv = Tfun(yv) - wfun(yv)
        # la media de la ley discreta no es exactamente 1: normalizamos
        gv = np.maximum.accumulate(gv)
        gv = gv / gv.mean()
        tt, m, xs, ps = mrl_directa(np.round(gv, 10), np.full(J, 1.0 / J))
        mm = m[~np.isnan(m)]
        d = np.diff(mm)
        if tipo == "DMRL":
            ok = (d <= 1e-3).all()
        else:
            # IMRL: en la discretizacion hay dientes de sierra de orden 1/J en t; tolerancia
            ok = (d >= -2e-2).all()
        viol_mono += (not ok)
        for al, be in PARES:
            # RVaR de la ley equiprobable
            r = rvar_discreta(np.sort(gv), np.full(J, 1.0 / J), al, be)
            if tipo == "DMRL":
                cota_sup, cota_inf = 1 + ya(al), min(1.0, kappa(al, be))
                exc = max(r - cota_sup, cota_inf - r)
            else:
                exc = r - sup_dfr(al, be)
            worst[(al, be)] = max(worst.get((al, be), -np.inf), exc)
    return viol_mono, worst


# ---------------------------------------------------------------- (3) NWU LP
def pesos_hat(yg, lo, hi, fino=200000):
    """w_k = int_{lo}^{hi} phi_k(y) e^{-y} dy, phi_k hat de la interpolacion lineal en yg."""
    yy = np.linspace(lo, hi, fino)
    f = np.exp(-yy)
    h = yg[1] - yg[0]
    w = np.zeros(len(yg))
    idx = np.clip(((yy - yg[0]) / h).astype(int), 0, len(yg) - 2)
    lam = (yy - yg[idx]) / h
    dy = (hi - lo) / (fino - 1)
    trap = np.full(fino, dy)
    trap[0] = trap[-1] = dy / 2
    np.add.at(w, idx, (1 - lam) * f * trap)
    np.add.at(w, idx + 1, lam * f * trap)
    return w


def lp_nwu(al, be, h=0.06, ymax=12.0):
    yg = np.arange(0, ymax + h / 2, h)
    K = len(yg)
    a, b = ya(al), ya(be)
    wr = pesos_hat(yg, a, min(b, ymax), 400000) / (be - al)
    wm = pesos_hat(yg, 0, ymax, 400000)
    # cola lineal con pendiente (g_K - g_{K-1})/h : int_Y^inf (gK + s(y-Y)) e^-y = e^-Y (gK + s)
    eY = np.exp(-ymax)
    wm[-1] += eY + eY / h
    wm[-2] -= eY / h
    if b > ymax:
        raise ValueError("ymax chico")
    rows = []
    # superaditividad g_{i+j} >= g_i + g_j, 1<=i<=j, i+j<=K-1
    for i in range(1, K):
        for j in range(i, K - i):
            rows.append((i, j, i + j))
    A = lil_matrix((len(rows) + K - 1, K))
    for r, (i, j, k) in enumerate(rows):
        A[r, i] += 1
        A[r, j] += 1
        A[r, k] -= 1
    for k in range(K - 1):  # monotonia g_k <= g_{k+1}
        A[len(rows) + k, k] = 1
        A[len(rows) + k, k + 1] = -1
    A = A.tocsr()
    bnd = [(0, 0)] + [(0, None)] * (K - 1)  # g(0) = 0 (superaditividad con y2=0 da g(0)<=0)
    res = {}
    for sg in (+1, -1):
        r = linprog(-sg * wr, A_ub=A, b_ub=np.zeros(A.shape[0]), A_eq=wm[None, :], b_eq=[1.0],
                    bounds=bnd, method="highs")
        res[sg] = (sg * -r.fun if r.status == 0 else np.nan, r.x if r.status == 0 else None)
    return yg, res


def describe_g(yg, g, a, b):
    h = yg[1] - yg[0]
    d = np.diff(g) / h
    out = []
    # tramos: cero, saltos (pendiente grande), pendientes
    zero_end = yg[np.argmax(g > 1e-6)] if (g > 1e-6).any() else np.inf
    out.append(f"g = 0 hasta y ~ {zero_end:.3f} (y_alpha = {a:.3f}, y_beta = {b:.3f})")
    jumps = np.where(d * h > 0.05 * max(g.max(), 1e-9))[0]
    if len(jumps):
        out.append("saltos (incrementos > 5% de max g) en y ~ " + ", ".join(f"{yg[j]:.2f}" for j in jumps[:8]))
    for yq in (a, (a + b) / 2, b, b + 1, b + 3):
        k = min(int(round(yq / h)), len(g) - 2)
        out.append(f"  g({yg[k]:.2f}) = {g[k]:.4f}, g/y = {g[k] / max(yg[k], 1e-9):.4f}, pendiente = {d[k]:.4f}")
    return out


if __name__ == "__main__":
    print("== (1) NWUE: LP independiente en dominio t vs forma cerrada ==")
    for al, be in PARES:
        v, x, (t, p) = lp_nwue(al, be)
        cf = sup_nwue(al, be)
        top = np.argsort(-p)[:3]
        print(f"(al,be)=({al},{be}): LP={v:.5f}  cerrada={cf:.5f}  dif={v - cf:+.2e}  "
              f"DFRA={sup_dfra(al, be):.5f}  DFR={sup_dfr(al, be):.5f}  "
              f"atomo en 0={p[0]:.4f} (alpha={al}); inicio de la cola ~ {x[np.argmax((p > 1e-6) & (x > 0))]:.3f} "
              f"(alpha/(1-alpha)={al / (1 - al):.3f})")
    print()
    rng = np.random.default_rng(13)
    for tipo in ("DMRL", "IMRL"):
        vm, worst = chequeo_mrl(rng, tipo)
        print(f"== (2) {tipo}: 150 leyes al azar; violaciones de monotonia de m(t) directa: {vm}")
        for k, e in worst.items():
            print(f"   {k}: max exceso sobre la cota = {e:+.2e}")
    print()
    print("== (3) NWU: LP sobre g superaditiva (grilla h=0.06, ymax=12) ==")
    for al, be in [(0.5, 0.9), (0.9, 0.99), (0.3, 0.7), (0.1, 0.5)]:
        yg, res = lp_nwu(al, be)
        vs, gs = res[+1]
        vi, gi = res[-1]
        print(f"(al,be)=({al},{be}): sup_NWU(LP)={vs:.5f}  [DFRA {sup_dfra(al, be):.5f} <= . <= NWUE {sup_nwue(al, be):.5f}]  inf_NWU(LP)={vi:.2e}")
        for line in describe_g(yg, gs, ya(al), ya(be)):
            print("   ", line)
