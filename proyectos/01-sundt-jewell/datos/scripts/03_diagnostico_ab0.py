"""Diagnóstico de la clase (a,b,0) y ajuste de sus miembros sobre freMTPL2freq limpio.

Uso (desde proyectos/01-sundt-jewell/datos):
    ../../../.venv/Scripts/python scripts/03_diagnostico_ab0.py
Escribe resultados/ab0_<muestra>.json y figuras/diagnostico_ab0.(pdf|png).
"""
import json, pathlib
import numpy as np
from scipy import optimize, stats, special
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

SEMILLA, B = 20261130, 2000
CLEAN, RES, FIG = pathlib.Path("data/clean"), pathlib.Path("resultados"), pathlib.Path("figuras")
RES.mkdir(exist_ok=True); FIG.mkdir(exist_ok=True)
MUESTRAS = ["principal", "principal_sin_sospechosos", "exposicion_exacta_1", "todas_las_polizas"]


def leer(nombre):
    t = np.loadtxt(CLEAN / f"conteos_{nombre}.csv", delimiter=",", skiprows=1, dtype=int)
    return t[:, 1]  # N_k para k = 0..max


def diagnostico(N, kmax=3):
    """WLS de r_k = k N_k / N_{k-1} sobre k, k = 1..kmax con N_k, N_{k-1} > 0. Pendiente = a, ordenada = b."""
    ks = [k for k in range(1, min(kmax, len(N) - 1) + 1) if N[k] > 0 and N[k - 1] > 0]
    k = np.array(ks, float)
    r = k * N[ks] / N[[x - 1 for x in ks]]
    var = r**2 * (1 / N[ks] + 1 / N[[x - 1 for x in ks]])
    w = 1 / var
    X = np.column_stack([np.ones_like(k), k])
    beta = np.linalg.solve(X.T @ (w[:, None] * X), X.T @ (w * r))
    return {"k": ks, "r": r.tolist(), "se_r": np.sqrt(var).tolist(), "a": beta[1], "b": beta[0]}


def loglik_tabla(logp, N):
    return float(np.sum(N * logp))


def ajustar_nb(N):
    """MV de la binomial negativa (r, beta); scipy: nbinom(r, p) con p = 1/(1+beta)."""
    k = np.arange(len(N)); media = (k * N).sum() / N.sum()
    def nll(th):
        r, beta = np.exp(th)
        return -loglik_tabla(stats.nbinom.logpmf(k, r, 1 / (1 + beta)), N)
    best = min((optimize.minimize(nll, x0, method="Nelder-Mead", options={"xatol": 1e-10, "fatol": 1e-10, "maxiter": 20000})
                for x0 in [np.log([1.0, media]), np.log([0.5, 2 * media]), np.log([5.0, media / 5])]), key=lambda o: o.fun)
    r, beta = np.exp(best.x); a = beta / (1 + beta)
    return {"r": r, "beta": beta, "a": a, "b": (r - 1) * a, "loglik": -best.fun, "npar": 2}


def ajustar(N):
    k = np.arange(len(N)); n = N.sum(); media = (k * N).sum() / n
    out = {}
    # Poisson
    lam = media
    out["poisson"] = {"lambda": lam, "a": 0.0, "b": lam,
                      "loglik": loglik_tabla(stats.poisson.logpmf(k, lam), N), "npar": 1}
    out["binomial_negativa"] = ajustar_nb(N)
    # Binomial (m, q), m entero >= max k observado
    mejores = []
    for m in range(int(k[N > 0].max()), 400):
        q = media / m
        mejores.append((loglik_tabla(stats.binom.logpmf(k, m, q), N), m, q))
    ll, m, q = max(mejores)
    out["binomial"] = {"m": m, "q": q, "a": -q / (1 - q), "b": (m + 1) * q / (1 - q), "loglik": ll, "npar": 2,
                       "nota": "m en la cota de búsqueda" if m == 399 else ""}
    for d in out.values():
        d["aic"] = 2 * d["npar"] - 2 * d["loglik"]
    lr = 2 * (out["binomial_negativa"]["loglik"] - out["poisson"]["loglik"])
    out["lr_poisson_vs_nb"] = {"estadistico": lr, "p_valor_chibar": 0.5 * stats.chi2.sf(max(lr, 0), 1)}
    return out


def pearson(N, pmf_fn, npar, corte=3):
    n = N.sum(); k = np.arange(len(N))
    obs = np.append(N[:corte], N[corte:].sum())
    p = pmf_fn(np.arange(corte)); esp = n * np.append(p, 1 - p.sum())
    x2 = float(((obs - esp) ** 2 / esp).sum()); gl = len(obs) - 1 - npar
    return {"obs": obs.tolist(), "esp": esp.round(2).tolist(), "chi2": x2, "gl": gl, "p": float(stats.chi2.sf(x2, gl))}


