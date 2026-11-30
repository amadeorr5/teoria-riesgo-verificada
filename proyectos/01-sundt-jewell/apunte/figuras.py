"""Genera las figuras, tablas y valores numéricos del apunte de estudio sobre Sundt-Jewell.

Uso (desde la carpeta apunte/):
    python figuras.py

Salidas:
    figuras/*.pdf           figuras del apunte
    tablas/*.tex            tablas LaTeX generadas
    tablas/valores.tex      macros \\newcommand con cada número citado en el texto

Los resultados con datos reales NO se recalculan: se leen de
../datos/resultados/ab0_principal.json y ab0_todas_las_polizas.json.
"""

import json
import math
from pathlib import Path

import numpy as np
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from scipy import stats
from scipy.special import gammaln

AQUI = Path(__file__).resolve().parent
FIG = AQUI / "figuras"
TAB = AQUI / "tablas"
RES = AQUI.parent / "datos" / "resultados"
FIG.mkdir(exist_ok=True)
TAB.mkdir(exist_ok=True)

# Paleta (Okabe-Ito), una por familia, usada en todas las figuras
C_POI = "#0072B2"   # Poisson
C_NB = "#D55E00"    # binomial negativa
C_BIN = "#009E73"   # binomial
C_DEG = "#CC79A7"   # degenerada
C_IMP = "#9E9E9E"   # imposible
C_TXT = "#333333"

plt.rcParams.update({
    "font.size": 10,
    "axes.spines.top": False,
    "axes.spines.right": False,
    "axes.grid": True,
    "grid.alpha": 0.25,
    "legend.frameon": False,
    "savefig.bbox": "tight",
})

VALORES = {}


def val(nombre, valor, fmt="{:.4f}"):
    """Registra un número para el texto (macro LaTeX \\nombre)."""
    if not isinstance(valor, str) and abs(valor) < 1e-12:
        valor = 0.0  # evita "-0.0000"
    VALORES[nombre] = fmt.format(valor) if not isinstance(valor, str) else valor


def miles(x, dec=0):
    """Formato con punto decimal y espacio fino como separador de miles."""
    return f"{x:,.{dec}f}".replace(",", r"\,")


def guardar(fig, nombre):
    fig.savefig(FIG / f"{nombre}.pdf")
    plt.close(fig)
    print("figura:", nombre)


# ---------------------------------------------------------------------------
# Utilidades (a, b, 0)
# ---------------------------------------------------------------------------

def recursion(a, b, p0, n_max):
    p = [p0]
    for n in range(1, n_max + 1):
        p.append((a + b / n) * p[-1])
    return np.array(p)


def ab_poisson(lam):
    return 0.0, lam


def ab_binomial(m, q):
    return -q / (1 - q), (m + 1) * q / (1 - q)


def ab_negbin(r, beta):
    a = beta / (1 + beta)
    return a, (r - 1) * a


def pmf_negbin(n, r, beta):
    # parametrización (r, beta): media r*beta, varianza r*beta*(1+beta)
    return stats.nbinom.pmf(n, r, 1 / (1 + beta))


# ---------------------------------------------------------------------------
# Tabla 1: recursión vs fórmula cerrada para tres ejemplos
# ---------------------------------------------------------------------------

