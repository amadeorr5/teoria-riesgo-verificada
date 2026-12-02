"""Revisión independiente de R3 (no reutiliza código de exp05/exp06).

Arma la matriz del sistema (2.7) de Grigutis–Petkelis (arXiv:2607.11275v1)
directamente de las definiciones del paper (pp. 7-9):
  - incógnitas pi^{(j+1)}_i, 0 <= i < -m_j  (bloque j; orden del paper: j=N,1,..,N-1)
  - fila de una raíz alpha de G_{S_N}=1, |alpha|<=1, alpha != 0,1:
        entrada (j,i) = pref_j(alpha) * alpha^{m_j} * sum_{r=0}^{-m_j-1-i} alpha^{r+i} F_{X_j}(m_j+r)
    con pref_N = 1, pref_j = G_{X_N+X_1+...+X_{j-1}} (j<N)   [bloques B_j, p. 9]
  - raíz múltiple: derivadas (NOTE 1); clusters numéricos: diferencias divididas
  - última fila: lo mismo en s=1 (prefijos = 1) = lado izquierdo de (2.6)
Caso con algún m_j > 0: sistema reducido como en el Ejemplo 1 del paper
(se quitan las incógnitas que valen 0 a priori: pi^{(j+1)}_i con i < L_{j+1}).

Cada X_j = m_j + Y_j, con Y_j >= 0 de p.g.f. racional N_j(s)/D_j(s)
(soporte finito: D_j = 1; cola geométrica: D_j = 1 - q s).

Chequeos:
 A. Ejemplos 3 y 4 del paper (valores exactos publicados).
 B. Cuenta de raíces en el disco cerrado = kappa.
 C. A pi_verdadero = E  (pi verdadero por iteración de valores, independiente).
 D. Lema 1 impreso (prefijo 1 en j=1) vs. convención de la matriz.
 E. sigma_min relativo en familias al azar y adversariales
    (E S_N ~ 0-, soportes reticulares/periódicos, casi-reticulares, colas, raíces dobles).
 F. Búsqueda por optimización del mínimo de sigma_min.
 G. Casos con algún m_j > 0 (sistema reducido, fuera del alcance de R3).
Uso:  .venv/Scripts/python proyectos/03-determinantes-ruina-discreta/experimentos/revision_R3.py
"""
import sys
import numpy as np
import mpmath as mp
from scipy.optimize import minimize, linprog

mp.mp.dps = 40
rng = np.random.default_rng(20261202)


# ---------------------------------------------------------------- polinomios
def pmul(a, b):
    out = [mp.mpf(0)] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            out[i + j] += x * y
    return out


def psub(a, b):
    n = max(len(a), len(b))
    a = list(a) + [0] * (n - len(a))
    b = list(b) + [0] * (n - len(b))
    return [x - y for x, y in zip(a, b)]


def peval(a, s):
    return mp.polyval(list(reversed(a)), s)


def pder(a):
    return [i * a[i] for i in range(1, len(a))]


