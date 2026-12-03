# Revisión independiente — Proyecto 21 (versiones (i) y (iii) de la conjetura de Chen–Liu–Liu–Wang, n = 2)

Fecha: 2026-12-03. Revisión del trabajo de Amadeo Rodríguez Ribas (ORCID 0009-0006-9363-9605) en `README.md`, `PRUEBA.md` y `lean/Contraejemplo.lean`.

Script propio: `experimentos/revision.py`, con salida en `experimentos/revision_salida.txt` ("RESULTADO: TODO OK"). No importa `exp01`–`exp04`.

## Resumen

**Los contraejemplos son correctos.** Las versiones (i) y (iii) de la conjetura son falsas con n = 2, y también lo es el enunciado principal dentro de una familia de escala. Cada uno de los tres ejemplos (U², escalonado y uniforme) alcanza por sí solo. Los tres los verifiqué con código propio.

La revisión encontró tres cosas para corregir:
- **Ubicación de la conjetura.** No es "§7": en arXiv:2007.12338v2 es la **Conjetura 1 de la Sección 9** ("Concluding remarks and open questions"). El `\label{conj4}` no es el número. He dice lo mismo.
- **Hipótesis del Teorema.** "c ≤ min(a,1)" está mal para a > 1: tiene que ser **c ≤ min(a, 2−a)**. Con a = 1,5 y c = 0,8 la forma cerrada no vale, y la desigualdad hasta se invierte. La conclusión no se afecta, porque basta un c.
- **Novedad.** El registro de He dice explícitamente que (i) y (iii) quedan sin resolver. La búsqueda no encontró otra cosa.

## (1) Fuente, definiciones e hipótesis

Bajé la fuente TeX de arXiv:2007.12338v2 (`MAFI-2020-0154.R1-…tex`).

| Afirmación del proyecto | Veredicto |
|---|---|
| Texto de la conjetura, (i), (ii) y (iii) (`PRUEBA.md` §0) | **Correcto, textual.** Principal: "For Λ ∈ Q_n and F ∈ M_D^n, D_n(F) ⊂ D_n(Λ ⊗ F)". (i): F ∈ M_D, λ, γ ∈ ℝ₊ⁿ, γ ≺ λ ⇒ D_n(F^{λ₁},…) ⊂ D_n(F^{γ₁},…). (ii): D_n(F₁,…,F_n) ⊂ D_n(F,…,F) con F⁻¹ = (1/n)ΣF_i⁻¹. (iii): λ ∈ Δ_n ⇒ D_n(F^{nλ₁},…) ⊂ D_n(F,…,F). También dicen "Both (i) and (ii) imply (iii)". |
| Ubicación: "§7", y en la versión publicada Conjetura 9.1 | **Corregir.** En arXiv v2 las secciones son 1 Intro, 2 mezclas de distribuciones, 3 mezclas de cuantiles, 4 cotas, 5 Pareto, 6 numérico, 7 aplicaciones, 8 discusiones técnicas, 9 conclusiones. La conjetura está en la §9, y es el único entorno `conjecture` activo, así que se numera **Conjetura 1**. Lo de "9.1" en la versión publicada lo dice He; no lo verifiqué. |
| F^λ es la ley de λX | **Correcto** (l. 732 del TeX). |
| M_D: "distributions with decreasing densities on their support" | **Correcto** (l. 629). El TeX no aclara si "decreasing" es estricto. U² (densidad 1/(2√x)) es estrictamente decreasing, así que el ejemplo principal no depende de esa lectura. El escalonado y el uniforme necesitan la lectura no estricta. Es la lectura natural: los autores tratan los uniformes en este contexto (Prop. 2, y Wang–Wang Th. 3.2 en su Ejemplo), y He usa "nonincreasing". |
| D_n | Es el conjunto de leyes de X₁+…+X_n con X_i ~ F_i. **Correcto.** |
| Λ ⊗ F (mezcla de cuantiles) y Q_n (doblemente estocásticas, l. 298) | **Correcto.** Con Λ = (1/2)𝟙𝟙ᵀ y F = (F^a, F^{2−a}), el cuantil promedio es ((a+2−a)/2)F⁻¹ = F⁻¹, así que Λ⊗F = (F,F). |
| ≺ (mayorización, l. 354): γ ≺ λ si y sólo si γ = Λλ con Λ ∈ Q_n | **Correcto.** (1,1) = ½𝟙𝟙ᵀ(a, 2−a), así que (1,1) ≺ (a, 2−a). |
| Dirección de las inclusiones | **Correcto.** En los tres casos se exhibe una ley en el lado "heterogéneo" (F^λ, o (F₁,F₂)) que no está en el lado homogéneo. Eso es lo que niega cada inclusión. |
| Lo que ya saben los autores | **Correcto.** El Ejemplo 1 (leyes de dos puntos, sin densidad) muestra que en general los conjuntos no son comparables. La Prop. 1 dice que C(F) = C(Λ⊗F). **Prop. 2** (`prop:uniform`; en el TeX es efectivamente la segunda proposición): uniformes, **n ≥ 3** y Λ = (1/n). La pregunta abierta es textual: "It remains unclear whether the same conclusion holds for n=2 or other choices of Λ". |
| Los contraejemplos cumplen las hipótesis | **Sí.** U²: estrictamente decreciente en (0,1]. Escalonado: las dos escaladas son decrecientes (`revision.py` E). Uniformes: densidad constante (no estricta, ver arriba). λ ∈ Δ₂ con n λ = (a, 2−a), a ∈ (0,2). |