def tabla_recursion():
    N = 6
    n = np.arange(N + 1)
    lam = 2.0
    m, q = 5, 0.3
    r, beta = 2.0, 1.0
    casos = [
        ("Poisson", ab_poisson(lam), np.exp(-lam), stats.poisson.pmf(n, lam)),
        ("Binomial", ab_binomial(m, q), (1 - q) ** m, stats.binom.pmf(n, m, q)),
        ("BinNeg", ab_negbin(r, beta), (1 + beta) ** (-r), pmf_negbin(n, r, beta)),
    ]
    filas = []
    max_err = 0.0
    for nombre, (a, b), p0, cerrada in casos:
        rec = recursion(a, b, p0, N)
        max_err = max(max_err, float(np.max(np.abs(rec - cerrada))))
        filas.append((nombre, a, b, rec, cerrada))
        val(f"a{nombre}", a, "{:.4f}")
        val(f"b{nombre}", b, "{:.4f}")
    val("errMaxRecursion", max_err, "{:.1e}")

    # factores para el texto (binomial)
    a, b = ab_binomial(m, q)
    for k in range(1, 7):
        val(f"factorBin{'abcdef'[k-1]}", a + b / k, "{:.4f}")

    lineas = [r"\begin{tabular}{@{}r ccc ccc ccc@{}}", r"\toprule",
              r" & \multicolumn{3}{c}{Poisson$(\lambda=2)$} & \multicolumn{3}{c}{Binomial$(m=5,\,q=0.3)$}"
              r" & \multicolumn{3}{c}{BN$(r=2,\,\beta=1)$}\\",
              r"\cmidrule(lr){2-4}\cmidrule(lr){5-7}\cmidrule(lr){8-10}",
              r"$n$ & $a+b/n$ & recursión & fórmula & $a+b/n$ & recursión & fórmula & $a+b/n$ & recursión & fórmula\\",
              r"\midrule"]
    for k in range(N + 1):
        celdas = [str(k)]
        for _, a, b, rec, cer in filas:
            def f4(x):
                return f"{0.0 if abs(x) < 1e-12 else x:.4f}"
            fac = "---" if k == 0 else f4(a + b / k)
            celdas += [fac, f4(rec[k]), f4(cer[k])]
        lineas.append(" & ".join(celdas) + r"\\")
    lineas += [r"\bottomrule", r"\end{tabular}"]
    (TAB / "tabla_recursion.tex").write_text("\n".join(lineas) + "\n", encoding="utf-8")
    print("tabla: recursion; error max", max_err)


# ---------------------------------------------------------------------------
# Figura 1: el plano (a, b)
# ---------------------------------------------------------------------------

def figura_plano():
    fig, ax = plt.subplots(figsize=(7.2, 5.4))
    a_min, a_max, b_min, b_max = -1.6, 1.5, -1.6, 4.2
    A = np.linspace(a_min, a_max, 400)

    # a + b < 0: imposible
    ax.fill_between(A, b_min, -A, color=C_IMP, alpha=0.30, lw=0)
    # a >= 1: imposible
    ax.fill_between([1, a_max], [-1, -a_max], b_max, color=C_IMP, alpha=0.30, lw=0, hatch="///",
                    edgecolor="white")
    # a < 0 fuera de las semirrectas: imposible (sombreado tenue)
    Aneg = np.linspace(a_min, 0, 200)
    ax.fill_between(Aneg, -Aneg, b_max, color=C_IMP, alpha=0.12, lw=0)
    # franja binomial negativa: 0 < a < 1, b > -a
    Apos = np.linspace(0, 1, 200)
    ax.fill_between(Apos, -Apos, b_max, color=C_NB, alpha=0.22, lw=0)

    # degenerada: a + b = 0
    ax.plot(A, -A, color=C_DEG, lw=2.2, label=r"degenerada en 0 ($a+b=0$)")
    # Poisson: a = 0, b > 0
    ax.plot([0, 0], [0, b_max], color=C_POI, lw=3, label=r"Poisson ($a=0,\ b>0$)", solid_capstyle="butt")
    # binomiales: b = -a (m + 1), a < 0
    for m in range(1, 9):
        a_ray = np.linspace(max(a_min, -b_max / (m + 1)), 0, 50)
        ax.plot(a_ray, -a_ray * (m + 1), color=C_BIN, lw=1.4,
                label=r"binomial ($b=-a(m+1)$, $m\geq1$)" if m == 1 else None)
        if 2 <= m <= 5:
            ax.text(-b_max / (m + 1), b_max + 0.05, f"${m}$", color=C_BIN, fontsize=8,
                    ha="center", va="bottom", clip_on=False)
    ax.text(-b_max / 3 - 0.12, b_max + 0.05, "$m=$", color=C_BIN, fontsize=8, ha="right", va="bottom",
            clip_on=False)
    ax.text(-0.45, b_max + 0.05, "$\\ldots$", color=C_BIN, fontsize=8, ha="center", va="bottom",
            clip_on=False)
    ax.text(a_min + 0.03, -2 * a_min + 0.12, "$m=1$", color=C_BIN, fontsize=8, ha="left", va="bottom")
    ax.plot([], [], color=C_NB, alpha=0.5, lw=8, label=r"binomial negativa ($0<a<1,\ a+b>0$)")
    ax.plot([], [], color=C_IMP, alpha=0.5, lw=8, label="no existe ninguna distribución")

    # ejemplos de la sección 2
    ejemplos = [(ab_poisson(2.0), "Poisson(2)", C_POI, (0.08, 0.0)),
                (ab_binomial(5, 0.3), "Bin(5; 0.3)", C_BIN, (-0.62, 0.12)),
                (ab_negbin(2.0, 1.0), "BN(2; 1)", C_NB, (0.06, 0.1))]
    for (a, b), txt, col, (dx, dy) in ejemplos:
        ax.plot(a, b, "o", color=col, mec="black", ms=7, zorder=5)
        ax.text(a + dx, b + dy, txt, fontsize=9, color=C_TXT, zorder=6,
                bbox=dict(fc="white", ec="none", alpha=0.75, pad=0.5))

    ax.text(0.55, -1.15, r"$a+b<0$: imposible ($p_1<0$)", fontsize=9, ha="center", color=C_TXT)
    ax.text(1.25, 2.6, "$a\\geq1$:\nimposible\n(no suma 1)", fontsize=9, ha="center", color=C_TXT,
            bbox=dict(fc="white", ec="none", alpha=0.8))
    ax.text(-1.22, 1.75, "$a<0$ fuera de las\nsemirrectas: imposible", fontsize=8, ha="center",
            color=C_TXT, bbox=dict(fc="white", ec="none", alpha=0.8))
    ax.axhline(0, color="black", lw=0.6)
    ax.axvline(0, color="black", lw=0.6, ls=":")
    ax.axvline(1, color="black", lw=0.8, ls="--")
    ax.set_xlim(a_min, a_max)
    ax.set_ylim(b_min, b_max)
    ax.set_xlabel("$a$")
    ax.set_ylabel("$b$")
    ax.legend(loc="upper center", bbox_to_anchor=(0.5, -0.12), ncol=2, fontsize=8.5)
    guardar(fig, "plano_ab")


