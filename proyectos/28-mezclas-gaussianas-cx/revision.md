# Revisión — PRUEBA.md (Proyecto 28: el acoplamiento gaussiano de Jourdain–Pagès no es necesario)

Fecha: 2026-12-03. Revisión independiente del trabajo de Amadeo Rodríguez Ribas (ORCID 0009-0006-9363-9605). Archivo revisado: `PRUEBA.md` en el commit c8aaa26. Script propio: `experimentos/revision.py`. Salida: `experimentos/revision_salida.txt` (**TODO OK, 28 chequeos**). No usa `exp01`–`exp04`.

## Veredicto general

**La Proposición 1 y el Teorema 2 son correctos.** Para λ ∈ [π/√3, 2), y en particular para λ = 19/10, vale X ≤cx Y_λ y falla (1.5). La respuesta a Q1 es negativa, como dice el texto.
- El certificado de Farkas certifica la infactibilidad de (1.5) tal como la definen los autores.
- Las covarianzas de rango uno están permitidas en el marco del paper (𝒮₊(d), semidefinidas).
- Además, el ejemplo **sobrevive** si se suma δI a todas las covarianzas (δ chico), así que no depende de la degeneración.

Correcciones menores:
- La cita de Jourdain–Pagès (l. 15) se refiere a (1.7) contra (1.5), no a Q1. Hay que reformularla.
- El párrafo "Por qué no es gaussiano" (l. 79) contiene una afirmación sin prueba.

## (1) El paper y la pregunta

Leí el TeX de arXiv:2410.07958v1 (`convexordergaussian2.tex`) y el de arXiv:2610.07404 (`convex_order_0510.tex`). Ninguno de los dos se versiona.

- **Numeración.** En el TeX, `\theequation` = sección.número y el contador no se reinicia. La introducción tiene 3 ecuaciones numeradas (defocv, condconvjp, cc). Por lo tanto, en el Teorema 1.1 (`proprinc`, §1), correl = (1.4), inecov = **(1.5)**, compccgg = **(1.6)** e inegsqrt = **(1.7)**. **Coincide** con PRUEBA.
- **(1.5)** (inecov), literal: ∃Γ ∈ 𝒮₊(nd) con Σ ≤ (p₁I_d,…,p_nI_d)Γ(p₁I_d,…,p_nI_d)* y Γ_{(i−1)d+1:id,(i−1)d+1:id} = Σ_i. Coincide con l. 9.
- **(1.6)**: ∀x_i con Σp_ix_i = 0, 𝒩_d(0,Σ) ≤cx Σp_i𝒩_d(x_i,Σ_i). Coincide con l. 10.
- **(1.7)**: √(ξ*Σξ) ≤ Σp_i√(ξ*Σ_iξ) ∀ξ. Coincide con l. 11.
- **Hipótesis.** "Let n ≥ 2, Σ, Σ₁,…,Σ_n ∈ 𝒮₊(d)", es decir, **semidefinidas**. Las Σ_i de rango uno están permitidas. Al definir 𝒩_d(ξ,Σ) se dice explícitamente "symmetric positive semi-definite".
- **Orden convexo** (defocv): μ ≤cx ν, para medidas con primer momento finito, si ∫φdμ ≤ ∫φdν para toda φ: ℝ^d → ℝ convexa. "Orden centrado" es (1.6) con x_i = 0, que es el que trata PRUEBA.
- **Qué dicen los autores sobre la necesidad de (1.5).** Escriben: "Even if we have not been able to exhibit an example where the necessary condition is satisfied but the sufficient condition is not, we believe that the latter is stronger than the former."
  - La "necessary condition" es (1.7) y la "sufficient" es (1.5): en la introducción la suficiente es el acoplamiento gaussiano y la necesaria viene de φ = |ξ*x|.
  - **La frase no plantea Q1.** Plantea si (1.7) ⇒ (1.5), y eso ya lo resolvió Zenodo, porque (1.7) ⇏ orden ⇏ (1.5).
  - Q1 (¿el orden centrado ⇒ (1.5)?) es una pregunta más fina y natural:
    - El Teorema 4 de Guéant la responde que sí para n = 2. Después de la prueba agrega: "the sufficient condition of Jourdain and Pagès is also necessary", incluso con covarianzas singulares.
    - Su conclusión dice: "The case of mixtures with n≥3 centred Gaussian components remains open… We do not propose a conjecture".
    - El registro de Zenodo dice que no decide si el orden puede valer sin (1.5).
  - **Veredicto: la pregunta está bien planteada, pero la l. 15 sugiere que JP la formularon, y no es así.** Sugiero escribir: "JP sólo prueban la suficiencia de (1.5) y creen que (1.5) es más fuerte que (1.7); Guéant prueba la necesidad para n = 2 y deja abierto n ≥ 3; Zenodo deja explícitamente abierto si el orden puede valer sin (1.5)".