## (2) Lema (`PRUEBA.md` §1) — **correcto**

- **(≤).** Sea μ(B) = P(X ∈ B, X+Y = c). Entonces μ ≤ G₁, y su reflejo es ≤ G₂. Como las dos leyes son absolutamente continuas, la densidad de μ es ≤ min(g₁(x), g₂(c−x)).
- **(≥).** Los restos son medidas positivas de igual masa, y el acoplamiento independiente de los restos normalizados es legítimo (si la masa del resto es 0, no hay nada que acoplar). Así el supremo se alcanza.
- **Consecuencia.** La ley T que se construye tiene átomo m(G) en c. Toda ley de D₂(H₁,H₂) tiene átomo ≤ m(H) < m(G) en c, así que T ∉ D₂(H₁,H₂). Es correcto.
- **Control.** Comparé el LP de celdas (exacto para densidades constantes por celdas alineadas con c) con ∫min en 200 casos escalonados decrecientes al azar. El error máximo es 2·10⁻¹⁶.

## (3) Teorema para F = ley de U² (`PRUEBA.md` §2)

| Afirmación | Veredicto |
|---|---|
| Derecha: m(F,F;c) = (2−√2)√c para c ≤ 1 | **Correcto.** Coincide con la cuadratura de mpmath. |
| Izquierda: √(2c)(√(1+s)−1)/s con s = √(a(2−a)) | **Correcto si c ≤ min(a, b), con b = 2−a.** Coincide con la cuadratura (error < 10⁻¹⁷) en 6 casos con a ∈ {0,05; 0,3; 0,5; 0,9; 1,4; 1,9}. La simplificación está verificada con sympy: √2(√(1+s)−1)/s con u = √a, v = √b. |
| Hipótesis "c ∈ (0, min(a,1)]" | **Error.** La prueba usa "c ≤ a y c ≤ b", y eso **no** sale de c ≤ min(a,1) cuando a > 1 (entonces b < 1). Contraejemplo: con a = 1,5, b = 0,5 y c = 0,8, la forma cerrada da 0,5346, pero la masa máxima real es 0,2831, **menor** que la de la derecha, 0,5239. Hay que poner **c ≤ min(a, 2−a)**. Pasa en el README, en `PRUEBA.md` §2 y en el docstring del Lean. La conclusión no cambia, porque basta un solo c, por ejemplo c ≤ min(a,b). |
| Desigualdad estricta para todo a ≠ 1 | **Correcto.** Con t = √(1+s) ∈ (1, √2), (√(1+s)−1)/s = 1/(t+1) > √2−1 (sympy), y s < 1 por AM-GM si a ≠ 1. En la grilla a = 0,001…1,999 la diferencia es positiva, y tiende a 0 cuando a → 1. |
| Cómo refuta (iii), (i) y la principal | **Correcto.** (iii): λ = (a/2, 1−a/2) ∈ Δ₂ da F^{2λ} = (F^a, F^{2−a}), y el lado derecho es D₂(F,F). (i): λ = (a, 2−a) y γ = (1,1) ≺ λ. Principal: Λ = ½𝟙𝟙ᵀ y **F** = (F^a, F^{2−a}) ∈ M_D², con Λ⊗**F** = (F,F). (ii) también falla, con F₁ = F^a y F₂ = F^{2−a}, aunque eso ya lo cubre He. |

## (4) Ejemplo escalonado (`PRUEBA.md` §3) — **correcto**

Con aritmética exacta (fractions) y celdas de 1/8:
- izquierda = 5/9 y derecha = 1/3, por ∫min y por el LP;
- las escaladas están normalizadas y son decrecientes.

La "lectura directa" también cierra: (1−Z₁)/3 con Z₁ en [1/4,1] tiene densidad 2 en [0,1/4] y masa 1/2, y X+Y = Z₁/2 + (1−Z₁)/2 = 1/2.

## (5) Uniformes: D₂(U[0,2/3], U[0,4/3]) ⊄ D₂(U,U) — **correcto**