# ---------------------------------------------------------------------------
# Figura 2: tres familias con la misma media
# ---------------------------------------------------------------------------

def figura_tres_familias():
    n = np.arange(0, 11)
    fams = [
        ("Binomial$(m=4,\\ q=0.5)$", stats.binom.pmf(n, 4, 0.5), C_BIN, ab_binomial(4, 0.5), 4 * 0.5 * 0.5),
        ("Poisson$(\\lambda=2)$", stats.poisson.pmf(n, 2), C_POI, ab_poisson(2), 2.0),
        ("BN$(r=2,\\ \\beta=1)$", pmf_negbin(n, 2, 1), C_NB, ab_negbin(2, 1), 2 * 1 * 2),
    ]
    fig, axes = plt.subplots(1, 3, figsize=(9, 2.9), sharey=True)
    for ax, (nom, p, col, (a, b), var) in zip(axes, fams):
        ax.bar(n, p, color=col, width=0.75)
        media = float(np.sum(n * p)) if nom.startswith("Bin") else None
        ax.set_title(f"{nom}\n$a={a:.2f}$,  $b={b:.2f}$,  Var$={var:g}$", fontsize=9)
        ax.set_xlabel("$n$ (cantidad de siniestros)")
        ax.set_xticks(range(0, 11, 2))
        ax.axvline(2, color="black", lw=0.8, ls=":")
    axes[0].set_ylabel("$p_n$")
    fig.tight_layout()
    guardar(fig, "tres_familias")
    for nom, (a, b), var, mean in [("TresBin", ab_binomial(4, 0.5), 1.0, 2.0),
                                   ("TresPoi", ab_poisson(2), 2.0, 2.0),
                                   ("TresNB", ab_negbin(2, 1), 4.0, 2.0)]:
        # comprobación de Var/E = 1/(1-a)
        assert abs(var / mean - 1 / (1 - a)) < 1e-12


# ---------------------------------------------------------------------------
# Figura 3: caso a < 0, los factores c_k deben pegar exactamente en 0
# ---------------------------------------------------------------------------

