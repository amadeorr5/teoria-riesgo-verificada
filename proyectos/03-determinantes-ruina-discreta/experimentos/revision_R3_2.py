"""Segunda revisión de R3: chequeo independiente de §6 (caso algún m_j > 0, fusión de pasos).

Reutiliza sólo mi propio código (revision_R3.py), no exp07 del autor.
Chequeos:
 H1. Identidad de cambio de base: R_{l-1} = G_{X_{l-1}} R_l - T_{l-1}(G_S - 1), en puntos s al azar
     y vectores c al azar (como identidad algebraica, sin usar Ĝ).
 H2. Identidad de fusión: R^fus_Z(c; s) = R_{j-1}(Phi~ c; s) en s al azar, con T escrito en forma cdf
     (independiente de la forma con F_X usada en la matriz).
 H3. Matrices: A_orig(base j-1) * Phi~ == A_fus(base Z) en las raíces; filas de base l-1 = G_{X_{l-1}}(alpha) * filas de base l.
 H4. Fusión iterada hasta m <= 0: la matriz literal final es no singular y su solución, mapeada por los Phi~, da
     la solución del sistema reducido original; ambas coinciden con las probabilidades verdaderas.
 H5. Ejemplo 1 del paper (m = (1,-3,0), leyes de soporte infinito): alpha ~ -0.364796,
     pi^(3)_1 ~ 0.0439987, pi^(3)_2 ~ 0.0546139.
 H6. Casos adversariales: varios m > 0, positivos consecutivos, bloques vacíos, E S_N ~ 0-.
"""
import os
import sys
import numpy as np
import mpmath as mp

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import revision_R3 as R  # noqa: E402

mp.mp.dps = 40
rng = np.random.default_rng(20261203)
R.rng = rng


# ------------------------------------------------------------ objetos en forma cdf
def unk_cdf(w):
    """incógnitas en forma cdf: (k, y) <-> c_{k+1}(y), L_{k+1} <= y < -m_k (k 0-indexado, orden 0..N-1)."""
    Ls = w.L()
    return [(k, y) for k in range(w.N) for y in range(Ls[(k + 1) % w.N], -w.m[k])]


def T_cdf(w, k, cvec, s):
    """T_k = [G_{X_k} C_{k+1}]_{<0}, con C_{k+1}(y)=c_{k+1}(y) (0 si y < L_{k+1}). Forma cdf directa."""
    m = w.m[k]
    if m >= 0:
        return mp.mpf(0)
    p = w.pmf(k, -m + 1)
    tot = mp.mpf(0)
    for x in range(m, 0):
        acc = mp.mpf(0)
        for y in range(0, x - m + 1):
            acc += p[x - y - m] * cvec.get((k, y), mp.mpf(0))
        tot += s ** x * acc
    return tot


def pref(w, l, k, s):
    """G_{X_l + X_{l+1} + ... + X_{k-1}} (cíclico; vacío si k == l)."""
    v = mp.mpf(1)
    t = l
    while t != k:
        v *= w.GX(t, s)
        t = (t + 1) % w.N
    return v


def R_base(w, l, cvec, s):
    return mp.fsum(pref(w, l, k, s) * T_cdf(w, k, cvec, s) for k in range(w.N))


def GS(w, s):
    v = mp.mpf(1)
    for k in range(w.N):
        v *= w.GX(k, s)
    return v


def merge(w, j):
    """fusiona X_{j-1} y X_j (j 0-indexado, m_j > 0). Devuelve (walk fusionada, posición de Z, mapa de índices)."""
    N = w.N
    jm = (j - 1) % N
    numZ = R.pmul(w.num[jm], w.num[j])
    denZ = R.pmul(w.den[jm], w.den[j])
    m, num, den, old = [], [], [], []
    for t in range(N):
        if t == j:
            continue
        if t == jm:
            m.append(w.m[jm] + w.m[j]); num.append(numZ); den.append(denZ); old.append(("Z", jm, j))
        else:
            m.append(w.m[t]); num.append(w.num[t]); den.append(w.den[t]); old.append(t)
    wf = R.Walk(m, num, den)
    z = [i for i, o in enumerate(old) if isinstance(o, tuple)][0]
    return wf, z, old


