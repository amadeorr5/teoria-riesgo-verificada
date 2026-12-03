# 15 — Constantes de Stein para colas de la Poisson (Conjetura 4.2 de Liu–Xia)

**Estado:** En exploración (03/12/2026).
- Conjetura refutada en k = ⌈λ⌉, con un contraejemplo de forma cerrada: λ = 3/2, k = 2, G = 2,75E − 12,5E² < 0 con E = e^{−3/2}, lo que equivale a e^{3/2} < 50/11.
- Reformulación exacta como cota inferior de un cociente de Mills (Lema 1).
- La versión corregida (k ≥ λ+1) vale para k ≥ [(λ+1) + √((5λ+1)(λ+1))]/2 (Prop. 2). Ese umbral es lo que ya da la prueba de Lu–Tan–Xia (su enunciado pierde un factor 2). Lo nuevo es la reformulación (⋆) y el contraejemplo.
- **La conjetura corregida está probada completa (Teorema 11, PRUEBA §8):** C1− > C1+ para todo λ > 0 y todo entero k ≥ λ+1. La prueba combina papel, dos verificaciones con aritmética de intervalos (exp11, exp12) y el resultado de Szegő–Watson sobre θ_n de Ramanujan. Falta revisión; la parte "gap exponencial" no se trata.
- **Frontera exacta en k = ⌈λ⌉ (PRUEBA §9):** para k ≤ 200, C1− > C1+ ⟺ k − λ > c_k, con cero único (intervalos, exp14). c_k → c_∞ = (3π−4)/(6π−12) ≈ 0,79199 (Teorema 13, con Stirling y θ_n → 1/3) y c_k ≈ c_∞ − 0,2284/√k. Unicidad para k > 200: numérica. Pendiente de revisión.
- **Contraejemplo certificado en Lean** (`lean/Contraejemplo.lean`, sin `sorry`, axiomas estándar), a partir de las fórmulas cerradas del Lema 4.1(iii).
- **Fuentes cotejadas el 03/12/2026:** enunciados de Liu–Xia y umbral de LTX confirmados. No se encontró ninguna refutación previa; el survey de Novak (2026) no se pudo leer (ver Novedad).

**Inicio:** 2026-12-03 (radar R27)

## Enunciado
Y ~ Poisson(λ), h = 1[k,∞), y f es la solución de Stein λf(j+1) − jf(j) = h(j) − P(Y ≥ k). Liu–Xia definen C1−(λ,k) = sup_{i≤k−1}|Δf(i)|/P(Y≥k) y C1+(λ,k) = sup_{i≥k}|Δf(i)|/P(Y≥k).
- **Conjetura 4.2 (Liu–Xia, JAP 2020):** C1− > C1+ para todo k > λ, con una brecha que crece exponencialmente en k − λ.
- **Lo que se ataca:**
  - (a) Refutación en k = ⌈λ⌉.
  - (b) La versión corregida: C1− > C1+ para todo entero k ≥ λ + 1.
  - (c) La frontera en k = ⌈λ⌉: falla ⟺ k − λ < c_k, con c_k → c_∞ = (3π−4)/(6π−12) ≈ 0,792 (el radar decía 3/4).

## Novedad / estado del arte
- **Liu–Xia, cotejado** (arXiv:1906.10016, p. 17–18, versión descargada el 03/12/2026):
  - El Lema 4.1(iii) da C1−(λ,k) = F(k−1)/(kπ_k)·(1 − F(k−2)/F(k−1)·λ/(k−1)) y C1+(λ,k) = F(k−1)/(kπ_k)·(1 − F̄(k+1)/F̄(k)·k/λ), con k ∈ ℤ₊ y h = 1_{[k,∞)}.
  - La Conjetura 4.2 dice textualmente: "We conjecture that C1−(λ,k) > C1+(λ,k) for all k > λ and the gap increases exponentially as a function of k − λ."
  - La versión publicada en JAP no se pudo abrir.
- **Lu–Tan–Xia, cotejado** (arXiv:1810.04300, §2.4, p. 8): la Prop. 1 dice "When k ≥ (λ+1) + √((λ+1)(5λ+1)), we have C1−(λ,k) > C1+(λ,k)". Sus (22)–(23) coinciden con el Lema 4.1(iii).
  - La prueba de su Apéndice ya da k ≥ [(λ+1) + √((5λ+1)(λ+1))]/2, la mitad del umbral enunciado (revisión, `revision.md` §4).
  - El PDF no habla de fallas, pero la fuente LaTeX de LTX v2 (arXiv, 14/03/2024) tiene borradores comentados ("On a conjecture in [LX]: Old", "Old2" y una línea de la introducción) que dicen que la conjetura "does NOT hold in general". El argumento está equivocado: confunde el sentido de la conjetura y no da ningún contraejemplo. No es una refutación previa, pero muestra que los autores sospechaban de ella. Si se cita, debe ser como material no publicado.