def figura_a_negativo():
    a = -1.0
    K = 8
    k = np.arange(K)
    casos = [(3.0, C_BIN, "$b=3$ (sobre la semirrecta $m=2$)"),
             (3.4, "#B00020", "$b=3.4$ (fuera de las semirrectas)")]
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(9, 3.4))
    for b, col, lab in casos:
        c = a + b / (k + 1)
        ax1.plot(k, c, "o-", color=col, label=lab, ms=5)
        prod = np.concatenate([[1.0], np.cumprod(c)])
        n = np.arange(len(prod))
        desp = -0.12 if b == 3.0 else 0.12
        ax2.bar(n + desp, prod, width=0.24, color=col, label=lab)
        if b == 3.4:
            val("cNegTres", c[3], "{:.4f}")
            val("pNegCuatro", prod[4], "{:.4f}")
        else:
            val("pBinTres", prod[3], "{:.4f}")
    ax1.axhline(0, color="black", lw=0.8)
    ax1.axhline(a, color="black", lw=0.8, ls="--")
    ax1.text(K - 1, a + 0.08, "límite $a=-1$", ha="right", fontsize=8)
    ax1.set_xlabel("$k$")
    ax1.set_ylabel("$c_k = a + b/(k+1)$")
    ax1.legend(fontsize=8, loc="upper right")
    ax2.set_yscale("symlog", linthresh=1e-2)
    ax2.axhline(0, color="black", lw=0.8)
    ax2.set_xlabel("$n$")
    ax2.set_ylabel(r"$p_n/p_0=\prod_{k<n}c_k$ (escala symlog)")
    fig.tight_layout()
    guardar(fig, "a_negativo")


# ---------------------------------------------------------------------------
# Figura 4: caso a = 1, la serie no converge
# ---------------------------------------------------------------------------

def figura_a_uno():
    n_max = 10000
    n = np.arange(n_max + 1)
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(9, 3.4))
    casos = [(1.0, -0.5, C_IMP, "$a=1,\\ b=-0.5$"),
             (0.9, -0.5, C_NB, "$a=0.9,\\ b=-0.5$ (BN)"),
             (0.5, -0.25, C_POI, "$a=0.5,\\ b=-0.25$ (BN)")]
    for a, b, col, lab in casos:
        t = recursion(a, b, 1.0, n_max)  # p_n / p_0
        ax1.loglog(n[1:], t[1:], color=col, lw=2, label=lab)
        ax2.semilogx(n[1:], np.cumsum(t)[1:], color=col, lw=2, label=lab)
        clave = {1.0: "Uno", 0.9: "CeroNueve", 0.5: "CeroCinco"}[a]
        val(f"sumaParcial{clave}Cien", float(np.sum(t[:101])), "{:.2f}")
        val(f"sumaParcial{clave}Diezmil", float(np.sum(t)), "{:.2f}")
    # cota inferior del lema 5a: p_{n} >= p_0 (a+b)/n  (n >= 1)
    a, b = 1.0, -0.5
    ax1.loglog(n[1:], (a + b) / n[1:], color="black", ls="--", lw=1, label="cota $(a+b)/n$")
    ax1.set_xlabel("$n$")
    ax1.set_ylabel("$p_n/p_0$")
    ax1.set_ylim(1e-8, 3)
    ax1.legend(fontsize=8)
    ax2.set_xlabel("$N$")
    ax2.set_ylabel(r"$\sum_{n\leq N} p_n/p_0$")
    ax2.legend(fontsize=8)
    fig.tight_layout()
    guardar(fig, "a_uno")
    # para a=1, b=-0.5 la sucesion se comporta como n^{-1/2}/sqrt(pi)
    t = recursion(1.0, -0.5, 1.0, n_max)
    val("razonAsintotica", float(t[n_max] * math.sqrt(n_max) * math.sqrt(math.pi)), "{:.4f}")


# ---------------------------------------------------------------------------
# Figura 5 y tabla: recursión de Panjer, Poisson(2) con severidades en {1,2,3}
# ---------------------------------------------------------------------------

def panjer(a, b, f, g0, s_max):
    g = np.zeros(s_max + 1)
    g[0] = g0
    f0 = f[0] if len(f) > 0 else 0.0
    for s in range(1, s_max + 1):
        tot = 0.0
        for j in range(1, min(s, len(f) - 1) + 1):
            tot += (a + b * j / s) * f[j] * g[s - j]
        g[s] = tot / (1 - a * f0)
    return g


def compuesta_por_convolucion(pn, f, s_max):
    """P(S=s) = sum_n p_n f^{*n}(s), con convoluciones explícitas (método caro)."""
    g = np.zeros(s_max + 1)
    conv = np.zeros(s_max + 1)
    conv[0] = 1.0  # f^{*0} = delta_0
    fpad = np.zeros(s_max + 1)
    fpad[:len(f)] = f
    for n_ in range(len(pn)):
        g += pn[n_] * conv
        conv = np.convolve(conv, fpad)[: s_max + 1]
    return g


