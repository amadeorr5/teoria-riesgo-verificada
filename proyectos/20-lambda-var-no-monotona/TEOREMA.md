# 20 — La inf-convolución de ΛVaR con Λ no monótona no es una ΛVaR

Autor: Amadeo Rodríguez Ribas (FCE-UBA, ORCID 0009-0006-9363-9605). La IA se usó para explorar ideas, buscar literatura y hacer los chequeos exactos.
Fecha: 2026-12-03. Estado de cada resultado: **[D]** demostrado en papel, **[N]** verificado numéricamente, **[L]** certificado en Lean, **[C]** conjetura.

---

## 1. Definiciones (Liu–Schied, arXiv:2511.00717v1, §2 y §5)

- Una **capacidad** es w: 𝓕 → [0,1] creciente, con w(∅) = 0 y w(Ω) = 1. Toda probabilidad es una capacidad.
- Para Λ: ℝ → [0,1] y una capacidad w, ΛVaR^w(X) = inf{x ∈ ℝ : w(X > x) ≤ Λ(x)}, con inf ∅ = ∞.
- 𝓗 es la clase de las Λ: ℝ → (0,1), y λ⁻ = inf Λ.
- La inf-convolución es (ρ₁ □ ρ₂)(X) = inf{ρ₁(X₁) + ρ₂(X₂) : X₁ + X₂ = X}.
- **Pregunta (§7 del paper):** Liu y Schied prueban (Proposición 8) que, si todas las Λᵢ son monótonas en el mismo sentido, □ΛᵢVaR^{wᵢ} vuelve a ser una ΛVaR^w (arXiv v1 numera los resultados en forma global: la Proposición 8 es `Thmain` en el TeX, y el Teorema 3 es `Th:sharing`). Justo después de la Proposición 8 escriben: "it is not clear whether the inf-convolution of ΛVaR^w for general Λ functions is still of the form ΛVaR^w or not". En la conclusión: "whether this property holds for non-monotone Λ remains an open question".
- Con probabilidades heterogéneas wᵢ = ℙᵢ y Λᵢ generales, Liu–Tsanakas–Wei (Finance Stoch. 30(4), 2026, §3.1) dejan abierto el problema: "it is unclear what the inf-convolution of multiple ΛVaR under general heterogeneous beliefs is".

Usamos la misma definición. Con w = ℙ, ℙ(X > x) ≤ Λ(x) ⇔ F_X(x) ≥ 1 − Λ(x), que es la (2.1) de Liu–Tsanakas–Wei.

## 2. El ejemplo

Sea Ω = [0,1) con la σ-álgebra de Borel. Se parte en tres celdas A = [0, 1/3), B = [1/3, 2/3) y C = [2/3, 1). Las probabilidades ℙ₁ y ℙ₂ tienen densidad constante en cada celda:

| celda | ℙ₁ | ℙ₂ |
|---|---|---|
| A | 1/4 | 1/2 |
| B | 2/5 | 1/4 |
| C | 7/20 | 1/4 |

Son no atómicas y mutuamente absolutamente continuas. Las funciones Λ son escalonadas y toman valores en (0,1), así que Λᵢ ∈ 𝓗 con λᵢ⁻ = 1/100 > 0:

- Λ₁ = 1/5 en [0,1], 1/10 en [10,11] y 1/100 fuera de esos intervalos;
- Λ₂ = 1/5 en [0,1], 1/10 en [100,101] y 1/100 fuera de esos intervalos.

Sea ρᵢ = ΛᵢVaR^{ℙᵢ} y ρ = ρ₁ □ ρ₂.

**Teorema 1 [D, N].** ρ no es de la forma ΛVaR^w para ninguna Λ: ℝ → [0,1] ni ninguna capacidad w en (Ω, 𝓕). En particular, la clase {ΛVaR^w : Λ ∈ 𝓗, w capacidad} no es cerrada bajo inf-convolución. Esto responde negativamente la pregunta de Liu–Schied, incluso con probabilidades no atómicas y equivalentes en lugar de capacidades generales.

## 3. Prueba

**Costo de cubrir.** Para E ⊆ Ω y u ≥ 0 sea c_E(u) = inf{ℙ₂(E ∖ F) : F ⊆ E, ℙ₁(F) ≤ u}. Para una celda E con masas p = ℙ₁(E) y q = ℙ₂(E) y densidades constantes, c_E(u) = q(1 − u/p)₊, que es decreciente. Para Ω, con F lleno por cociente dℙ₂/dℙ₁ decreciente, c_Ω(1/5) = 3/5. Valores exactos (`exp01`):

| u | c_A(u) | c_B(u) | c_Ω(u) |
|---|---|---|---|
| 1/5 | 1/10 | 1/8 | 3/5 |
| 1/10 | 3/10 | 3/16 | 4/5 |
| 1/100 | 12/25 | 39/160 | 49/50 |