- **Guéant (arXiv:2610.07404).** Los contadores de teorema son independientes y el de dos componentes es el cuarto `theorem`, así que es el **Teorema 4** "Two-component Gaussian mixtures": para d ≥ 2 y Σ, Σ₁, Σ₂ ∈ 𝒮₊^d, X ≤cx Y ⇔ X ≤_{proj-cx} Y.
  - La necesidad de (1.5) para n = 2 está en el párrafo posterior.
  - La descripción de la l. 16 ("con n = 2 todo es equivalente, y en particular (1.5) es necesaria") es **correcta**.

## (2) Proposición 1

| # | Afirmación (línea) | Veredicto | Detalle |
|---|---|---|---|
| 2a | (1.7) ⇔ λ ≥ √3 (l. 37, 40) | **Correcta** | Σ\|cos(θ−α_i)\| es cóncava entre sus ceros (θ = α_i + π/2), así que el mínimo está en un cero y vale √3. S1: numérico y exacto. |
| 2b | Reducción a correlaciones (l. 42) | **Correcta** | Γ ⪰ 0 con bloques λ²u_iu_iᵀ es la covarianza de un vector gaussiano con Z_i = λu_ig_i y Var g_i = 1. Toda correlación R da un Γ admisible. Entonces (1.5) ⇔ ∃R de correlación con (λ²/9)URUᵀ ⪰ I. |
| 2c | Marco ajustado, G² = (3/2)G (l. 44) | **Correcta** | S2, simbólico. |
| 2d | Certificado: Λ = I, y = (λ²/6)·1, diag(y) − (λ²/9)G ⪰ 0, Σy = λ²/2 < 2 (l. 45–46) | **Correcta, y certifica (1.5) tal como está definida** | Autovalores {λ²/6, 0, 0} (sympy, λ simbólico). Para R de correlación: (λ²/9)tr(GR) ≤ tr(diag(y)R) = Σy, porque R_ii = 1 y el producto de traza de dos PSD es ≥ 0. Entonces tr((λ²/9)URUᵀ − I) ≤ λ²/2 − 2 < 0 y la matriz no es PSD. Es el dual estándar de (1.5) restringido a bloques de rango uno: Y_i = (y_i/λ²)u_iu_iᵀ. Control independiente: max_R λ_min((λ²/9)URUᵀ), optimizado sobre el elíptopo, da **exactamente λ²/4** para λ = 1,5; 1,9; 2; 2,3. Con eso, (1.5) ⇔ λ ≥ 2 sin pasar por Farkas. |
| 2e | λ ≥ 2: R = G (l. 47) | **Correcta** | UGUᵀ = (UUᵀ)² = (9/4)I. |
| 2f | Versión racional y cifras de exp04 (l. 31, 49) | **Correctas** | Recalculadas: autovalores {361/600, 0, 0} y brecha 39/200. Las condiciones son invariantes por x ↦ Mx invertible. |