def figura_panjer():
    lam = 2.0
    f = np.array([0.0, 0.5, 0.3, 0.2])  # P(X=0..3)
    s_max = 20
    a, b = ab_poisson(lam)
    g = panjer(a, b, f, math.exp(-lam * (1 - f[0])), s_max)
    pn = stats.poisson.pmf(np.arange(0, 80), lam)
    g_conv = compuesta_por_convolucion(pn, f, s_max)
    err = float(np.max(np.abs(g - g_conv)))
    s = np.arange(s_max + 1)
    EX = float(np.sum(np.arange(4) * f))
    EX2 = float(np.sum(np.arange(4) ** 2 * f))
    val("panjerErr", err, "{:.1e}")
    val("panjerEX", EX, "{:.1f}")
    val("panjerES", lam * EX, "{:.1f}")
    val("panjerESnum", float(np.sum(s * g)), "{:.4f}")
    val("panjerVarS", lam * EX2, "{:.1f}")
    val("panjerMasa", float(np.sum(g)), "{:.6f}")
    val("panjerColaDiez", float(np.sum(g[11:])) + (1 - float(np.sum(g))), "{:.4f}")
    val("panjerCeroPct", 100 * g[0], "{:.2f}")

    fig, ax = plt.subplots(figsize=(7, 3.2))
    ax.bar(s, g, color=C_POI, width=0.7, label="recursión de Panjer")
    ax.plot(s, g_conv, "o", mfc="none", mec="black", ms=6, label="suma de convoluciones")
    ax.axvline(lam * EX, color="black", ls=":", lw=1)
    ax.text(lam * EX + 0.2, max(g) * 0.95, f"$E[S]={lam*EX:.1f}$", fontsize=9)
    ax.set_xlabel("$s$ (monto total, en unidades)")
    ax.set_ylabel("$g_s = P(S=s)$")
    ax.set_xticks(range(0, s_max + 1, 2))
    ax.legend(fontsize=9)
    fig.tight_layout()
    guardar(fig, "panjer")

    # tabla paso a paso
    lineas = [r"\begin{tabular}{@{}r l r@{}}", r"\toprule",
              r"$s$ & cuenta de Panjer ($a=0$, $b=\lambda=2$) & $g_s$\\", r"\midrule",
              rf"0 & $e^{{-2}}$ & {g[0]:.4f}\\"]
    for ss in range(1, 7):
        terms = []
        for j in range(1, min(ss, 3) + 1):
            terms.append(rf"\tfrac{{2\cdot{j}}}{{{ss}}}\,f_{j}\,g_{{{ss - j}}}")
        lineas.append(rf"{ss} & ${' + '.join(terms)}$ & {g[ss]:.4f}\\")
    lineas += [r"\bottomrule", r"\end{tabular}"]
    (TAB / "tabla_panjer.tex").write_text("\n".join(lineas) + "\n", encoding="utf-8")
    print("tabla: panjer; error vs convolucion", err)


# ---------------------------------------------------------------------------
# Figura 6 y tabla: datos reales (freMTPL2freq), desde los JSON
# ---------------------------------------------------------------------------

