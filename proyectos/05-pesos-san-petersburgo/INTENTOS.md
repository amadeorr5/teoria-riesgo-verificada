# Intentos — Proyecto 05 (pesos de San Petersburgo, radar R2)

## Intento 1 (2026-12-02): enunciado y novedad
- **Idea.** Releer la Obs. 6.2 y revisar quién cita a Vincent.
- **Qué se hizo.** Leí la §6 de arXiv:2507.16265 (Lema 6.3, Prop. 6.1, Obs. 6.2 y Thm 4.2). Bajé y revisé los citantes de Semantic Scholar: 2609.26398, 2606.22884, 2603.07842 y 2511.00764 (más 2505.01739 y 2609.25452, que citan a Chen et al.). También el Ej. 1 y la Prop. 3 de 2404.18467.
- **Resultado.** Abierto: nadie caracteriza Θ_n ni el caso (k, ℓ). Nota: el Thm 4.2 de Vincent pide que θ_K sea diádico para todos los subconjuntos, y eso deja afuera a (1/2, 1/4, 1/4), aunque domina.
- **Decisión.** Atacar ⊆.

## Intento 2 (2026-12-02): ⊆ por déficit diádico — DEMOSTRADO (Teorema 1)
- **Idea.** En el umbral 2^{m+1}, un sumando θX "llega" con probabilidad 2^{-m} d(θ), con d(θ) = 2^{-⌈log₂ 1/θ⌉} ≤ θ, y la igualdad vale sólo si θ es diádico. Sin un sumando grande, hacen falta dos sumandos de orden 2^m, lo que es O(4^{-m}), porque el mayor valor de red por debajo del umbral es ρ·2^{m+1} con ρ < 1 fijo. Entonces P(S ≥ 2^{m+1}) ≤ 2^{-m}(1−D) + O(4^{-m}) < 2^{-m}.
- **Qué se testeó.** `exp01` (fracciones exactas, 79 θ con n = 2, 3, 4): la cota (*) vale en todos los m probados; en el umbral m₀ siempre hay violación; los θ de Kraft no fallan. 0 errores.
- **Resultado.** Teorema 1 (TEOREMA.md §2), con umbral testigo explícito m₀(θ). Corolario: X ≤_st X̄_n ⇔ n es potencia de 2.
- **Decisión.** Afinar n = 2 y atacar la pregunta (k, ℓ).

## Intento 3 (2026-12-02): n = 2 con umbral exacto (Teorema 2)
- **Idea.** Perturbar alrededor de (1/2, 1/2), donde P(S₀ ≥ 2^{m+1}) = 2^{-m} exacto, y contar las ganancias y pérdidas de masa.
- **Qué se testeó.** `exp02`: el primer m que falla para t = 1/2 − ε (ε = c·2^{-k}); la fórmula exacta en 5520 pares (ε, m), con 0 discrepancias; el umbral m*(ε) = min{m : 2^{m+2} > 2 + 1/ε}, con 0 discrepancias; t ≤ 1/4 falla en m = 1 (67 casos).
- **Resultado.** Teorema 2. Explica los datos del radar (ε = 2^{-10} → 9; 2^{-12}/3 → 12; 2^{-16} → 15) y la "excepción" ε = 5/32 → m = 2.
- **Decisión.** Certificar en Lean dos instancias.

## Intento 4 (2026-12-02): promedios X̄_k contra X̄_ℓ (Teorema 3)
- **Idea.** Es el mismo primer orden. En y = 2^N/k, el promedio de k "llega" con 2^{1-N}k, y el de ℓ con 2^{1-N}k·2^{-δ}, donde δ ∈ (0,1) es la fase de log₂(ℓ/k). Si la razón es 2^{-a}, se usa que el orden es estricto (P(X̄_m = 2) = 2^{-m}).
- **Qué se testeó.** `exp03` (exacto, con DP en enteros): para k ≤ 5, ℓ ≤ 6, hay violación para todo N ≥ 3–7 en los 20 pares no diádicos, y nunca en los diádicos.
- **Resultado.** X̄_k ≤_st X̄_ℓ ⇔ ℓ/k ∈ {2^a : a ≥ 0}. Responde la primera pregunta de la Obs. 6.2.