- **Citas** (OpenAlex, 03/12/2026): hay 5 trabajos que citan a Liu–Xia.
  - Lu–Tan–Xia (MCAP 2026); Compound Poisson approximation (Probab. Surveys 2022); Birth, death, coincidences… (MCAP 2023).
  - Un artículo de *myresearchgo* (2025): su resumen trata de estadísticos de orden y no menciona la conjetura.
  - Novak, *Methods of Poisson approximation* (Probab. Surveys 23, 2026, 377–427). El texto completo no se pudo leer: Project Euclid devuelve vacío y no hay versión en arXiv. Su resumen menciona problemas abiertos, no la conjetura.
- La búsqueda web no encontró ningún contraejemplo previo.
- **Riesgo residual:** que el survey de Novak la discuta. Un revisor lo leyó desde un navegador y no encontró ninguna refutación (confianza moderada); otro no pudo acceder. **Queda para que Amadeo lo confirme** leyéndolo desde un navegador.
- El contraejemplo y el patrón (falla sólo en k = ⌈λ⌉) son del radar del 02/12/2026 (`relevamientos/radar/r27.md`, `lx*.py`).

## Plan de la demostración
1. Reformulación algebraica, G > 0 ⟺ (⋆) [hecho, PRUEBA §1].
2. Contraejemplo exacto y certificable en Lean (e^{3/2} < 50/11) [en papel, PRUEBA §2; falta Lean].
3. (⋆) lejos de la media [hecho para k ≥ k* = [(λ+1) + √((5λ+1)(λ+1))]/2, que es lo que da la prueba de LTX; PRUEBA §3]. Siguiente paso: con más términos de la serie, la zona de desvíos moderados x − λ ≫ √λ.
4. La ventana central x − λ = O(√λ), donde el margen absoluto de (⋆) tiende a π/2 − 4/3 ≈ 0,2375. Hacen falta cotas de tipo Ramanujan–Szegő (θ_n ∈ (1/3, 1/2)) para λ real, a partir de la representación integral r = λ∫_{−1}^0 e^{x log(1+u) − λu}du, s = λ∫_0^∞(…).

## Estado de la formalización
- `lean/Contraejemplo.lean` compila sin `sorry` (`lake env lean`, ≈ 1 min). `#print axioms` da `propext`, `Classical.choice` y `Quot.sound`.
  - Se define F̄ como `tsum` y se prueba F(n) + F̄(n+1) = 1 a partir de la serie de exp.
  - C1± se definen exactamente como en el Lema 4.1(iii) de Liu–Xia.
  - `contraejemplo` dice: 3/2 < 2 ∧ C1−(3/2, 2) < C1+(3/2, 2), y se prueba C1− = 4/9.
  - La única cota numérica es `Real.exp_one_lt_d9`, de la que sale e^{−3/2} > 11/50.
- `lean/Borde.lean` (Teorema 5, borde λ = n, k = n+1) compila sin `sorry`: n = 1 incondicional; n ≥ 2 condicional a Szegő–Watson, empaquetado como `borde : SzegoWatson → …`, con Stirling de Mathlib (PRUEBA §10). Revisiones 2 y 3 (`revision_2.md`, `revision_3.md`): todo correcto; θ_n → 1/3 y θ_n = 1/3 + O(1/n) se citan de Flajolet–Grabner–Kirschenhofer–Prodinger (1995).
- Fuera de Lean queda la identificación de C1± con sup|Δf|/P(Y≥k), que es el Lema 4.1(iii) del paper. Está chequeada numéricamente resolviendo la ecuación de Stein (`exp04`).

## Decisiones
- 2026-12-03: se abre como proyecto 15 (prover R10, por indicación del coordinador). Primero refutación + versión corregida; nota corta.

## Fuentes
- Q. Liu, A. Xia, *On moderate deviations in Poisson approximation*, J. Appl. Probab. 57(3) (2020) 1005–1027, arXiv:1906.10016, §4.
- Y. Lu, Y. Tan, C. H. Xia, *Relative Error of Scaled Poisson Approximation for Tail Distributions via Stein's Method*, MCAP (2026), arXiv:1810.04300, §2.4.
- P. Flajolet, P. Grabner, P. Kirschenhofer, H. Prodinger, *On Ramanujan's Q-function*, J. Comput. Appl. Math. 58 (1995) 103–116. **Cotejado el 03/12/2026** en la fuente TeX del preprint (`ramanuja.tex`, enlazada desde https://www.finanz.math.tugraz.at/~prodinger/abs_97.htm): es el **Teorema 2** (§4), θ = 1/3 + 4/(135(n+k)) con k entre 8/45 y 2/21, para todo n ≥ 0, con la misma definición de θ que usamos. No se cotejó la versión de revista (la numeración podría diferir).
