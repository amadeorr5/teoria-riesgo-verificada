# Barrido de antecedentes en Zenodo (y SSRN / ResearchGate) para los resultados propios

**Fecha:** 2026-12-03. **Pedido:** coordinador. Hubo tres coincidencias previas con registros de Zenodo: He en R4 (proyecto 21) y en R31 (proyecto 29), y un registro anónimo en R8 (proyecto 28). Por eso se revisan todos los proyectos antes de que Amadeo mande algo.

## Método
1. **API pública de Zenodo** (`https://zenodo.org/api/records`, sin autenticación, consultas genéricas, sin datos personales en las URLs).
   - **Volcado completo de autores que suben en masa, 2026:**
     - Z. He: 1958 registros, del 22/09 al 03/12/2026.
     - Y. Shmalo: 361 registros.
     - "Anonymous" en 2026: los ~9000 que devuelve la API.
     - DannyExperiments y "Artificial Wasteland".
     - En cada registro se buscaron por título y resumen los autores de la fuente, los números de arXiv y las palabras clave de cada proyecto (`tok2.py`).
   - **Búsqueda por palabras clave, 2026** (`queries.txt`): 52 consultas, de 2 a 4 por proyecto, con los autores de la fuente, el nombre de la conjetura y términos técnicos.
   - **Búsqueda genérica** (`queries2.txt`): "conjecture" combinado con insurance/actuarial, risk measure, stochastic order, stochastic dominance, convex order, ruin, value-at-risk y log-concave.
2. **SSRN y ResearchGate:** las búsquedas directas devuelven **HTTP 403** sin login, así que no se pudieron consultar. Como reemplazo usé un buscador web con el nombre de la conjetura y de los autores, para 03, 06, 07, 09, 10, 11, 13, 14, 15, 22, 23 y 26. Esa búsqueda no encontró nada en SSRN ni en ResearchGate.
3. **Lectura de cada registro candidato** (resumen y, si hacía falta, el PDF).

**Límites.**
- La API indexa metadatos (título, resumen, palabras clave), no el texto de los PDF.
- Cada consulta por palabra clave muestra como mucho 50 resultados, ordenados por relevancia.
- Hay muchos otros autores que suben en masa (Schubr, Ferudun, Nowicki/"Artificial Hyperintelligence", Newton, etc.). A esos los cubren sólo las búsquedas por palabra clave, no un volcado completo.
- Un resultado negativo quiere decir "no encontrado con este método", no "no existe".

Los scripts y volcados quedaron en el scratchpad de la sesión. No se versionan porque son pesados y se regeneran.

## Resultado por proyecto

