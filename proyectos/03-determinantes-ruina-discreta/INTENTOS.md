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