# ---------------------------------------------------------------- caminata
class Walk:
    """m: lista de m_j; num[j], den[j]: coeficientes (orden creciente) de la p.g.f. de Y_j."""

    def __init__(self, m, num, den=None):
        self.N = len(m)
        self.m = list(m)
        self.num = [[mp.mpf(x) for x in a] for a in num]
        self.den = [[mp.mpf(x) for x in a] for a in den] if den else [[mp.mpf(1)] for _ in m]
        for j in range(self.N):  # normalizar
            tot = peval(self.num[j], 1) / peval(self.den[j], 1)
            self.num[j] = [x / tot for x in self.num[j]]
        self.D = sum(self.m)
        self.kappa = -self.D
        assert self.D < 0

    def GY(self, j, s):
        return peval(self.num[j], s) / peval(self.den[j], s)

    def GX(self, j, s):
        return s ** self.m[j] * self.GY(j, s)

    def EY(self, j):
        n, d = self.num[j], self.den[j]
        return (peval(pder(n), 1) * peval(d, 1) - peval(n, 1) * peval(pder(d), 1)) / peval(d, 1) ** 2

    def ES(self):
        return sum(self.m[j] + self.EY(j) for j in range(self.N))

    def ycoef(self, j, K):
        """primeros K coeficientes de Y_j (serie de N/D)."""
        n, d = self.num[j], self.den[j]
        c = []
        for k in range(K):
            v = n[k] if k < len(n) else mp.mpf(0)
            for t in range(1, min(k, len(d) - 1) + 1):
                v -= d[t] * c[k - t]
            c.append(v / d[0])
        return c

    def pmf(self, j, K):  # P(X_j = m_j + t), t<K
        return self.ycoef(j, K)

    def F(self, j, x):  # F_{X_j}(x)
        t = x - self.m[j]
        if t < 0:
            return mp.mpf(0)
        return mp.fsum(self.ycoef(j, t + 1))

    def Ppoly(self):
        """polinomio cuyo conjunto de ceros en el disco cerrado = ceros de s^kappa(G_SN - 1)."""
        Nn, Dd = [mp.mpf(1)], [mp.mpf(1)]
        for j in range(self.N):
            Nn = pmul(Nn, self.num[j])
            Dd = pmul(Dd, self.den[j])
        # s^kappa (G_SN - 1) = prod N / prod D - s^kappa
        return psub(Nn, [mp.mpf(0)] * self.kappa + Dd)

    def L(self):
        """L_j = max(0, sumas parciales de m desde j): cota inferior determinista de M_j."""
        out = []
        for j in range(self.N):
            best, acc = 0, 0
            for n in range(self.N):
                acc += self.m[(j + n) % self.N]
                best = max(best, acc)
            out.append(best)
        return out

    def unknowns(self):
        """lista de (j, i): pi^{(j+1)}_i incógnita, orden del paper (bloque j=N primero)."""
        Ls = self.L()
        out = []
        for j in [self.N - 1] + list(range(self.N - 1)):
            lo = Ls[(j + 1) % self.N]
            for i in range(lo, -self.m[j]):
                out.append((j, i))
        return out

    def pref(self, j, s, printed=False):
        """prefijo del bloque j (0-indexado; j=N-1 es el bloque N)."""
        N = self.N
        if printed:  # Lema 1 tal como está impreso: j=1 -> 1, j>=2 -> G_{X_N+X_1+..+X_{j-1}}
            if j == 0:
                return mp.mpf(1)
            idx = [N - 1] + list(range(0, j))
        else:  # convención de la matriz (bloques B_j, p. 9) y de (3.10)
            if j == N - 1:
                return mp.mpf(1)
            idx = [N - 1] + list(range(0, j))
        v = mp.mpf(1)
        for k in idx:
            v *= self.GX(k, s)
        return v

    def entry(self, j, i, s, printed=False):
        m = self.m[j]
        inner = mp.fsum(s ** (r + i) * self.F(j, m + r) for r in range(0, -m - i))
        return self.pref(j, s, printed) * s ** m * inner


def roots_in_disk(w, tol=mp.mpf(10) ** -25):
    P = w.Ppoly()
    while abs(P[-1]) < mp.mpf(10) ** -30:
        P = P[:-1]
    rts = mp.polyroots(list(reversed(P)), maxsteps=400, extraprec=300)
    inside = [r for r in rts if abs(r) <= 1 + tol]
    return inside, rts


def cluster(rts, d=1e-6):
    cl = []
    for r in rts:
        for c in cl:
            if abs(c[0] - r) < d:
                c.append(r)
                break
        else:
            cl.append([r])
    return cl