| Proyecto | ¿Coincidencia? | Registro (DOI) | Fecha | Qué cubre | Qué queda de lo nuestro |
|---|---|---|---|---|---|
| 03 Grigutis–Jankauskas / Grigutis–Petkelis / Gervė–Grigutis | no | — | — | Nada en Zenodo sobre Grigutis, Petkelis, "ultimate time survival" ni "discrete-time risk model" en 2026. | Todo: D_N = (−1)^N/Πβ_j, Conj. 1 de G–P (R3) y el corolario de Gervė–Grigutis. |
| 04 orden de credibilidad (a,b,0)/(a,b,1) | no | — | — | Sólo código de W. Zhu sobre bonus-malus y credibilidad (zenodo.23965804), sin relación. | Todo. |
| 05 pesos de San Petersburgo | no | — | — | Nada sobre Vincent ni sobre loterías de San Petersburgo (los resultados de "Petersburg" son ruido). | Todo. |
| 06 apuestas reactivas | no | — | — | He tiene dos registros de Kelly (Hsieh–Barmish; zenodo.24767014 y 24767751) y Shmalo tiene caminatas. No tratan la apuesta reactiva de Guha Roy–Peres–Qin–Zuo. | Todo. |
| 07 separación n-convexa | no | — | — | Nada sobre Su–Guan–Zou–Hu ni sobre el orden n-convexo. | Todo. |
| 08 cotas de E[X₁⋯X_d] | no | — | — | Nada sobre Blier-Wong–Chen. | Todo. |
| 09 AFPO (Niakh) | no | — | — | Nada sobre Niakh, AFPO ni el reparto de riesgos en orden convexo. | Todo. |
| 10 ruina condicionada (Lorek–Markowski) | no | — | — | Nada sobre la ruina del jugador condicionada. | Todo. |
| 11 bienestar de reaseguradores | no | — | — | Nada sobre Liang–Xia–Zou. | Todo. |
| 12 cota comonótona supermodular d = 2 | no | — | — | Shmalo, "Supermodular ordering of speeded-up Markov chains" (zenodo.24143557) responde una pregunta de Leskelä sobre otro tema. He, "Normalized comonotone maxitivity" (zenodo.24699156) también es otro tema. | Todo. |
| 13 dados cargados L¹ (Metya–Mukherjee) | no | — | — | Los resultados de "Loaded Dice" son libros y apps. | Todo. |
| 14 bonus-malus MLR | no | — | — | Código de W. Zhu (zenodo.24146500, 23965804) sobre otras preguntas de bonus-malus. Ninguno trata el MLR de las estacionarias. | Todo. |
| 15 constantes de Stein (Liu–Xia) | no | — | — | Nada. | Todo. |
| 17 Levin–Leu | no | — | — | Aassila, "Trinomial Muirhead inequalities" (zenodo.23483396), trata desigualdades de Muirhead trinomiales (Azamov), no el cociente de Levin–Leu. | Todo. |
| 20 ΛVaR con Λ no monótona | no | — | — | Nada. | Todo. |
| 21 mezclas de cuantiles | **sí (ya conocida)** | 10.5281/zenodo.24669509 (versión; concepto 24669508), Z. He | 30/11/2026 | Refuta la Conj. 9.1 de Chen–Liu–Liu–Wang, incluida (ii). Deja (i) y (iii) "unresolved". | Las versiones débiles (ii) con n ≥ 3 y (iii) que trata el proyecto 21. Sin cambios: ya estaba registrado en su README. |
| 22 Meyer / λ-SD | no | — | — | Los resultados de "Meyer" en Shmalo y otros no tienen relación. | Todo. |
| 23 ciclos de patrones (Riis–Paterson) | no | — | — | He, "Rotation strategies in the permutation Penney game" (zenodo.24668304, preguntas de Choudhury). DannyExperiments, "Flipped Penney-Ante" (zenodo.24624858, Phillips–Hildebrand) y "Random First Play in the Penney-Ante Game" (zenodo.24624856). "Artificial Wasteland", Penney con dado justo (zenodo.21943922). Ninguno trata carreras independientes con moneda sesgada ni la Pregunta 44. | Todo. |
| 24 inf-convolución contramonótona | no | — | — | Nada. | Todo. |
| 25 RVaR bajo DFR | no | — | — | Nada. | Todo. |
| 26 Poudyal | no | — | — | Nada. | Todo. |
| 28 mezclas gaussianas | **sí (ya conocida)** | 10.5281/zenodo.23284190/23284191, anónimo | 10/10/2026 | Refuta las pruebas por proyecciones con tres componentes. | Lo que ya dice el README de 28: Q1 [D] y el umbral √3. Guéant, arXiv:2610.07404 (05/10/2026), es la fuente citada en 28 y no es un registro de Zenodo. |
| 29 (R31) Pinelis Conj. 1.3 | **sí, dos registros** | 10.5281/zenodo.23717323, T. Newton; 10.5281/zenodo.24701515, Z. He | 28/10/2026; 01/12/2026 | **Newton (anterior):** refuta las dos igualdades con la uniforme, da el umbral exacto δ* = 0.5062157663 y el caso de densidades suaves; deja abierto el minimizador. **He:** refuta para todo δ y da I(δ) = δ/√12 + O(δ²). | Sólo las conjeturas numéricas C1 y C2 y el Lean. Actualicé el README de 29. |

## Hallazgos fuera de los proyectos (para el radar)
- **Anónimo, zenodo.24729341** (01/12/2026, "0.1.0-candidate"): refuta cerca de α = 1 la conjetura de Chen–Hu–Shneer–Zou (J. Appl. Probab. 2026) sobre la paradoja de diversificación para |estables|. Toca la zona de R32 (Müller) y del proyecto 05. No es ninguno de nuestros resultados, pero conviene que el radar lo sepa.
- **Anónimo, zenodo.24547383** (26/11/2026): contraejemplo a la conjetura de Hunter sobre ruidos que preservan la asimetría con respecto a la mediana (van Zwet). **He, zenodo.24666273** (30/11/2026): "Cauchy smoothing restores a strict van Zwet direction". Los dos están cerca de R32 (orden ≤_skew de van Zwet).
- **Anónimo, zenodo.24530818** (25/11/2026): la conjetura de Bernard–Müller–Oesting sobre cópulas L_p-esféricas falla.
- **Patrón.** Hay varios autores con producción masiva de este tipo de notas: Z. He (unas 30 por día desde el 22/09/2026), Shmalo, "Anonymous" con versiones "candidate", Schubr, Ferudun, Nowicki/"Artificial Hyperintelligence", Newton y DannyExperiments. **Antes de cada envío conviene repetir la búsqueda en Zenodo del nombre de la conjetura y de los autores de la fuente**, porque aparecen registros nuevos todos los días.

