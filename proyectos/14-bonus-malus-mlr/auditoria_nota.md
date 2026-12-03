# Auditoría de la nota contra la prueba — proyecto 14

**Fecha:** 2026-12-03. **Autor del trabajo auditado:** Amadeo Rodríguez Ribas (FCE-UBA, ORCID 0009-0006-9363-9605). Auditoría hecha con IA como herramienta, a pedido de Amadeo.

**Archivos comparados**
- Nota: `nota/main.tex` (commit `5fc193e`), `nota/refs.bib` (commit `5fc193e`).
- Prueba: `TEOREMA.md` (commit `6430e94`), `REDUCCION_h1.md` (commit `7fc12cd`), `README.md` (commit `5fc193e`), `lean/UnSiniestro.lean` y `lean/Contraejemplo.lean` (commit `c48842b`).
- Revisión: `revision.md` (commit `96892d6`, R26).
- Consulté `INTENTOS.md` (commit `5fc193e`) y `experimentos/exp02_buscar.py` para ver con qué precisión se hicieron las búsquedas.

**Lo que está bien (chequeado):**
- Las tres observaciones menores de revision.md:123–125 están aplicadas: "T(j,n) ≥ j" en el marco (l. 47) y en el Lema `lem:cut` (l. 59); "non-increasing" en lugar de "estrictamente" (l. 51, 74); "every pair $0<\lambda<\lambda'\le0.15$" (l. 33, 105). La comparación con Bin(2, q) del Ej. 6 (revision.md:120) también está (l. 105).
- Lema `lem:cut` y Teorema `thm:A` (ventanas [L_j, j], x₁ = ρ′/ρ ≥ 1, paso de ventana) coinciden con TEOREMA.md:20–37 y con revision.md:112–113.
- Teorema `thm:counter`: los pesos coinciden con las definiciones `w0`–`w4` de `Contraejemplo.lean`. La serie 1 − 2λ + (67/6)λ², w₃ = λ²/2 + 13λ³/6 y los cocientes (1; 2,05127; 4,16220; 4,83127; 4,63331) coinciden con revision.md:116–117. Las cotas de e^x con (2/9)x³ coinciden con revision.md:118.
- La lectura del paper coincide con TEOREMA.md:13–18 y revision.md:119: Teorema 4 con d ≥ 2, d = 1 de Ágoston–Gyetvai, Ej. 6 (binomial, vale) y Ej. 7 (ley no MLR).
- §`sec:open`: c_d, f(s), la fórmula del score, ϱ creciente por log-concavidad y la descomposición en M_t coinciden con REDUCCION_h1.md:7–18. La descripción combinatoria de b_{j,n} coincide con REDUCCION_h1.md:22 (L ≠ ∅, max L < min U), y la verifiqué desarrollando Π f(s_k). "Non-real roots" es la forma correcta de lo que REDUCCION_h1.md:25 dice como "no tienen raíces reales" (b_n(0) = 0, así que hay raíz real en 0).
- Lean (l. 138–139): `BonusMalusA.mlr` (hipótesis `L j ≤ j`, `Monotone L`, `0 < ρ ≤ ρ'`), `BonusMalus.estacionaria` y `BonusMalus.mlr_falla` existen con esos enunciados. La salvedad "Lemma~\ref{lem:cut} is outside Lean" está. El commit `c48842b` es el último que tocó los dos archivos Lean.
- Autoría: nombre, afiliación y ORCID correctos. La IA no figura como autora.

