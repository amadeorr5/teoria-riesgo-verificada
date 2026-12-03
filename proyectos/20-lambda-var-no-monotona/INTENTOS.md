# Intentos — Proyecto 20 (R19: inf-convolución de ΛVaR con Λ no monótona)

## Intento 1 (2026-12-03): elección del problema y contraejemplo
- **Por qué R19 y no las otras opciones.** El coordinador ofreció tres caminos.
  - **(b) Proyecto 07 con n impar ≥ 5.** El Teorema 4 descarta certificados de Farkas del tipo usado. Los "toques" del Lema 5′ resultaron artefactos de grilla (intento 8 del 07). Una prueba positiva exige controlar el cono de funciones d-monótonas con cotas uniformes en M. Las chances de cerrarlo en una sesión son bajas.
  - **(a) Proyecto 08.** No es maquinaria mía (lo llevó otro prover) y sus bordes (σ = −2, |θᵢ| = 1) son casos residuales.
  - **(c) Un ítem nuevo del PLAN.** R4, R6, R11 y R18 los está mirando otro prover. R12 está descartado, R8 probablemente ya refutado (Zenodo), R20 tiene competencia anunciada y R17 está lejos del núcleo actuarial.
  - R19 es una pregunta de sí o no, explícita en la conclusión del paper. Tiene estructura finita (conjuntos y niveles) y un mecanismo candidato claro: los conjuntos de nivel de una sola Λ están anidados, pero las sumas de Minkowski de conjuntos de nivel de Λ no monótonas no tienen por qué estarlo.
- **Qué se hizo.**
  - Leí la fuente TeX de arXiv:2511.00717v1: definiciones, Teorema 3 (downsets), Proposición 8 y §7. También Liu–Tsanakas–Wei (versión publicada en City Research Online), donde §3.1 deja abierto el caso de creencias heterogéneas generales.
  - Armé el ejemplo de `TEOREMA.md`: dos agentes con Λ escalonadas (jorobas en [0,1], [10,11] y [100,101]) y probabilidades constantes por celdas.
- **Resultado.**
  - **Teorema 1 [D]:** la inf-convolución no es ΛVaR^w para ninguna (Λ, w). La prueba es directa desde las definiciones (Lemas 1–3) y no usa la fórmula del paper.
  - `exp01` [N] verifica en fracciones exactas:
    - los costos c_E(u) y la tabla de niveles que cubren A, B y Ω;
    - las asignaciones de las cotas superiores;
    - una búsqueda al azar de asignaciones, que no baja de las cotas inferiores probadas.
  - Variante finita con agentes idénticos (capacidad no subaditiva) en TEOREMA §4.
- **Decisión.** Pedir revisión independiente y, después, formalizar la variante finita en Lean.

## Intento 2 (2026-12-03): caracterización (¿alcanza el anidamiento?)
- **Idea.** El anidamiento crudo de los S_E no puede ser necesario, porque ρ no ve los puntos aislados de S_E que no se acumulan por derecha. Hay que pasar al regularizado S*_E = {x : S_E ∩ [x, x+ε) ≠ ∅ ∀ε}. Con eso:
  - ρ sólo depende de S* (Lema A, tramos constantes de {X > x});
  - ρ determina S* a través de los riesgos x + k·1_E (Lema B, si Ω nunca es aceptable).
- **Resultado.** `CARACTERIZACION.md`, Teorema 2 [D]: con Ω finito y Ω nunca aceptable (equivale a ρ(c) = c), la medida inducida es una ΛVaR^w si y sólo si los S*_E están totalmente ordenados. La construcción de (w, Λ) usa la cadena finita de los S*_E.
  - Corolario 3: con S_E = ⋃ (L¹_{w₁(E₁)} + ⋯ + Lⁿ_{wₙ(Eₙ)}), se obtiene un iff para la inf-convolución.
  - Con Λᵢ monótonas en el mismo sentido se recupera la Proposición 8 de Liu–Schied (las semirrectas están anidadas).