## Recomendación
- Ninguna de las notas en borrador (03, 04, 05, 06, 07, 08, 09, 10, 11, 12, 14, 15, 20, 22, 23, 24, 25, 26) tiene un antecedente en Zenodo encontrado con este método.
- 21, 28 y 29 ya registran sus antecedentes.
- Repetir el barrido de Zenodo inmediatamente antes de mandar cada nota, porque el volumen diario es alto.

## Proyecto 30 (R32, Müller): comparación con Zenodo (2026-12-03)

Leímos completos los PDF de los cuatro registros señalados. También buscamos en la API de Zenodo "super-Cauchy", "super Cauchy", "2411.10139", "nondiversification", "skew order", "convex transform order" e "infinite mean" AND stable, y repasamos los volcados de He, Shmalo, Anonymous y misc. Las afirmaciones del proyecto se tomaron de PRUEBA.md, PRUEBA_2.md, PRUEBA_3.md y PRUEBA_4.md.

**Hallazgo principal: hay antecedente.** G. C. de M. Paiva publicó "Total L^p-Impossibility, the Banach–Mazur Price of Time Consistency, and Controlled Spectral Fractional HJB Equations", zenodo.24467497 (v2, 23/11/2026; concepto 24418230). La v1, zenodo.24418231 del 21/11/2026, no tiene esta parte. El paper es largo y de otro tema. Su Proposición 3.6 está escondida en la sección sobre medidas de riesgo, cita a Müller (ASTIN 55:747–756, Sec. 4) y dice:
- **(a)** Da el criterio diferencial (equivalente a nuestro (6)) y prueba analíticamente que **Lévy S_{1/2}(1,1,0) es super Cauchy**. La prueba pasa a z = x^{−1/2} y estudia el signo de h′/h por tramos (0, z₀), [z₀, √3] y (√3, ∞).
- **(b)** Para todo α ∈ (0,2) y todo −1 < β₁ < β₂ ≤ 1, **S(α,β₁,0) no es ≤_skew S(α,β₂,0)**. Con α = 1, β₁ = 0 y β₂ = β: **para todo β ∈ (0,1], S₁(1,β,0) ∈ D⁻ y no es super Cauchy.** La prueba es asintótica y usa sólo la cola derecha. Si φ = F₂⁻¹∘F₁ fuera convexa con pendiente asintótica L, entonces g = φ − Lx sería no creciente. Con α = 1, el término (β₂−β₁) y^{−2} log y de la cola hace que g ~ c·log x → +∞. Con α ≠ 1 se cumple g ~ K x^{1−α}, con el signo que contradice.
- La prueba es de un solo autor, sin referato y sin código. No tiene declaración de uso de IA. La leímos pero no la verificamos línea por línea.

**Tabla por registro y afirmación.** Abreviaturas: I = implica la nuestra, S = se superpone (mismo objeto, otro enunciado), D = disjunto.

