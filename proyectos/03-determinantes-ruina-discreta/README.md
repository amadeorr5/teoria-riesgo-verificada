# 03 — Determinantes D_n en el modelo de riesgo discreto con prima 2 (conjetura de Grigutis–Jankauskas)

**Estado:** Completo (sin `sorry`): prueba en `PRUEBA.md` y formalización en `lean/DeterminantesRuina.lean`
**Inicio:** 2026-12-02

## Enunciado
W(n) = u + 2n − Σ_{i≤n} Z_i, con Z_i i.i.d. en ℕ₀, h_k = P(Z = k) y h₀ > 0. Las sucesiones x_n, y_n se definen por x₀ = 1, x₁ = 0, y₀ = 0, y₁ = 1 y f_n = (f_{n−2} − Σ_{i=1}^{n−1} h_{n−i} f_i)/h₀. Sea D_n = x_n y_{n+1} − x_{n+1} y_n. **Conjetura 1** (Grigutis–Jankauskas, Results Math. 77 (2022) 204; formulada antes en Grigutis–Šiaulys, Symmetry 12 (2020) 2111): para todo n, 1 ≤ D_{2n} ≤ D_{2n+2} y D_{2n+3} ≤ D_{2n+1} ≤ −1.

**Resultado (02/12/2026):** D_N = (−1)^N / (β₀β₁⋯β_{N−1}) con β_j ∈ [h₀, 1], donde β_j es la probabilidad de que, desde u = j y antes de la ruina, el excedente supere por primera vez el nivel j saltando a j+2. De ahí sale la conjetura, y algo más fuerte: |D_N| es no decreciente en N. Vale para toda ley con h₀ > 0, sin pedir E Z < 2. La misma prueba sirve para la prima κ general (Conjetura 2 de la tesis de Coffman, VU, en PRUEBA.md §8) y, más en general, para cualquier cadena matada que suba a lo sumo κ por paso (Teorema G, §9). Con eso se prueba la Conjetura 2 de Alencenovič–Grigutis (bi-estacional, s₀ = 0) y una versión corregida de su Conjetura 1: tal como está impresa en arXiv v1 falla en n = 0 por un error de signo.

## Novedad / estado del arte
- Antes de este trabajo estaba probado sólo si Z no toma valores impares (Prop. 7 de G–J), si Z es Bernoulli o geométrica (Thm 2) y en forma asintótica (Thm 3). Los autores escriben que la no anulación de D_n para todo n "seems to be a non-trivial problem".
- Citas al 02/12/2026: OpenAlex da 8 trabajos que citan el paper (Grigutis, Šiaulys, Jankauskas, Gervė, Nakliuda, Alencenovič) y ninguno lo prueba; Semantic Scholar, lo mismo. La tesis de maestría de D. P. Coffman (VU, dir. Grigutis) extiende la conjetura a κ × κ y sólo la verifica numéricamente. Ver INTENTOS.md, intento 1.
- Grigutis, *AIMS Math.* 8 (2023), doi:10.3934/math.2023260 = arXiv:2208.04091 ("Distribution of shifted discrete random walk and Vandermonde matrices"). La versión publicada cambió de título: según Crossref es "Exact expression of ultimate time survival probability in homogeneous discrete-time risk model", AIMS Math. 8(3) (2023) 5181–5199; arXiv enlaza ese DOI (chequeado el 03/12/2026). Leí el texto completo de arXiv v1 el 02/12/2026: **no prueba la Conjetura 1**. La menciona en la introducción ("aiming to prove that provided determinant 2×2 never vanishes") y deja de lado los D_n: calcula φ resolviendo sistemas tipo Vandermonde armados con las raíces de s^κ = G_X(s). No hay prueba previa conocida. No revisé si la versión publicada en AIMS difiere de arXiv v1.

## Plan de la demostración
1. Interpretar M_N^{-1} como matriz de probabilidades de "primera entrada a [N, ∞)" (en N o N+1) desde u = 0, 1.
2. Factorizar por niveles: A_{N+1} = A_N S_N, con det S_N = −β_N.
3. Versión algebraica sin probabilidad (Lemas 1 y 2 de PRUEBA.md), pensada para Lean.

