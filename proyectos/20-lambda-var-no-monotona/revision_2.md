# Proyecto 20 — Revisión independiente, ronda 2

Fecha: 2026-12-03. Alcance: `CARACTERIZACION.md` (Teorema 2, Lemas A y B, Corolario 3), `lean/VarianteFinita.lean` y `nota/main.tex`.
Script: `experimentos/revision_2.py`. Usa racionales exactos, no importa código del proyecto, tarda unos 3 minutos y termina con "TODO OK".
Fuente: el TeX de arXiv:2511.00717v1, igual que en la ronda 1.

## Resumen

| Afirmación | Veredicto |
|---|---|
| Lema A (ρ sólo ve S*) | **Correcto** |
| Lema B (ρ determina S*) | **Correcto** |
| Teorema 2, 3 ⇒ 1 (w capacidad, Λ ∈ 𝓗) | **Correcto** |
| Teorema 2, 1 ⇔ 2 ⇔ 3 | **Correcto.** Sin contraejemplo en la búsqueda exhaustiva ni al azar |
| Hipótesis "inducida por downsets" | **Correcta.** (N1) es redundante; (N2) es un supuesto real y el Corolario lo pide |
| Corolario 3: fórmula de S_E | **Correcta** |
| Corolario 3: "recupera la Prop. 8" | **Correcto con salvedad:** sólo en Ω finito y bajo (N2). La nota lo dice; CARACTERIZACION l. 67 no |
| Lean: compila, axiomas | **Correcto.** Exit 0, sólo advertencias de linter; axiomas `propext`, `Classical.choice`, `Quot.sound` |
| Lean: `lvar`, `infconv` fieles a (2.1) | **Correcto** |
| Lean: `no_es_lambdaVaR` = TEOREMA §4 | **Correcto.** El enunciado es incluso más fuerte |
| nota/main.tex | **Sin errores.** Hay tres frases para ajustar (§4) |

## 1. Teorema 2 (CARACTERIZACION §2; nota §5, l. 199–240)

**Qué asume "inducida por downsets".**
- En el paper (TeX l. 355–356), un downset contiene ∅ y es cerrado por subconjuntos. Por eso **(N1) es automática**: está en el enunciado sólo como recordatorio y no daña.
- **(N2)** (Ω nunca aceptable) sí es un supuesto. Equivale a ρ(c) = c (CARACTERIZACION l. 13, nota l. 202), y es correcto.
- 𝓗 es la clase de *todas* las Λ: ℝ → (0,1), sin medibilidad ni monotonía (TeX l. 288). Por eso la Λ escalonada del paso 3 ⇒ 1 está en 𝓗.

**Lema A (l. 30–38).** Correcto.
- Hay finitos tramos [a_j, a_{j+1}), y el primero es (−∞, min X) con E = Ω.
- La igualdad inf(S ∩ [a,b)) = inf(S* ∩ [a,b)) vale también con a = −∞ y con ínfimo −∞, con el mismo argumento.
- El paso del downset a S* (E ⊆ F ⇒ S*_F ⊆ S*_E) es correcto.
- Script §1: 1000 familias al azar en Ω de 3 y 4 puntos, con 3, 5 o 7 celdas en la recta, y ρ_𝒜 = ρ_𝒜* en todos los X de prueba. 𝒜* es una familia de downsets con (N1) y (N2).

**Lema B (l. 40–42).** Correcto.
- El término x + k usa (N1), que es automática.
- "Para todo k > 0" equivale a "para k chico", porque ρ(x + k1_E) es creciente en k y ≥ x.
- Script §2: fórmula y caracterización exactas en todas las familias de §1, con k ∈ {1/1000, 1/3, 1, 5/2, 2K+3}.