def build(w, printed=False, cl_tol=1e-6):
    """matriz (2.7). Para clusters de raíces usa diferencias divididas (=> derivadas/k! en el límite)."""
    inside, allr = roots_in_disk(w)
    unk = w.unknowns()
    one = [r for r in inside if abs(r - 1) < 1e-10]
    rest = [r for r in inside if abs(r - 1) >= 1e-10]
    rows, info = [], []
    for c in cluster(rest, cl_tol):
        if len(c) == 1:
            rows.append([w.entry(j, i, c[0], printed) for (j, i) in unk])
        else:
            # Newton: filas f[a1], f[a1,a2], ... ; si los puntos coinciden exactamente, derivadas
            pts = c
            if max(abs(a - pts[0]) for a in pts) < mp.mpf(10) ** -20:
                for k in range(len(pts)):
                    rows.append([mp.diff(lambda s: w.entry(j, i, s, printed), pts[0], k) / mp.factorial(k)
                                 for (j, i) in unk])
            else:
                vals = [[w.entry(j, i, a, printed) for (j, i) in unk] for a in pts]
                table = [vals]
                for k in range(1, len(pts)):
                    prev = table[-1]
                    table.append([[(prev[t + 1][c_] - prev[t][c_]) / (pts[t + k] - pts[t])
                                   for c_ in range(len(unk))] for t in range(len(pts) - k)])
                for k in range(len(pts)):
                    rows.append(table[k][0])
        info.append(len(c))
    rows.append([w.entry(j, i, mp.mpf(1), printed) for (j, i) in unk])
    A = mp.matrix(rows)
    return A, dict(n_in=len(inside), n_one=len(one), clusters=info, unk=unk,
                   min_dist_out=min([abs(r) - 1 for r in allr if abs(r) > 1 + mp.mpf(10) ** -25] or [mp.inf]),
                   max_abs_in=max([abs(r) for r in rest] or [mp.mpf(0)]))


def smin_rel(A, cols=False):
    """sigma_min/sigma_max con filas normalizadas (y columnas, si cols=True, iterando)."""
    M = np.array(A.tolist(), dtype=complex)
    M = M / np.linalg.norm(M, axis=1, keepdims=True)
    if cols:
        for _ in range(20):
            M = M / np.linalg.norm(M, axis=0, keepdims=True)
            M = M / np.linalg.norm(M, axis=1, keepdims=True)
    s = np.linalg.svd(M, compute_uv=False)
    return s[-1] / s[0], s[-1]


def smin_mp(A):
    M = A.copy()
    for r in range(M.rows):
        nr = mp.sqrt(mp.fsum(abs(M[r, c]) ** 2 for c in range(M.cols)))
        for c in range(M.cols):
            M[r, c] /= nr
    s = mp.svd_c(M, compute_uv=False)
    return min(s) / max(s)


# ---------------------------------------------------------------- pi verdadero
def true_pi(w, Lmax=600, iters=200000, tol=1e-15):
    """P(M_j <= x), x in [0,Lmax], por iteración de valores (independiente de (2.7))."""
    N = w.N
    K = Lmax + 5
    pm = [[float(v) for v in w.pmf(j, K)] for j in range(N)]
    g = [np.ones(Lmax + 1) for _ in range(N)]

    pm = [np.array(p) for p in pm]
    for it in range(iters):
        diff = 0.0
        for j in reversed(range(N)):
            nxt = g[(j + 1) % N]
            m = w.m[j]
            # g_j(x) = sum_{t=0}^{x-m} P(Y_j=t) g_{j+1}(x-m-t); g_{j+1}(y)=1 para y>Lmax (truncación)
            ymax = Lmax - m
            h = np.ones(ymax + 1)
            h[:Lmax + 1] = nxt[:min(Lmax, ymax) + 1] if ymax >= Lmax else nxt[:ymax + 1]
            conv = np.convolve(pm[j][:ymax + 1], h)[:ymax + 1]
            # índice x-m, para x = 0..Lmax ; si m>0, x-m<0 => 0
            new = np.array([conv[x - m] if x - m >= 0 else 0.0 for x in range(Lmax + 1)])
            diff = max(diff, np.max(np.abs(new - g[j])))
            g[j] = new
        if diff < tol:
            break
    pis = []
    for (j, i) in w.unknowns():
        G = g[(j + 1) % N]
        pis.append(G[i] - (G[i - 1] if i > 0 else 0.0))
    return np.array(pis), it


# ---------------------------------------------------------------- generadores
def rand_finite(N, mrange=(-3, 0), maxY=5, allow_pos=False, lattice=1):
    while True:
        if allow_pos:
            m = list(rng.integers(-3, 3, size=N))
        else:
            m = list(rng.integers(mrange[0], mrange[1] + 1, size=N))
        if sum(m) >= 0:
            continue
        num = []
        for j in range(N):
            K = rng.integers(1, maxY + 1)
            p = rng.dirichlet(np.ones(K + 1) * rng.choice([0.3, 1.0, 3.0]))
            p[0] = max(p[0], 1e-3)
            a = np.zeros(K * lattice + 1)
            a[::lattice] = p
            num.append([mp.mpf(float(x)) for x in a])
        w = Walk(m, num)
        if w.ES() < 0:
            return w