**Robustez (agregado mío, S3).** Con bloques completos, Y_i = (y/λ²)u_iu_iᵀ + M_⊥v_iv_iᵀ, y = λ²/6 + η, η = (2 − λ²/2)/6 y M_⊥ = 5, el certificado es **estrictamente** factible en ℝ⁶ (λ_min = 3,3·10⁻³ para λ = 1,9). Sigue certificando la infactibilidad de (1.5) para Σ = (1+δ)I y Σ_i = λ²u_iu_iᵀ + δI con 0 ≤ δ < 0,0072. Como el orden convexo se preserva al sumar N(0,δI) independiente a los dos lados, **el contraejemplo vale también con covarianzas definidas positivas**. Sugiero agregarlo, porque responde de antemano la objeción de la degeneración.

## (3) Teorema 2

| # | Paso (línea) | Veredicto | Detalle |
|---|---|---|---|
| 3a | Hexágono, radio interior √3/2, e(θ)/(aλ) dentro ⇔ λ ≥ π/√3 (l. 58–59) | **Correcto y justo** | \|e/(aλ)\| = π/(2λ) ≤ √3/2 ⇔ λ ≥ π/√3. S4: con λ = 1,8 < π/√3, α+β = 1,0077 > 1 en θ = π/6. |
| 3b | α = 2sin(π/3−φ)/(√3aλ), β = 2sin φ/(√3aλ), α+β = 2cos(φ−π/6)/(√3aλ) ≤ 1 (l. 60–61) | **Correcto** | Recalculado a mano: e(φ) = α′(1,0) + β′(1/2, √3/2) da β′ = 2sin φ/√3 y α′ = cos φ − sin φ/√3 = (2/√3)sin(π/3−φ). S4: error < 10⁻¹² en 20000 ángulos, para λ = π/√3; 1,9; 2,5. Las probabilidades son ≥ 0. |
| 3c | Σ P(I=i,S=s\|X) s u_i = e(Θ)/(aλ) (l. 66) | **Correcto** | La tercera recta con signo ±1 equiprobable aporta media 0. |
| 3d | E[Y\|X] = X (l. 68–69) | **Correcto** | V es independiente de (X, I, S) y E\|cos V\| = 2/π = a. S4: error < 10⁻¹² para cada θ. |
| 3e | P(I=i) = 1/3 (l. 71) | **Correcto** | Más fuerte: P(I=i, S=s) = 1/6 para los 6 pares, por integración en θ (desvío 3·10⁻¹⁷). |
| 3f | S simétrico dado I (l. 72) | **Correcto** | θ ↦ θ+π manda el sector k al k+3: misma recta, signo opuesto, mismos α y β. (I, S) depende sólo de Θ y de una aleatorización independiente, así que es independiente de (R, V). |
| 3g | g \| I ~ N(0,1) (l. 73) | **Correcto (densidad rehecha, sin Monte Carlo)** | R\|cos V\| tiene densidad f(t) = ∫_0^{π/2}(2t/π)e^{−t²/(2cos²w)}/cos²w dw, con r = t/cos w. S4 verifica que f = 2ϕ (semi-normal) con error 4·10⁻¹⁵. Un signo simétrico independiente da N(0,1). Equivale a ver que (R cos V, R sin V) es gaussiano estándar. Como (I, g) tiene la ley "I uniforme y g ~ N(0,1) independiente", Y = λu_Ig tiene exactamente la ley de la mezcla. |
| 3h | Dirección de Strassen (l. 75) | **Correcta** | Si E[Y\|X] = X, Jensen condicional da Eφ(X) ≤ Eφ(Y) para φ convexa, que es X ≤cx Y (X la menor). No hace falta el recíproco de Strassen. Los dos tienen primer momento finito, como pide la definición. |
| 3i | λ = 19/10: 3λ² = 10,83 ≥ π² (l. 77) | **Correcto** | |
| 3j | "Con P(I=i\|X) constante, la mejor elección es la gaussiana y exige λ ≥ 2" (l. 79) | **Sin prueba** | Es plausible, pero no está demostrado que ningún acoplamiento no gaussiano con índice independiente de X funcione para λ < 2. Sugiero marcarlo como heurística o borrarlo. No afecta al teorema. |

