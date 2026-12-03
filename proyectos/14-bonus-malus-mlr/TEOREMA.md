# Proyecto 14 — MLR de las probabilidades estacionarias en bonus-malus: reglas no uniformes y varios siniestros

Autor: Amadeo Rodríguez Ribas (FCE-UBA, ORCID 0009-0006-9363-9605). La IA se usó para explorar y probar ideas, buscar literatura y llevar las demostraciones a Lean.

Etiquetas: **[D]** demostrado en papel · **[L]** verificado en Lean · **[N]** numérico · **[C]** conjetura.

## 1. Marco

Ágoston–Papp, *Stationary probabilities and the monotone likelihood ratio in bonus-malus systems*, ASTIN Bulletin (en línea 04/09/2025), doi:10.1017/asb.2025.10059.
- Clases 0,…,K, con la prima creciente en la clase. N ~ Poisson(λ) siniestros por año. Sin siniestros se baja una clase (la 0 se queda); con n ≥ 1 siniestros se va a T(j, n), no decreciente en j y en n, **con T(j, n) ≥ j**: un siniestro nunca baja de clase.
- MLR: π_{λ'}(j)/π_λ(j) es no decreciente en j cuando λ < λ'.
- El paper la prueba para la regla uniforme con un siniestro (T(j) = min(j + d, K)). En "Conclusions" deja abiertas (a) las reglas no uniformes y (b) más de un siniestro por período.
- **Cotejo con el paper (PDF de acceso abierto, repositorio de Corvinus, leído el 02/12/2026).**
  - El paper usa clases 1,…,K con la mejor clase arriba: sin siniestros sube una clase y con siniestro baja d ("+1/−d"). Es nuestro marco reflejado (j ↦ K − j).
  - q es la probabilidad de al menos un siniestro, y su Teorema 4 prueba la MLR para todo d ≥ 2 (d = 1 está en Ágoston–Gyetvai 2022).
  - **Ej. 6:** con N ~ Bin(2, q), una clase por siniestro y 4 clases, la MLR vale. Es consistente con nuestra conjetura (b).
  - **Ej. 7:** la MLR falla, pero con una ley de siniestros que **no** es MLR en q (P(N=0) = 0,9(1−q), P(N=1) = q, P(N=2) = 0,1(1−q)).
  - Nuestro contraejemplo (§3) es distinto: la ley es Poisson, que sí es MLR en λ. La falla viene de la regla, no de la ley de siniestros.

**Ecuaciones de corte [D].** Valen bajo la hipótesis T(j, n) ≥ j. Si T(i, n) < i, el flujo de subida a través del corte deja de ser la suma sobre i ≤ j, y la revisión del 03/12/2026 lo comprobó en un caso chico. Como sin siniestros se baja exactamente una clase, el flujo de bajada a través del corte j | j+1 es P(N=0)·π_{j+1}. Igualándolo al de subida:

  w_{j+1} = Σ_{i ≤ j} w_i · P(T(i, N) > j) / P(N = 0),  w_0 = 1,  π ∝ w.

En `exp01` se verificó contra el álgebra lineal, con diferencia 10⁻⁶⁰.

## 2. Teorema A: un solo siniestro efectivo y regla monótona arbitraria → la MLR vale [D][L]

**Teorema A.** Sea T: {0,…,K} → {0,…,K} no decreciente, con T(j) > j para j < K (cadena irreducible), y supongamos que con al menos un siniestro se va a T(j), sin importar cuántos.
- Si P(N = 0) es no creciente en λ, entonces π_λ es MLR creciente en λ. Si P(N = 0) es constante, el cociente es constante: ρ = ρ' y x ≡ 1.
- Vale para cualquier familia de leyes de siniestros, no sólo la Poisson.
- Contiene el caso uniforme de Ágoston–Papp, T(j) = min(j + d, K), y responde la extensión (a) en el marco de un siniestro.

*Prueba.*
- Sean a = P(N=0) y ρ = (1−a)/a, creciente en λ. Como T es monótona, {i ≤ j : T(i) > j} es un intervalo [L_j, j] con L_j no decreciente. Entonces w_{j+1} = ρ Σ_{i=L_j}^{j} w_i.
- Para ρ ≤ ρ' sea x_j = w_j(ρ')/w_j(ρ). Se tiene x_{j+1} = (ρ'/ρ) · (promedio de x_i en [L_j, j] con pesos w_i(ρ)).
- La ventana [L_j, j] se corre a la derecha respecto de [L_{j−1}, j−1]. El promedio ponderado de una sucesión no decreciente no baja al correr la ventana: agregar un punto a la derecha no baja el promedio, y sacar uno de la izquierda tampoco.
- Por inducción, x_{j+1} ≥ x_j. ∎

Lean: `lean/UnSiniestro.lean`, `BonusMalusA.mlr` (sin `sorry`, axiomas estándar). Cubre la recursión de pesos con ventanas [L j, j], para L monótona con L j ≤ j. La deducción de las ecuaciones de corte a partir de la cadena está sólo en papel.

[N] `exp03`: 1500 cadenas al azar (K ≤ 12) con estacionaria por álgebra lineal a 60 dígitos. La variación relativa mínima del cociente es +0,003, sin violaciones. En doble precisión aparecen falsos positivos, porque las clases altas tienen probabilidades del orden de 10⁻²⁰.

## 3. Con varios siniestros y regla no uniforme, la MLR falla [D][L]

**Contraejemplo mínimo encontrado (K = 4).** Las clases son 0,…,4.
- Sin siniestros se baja una clase.
- **Con un siniestro se sube una clase.**
- **Con dos o más se va a la clase 4.**

La regla es monótona en la clase y en el número de siniestros, y tiene una interpretación natural.
- Con E = e^λ, π ∝ (1, E−1, E²−E−λ, E³−E²−2Eλ+λ, E⁴−E³−3E²λ+2Eλ+λ²). Lean (`estacionaria`) verifica las cinco ecuaciones de balance.
- **Desarrollo:** π(4)/π(3) = w₄/w₃ = 1 − 2λ + (67/6)λ² + O(λ³), con w₃ = λ²/2 + 13λ³/6 + …. Este cociente **decrece** cerca de 0, así que la MLR falla para todo par 0 < λ < λ' suficientemente chico [D, por el desarrollo en serie].
  - Más precisamente, d/dλ(w₄/w₃) < 0 en todo λ ∈ (0; 0,15]. Por lo tanto la MLR falla para **todo** par 0 < λ < λ' ≤ 0,15 [N: grilla de paso 0,001 con mpmath, en la revisión del 03/12/2026].
- **Certificado:** con λ = 1/20 y λ' = 1/10, π_{λ'}(4)/π_λ(4) < π_{λ'}(3)/π_λ(3). Los valores son ≈ 4,633 < 4,831.
  - Lean (`mlr_falla`) lo prueba con las cotas 1 + x + x²/2 ≤ e^x ≤ 1 + x + x²/2 + (2/9)x³ de Mathlib y e^{1/10} = (e^{1/20})².
- Con K = 2 y K = 3 no se encontraron violaciones con reglas de tres columnas (`exp02`) [N].
- El contraejemplo del relevamiento (K = 7, λ = 0,18 → 0,33) se reprodujo de forma independiente a 60 dígitos (`exp01`).
- **Con la ley del propio paper [N].** La misma regla K = 4 con N ~ Bin(2, q), la ley del Ej. 6 (también MLR en q), viola la MLR en 8 de 98 pares consecutivos de q, desde q = 0,01 (revisión del 03/12/2026). El Ej. 6 del paper cumple la MLR gracias a la regla uniforme y no a la ley de siniestros: con la misma ley y nuestra regla, falla.

**Lectura.** El paper pregunta por (a) y (b). Por separado: (a) con un siniestro efectivo vale (Teorema A), y (b) con saltos uniformes vale numéricamente (§4). Combinadas, la MLR **es falsa** incluso con la regla más simple y K = 4.
- El mecanismo: la clase 4 se alimenta sobre todo de saltos dobles desde clases bajas, cuya probabilidad relativa crece como λ². En cambio, la clase 3 se alimenta de saltos simples, que crecen como λ.

## 4. Lo que queda abierto [C]

- **(b) uniforme:** T(j, n) = min(j + n·h, K) con N Poisson. 20.000 casos con K ≤ 40, h ≤ 6 y λ ∈ [0,01; 3] no muestran ninguna violación (`exp02`, punto flotante, con colas Poisson sumadas sin cancelación) [N].
  - La recursión queda w_{j+1} = Σ_{d=0}^{j} c_d(λ) w_{j−d}, con c_d = e^λ P(N ≥ ⌈(d+1)/h⌉). Es una sucesión de renovación con núcleo TP2 en (d, λ).
  - El argumento de ventanas del Teorema A no alcanza, porque los pesos cambian con la ventana.
  - **Reducción [D] + evidencia [N].** Escribamos w_j(λ) = Σ_n a_{j,n} λ^n. Si a_{j,n} ≥ 0 es TP2 en (j, n), la MLR sale por la fórmula de composición de Karlin, porque λ^n es TP2 en (n, λ).
  - En `exp04` (racionales exactos, h = 1, 2, 3, j ≤ 12, n ≤ 28), los 1008 menores 2×2 consecutivos son ≥ 0. Conjetura: a es TP2. Sería una propiedad combinatoria de composiciones con partes pesadas por colas de Poisson.
- **(a) general con varios siniestros:** caracterizar qué reglas T(j, n) preservan la MLR.

## 5. Novedad

- Según el relevamiento: una sola cita en OpenAlex (arXiv:2607.25623, que trata otro tema) y nada en arXiv sobre MLR en bonus-malus.
- La prueba del paper (Teorema 4) va por recurrencias lineales específicas de la regla +1/−d: P_{i+1} = qP_i + q(1−q)P_{i−1} + … El argumento de ventanas del Teorema A es distinto y más corto, y cubre cualquier regla monótona con un siniestro efectivo.
- El Ej. 7 del paper ya muestra que la MLR puede fallar con varios siniestros, pero con una ley de siniestros no MLR. Lo nuevo acá es que falla **con Poisson** y con una regla natural.