- **Límites.**
  - Con Ω infinito sólo está probada la necesidad. La suficiencia requiere encajar la cadena en [0,1] alcanzando los supremos, y aproximar X general por X simples.
  - Sin (N2), la parte por encima de inf S_Ω no es observable y la condición cambia.
- **Decisión.** No se tocó TEOREMA.md (está en revisión). La caracterización va en un archivo aparte.

## Intento 3 (2026-12-03): Lean de la variante finita y arreglos de la revisión
- `lean/VarianteFinita.lean` compila sin `sorry`. `#print axioms` da sólo los tres axiomas estándar.
  - Problemas resueltos: `decide` no reduce la aritmética de ℚ, así que la capacidad pasó a ℕ/10; `mod_cast` con la coerción a EReal escrita como lambda; `card_insert_of_notMem`; `push Not`.
- Arreglos pedidos en `revision.md`:
  - Numeración global de arXiv v1: Proposición 8 y Teorema 3.
  - Cita de la frase posterior a la Proposición 8.
  - Refuerzos del Teorema 1: las cotas son igualdades (11, 101, 100,5, 10,5), y tampoco es ΛVaR^{+,w}, ni con desigualdad estricta ni con {X ≥ x}.
  - Matiz sobre Liu–Tsanakas–Wei: "respuesta negativa en la lectura de Liu–Schied".

## Intento 4 (2026-12-03): Ω infinito en la caracterización (opción a)
- **Elección.** La opción (a) es la continuación directa, con ideas ya armadas. El resultado esperable era binario: alcanza o no alcanza el anidamiento. La opción (b) pedía empezar de cero con otro problema.
- **Resultado** (`CARACTERIZACION_GENERAL.md`):
  - **No alcanza** (Proposición 4 [D]). En Ω = [0,1), un rango lexicográfico (Lebesgue, ¿contiene 0?) produce los S*_E = (−∞, a] y (−∞, a) para todo a. Es una cadena con incontables saltos, que no se sumerge en ℝ, así que no es ΛVaR^w.
  - **Iff correcto** (Teorema 5 [D]): cadena + inmersión en ℝ. Los cortes "aislados por derecha" (tipo I) son numerables y se les abre un hueco. En los de tipo II se usa una Λ tipo Thomae, con h(z_k) = 1/k sobre un conjunto numerable denso por partes.
  - El Lema A vale en Ω general por la propiedad de downset, sin argumento por tramos.
- **Abierto [C].** ¿La inmersión es automática para las inf-convoluciones de la Proposición 8?

## Intento 5 (2026-12-03): ¿la inmersión es automática para la inf-convolución?
- **Idea.** Una Λ₂ decreciente salvo una muesca en un punto y₀ hace que el supremo de L²_v deje de alcanzarse sólo en v₀ = −y₀, mientras el extremo −v sigue siendo estrictamente monótono. Con creencias heterogéneas, el reparto óptimo es único y permite intercambiar r (agente 1) por v (agente 2) con la misma suma. Así, en cada nivel a de un intervalo, un evento da (−∞, a] y otro (−∞, a).
- **Resultado.** `INMERSION_INFCONV.md`, Teorema 6 [D]: la respuesta es no. Todos los S_E son semirrectas anidadas y aun así ρ no es ΛVaR^w.
- La prueba es directa con los riesgos de prueba, sin pasar por el Teorema 5.

- Chequeo numérico del Teorema 6 (`experimentos/exp02_teorema6.py`, enteros exactos, repartos enumerados sin usar la mochila) [N]: en a = −0,475 y a = −0,5, C_a es aceptable en a y O_a no; ninguno en a + 1/800; ρ(a + k·1_{O_a}) = a + k y ρ(a + k·1_{C_a}) = a; Ω nunca aceptable. Control sin la muesca: O_a sí es aceptable en a.
- Revisiones 2 y 3 aplicadas en los archivos ya revisados (CARACTERIZACION, CARACTERIZACION_GENERAL M1–M5, TEOREMA §4, limpieza de linter del Lean, que sigue sin `sorry` y con los axiomas estándar). Los arreglos de redacción de la nota quedan para la pasada única, cuando vuelva la revisión del Teorema 6.
