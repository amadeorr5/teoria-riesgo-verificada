"""exp16 — Mapa de fases para θ distintas (control numérico [N] de la conjetura de las tres fases).
Con σ = min_ε ε·θ sobre ε ∈ {(1,1,1), (1,-1,-1), (-1,1,-1), (-1,-1,1)} (cambiar el signo de dos coordenadas no cambia
el producto), la conjetura es: fase 1 (M3 = 1/4) si σ >= -1; fase 2 (patas + bloque de paridad, producto >= 0 c.s.)
si -2 <= σ < -1; fase 3 (patas + bloque negativo) si σ < -2.
Para cada θ: LP multimarginal (exp02) con n = 30 y 45; masa del plan con producto < 0 (umbral -1e-9) y su aporte."""
import numpy as np, itertools
import exp02_lp_continuo as e
EPS = [(1, 1, 1), (1, -1, -1), (-1, 1, -1), (-1, -1, 1)]
casos = [(-0.5, -0.5, -0.5), (-0.9, -0.9, -0.1), (-1.0, -0.6, -0.3), (-0.95, -0.95, 0.0), (0.9, -0.95, 0.05),
         (-1.0, -1.0, 0.0), (-1.0, -1.0, -0.1), (-0.8, -0.7, -0.7), (-1.0, -0.9, -0.3), (0.99, -0.99, -0.99)]
for th in casos:
    sig = min(sum(s * t for s, t in zip(ep, th)) for ep in EPS)
    nviol = sum(sum(s * t for s, t in zip(ep, th)) < -1 for ep in EPS)
    fase = 1 if sig >= -1 else (2 if sig >= -2 else 3)
    out = []
    for n in (30, 45):
        v, X, a = e.resolver(th, n, +1)
        prod = np.einsum('i,j,k->ijk', *a)
        neg = prod < -1e-9
        out.append((v, X[neg].sum(), (X * prod)[neg].sum()))
    print("θ = %-22s σ = %6.3f (violaciones: %d)  fase conjeturada %d | n=30: M %.5f masa<0 %.4f aporte %.2e | n=45: M %.5f masa<0 %.4f aporte %.2e"
          % (th, sig, nviol, fase, *out[0], *out[1]), flush=True)