## Intento 5 (2026-12-02): Lean
- **Qué se hizo.** `lean/Contraejemplos.lean`. La probabilidad es una serie (`tsum`) sobre ℕ×ℕ con los pesos producto, y se reduce a una suma finita con `tsum_eq_sum` (lemas de truncación generales). Se certifica P(S<4) = 9/16 > 1/2 = P(X<4) para (3/4, 1/4), y P(S<32) = 121/128 > 15/16 para (17/32, 15/32).
- **Resultado.** Compila sin `sorry`, con axiomas propext, Classical.choice y Quot.sound.
- **Decisión.** El Teorema 1 general en Lean (cota de la unión sobre la ley producto) queda pendiente.

## Intento 6 (2026-12-02): invariante de fase para S_θ ≤_st S_φ (Teorema 4) y Conjetura 5
- **Idea.** El primer orden de la cola en la fase w es G_θ(w) = Σ θ_i g(w + log₂(1/θ_i)). La dominancia da G_θ ≤ G_φ, y como todas las G tienen la misma integral, G_θ ≡ G_φ. Los saltos de G dan la masa de cada clase de fase.
- **Qué se testeó.** `exp05`: convergencia de P(S≥y)y/2 a G_θ(w) (exacto, N = 5, 7, 9). `exp04`: 10 pares, con comparación exacta en todos los átomos ≤ 2^9.
- **Resultado.** Teorema 4 demostrado: dominancia ⇒ masas por fase iguales. Contiene a los Teoremas 1 y 3 como casos. **Conjetura 5:** dominancia ⇔ refinamiento por mitades dentro de cada fase. "⇐" es un teorema; "⇒" tiene evidencia (exp04: 4/4 refinamientos dominan en la dirección predicha y 3/3 cruzados no dominan en ninguna), pero no está probada.
- **Decisión.** Siguiente: un segundo orden para "⇒".

## Intento 7 (2026-12-02): ⇒ de la Conjetura 5, búsqueda exhaustiva en la clase diádica
- **Idea.** Antes de buscar el segundo orden, probar la conjetura en todos los pares de vectores de Kraft chicos.
- **Qué se testeó.** `exp06` (k ≤ 3, largo ≤ 5) y `exp07` (k ≤ 4, largo ≤ 6, 132 pares ordenados). La dominancia se verificó exacta en todos los umbrales ≤ 2^{10}, con aritmética entera (`diad.py`, cruzado contra el método lento de `sp.py` en los casos chicos).
- **Resultado.** **Hay dominancia sin refinamiento en 9 pares**: el más chico es (1/2, 1/8, 1/8, 1/8, 1/8) ≤_st (1/4, 1/4, 1/4, 1/8, 1/8), verificado hasta y ≤ 2048. La Conjetura 5 es probablemente falsa, aunque no está demostrado porque falta controlar la cola infinita. La reducción por bloques no sirve: (2/3, 1/6, 1/6) y (1/3, 1/3, 1/3) no se comparan. La mayorización tampoco caracteriza: hay 3 pares con θ ≻ φ y sin dominancia (eso sí es exacto, porque fallan en un umbral finito). En cambio, no hubo dominancia sin mayorización: **Conjetura 6**, dominancia ⇒ mayorización.
- **Decisión.** Para refutar la Conjetura 5 con rigor hace falta probar la dominancia del par anterior para todo y. Eso pide la expansión de la cola a segundo orden con constantes explícitas (Δ₂(y) ≥ c·y^{-2} uniforme en la fase) más el chequeo finito ya hecho. Es el siguiente paso.
- Agregado: el par (1/2, 1/8⁴) ≤_st (1/4³, 1/8²) se verificó exacto hasta y ≤ 2^{13} (diad.py).

## Intento 8 (2026-12-02): correcciones de la revisión independiente (revision.md §7)
- TEOREMA l.12: el autor (singular). Sólo los pesos son "problema abierto"; (k,ℓ) es una pregunta natural.
- l.54: se borró el paso redundante (M ≥ x/n y la cadena η ≤ 1/n).
- l.78: en el Teorema 2(b) se descarta primero a ≤ m, con S ≤ 3·2^{m−2} + ε2^{m−1} < 2^{m+1}.
- l.135: la revisión muestra que el término x^{−2} se anula debajo de las potencias de 2, así que decide el tercer orden.
- README: el Teorema 4 da sólo ⊆ del Teorema 1 y el caso ℓ > k del Teorema 3, y se agrega a lo nuevo. Se agrega la nota sobre Müller (2609.26398, Thm 2.1), cuyo caso (1−ε, ε) sale del Teorema 2(a).

