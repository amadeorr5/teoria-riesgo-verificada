# 31 — KLW, pregunta 4: ¿una mezcla conjunta intercambiable resuelve el transporte con costo convexo bajo incertidumbre sobre K?

**Estado:** Respondida negativamente [D, certificados racionales exactos; caso n = 3 en Lean], **revisado** (verificación independiente asistida por IA, `revision.md`, 079975e: las 8 filas reproducidas con LP exactos propios sin imponer simetría, 16/16 certificados; caracterización n = 3 probada; Lean fiel). Caracterización general: Teorema D en `caracterizacion/CARACTERIZACION.md` [D, **revisado**: `revision_2.md`, 55a23c4, verificación independiente asistida por IA]; parte singular: Teoremas E y E′ [D, **revisado**: `revision_3.md`, d56b471]. **En 𝓕_U, f válida ⟺ cuadrática para todo n ≥ 3 y 2 ≤ k ≤ n−1.** (03/12/2026)
**Inicio:** 2026-12-03 (radar R33, commit 14fb3e7)

## Enunciado (texto literal de la fuente)
Fuente: T. Koike, L. Lin, R. Wang, *Joint mixability and notions of negative dependence*, Math. Oper. Res. 49(4) (2024) 2786–2802; arXiv:2204.11438v4 (e-print `JM_final.tex`, 03/01/2024), §6 (Conclusion), ítem 4:

> "Assuming homogeneous marginals, does an exchangeable joint mix solve problem \eqref{eq:mu_uncertainty1} for a general convex cost function $f$? In Theorem \ref{prop:average:var}, we showed that this holds true for quadratic cost. We also know that a joint mix is an optimizer for the general convex cost problem without uncertainty. These observations seem to hint at the possible optimality of some exchangeable joint mix for general convex cost under uncertainty, but we do not have a proof."

Contexto (§4 del TeX, "A multi-marginal optimal transport problem"). Todos los números de teoremas y proposiciones siguen la numeración del arXiv v4; la de la versión de MOR no está chequeada:
- Problema (eq:mu_uncertainty1): **minimizar** sup_{μ∈M} C_μ^f(X_1,…,X_n) **sujeto a X_i ~ F_i** (sobre *todos* los acoplamientos con esas marginales, no sólo sobre las JM), con C_μ^f(X) = Σ_{K⊆[n]} E[f(Σ_{i∈K} X_i)] μ(K), f: ℝ → ℝ convexa, F_i con segundo momento finito.
- M es un conjunto de probabilidades sobre 2^[n] ("uncertainty set"). Dos casos especiales que el paper destaca: M = todas las probabilidades (sup = max_{K⊆[n]} E f(S_K)) y M = las probabilidades soportadas en {|K| = k} (sup = max_{|K|=k} E f(S_K)). M **simétrico**: cerrado por permutaciones de [n].
- "Homogeneous marginals": F_1 = ⋯ = F_n = F. Que exista una JM exige que F sea n-completamente mixable (n-CM), hipótesis implícita en la pregunta.
- **Teorema 4** del arXiv v4 (label `prop:average:var`; es el que cita la pregunta): si F es n-CM con varianza finita y M es simétrico, toda JM NCD con matriz de correlación P_n* (en particular toda JM intercambiable) minimiza el problema con f(x) = x². La prueba: simetrizar, y el valor depende sólo de la correlación común ρ, creciente en ρ.
- **Teorema 5** (label `th:opt`): con n ≥ 3, F n-CM de media 0 y varianza positiva, los minimizantes de max_K E(S_K)² (y de max_{|K|=k} con k ∉ {1, n−1, n}) son exactamente las JM NCD con correlación P_n*. Es el resultado de unicidad; no es el que extiende la pregunta.
- Proposición 5 del arXiv v4 (label `prop:r1-1`): con M simétrico, para toda JM X hay una JM intercambiable que no es peor, para toda f medible. Así que "alguna JM intercambiable es óptima" ⟺ "alguna JM es óptima".

**Lectura del radar: correcta.** El caso n = 3 parece trivial, pero responde exactamente a lo preguntado: F n-CM, M simétrico, f convexa, minimización sobre todos los acoplamientos.

## Resultado

**Resultado principal [D].** La respuesta a la pregunta 4 es **no**, aun con f estrictamente convexa y suave, y aun con M = todas las probabilidades sobre 2^[n].

