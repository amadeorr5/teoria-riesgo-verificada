# 20 — Caracterización: cuándo una medida inducida por downsets es una ΛVaR^w

Autor: Amadeo Rodríguez Ribas (FCE-UBA, ORCID 0009-0006-9363-9605). La IA se usó para explorar ideas y para la formalización.
Fecha: 2026-12-03. Rótulos: **[D]** demostrado en papel, **[N]** numérico, **[L]** Lean, **[C]** conjetura.

## 1. Marco

- Sea Ω **finito** con 𝓕 = 2^Ω.
- Una familia {𝒜_x}_{x∈ℝ} de *downsets* de 2^Ω induce ρ_𝒜(X) = inf{x : {X > x} ∈ 𝒜_x} (Liu–Schied, Teorema 3 de arXiv v1).
- Suponemos:
  - **(N1)** ∅ ∈ 𝒜_x para todo x;
  - **(N2)** Ω ∉ 𝒜_x para todo x.
- (N2) equivale a ρ_𝒜(c) = c para toda constante c. En efecto, ρ_𝒜(c) = inf({x < c : Ω ∈ 𝒜_x} ∪ {c}).
- Para ΛVaR^w con Λ ∈ 𝓗 (valores < 1 = w(Ω)), (N1) y (N2) valen automáticamente.

**Conjuntos de aceptación.** Para E ⊆ Ω sea S_E = {x : E ∈ 𝒜_x}. Su **regularizado por derecha** es
S*_E = {x : S_E ∩ [x, x+ε) ≠ ∅ para todo ε > 0}.
- S_E ⊆ S*_E.
- E ⊆ F implica S_F ⊆ S_E, y entonces S*_F ⊆ S*_E.
- Por (N1) y (N2), S*_∅ = ℝ y S*_Ω = ∅.
- Para ΛVaR^w, S_E = {x : w(E) ≤ Λ(x)} es un conjunto de nivel superior de una sola función. Por eso los S_E, y también los S*_E, están **anidados**.

## 2. Teorema 2 [D]

Bajo (N1) y (N2), con Ω finito, son equivalentes:
1. ρ_𝒜 = ΛVaR^w para alguna capacidad w y alguna Λ ∈ 𝓗 (valores en (0,1)).
2. ρ_𝒜 = ΛVaR^w para alguna w: 2^Ω → ℝ creciente y alguna Λ: ℝ → ℝ.
3. La familia {S*_E : E ⊆ Ω} está totalmente ordenada por inclusión.

**Lema A (ρ sólo ve S\*).** ρ_𝒜 = ρ_{𝒜*}, donde 𝒜*_x = {E : x ∈ S*_E}. Además 𝒜* es una familia de downsets que cumple (N1) y (N2).

*Prueba.*
- Para X: Ω → ℝ, la función x ↦ {X > x} es constante en cada tramo [a_j, a_{j+1}) entre valores consecutivos de X. Hay finitos tramos, porque Ω es finito. Vale {X > x} = Ω para x < min X y = ∅ para x ≥ max X.
- Así ρ_𝒜(X) es el mínimo, sobre los tramos, de inf(S_{E_j} ∩ [a_j, a_{j+1})).
- Para un intervalo semiabierto [a,b) y cualquier S ⊆ ℝ vale inf(S ∩ [a,b)) = inf(S* ∩ [a,b)):
  - el ínfimo m de S ∩ [a,b), si es finito, pertenece a S*, y S ⊆ S*;
  - si y ∈ S* ∩ [a,b), hay puntos de S en [y, y+ε) ⊆ [a,b) para ε chico.
- La propiedad de downset pasa a S* por la monotonía de E ↦ S_E. □

**Lema B (ρ determina S\*).** Bajo (N2), para E ⊆ Ω, x ∈ ℝ y k > 0: ρ_𝒜(x + k·1_E) = min(inf(S_E ∩ [x, x+k)), x + k). Por lo tanto x ∈ S*_E si y sólo si ρ_𝒜(x + k·1_E) = x para todo k > 0.

*Prueba.* {x + k1_E > t} vale Ω para t < x, que no es aceptable por (N2); vale E para t ∈ [x, x+k), y ∅ para t ≥ x + k. □

