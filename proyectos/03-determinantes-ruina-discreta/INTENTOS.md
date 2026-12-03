# Intentos — Proyecto 03 (determinantes D_n, prima 2)

## Intento 1 (2026-12-02): fuentes y chequeo de novedad
- **Idea.** Leer el enunciado exacto y confirmar que sigue abierta.
- **Qué se hizo.** Leí arXiv:2102.06987v3 (la versión de la revista): definiciones (5), (6) y (8), Conjetura 1, Props. 6 y 7, Thms 2 y 3. Dato clave, su (17)–(18): y_n = h₀x_{n+1}, así que D_n = h₀(x_n x_{n+2} − x_{n+1}²), un Hankel 2×2. También revisé las citas en OpenAlex (8 trabajos, todos del grupo de Vilnius) y en Semantic Scholar (4), una búsqueda web y la tesis de maestría de D. P. Coffman (VU, dir. Grigutis). La tesis dice "stated as unproven" y propone la versión κ × κ (su Conjetura 2), verificada sólo numéricamente. También leí las Conjeturas 1 y 2 de Alencenovič–Grigutis (bi-estacional).
- **Resultado.** Al 02/12/2026 sigue abierta. No encontré ninguna prueba.
- **Decisión.** Atacar.

## Intento 2 (2026-12-02): interpretación probabilística y fórmula de producto — DEMOSTRADA
- **Idea.** Las funciones a_N(u) = P_u(entrar a [N,∞) en N sin ruina) y b_N(u) (en N+1) satisfacen la recurrencia de φ en u ≤ N−1, así que son combinaciones de x e y. Por lo tanto M_N · A_N = I, con A_N = [[a_N(0), b_N(0)], [a_N(1), b_N(1)]]. Como la caminata sube a lo sumo 2 por paso, pasar al nivel N+1 obliga a pasar antes por el nivel N, y eso da A_{N+1} = A_N S_N con S_N = [[α_N, β_N], [1, 0]]. Luego D_N = (−1)^N / Πβ_j con β_j ∈ [h₀, 1].
- **Qué se testeó.** `exp01` (700 leyes, N ≤ 23, racionales exactos, β_j calculado aparte con el sistema lineal de la cadena matada): 0 fallas, tanto en la conjetura como en la fórmula. `exp02a`: la identidad vale como identidad simbólica en h₀..h₃, N ≤ 5. `exp02c`: β_j → θ (la raíz negativa de H(s) = s²), en acuerdo con el Thm 3 de G–J.
- **Resultado.** **Conjetura 1 demostrada**, y más fuerte: |D_N| es no decreciente y el signo es (−1)^N, para toda ley con h₀ > 0 (no hace falta E Z < 2).
- **Decisión.** Escribir una versión puramente algebraica, apta para Lean, en `PRUEBA.md`.

## Intento 3 (2026-12-02): versión algebraica y prima κ general
- **Idea.** Sacar la probabilidad de la prueba: α_j, β_j se definen por la recursión de primer paso, β_j = h₀/(1−σ_j) y α_j = (h₁+τ_j)/(1−σ_j), con σ_j, τ_j armados con los productos P_{i,j} = S_i⋯S_{j−1}. Las cotas salen por inducción (matrices no negativas con filas que suman ≤ 1), y una identidad lineal muestra que las filas de P_{·,N} resuelven la recurrencia.
- **Qué se testeó.** `exp03` implementa la construcción tal como está en PRUEBA.md y verifica, en racionales exactos, el Lema 1, el Lema 2(d), M_N A_N = I y la fórmula de producto. Fueron 300 leyes, algunas defectivas, con N ≤ 18; además β algebraico = β probabilístico. 0 fallas. `exp02b`: κ = 3, 4, con D^{(κ)}_N = ((−1)^{κ−1})^N / Π p_{j,κ}, 0 fallas.
- **Resultado.** La prueba de PRUEBA.md es correcta y elemental. Para κ general la prueba es la misma, con matrices compañeras κ×κ; está esbozada en la Obs. 5 pero no escrita con detalle.
- **Decisión.** Siguientes pasos: (i) formalizar en Lean; (ii) escribir el caso κ general; (iii) mirar si la idea "inversa de la matriz fundamental = probabilidades de primera entrada, factorizada por niveles" resuelve también las conjeturas bi-estacionales (Alencenovič–Grigutis) y R3 (Gervė–Grigutis, Grigutis–Petkelis).