def figura_datos():
    R = json.loads((RES / "ab0_principal.json").read_text(encoding="utf-8"))
    T = json.loads((RES / "ab0_todas_las_polizas.json").read_text(encoding="utf-8"))
    d = R["diagnostico"]
    k = np.array(d["k"], dtype=float)
    r = np.array(d["r"])
    se = np.array(d["se_r"])
    poi = R["ajustes"]["poisson"]
    nb = R["ajustes"]["binomial_negativa"]

    fig, ax = plt.subplots(figsize=(6.2, 3.8))
    ax.errorbar(k, r, yerr=1.96 * se, fmt="o", color="black", capsize=4, ms=6,
                label=r"empírico $k\,\hat p_k/\hat p_{k-1}$ (IC 95 %)")
    kk = np.linspace(0.6, 3.4, 50)
    ax.plot(kk, np.full_like(kk, poi["lambda"]), color=C_POI, lw=2,
            label=rf"Poisson: $a=0$, $b=\hat\lambda={poi['lambda']:.3f}$")
    ax.plot(kk, nb["a"] * kk + nb["b"], color=C_NB, lw=2,
            label=rf"BN (máx. verosímil): $a={nb['a']:.3f}$, $b={nb['b']:.3f}$")
    ax.plot(kk, d["a"] * kk + d["b"], color="black", lw=1, ls="--",
            label=rf"recta MCP del diagnóstico: $a={d['a']:.3f}$, $b={d['b']:.3f}$")
    ax.set_xlabel("$k$")
    ax.set_ylabel(r"$k\,\hat p_k/\hat p_{k-1}$")
    ax.set_xticks([1, 2, 3])
    ax.set_ylim(0, 0.14)
    ax.legend(fontsize=8, loc="upper left")
    fig.tight_layout()
    guardar(fig, "diagnostico_datos")

    # tabla observados vs esperados
    gp, gn = R["gof"]["poisson"], R["gof"]["binomial_negativa"]
    etiquetas = ["0", "1", "2", r"$\geq 3$"]
    lineas = [r"\begin{tabular}{@{}l r r r@{}}", r"\toprule",
              r"siniestros & observadas & esperadas Poisson & esperadas BN\\", r"\midrule"]
    for i, e in enumerate(etiquetas):
        lineas.append(f"{e} & {miles(gp['obs'][i])} & {miles(gp['esp'][i], 1)} & {miles(gn['esp'][i], 1)}"
                      + r"\\")
    mant, expo = f"{gp['p']:.0e}".split("e")
    lineas += [r"\midrule",
               rf"$\chi^2$ de Pearson & & {gp['chi2']:.1f} ({gp['gl']} g.l.) & {gn['chi2']:.2f} ({gn['gl']} g.l.)\\",
               rf"valor $p$ & & ${mant}\times10^{{{int(expo)}}}$ & {gn['p']:.2f}\\",
               r"\bottomrule", r"\end{tabular}"]
    (TAB / "tabla_datos.tex").write_text("\n".join(l for l in lineas if l) + "\n", encoding="utf-8")

    # momentos empíricos (filtro de exposición ~1 año)
    N = np.array(R["N"], dtype=float)
    kv = np.arange(len(N))
    n = N.sum()
    media = float(np.sum(kv * N) / n)
    var = float(np.sum((kv - media) ** 2 * N) / (n - 1))
    val("datosN", miles(n))
    val("datosMedia", media, "{:.4f}")
    val("datosVar", var, "{:.4f}")
    val("datosRatio", var / media, "{:.3f}")
    val("datosAmom", 1 - media / var, "{:.3f}")
    val("diagA", d["a"], "{:.3f}")
    val("diagB", d["b"], "{:.3f}")
    val("diagAlo", R["bootstrap_IC95"]["diag_a"][0], "{:.3f}")
    val("diagAhi", R["bootstrap_IC95"]["diag_a"][1], "{:.3f}")
    val("nbA", nb["a"], "{:.3f}")
    val("nbB", nb["b"], "{:.3f}")
    val("nbR", nb["r"], "{:.2f}")
    val("nbBeta", nb["beta"], "{:.4f}")
    val("nbRatio", 1 + nb["beta"], "{:.3f}")
    val("poiLambda", poi["lambda"], "{:.3f}")
    val("lrStat", R["ajustes"]["lr_poisson_vs_nb"]["estadistico"], "{:.1f}")
    val("aicPoi", poi["aic"], "{:.1f}")
    val("aicNB", nb["aic"], "{:.1f}")
    for i, nombre in enumerate(["Uno", "Dos", "Tres"]):
        val(f"diagR{nombre}", r[i], "{:.4f}")
    # credibilidad Poisson-Gamma con los parámetros ajustados
    beta = nb["beta"]
    rr = nb["r"]
    val("credZ", beta / (1 + beta), "{:.4f}")
    val("credK", 1 / beta, "{:.1f}")
    val("bmCero", 1 / (1 + beta), "{:.3f}")
    val("bmUno", (rr + 1) / (rr * (1 + beta)), "{:.3f}")
    val("bmDos", (rr + 2) / (rr * (1 + beta)), "{:.3f}")
    # todas las pólizas (exposición mezclada)
    Tn = T["ajustes"]["binomial_negativa"]
    val("todasN", miles(T["n"]))
    val("todasNbA", Tn["a"], "{:.3f}")
    val("todasNbR", Tn["r"], "{:.2f}")
    val("todasDiagA", T["diagnostico"]["a"], "{:.3f}")
    NT = np.array(T["N"], dtype=float)
    kT = np.arange(len(NT))
    mT = float(np.sum(kT * NT) / NT.sum())
    vT = float(np.sum((kT - mT) ** 2 * NT) / (NT.sum() - 1))
    val("todasRatio", vT / mT, "{:.3f}")
    print("datos: media", media, "var", var)


