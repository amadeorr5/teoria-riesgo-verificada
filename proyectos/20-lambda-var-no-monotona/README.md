# 20 — Inf-convolución de ΛVaR bajo capacidades con Λ no monótona

**Estado:** Resuelto (03/12/2026) y revisado en cuatro rondas independientes (`revision.md`, `revision_2.md`, `revision_3.md`, `revision_4.md`). Teorema 1 [D, N]; variante finita [D, L]; Teoremas 2 y 5 (caracterización en Ω finito y general) [D]; Teorema 6 (muesca de un punto) [D, N]. Falta la lectura de Amadeo.
**Inicio:** 2026-12-03 (radar R19)

## Enunciado
Liu & Schied, *Lambda Value-at-Risk under ambiguity and risk sharing*, arXiv:2511.00717v1.
- Definen ΛVaR^w(X) = inf{x : w(X > x) ≤ Λ(x)} para una capacidad w.
- Proposición 8: si todas las Λᵢ son monótonas en el mismo sentido, la inf-convolución de ΛᵢVaR^{wᵢ} es una ΛVaR^w.
- §7: "whether this property holds for non-monotone Λ remains an open question".

## Resultado (ver `TEOREMA.md`)
- **Teorema 1:** no vale.
  - El ejemplo tiene dos agentes, Ω = [0,1) y probabilidades ℙ₁, ℙ₂ no atómicas y equivalentes (constantes por celdas). Las Λᵢ son escalonadas, con valores en (0,1) y λ⁻ = 1/100.
  - La inf-convolución no es ΛVaR^w para **ninguna** Λ: ℝ → [0,1] ni **ninguna** capacidad w.
  - Mecanismo: para una ΛVaR^w, los conjuntos {x : E es aceptable en x} son conjuntos de nivel de una sola Λ, y por eso están anidados. En la inf-convolución son sumas de Minkowski de conjuntos de nivel de Λ₁ y Λ₂, que con "jorobas" en lugares distintos dejan de estar anidados.
- **Variante finita:** con Ω de 4 puntos funciona con agentes idénticos (misma Λ, misma capacidad no subaditiva).
- **Consecuencia:** en la lectura de Liu–Schied, también da una respuesta negativa al problema abierto de Liu–Tsanakas–Wei, que pregunta qué es la inf-convolución (Finance Stoch. 2026, §3.1) para creencias heterogéneas generales.

## Novedad / estado del arte
- arXiv:2511.00717 tiene sólo la v1 (01/11/2025), verificado el 03/12/2026.
- Búsqueda web del 03/12/2026: no encontré trabajos que respondan la pregunta.
- Liu–Tsanakas–Wei (doi:10.1007/s00780-026-00604-9) tratan probabilidades heterogéneas y dejan abierto el caso general (§3.1). Su Teorema 3.4 (creencias homogéneas) vale para Λ generales.
- Bellini–Liebrich (arXiv:2608.07122) estudian Λ-cuantiles no monótonas, pero no la inf-convolución bajo capacidades (según el radar R19).

## Estado de la formalización
- `lean/VarianteFinita.lean` [L], 03/12/2026, sin `sorry`. Compila con `lake env lean proyectos/20-lambda-var-no-monotona/lean/VarianteFinita.lean` desde la raíz.
  - `#print axioms` sólo muestra propext, Classical.choice y Quot.sound.
  - Teorema `no_es_lambdaVaR`: ρ□ρ (ρ = ΛVaR^w de la variante de 4 puntos) no es `lvar w' Λ'` para ninguna w' monótona ni ninguna Λ': ℝ → ℝ. Es más fuerte que lo pedido: no exige w'(∅) = 0, w'(Ω) = 1 ni Λ' ∈ (0,1).
  - Auditoría del enunciado contra el paper:
    - `lvar` es inf{x : w({X > x}) ≤ Λ(x)} en EReal, con inf ∅ = ⊤, como en (2.1).
    - `infconv` es el ínfimo sobre **todas** las asignaciones reales X₁ + (X − X₁).
    - `w_capacidad` prueba monotonía, w(∅) = 0 y w(Ω) = 1. `Λ_en_01` y `Λ_ge` prueban Λ ∈ [1/10, 1/2] ⊆ (0,1), es decir, Λ ∈ 𝓗 con λ⁻ > 0.
    - Ω = Fin 4 con 𝓕 = 2^Ω.
  - Sin formalizar: la versión no atómica (Teorema 1 con Ω = [0,1)) y la caracterización.

## Paquete
- `nota/main.tex` (+ `main.pdf`, `refs.bib`): nota en inglés, BORRADOR pendiente de lectura de Amadeo, 8 páginas. Contiene el Teorema 1 con sus refuerzos, la variante finita con Lean, los Teoremas 2 y 5 (caracterización) y el Teorema 6, con la advertencia de convenciones. Incluye los arreglos de las rondas 2–4.
- `apunte/apunte_lambda_var_no_monotona.tex` (+ `.pdf`): apunte de estudio en castellano, con ejercicios. Actualizado con los Teoremas 5 y 6.

## Decisiones
- 2026-12-03: se eligió R19 frente a 07 impar y 08 por la probabilidad de un resultado definitivo (ver INTENTOS, intento 1).

## Fuentes
- Liu, Schied, arXiv:2511.00717v1 (fuente TeX leída: §2, §5, §7). arXiv v1 numera en forma global: Proposición 8 (monótona) y Teorema 3 (downsets).
- Liu, Tsanakas, Wei, *Risk sharing with lambda value-at-risk under heterogeneous beliefs*, Finance Stoch. 30(4) (2026) 1179–1223, doi:10.1007/s00780-026-00604-9 (versión de City Research Online).

## Advertencia
- El Teorema 6 depende de la convención débil "≤" de los agentes, que es la del paper. Con desigualdad estricta la muesca es invisible. El Teorema 1 es robusto a todas las convenciones.