**2 ⇒ 3 (l. 46–49).** Correcto.
- La familia S'_E de una ΛVaR^w con w real cualquiera puede no contener ∅, y la prueba lo trata bien: ∅ sólo aporta valores ≥ x + k.
- La deducción S'_Ω = ∅ a partir de ρ(c) = c es correcta.
- No usa la finitud de Ω (nota l. 255): x + k1_E es simple. **Correcto.**
- Script §5: 383 ΛVaR^w con w: 2^Ω → ℝ creciente (sin normalizar; w(∅) puede superar a Λ), Λ: ℝ → ℝ y ρ(c) = c. En todas, S'_Ω = ∅ y los S* leídos **sólo de ρ** (Lema B) están anidados.

**3 ⇒ 1 (l. 50–54).** Correcto.
- La cadena es finita y contiene a ℝ = S*_∅ (por N1) y a ∅ = S*_Ω (por N2), así que m ≥ 1.
- w = k/m es creciente, con w(∅) = 0 y w(Ω) = 1: es una capacidad.
- Λ toma valores en {1/(2m), 1/m, …, (m−1)/m} ⊂ (0,1), así que Λ ∈ 𝓗.
- x ∈ C_k ⟺ Λ(x) ≥ k/m, porque la cadena es decreciente.
- Script §3: en las 207 familias al azar con S* en cadena, la (w, Λ) construida reproduce ρ_𝒜 en todos los X de prueba.

**Iff por fuerza bruta, sin usar los Lemas A y B (script §4).**
- Ω de 3 puntos y 3 celdas ((−∞,0), {0}, (0,∞)): **las 18³ = 5832 familias** con (N2).
- "ρ_𝒜 coincide en 64 X de prueba con la de alguna ΛVaR^w de Λ constante por celdas" (es decir, con alguna familia de downsets totalmente ordenados por celdas) ⟺ "los S*_E son cadena".
- Hay 3903 representables y 1929 no, sin ninguna discrepancia.
- Las familias como {0} ∉ S_E y (0,∞) ⊆ S_E (S ≠ S*, pero S* en cadena) caen del lado representable, como predice el Lema A.
- **No encontré ningún ρ donde el iff falle.**

**1 ⇔ 2.** Correcto: 1 ⇒ 2 es trivial, y 2 ⇒ 3 ⇒ 1 está arriba.

**Observación para la nota.** El paper también pregunta, en la l. 369 del TeX, "whether an induced risk measure is always of the form ΛVaR^w for some Λ ∈ 𝓗 and a capacity w", y luego sólo trata familias monótonas. El Teorema 2 responde esa pregunta en Ω finito bajo (N2). La nota no lo menciona; podría citarse en la §5.

## 2. Corolario 3 (CARACTERIZACION §3; nota l. 242–256)

**¿La inf-convolución es inducida por downsets?**
- El Teorema 3 del paper (`Th:sharing`, TeX l. 514) pide ρ_i < ∞ y da la familia de downsets Ã_x.
- La Proposición 8 (`Thmain`, l. 540) la escribe con wᵢ(Aᵢ) ≤ Λᵢ(yᵢ). Pide λᵢ⁻ > 0 y wᵢ continuas, y en Ω finito la continuidad es automática.
- (N2) para Ã no es automática. El Corolario la pide y la traduce bien: no hay cubrimiento de Ω, o equivalentemente □(c) = c.

**Fórmula de S_E.**
- Es correcta: E ∈ 𝒜_x ⟺ hay E₁ ∪ … ∪ Eₙ = E con yᵢ ∈ L^i_{wᵢ(Eᵢ)} y Σyᵢ = x. Alcanza con que la unión sea E, y no ⊇ E, porque la familia es un downset.
- Script §6: 180 pares (w₁, w₂, Λ₁, Λ₂) en Ω de 3 puntos, con Λᵢ libres, crecientes o decrecientes. La fórmula de Minkowski coincide con la pertenencia directa, buscando y₁ en una grilla de paso 1/8 que alcanza para extremos enteros.