# ---------------------------------------------------------------------------
# Figura 7: mezcla de exposiciones infla la sobredispersión (ilustración teórica)
# ---------------------------------------------------------------------------

def figura_mezcla_gamma():
    """Poisson-Gamma: mezcla de Poisson con lambda ~ Gamma(r, beta) = BN(r, beta)."""
    r, beta = 2.0, 1.0
    n = np.arange(0, 13)
    # mezcla numérica por cuadratura
    lam_grid = np.linspace(1e-6, 40, 40001)
    dens = stats.gamma.pdf(lam_grid, r, scale=beta)
    mezcla = np.array([np.trapezoid(stats.poisson.pmf(k, lam_grid) * dens, lam_grid) for k in n])
    bn = pmf_negbin(n, r, beta)
    val("mezclaErr", float(np.max(np.abs(mezcla - bn))), "{:.1e}")

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(9, 3.0))
    lg = np.linspace(0, 8, 400)
    ax1.plot(lg, stats.gamma.pdf(lg, r, scale=beta), color=C_NB, lw=2)
    ax1.fill_between(lg, stats.gamma.pdf(lg, r, scale=beta), color=C_NB, alpha=0.2)
    ax1.set_xlabel(r"$\Lambda$ (frecuencia propia de cada asegurado)")
    ax1.set_ylabel("densidad Gamma$(r=2,\\ \\beta=1)$")
    w = 0.38
    ax2.bar(n - w / 2, stats.poisson.pmf(n, r * beta), width=w, color=C_POI,
            label="Poisson$(2)$ (cartera homogénea)")
    ax2.bar(n + w / 2, mezcla, width=w, color=C_NB, label="mezcla Poisson–Gamma")
    ax2.plot(n + w / 2, bn, "k.", label="BN$(2,1)$ exacta")
    ax2.set_xlabel("$n$")
    ax2.set_ylabel("$P(N=n)$")
    ax2.legend(fontsize=8)
    fig.tight_layout()
    guardar(fig, "mezcla_gamma")


# ---------------------------------------------------------------------------
# Números de los ejercicios
# ---------------------------------------------------------------------------

def ejercicios():
    # Ej. 2: BN(r=3, beta=0.5) por recursión
    r, beta = 3.0, 0.5
    a, b = ab_negbin(r, beta)
    p = recursion(a, b, (1 + beta) ** (-r), 3)
    assert np.allclose(p, pmf_negbin(np.arange(4), r, beta))
    val("ejDosA", a, "{:.4f}")
    val("ejDosB", b, "{:.4f}")
    for i, nom in enumerate(["Cero", "Uno", "Dos", "Tres"]):
        val(f"ejDosP{nom}", p[i], "{:.4f}")
    # Ej. 5: Panjer con Poisson(1), f1=0.6, f2=0.4
    g = panjer(0.0, 1.0, np.array([0.0, 0.6, 0.4]), math.exp(-1), 3)
    gc = compuesta_por_convolucion(stats.poisson.pmf(np.arange(60), 1.0), np.array([0.0, 0.6, 0.4]), 3)
    assert np.allclose(g, gc)
    for i, nom in enumerate(["Cero", "Uno", "Dos", "Tres"]):
        val(f"ejCincoG{nom}", g[i], "{:.4f}")
    # Ej. 1: identificaciones
    val("ejUnoBetaNB", 0.25 / 0.75, "{:.4f}")


def escribir_valores():
    lineas = ["% Generado por figuras.py. No editar a mano."]
    for k, v in VALORES.items():
        lineas.append(rf"\newcommand{{\v{k}}}{{{v}}}")
    (TAB / "valores.tex").write_text("\n".join(lineas) + "\n", encoding="utf-8")
    print("valores:", len(VALORES))


if __name__ == "__main__":
    tabla_recursion()
    figura_plano()
    figura_tres_familias()
    figura_a_negativo()
    figura_a_uno()
    figura_panjer()
    figura_datos()
    figura_mezcla_gamma()
    ejercicios()
    escribir_valores()
