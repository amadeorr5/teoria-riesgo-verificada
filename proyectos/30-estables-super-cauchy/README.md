# 30 — Estables positivas y la clase super Cauchy (radar R32)

**Estado:** **Nuestro, sin antecedente encontrado (a re-chequear antes de cualquier envío):** con α = 24/25 y 97/100, Z_α no es super Cauchy [D, asistido por computadora, con intervalos], así que la conjetura de Müller falla dentro de la familia positiva α < 1; umbral α* ≈ 0,95534 [N]; super Cauchy para todo α ≤ 1/2 [D, PRUEBA_4]. **Pruebas alternativas de resultados de Paiva** (zenodo.24467497 v2, 23/11/2026, Prop. 3.6, a citar): Lévy es super Cauchy (Prop. 2); ninguna S(1,β), β ∈ (0,1], es super Cauchy, y S(1,β) no crece en ≤_skew con β (Teoremas 4 y 7). Detalle de lo hecho: Umbral numérico α* ≈ 0,95534 [N]. Lévy (α = 1/2) es super Cauchy [D]. Para α ≤ 1/2, reducción a la hipótesis (M) [D + N]. Super Cauchy para todo α ≤ 1/2 [D] (`PRUEBA_4.md`; antes α ≤ 0,4867 en `PRUEBA_2.md`). Ninguna S(1,β) con 0 < β ≤ 1 es super Cauchy, β* = 0 [D] (`PRUEBA_3.md`: descomposición Cauchy + S(1,1) y cola izquierda con término log y/y²). Sin revisión. Ver `PRUEBA.md`.
**Paquete (2026-12-03):** revisión independiente en `revision.md` (commit 7e3c805), sin errores matemáticos. Nota en inglés DRAFT en `nota/main.tex` + `refs.bib`; apunte de estudio en `apunte/apunte_estables_super_cauchy.tex`. Encuadre: nuestros son el Teorema 1 (α = 24/25, 97/100), el Teorema 8 (α ≤ 1/2, dado Simon 2011) y α* [N]. Lo de índice uno y Lévy se acredita a Paiva; nuestras pruebas quedan como alternativas. PRUEBA.md l. 110 corregida: la cita de Bobkov–Chistyakov se reemplaza por el Lema 5.
**Inicio:** 2026-12-03

## Enunciado
- Orden de transformación convexa (van Zwet): F ≤_skew G si G⁻¹∘F es convexa.
- X es super Cauchy si C ≤_skew X, con C la Cauchy estándar, F_C(x) = 1/2 + arctan(x)/π. Equivale a que X = φ(C) con φ creciente y convexa.
- Müller (ASTIN 2025, arXiv:2411.10139, Sección 4) pregunta si toda estable de D⁻ es super Cauchy. Las estables de D⁻ son S(α,1) con α < 1 y S(1,β) con β ≥ 0. Ahí dice que hay experimentos numéricos a favor con α < 1.
- Criterio (6) del paper: con densidades, C ≤_skew G si y sólo si r = sin²(πG)/(πg) es no decreciente. Viene de f_C(F_C⁻¹(u)) = sin²(πu)/π.
- Parametrización: E e^{−tS} = e^{−t^α}. Coincide con S(α,1) de Nolan, parametrización 1, salvo escala, y ≤_skew es invariante por afines crecientes.

## Novedad / estado del arte
(Ver INTENTOS.md, 2026-12-03.) OpenAlex da 18 citantes. Leímos las versiones de arXiv de los que podían tocar el tema: 2606.22884, 2609.25452, 2505.01739, 2511.00764, 2507.16265, 2603.07842, 2611.27485 y 2512.07787. Ninguno trata la pregunta de las estables. Müller, después, publicó sólo arXiv:2609.26398 (el caso discreto, otra pregunta).

**Zenodo (2026-12-03): hay antecedente parcial.** Ver `proyectos/relevamientos/prior_art_zenodo.md`, sección "Proyecto 30".
- **Paiva, zenodo.24467497 v2 (23/11/2026).** Prop. 3.6, escondida en un paper sobre consistencia temporal de medidas de riesgo, sin referato y no verificada por nosotros línea por línea.
  - (a) Prueba analíticamente que **Lévy es super Cauchy**.
  - (b) Prueba que **S(α,β₁) no es ≤_skew S(α,β₂)** para todo α ∈ (0,2) y todo −1 < β₁ < β₂ ≤ 1. En particular, **ninguna S(1,β) con β ∈ (0,1] es super Cauchy.** La prueba es asintótica y usa la cola derecha (término log y/y²).
  - Esto **implica** nuestro Teorema 4 (S(1,1)), el Teorema 7 y la Proposición 2. **Ya no son nuevos**: quedan como pruebas alternativas y hay que citar a Paiva.
- **Sin antecedente encontrado:**
  - Z_{24/25} y Z_{97/100} no son super Cauchy (Teorema 1, familia positiva α < 1).
  - El umbral α* ≈ 0,95534.
  - Super Cauchy para todo α ≤ 1/2 (Teoremas 6 y 8).
  - Paiva no compara la Cauchy con Z_α para α < 1.
- **Disjuntos:** He 24666273 y Anónimo 24547383 (asimetría de van Zwet respecto de la mediana, no el orden ≤_skew), Anónimo 24729341 (|estables| y mayorización; también disjunto del proyecto 05), Anónimo 24530818 (cópulas L_p) y Wang–Guo 22866335 (leyes discretas en D⁻).

## Fuentes
- A. Müller, "Some remarks on the effect of risk sharing and diversification for infinite mean risks", ASTIN Bulletin (2025), doi:10.1017/asb.2025.10054; arXiv:2411.10139v2.
- Radar R32 (PLAN.md, commit 7e0c631).
