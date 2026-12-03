# 20 — La inmersión no es automática para la inf-convolución

Autor: Amadeo Rodríguez Ribas (FCE-UBA, ORCID 0009-0006-9363-9605). La IA se usó para explorar ideas y para la formalización.
Fecha: 2026-12-03. Rótulos: **[D]** demostrado en papel, **[N]** numérico, **[L]** Lean, **[C]** conjetura.
Responde la pregunta [C] de `CARACTERIZACION_GENERAL.md` §4. Ese archivo no se modificó.

## 0. Resumen

**Teorema 6 [D].** Hay dos probabilidades ℙ₁, ℙ₂ en [0,1), no atómicas y equivalentes, y una Λ₁ ∈ 𝓗 **decreciente**, tales que con Λ₂ = Λ₁ salvo en **un solo punto**, donde Λ₂ tiene una muesca hacia abajo:
- todos los conjuntos de aceptación S_E de ρ = Λ₁VaR^{ℙ₁} □ Λ₂VaR^{ℙ₂} son semirrectas (−∞, a_E] o (−∞, a_E), y por lo tanto están **anidados**;
- sin embargo, ρ no es ΛVaR^w para ninguna w: 𝓕 → ℝ ni ninguna Λ: ℝ → ℝ.

Se cumplen todas las hipótesis de la Proposición 8 de Liu–Schied salvo la monotonía de Λ₂, que falla en un único punto.

> **Advertencia sobre convenciones** (revisión 4).
> - La muesca de un punto importa sólo porque los agentes usan la convención débil "≤" de la definición del paper: ΛᵢVaR(X) = inf{x : ℙᵢ(X > x) ≤ Λᵢ(x)}.
> - Si los agentes usan desigualdad estricta, los conjuntos {Λ₂ > v} sólo pierden y₀ cuando es interior. La muesca se vuelve invisible y el ejemplo se reduce al caso monótono Λ₂ ≡ Λ₁.
> - Con la forma sup en los agentes no está analizado.
> - Por eso el Teorema 6 es un enunciado sobre la convención del paper. El Teorema 1 (jorobas) es el robusto.
> - Del lado de la representación, en cambio, el Teorema 6 sí es robusto: ver §4.

Consecuencias:
- La respuesta a la pregunta abierta es **no**: el anidamiento no alcanza en el marco no atómico del paper.
- La obstrucción lexicográfica de la Proposición 4 aparece en una inf-convolución concreta.
- La hipótesis de monotonía de la Proposición 8 no se puede debilitar ni siquiera a "monótona salvo en un punto" en uno de los agentes.

## 1. El ejemplo

- Ω = [0,1) con los borelianos, L = [0, 1/2) y R = [1/2, 1).
- ℙ₁ = Lebesgue. ℙ₂ tiene densidad 1/2 en L y 3/2 en R. Son no atómicas y equivalentes.
- δ = 1/100, M = 7/20 y la base decreciente Λ₁(y) = M si y ≤ −M; −y si −M ≤ y ≤ −δ; δ si y ≥ −δ.
- y₀ = −9/40, v₀ = 9/40. Λ₂ = Λ₁ salvo Λ₂(y₀) = 9/80.
- Λ₁ y Λ₂ toman valores en [δ, M] ⊂ (0,1), con λᵢ⁻ = δ > 0. Λ₁ es decreciente; Λ₂ deja de serlo sólo en y₀.

Conjuntos de nivel (L^i_u = {Λᵢ ≥ u}):
- L¹_u = ℝ si u ≤ δ; (−∞, −u] si δ < u ≤ M; ∅ si u > M.
- L²_v = L¹_v salvo cuando 9/80 < v ≤ M y y₀ ≤ −v, donde L²_v = L¹_v ∖ {y₀}.
- En particular, L²_{v₀} = (−∞, −v₀): **es el único nivel v cuyo supremo −v no se alcanza.**
- Para v ∈ (δ, M] vale siempre L²_v ⊆ (−∞, −v].

## 2. Aceptación y valores de prueba

Decimos que E es **aceptable en x** si existen F ⊆ E y x₁ con ℙ₁(F) ≤ Λ₁(x₁) y ℙ₂(E∖F) ≤ Λ₂(x − x₁). Equivalentemente, x ∈ S_E := ⋃_{F⊆E} (L¹_{ℙ₁(F)} + L²_{ℙ₂(E∖F)}).

**Lema 7 [D].** Supongamos que Ω no es aceptable en ningún x. Entonces, para todo c, todo k > 0 y todo E,
ρ(c + k·1_E) = inf( (S_E ∩ [c, c+k)) ∪ {c+k} ).