def Phi_tilde(w, j, wf, z, old, cf):
    """c (de la fusionada) -> c (original). Bloque de Z (c_{j+1}) -> bloque j-1 (c_j) por Phi; resto, identidad."""
    N = w.N
    jm = (j - 1) % N
    out = {}
    for (kk, y), v in cf.items():
        if kk == z:
            continue
        out[(old[kk], y)] = v
    Ls = w.L()
    p = w.pmf(j, 200)
    for x in range(Ls[j], -w.m[jm]):
        acc = mp.mpf(0)
        for t in range(0, x - w.m[j] + 1):
            acc += p[t] * cf.get((z, x - w.m[j] - t), mp.mpf(0))
        out[(jm, x)] = acc
    return out


def rand_c(w):
    return {u: mp.mpf(float(rng.normal())) + 1j * mp.mpf(float(rng.normal())) for u in unk_cdf(w)}


def rand_s():
    r = float(rng.uniform(0.3, 1.0)); th = float(rng.uniform(0, 2 * np.pi))
    return mp.mpc(r * np.cos(th), r * np.sin(th))


def mat_cdf(w, l, roots):
    """matriz en forma cdf, base l; filas: raíces != 1 (simples) y s=1."""
    U = unk_cdf(w)
    rows = []
    for a in roots + [mp.mpf(1)]:
        row = []
        for u in U:
            e = {u: mp.mpf(1)}
            row.append(R_base(w, l, e, a))
        rows.append(row)
    return U, rows


def check_walk(w, label, P, do_true=True):
    N = w.N
    pos = [j for j in range(N) if w.m[j] > 0]
    worst = {"H1": 0, "H2": 0, "H3": 0, "H3b": 0}
    # H1
    for l in range(N):
        for _ in range(3):
            s = rand_s(); c = rand_c(w)
            lhs = R_base(w, (l - 1) % N, c, s)
            rhs = w.GX((l - 1) % N, s) * R_base(w, l, c, s) - T_cdf(w, (l - 1) % N, c, s) * (GS(w, s) - 1)
            worst["H1"] = max(worst["H1"], float(abs(lhs - rhs) / (1 + abs(lhs))))
    # raíces (simples, excepto 1)
    inside, _ = R.roots_in_disk(w)
    roots = [a for a in inside if abs(a - 1) > 1e-10]
    assert len(inside) == w.kappa, (label, len(inside), w.kappa)
    # H2 / H3 para cada m_j > 0
    for j in pos:
        wf, z, old = merge(w, j)
        jm = (j - 1) % N
        for _ in range(3):
            s = rand_s(); cf = rand_c(wf)
            co = Phi_tilde(w, j, wf, z, old, cf)
            a = R_base(wf, z, cf, s); b = R_base(w, jm, co, s)
            worst["H2"] = max(worst["H2"], float(abs(a - b) / (1 + abs(a))))
        Uf, Af = mat_cdf(wf, z, roots)
        Uo, Ao = mat_cdf(w, jm, roots)
        # columnas de Ao * Phi~ : imagen de cada vector unitario de la fusionada
        idx = {u: i for i, u in enumerate(Uo)}
        for ci, u in enumerate(Uf):
            co = Phi_tilde(w, j, wf, z, old, {u: mp.mpf(1)})
            for r in range(len(Af)):
                v = mp.fsum(Ao[r][idx[k]] * val for k, val in co.items() if k in idx)
                worst["H3"] = max(worst["H3"], float(abs(v - Af[r][ci]) / (1 + abs(Af[r][ci]))))
        # cuadrada
        assert len(Uf) == len(Uo) == w.kappa, (label, len(Uf), len(Uo), w.kappa)
    # H3b: filas base l-1 = G_{X_{l-1}}(alpha) * filas base l en raíces
    for l in range(N):
        U, A1 = mat_cdf(w, l, roots)
        _, A0 = mat_cdf(w, (l - 1) % N, roots)
        for r, a in enumerate(roots + [mp.mpf(1)]):
            g = w.GX((l - 1) % N, a)
            for c in range(len(U)):
                worst["H3b"] = max(worst["H3b"], float(abs(A0[r][c] - g * A1[r][c]) / (1 + abs(A0[r][c]))))
    # H4: fusión iterada
    ww, chain = w, []
    while max(ww.m) > 0:
        jj = [t for t in range(ww.N) if ww.m[t] > 0][0]
        wf, z, old = merge(ww, jj)
        chain.append((ww, jj, wf, z, old))
        ww = wf
    # matriz literal (paper, base N, forma pmf) de la final y de la original reducida
    Afin, inff = R.build(ww)
    Aori, info = R.build(w)
    sfin = R.smin_rel(Afin, cols=True)[0]
    sori = R.smin_rel(Aori, cols=True)[0]
    E = np.zeros(w.kappa); E[-1] = -float(w.ES())
    Mo = np.array(Aori.tolist(), dtype=complex)
    sol_o = np.linalg.solve(Mo, E)
    # solución en forma cdf de la final -> subir por la cadena
    Uf_last = unk_cdf(ww)
    _, Arows = mat_cdf(ww, ww.N - 1, [a for a in R.roots_in_disk(ww)[0] if abs(a - 1) > 1e-10])
    Mf = np.array([[complex(x) for x in row] for row in Arows])
    cfin = np.linalg.solve(Mf, E)
    cvec = {u: mp.mpc(complex(v)) for u, v in zip(Uf_last, cfin)}
    for (wo, jj, wf, z, old) in reversed(chain):
        cvec = Phi_tilde(wo, jj, wf, z, old, cvec)
    # pasar sol_o (pmf, orden del paper) a cdf
    unk = info["unk"]
    pm = {u: complex(v) for u, v in zip(unk, sol_o)}
    cdf_o = {}
    for (k, y) in unk_cdf(w):
        cdf_o[(k, y)] = sum(pm.get((k, i), 0) for i in range(0, y + 1))
    err_chain = max(abs(complex(cvec[u]) - cdf_o[u]) for u in cdf_o)
    out = dict(label=label, m=list(map(int, w.m)), kappa=int(w.kappa), ES=float(w.ES()),
               H1=worst["H1"], H2=worst["H2"], H3=worst["H3"], H3b=worst["H3b"],
               fusiones=len(chain), m_final=list(map(int, ww.m)), srel_red=sori, srel_final=sfin,
               err_cadena=float(err_chain))
    if do_true:
        pis, _ = R.true_pi(w, Lmax=800)
        out["err_true"] = float(np.max(np.abs(sol_o.real - pis)))
    return out