| Registro | Qué prueba | α = 24/25 (Teo. 1) | S(1,1) (Teo. 4) | Teo. 7 (todo β ∈ (0,1]) | Lévy (Prop. 2) | Teo. 6 / Teo. 8 (α ≤ 0,4867; ahora α ≤ 1/2) |
|---|---|---|---|---|---|---|
| **Paiva, zenodo.24467497 v2 (23/11/2026)** | Prop. 3.6 (a) y (b), arriba | **D**. (b) compara estables de igual α y distinto β. No compara la Cauchy con Z_α, α < 1. Nada sobre 24/25 ni un umbral α* | **I** (β = 1 en (b)) | **I** (enunciado idéntico; prueba distinta: cola derecha, término log y/y²; nuestra PRUEBA_3 usa la cola izquierda) | **I** (prueba analítica de la misma afirmación) | **D**. Sólo α = 1/2. Nada sobre α < 1/2 ni sobre el intervalo (0,4889; 1/2) |
| He, zenodo.24666273 (30/11/2026) | Suavizado Cauchy: U + sZ, con U centrada, no simétrica y con momento exponencial, es estrictamente derecha o izquierda en el sentido de van Zwet (D_H(x) = H(m+x)+H(m−x)−1) para s grande. Responde una pregunta de 24547383. | D | D | D | D | D |
| Anónimo, zenodo.24547383 v0.2.0 (26/11/2026) | Refuta la conjetura de Hunter (2026): la suma de log-cóncavas "right van Zwet" (asimetría respecto de la mediana, no el orden de transformación convexa) no lo es. Sólo una masa puntual preserva la asimetría. Caracterización de la simetría por suavizados uniformes. | D | D | D | D | D |
| Anónimo, zenodo.24729341 v0.1.0-candidate (01/12/2026) | Refuta la conjetura de Chen–Hu–Shneer–Zou (JAP 2026): Σ a_i\|X_i\| ≥_st Σ b_i\|X_i\| si a ≺ b, con X_i ~ S(α,β,0), α < 1. Falla para 0 < \|β\| < 1 y α cerca de 1 (dos cruces, certificados por intervalos en α = 0,99 y 0,98). Vale si el ángulo es ≤ π/6 (inverted concavity) y para todo β si α ≤ α^† ∈ (0,688; 3/4) (Simon). No cita a Müller ni el orden ≤_skew. | D (otro orden: ≤_st entre portafolios, \|X\| y no X) | D | D | D | D |
| Anónimo, zenodo.24530818 (25/11/2026) | Conjetura de Bernard–Müller–Oesting sobre cópulas L_p-esféricas y la diferencia media de Gini: falla para toda potencia ≠ 1. | D | D | D | D | D |
| Wang–Guo, zenodo.22866335 (21/09/2026), con Lean | Si μ ∈ D⁻, entonces μ({a})·μ((−∞,a)) = 0. La única ley discreta en D⁻ es la Dirac. Es la pregunta discreta de Müller. | D (otra pregunta de Müller) | D | D | D | D |

**24729341 frente al proyecto 05.** Son **disjuntos**. El proyecto 05 trata la San Petersburgo discreta y los pesos θ con X ≤_st Σθ_iX_i (Vincent, Obs. 6.2). 24729341 trata |estables| continuas, compara dos vectores de pesos por mayorización y usa otras herramientas: un salto grande e inverted concavity. Lo único en común es la familia D⁻ y la bibliografía de Chen–Hu–Wang–Zou.

**Otros registros de los mismos autores.** Los volcados de He (1958 registros), Shmalo (361) y Anonymous 2026 (9025) no tienen ningún registro que cite 2411.10139 ni use "super-Cauchy", "skew order" o "nondiversification". La excepción es Shmalo, zenodo.24063846 (08/11/2026). Ese registro refuta la unimodalidad a tiempo grande de μ∗S_t para estables positivas (Hasebe–Ueda), que es otro tema. Paiva tiene 4 registros en Zenodo. Sólo 24467497 toca el tema.

**Consecuencia para el proyecto 30.**
- **Lo que ya no es nuevo** (prioridad de Paiva, 23/11/2026):
  - S(1,β) no es super Cauchy para todo β ∈ (0,1], es decir, β* = 0. Incluye el caso S(1,1).
  - La no monotonía de S(1,β) en ≤_skew.
  - La prueba analítica de que Lévy es super Cauchy.
  - Por lo tanto, la segunda pregunta de Müller y la mitad S(1,β) de la primera ya están refutadas allí.
- **Lo que sigue sin antecedente encontrado:**
  - El contraejemplo en la familia positiva α < 1: Z_{24/25} y Z_{97/100} no son super Cauchy, con certificado por intervalos, y el umbral numérico α* ≈ 0,95534.
  - El resultado positivo para todo α ≤ 1/2 (Teoremas 6 y 8).
  - El contraejemplo con α = 24/25 refuta la conjetura justo donde Müller citaba experimentos a favor (α < 1), y Paiva no lo cubre.
- **Qué hacer:**
  - Citar a Paiva en la nota.
  - Presentar el Teorema 7 y la Proposición 2 como pruebas alternativas, de cola izquierda y por el criterio en y_m respectivamente.
  - Centrar la novedad en α ∈ (0,1): el contraejemplo con α = 24/25, α* y el teorema para todo α ≤ 1/2.