## (4) Numérica independiente (S5, S6)

- **Monte Carlo del acoplamiento** (10⁶ muestras, semilla propia, λ = 1,9):
  - P(I=i) = (0,3328; 0,3340; 0,3332).
  - KS de g\|I contra N(0,1) con todas las muestras: p = 0,14; 0,99; 0,04.
  - E[Y−X\|celda] en 60 celdas polares: máx \|z\| = 3,28, compatible con 120 tests.
  - Cov(Y) ≈ 1,81·I = (λ²/2)I.
- **Funciones convexas de prueba a λ = 1,9**, por cuadratura determinista: polar en X, Gauss–Legendre en las rectas de Y. El error medido de la cuadratura es ~10⁻⁵, por el pliegue en 0. Todas dan Eφ(Y) − Eφ(X) > 0:
  - norma: +0,263;
  - (\|x\|−1)₊: +0,324; (\|x\|−2)₊: +0,229;
  - \|x\|²: +1,61; \|x\|³: +7,19;
  - gauge del hexágono en las dos orientaciones: +0,134 y +0,369;
  - max(\|x₁\|,\|x₂\|): +0,252;
  - (\|x·e(π/6)\|−1)₊: +0,199.
- **Búsqueda adversarial** sobre máximos de 6 afines (pendiente máxima 1, Nelder–Mead con 6 reinicios, reevaluada con la cuadratura fina; error de la cuadratura fina 7·10⁻⁶):
  - λ = 1,9: el mínimo es −0,000000, o sea 0 dentro del error. El ínfimo verdadero es 0, porque las afines dan igualdad.
  - Control λ = 1,6 < √3: la misma búsqueda encuentra −0,0837, una violación clara. Las pruebas tienen poder.
  - λ = 1,75 está en la zona [√3, π/√3), donde PRUEBA conjetura que el orden vale. La búsqueda tampoco encuentra violación (−0,000000). Es evidencia débil a favor de esa conjetura, no una prueba.

## (5) Novedad

- Citas de arXiv:2410.07958 en Semantic Scholar (consulta del 2026-12-03): arXiv:2610.11528 (Jourdain), arXiv:2610.07404 (Guéant) y arXiv:2506.23981.
  - Busqué "mixture" en el TeX de 2610.11528: sólo usa el resultado de Guéant para n = 2.
  - Guéant deja n ≥ 3 abierto.
  - 2506.23981 trata proyecciones de Wasserstein en el orden convexo, otro tema.
- El registro de Zenodo dice que no decide la cuestión.
- Una búsqueda web no encontró ejemplos con n ≥ 3 de orden convexo sin (1.5).
- **Veredicto:** hasta donde pude buscar, el resultado parece nuevo. La búsqueda no es exhaustiva: puede haber trabajos no indexados o posteriores a octubre de 2026.

## Resumen de veredictos
1. Planteo y citas: **correctos**, salvo la l. 15, que atribuye a JP una pregunta que no formulan literalmente. Guéant, Teorema 4: confirmado.
2. Prop. 1: **correcta**. El certificado vale para (1.5) tal como está definida, y las covarianzas de rango uno están permitidas (𝒮₊). Además es robusto a +δI.
3. Teorema 2: **correcto** en todos sus pasos (descomposición, martingala, ley exacta de Y, dirección de Jensen/Strassen). La l. 79 es heurística.
4. Numérica independiente: **consistente**.
5. Novedad: **probable**, con búsqueda no exhaustiva.

## Archivos
- `revision.md` (este archivo)
- `experimentos/revision.py`
- `experimentos/revision_salida.txt`
