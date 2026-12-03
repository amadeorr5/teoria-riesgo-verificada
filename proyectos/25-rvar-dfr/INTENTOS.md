# 25 — Intentos

## Intento 1 (2026-12-03)
- Fuente leída (TeX de arXiv:2506.23073 v1). La pregunta abierta está en la §6, primer ítem.
- Representación X = g(Y), con Y ~ Exp(1) y g = Λ^{-1} convexa (DFR). El RVaR es lineal en g y el cono de las g está generado por (y−c)_+.
- **Teorema 1 [D] (sólo media).** sup_DFR RVaR_{α,β} = κ si κ ≤ 1 y e^{κ−1} si κ ≥ 1, con κ = RVaR_{α,β}(Exp(1)). El inf es 0 si β < 1, y TVaR_α(Exp(1)) si β = 1. Coincide con Barlow–Marshall para VaR y con 1/(1−α) para TVaR.
- exp01 [N]: grilla contra fórmula (diferencia 0 en 2000 pares); 3000 g convexas al azar, 0 violaciones.
- Media y varianza: problema convexo. En exp02 el óptimo tiene un quiebre interior en (0, y_α) y quizá pendiente en 0. Conjetura [C] en la PRUEBA §3.
- Novedad: arXiv, OpenAlex y Crossref sin trabajos posteriores; la charla de SUSTech (27/10/2025) trata sólo IFR.
