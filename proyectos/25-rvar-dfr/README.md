# 25 — Peor caso de RVaR bajo DFR (radar R20)

**Estado:** En exploración (03/12/2026). Caso de la media resuelto en forma cerrada [D, N], sin revisión: sup RVaR = κ o e^{κ−1}, con κ = RVaR(Exp(1)); inf = 0 si β < 1. Media y varianza: conjetura de un quiebre interior [C].
**Inicio:** 2026-12-03

## Enunciado
Su, Hu & Zou, *Extreme-case Range Value-at-Risk under increasing failure rate*, arXiv:2506.23073, Conclusión: "How to find the extreme-case RVaR under the mean/variance ambiguity sets of distributions with DFR property or other ageing notions?" Dadas la media (y la varianza) de X ≥ 0 con ley DFR, hallar sup e inf de RVaR_{α,β}(X) y las leyes extremas. A verificar en la fuente.

## Novedad / estado del arte
Pendiente: leer la fuente TeX y buscar trabajos posteriores (los autores dicen que es "ongoing research").

## Plan
1. Leer la fuente y fijar convenciones (RVaR, DFR, conjuntos de ambigüedad).
2. Caso sólo media, DFR: conjetura de extremos tipo Barlow–Marshall (masa en 0 + exponencial).
3. Exploración exacta y numérica (máximo 2 procesos de CPU).

## Decisiones
- 2026-12-03: se elige R20 entre los ítems sin atacar. R6 tiene dos grupos activos y es combinatoria pura; R8 probablemente está refutado (Zenodo); R12 ya está resuelto; R15 es reformalización; R29 ya tiene prueba en el radar y sólo falta empaquetarla. R20 es investigación abierta y actuarial.

## Fuentes
- arXiv:2506.23073.