*Prueba.*
- **Cota inferior.** Es la del Lema 2 de TEOREMA.md.
  - Como Λᵢ ≤ M < 1, ρᵢ > −∞.
  - Dada una asignación X₁ + X₂ = X y xᵢ factibles con x = x₁ + x₂, se tiene {X > x} ⊆ E₁ ∪ E₂, con Eᵢ = {Xᵢ > xᵢ}. Con F = E ∩ E₁ se ve que {X > x} es aceptable en x.
  - Para x < c eso es Ω, imposible. Para x ∈ [c, c+k) es E.
- **Cota superior.**
  - Si E es aceptable en x ∈ [c, c+k) con (F, x₁) y x₂ = x − x₁, se toma X₁ = x₁ − (x − c) + (k + x − c)·1_F y X₂ = X − X₁.
  - Fuera de E, X₂ = x₂. En F, X₂ = x₂ − (x − c) ≤ x₂. En E∖F, X₂ = x₂ + k. Por lo tanto {X₂ > x₂} = E∖F.
  - Además {X₁ > x₁} = F, porque k > x − c. Entonces ρ₁(X₁) + ρ₂(X₂) ≤ x₁ + x₂ = x.
  - La asignación (X, 0) da ρ ≤ c + k. En efecto, ρ₂(0) = 0: para y < 0 la cola es Ω y ℙ₂(Ω) = 1 > M ≥ Λ₂(y), y para y ≥ 0 la cola es ∅. Y ρ₁(X) ≤ c + k, porque en c + k la cola es ∅ y 0 ≤ δ ≤ Λ₁. □

**Ω nunca es aceptable.** Si ℙ₁(F) ≤ M, entonces ℙ₂(F) ≤ (3/2)M = 21/40, así que ℙ₂(Ω∖F) ≥ 19/40 > M ≥ Λ₂.

## 3. Forma de los S_E