**"Recupera la Prop. 8 para Λᵢ monótonas".**
- Correcto en Ω finito bajo (N2).
- Script §6: 84 casos crecientes o decrecientes con (N2), todos con S* en cadena.
- En el caso creciente la Λ construida es además creciente, porque la cadena es de semirrectas [t,∞) crecientes en t. Así se recupera también Λ ∈ 𝓗_I.
- Salvedades:
  - (a) La Prop. 8 vale en Ω general y sin (N2). En ese caso su Λ puede valer 1 (𝓗_I*, TeX l. 374 y 549), y el Corolario no lo cubre. La nota (l. 255) lo dice bien. **CARACTERIZACION l. 67** dice sólo "se recupera la Proposición 8 … en este caso": falta el calificativo "en Ω finito y cuando Ω no es aceptable".
  - (b) "Cada L^i_u es una semirrecta" (CARACTERIZACION l. 67, nota l. 83 y 255) olvida los casos ∅ (u > λᵢ⁺) y ℝ (u = 0, es decir Eᵢ = ∅). No cambia nada, porque ∅ y ℝ están en toda cadena de semirrectas.

**Hecho estructural que conviene anotar.**
- Como L^i_0 = ℝ, todo E que algún agente acepta solo a algún nivel tiene S_E = ℝ en la inf-convolución: el otro agente toma ∅ y su nivel queda libre.
- Por eso la falta de cadena exige eventos que sólo se aceptan *repartidos*, y al azar es rara. En 400 pares al azar en Ω de 4 puntos con 11 celdas, 288 cumplen (N2) y ninguno falla la cadena. Lo mismo pasa con Λᵢ libres en Ω de 3 puntos: 47 de 47.
- El ejemplo del proyecto lo logra a propósito, con w = 1 en los pares. Script §7: los singletons tienen S = ℝ.

**Ejemplo de 4 puntos** (CARACTERIZACION l. 69, nota l. 188, script §7).
- S_A = [0,2] ∪ [10,12] ∪ [100,102] y S_B = [0,2] ∪ [10,12] ∪ [20,22], recalculados.
- S* = S, y no están anidados. Ω nunca es aceptable. **Correcto.**

## 3. Lean (`lean/VarianteFinita.lean`)

- `lake env lean proyectos/20-lambda-var-no-monotona/lean/VarianteFinita.lean` desde la raíz: **exit 0**.
- Advertencias: sólo de linter, ninguna de `sorry`.
  - `if_pos` deprecado en l. 277 y 301.
  - `<;>` innecesario en l. 315 y 326.
  - Tácticas nunca ejecutadas en l. 343 y 347: la rama `first | … | skip`.
- `#print axioms` de `no_es_lambdaVaR`, `w_capacidad`, `Λ_en_01` y `Λ_ge` da `[propext, Classical.choice, Quot.sound]`. `decide +kernel` no agrega `Lean.ofReduceBool`.
- **`lvar` (l. 28) es fiel a (2.1).**
  - `sInf` en `EReal` de la imagen de {x ∈ ℝ : w({ω : x < X ω}) ≤ Λ x}: la cola es estricta {X > x}, con ≤ y el ínfimo sobre ℝ.
  - El ínfimo de ∅ es ⊤ = +∞, como en el paper. El de un conjunto no acotado es ⊥, que el paper escribe −∞.
- **`infconv` (l. 32) es fiel.**
  - Es el ínfimo sobre todas las X₁: Ω → ℝ de ρ₁(X₁) + ρ₂(X − X₁), sin restricción de comonotonía, igual que (ρ₁□ρ₂)(X) = inf{ρ₁(X₁) + ρ₂(X₂) : X₁ + X₂ = X}.
  - La convención de `EReal` ⊥ + ⊤ = ⊥ no interviene: `acept_nonempty` da ρ < ⊤, y `le_add_of_forall` prueba finitud antes de sumar.