def tune_drift(w, target):
    """mezcla cada Y_j con una masa en H: Y_j -> (1-t)Y_j + t delta_H, y elige t para E S_N = target (<0)."""
    EY = sum(w.EY(j) for j in range(w.N))
    H = max(len(a) for a in w.num) + 2
    t = (target - w.D - EY) / (w.N * H - EY)
    if not (0 <= t < 1):
        return None
    num = []
    for j in range(w.N):
        a = [(1 - t) * x for x in w.num[j]] + [mp.mpf(0)] * (H + 1 - len(w.num[j]))
        a[H] += t
        num.append(a)
    return Walk(w.m, num)


# ---------------------------------------------------------------- main
def report_case(name, w, check_true=True, Lmax=300):
    A, info = build(w)
    unk = info["unk"]
    sq = (A.rows == A.cols)
    out = {"name": name, "m": w.m, "kappa": w.kappa, "ES": float(w.ES()),
           "rows": A.rows, "cols": A.cols, "n_in_disk": info["n_in"], "clusters": info["clusters"],
           "dist_out": float(info["min_dist_out"]), "max_in": float(info["max_abs_in"])}
    if sq:
        out["srel"] = smin_rel(A)[0]
        out["srel_eq"] = smin_rel(A, cols=True)[0]
    if check_true and sq:
        pis, it = true_pi(w, Lmax=Lmax)
        M = np.array(A.tolist(), dtype=complex)
        E = np.zeros(A.rows)
        E[-1] = -float(w.ES())
        out["resid_true"] = float(np.max(np.abs(M @ pis - E)))
        out["sol_err"] = float(np.max(np.abs(np.linalg.solve(M, E).real - pis)))
        Ap, _ = build(w, printed=True)
        Mp = np.array(Ap.tolist(), dtype=complex)
        out["resid_printed_L1"] = float(np.max(np.abs(Mp @ pis - E)))
    return out


