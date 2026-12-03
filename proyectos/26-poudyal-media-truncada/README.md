# 26 — Conjetura 1 de Poudyal: monotonía de la media truncada linealizada con datos agrupados

**Estado:** Resuelta [D] y revisada (`revision.md`): la Conjetura 1 vale siempre que la ventana corte al menos dos grupos en longitud positiva (y falla trivialmente si no), para toda familia MLR. Para la exponencial, verificada completa en Lean, incluido el Lema 1.
**Inicio:** 2026-12-03 (radar R29)

## Enunciado
Datos agrupados con bordes c₀ < … < c_m, X ~ Exp(θ) (X = log(Y/x₀), Y Pareto I con α = 1/θ), ventana c_{l−1} < t ≤ c_l ≤ c_r < T ≤ c_{r+1}. La media linealizada g_{tT}(θ) (ec. (gTt1) de la fuente) es estrictamente creciente en θ (Conjetura 1 de la fuente).

Resultado: vale siempre que [t,T] corte al menos dos grupos en longitud positiva (t < c_l o r > l); si no, g es constante y la conjetura falla trivialmente (incluido el caso t = c_l, r = l, que los índices del paper admiten y el autor no excluye), y más en general para toda familia MLR de un parámetro (estricta si la MLR es estricta en los grupos que corta la ventana). Sin MLR puede fallar (lognormal en σ, [N]).

## Novedad / estado del arte
- Fuente: C. Poudyal, *Risks* 12(3) (2024) 45, doi:10.3390/risks12030045; arXiv:2401.14593 (TeX leído). El autor la deja abierta ("it is complicated to come up with an analytic justification") y su Teorema 1 la asume.
- Una sola cita (OpenAlex y Semantic Scholar, 03/12/2026), que no la trata. No hay prueba publicada.
- Las herramientas (TP2, Karlin) son clásicas: el aporte es corto y definitivo, no una técnica nueva.

## Plan de la demostración
1. g es la media de una mezcla de uniformes por trozos, con pesos α_k P_{i_k}(θ) (Lema 1).
2. MLR ⇒ probabilidades de grupos ordenados TP2 (Lema 2).
3. Media ponderada de valores crecientes con pesos TP2 crece (Lema 3).

## Estado de la formalización
- Archivo: `lean/ConjeturaPoudyal.lean` (`media_estricta`, `tp2_exp`, `conjetura_poudyal`). Compila con `lake env lean` desde la raíz (≈ 1 min); 0 `sorry`; axiomas estándar.
- `lean/ConjeturaCompleta.lean` (autocontenido, 03/12): define N*, H* y g_{tT} de la ec. (gTt1) literalmente (F = 1 − e^{−x/θ}, l = j+1, r = j+1+d), prueba el Lema 1 (`num_eq`, `den_eq`) y el teorema `conjetura_1`: con c estrictamente creciente, c_{l−1} < t ≤ c_l ≤ c_r < T ≤ c_{r+1} y (t < c_l o r > l), g_{tT}(θ) < g_{tT}(θ′) para 0 < θ < θ′. 0 `sorry`; axiomas `propext`, `Classical.choice`, `Quot.sound`. Chequeado de forma independiente por un agente de IA (`revision_lean.md`, 2c82ddb: compila, axiomas estándar, fórmula comparada término a término con el TeX de arXiv v4, hipótesis del Corolario 2 una a una). Cubre sólo la exponencial (no familias MLR generales) y excluye el último grupo abierto (T > c_m) y t = 0. Incluye `borde_constante` (t = c_l, r = l ⇒ g ≡ (c_l + T)/2: la hipótesis de dos grupos es necesaria).

## Decisiones
- 2026-12-03: se trabaja en θ, como el paper; g crece en θ = 1/α (decrece en el índice de cola).
- 2026-12-03: Lean solo para la exponencial (el caso del paper), vía Cauchy en lugar de integrales dobles.
- 2026-12-03: no se escribe al autor ni se envía nada sin el OK de Amadeo.

## Fuentes
- C. Poudyal, "Robust Estimation of the Tail Index of a Single Parameter Pareto Distribution from Grouped Data", Risks 12(3):45 (2024), doi:10.3390/risks12030045; arXiv:2401.14593.
- S. Karlin, *Total Positivity*, Vol. I, Stanford Univ. Press (1968) (composición de núcleos TP2).
- M. Shaked, J. G. Shanthikumar, *Stochastic Orders*, Springer (2007), §1.C (orden de razón de verosimilitud).