Sea E = L' ∪ R' con L' ⊆ L, R' ⊆ R, l = |L'|, r = |R'| (medida de Lebesgue) y v = l/2 = ℙ₂(L'). Suponemos:

(H) δ < r ≤ M, δ < v ≤ M, v + (3/2)r > M + (3/2)δ, l + r > M + 2δ.

**Lema 8 [D].** Bajo (H), con a_E = −(r + v): S_E = (−∞, a_E] si v ≠ v₀, y S_E = (−∞, a_E) si v = v₀.

*Prueba.* Sea F ⊆ E, con u = ℙ₁(F) y v' = ℙ₂(E∖F).
- Si u ≤ δ, entonces ℙ₂(F) ≤ 3δ/2 y v' ≥ ℙ₂(E) − 3δ/2 = v + (3/2)r − 3δ/2 > M, así que L²_{v'} = ∅.
- Si v' ≤ δ, entonces |E∖F| ≤ 2δ (la densidad de ℙ₂ es ≥ 1/2) y u ≥ l + r − 2δ > M, así que L¹_u = ∅.
- Si u > M o v' > M, el aporte es vacío.
- En el caso restante, δ < u, v' ≤ M, y el aporte está contenido en (−∞, −u] + (−∞, −v'] = (−∞, −(u + v')].
- Además u + v' = ∫_E (1_F + g·1_{E∖F}) dx ≥ ∫_E min(1, g) dx = r + v, donde g es la densidad de ℙ₂.
  - Vale la igualdad si y sólo si F = R' salvo conjuntos nulos, ya que g = 1/2 < 1 en L y g = 3/2 > 1 en R.
  - En ese caso (u, v') = (r, v).
- Por lo tanto todo aporte con F ≠ R' (en medida) está en (−∞, a_E).
- El aporte de F = R' es (−∞, −r] + L²_v. Esto es (−∞, a_E] si −v ∈ L²_v, es decir si v ≠ v₀, y (−∞, a_E) si v = v₀. Para v = v₀, L²_{v₀} = (−∞, −v₀) acumula en −v₀ por izquierda. □

**Todo S_E, también fuera de (H), es ℝ, ∅ o una semirrecta izquierda.** Cada aporte L¹_u + L²_{v'} es ℝ, ∅ o una semirrecta izquierda: L¹_u es ℝ, ∅ o (−∞, −u]; L²_{v'} es ℝ, ∅ o una semirrecta izquierda menos a lo sumo el punto y₀; y el punto faltante, o es interior (y desaparece en la suma con una semirrecta), o el otro sumando es ℝ. Una unión de semirrectas izquierdas es ℝ, ∅ o una semirrecta izquierda. Por eso los S_E están anidados, y sus regularizados también.

## 4. Prueba del Teorema 6

- **Eventos de prueba.** Para a ∈ [−1/2, −9/20]:
  - C_a: v = 1/5, l = 2/5, r = −a − 1/5 ∈ [1/4, 3/10]. Es cerrado: S = (−∞, a].
  - O_a: v = v₀ = 9/40, l = 9/20, r = −a − 9/40 ∈ [9/40, 11/40]. Es abierto: S = (−∞, a).
- **(H) se cumple en ambos casos.**
  - r ∈ (δ, M].
  - v + (3/2)r ≥ 0,5625 > 0,365.
  - l + r ≥ 0,65 > 0,37.
  - l ≤ 1/2.
- **Valores de ρ** (Lemas 7 y 8):
  - ρ(a + k·1_{C_a}) = a;
  - ρ(a + k·1_{O_a}) = a + k;
  - para c < a y c + k ≤ a, ρ(c + k·1_{O_a}) = c y ρ(c + k·1_{C_a}) = c;
  - para todo c > a y todo k > 0, ρ(c + k·1_{C_a}) = c + k, porque S_{C_a} ∩ [c, ∞) = ∅. Esto se usa abajo con a' en lugar de a.
- **Supongamos ρ = ΛVaR^w.**
  - Como ρ(c) = c, nunca vale w(Ω) ≤ Λ(y): si valiera en y, entonces ΛVaR^w(X) ≤ y para todo X.
  - De ρ(a + k·1_{O_a}) = a + k: w(O_a) > Λ(y) para todo y ∈ [a, a+k).
  - De ρ(a + k·1_{C_a}) = a: hay y ∈ [a, a+k) con w(C_a) ≤ Λ(y). Entonces **w(C_a) < w(O_a)**.
  - Sea a' < a. Se toma c ∈ (a', a) y k con c + k ≤ a.
    - ρ(c + k·1_{O_a}) = c da un y ∈ [c, c+k) con w(O_a) ≤ Λ(y).
    - ρ(c + k·1_{C_{a'}}) = c + k da w(C_{a'}) > Λ(y).
    - Entonces **w(O_a) < w(C_{a'})**.
- **Conclusión.** Los intervalos (w(C_a), w(O_a)), con a ∈ [−1/2, −9/20], son no vacíos y disjuntos dos a dos: hay incontables. Absurdo. □

**Robustez del lado de la representación** (revisión 4). Con ρ fijo, tampoco es representable en las otras tres formas. Es la misma cadena incontable, con ventanas semiabiertas distintas.
- **inf con desigualdad estricta**, inf{x : w(X > x) < Λ(x)}: w(O_a) ≥ Λ en [a, a+k), y w(C_a) < Λ(y) para algún y. Lo análogo vale con a'.
- **Con {X ≥ x}:** las ventanas pasan a (a, a+k].
- **ΛVaR^{+,w}:**
  - ρ(c) = c da Λ > w(∅) en todo punto;
  - ρ(a + k·1_{C_a}) = a da w(C_a) < Λ en (a, a+k);
  - ρ(a + k·1_{O_a}) = a + k da yₙ ↑ a + k con w(O_a) ≥ Λ(yₙ);
  - entonces w(C_a) < w(O_a), y lo análogo con a' < a.

## 5. Comentarios

- **Por qué la monotonía de la Proposición 8 importa aun "casi en todas partes".**
  - Una Λ₂ monótona con un salto en y₀ hace que el supremo de L²_v no se alcance para un *intervalo* de niveles v. Pero en ese intervalo el extremo t₂(v) es constante, y el reparto óptimo se corre al borde del intervalo.
  - La muesca en un punto da un extremo t₂(v) = −v estrictamente decreciente, con no-alcance en un único v₀.
  - El intercambio continuo entre los dos agentes (r + v = cte) transporta ese único v₀ a **todos** los niveles a de un intervalo.
- **Dos obstrucciones distintas.**
  - El Teorema 1 rompe el anidamiento, con jorobas.
  - El Teorema 6 conserva el anidamiento y rompe la inmersión, con una muesca de un punto.
  - Por el Teorema 5 (con Ω nunca aceptable), son las dos únicas formas de fallar.
- **Creencias homogéneas.** Si ℙ₁ = ℙ₂, el costo ∫_E min(1, g) no permite intercambiar r por v con la misma suma, y este mecanismo desaparece. Es consistente con Liu (2025) y con el Teorema 3.4 de Liu–Tsanakas–Wei.
- **Rótulos.** Teorema 6 y Lemas 7 y 8 son [D] y [N]: chequeo propio en `experimentos/exp02_teorema6.py`, y revisión independiente 4 (`revision_4.md`), exacta en 563 eventos y 21 valores de a.
- **Alcance.** El "casi en todas partes" de esta sección depende de la convención débil de los agentes (ver la advertencia del §0).
