# 29 — Ventana unilateral cerca de la media para leyes log-cóncavas (Conjetura 1.3 de Pinelis)

**Estado:** En exploración (03/12/2026): contraejemplo en Lean (conocido); C1 y C2 numéricas. La conjetura es falsa, pero **la refutación ya está publicada** (Newton, Zenodo, 28/10/2026, y He, Zenodo, 01/12/2026). Lo que queda abierto es el valor exacto de I(δ).
**Inicio:** 2026-12-03

## Enunciado
Sea L el conjunto de las variables X con densidad log-cóncava, EX = 0 y EX² = 1. Sea I(δ) = inf_{X∈L} P(0 < X < δ).

**Conjetura 1.3 de Pinelis**, transcripta del código fuente de arXiv:2602.06804v1, que es la única versión:
> Let Y be a r.v. with the standard exponential distribution, so that Y−1 ∈ L. Then for each real δ>0, min_{X∈L} P(0<X<δ) = P(0<Y−1<δ) = e^{−1}(1−e^{−δ}), and hence min_{X∈L} f_X(0) = e^{−1}.

- **Hipótesis.** Son las de L y nada más: no pide simetría ni monotonía, el centro es la media, el soporte es libre y vale para todo δ > 0.
- **Coherencia con el mismo paper.** El paper prueba P(0<X<δ) ≥ δ/(72(1+4.19δ)) y f_X(0) ≥ 1/72, y cita a Bobkov–Ledoux (Prop. B.2): f_X(0) ≥ 1/(e√3) ≈ 0.212. La uniforme en [−√3, √3] cumple todo eso: f(0) = 1/(2√3) ≈ 0.2887.
- **Conclusión.** La lectura del radar era correcta y la conjetura es falsa tal como está escrita.

## Novedad / estado del arte (chequeado el 03/12/2026)
- **T. Newton**, *A Uniform-Distribution Counterexample to Proposed Log-Concave Concentration Extremal Bounds*, Zenodo, **28/10/2026**, doi:10.5281/zenodo.23717323. Es anterior a He. Según el resumen del registro (no leí el PDF):
  - refuta **las dos** igualdades de la Conjetura 1.3 con la uniforme estandarizada;
  - da el **umbral exacto** de longitud de la ventana para esa comparación, es decir, nuestro δ*;
  - muestra que la obstrucción persiste para densidades log-cóncavas suaves y estrictamente positivas.
  - Lo encontró el barrido de antecedentes del 03/12/2026 (`proyectos/relevamientos/prior_art_zenodo.md`).
- **Z. He**, *No shifted exponential minimizes a finite one-sided log-concave window*, Zenodo, 01/12/2026, doi:10.5281/zenodo.24701515 (preprint de 5 páginas, CC BY). Ya hace lo siguiente:
  - **(i)** Refuta la conjetura para **todo** δ > 0 finito, con la exponencial truncada a la derecha y estandarizada.
  - **(ii)** Responde la parte de la densidad con Fradelizi (1999, Thm. 8, ec. (6)): f_X(0) ≥ 1/√12, con igualdad en la uniforme. Por lo tanto la pregunta (a) del radar no es nueva.
  - **(iii)** Prueba que δ/√12 · 20^{−16δ} ≤ I(δ) ≤ δ/√12 para δ ≤ 1/16.
  - **(iv)** Muestra que la uniforme tampoco minimiza ninguna ventana finita.
  - **(v)** Deja abiertos explícitamente el valor exacto de I(δ) y sus minimizadores.
- **I. Pinelis**, *Exact bounds on the distribution function of isotropic log-concave distributions*, arXiv:2610.10289 (v3, 09/10/2026). Su teorema `th:2-piece` (el primero de la §2 del código fuente) dice que para H semicontinua inferiormente y con crecimiento a lo sumo e^{s|x|}, s<1, se cumple inf_L ∫H dμ = inf_{L_2} ∫H dμ, y el ínfimo se alcanza. Acá L_2 son las densidades de **dos trozos exponenciales**. H = 1(0<x<δ) cumple esas hipótesis, así que **I(δ) es un problema de 3 parámetros y se alcanza**. El Corolario cor:b reduce además a las familias de un parámetro L_1 ∪ L_{2,∞} (H del tipo 1_{[b,∞)}), pero eso no se aplica directo a la ventana: R = H − cuadrática puede tener hasta 6 cambios de signo, y la prueba necesita a lo sumo 4.

## Resultados (03/12/2026)
- **[D, Lean] Contraejemplo** (no es nuevo, ver arriba). Está en `lean/UniformeContraejemplo.lean`, con 0 `sorry` y sólo los axiomas estándar [propext, Classical.choice, Quot.sound]. Compilado con `lake env lean` (Lean v4.36.0, Mathlib v4.36.0). Prueba que la densidad uniforme en [−√3, √3]:
  - es log-cóncava;
  - integra 1, tiene media 0 y segundo momento 1;
  - cumple f(0) = 1/(2√3) < e⁻¹;
  - cumple P(0 < X < 1/10) = (1/10)/(2√3) < e⁻¹(1 − e^{−1/10}).