def main():
    log = []

    def P(*a):
        s = " ".join(str(x) for x in a)
        print(s)
        log.append(s)
        sys.stdout.flush()

    # ---------- A. ejemplos del paper
    P("== A. Ejemplos del paper ==")
    # Ejemplo 4: N=1, X in {-3:5/54, -2:11/27, 1:1/2}; doble raíz -1/3; pi=(2/5,6/25,18/125)
    w4 = Walk([-3], [[mp.mpf(5) / 54, mp.mpf(11) / 27, 0, 0, mp.mpf(1) / 2]])
    A4, i4 = build(w4)
    E4 = mp.matrix([0, 0, -w4.ES()])
    sol = mp.lu_solve(A4, E4)
    P("Ej.4 clusters", i4["clusters"], "sol", [mp.nstr(x.real, 12) for x in sol], "esperado 0.4 0.24 0.144")
    # Ejemplo 3: N=2, m=(-1,-1), eps=0.1, delta=0.05
    eps, dl = mp.mpf("0.1"), mp.mpf("0.05")
    w3 = Walk([-1, -1], [[mp.mpf(1) / 2 + eps, 0, mp.mpf(1) / 2 - eps], [mp.mpf(1) / 2 + dl, 0, mp.mpf(1) / 2 - dl]])
    A3, i3 = build(w3)
    sol = mp.lu_solve(A3, mp.matrix([0, -w3.ES()]))
    P("Ej.3 raíces", i3["n_in"], "sol (pi0^(1),pi0^(2))", [mp.nstr(x.real, 12) for x in sol],
      "esperado", mp.nstr(2 * (eps + dl) / (1 + 2 * dl), 12), mp.nstr(2 * (eps + dl) / (1 + 2 * eps), 12))
    A3p, _ = build(w3, printed=True)
    P("Ej.3 con Lema 1 impreso: det =", mp.nstr(mp.det(A3p), 6),
      "; sol", [mp.nstr(x.real, 6) for x in mp.lu_solve(A3p, mp.matrix([0, -w3.ES()]))], "(negativas => impreso es errata)")

    # ---------- B-E. al azar
    P("\n== B-E. Casos al azar (m_j <= 0) ==")
    worst = (1, None)
    minseq = 1
    stats = {"n": 0, "bad_count": 0, "max_resid": 0, "max_sol_err": 0, "min_printed_resid": 1e9}
    for trial in range(120):
        N = int(rng.integers(1, 5))
        w = rand_finite(N, maxY=int(rng.integers(1, 6)))
        if w.kappa > 7:
            continue
        o = report_case("rand", w, check_true=(trial % 3 == 0), Lmax=800)
        stats["n"] += 1
        if o["n_in_disk"] != w.kappa:
            stats["bad_count"] += 1
            P("CUENTA DISTINTA", o)
        if "resid_true" in o:
            stats["max_resid"] = max(stats["max_resid"], o["resid_true"])
            stats["max_sol_err"] = max(stats["max_sol_err"], o["sol_err"])
            if N >= 2 and w.m[0] < 0:
                stats["n_printed"] = stats.get("n_printed", 0) + 1
                stats["fail_printed"] = stats.get("fail_printed", 0) + (o["resid_printed_L1"] > 1e-4)
                stats["min_printed_resid"] = min(stats["min_printed_resid"], o["resid_printed_L1"])
        if o["srel"] < worst[0]:
            worst = (o["srel"], o)
        minseq = min(minseq, o["srel_eq"])
    P("casos", stats["n"], "| cuenta != kappa:", stats["bad_count"],
      "| max |A pi_v - E|:", f"{stats['max_resid']:.2e}", "| max err sol:", f"{stats['max_sol_err']:.2e}")
    P("Lema 1 impreso (N>=2, m_1<0): casos", stats.get("n_printed"), "| residuo > 1e-4 en", stats.get("fail_printed"),
      "| min residuo:", f"{stats['min_printed_resid']:.2e}")
    P("peor sigma_min rel (filas norm.):", f"{worst[0]:.3e}", "| mismo caso equilibrado filas+cols:",
      f"{worst[1]['srel_eq']:.3e}", worst[1])
    P("peor sigma_min rel equilibrado sobre todos:", f"{minseq:.3e}")

    # ---------- E. familias adversariales
    P("\n== E. Adversariales ==")
    # E1: E S_N -> 0-
    for target in ["-1e-2", "-1e-4", "-1e-6", "-1e-9"]:
        mins, minse, last, cnt = 1, 1, None, 0
        for _ in range(12):
            w0 = rand_finite(int(rng.integers(1, 4)), maxY=4)
            w = tune_drift(w0, mp.mpf(target))
            if w is None or w.kappa > 6:
                continue
            o = report_case("drift", w, check_true=False)
            if o["n_in_disk"] != w.kappa:
                P("CUENTA DISTINTA", o)
            mins = min(mins, o["srel"]); minse = min(minse, o["srel_eq"]); cnt += 1
            last = o
        P(f"E S_N = {target}: {cnt} casos; min sigma_rel = {mins:.3e} (equil. {minse:.3e}); "
          f"ej. E S_N = {last['ES']:.1e}, dist. de la raíz exterior más cercana al círculo = {last['dist_out']:.2e}")
    # E2: soportes reticulares (raíces de la unidad en el borde)
    for h in [2, 3]:
        mins, nb = 1, 0
        for _ in range(15):
            N = int(rng.integers(1, 4))
            while True:
                m = [h * int(x) for x in rng.integers(-2, 1, size=N)]
                if sum(m) < 0:
                    break
            num = []
            for j in range(N):
                K = int(rng.integers(1, 4))
                p = rng.dirichlet(np.ones(K + 1))
                a = np.zeros(h * K + 1)
                a[::h] = p
                num.append([mp.mpf(float(x)) for x in a])
            w = Walk(m, num)
            if w.ES() >= 0 or w.kappa > 9:
                continue
            o = report_case("lattice", w, check_true=False)
            inside, _ = roots_in_disk(w)
            nb = max(nb, sum(1 for r in inside if abs(abs(r) - 1) < 1e-20))
            if o["n_in_disk"] != w.kappa:
                P("CUENTA DISTINTA", o)
            mins = min(mins, o["srel"])
        P(f"retículo h={h}: min sigma_rel = {mins:.3e}; máx. # raíces en |s|=1 = {nb}")
    # E3: casi reticular: masa eps fuera del retículo -> raíces muy cerca del borde
    for eps_ in [1e-3, 1e-6, 1e-9]:
        mins, dmin = 1, 1
        for _ in range(10):
            N = int(rng.integers(1, 3))
            m = [-2] * N
            num = []
            for j in range(N):
                a = np.zeros(7)
                a[[0, 2, 4, 6]] = 0.3 * rng.dirichlet(np.ones(4))
                a[0] += 0.7
                a[1] += eps_
                num.append([mp.mpf(float(x)) for x in a])
            w = Walk(m, num)
            if w.ES() >= 0:
                continue
            o = report_case("casi-ret", w, check_true=False)
            inside, allr = roots_in_disk(w)
            dmin = min(dmin, float(min(abs(abs(r) - 1) for r in allr if abs(r - 1) > 1e-12)))
            if o["n_in_disk"] != w.kappa:
                P("CUENTA DISTINTA", o)
            mins = min(mins, o["srel"])
        P(f"casi-retículo eps={eps_:g}: min sigma_rel = {mins:.3e}; min ||r|-1| (r != 1) = {dmin:.2e}")
    # E4: colas geométricas (soporte infinito)
    mins = 1
    for _ in range(15):
        N = int(rng.integers(1, 4))
        w0 = rand_finite(N, maxY=3)
        den = []
        num = []
        for j in range(N):
            q = mp.mpf(float(rng.uniform(0.3, 0.95)))
            num.append(pmul(w0.num[j], [1 - q]))
            den.append([mp.mpf(1), -q])
        w = Walk(w0.m, num, den)
        if w.ES() >= 0 or w.kappa > 7:
            continue
        o = report_case("cola-geom", w, check_true=True, Lmax=300)
        if o["n_in_disk"] != w.kappa:
            P("CUENTA DISTINTA", o)
        mins = min(mins, o["srel"])
        lastg = o
    P(f"colas geométricas: min sigma_rel = {mins:.3e}; ej. |A pi_v - E| = {lastg['resid_true']:.1e}")
    # E5: raíz doble interior construida por LP (N=1 y N=2)
    P("raíces dobles interiores por LP:")
    nlp = 0
    for (N, kap) in [(1, 2), (1, 3), (1, 4), (2, 2), (2, 3), (3, 3)]:
        for alpha in [-0.8, -0.5, -0.3, 0.2, 0.5, 0.8]:
            deg = 8
            if N == 1:
                m = [-kap]
                fixed = [mp.mpf(1)]
            else:
                m = [-1] * (N - 1) + [-(kap - (N - 1))]
                fixed = [mp.mpf(1)]
                for _ in range(N - 1):
                    p1 = 0.3 * rng.dirichlet(np.ones(3)); p1[0] += 0.7
                    fixed = pmul(fixed, [mp.mpf(float(x)) for x in p1])
            a = float(alpha)
            g1 = lambda s_: float(peval(fixed, s_))
            dg1 = lambda s_: float(peval(pder(fixed), s_))
            Aeq = [[g1(a) * a ** n for n in range(deg + 1)],
                   [dg1(a) * a ** n + (g1(a) * n * a ** (n - 1) if n > 0 else 0.0) for n in range(deg + 1)],
                   [1.0] * (deg + 1)]
            beq = [a ** kap, kap * a ** (kap - 1), 1.0]
            EYfix = float(peval(pder(fixed), 1))
            res = linprog(rng.uniform(0, 1, deg + 1), A_ub=[[float(n) for n in range(deg + 1)]],
                          b_ub=[kap - EYfix - 0.02], A_eq=Aeq, b_eq=beq, bounds=[(0, 1)] * (deg + 1))
            if not res.success or res.x[0] <= 1e-9:
                continue
            q = [mp.mpf(float(x)) for x in res.x]
            if N == 1:
                w = Walk(m, [q])
            else:
                # 'fixed' es la convolución de N-1 leyes; sólo con N=2 es la ley de un paso
                if N != 2:
                    continue
                w = Walk(m, [fixed, q])
            if w.ES() >= 0:
                continue
            A, inf = build(w, cl_tol=1e-5)
            sr = smin_rel(A)[0]
            nlp += 1
            P(f"  N={N} kappa={w.kappa} alpha={alpha}: E S_N={float(w.ES()):.3f}, clusters={inf['clusters']}, "
              f"raíces en disco={inf['n_in']}, sigma_rel(confluente)={sr:.3e}")
    P(f"  ({nlp} casos con raíz doble interior construidos)")

    # ---------- F. búsqueda por optimización
    P("\n== F. Minimización de sigma_min relativo ==")
    best_overall = (1, None)
    for rep in range(10):
        N = int(rng.integers(2, 4))
        while True:
            m = list(rng.integers(-2, 1, size=N))
            if sum(m) < 0:
                break
        K = 4
        mp.mp.dps = 25

        def make(theta):
            num = []
            for j in range(N):
                z = np.exp(theta[j * (K + 1):(j + 1) * (K + 1)] - np.max(theta[j * (K + 1):(j + 1) * (K + 1)]))
                z = z / z.sum()
                num.append([mp.mpf(float(x)) for x in z])
            return Walk(m, num)

        def obj(theta):
            try:
                w = make(theta)
                if w.ES() >= -1e-3:
                    return 1.0 + float(w.ES())
                A, inf = build(w, cl_tol=1e-3)
                if A.rows != A.cols:
                    return 1.0
                return float(np.log10(smin_rel(A)[0]))
            except Exception:
                return 1.0

        th0 = rng.normal(size=N * (K + 1))
        for j in range(N):
            th0[j * (K + 1)] += 3.0
        res = minimize(obj, th0, method="Nelder-Mead", options={"maxfev": 250, "xatol": 1e-4, "fatol": 1e-4})
        mp.mp.dps = 40
        w = make(res.x)
        A, inf = build(w, cl_tol=1e-3)
        sr = smin_rel(A)[0]
        srmp = smin_mp(A)
        if w.ES() >= 0:
            P(f"  rep {rep}: terminó con E S_N >= 0, se descarta")
            continue
        P(f"  rep {rep}: N={N}, m={m}, kappa={w.kappa}, E S_N={float(w.ES()):.4f}, "
          f"min sigma_rel={sr:.3e} (mp: {mp.nstr(srmp, 4)}), clusters={inf['clusters']}")
        if sr < best_overall[0]:
            best_overall = (sr, (m, [[float(x) for x in a] for a in w.num]))
    P("  mejor:", f"{best_overall[0]:.3e}", best_overall[1])

    # ---------- G. algún m_j > 0 (sistema reducido)
    P("\n== G. Algún m_j > 0 (sistema reducido, como Ej. 1 del paper) ==")
    nG, badG, minsG, maxr = 0, 0, 1, 0
    for trial in range(60):
        N = int(rng.integers(2, 5))
        w = rand_finite(N, allow_pos=True, maxY=4)
        if max(w.m) <= 0 or w.kappa > 7:
            continue
        A, inf = build(w)
        nG += 1
        ncols_full = sum(max(-x, 0) for x in w.m)
        if A.rows != A.cols:
            badG += 1
            P("NO CUADRADA", w.m, A.rows, A.cols)
            continue
        sr = smin_rel(A)[0]
        minsG = min(minsG, sr)
        if trial % 4 == 0:
            pis, _ = true_pi(w, Lmax=800)
            M = np.array(A.tolist(), dtype=complex)
            E = np.zeros(A.rows); E[-1] = -float(w.ES())
            maxr = max(maxr, float(np.max(np.abs(M @ pis - E))))
    P(f"casos {nG}; no cuadrada tras quitar ceros a priori: {badG}; min sigma_rel = {minsG:.3e}; "
      f"max |A pi_v - E| = {maxr:.1e}")

    return log


if __name__ == "__main__":
    main()