**Lema 1 (la observación clave).** Sean Xᵢ con X₁ + X₂ = X, y sean xᵢ reales con ℙᵢ(Xᵢ > xᵢ) ≤ Λᵢ(xᵢ). Sea Eᵢ = {Xᵢ > xᵢ}. Entonces {X > x₁ + x₂} ⊆ E₁ ∪ E₂. Por lo tanto, si E ⊆ {X > x₁ + x₂}, vale ℙ₂(E₂) ≥ ℙ₂(E ∖ E₁) ≥ c_E(ℙ₁(E₁)) ≥ c_E(Λ₁(x₁)), es decir, **c_E(Λ₁(x₁)) ≤ Λ₂(x₂)**. □

Como Λ₁ y Λ₂ sólo toman los valores 1/5, 1/10 y 1/100, la tabla dice exactamente para qué pares de niveles se cumple c_E(Λ₁) ≤ Λ₂:

- E = Ω: ninguno.
- E = A: (Λ₁, Λ₂) = (1/5, 1/5) o (1/5, 1/10). Así x₁ ∈ [0,1] y x₂ ∈ [0,1] ∪ [100,101], de donde x₁ + x₂ ∈ S_A := [0,2] ∪ [100,102].
- E = B: (1/5, 1/5) o (1/10, 1/5). Así x₁ ∈ [0,1] ∪ [10,11] y x₂ ∈ [0,1], de donde x₁ + x₂ ∈ S_B := [0,2] ∪ [10,12].

Para c ∈ ℝ y E ∈ {A, B}, sea X_E^c = c + ½·1_E. Entonces {X_E^c > x} = Ω si x < c, = E si c ≤ x < c + ½, y = ∅ si x ≥ c + ½.

**Lema 2 (cotas inferiores).** ρ(X_A^{10,5}) ≥ 11 y ρ(X_B^{100,5}) ≥ 101.

*Prueba.* Hay que ver que ρᵢ(Xᵢ) > −∞ siempre: como Λᵢ ≤ 1/5 < 1 y ℙᵢ(Xᵢ > x) → 1 cuando x → −∞, el conjunto factible de ρᵢ está acotado inferiormente.

Sea X₁ + X₂ = X_A^{10,5}. Si algún ρᵢ es +∞ no hay nada que probar. Si no, dado η > 0 se toman xᵢ factibles con xᵢ < ρᵢ(Xᵢ) + η, y sea x = x₁ + x₂.
- Si x < 10,5, entonces {X > x} = Ω, y el Lema 1 con E = Ω es imposible.
- Si 10,5 ≤ x < 11, entonces {X > x} = A, y el Lema 1 da x ∈ S_A, que no corta [10,5; 11).

Luego x ≥ 11 y ρ₁(X₁) + ρ₂(X₂) > 11 − 2η. El caso de B es igual: si x < 100,5, E = Ω es imposible, y [100,5; 101) ∩ S_B = ∅. □

**Lema 3 (cotas superiores).** ρ(X_A^{100,5}) ≤ 100,5 y ρ(X_B^{10,5}) ≤ 10,5.

*Prueba.*
- Para A: sea E₁ ⊆ A con ℙ₁(E₁) = 1/5 (las 4/5 partes de A) y E₂ = A ∖ E₁, con ℙ₂(E₂) = 1/10. Con X₁ = ½ + ½·1_{E₁} y X₂ = 100 + ½·1_{E₂}, la suma es X_A^{100,5}. Además ℙ₁(X₁ > ½) = 1/5 ≤ Λ₁(½) y ℙ₂(X₂ > 100) = 1/10 ≤ Λ₂(100). Así ρ ≤ ½ + 100.
- Para B: sea E₁ ⊆ B con ℙ₁(E₁) = 1/10 (la cuarta parte de B) y E₂ = B ∖ E₁, con ℙ₂(E₂) = 3/16 ≤ 1/5. Con X₁ = 10 + ½·1_{E₁} y X₂ = ½ + ½·1_{E₂}, ρ ≤ 10 + ½. □

**Prueba del Teorema 1.** Supongamos que ρ = ΛVaR^w.
1. **Λ < 1 en todo punto.** Si Λ(x₀) = 1, para cualquier X vale w(X > x₀) ≤ 1 = Λ(x₀), así que ρ(X) ≤ x₀ para todo X. Pero ρ(X_A^c) ≥ c para todo c, por el Lema 2 o, en general, porque {X_A^c > x} = Ω no se puede cubrir para x < c.
2. **De la familia de A en 10,5.** Por el Lema 2, inf{x : w(X_A^{10,5} > x) ≤ Λ(x)} ≥ 11. En particular, para todo x ∈ [10,5; 11), w(A) > Λ(x).
3. **De la familia de B en 10,5.** Por el Lema 3, inf{x : w(X_B^{10,5} > x) ≤ Λ(x)} ≤ 10,5. Para x < 10,5 la condición sería w(Ω) = 1 ≤ Λ(x), lo que contradice el punto 1. Entonces existe x ∈ [10,5; 11) con w(B) ≤ Λ(x).
4. Con los puntos 2 y 3, **w(B) < w(A)**.
5. Con el mismo argumento en 100,5, intercambiando los papeles (Lema 2 para B, Lema 3 para A), **w(A) < w(B)**. Absurdo. □

