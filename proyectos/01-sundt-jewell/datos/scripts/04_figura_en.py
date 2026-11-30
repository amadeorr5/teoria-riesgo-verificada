"""English version of the (a,b,0) diagnostic figure, from resultados/ab0_principal.json.

No recomputation: it only reads the results written by 03_diagnostico_ab0.py.
Uso (desde proyectos/01-sundt-jewell/datos):
    ../../../.venv/Scripts/python scripts/04_figura_en.py
"""
import json, pathlib
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

R = json.loads(pathlib.Path("resultados/ab0_principal.json").read_text(encoding="utf-8"))
d, f = R["diagnostico"], R["ajustes"]
k, r, se = np.array(d["k"]), np.array(d["r"]), np.array(d["se_r"])
xx = np.linspace(0.5, 3.5, 50)
nb = f["binomial_negativa"]

fig, ax = plt.subplots(figsize=(6.2, 4.2))
ax.errorbar(k, r, yerr=1.96 * se, fmt="o", color="#1f3b73", capsize=4,
            label=r"$k\,\hat p_k/\hat p_{k-1}$ (95% CI)")
ax.plot(xx, d["a"] * xx + d["b"], color="#1f3b73", lw=1, ls=":",
        label=f"WLS fit: a={d['a']:.3f}, b={d['b']:.3f}")
ax.plot(xx, 0 * xx + f["poisson"]["b"], color="#b5651d", lw=1.5,
        label=f"Poisson MLE (a=0, b={f['poisson']['b']:.3f})")
ax.plot(xx, nb["a"] * xx + nb["b"], color="#2e7d32", lw=1.5, ls="--",
        label=f"Negative binomial MLE (a={nb['a']:.3f}, b={nb['b']:.3f})")
ax.set_xlabel("k"); ax.set_ylabel(r"$k\,p_k/p_{k-1}$"); ax.set_xticks([1, 2, 3])
ax.set_title(f"freMTPL2freq, one-year policies (n = {R['n']:,})", fontsize=10)
ax.legend(fontsize=8, frameon=False); ax.grid(alpha=0.3)
fig.tight_layout()
fig.savefig("figuras/diagnostico_ab0_en.pdf"); fig.savefig("figuras/diagnostico_ab0_en.png", dpi=160)
print("ok")