## Intento 4 (2026-12-02): formalización en Lean — COMPLETA
- **Idea.** En vez de la construcción recursiva de α, β, se toman fórmulas cerradas: c_{i,j} = (x_i y_{j+1} − y_i x_{j+1})/D_j y d_{i,j} = (y_i x_j − x_i y_j)/D_j. Se prueba por inducción en j el invariante "D_j ≠ 0, c, d ≥ 0, c + d ≤ 1" (PRUEBA.md §7). Así no hay recursión fuerte ni matrices.
- **Qué se hizo.** `lean/DeterminantesRuina.lean`, con Lean 4.36 y Mathlib v4.36. Lemas: `h0_D_succ`, `h0_cc_succ`, `suma_masas`, `inv_all`, `D_succ`, `grigutis_jankauskas` (para cualquier par x, y que cumpla la recurrencia) y `grigutis_jankauskas'` (con x, y definidas por recursión, `sol`, `sol_esSol`). Se compila con `lake env lean proyectos/03-determinantes-ruina-discreta/lean/DeterminantesRuina.lean`.
- **Resultado.** Compila sin `sorry` ni advertencias. `#print axioms grigutis_jankauskas'` da [propext, Classical.choice, Quot.sound]. Auditoría del enunciado: la recurrencia `EsSol` con n+2 coincide con (5)–(6). La hipótesis sobre h es más débil que pedir una pmf (alcanzan sumas parciales ≤ 1).
- **Decisión.** El resultado está verificado por máquina. Siguientes pasos: el caso κ general en Lean (con determinantes κ×κ, más pesado), la nota corta y el contacto con Grigutis.

## Intento 5 (2026-12-02): prima κ general (Conjetura 2 de la tesis de Coffman) — DEMOSTRADA (papel)
- **Idea.** Es la prueba de §7 con bases de κ vectores: W_{j+1} = (−1)^{κ−1} ((1−σ_j)/h₀) W_j.
- **Qué se hizo.** Escribí PRUEBA.md §8. `exp02b` la verifica (κ = 3, 4).
- **Resultado.** Queda probada la conjetura κ×κ de la tesis (no singularidad y monotonía con el patrón de signos según la paridad de κ).
- **Decisión.** No la paso a Lean por ahora (determinantes κ×κ; bastante más trabajo).

## Intento 6 (2026-12-02): conjeturas bi-estacionales (Alencenovič–Grigutis, arXiv:2104.14771) — B2 DEMOSTRADA, B1 MAL ENUNCIADA Y CORREGIDA
- **Idea.** Generalizar a cualquier núcleo matado que suba a lo sumo κ por paso (Teorema G, §9.1). La cadena bi-estacional en tiempos pares es de ese tipo, con κ = 4 si s₀ > 0 y κ = 3 si s₀ = 0 < s₁. Sus D_n son det[1, α, β, γ] = −W_n L(ρ_n)/s₀, donde L es la forma de su (7) y ρ_n(u) = P_u(llegar a [n, ∞)). Una cuenta con coordenadas da L(ρ_{n+1}) ≥ π_n L(ρ_n), y eso implica la monotonía de |D_n|.
- **Qué se testeó.** `exp04_biestacional.py` calcula D_n con las recurrencias del paper y, por separado, ρ_n y π_j con sistemas de absorción. Fueron 40 pares por caso, n ≤ 12, en racionales exactos. La fórmula da 0 fallas en ambos casos.
- **Resultado.** (a) **Conjetura 2 (s₀ = 0 < s₁) demostrada:** 1 < D̄₀ ≤ D̄₁ ≤ ⋯. (b) **La Conjetura 1 (s₀ > 0) tal como está impresa en arXiv v1 es falsa para toda ley:** D₀ = −(1+a+b+s₀)/s₀ < −1 (cuenta a mano con la tabla de la p. 5, confirmada en 40 de 40 casos). Lo que vale es la versión con los signos invertidos, que ya queda demostrada: −1 > D₀ ≥ D₂ ≥ ⋯ y 1 < D₁ ≤ D₃ ≤ ⋯, con lo que la no singularidad, que era lo que buscaban, sigue en pie.
- **Decisión.** Hay que conseguir la versión publicada (Comm. Statist. Theory Methods 2022) para ver si corrigieron el signo, y en la nota hablar de un "error de signo en el enunciado", no de un "contraejemplo".

