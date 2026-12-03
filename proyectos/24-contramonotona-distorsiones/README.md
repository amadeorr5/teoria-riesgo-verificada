# 24 — Inf-convolución contramonótona de distorsiones heterogéneas con agentes aversos al riesgo

**Estado:** Resultados [D] para X discreta, listos para revisión (03/12/2026).
- **Novedad cotejada:** la tesis de Q. Ren (Waterloo 2026, Conclusión del cap. 3, §3.6) repite literalmente la frase de la fuente: el caso de h_i cóncavas heterogéneas "is not our focus". Sus fórmulas explícitas son para el caso homogéneo (cap. 2) y para agentes amantes del riesgo (cap. 3). El sec. 6.2 (trabajo futuro) no lo menciona. **No está resuelto ahí.**
- **Intento 2 (03/12/2026): fórmula exacta para X discreta; la Conjetura L es falsa.** Detalle en `PRUEBA.md`.
  - Teorema 1 [D]: valores de las formas jackpot (J) y scapegoat (S), cualquier n, como mínimos sobre asignaciones de átomos enteros. Vale también para X general, con particiones borelianas (Teorema 1′).
  - Teorema 2 [D]: con n ≥ 3, □⁻ = min{J, S, min_{i≠j} □⁻ del par (i, j)}. Usa la caracterización de Lauzier–Lin–Wang.
  - Teorema 3 [D]: con n = 2, □⁻ = min sobre las K! permutaciones de los átomos de una expresión explícita C(π).
  - Prop. 4 [D, exacta]: con K = 4, n = 2, □⁻ = 21.46 < min(J, S) = 21.478. Las formas "capas" (jackpot) y scapegoat no alcanzan. Prop. 5: lo mismo con n = 3.
  - Scapegoat le gana a jackpot en algunos casos [N].
  - Pendiente: el caso de los pares con X no discreta; la complejidad del mínimo sobre permutaciones.
- **Intento 3 (03/12/2026), en `PRUEBA_2.md`.**
  - Un solo cruce de h_1, h_2 no alcanza para □⁻ = min(J, S): contraejemplo exacto con K = 4.
  - Programación dinámica exacta O(2^K K²).
  - Los órdenes óptimos tienen ≤ 2 extremos interiores (V, Λ, N, И) [N]; queda como conjetura.
  - X general: cota inferior [D]; igualdad con aleatorización [D]; caso general condicionado a la conjetura [C].
- **Intento 4 (03/12/2026).**
  - Conjetura 3.2: sin contraejemplo en una búsqueda adversarial hasta K = 14 [N]; sin prueba (un intercambio necesita varias movidas).
  - Revisiones de PRUEBA y PRUEBA_2 aplicadas.
  - Paquete: `nota/` (DRAFT en inglés) y `apunte/`.
- (Superado) [N] La fórmula de capas coincidía con la fuerza bruta en `exp01` (30/30). Con 6 celdas y K ≤ 4 los casos en que falla son raros.
**Inicio:** 2026-12-03 (radar R18)

## Enunciado
- **Agentes.** Agentes i ∈ [n] con medidas de distorsión ρ_{h_i}(X) = ∫ X d(h_i∘P), con h_i ∈ 𝓗 cóncavas (aversos al riesgo).
- **Inf-convolución contramonótona.** □⁻ρ_{h_i}(X) = inf{Σ ρ_{h_i}(X_i) : (X_1,…,X_n) ∈ 𝔸ₙ⁻(X)}, donde 𝔸ₙ⁻(X) son las asignaciones de X que son contramonótonas de a pares.
- **Caso sin resolver (Ghossoub–Ren–Wang, arXiv:2412.00655v2, §6 Conclusión, texto literal del TeX).** Los autores no lo plantean como problema abierto formal: dicen que la forma cerrada es "challenging" y que no es su foco. Texto: "In this case [h_i concave], comonotonic allocations are always preferred, implying that the counter-monotonic inf-convolution generally yields a larger value than the other two. As a result, finding a closed-form characterization of the counter-monotonic inf-convolution becomes challenging, and it is not our focus in this paper."
- **Lo que sí está en la fuente** (Thm 1 y Cor. 1):
  - con h = ∧h_i dualmente subaditiva, □⁻ ≥ ⊞ = ρ_h;
  - si además h_j = h para algún j, las tres inf-convoluciones coinciden y conviene darle todo X al agente j.
  - **Lo que queda sin resolver es el caso sin agente mínimo:** ninguna h_j es igual a h = min h_i.