| # | Línea(s) .tex | Qué dice la nota | Qué dicen la prueba o la revisión | Tipo | Severidad |
|---|---|---|---|---|---|
| 1 | 40 (recuadro) vs 147 (AI use declaration) | Recuadro: "DRAFT pending the author's reading." Declaración: "All results, proofs and references were reviewed by the author, who takes full responsibility for the content." | Son incompatibles: el borrador está pendiente de lectura del autor (README.md:153). | autoría | media |
| 2 | 144 (Métodos), 108, 116 | "In double precision the higher classes have probabilities of order $10^{-20}$ and produce spurious violations, so all reported checks use high precision or exact arithmetic." | La búsqueda de 20 000 casos (l. 116) y la de K = 2, 3 (l. 108) son `exp02_buscar.py`, que trabaja en doble precisión (`import numpy as np`, `tail_ratio` en `float`, umbral −1e−9). TEOREMA.md:65 lo dice: "(`exp02`, punto flotante, con colas Poisson sumadas sin cancelación)". La afirmación de Métodos es falsa para esas dos búsquedas. | distinto | media |
| 3 | 40 (recuadro), 125, 133 | Recuadro: "The results passed one internal review round". Métodos: "Lemma~\ref{lem:cut}, Theorems~\ref{thm:A} and~\ref{thm:counter} and Proposition~\ref{prop:red} are proved here." | revision.md:6 revisó `TEOREMA.md` (corte, Teorema A, contraejemplo, Lean y Ej. 6/7). La Proposición `prop:red` y la descripción combinatoria de b_{j,n} vienen de REDUCCION_h1.md, escrito después (REDUCCION_h1.md:3: "TEOREMA.md queda como está, porque está en revisión"), y nadie los revisó. | falta salvedad | media |
| 4 | 33 (abstract) | "Both results are verified in Lean~4." | Para el Teorema `thm:A`, Lean cubre sólo la recursión de ventanas. El paso de la cadena a las ecuaciones de corte está sólo en papel (TEOREMA.md:39; revision.md:114; nota l. 138). El abstract no lo dice. | falta salvedad | baja |
| 5 | 33 (abstract), 51 | "the MLR property holds for every monotone transition rule"; "MLR holds for every monotone $T$" | El Teorema `thm:A` (l. 74) y TEOREMA.md:28 piden además T(j) > j para j < K (irreducibilidad). Con T(j) = j para algún j < K la cadena puede no ser irreducible, y el Lema `lem:cut` pide irreducibilidad. | falta salvedad | baja |
| 6 | 105 | "So MLR in \cite[Example~6]{AgostonPapp2025} is due to the uniform rule rather than to the claim law." | El Ej. 6 tiene 4 clases (TEOREMA.md:16) y la regla de la nota tiene 5 (K = 4). La comparación cambia la regla y también el número de clases, así que la atribución causal es una interpretación. revision.md:120 la propone, pero no aísla el efecto de la regla. | más fuerte | baja |
| 7 | refs.bib:5–17 | `AgostonPapp2025`: volume = {56}, number = {1}, pages = {89--100}, year = {2025}. | TEOREMA.md:9 da "en línea 04/09/2025". Si el volumen 56 de ASTIN Bulletin corresponde a 2026, el año del número impreso no es 2025. Datos exportados de Crossref: conviene verificarlos o escribir "published online 2025". | número | baja |

---

## Correcciones requeridas

1. **(1)** Hacer coherentes el recuadro y la declaración de IA: "All results, proofs and references will be reviewed by the author before submission; the author takes full responsibility for the content."
2. **(2)** Corregir Métodos: "the searches of Section~4 and of Section~\ref{sec:open} were run in double precision, with Poisson tails summed directly (no cancellation) and the cut recursion; the Theorem~A checks and the remark use 50--60 digits". Otra opción es repetir esas búsquedas en mpmath antes de afirmarlo.
3. **(3)** En el recuadro, decir que la Proposición `prop:red` y la descripción combinatoria de $b_{j,n}$ no pasaron por la revisión interna, o pedir esa revisión.
4. **(4)** En el abstract: "the core recursion of the first result and the certificate of the second are verified in Lean~4".
5. **(5)** En el abstract y en la l. 51, agregar "with $T(j)>j$ for $j<K$".
6. **(6)** En la l. 105, decir "suggests that" y aclarar que la comparación usa 5 clases y no 4. Otra opción es reformularlo sin atribución causal: "the same claim law, MLR in its parameter, violates MLR under a different (five-class) rule". Con 4 clases (K = 3) la búsqueda no encontró violaciones (l. 108), así que la comparación no se puede repetir con el mismo número de clases.
7. **(7)** Verificar volumen, número y año de `AgostonPapp2025` en la página de la revista.
