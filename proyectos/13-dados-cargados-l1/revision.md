# Revisión independiente R23 — Proyecto 13 (cota inferior L¹, Metya–Mukherjee)

Fecha: 2026-12-03. Revisión adversarial e independiente, sin usar código del proyecto. Script: `experimentos/revision.py`, todo OK. Paper: S. Metya, S. Mukherjee, *Approximate Uniformity in Finite Convolution Models*, arXiv:2609.38243, descargado y leído completo, incluidos §4.3 y el Apéndice C.

## Veredicto por afirmación

| # | Afirmación (TEOREMA.md) | Veredicto |
|---|---|---|
| 1 | Marco y normalización (l.9–14) | **Correcto.** El paper trabaja en el modelo M_{n,n}, con p, q ∈ Δ^{n−1} y u uniforme en {0,…,2n−2}. La norma es ℓ¹ simple, no la distancia de variación total (que sería la mitad). La Conj. 4.7 (§4.3, ec. (21)–(22)) dice que el mínimo es 1/(2n−1) para n ≥ 3, y el texto dice textualmente "a lower bound still needs to be proven". La familia (22) es p = ½(1,0,…,0,1), q = (t,2,…,2,3−t)/(2n−1). Comprobé en racionales exactos que da ‖p∗q − u‖₁ = 1/(2n−1) para n = 3..8 y t ∈ {1, 3/2, 2}. La l.9 cita "v. del 01/10/2026": coincide con la fecha interna del PDF ("Date: October 1, 2026"). El sello de arXiv es v1, 29/09/2026. |
| 2 | Prueba de la cota (l.22–29) | **Correcta.** Σ(r_k − u) = 0 da L¹ = 2·déficit ≥ 2(u − r_k)⁺ y, sumando los dos extremos, L¹ ≥ 2(α + β). Los índices 0, n−1 y 2n−2 son distintos para n ≥ 2. c = r_{n−1} ≥ p₀q_{n−1} + p_{n−1}q₀ ≥ 2√(p₀q₀p_{n−1}q_{n−1}) = 2√(ab), por AM-GM. Si L¹ < 2κu: α + β < κu, así que ab ≥ (u−α)(u−β) ≥ u(u−α−β) > (1−κ)u². Además c − u ≤ L¹/2 < κu. Con 4(1−κ) = (1+κ)², que vale exactamente para κ = 2√3 − 3 (verificado en sympy), queda c² < 4ab: contradicción. La cadena se probó en 20 000 instancias al azar (n = 2..9) sin fallas. |
| 3 | Lean `CotaInferior.lean` (l.31) | **Fiel, compila, axiomas estándar** (`propext`, `Classical.choice`, `Quot.sound`; unos 89 s). `DadosCargados.cota_inferior` toma n ≥ 2 y p, q : ℕ → ℝ no negativas con Σ_{range n} = 1. Define conv como la suma doble Σ_{i<n}Σ_{j<n} [i+j=k] p_i q_j y concluye (4√3−6)/(2n−1) ≤ Σ_{k<2n−1} |conv_k − 1/(2n−1)|. Es exactamente el enunciado. La no negatividad en todo ℕ es más fuerte de lo necesario pero inocua, porque los valores fuera de range n no entran. |
| 4 | Novedad: "el paper no da cota inferior" (l.51) | **Correcto.** El resumen dice "The matching lower bound is left as a conjecture". Las otras menciones de "lower bound" en el Apéndice C son de otros problemas: la variante W₁ en la recta, y el modelo M_{2,n} (Lema C.2, con (a, 1−a)∗q). Nada de eso acota el problema de la Conj. 4.7. No busqué más allá del paper y OpenAlex; la l.52 dice que no hay citas. |
| 5 | Alcance (l.33–35) y evidencia [N] (l.37–42) | **Consistente.** Multiarranque Powell propio (300 arranques por n) da mín L¹·(2n−1) = 1,0000 para n = 3..7, nunca por debajo de 1 y nunca por debajo de la cota. |

## Hallazgo: la cota es exacta para n = 2
Para n = 2, con p = q = (s, 1−s) y s = (3−√3)/3, se tiene r = (4/3 − 2√3/3, 2√3/3 − 2/3, 1/3) y ‖r − u‖₁ = (4√3 − 6)/3 **exactamente** (sympy). Como el teorema dice que es una cota inferior, **éste es el mínimo para n = 2**: la cota es óptima en n = 2 y vale 0,928/3 < 1/3. Explica por qué la conjetura del paper empieza en n = 3, y muestra que el argumento de tres coordenadas no se puede mejorar sin usar n ≥ 3. TEOREMA.md no lo dice. Vale la pena agregarlo, porque convierte la "constante 0,928" en óptima para el caso más chico.

## Conclusión
Sin errores. Teorema correcto, Lean fiel, normalización correcta y novedad confirmada respecto del paper. Sugerencia: anotar que la cota es exacta en n = 2.