## Estado de la formalización
- Archivo: `lean/DeterminantesRuina.lean`. Teorema final: `grigutis_jankauskas'`. Sin `sorry`; los únicos axiomas son propext, Classical.choice y Quot.sound.
- Compilar: `lake env lean proyectos/03-determinantes-ruina-discreta/lean/DeterminantesRuina.lean` (desde la raíz del repo).

## Decisiones
- 2026-12-02: se numera 03 (las entradas "02-recursion-panjer" y "03-stop-loss-ruina" del índice eran planes viejos y no tenían carpeta).
- 2026-12-02: se prefiere la prueba algebraica (productos de matrices 2×2 no negativas con filas que suman ≤ 1) a la probabilística, porque se formaliza sin cadenas de Markov.

## Fuentes
- A. Grigutis, J. Jankauskas, *On 2×2 determinants originating from survival probabilities in homogeneous discrete time risk model*, Results Math. 77 (2022) 204, doi:10.1007/s00025-022-01736-y, arXiv:2102.06987v3.
- A. Grigutis, J. Šiaulys, *Recurrent sequences play for survival probability of discrete time risk model*, Symmetry 12 (2020) 2111.
- A. Alencenovič, A. Grigutis, *Bi-seasonal discrete time risk model with income rate two*, Comm. Statist. Theory Methods (2022), arXiv:2104.14771 (Conjeturas 1 y 2, versión bi-estacional 3×3 / 2×2).
- D. P. Coffman, *On n × n recurrent determinants originating from survival probabilities in homogeneous discrete time risk model*, tesis de maestría, Universidad de Vilnius (dir. A. Grigutis), epublications.vu.lt elaba:193202981.

## R3 (misma familia): Conjetura 1 de Grigutis–Petkelis (arXiv:2607.11275)
- `R3_PRUEBA.md`: prueba en papel de la no singularidad de la matriz (2.7) bajo E S_N < 0. §§0–5 cubren m_j ≤ 0 (con revisión independiente, `revision_R3.md`, y sus correcciones ya aplicadas). §6 cubre el caso general, con el sistema reducido y fusión de pasos, revisado en `revision_R3_2.md`. También documenta una errata de índices en el Lema 1 (2.5) del paper. Experimentos: `exp05`–`exp07`. No está en Lean.
- **Corolario (03/12/2026): Conjetura 1 de Gervė–Grigutis**, MSTA 11(3) (2024) 323–357, doi:10.15559/24-VMSTA249 (no singularidad de la matriz (16), modelo multiestacional con prima κ). Es el caso m_j = −κ de R3, vía X_j ↦ X_j − κ: la matriz (16) es diag(α_k^κ/(1−α_k), 1) por la (2.7), con las columnas en el mismo orden. Sólo usa §§0–5 y no hace falta que las raíces sean simples. **Estado: derivado; el mapa de notación se chequeó con un cálculo independiente asistido por IA** (`chequeo_gerve_grigutis.md`, commit b150c4f: 66 instancias exactas; recontrolado con código aparte en 40 instancias, todas las filas iguales). Ninguno de los 3 trabajos que citan a GG la resuelve (OpenAlex y Semantic Scholar, 03/12/2026). Está en la nota `nota/grigutis_petkelis.tex` (§4, Corolario 4.1) y en el apunte.
- **Numeración cotejada el 03/12/2026 en el PDF de arXiv:2607.11275v1** (texto extraído con pdftotext): Conjetura 1 (p. con "remains elusive"), sistema (2.7), identidades (2.5)–(2.6), Note 1, Lemma 1, Example 1 ([7, Ex. 2]) y la referencia [6] = Gerve–Grigutis (Lemma 4). La versión HTML de arXiv numera distinto ("Conjecture 2.3", "(12)"); las notas usan la numeración del PDF.