## Intento 7 (2026-12-02): R3, reformulación del sistema (2.7) y chequeos
- **Idea.** Escribir las filas de (2.7) como evaluaciones de R(π; s) = T_N + Σ_{j<N} G_{X_N+X_1+⋯+X_{j−1}} T_j, que sale de la identidad Ĝ_N(G_{S_N} − 1) = R. Aquí Ĝ_N es la generatriz de la cdf de 𝓜_N y T_j es la "parte negativa" de G_{X_j}Ĝ_{j+1}, que depende sólo de las incógnitas π^{(j+1)}. La fila de (2.6) es R(π; 1).
- **Qué se testeó.** `exp05`: 150 casos (N = 2, 3; m_j ∈ {−3..0}). El sistema reformulado tiene siempre κ − 1 raíces + 1 fila = κ, su solución coincide con P(𝓜_j ≤ y) calculada por iteración de valores (los primeros desacuerdos venían de un bug en mi código, pmf en lugar de cdf, ya corregido, y de convergencia lenta con E S_N ≈ 0) y el valor singular mínimo relativo es ≥ 1.7·10⁻⁴. `exp06`: **el Lema 1 impreso tiene una errata de índices.** Con G_{X_N+X_1+⋯+X_0} := 1 en j = 1, (2.5) no se anula en las raíces (residuo ~16). Con el prefijo 1 en j = N, como en los bloques B_j de la matriz, sí se anula (residuo 10⁻¹⁴).
- **Resultado.** La reformulación es correcta y la matriz es no singular en todos los casos probados.
- **Decisión.** Probar la inyectividad: núcleo ⇒ solución armónica que tiende a 0 ⇒ solución nula.

## Intento 8 (2026-12-02): R3, prueba de la no singularidad — PRUEBA EN PAPEL (falta revisión)
- **Idea.** (Paso 0) Las κ incógnitas parametrizan biyectivamente las soluciones (g_j) de las relaciones g_j(x) = Σ_k p_k(j) g_{j+1}(x−k), x ≥ 0. Hace falta m_j ≤ 0, que es justo la condición para que (2.7) sea cuadrada. (Paso 1) Ĝ_N(G_{S_N} − 1) = R(π; s). (Paso 2) Si π está en el núcleo, Q = s^κR se anula en todos los ceros de P = s^κ(G_{S_N} − 1) en el disco cerrado. Esos ceros son finitos y los del borde son simples, con P′(ω) = ω^{κ−1}E S_N. Dividiendo en el álgebra de Wiener W⁺ (sólo se usa el primer momento) y con el lema de Wiener para 1/U, se obtiene Ĝ_N ∈ W⁺, de modo que g_N(x) → 0. (Paso 3) Se aplica el Teorema G al núcleo de un período K(x, y), que sube a lo sumo κ y cumple K(x, x+κ) = Π p_{m_j} > 0 porque m_j ≤ 0: |g_N(u)| ≤ max_r |g_N(n+r)| → 0. Entonces g ≡ 0 y π = 0.
- **Resultado.** Prueba escrita en `R3_PRUEBA.md`. **Vale bajo las hipótesis del paper más m_j ≤ 0. El número de filas (κ − 1 raíces) lo tomo de su ref. [6, Lema 4]; no lo reprobé.** Con soporte acotado el Paso 2 es elemental (función racional).
- **Decisión.** Mandarla a revisión independiente antes de darla por buena. Puntos delicados: el lema de Wiener en W⁺, la división por ceros del borde y la extensión del Teorema G con el estado 0 a la derecha.

## Intento 9 (2026-12-02): correcciones de la revisión independiente (revision.md, 3e1c91d)
- **Qué se hizo.**
  - PRUEBA.md: la obs. 3 aclara que 1 ≤ D₀ es una igualdad; en la obs. 5 se sacó "caso general pendiente" (ya está §8); en §9 la verificación ahora dice 40 pares y n ≤ 12, como en el log.
  - Lean: el ejemplo de cordura usa h = (1/3, 1/3, 1/3, 0, …), prueba las tres hipótesis (también la de sumas parciales, `hTercios_sum`) y le aplica `grigutis_jankauskas'`. Compila sin advertencias y los axiomas son los estándar.
  - Nota: en el abstract, "upward jumps ≤ κ"; la cita de AG completa (CSTM 52(17), 6161–6178, 2023); Coffman 2021, según la página de VU; el corolario bi-estacional queda marcado como esbozo; y una mención de las dos erratas de AG p. 6 (α_{n−3} en la recurrencia de ᾱ_n y 1/s₀ en la de δ̄_n), ninguna de las cuales afecta a D̄_n (exp04 usa la recurrencia corregida).
  - Novedad: leí Grigutis, AIMS Math. 2023 (arXiv:2208.04091) y no prueba la conjetura. Queda anotado en el README.
