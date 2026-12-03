# 20 — Inf-convolución de ΛVaR bajo capacidades con Λ no monótona

**Estado:** Respondida negativamente (03/12/2026), con prueba en papel [D] y chequeo exacto [N]. Falta la revisión independiente y la lectura de Amadeo.
**Inicio:** 2026-12-03 (radar R19)

## Enunciado
Liu & Schied, *Lambda Value-at-Risk under ambiguity and risk sharing*, arXiv:2511.00717v1.
- Definen ΛVaR^w(X) = inf{x : w(X > x) ≤ Λ(x)} para una capacidad w.
- Prop. 5.2: si todas las Λᵢ son monótonas en el mismo sentido, la inf-convolución de ΛᵢVaR^{wᵢ} es una ΛVaR^w.
- §7: "whether this property holds for non-monotone Λ remains an open question".

## Resultado (ver `TEOREMA.md`)
- **Teorema 1:** no vale.
  - El ejemplo tiene dos agentes, Ω = [0,1) y probabilidades ℙ₁, ℙ₂ no atómicas y equivalentes (constantes por celdas). Las Λᵢ son escalonadas, con valores en (0,1) y λ⁻ = 1/100.
  - La inf-convolución no es ΛVaR^w para **ninguna** Λ: ℝ → [0,1] ni **ninguna** capacidad w.
  - Mecanismo: para una ΛVaR^w, los conjuntos {x : E es aceptable en x} son conjuntos de nivel de una sola Λ, y por eso están anidados. En la inf-convolución son sumas de Minkowski de conjuntos de nivel de Λ₁ y Λ₂, que con "jorobas" en lugares distintos dejan de estar anidados.
- **Variante finita:** con Ω de 4 puntos funciona con agentes idénticos (misma Λ, misma capacidad no subaditiva).
- **Consecuencia:** también da una respuesta negativa parcial al problema abierto de Liu–Tsanakas–Wei (Finance Stoch. 2026, §3.1) para creencias heterogéneas generales.

## Novedad / estado del arte
- arXiv:2511.00717 tiene sólo la v1 (01/11/2025), verificado el 03/12/2026.
- Búsqueda web del 03/12/2026: no encontré trabajos que respondan la pregunta.
- Liu–Tsanakas–Wei (doi:10.1007/s00780-026-00604-9) tratan probabilidades heterogéneas y dejan abierto el caso general (§3.1). Su Teorema 3.4 (creencias homogéneas) vale para Λ generales.
- Bellini–Liebrich (arXiv:2608.07122) estudian Λ-cuantiles no monótonas, pero no la inf-convolución bajo capacidades (según el radar R19).

## Estado de la formalización
- Sin Lean por ahora. Candidato: la variante finita (Ω de 4 puntos), donde todo es aritmética de casos.

## Decisiones
- 2026-12-03: se eligió R19 frente a 07 impar y 08 por la probabilidad de un resultado definitivo (ver INTENTOS, intento 1).

## Fuentes
- Liu, Schied, arXiv:2511.00717v1 (fuente TeX leída: §2, §5, §7).
- Liu, Tsanakas, Wei, *Risk sharing with lambda value-at-risk under heterogeneous beliefs*, Finance Stoch. 30(4) (2026) 1179–1223, doi:10.1007/s00780-026-00604-9 (versión de City Research Online).