- **LP propio.** Es un LP de dos átomos en celdas, exacto por alineación (2/3, 5/4 y 4/3 son múltiplos de 1/12). Con grillas 1/12, 1/24, 1/48 y 1/96, el máximo de P(X+Y ∈ {2/3, 5/4}) es **15/16 a la izquierda y 5/6 a la derecha**, a 12 decimales. Las dos cotas son alcanzadas.
- **Cuentas de `PRUEBA.md` §3b.** La construcción explícita (1/2 + 7/16 = 15/16) y la cota P(Sᶜ) ≥ 7/12 − 5/12 = 1/6 son correctas.
- **Argumento de la cota.** En S ∩ {U > 2/3} sólo puede ser V = 5/4 − U ∈ [1/4, 7/12). En S ∩ {U < 1/4} sólo puede ser V = 2/3 − U ∈ (5/12, 2/3]. Son eventos disjuntos, así que la suma de sus probabilidades es ≤ P(V ∈ [1/4, 2/3]).
- **Control.** Con un solo átomo no alcanza, porque D₂(U,U) contiene δ₁ (V = 1 − U). Por eso hacen falta dos átomos, como dice el texto.
- **Alcance.** Responde negativamente la pregunta textual de los autores para n = 2 con uniformes y Λ = ½𝟙𝟙ᵀ. Es la versión n = 2 del enunciado de su Prop. 2.

## (6) Lean — **compila y es fiel a lo que dice formalizar**

- `lake env lean proyectos/21-mezclas-cuantiles-escalas/lean/Contraejemplo.lean` termina sin errores ni `sorry`.
- `#print axioms` (en una copia en el scratchpad) da sólo [propext, Classical.choice, Quot.sound] para `nucleo`, `izquierda_gt_derecha` y `escalonado`.
- **Fidelidad.** `izquierda_gt_derecha` enuncia exactamente 2 − √2 < 1/√a + 1/√(2−a) − √a/(√2√(2−a)) − √(2−a)/(√2√a) para a ∈ (0,2) con a ≠ 1. Es m/√c de §2 antes de simplificar, verificado con sympy. `escalonado` es la desigualdad racional 1/3 < 5/9.
- **Alcance de la formalización.** El Lean sólo cubre el núcleo algebraico; el Lema 1 y las integrales están en papel, como dice el README. El docstring repite la hipótesis c ≤ min(a,1), que hay que corregir (sólo el comentario; los teoremas no dependen de c).

## (7) Novedad — **confirmada**

- **He (Zenodo, concept DOI 10.5281/zenodo.24669508, versión 24669509, 30/11/2026).** Bajé el PDF, de 5 páginas.
  - Su ejemplo es F₁ = U[0,2] y F₂ con densidad 1/2 en [0,1] y 1/4 en (1,3]. No son escalas de una misma ley.
  - Con Λ = ½ obtiene un átomo de 3/4 contra ≤ 2/3.
  - Refuta la principal y (ii), y escribe textualmente: "This counterexample leaves the common-shape scaling cases (i) and (iii) of the conjecture unresolved. It also lies outside the all-uniform setting of Chen et al.'s Proposition 3.4".
  - Por lo tanto, tanto (i) y (iii) como el caso uniforme con n = 2 quedan fuera de su trabajo.
  - He también ubica la conjetura en "Conjecture 1 in Section 9 of arXiv:2007.12338v2".
- **Búsqueda web (2026-12-03).** Busqué la conjetura, "quantile mixture aggregation set" y el título del paper. Sólo aparecen el paper, sus réplicas (RePEc, IDEAS) y trabajos relacionados sin relación con (i) ni (iii), como Blanchet et al. 2007.09320. No hay otra refutación visible.
- **Observación.** El método (un átomo vía ∫min) es el mismo tipo de obstrucción que usa He. La novedad está en aplicarlo a la familia de escala y en el caso uniforme con dos átomos. Conviene citarlo así.

## Correcciones pedidas

1. README y `PRUEBA.md` §0: "§7" debe decir **"Sección 9, Conjetura 1 (arXiv v2)"**.
2. README, `PRUEBA.md` §2 y el docstring de `Contraejemplo.lean`: cambiar **c ≤ min(a,1)** por **c ≤ min(a, 2−a)**. Si se quiere, agregar que para a > 1 y c ∈ (2−a, 1] la desigualdad puede invertirse (a = 1,5, c = 0,8).
3. Opcional: decir en §0 que M_D se lee "no creciente". El ejemplo U² vale aun en la lectura estricta.

## Veredicto global

(i) y (iii) son falsas con n = 2, y la prueba es correcta con la corrección 2. El caso uniforme con n = 2 también queda resuelto negativamente. No se encontró trabajo previo que lo cubra.