*Prueba del Teorema 2.*
- **1 ⇒ 2.** Es trivial.
- **2 ⇒ 3.** Supongamos que ρ_𝒜 = ΛVaR^w, con familia S'_E = {x : w(E) ≤ Λ(x)}.
  - Por (N2), ρ_𝒜(c) = c para toda c. Si hubiera x₀ ∈ S'_Ω, para c > x₀ sería ΛVaR^w(c) ≤ x₀ < c. Entonces S'_Ω = ∅, es decir, la familia de ΛVaR^w también cumple (N2). (S'_∅ puede no ser ℝ si w(∅) > Λ en algún punto, pero el Lema B sólo usa que los puntos t ≥ x + k aportan valores ≥ x + k.)
  - Por el Lema B, aplicado a las dos familias, S*_E = S'*_E para todo E.
  - Los S'_E son conjuntos de nivel superior de Λ, así que están anidados, y la regularización preserva la inclusión.
- **3 ⇒ 1.** Sea ℝ = C₀ ⊋ C₁ ⊋ … ⊋ C_m = ∅ la cadena (finita) de los distintos S*_E, con m ≥ 1.
  - Definimos w(E) = k/m si S*_E = C_k. Entonces w(∅) = 0 y w(Ω) = 1, y w es creciente, porque E ⊆ F implica S*_F ⊆ S*_E.
  - Definimos Λ(x) = max{k/m : x ∈ C_k} si ese máximo es ≥ 1/m, y Λ(x) = 1/(2m) si x sólo está en C₀. Entonces Λ ∈ (0,1), porque C_m = ∅.
  - Por construcción, x ∈ S*_E ⟺ w(E) ≤ Λ(x). Si S*_E = C_k con k ≥ 1, x ∈ C_k ⟺ el nivel máximo de x es ≥ k/m ⟺ w(E) ≤ Λ(x). Si S*_E = C₀ = ℝ, entonces w(E) = 0 ≤ Λ(x).
  - Luego 𝒜* es la familia de ΛVaR^w, y por el Lema A, ρ_𝒜 = ρ_{𝒜*} = ΛVaR^w. □

## 3. Corolario para la inf-convolución

Sean Λᵢ ∈ 𝓗 con λᵢ⁻ > 0 y capacidades wᵢ en Ω finito. Para u ∈ [0,1] escribimos L^i_u = {y : Λᵢ(y) ≥ u}.
- Por la Proposición 8 de Liu–Schied, □ᵢ ΛᵢVaR^{wᵢ} = ρ_𝒜, con E ∈ 𝒜_x ⟺ E = ∪Eᵢ y wᵢ(Eᵢ) ≤ Λᵢ(yᵢ) para ciertos yᵢ con Σyᵢ = x. Por lo tanto
  S_E = ⋃_{E₁ ∪ … ∪ E_n = E} (L¹_{w₁(E₁)} + ⋯ + Lⁿ_{wₙ(Eₙ)})   (suma de Minkowski).
- En Ω finito toda capacidad es continua (si Aₙ ↓ ∅, Aₙ = ∅ desde algún n), así que se cumplen las hipótesis de la Proposición 8.
- (N1) vale porque wᵢ(∅) = 0 < Λᵢ.

**Corolario 3 [D].** Si además Ω no es aceptable en ningún x, la inf-convolución es una ΛVaR^w (con Λ ∈ 𝓗, o con Λ cualquiera) **si y sólo si** los S*_E de arriba están totalmente ordenados. "Ω no es aceptable" quiere decir que no hay cubrimiento Ω = ∪Eᵢ con wᵢ(Eᵢ) ≤ Λᵢ(yᵢ) para ciertos yᵢ, y equivale a que la inf-convolución valga c en las constantes c.

**Lecturas.**
- **Λᵢ crecientes.** Cada L^i_u es una semirrecta [t, ∞) o (t, ∞), ∅ o ℝ. Las sumas de Minkowski y sus uniones también lo son, y por eso están anidadas. Se recupera la Proposición 8 de Liu–Schied en este caso, **restringida a Ω finito y bajo (N2)**.
- **Λᵢ decrecientes.** Lo mismo, con semirrectas (−∞, t] o (−∞, t), ∅ o ℝ, y la misma restricción.
- **Λᵢ mixtas o con jorobas.** El anidamiento puede fallar. El ejemplo finito del Teorema 1 (TEOREMA §4, `lean/VarianteFinita.lean`) tiene S_A = [0,2] ∪ [10,12] ∪ [100,102] y S_B = [0,2] ∪ [10,12] ∪ [20,22], que no están anidados. Estos conjuntos son uniones finitas de intervalos cerrados, así que S* = S.

**Hecho estructural** (revisión 2). Como L^i_0 = {Λᵢ ≥ 0} = ℝ, todo E que algún agente acepta solo a algún nivel tiene S_E = ℝ: el otro agente toma ∅ y su nivel queda libre. Por eso la falta de cadena exige eventos que sólo se aceptan *repartidos*, y en instancias al azar es rara. La revisión encontró 0 fallas en 288 pares al azar con (N2) en Ω de 4 puntos. El ejemplo de 4 puntos lo logra a propósito, con w = 1 en los pares.

**Otra pregunta del paper.** En la l. 369 del TeX, Liu y Schied preguntan "whether an induced risk measure is always of the form ΛVaR^w for some Λ ∈ 𝓗 and a capacity w", y después sólo tratan familias monótonas. El Teorema 2 responde esa pregunta en Ω finito bajo (N2): sí si y sólo si los S*_E forman una cadena. El Teorema 5 de `CARACTERIZACION_GENERAL.md` la responde en Ω general: cadena que se sumerge en ℝ.

## 4. Qué queda

- **Ω infinito.** El Lema A usa que X toma finitos valores. Para X simples vale igual, pero en general hace falta una aproximación. La construcción 3 ⇒ 1 necesita que la cadena de los S*_E sea finita, o al menos que se pueda encajar en [0,1] de modo que se alcancen los supremos. La necesidad (2 ⇒ 3) vale sin cambios en cualquier Ω, y es la que usa el ejemplo no atómico del Teorema 1.
- **Sin (N2).** Si Ω es aceptable en algún x, la ΛVaR^w objetivo necesita Λ = w(Ω) = 1 en algún punto, y el Lema B pierde información por encima de inf S_Ω. Ahí la condición correcta es el anidamiento de los S*_E restringidos a la parte observable. No está escrito.