def bootstrap(N, rng):
    n = N.sum(); p = N / n
    a_d, b_d, a_nb, b_nb = [], [], [], []
    for _ in range(B):
        Nb = rng.multinomial(n, p)
        d = diagnostico(Nb); a_d.append(d["a"]); b_d.append(d["b"])
        f = ajustar_nb(Nb); a_nb.append(f["a"]); b_nb.append(f["b"])
    q = lambda x: np.percentile(x, [2.5, 97.5]).tolist()
    return {"diag_a": q(a_d), "diag_b": q(b_d), "nb_a": q(a_nb), "nb_b": q(b_nb)}


rng = np.random.default_rng(SEMILLA)
resumen = {}
for nombre in MUESTRAS:
    N = leer(nombre)
    d = diagnostico(N); f = ajustar(N)
    nb = f["binomial_negativa"]; po = f["poisson"]
    gof = {"poisson": pearson(N, lambda kk: stats.poisson.pmf(kk, po["lambda"]), 1),
           "binomial_negativa": pearson(N, lambda kk: stats.nbinom.pmf(kk, nb["r"], 1 / (1 + nb["beta"])), 2)}
    bs = bootstrap(N, rng)
    resumen[nombre] = {"N": N.tolist(), "n": int(N.sum()), "diagnostico": d, "ajustes": f, "gof": gof, "bootstrap_IC95": bs}
    (RES / f"ab0_{nombre}.json").write_text(json.dumps(resumen[nombre], indent=2, default=float), encoding="utf-8")
    print(f"\n== {nombre} (n={N.sum()}) N={N.tolist()}")
    print(f"  diagnóstico: a={d['a']:.4f} IC{bs['diag_a']}  b={d['b']:.4f} IC{bs['diag_b']}  r_k={np.round(d['r'],4).tolist()}")
    for kk, v in f.items():
        if kk.startswith("lr"):
            print(f"  LR Poisson vs NB = {v['estadistico']:.2f}, p = {v['p_valor_chibar']:.2e}")
        else:
            print(f"  {kk:18s} a={v['a']:+.4f} b={v['b']:.4f} loglik={v['loglik']:.2f} AIC={v['aic']:.2f} "
                  + {"poisson": f"λ={v.get('lambda',0):.4f}", "binomial_negativa": f"r={v.get('r',0):.4f} β={v.get('beta',0):.4f}",
                     "binomial": f"m={v.get('m')} q={v.get('q',0):.5f} {v.get('nota','')}"}[kk])
    print(f"  NB bootstrap IC95: a {np.round(bs['nb_a'],4).tolist()} b {np.round(bs['nb_b'],4).tolist()}")
    for kk, g in gof.items():
        print(f"  GOF {kk}: obs {g['obs']} esp {g['esp']} chi2={g['chi2']:.2f} gl={g['gl']} p={g['p']:.3g}")

# Figura: muestra principal
R = resumen["principal"]; d = R["diagnostico"]; f = R["ajustes"]
fig, ax = plt.subplots(figsize=(6.2, 4.2))
k = np.array(d["k"]); r = np.array(d["r"]); se = np.array(d["se_r"])
ax.errorbar(k, r, yerr=1.96 * se, fmt="o", color="#1f3b73", capsize=4, label=r"$k\,\hat p_k/\hat p_{k-1}$ (IC 95 %)")
xx = np.linspace(0.5, 3.5, 50)
ax.plot(xx, d["a"] * xx + d["b"], color="#1f3b73", lw=1, ls=":", label=f"WLS: a={d['a']:.3f}, b={d['b']:.3f}")
ax.plot(xx, f["poisson"]["a"] * xx + f["poisson"]["b"], color="#b5651d", lw=1.5, label=f"Poisson MV (a=0, b={f['poisson']['b']:.3f})")
nb = f["binomial_negativa"]
ax.plot(xx, nb["a"] * xx + nb["b"], color="#2e7d32", lw=1.5, ls="--", label=f"Binomial negativa MV (a={nb['a']:.3f}, b={nb['b']:.3f})")
ax.set_xlabel("k"); ax.set_ylabel(r"$k\,p_k/p_{k-1}$"); ax.set_xticks([1, 2, 3])
ax.set_title("freMTPL2freq, pólizas de un año (n = %s)" % f"{R['n']:,}".replace(",", "."), fontsize=10)
ax.legend(fontsize=8, frameon=False); ax.grid(alpha=0.3)
fig.tight_layout(); fig.savefig(FIG / "diagnostico_ab0.pdf"); fig.savefig(FIG / "diagnostico_ab0.png", dpi=160)
print("\nfigura:", FIG / "diagnostico_ab0.pdf")