- `ρ = lvar w Λ` con la w y la Λ de TEOREMA §4.
  - Que w es capacidad y que Λ ∈ [1/10, 1/2] ⊂ (0,1) está probado.
  - Ω = `Fin 4` con todas las X: Ω → ℝ, es decir todas las variables en 2^Ω.
- **`no_es_lambdaVaR` (l. 353) dice lo que TEOREMA §4 y la nota (Teo. 4.1) afirman, y algo más.**
  - Su enunciado es: no existen Λ': ℝ → ℝ y w' creciente (sin normalizar) con infconv ρ ρ = lvar w' Λ' para toda X.
  - Las capacidades con Λ' ∈ [0,1] o en 𝓗 son un caso particular.
  - La prueba sigue los pasos 1 a 5 del papel: cotas ≥ 21 y ≥ 101 por cubrimiento, ≤ 20,5 y ≤ 100,5 por asignaciones explícitas.
- Lo que Lean **no** cubre: el Teorema continuo, el Teorema 2, el Corolario y la forma ΛVaR^{+,w} en la versión finita. La nota lo dice (l. 259), y el Teorema 4.1 de la nota sólo afirma la forma inf. Coherente.

## 4. nota/main.tex: afirmaciones más fuertes que lo probado o revisado

No encontré ninguna afirmación matemática falsa. Hay tres frases para ajustar:

1. **l. 176**, Prop. 3.4(3): "The internal review recomputed the four values for every choice of open, closed and half-open intervals".
   - La ronda 1 recalculó con las **cuatro convenciones uniformes**: todos cerrados, abiertos, [ ) o ( ].
   - Las combinaciones mixtas, una convención por intervalo, se siguen por un argumento de sándwich:
     - Los S_E crecen con la versión cerrada. Las cotas inferiores (S_A ∩ [10,5; 11) = ∅ y S_B ∩ [100,5; 101) = ∅) valen ya para la versión cerrada, así que valen para todas.
     - Las cotas superiores usan niveles interiores (1/2, 100 + δ, 10 + δ), con ínfimo 100,5 o 10,5.
   - Sugerencia: "for each of the four uniform conventions; mixed choices follow because …".
2. **l. 44**, recuadro: "Theorem 5.3 and Corollary 5.4 were not part of that review".
   - Ya lo son: esta ronda 2 revisó el Teorema 5.3, el Corolario 5.4, los Lemas 5.1–5.2 y el archivo Lean.
   - Conviene actualizar el recuadro.
3. **l. 83 y 255**: "every L^i_u is a half-line" debería decir "a half-line, ∅ or ℝ" (§2(b)).
   - Además, l. 255 está bien calificada ("finite-space case … when Ω is never acceptable"), pero CARACTERIZACION l. 67 no (§2(a)).

**Otros puntos revisados y correctos:**
- El resumen. Theorem 1.1 y su "for any Λ: ℝ → [0,1]".
- Las citas textuales de Liu–Schied: TeX l. 552 y 776, palabra por palabra.
- La numeración Prop. 8 / Teorema 3.
- La lectura de LTW §3.1, presentada como lectura y no como respuesta literal.
- El comentario de l. 193 sobre capacidades maxitivas. Con w idénticas maxitivas, todo S_E ∈ {∅, ℝ}, así que hay cadena.
- La descripción de Lean (l. 195).
- Autoría: Amadeo Rodríguez Ribas, FCE-UBA, ORCID 0009-0006-9363-9605.
- La "AI use declaration" (l. 261–262): la IA facilitó la investigación y el paso a Lean y no es autora, conforme a CLAUDE.md. "DRAFT" está visible.

## 5. Qué no revisé

- La novedad del Teorema 2: no hice búsqueda bibliográfica nueva en esta ronda.
- El caso Ω infinito y el caso sin (N2), que CARACTERIZACION §4 deja abiertos y la nota (l. 255) declara abiertos.
