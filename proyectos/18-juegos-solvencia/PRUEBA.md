# Proyecto 18: prueba en papel

Marcas: [D] demostrado, [N] numérico, [C] conjetura.

## 1. Pérdidas de a lo sumo 1 (ℓ = 1, m arbitrario)
Para una acción A, sea φ_A(s) = Σ_{k=−1}^{m} P_A(k) s^k (s > 0). Supongamos que toda acción tiene P_A(−1) > 0; si alguna tiene P_A(−1) = 0, usarla siempre evita la ruina y el problema es trivial. Sea θ_A ∈ (0,1] la menor raíz de φ_A = 1 en (0,1]: es la raíz primaria si la deriva es positiva, y 1 si no. Sea θ* = min_A θ_A.

**Proposición 1 [D; en sustancia BKSV 2008, Lema 10].** p_opt(n) = θ*^n para todo n ≥ 0. Una estrategia sin memoria σ es óptima si y sólo si φ_{σ(n)}(θ*) = 1 para todo n ≥ 1. En particular, la estrategia pura con la acción de menor raíz primaria es óptima. La óptima es computable, y la unicidad es decidible: equivale a que una sola acción cumpla φ_A(θ*) = 1, lo que se decide con aritmética exacta de números algebraicos.
*Prueba.*
- **φ_A(θ*) ≥ 1 para toda A.** φ_A es convexa en (0, ∞), tiende a ∞ en 0⁺ (por P_A(−1) > 0) y vale 1 en s = 1.
  - Si A tiene deriva positiva, φ_A < 1 exactamente en (θ_A, 1); como θ* ≤ θ_A, se tiene φ_A(θ*) ≥ 1.
  - Si la deriva es ≤ 0, φ_A ≥ 1 en todo (0, 1].
- **Cota inferior.** Bajo cualquier estrategia, Y_t = θ*^{X_{t∧τ}} es una submartingala acotada por 1. Como ℓ = 1, la ruina ocurre exactamente en 0 y vale Y_τ = 1.
  - Sobre la supervivencia, X_t → ∞ c.s.: desde cualquier conjunto acotado, M bajadas seguidas tienen probabilidad ≥ (min_A P_A(−1))^M > 0. Entonces Y_t → 0.
  - Por convergencia acotada, θ*^n ≤ E[Y_∞] = P^σ(ruina).
- **Cota superior.** Con la acción A* de raíz θ*, Y_t es martingala y P(ruina) = θ*^n. Por lo tanto p_opt(n) = θ*^n.
- **Caracterización.** Si σ usa sólo acciones con φ(θ*) = 1, Y es martingala y σ es óptima. Si σ(n) = A con φ_A(θ*) > 1, entonces p^σ(n) ≥ Σ_k P_A(k) p_opt(n+k) = θ*^n φ_A(θ*) > p_opt(n). □
*Chequeo numérico* (`exp01`): iteración de valores en 12 juegos (1, m) al azar con m = 2, 3. Coincide con θ*^n a 5·10⁻⁴ relativo (tolerancia de la iteración), y la acción elegida es siempre la de menor raíz.

**Consecuencia.** La "subpregunta atacable" del radar R1 (ℓ = 1, m ≥ 2) no es abierta: la frontera está en ℓ ≥ 2 y m ≥ 2. Para ℓ ≥ 2 la ruina puede ocurrir con sobrepaso (X_τ ∈ {−ℓ+1, …, 0}), la submartingala ya no da la cota exacta y aparecen las raíces secundarias (BKSV Teorema 9; GLMOW §3–§4).
