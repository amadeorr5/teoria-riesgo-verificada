# 05 — Pesos para los que una combinación de loterías de San Petersburgo domina a una sola

**Estado:** Teoremas 1–4 y 6 y Lema 9 (este último con la hipótesis |M_j| ≤ 4, corregida el 2026-12-03) demostrados en papel; casos concretos en Lean; revisiones independientes hechas (revision.md, revision_2.md), por agentes de IA; el autor revisará todo antes de cualquier envío. Refutación de la Conjetura 5 estacionada (ver abajo) (02/12/2026).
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
- **Proposición 7 y Teorema 6 [demostrados]:** desarrollo exacto de la cola por niveles. Para θ, φ diádicos, D·x² → Δe₂·f²·γ(f), con γ = 0 en las fases (3/2, 2]; ahí D·x³ → Δe₃·f³·(24·2^{−⌈log₂(f−3/2)⌉} − 40). Consecuencia: **S_θ ≤_st S_φ ⇒ Σθᵢ² ≥ Σφᵢ² y e₃(θ) ≤ e₃(φ)**, sin pedir igualdad en e₂ (fortalecimiento sugerido por revision_2.md y verificado en `exp16`). Demuestra una consecuencia de la Conjetura 6 a orden 2 y 3. Para el par A ≤ B de la Conjetura 5 da la cola en todas las fases sin "bandera". Faltan las fases con bandera y las constantes explícitas, así que la refutación todavía no está cerrada.

## Estado al estacionar (2026-12-02): qué está demostrado, qué es numérico y cómo seguir
**Demostrado (en papel, TEOREMA.md):**
- Teoremas 1–4.
- Lema 5 (identidad exacta por niveles).
- Proposición 7 (desarrollo a tercer orden en fases sin bandera).
- Teorema 6 (dominancia ⇒ e₂(θ) ≤ e₂(φ) y e₃(θ) ≤ e₃(φ)).
- Lema 8 (convolución, estándar).
- Lema 9 (identidad de redondeo), con |M_j| ≤ 4; para mezclas más grandes, la forma corregida con suma sobre el acarreo c ≥ 1.
- G₃ ≥ 0 para el núcleo (forma cerrada).

**Certificado en Lean:** los contraejemplos (3/4, 1/4) y (17/32, 15/32) (`lean/Contraejemplos.lean`).

**Numérico, exacto en racionales pero sólo en un rango finito:**
- A = (1/2, 1/8⁴) ≤_st B = (1/4³, 1/8²) hasta 2^17 (revisión). Junto con los otros 8 pares diádicos sin refinamiento, sugiere que la Conjetura 5 es falsa.
- Núcleo (4,1,1,1) ≤_st (2,2,2,1) hasta u ≤ 2^16.
- G₁, G₂ ≥ 0 en t ≤ 2^16.
- Conjetura 6 sin contraejemplos en 552 pares.
- Teorema 6 re-derivado por computadora (`exp12`) y Lema 9 verificado en forma exacta (`exp15`).

**Obstáculo para cerrar la refutación de la Conjetura 5** (TEOREMA §5.3):
- Por el Lema 9, G(u) es G en el punto redondo (v+1)2^{m+1} más las banderas Σ_k q_k(v)(2ε)^k[G_k(u₀) − G_k(2^{m+1})] más los términos con acarreo. Los puntos redondos son funciones racionales exactas de ε.
- Pero las banderas de distinto k se cancelan a orden dominante. En u = 2^N + r con r ≤ 6, G₁(r) = 0 da un déficit −24pε² en k=1, que compensan k=2 (G₂(1) = 3, +48p²ε²) y el punto redondo. El neto es de tercer orden.
- Por eso no alcanzan cotas separadas G_k ≥ c_k/t.

**Plan para retomarlo (mezcla combinada):**
1. Probar la positividad de H(t) = Σ_k q_k(v)(2ε)^k G_k(t) − (valor en 2^{m+1}) aplicando el Lema 9 a H, nivel por nivel. Los coeficientes son polinomios en (ε, p) y en cada nivel aparece un parámetro de escala más (ε'' ≥ ε). La profundidad es ≤ 4, porque cada bandera reduce el tamaño del multiconjunto.
2. Cada paso termina en positividad de un polinomio multivariado en una región (certificable con cotas por coeficientes) más un chequeo finito exacto (`diad.py`).
3. Atajo posible: G alcanza su mínimo de bloque en 2^j (observado en j ≤ 16, `exp14`). Si se demuestra, alcanza con G(2^j) ≥ 0, que es racional explícito.
4. Con el núcleo demostrado, el Lema 8 da A ≤_st B y con eso la refutación de la Conjetura 5.

## Novedad / estado del arte (chequeo del 02/12/2026)
- Vincent, arXiv:2507.16265 v3, Obs. 6.2: "A complete characterization … remains an open problem". Su teorema de una canasta (Thm 4.2) es sólo suficiente: no cubre, por ejemplo, (1/2, 1/4, 1/4).
- Chen–Hu–Wang–Zou (arXiv:2404.18467, Prop. 3 y Ej. 1): el caso ℓ/k = 2^a y el contraejemplo X̄_3.
- Citas de 2507.16265 en Semantic Scholar: Müller arXiv:2609.26398 (ninguna ley discreta domina para *todos* los pesos, no para pesos dados), Chen–Lin–Wang arXiv:2606.22884 (UVS/WUVS; el ejemplo (0,1; 0,9)), Lando et al. arXiv:2603.07842 (tests), Zeng et al. arXiv:2511.00764 (sin San Petersburgo). Ninguno caracteriza Θ_n. La búsqueda web tampoco encontró nada; no encontré resultados pertinentes en Zenodo.
- Müller (arXiv:2609.26398, Thm 2.1) da como caso particular el ejemplo (1−ε, ε), que también es un caso particular de nuestro Teorema 2(a).
- Veredicto: estaba **abierto**. Lo nuevo acá es la inclusión ⊆, el Teorema 2 (salvo ese caso), el Teorema 3 y el Teorema 4.

## Decisiones
- 2026-12-03: paquete de lectura. `nota/main.tex` (inglés, DRAFT, 5 págs.): Teoremas 1–4 y 6; Teorema 6 en forma de esbozo (prueba completa en TEOREMA.md); Conjetura 5 como abierta, con el par A, B como evidencia numérica (exacta hasta 2^17), sin afirmarlo como contraejemplo. Lean citado en el commit e3e33b8. `apunte/apunte_san_petersburgo.tex` (castellano, 5 págs.). Refs. exportadas de doi.org y arxiv.org el 2026-12-03.
- 2026-12-03 (tarde): revision_2.md (32ec1cf) aplicada. Lema 9 corregido (era falso sin |M_j| ≤ 4; contraejemplo (2,2,1,1,1,1) − (4,1,1,1,1), diferencia −15/2097152, reproducido en `exp16`). Teorema 6 fortalecido: e₃(θ) ≤ e₃(φ) sin pedir Δe₂ = 0; no vacío por el par (1/2, 1/8, (1/16)⁶) contra (1/4)⁴, con D < 0 exacto (`exp16`). La revisión dice que ese par cumple θ ≻ φ; no es así, son incomparables, y eso no afecta el ejemplo. Nota y apunte recompilados.
- 2026-12-02: se prueba ⊆ de manera directa, con asintótica de cola (déficit diádico), en lugar de inducir sobre el árbol: es más corto y da un umbral explícito.

## Fuentes
- arXiv:2507.16265 v3; arXiv:2404.18467; arXiv:2609.26398; arXiv:2606.22884.