def main():
    log = []

    def P(*a):
        s = " ".join(str(x) for x in a)
        print(s); log.append(s); sys.stdout.flush()

    # ---------- H5. Ejemplo 1 del paper
    P("== H5. Ejemplo 1 del paper ==")
    # X1 = 1 + Geom: P(X1=k)=0.55*0.45^(k-1), k>=1  -> Y1 pgf 0.55/(1-0.45 s)
    # X2 = -3 + Poisson(1/2)                         -> Y2 pgf e^{(s-1)/2} (truncada en grado 70)
    # X3 = Y3, P(Y3=k)=e^-k - e^-(k+1)               -> pgf (1-1/e)/(1 - s/e)
    e = mp.e
    pois = [mp.exp(-mp.mpf(1) / 2) * (mp.mpf(1) / 2) ** k / mp.factorial(k) for k in range(71)]
    w1 = R.Walk([1, -3, 0], [[mp.mpf("0.55")], pois, [1 - 1 / e]],
                [[mp.mpf(1), -mp.mpf("0.45")], [mp.mpf(1)], [mp.mpf(1), -1 / e]])
    P("E S_3 =", mp.nstr(w1.ES(), 8), "(paper: 1/(e-1) - 15/22 =", mp.nstr(1 / (e - 1) - mp.mpf(15) / 22, 8), ")")
    ins, _ = R.roots_in_disk(w1)
    P("raíces en el disco:", [mp.nstr(a, 8) for a in ins], "(paper: alpha ~ -0.364796)")
    A, info = R.build(w1)
    P("incógnitas (bloque j 0-idx, i):", info["unk"], "-> pi^(3)_1, pi^(3)_2 (pi^(3)_0 = 0 a priori)")
    sol = mp.lu_solve(A, mp.matrix([0, -w1.ES()]))
    P("solución:", [mp.nstr(x.real, 8) for x in sol], "(paper: 0.0439987, 0.0546139)")
    alpha = [a for a in ins if abs(a - 1) > 1e-10][0]
    ES = w1.ES()
    P("fórmulas (4.2)-(4.3) del paper:", mp.nstr(ES / w1.pmf(1, 1)[0] * alpha / (1 - alpha), 8),
      mp.nstr(-ES / w1.pmf(1, 1)[0] ** 2 * (w1.pmf(1, 1)[0] + alpha * w1.F(1, -2)) / (1 - alpha), 8))
    P("sigma_rel (equil.):", f"{R.smin_rel(A, cols=True)[0]:.3e}")
    o = check_walk(w1, "Ej.1", P, do_true=True)
    P("chequeos §6 en Ej.1:", o)

    # ---------- H6. al azar y adversariales
    P("\n== H1-H4, H6. Casos al azar y adversariales con algún m_j > 0 ==")
    fams = []
    nr = 0
    while nr < 60:
        w = R.rand_finite(int(rng.integers(2, 5)), allow_pos=True, maxY=4)
        if max(w.m) > 0 and 2 <= w.kappa <= 7:
            fams.append(("rand", w)); nr += 1
    # adversariales a mano
    def mk(m, maxY=3, bias=0.6):
        while True:
            num = []
            for _ in m:
                K = int(rng.integers(1, maxY + 1))
                p = (1 - bias) * rng.dirichlet(np.ones(K + 1)); p[0] += bias
                num.append([mp.mpf(float(x)) for x in p])
            w = R.Walk(m, num)
            if w.ES() < 0:
                return w
    for m in [[2, 2, -5], [1, 1, 1, -4], [3, -1, -3], [1, -2], [2, -3], [1, -1, 1, -2], [2, -4, 1, -1],
              [-1, 2, -3, 2, -1], [1, 0, -2], [0, 1, -2], [3, -2, -2],
              [2, 2, -8], [1, 1, 1, -6], [3, -2, -4], [1, -4], [2, -6], [1, -2, 1, -3], [-2, 2, -3, 2, -2],
              [1, 0, -4], [0, 1, -3], [2, -3, 2, -3], [1, -3, 1, -3, 1, -2]]:
        fams.append(("adv", mk(m)))
    # E S_N cerca de 0-
    for m in [[1, -2], [2, -1, -2], [1, 1, -3], [1, -4], [2, -2, -3], [1, 1, -5]]:
        for target in ["-1e-3", "-1e-6"]:
            w0 = mk(m, maxY=4, bias=0.3)
            w = R.tune_drift(w0, mp.mpf(target))
            if w is not None:
                fams.append(("drift" + target, w))
    tot = {"n": 0, "H1": 0, "H2": 0, "H3": 0, "H3b": 0, "err_cadena": 0, "err_true": 0, "smin": 1, "nfus": 0}
    for lab, w in fams:
        if max(w.m) <= 0 or w.kappa > 7:
            continue
        o = check_walk(w, lab, P, do_true=(lab != "rand" or tot["n"] % 3 == 0) and not lab.startswith("drift"))
        tot["n"] += 1
        for k in ["H1", "H2", "H3", "H3b", "err_cadena"]:
            tot[k] = max(tot[k], o[k])
        if "err_true" in o:
            tot["err_true"] = max(tot["err_true"], o["err_true"])
        tot["smin"] = min(tot["smin"], o["srel_red"])
        tot["nfus"] = max(tot["nfus"], o["fusiones"])
        if lab != "rand":
            P(f"  {lab:12s} m={o['m']} kappa={o['kappa']} ES={o['ES']:.2e} fus={o['fusiones']} -> m_fin={o['m_final']} "
              f"H1={o['H1']:.0e} H2={o['H2']:.0e} H3={o['H3']:.0e} H3b={o['H3b']:.0e} "
              f"srel_red={o['srel_red']:.2e} srel_fin={o['srel_final']:.2e} err_cad={o['err_cadena']:.0e}"
              + (f" err_true={o['err_true']:.0e}" if "err_true" in o else ""))
    P(f"TOTAL {tot['n']} casos | máx rel. H1 {tot['H1']:.1e} | H2 {tot['H2']:.1e} | H3 {tot['H3']:.1e} | "
      f"H3b {tot['H3b']:.1e} | err cadena {tot['err_cadena']:.1e} | err vs verdadero {tot['err_true']:.1e} | "
      f"min sigma_rel equil. (reducida) {tot['smin']:.2e} | máx # fusiones {tot['nfus']}")
    return log


if __name__ == "__main__":
    main()