**Mecanismo.** Para una ΛVaR^w, los conjuntos S_E = {x : w(E) ≤ Λ(x)} son conjuntos de nivel superior de una sola función Λ, así que están **anidados**. Para la inf-convolución, S_E es una suma de Minkowski de conjuntos de nivel de Λ₁ y Λ₂. Con Λ monótonas en el mismo sentido son semirrectas anidadas, y por eso vale la Proposición 8 de Liu–Schied. Con "jorobas" en lugares distintos, dos conjuntos E y F se cubren en intervalos de x disjuntos, y el anidamiento falla.

**Refuerzos [D]** (pedidos en la revisión, `revision.md`, bcdd2f6).
- **Las cuatro cotas son igualdades.**
  - ρ(X_A^{10,5}) = 11: la asignación (X, 0) da ρ₁(X) ≤ 11, porque la cola en 11 es ∅, y ρ₂(0) = 0.
  - ρ(X_B^{100,5}) = 101, por lo mismo.
  - ρ(X_A^{100,5}) = 100,5 y ρ(X_B^{10,5}) = 10,5, porque ρ(X_E^c) ≥ c: Ω no se puede cubrir.
- **Tampoco es ΛVaR^{+,w}.** Supongamos ρ = ΛVaR^{+,w}, con ΛVaR^{+,w}(X) = sup{x : w(X > x) ≥ Λ(x)}.
  - De ΛVaR^{+,w}(X_B^{10,5}) = 10,5: para x ∈ (10,5; 11) vale w(B) < Λ(x), y además 11 no está en el conjunto (w(∅) < Λ(11)).
  - Entonces ΛVaR^{+,w}(X_A^{10,5}) = 11 obliga a que haya x ∈ (10,5; 11) con w(A) ≥ Λ(x). Así w(B) < w(A).
  - En 100,5, con los papeles cambiados, w(A) < w(B). Absurdo.
- **Variantes de la definición.** El mismo argumento vale si la condición es estricta (w(X > x) < Λ(x)) o si se usa {X ≥ x} en lugar de {X > x}. Sólo cambian los extremos de los intervalos de prueba, y las desigualdades del Lema 1 tienen margen. La revisión lo comprobó convención por convención.

## 4. Observaciones

- **Ω finito y agentes idénticos [D, L].** Con Ω = {1,2,3,4} (en Lean, `Fin 4` = {0,1,2,3}; ver `lean/VarianteFinita.lean`; el teorema de Lean es más fuerte que lo enunciado aquí: excluye toda w' creciente, sin normalizar, y toda Λ': ℝ → ℝ) el mismo mecanismo funciona incluso con agentes idénticos: la misma Λ y la misma capacidad w.
  - Λ = 1/2 en [0,1], 3/10 en [10,11], 1/5 en [100,101] y 1/10 fuera de esos intervalos.
  - w({1}) = 1/2, w({2}) = 1/5, w({3}) = w({4}) = 3/10, y w = 1 en todo conjunto de dos o más puntos.
  - Con A = {1,2} y B = {3,4}: S_A = L_{1/2} + L_{1/5} = [0,2] ∪ [10,12] ∪ [100,102], mientras que S_B = L_{3/10} + L_{3/10} = [0,2] ∪ [10,12] ∪ [20,22]. Las pruebas en c = 20,5 y c = 100,5 son las mismas.
  - Esa w no es subaditiva. Con capacidades maxitivas, es decir medidas de posibilidad, que son envolventes superiores de probabilidades, hace falta heterogeneidad: con w idénticas y maxitivas, un solo agente puede tomar todo E al costo del máximo.
- **Alcance.**
  - El ejemplo cumple todas las hipótesis de la Proposición 8 de Liu–Schied salvo la monotonía: Λᵢ ∈ 𝓗, λᵢ⁻ > 0 y wᵢ continuas.
  - Por su fórmula, ρ es una medida "inducida por downsets", pero no una ΛVaR^w.
  - El problema de Liu–Tsanakas–Wei pregunta qué es la inf-convolución, no literalmente si es una ΛVaR. El ejemplo da **una respuesta negativa en la lectura de Liu–Schied**: con creencias heterogéneas generales, la inf-convolución no tiene por qué ser una ΛVaR bajo ninguna capacidad, ni siquiera con ℙ₁ ~ ℙ₂ no atómicas.
- **Qué falta.**
  - Caracterizar cuándo la inf-convolución sí es una ΛVaR^w: hecho en Ω finito en `CARACTERIZACION.md` (iff con los S*_E regularizados por derecha). Falta Ω infinito.
  - Ver si con Λ₁ = Λ₂ y ℙ₁ = ℙ₂ (creencias homogéneas) siempre vale; Liu–Tsanakas–Wei, Teorema 3.4, lo prueban con un supuesto de atingibilidad.