Reducción [D]: si M es simétrico, el sup es convexo e invariante por permutaciones en la ley de X, así que se puede simetrizar. Además, una JM simetrizada sigue siendo JM. Con M = {|K| = k}, el problema es entonces un transporte multimarginal clásico con costo c_k(x) = promedio sobre |K| = k de f(Σ_K x_i). Lo mismo vale restringido a las JM. Cotas inferiores por dualidad: potencial φ con Σ_i φ(x_i) ≤ c_k(x). Para M = todo, se usa minimax con pesos λ_k sobre los cardinales.

Contraejemplos, con valores exactos. En cada uno hay un acoplamiento intercambiable explícito y certificados duales racionales para los dos valores: el mínimo sobre todos los acoplamientos y el mínimo sobre las JM.

| n | F (uniforme en) | M | f | óptimo | mejor JM |
|---|---|---|---|---|---|
| 3 | {0,1,2} | \|K\| = 2 | (x−2)₊ | 2/9 | 1/3 (toda JM) |
| 3 | {0,1,2} | \|K\| = 2 | (x−2)₊ + x²/4 (estrictamente convexa) | 13/9 | 3/2 |
| 4 | {0,1,2,3} | \|K\| = 2 | (x−2)₊ | 13/12 | 10/9 |
| 4 | {0,1,2,3} | \|K\| = 3 | **3^x** | **531/2** | **270** |
| 3 | {−2,…,2} | \|K\| = 2 | 2^x | 179/120 | 31/20 |
| 3 | {−2,…,2} | \|K\| = 2 | 3^x | 307/135 | 121/45 |
| 3 | {−1,0,2} | **todo 2^[n]** | \|x\| | 10/9 | 4/3 |
| 4 | {−3/2,−1/2,1/2,3/2} (media 0) | **todo 2^[n]** | (x−3/2)₊ | 1/14 | 1/12 |

- Ejemplo mínimo, n = 3, F = U{0,1,2}, k = 2, f = (x−2)₊. En toda JM, X_i + X_j = 3 − X_l ~ U{1,2,3}, así que E f = 1/3 para todo par. El acoplamiento uniforme sobre las permutaciones de (0,0,2), (0,2,2) y (1,1,1), con masa 1/3 por órbita, tiene marginales uniformes y E f(X_i+X_j) = 2/9 para cada par. Es óptimo, con dual φ = (−2/9, 0, 4/9).
- Con f = x², todos los casos reproducen el Teorema 4: el mínimo coincide con el de las JM (14/3, 32/3 y 43/2, y 2 con M = todo).
- Con M = todo 2^[n], F ≥ 0 y f creciente, la JM es trivialmente óptima: S_K ≤ S_[n] = c, así que todo E f(S_K) ≤ f(c) ≤ E f(S_[n]). Los contraejemplos con M = todo necesitan soporte con signos mezclados o f no monótona.

**Caracterización, n = 3, F = U{0,1,2}, k = 2 [D, exp02].** Escribimos f (convexa en {0,…,4}) como afín + Σ_j d_j (x−j)₊, con d_j = Δ²f(j) ≥ 0. Entonces una JM es óptima **si y sólo si Δ²f(2) ≤ Δ²f(1) + Δ²f(3)**. El cono tiene rayos extremos (1,0,0), (1,1,0), (0,1,1) y (0,0,1). De los 22 vértices (18 leyes distintas de S_k, 20 desigualdades distintas), la única desigualdad que no es redundante viene del acoplamiento de arriba.
- Por ejemplo, las exponenciales r^x cumplen r² ≤ r + r³ y pasan, mientras que las (x−2)₊ fallan.
- Con soportes más grandes, la condición es más exigente: 2^x y 3^x fallan con n = 3 y U{−2,…,2}, y 3^x falla con n = 4 y U{0,…,3}.

**Barrido [N] (exp04, exp04b).**
- Familias probadas: (x−t)₊, |x−t|, e^{tx}, 2^x, 3^x, x⁴ y (x)₊³.
- Hay brechas en casi todos los casos con |K| = k fijo y 2 ≤ k ≤ n−1.
- No encontramos brechas con n = 4 y F = U{−1,0,1} (ni con {0,1,2}), ni con n = 5, F en {−1,0,1} con pesos (0,2; 0,6; 0,2) y k = 3.