- **[N] Umbral de la uniforme (ya está en Newton, Zenodo 28/10/2026).** La uniforme le gana a la exponencial exactamente para δ < δ* = 0.5062157662796987…, la raíz de δ/(2√3) = e⁻¹(1 − e^{−δ}), calculada con mpmath a 30 dígitos. Igual pierde contra I(δ) para todo δ.
- **[N] Búsqueda en L_2** (`experimentos/exp01_dos_trozos.py`, salida en `exp01_salida.txt`):
  - Tomé δ ∈ {0.05, 0.1, 0.25, 0.5, 0.75, 1, 1.25, 1.5, 2, 3, 5, 8} y corrí Nelder–Mead con 100 arranques por cada tipo de soporte (finito–finito, finito–∞, ∞–finito).
  - **El mínimo sobre L_2 coincide con el mínimo sobre L_1 en todos los casos**, con diferencia ≤ 10⁻⁹. Los óptimos de dos trozos degeneran a un solo trozo (α = −β) o a un quiebre en el borde.
  - El minimizador es siempre una **exponencial truncada decreciente**. En la escala (−1/2, 1/2), su pendiente es c*(δ) ≈ −0.216, −0.433, −1.08, −2.12, −4.09, −8.19 para δ = 0.05, 0.1, 0.25, 0.5, 1, 2.
  - L_{2,∞} (Laplace asimétrica) nunca gana: su ínfimo es el límite exponencial.
  - Valores: I(0.1) ≈ 0.0287778, I(0.5) ≈ 0.1343761, I(1) ≈ 0.2284434, I(2) ≈ 0.3179621, I(3) ≈ 0.3495636. Con δ → ∞ se acerca a e⁻¹ desde abajo y queda por debajo de la exponencial, como dice He.
- **[D dentro de L_1, cálculo simbólico]** (`experimentos/exp02_serie_F1.py`, sympy). En la familia L_1 cerca de la uniforme:
  - P = δ/√12 + cδ²/24 + c²(√3δ/360 + √3δ³/432) + O(c³δ²).
  - Por lo tanto min_{L_1} P(0<X<δ) = δ/√12 − (5√3/96)δ³ + O(δ⁵), con c* = −(5√3/2)δ + O(δ³).
  - Esto mejora el O(δ²) de He *dentro de L_1*. Para toda la clase L es una conjetura (C2).

## Conjeturas
- **C1 [N].** Para todo δ > 0, I(δ) = min_{c∈ℝ} W(c, δ), donde W es la probabilidad de la ventana para la exponencial truncada e^{cy}·1(0<y<1), estandarizada. El mínimo se alcanza con c < 0, es decir, con densidad decreciente, y es estrictamente menor que la exponencial y que la uniforme.
- **C2 [N].** I(δ) = δ/√12 − (5√3/96)δ³ + O(δ⁴) cuando δ → 0.

## Lo que falta para probar C1
- Por el Teorema th:2-piece de Pinelis (arXiv:2610.10289), alcanza con excluir minimizadores en L_2 \ (L_1 ∪ L_{2,∞}).
- La regla de multiplicadores de Lagrange, como en su prueba del Teorema 4-zeros, da R = 1_{(0,δ)} − q. Acá q es cuadrática. R tiene que tener ≥ 2 cambios de signo a cada lado del quiebre y anularse en un extremo finito.
- R puede tener hasta 6 cambios de signo (dos raíces de q fuera de la ventana, dos saltos y dos raíces de q − 1 adentro), así que contar cambios de signo no alcanza. Hace falta usar las condiciones de segundo orden o la geometría de la configuración con 6 cambios: q cóncava, q(0), q(δ) ∈ (0, 1), soporte (r₁, r₂).
- Excluir L_{2,∞} parece fácil: su ínfimo es el límite exponencial, que L_1 mejora estrictamente (He).

## Decisiones
- 2026-12-03: no se reclama el contraejemplo como nuevo, porque está en Newton y en He (Zenodo) y la uniforme es un caso de Fradelizi. El proyecto apunta a la pregunta abierta, I(δ) exacto.

## Fuentes
- I. Pinelis, *One-sided concentration near the mean of log-concave distributions*, Math. Inequal. Appl. 29 (2026), doi:10.7153/mia-2026-29-09; arXiv:2602.06804v1 (código fuente bajado el 03/12/2026).
- I. Pinelis, arXiv:2610.10289v3 (código fuente bajado el 03/12/2026).
- Z. He, Zenodo 10.5281/zenodo.24701515 (PDF bajado el 03/12/2026, md5 93abb118…).
- M. Fradelizi, *Hyperplane sections of convex bodies in isotropic position*, Beiträge Algebra Geom. 40 (1999) 163–183, Thm. 8. Lo cito a través de He; no cotejé el original.