## Intento 9 (2026-12-02): cola del par A=(1/2,1/8⁴), B=(1/4³,1/8²), y Conjetura 6
- **Idea.** Medir el perfil de D(x) = P(S_B ≥ x) − P(S_A ≥ x) por fase, para ver qué orden decide y si hay logaritmos.
- **Qué se testeó.**
  - `exp09_perfil_cola.py`, exacto, con N = 10, 12, 14.
  - Conjetura 6: `exp07_mayorizacion.py 5 7 512`, con salida en `exp08_conj6_salida.txt`: 21 vectores, 420 pares.
- **Resultado [N].**
  - En las fases u/2^N ∈ [7/4, 2] (u = 8x), el orden 2 se anula y decide el orden 3. El mínimo de D·u³ es 570, 513 y 473, con diferencias que decrecen. Eso sugiere un límite positivo sin logaritmos, y concuerda con la revisión (D·x³ ≈ 0,85–0,9).
  - Conjetura 6: tampoco hay contraejemplos en 420 pares. Hay 50 pares con dominancia sin refinamiento y 8 pares con mayorización sin dominancia.
- **Por qué la cola no se cierra todavía.** Probar la cola exige el desarrollo a tercer orden, uniforme en la fase y con constantes explícitas. Hay que condicionar en hasta tres términos grandes, y los coeficientes dependen de colas de subsumas a escala r ~ 2^N, que a su vez tienen su propio desarrollo. Queda escrito el plan en TEOREMA.md. **La refutación de la Conjetura 5 sigue siendo numérica, no demostrada.**
- **Observación útil para la Conjetura 6.** En el evento "algún término ≥ 2^{N+1}", B pierde −(e₂(B) − e₂(A))2^{−2N} = −3·2^{−2N} (e₂ es la simétrica elemental, Schur-cóncava). La ganancia de B viene de "un término = 2^N y el resto ≥ r". Un enfoque posible para la Conjetura 6 es encontrar una fase donde c₂ sea proporcional a una función Schur-convexa de las sumas parciales ordenadas.

## Intento 10 (2026-12-02): desarrollo de la cola por niveles (Lema 5, Proposición 7, Teorema 6)
- **Idea.** Cortar en el nivel 2^{m+1}. Los sumandos "vivos" (≥ 2^{m+1}) son independientes, con probabilidad 2θᵢε, y por falta de memoria valen 2^{m+1}·2^G. El resto se "coloca" y aporta un acarreo. Con eso P(S ≥ u) queda como una identidad exacta (Lema 5), y el desarrollo en ε sólo depende de las simétricas e_k(2θε), salvo acarreos y "banderas".
- **Resultado [D].**
  - Fórmulas cerradas de c₂ y c₃: γ(f) = 2^{J+2} − 4 y h₃ = p³(24·2^{−⌈log₂ η⌉} − 40). c₂ se anula en las fases (3/2, 2], no sólo en [7/4, 2], y c₃ tiene ínfimo (5/32)(7/4)³ ≈ 0,837 para el par A/B, que coincide con el 0,85 de la revisión.
  - Teorema 6: dominancia ⇒ e₂(θ) ≤ e₂(φ), y con igualdad e₃(θ) ≤ e₃(φ).
- **Verificación [N].** `exp10` y `exp11` comparan las fórmulas con el cómputo exacto (N+3 = 15, 17, 18) y convergen. La condición e₂ se cumple en los 168 pares que dominan.
- **Lo que falta para refutar la Conjetura 5 con rigor.**
  1. Las fases con bandera (x cerca de sumas de ≤ 3 potencias de 2), donde aparecen comparaciones ponderadas de sumas más chicas en u₀. Sus primeros órdenes son 2Δe₂, 3Δe₃ y 4Δe₄, todos > 0 para A/B. Hay que probarlas recursivamente, con profundidad ≤ n.
  2. Las constantes explícitas del O(ε⁴).
  3. El chequeo finito hasta el N que esas constantes exijan.
  
  No lo terminé en esta sesión.
- **Observación.** (4,1,1,1) ≤_st (2,2,2,1) también parece valer (hasta 2^{10}). Es un núcleo más chico, de 4 términos, que conviene atacar primero.

## Intento 11 (2026-12-02): Teorema 6 por computadora, y el núcleo (4,1,1,1) ≤ (2,2,2,1)
- **Teorema 6 re-derivado por computadora (`exp12`) [N].** En 8 pares diádicos al azar, con los umbrales de la prueba y m = 6, 8, 10, D/ε² exacto converge a 4Δe₂·g(v+1), con g calculada por enumeración y no por la fórmula cerrada. Coincide en 3–4 cifras. Cuando Δe₂ < 0 el D exacto es negativo, así que esos casos son testigos exactos de no dominancia.
- **Núcleo (`exp13`).**
  - Dominancia exacta en todo u ≤ 2^16 [N].
  - G₃ ≥ 0 en forma cerrada [D].
  - G₁ ≥ 0 con t·G₁ ≥ 6,18, y G₂ > 0, en t ≤ 2^16 [N].
  - El Lema 8 (convolución, estándar) lleva el núcleo al par A/B.