## Novedad / estado del arte
- Fuente publicada en Insurance Math. Econ. (2026), doi:10.1016/j.insmatheco.2026.103236.
- Lo que la cita en OpenAlex (03/12/2026) no lo resuelve, según los títulos y resúmenes:
  - arXiv:2510.18236, actitudes mixtas;
  - arXiv:2601.04067;
  - arXiv:2512.09208;
  - arXiv:2611.09452.
- **Riesgo de novedad, a leer antes de probar nada:** Q. Ren, *Risk Sharing with Distortion Risk Measures Beyond Risk Aversion*, tesis doctoral, Waterloo (2026), hdl:10012/23679.
  - Sus capítulos 2–3 tratan la inf-convolución contramonótona con distorsiones distintas y "derive explicit formulas".
  - Hay que leer el PDF y ver si cubre h_i cóncavas sin agente mínimo.

## Plan (idea, sin verificar: [C])
1. Con n ≥ 3, toda asignación contramonótona con al menos tres componentes no degeneradas es de la forma X_i = (X−m)1_{A_i} + m_i, con m ≤ essinf X o m ≥ esssup X (Lauzier–Lin–Wang, Prop. 1 de la fuente).
2. **Reducción.** Por invariancia por traslación, en el caso "jackpot" el costo es m + Σ_i ∫ h_i(P(Y ≥ x, A_i)) dx, con Y = X − m ≥ 0. Si p_i(u) es la masa que el agente i tiene en el nivel de cola u, el costo queda
   □⁻ = essinf X + inf ∫_0^1 Σ_i h_i(p_i(u)) μ_X(du), con μ_X = −d VaR_u(X).
   El ínfimo es sobre caminos monótonos p con Σ_i p_i(u) = u.
3. El integrando es cóncavo en el camino y el conjunto de caminos es convexo. Entonces bastarían los extremos: cada "capa" de cuantil se asigna entera a un solo agente.
   - **Conjetura de trabajo:** para X discreta con K átomos, □⁻ es un mínimo sobre las n^K asignaciones de capas a agentes, más el análogo "scapegoat" con la dual h̃_i.
   - Falta verificar los detalles: el caso m ≥ esssup, las asignaciones con a lo sumo dos componentes no degeneradas, y el caso n = 2, donde la contramonotonía no tiene la forma jackpot.
4. Verificar con optimización exacta para n = 2, 3, X con 3–4 átomos y h_i lineales por tramos racionales. Después buscar una fórmula cerrada (¿envolvente de las h_i por capas?) y compararla con la tesis de Ren.

## Decisiones
- 2026-12-03: reclamado al cerrar la ronda del Proyecto 19 (indicación del coordinador).

## Fuentes
- M. Ghossoub, Q. Ren, R. Wang, *Counter-monotonic risk sharing with heterogeneous distortion risk measures*, arXiv:2412.00655v2; Insurance Math. Econ. (2026).
- J.-G. Lauzier, L. Lin, R. Wang, *Pairwise counter-monotonicity*, Insurance Math. Econ. (2023); y *Negatively dependent optimal risk sharing* (2024).
- Q. Ren, tesis doctoral (Waterloo, 2026), hdl:10012/23679.
- Radar: PLAN.md, R18.