- **Resultado.** Todas las observaciones de la revisión quedaron resueltas. Sigue abierta la marca \VER sobre la versión publicada de AG (no tengo acceso).

## Intento 10 (2026-12-02): R3, cuenta de raíces sin citar [6]
- **Idea.** La inyectividad da ρ ≥ κ, donde ρ son las filas: los ceros de P en el disco cerrado, contados con multiplicidad. Para ρ ≤ κ: P_λ = s^κ(G_{S_N} − λ) con λ > 1 tiene κ ceros en el disco (Rouché). Cuando λ ↓ 1, cada cero interior de P atrae los suyos (Hurwitz). Cada cero del borde ω (simple) atrae uno estrictamente dentro del disco, cerca de ω(1 + t/E S_N); ahí se usa E S_N < 0 y Rouché en un disquito de radio εt.
- **Resultado.** ρ = κ, así que el sistema (2.7) es cuadrado sin necesidad de citar [6, Lema 4]. Está en R3_PRUEBA.md §5. Coincide con exp05: siempre κ − 1 raíces ≠ 1.
- **Decisión.** La prueba de R3 está completa en papel. Pendiente: revisión independiente.

## Intento 11 (2026-12-02): R3, correcciones de la revisión independiente (revision_R3.md)
- **Qué se hizo.**
  - Todo el teorema pasa a enunciarse sobre ℂ^κ: núcleo complejo en el enunciado y en el Paso 4, porque una inyección ℝ^κ → ℂ^ρ sólo daba κ ≤ 2ρ.
  - En el Paso 2 se agregó que U(ω) = P′(ω)/B′(ω) ≠ 0 en los ceros del borde.
  - En el Paso 0 la inducción bien fundada quedó escrita: nivel y, y dentro del nivel la cadena de m = 0, de largo < N.
  - Se corrigieron las l. 5 y 83, que dejaban afuera m_j > 0 cuando el paper sí lo usa (Ejemplo 1).
  - Se precisó la errata de (2.5): la prueba del Lema 1, la matriz y el Ej. 3 usan la convención correcta.
  - Se renumeró el "## 5." duplicado.
- **Resultado.** Los Pasos 0–4 quedan correctos según la revisión, con estas correcciones.

## Intento 12 (2026-12-02): R3, caso m_j > 0 por fusión de pasos — PRUEBA EN PAPEL (sin revisar)
- **Idea** (sugerida por el revisor y verificada acá).
  - El sistema reducido tiene κ incógnitas.
  - El núcleo no depende del punto base, porque R_{ℓ−1} = G_{X_{ℓ−1}}R_ℓ − T_{ℓ−1}(G_S − 1) y G_{X}(α) ≠ 0 en las raíces.
  - Si m_j > 0, se fusionan X_{j−1} y X_j. Con base en j − 1, T_Z^{fus} = T_{j−1}∘Φ, donde Φ: c_j = p^{(j)} * c_{j+1} es triangular con diagonal p_{m_j} > 0 entre los rangos [L_{j+1}, −m_{j−1}−m_j) y [L_j, −m_{j−1}), porque L_j = m_j + L_{j+1}. Los demás bloques y prefijos coinciden y T_j = 0.
  - Inducción en N hasta que todos los m sean ≤ 0.
- **Numérica.** `exp07_caso_m_positivo.py`: 60 casos con algún m_j > 0 (N = 2..4). Todos los sistemas reducidos son κ×κ y su solución coincide con la cdf verdadera; lo mismo vale después de fusionar. El valor singular relativo mínimo es 1.8e−3, con 0 problemas.
- **Resultado.** R3_PRUEBA.md §6: **la Conjetura 1 completa, en papel.** Falta una revisión independiente de §6.

## Intento 13 (2026-12-02): correcciones de la segunda revisión (revision_R3_2.md)
- La invariancia respecto del punto base (§6) ahora se justifica con la cuenta algebraica directa, R_{ℓ−1} = G_{X_{ℓ−1}}R_ℓ − T_{ℓ−1}(G_S − 1), multiplicando los prefijos P_{ℓ,k}. Ya no pasa por las Ĝ_ℓ, que con m_j > 0 pueden no existir. Se agregó el caso k = j − 1 de los L (L fusionado = L_{j−1}). En el estado se anota que §6 está revisado.
- **Resultado:** la Conjetura 1 de Grigutis–Petkelis queda probada completa en papel y revisada dos veces.