- **Qué falta.** La recursión de banderas con constantes explícitas para G₁, G₂ y el núcleo, y el chequeo final. Está escrito como plan en TEOREMA §5.2. No está hecho: la refutación de la Conjetura 5 sigue siendo numérica.

## Intento 12 (2026-12-02): recursión de banderas para el núcleo; identidad de redondeo y obstáculo
- **Idea.** Seguir el plan de §5.2: probar G_k ≥ c_k/t por separado, explicitar las constantes y hacer el chequeo finito.
- **Lema 9 [D, verificado en forma exacta en `exp15`].** G(u) es G en el punto redondo (v+1)2^{m+1} más las banderas: Σ_k q_k(v)(2ε)^k[G_k(u₀) − G_k(2^{m+1})] más los términos con acarreo. Los puntos redondos son racionales exactos en ε.
- **Obstáculo [N, `exp14`].** Las banderas de distinto k se acoplan. En u = 2^N + r con r ≤ 6:
  - G₁(r) = 0, así que la bandera k=1 deja un déficit −24pε²;
  - la bandera k=2 (G₂(1) = 3, q₂ = 4p²) lo compensa con +48p²ε², junto con el punto redondo;
  - el total es de tercer orden (4^N·G(2^N+1) = 0,43; 0,109; 0,027).

  Por eso no alcanza con cotas separadas sobre cada G_k. Hace falta una recursión sobre la mezcla combinada H = Σ_k q_k(2ε)^k G_k, con coeficientes que dependen de ε y p, y en cada nivel aparece un parámetro de escala más. Es finita (profundidad ≤ 4), pero multivariada.
- **Observación [N].** G, G₁ y G₂ alcanzan su mínimo de bloque en el extremo derecho 2^j (j ≤ 16). Si se demuestra para G, todo se reduce a G(2^j) ≥ 0, que es racional y explícito. No encontré la prueba: el mismo acoplamiento aparece en la diferencia de bloque.
- **Estado.** El núcleo no está demostrado. La refutación de la Conjetura 5 sigue siendo numérica (exacta hasta 2^17).

## 2026-12-03 — Paquete de lectura
- Nota en inglés (DRAFT) y apunte en castellano. No hay matemática nueva: se reescriben los Teoremas 1–4 y 6 (este último como esbozo) y la Conjetura 5 queda como abierta.

## 2026-12-03 — Aplicación de revision_2.md (32ec1cf)
- `exp16` (propio, no importa `revision_2.py`): reproduce en aritmética exacta el contraejemplo al Lema 9 literal ((2,2,1,1,1,1) − (4,1,1,1,1), m=3, v=11, u0=4: −15/2097152). La forma corregida (suma sobre c ≥ 1 con ventana [c2^{m+1}+u0, (c+1)2^{m+1})) da 0 ahí y en una grilla de 24 casos; la literal falla en los 24; el núcleo |M| = 4 da 0.
- Lema 9 queda con la hipótesis |M_j| ≤ 4 (con k ≥ 1 quedan ≤ 3 colocados, suma < 2^{m+2}, sólo c ∈ {0,1}); la forma general corregida queda escrita debajo.
- Teorema 6 fortalecido: e₃(θ) ≤ e₃(φ) sin pedir Δe₂ = 0 (g(t) = 0 exacto en el umbral de orden 3). `exp16`: par (1/2, 1/8, (1/16)⁶) contra (1/4)⁴, Δe₂ = 5/256, Δe₃ = −5/2048, g(977) = 0, h₃ = 8p³, D < 0 exacto en 16u = 976·2^{m+1}, m = 3, 4, 5, con D/ε³ → 8Δe₃h₃.
- Hallazgo: la revisión dice que ese par cumple θ ≻ φ; no es así (incomparables por mayorización). No cambia el ejemplo.
- Redacción: lista de acarreos no exhaustiva, pero P(c ≥ 1 | 𝒜) = O(ε²) igual (argumento de dos colocados ≥ 2^m/(n−1)); "demuestra una consecuencia de la Conjetura 6".