## Paquete (2026-12-03)
- `nota/main.tex` (inglés, DRAFT). Las Secciones 2–3 (revision.md) y la Sección 4 (Teorema D en revision_2.md; Teoremas E′/E y el Corolario de caracterización en revision_3.md) están revisadas. La conjetura de la §4 pasó a teorema en 𝓕_U.
- `apunte/apunte_klw_costo_convexo.tex` (castellano).
- Paquete completo tras la revisión 3 (2026-12-03). Nada se manda sin el OK de Amadeo.

## Estado de la formalización
- `lean/KLWPregunta4.lean`, sobre ℚ: el caso n = 3 completo.
  - `jm_valor`: toda JM da 1/3.
  - `cota_inferior`: todo acoplamiento cumple promedio ≥ 2/9.
  - `acoplamiento_wstar`: el acoplamiento explícito da 2/9 en cada par.
  - `ninguna_jm_optima`: la conclusión.
- Compila sin `sorry` ni advertencias (`lake env lean`, Mathlib del repo, 2026-12-03; salida en `lean/compila_salida.txt`).

## Caracterización (`caracterizacion/CARACTERIZACION.md`) [D, revisado en revision_2.md]
- **Teorema D.** Sean n ≥ 3, 2 ≤ k ≤ n−1 y M = {|K| = k}. Para f convexa, si alguna JM es óptima para toda F n-CM de la clase 𝓕_U (mezclas de n uniformes de igual ancho), entonces la parte absolutamente continua de f'' es constante (D1). Con k = n − 1 eso equivale a que f sea cuadrática (αx² + βx + γ, α ≥ 0) (D2). Con parte singular, cerrado por el Teorema E′ (en 𝓕_U) y el Teorema E (en 𝓕_U′), revisados en revision_3.md: **en 𝓕_U, válida ⟺ cuadrática para todo 2 ≤ k ≤ n−1**. La implicación ⟸ vale para toda F n-CM de varianza finita: es el Teorema 4 de KLW. Con k = 1 o k = n, toda f convexa sirve.
- Prueba: cúmulos chicos alrededor de dos centros, un acoplamiento esférico (Arquímedes) y un desarrollo de segundo orden. Controles numéricos: car03 y car04.
- **Teorema E** (`caracterizacion/SINGULAR.md`) [D, **revisado**: `revision_3.md`, d56b471]: si f'' tiene parte singular no nula, para todo 2 ≤ k ≤ n−1 hay F = (1/n)Unif[p ± (k−1)h] + ((n−1)/n)Unif[p′ ± h], n-CM, en la que ninguna JM es óptima. Con (D1): en la clase 𝓕_U′ (pesos 1/n, anchos libres), válida ⟺ cuadrática para todo 2 ≤ k ≤ n−1. En 𝓕_U (anchos iguales) lo cierra el Teorema E′ para todo 2 ≤ k ≤ n−1. Controles exactos: car05 (x² + x₊, brecha 1/150 con n = 4, k = 2), car06. Queda como observación en la nota (E′ lo subsume).
- **Teorema E′** (`caracterizacion/ANCHOS_IGUALES.md`) [D, **revisado**: `revision_3.md`]: lo mismo con anchos iguales, poniendo k−1 cúmulos en p. Con (D1): en 𝓕_U, válida ⟺ cuadrática para todo 2 ≤ k ≤ n−1 (la conjetura de la §4 de la nota, probada en 𝓕_U). Control exacto: car07. En la nota es el Teorema `thm:sing`, con el Corolario `cor:char` (la conjetura pasa a teorema en 𝓕_U).

## Abierto
- Clases de marginales que no contienen a 𝓕_U (en una red, unimodales, una familia paramétrica fija). Toda clase de leyes n-CM con varianza finita que contenga a 𝓕_U (por ejemplo, con densidad) tiene la misma caracterización.
- M = todo 2^[n] y otros M simétricos: la caracterización no está hecha.
- Para una f fija (no cuadrática), describir las F para las que alguna JM es óptima. Para n = 3, U{0,1,2} y k = 2 está hecho (Δ²f(2) ≤ Δ²f(1) + Δ²f(3)).

## Decisiones
- 2026-12-03: reclamado por encargo del coordinador (radar R33). Primero se cotejó el enunciado en el TeX, por si había una mala lectura; no la había.

## Fuentes
- T. Koike, L. Lin, R. Wang, Math. Oper. Res. 49(4) (2024) 2786–2802; arXiv:2204.11438v4.
- Chequeo en Zenodo (radar): nada. El proyecto 19 trata otra pregunta del mismo paper (la §3, NA).
- Scripts del radar: `proyectos/relevamientos/radar/klw_q4*.py`.
