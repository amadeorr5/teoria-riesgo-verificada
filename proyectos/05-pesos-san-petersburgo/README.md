# 05 — Pesos para los que una combinación de loterías de San Petersburgo domina a una sola

**Estado:** Demostrado en papel; casos concretos certificados en Lean (02/12/2026). Falta la revisión de Amadeo y una revisión independiente.
**Inicio:** 2026-12-02 (radar R2)

## Enunciado
X es una lotería de San Petersburgo (P(X = 2^j) = 2^{-j}, j ≥ 1) y X_i son copias i.i.d. Se busca caracterizar
Θ_n = {θ ∈ Δ_n : X ≤_st Σ θ_i X_i} y decidir para qué (k, ℓ) vale X̄_k ≤_st X̄_ℓ. Ambas preguntas son de Vincent, arXiv:2507.16265, Obs. 6.2.

## Resultado (ver `TEOREMA.md`)
- **Teorema 1 [demostrado]:** Θ_n = {θ : todo θ_i no nulo es una potencia 2^{-k}}, o sea, los pesos de las hojas de un árbol binario completo (igualdad de Kraft). La inclusión ⊇ es la unión de hojas hermanas (Chen–Hu–Wang–Zou). La ⊆ es nueva. Si θ no es diádico, P(S ≥ 2^{m+1}) ≤ 2^{-m}(1−D) + 2^{-2m}/(2η²), donde D = 1 − Σ 2^{-⌈log₂(1/θ_i)⌉} > 0 es el déficit diádico y η es un margen de red. Eso da un umbral testigo explícito m₀. Corolario: X ≤_st X̄_n ⇔ n es potencia de 2 (la conjetura del radar).
- **Teorema 2 [demostrado]:** con n = 2 y θ = (1/2+ε, 1/2−ε), 0 < ε < 1/4, hay una fórmula exacta: P(S ≥ 2^{m+1}) = 2^{-m} − 2^{-m-2} P(X < ε2^{m+3}/(1+2ε)). El primer umbral que falla es m*(ε) = min{m : 2^{m+2} > 2 + 1/ε}. Con t ≤ 1/4 falla en m = 1.
- **Teorema 3 [demostrado]:** X̄_k ≤_st X̄_ℓ ⇔ ℓ/k ∈ {1, 2, 4, …}. Responde la primera pregunta de la Obs. 6.2.
- **Lean:** `lean/Contraejemplos.lean` modela la ley producto en ℕ×ℕ con `tsum` y certifica que (3/4, 1/4) y (17/32, 15/32) no dominan. El segundo cae en el umbral exacto m* = 4. Compila sin `sorry` y con axiomas estándar.
- **Teorema 4 [demostrado]:** S_θ ≤_st S_φ ⇒ para cada clase de fase diádica (pesos cuyo cociente es potencia de 2), la masa total de θ y la de φ coinciden. De él salen la inclusión ⊆ del Teorema 1 y el caso ℓ > k del Teorema 3, no los teoremas enteros.
- **Conjetura 5 (refinamiento por mitades): probablemente falsa.** Hay 9 pares diádicos que dominan sin refinamiento, en verificación exacta hasta y ≤ 2^{10} (exp07), por ejemplo (1/2, 1/8⁴) ≤_st (1/4³, 1/8²). No está demostrado: falta la cola. **Conjetura 6:** dominancia ⇒ mayorización (sin contraejemplos en 132 pares). La recíproca es falsa. La caracterización general sigue abierta.
- **Proposición 7 y Teorema 6 [demostrados]:** desarrollo exacto de la cola por niveles. Para θ, φ diádicos, D·x² → Δe₂·f²·γ(f), con γ = 0 en las fases (3/2, 2]; ahí D·x³ → Δe₃·f³·(24·2^{−⌈log₂(f−3/2)⌉} − 40). Consecuencia: **S_θ ≤_st S_φ ⇒ Σθᵢ² ≥ Σφᵢ²**, y si hay igualdad, e₃(θ) ≤ e₃(φ). Es la parte de orden 2 y 3 de la Conjetura 6. Para el par A ≤ B de la Conjetura 5 da la cola en todas las fases sin "bandera". Faltan las fases con bandera y las constantes explícitas, así que la refutación todavía no está cerrada.

## Novedad / estado del arte (chequeo del 02/12/2026)
- Vincent, arXiv:2507.16265 v3, Obs. 6.2: "A complete characterization … remains an open problem". Su teorema de una canasta (Thm 4.2) es sólo suficiente: no cubre, por ejemplo, (1/2, 1/4, 1/4).
- Chen–Hu–Wang–Zou (arXiv:2404.18467, Prop. 3 y Ej. 1): el caso ℓ/k = 2^a y el contraejemplo X̄_3.
- Citas de 2507.16265 en Semantic Scholar: Müller arXiv:2609.26398 (ninguna ley discreta domina para *todos* los pesos, no para pesos dados), Chen–Lin–Wang arXiv:2606.22884 (UVS/WUVS; el ejemplo (0,1; 0,9)), Lando et al. arXiv:2603.07842 (tests), Zeng et al. arXiv:2511.00764 (sin San Petersburgo). Ninguno caracteriza Θ_n. La búsqueda web tampoco encontró nada; no encontré resultados pertinentes en Zenodo.
- Müller (arXiv:2609.26398, Thm 2.1) da como caso particular el ejemplo (1−ε, ε), que también es un caso particular de nuestro Teorema 2(a).
- Veredicto: estaba **abierto**. Lo nuevo acá es la inclusión ⊆, el Teorema 2 (salvo ese caso), el Teorema 3 y el Teorema 4.

## Decisiones
- 2026-12-02: se prueba ⊆ de manera directa, con asintótica de cola (déficit diádico), en lugar de inducir sobre el árbol: es más corto y da un umbral explícito.

## Fuentes
- arXiv:2507.16265 v3; arXiv:2404.18467; arXiv:2609.26398; arXiv:2606.22884.
