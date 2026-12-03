# Revisión 3 — Proyecto 20: `CARACTERIZACION_GENERAL.md` (Ω general)

Fecha: 2026-12-03. Revisión del trabajo de Amadeo Rodríguez Ribas (ORCID 0009-0006-9363-9605).

Alcance: sólo `CARACTERIZACION_GENERAL.md`. El caso finito (`CARACTERIZACION.md`) lo revisa otro revisor en `revision_2.md`, así que acá no lo toco salvo para ver que el Teorema 5 lo recupera.

Script propio: `experimentos/revision_3.py`, con salida en `experimentos/revision_3_salida.txt` ("RESULTADO: TODO OK"). Las líneas citadas son las de `CARACTERIZACION_GENERAL.md`.

## Resumen

**Los tres resultados son correctos como [D].**
- El Lema A' vale con Ω general y usa sólo la propiedad de downset.
- La Proposición 4 es un contraejemplo válido: el anidamiento no alcanza.
- El Teorema 5 es correcto en sus dos direcciones. Revisé el paso 1 (inyección en 𝒟×ℚ), el paso 2 (huecos), el paso 3 (Λ ∈ 𝓗) y el paso 4 (conjuntos de nivel regularizados) línea por línea.

Intenté romper la suficiencia con cadenas del tipo de ℝ, de ℚ, de Cantor y con un corte de tipo I, y no encontré fallas. En dos de ellas corrí la construcción en código.

Hay observaciones menores (M1–M5): faltan detalles y sobra una frase. Ninguna afecta los enunciados.

## (1) Lema A' (l. 20–26) — **correcto**

- **ρ_{𝒜*} ≤ ρ_𝒜.** Vale porque 𝒜_x ⊆ 𝒜*_x: el conjunto factible crece.
- **ρ_𝒜 ≤ ρ_{𝒜*}.** Sea x factible para 𝒜*, es decir x ∈ S*_{E_x} con E_x = {X > x}. Hay un y ∈ S_{E_x} ∩ [x, x+ε). Como {X > y} ⊆ E_x ∈ 𝒜_y y 𝒜_y es downset, {X > y} ∈ 𝒜_y. Entonces ρ_𝒜(X) ≤ y < x + ε.
- **Lo que se usa.** Sólo la propiedad de downset y la monotonía de x ↦ {X > x}, sin hipótesis sobre los valores de X. La observación de la l. 26 es correcta.
- **Comprobación.** Verifiqué en una grilla que S ⊆ S*, que (S*)* = S* (también a mano: si y ∈ S* ∩ [x, x+ε), hay puntos de S en [y, x+ε)), y que S* es monótono.
- **Lema B' (l. 28).** Es correcto. Lo comprobé en una grilla con un S que tiene un punto aislado y un extremo abierto.
- **M1.** Para aplicar el Lema B' a la familia de una ΛVaR^w con w no monótona (l. 49), hace falta, además de S'_Ω = ∅, que S'*_∅ = ℝ. Las dos cosas salen de ρ(c) = c: el ínfimo de S'_∅ ∩ [c, ∞) es c para todo c. `CARACTERIZACION.md` lo dice entre paréntesis; acá conviene escribirlo, porque la Proposición 4 y el 2 ⇒ 3 admiten w arbitraria.

## (2) Proposición 4 (l. 32–55) — **correcto**

| Afirmación | Veredicto |
|---|---|
| E ⊆ F ⇒ r(E) ≤ r(F) en orden lexicográfico | **Correcto.** Si m(E) = m(F), entonces 0 ∈ E implica 0 ∈ F. Lo comprobé en 3000 pares E ⊆ F de uniones finitas de intervalos con extremos racionales, con y sin el 0. |
| Los 𝒜_x son downsets | **Correcto.** S es estrictamente decreciente en el rango: (−∞,a(s)] ⊋ (−∞,a(s)) ⊋ (−∞,a(s')] si s < s', y a es estrictamente decreciente (comprobado). |
| (N1) y (N2) | **Correcto.** r(∅) = (0,0) da S = (−∞, +∞] ∩ ℝ = ℝ. r(Ω) = (1,1) da S = (−∞, −∞) = ∅. Los casos de borde s ∈ {0,1} leen bien con a(0) = +∞ y a(1) = −∞. |
| Regular por derecha y totalmente ordenada | **Correcto.** En (−∞,a) el punto a no está en S*, porque [a, a+ε) no corta a S. En (−∞,a] sí. La cadena es la de las semirrectas (−∞,a(s)] y (−∞,a(s)). |
| S*_F ⊊ S*_E ⟹ w(E) < w(F), para Λ arbitraria | **Correcto.** Sea S'_E = {x : w(E) ≤ Λ(x)}. Si w(F) ≤ w(E), entonces S'_E ⊆ S'_F para **cualquier** Λ, porque son conjuntos de nivel superior de una misma función. Regularizar preserva la inclusión, y por el Lema B' en las dos familias, S*_E ⊆ S*_F. El contrarrecíproco da lo pedido. No se usa nada sobre Λ ni la monotonía de w (con la salvedad de M1 sobre S'*_∅). |
| Infinitos intervalos disjuntos | **Correcto.** E_s = (0,s] tiene rango (s,0) y F_s = [0,s) tiene rango (s,1). Para s < s', w(E_s) < w(F_s) < w(E_{s'}), así que los intervalos (w(E_s), w(F_s)) son abiertos, no vacíos y disjuntos dos a dos. Son incontables, y cada uno contiene un racional distinto. |

Es un contraejemplo limpio: la cadena es la recta lexicográfica ℝ × {0,1}, que no es representable en ℝ. La observación de la l. 55 (que es una ΛVaR con w = r a valores lexicográficos) es correcta.

## (3) Teorema 5 (l. 57–124)

| Afirmación | Veredicto |
|---|---|
| **Necesidad (2 ⇒ 3)**, l. 66–68 | **Correcto.** S*_E = S'*_E son conjuntos de nivel de Λ regularizados, así que forman una cadena. φ(C) := w(E_C) está bien definida por elección de representante. Es estrictamente decreciente porque C ⊊ C' ⇒ w(E_{C'}) < w(E_C), con cualquier elección, por la Proposición 4. |
| **Reformulación de Cantor–Debreu**, l. 59 | **Correcta.** Es el teorema de representación de Debreu (1954; ver Bridges–Mehta 1995, cap. 1): un orden total es representable por una función real estrictamente monótona si y sólo si tiene un subconjunto numerable 𝒟 tal que C ⊊ C' ⇒ ∃ D ∈ 𝒟 con C ⊆ D ⊆ C', con desigualdades débiles. Las desigualdades débiles son esenciales: obligan a 𝒟 a tener un extremo de cada salto, y en la recta lexicográfica de la Proposición 4 hay incontables saltos. **M2:** conviene citar la fuente. |
| **Paso 1** (tipo I numerable), l. 76–83 | **Correcto.** T no depende de φ. Aislante en 𝒟: como U_x no tiene mínimo, hay D₁ ∈ U_x con D₁ ⊊ D_x; la densidad da un D ∈ 𝒟 con D₁ ⊆ D ⊆ D_x, que contiene a x y aísla, porque está contenido en D_x. Inyectividad: si C₀' ⊊ C₀ comparten (D, r), con testigos x' y x, entonces x ≠ x', porque C₀ = máx V_x determina C₀. Si x < x', entonces x' ∈ D ∩ (x, r) ⊆ D ∩ (x, x+δ) = ∅; el caso simétrico es igual. **M3:** la frase "x' ∈ C₀ ⊊ D" (l. 81) es cierta (x' está en todo conjunto ⊋ C₀'), pero no se usa. Basta que x, x' ∈ D. |
| **Paso 2** (huecos), l. 85–91 | **Correcto.** Los términos agregados son no crecientes en la inclusión, así que φ₁ sigue siendo estrictamente decreciente. El hueco funciona así: si D ⊋ C₀^k y D ⊆ C₀^j, entonces C₀^k ⊆ C₀^j, así que todo término que cuenta en D cuenta en C₀^k, y el término k sólo cuenta en C₀^k. Se obtiene m₀ ≥ 1/(φ₁(∅) − φ₁(ℝ)) > 0. Los puntos problemáticos para φ₂ no pueden ser de tipo I: si x es candidato de tipo I, C₀ ∈ T y λ₂(x) ≤ φ₂(C₀) − hueco. **M4:** "componiendo con arctan si hace falta" sobra: φ ya es acotada, porque ℝ y ∅ están en 𝒞 y son el mínimo y el máximo de φ. |
| **Paso 3**: w capacidad y Λ ∈ 𝓗 | **Correcto.** w(∅) = φ₂(S*_∅) = φ₂(ℝ) = 0 y w(Ω) = φ₂(∅) = 1, y w es creciente. Para Λ < 1 revisé los cuatro casos. En particular, si x es problemático, λ(x) = φ₂(C₀) con C₀ ≠ ℝ, así que λ(x) ≥ m₀ > m₀/2, y Λ(x) = máx(λ − h, m₀/2) < λ ≤ 1. El piso da Λ ≥ m₀/2 > 0. Así **Λ: ℝ → (0,1)**, que es 𝓗. 𝓗 no pide medibilidad, así que no hace falta discutirla. |
| **Paso 4**: S'_C ⊆ C | **Correcto.** Los cuatro casos más el piso: m₀/2 < φ₂(C) porque C ≠ ℝ. |
| **Paso 4**: C ⊆ S'*_C en puntos de tipo II | **Correcto.** D'' ⊆ D ⊆ D' con D ∈ 𝒟 ∩ U_x. Tipo II significa que todo D ∈ U_x corta (x, x+δ). D ∩ (x, x+1/n) es abierto relativo y no vacío en D, así que corta a Z_D. Los z_n se pueden tomar distintos, sus índices tienden a ∞ y h(z_n) → 0. Además Λ(z_n) ≥ φ₂(D') − h(z_n) > φ₂(C), tanto si z_n es problemático como si no. |
| **Paso 4**: S'*_C ⊆ C y conclusión | **Correcto.** Usa que cada C ∈ 𝒞 es regular por derecha, por la idempotencia de S*. La familia 𝒜' de ΛVaR^w es un downset porque w es monótona, y 𝒜'* = 𝒜*. Por el Lema A', ρ_𝒜 = ΛVaR^w. |
| **Ω finito ⇒ Teorema 2**, l. 128 | **Correcto.** Toda cadena finita es representable. La condición 3 del Teorema 2 (cadena) coincide con (Inm). El ítem 2 del Teorema 5 (w arbitraria) es un poco más general que el del Teorema 2 (w creciente), y lo implica. |

### Intento de romper la suficiencia

- **Cadena del tipo de ℝ:** C_t = (−∞, −t), con t ∈ ℝ, más ℝ y ∅.
  - Todo punto es problemático de tipo II; es el ejemplo de la l. 124.
  - Corrí la construcción completa: φ₂ = (σ(t)+1)/2, m₀ = ½ y Z = racionales con denominador ≤ 60, enumerados.
  - En 5 cortes × 181 puntos racionales: x ∉ C_t ⇒ Λ(x) < φ₂(C_t), y x ∈ C_t ⇒ hay z ∈ Z ∩ (x, x+ε) con Λ(z) ≥ φ₂(C_t). Λ toma valores en (0,1).
  - Con Λ = λ fallaría, como dice el texto.
  - (Una primera corrida con ε = 1/100 falló sólo por truncar Z: en Z hay huecos de 1/60 cerca de los enteros. Con ε = 1/40 pasa. No es un problema de la prueba.)
- **Cadena del tipo de ℚ:** C_q = (−∞, −q), con q ∈ ℚ.
  - Si x es irracional, ni U_x tiene mínimo ni V_x tiene máximo, así que Λ = λ y el caso "V_x sin máximo" del paso 4 lo cubre.
  - Si x = −q, x es problemático de tipo II, y lo cubre la Λ tipo Thomae.
  - 𝒟 = 𝒞 es numerable. No hay falla.
- **Cantor con huecos:** C_t = (−∞, −t] o (−∞, −t), con t ∈ K (el conjunto de Cantor).
  - En la versión cerrada U_x siempre tiene mínimo (K es cerrado), así que no hay puntos problemáticos.
  - En la versión abierta, los puntos −t con t extremo izquierdo de un hueco y límite por izquierda en K son problemáticos de tipo II.
  - Los saltos de la cadena son numerables (uno por hueco), así que 𝒟 existe.
  - La construcción cubre los dos casos.
- **Corte de tipo I** (el caso que justifica el paso 2): D_n = (−∞,0] ∪ [1, 1+1/n], C₀ = (−∞,0), más ℝ y ∅, con φ(D_n) = −1/n y φ(C₀) = 0.
  - **Sin hueco no hay Λ posible.** D_n aísla al 0 por derecha y S'_{D_n} ⊆ D_n, así que hace falta Λ(0) ≥ φ(D_n) para todo n. Eso da Λ(0) ≥ sup φ(D_n) = φ(C₀), y entonces 0 ∈ S'_{C₀} ⊆ S'*_{C₀} = C₀, lo que contradice 0 ∉ C₀.
  - **Con el hueco del paso 2** (T = {C₀}), corrí la construcción. Hueco: 0,111. En toda una grilla, que incluye los puntos 1 + 1/m, para C ∈ {ℝ, D₁, D₂, D₅, D₃₇, D₁₅₀, C₀, ∅}: x ∉ C ⇒ Λ(x) < φ₂(C), y x ∈ C ⇒ x ∈ S'_C, salvo x = 1. Ese punto es problemático de tipo II, y lo alcanzan los puntos 1 + 1/m ↓ 1, que están en S'_{D_n}.
- **Cadena no representable** (Proposición 4): el teorema la excluye por la necesidad.

No encontré falla.

## (4) Observaciones

- **M1 (l. 49).** Escribir que ρ(c) = c da también S'*_∅ = ℝ, y que el Lema B' lo necesita cuando w no es monótona.
- **M2 (l. 59).** Citar el teorema de Debreu (1954), por ejemplo vía Bridges–Mehta, *Representations of Preference Orderings* (1995), y aclarar que las desigualdades son débiles.
- **M3 (l. 81).** La frase "x' ∈ C₀ ⊊ D" no se usa: basta que x, x' ∈ D.
- **M4 (l. 90).** φ ya es acotada, porque ℝ y ∅ están en 𝒞. El arctan sobra.
- **M5 (l. 129, inf-convolución).** El "⟺" para Ω general presupone que la representación de la Proposición 8 de Liu–Schied como ρ_𝒜 vale en ese Ω, con sus hipótesis de continuidad de las capacidades. En `CARACTERIZACION.md` eso sólo se comprobó para Ω finito. Conviene decirlo explícitamente o rotularlo. No forma parte de lo pedido en esta revisión.

## Veredicto

- **Lema A':** correcto [D].
- **Proposición 4:** correcta [D].
- **Teorema 5:** correcto [D], en las dos direcciones, incluidos la reformulación de Debreu y la recuperación del Teorema 2.

Las observaciones M1–M5 son de redacción y no cambian ningún enunciado.
