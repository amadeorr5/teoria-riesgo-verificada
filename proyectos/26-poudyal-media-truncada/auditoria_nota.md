# Auditoría de la nota contra la prueba — proyecto 26

**Fecha:** 2026-12-03. **Autor del trabajo auditado:** Amadeo Rodríguez Ribas (FCE-UBA, ORCID 0009-0006-9363-9605). Auditoría hecha con IA como herramienta, a pedido de Amadeo.

**Archivos comparados**
- Nota: `nota/main.tex` (commit `0f11f89`), `nota/refs.bib` (commit `5080a90`).
- Prueba: `PRUEBA.md` (commit `216be17`), `README.md` (commit `216be17`), `INTENTOS.md` (commit `5080a90`).
- Lean: `lean/ConjeturaPoudyal.lean` (commit `b7bc64e`), `lean/ConjeturaCompleta.lean` (commit `c8215f6`).
- Revisión: `revision.md` (commit `6320852`), que revisó `PRUEBA.md` en b7bc64e y `ConjeturaPoudyal.lean`.

**Lo que está bien (chequeado):**
- Ventana (ec. `eq:window`) con c_{r+1} ≤ c_m, fórmula (gTt1) y definiciones de A₁, B₁, A₂, B₂, u_l, v_i, z_r: coinciden con PRUEBA.md:10–15 y con revision.md:33–37. Las citas literales del paper ("due to the intense nature…" y "The function g_{tT}(θ) is strictly increasing") coinciden con PRUEBA.md:16 y revision.md:38. El papel de la conjetura en el Teorema 1 del paper y el caso excluido coinciden con PRUEBA.md:17–18 y revision.md:39–40.
- Lemas `lem:mix`, `lem:tp2` y `lem:mean`, Teorema `thm:main` y Corolario `cor:poudyal`: coinciden con PRUEBA.md:36–94. La hipótesis "meets at least two groups with positive length" y "t<c_l or r>l" es la corrección 1 de revision.md:178.
- Remark `rem:edge` (t = c_l, r = l, g constante, la conjetura literal falla y no es el caso que excluye el autor): coincide con revision.md:109–119. El intervalo de unicidad vacío (Remark Limits) es la corrección 4 de revision.md:181. L_∞ = (t+T)/2, L₀ y la errata u_l/A₁ = 0/0 coinciden con PRUEBA.md:104–106 y revision.md:144–150.
- Ejemplo lognormal: la tabla coincide dígito a dígito con PRUEBA.md:116–118 y con el recálculo independiente de revision.md:152.
- Lean, revisado línea por línea:
  - `grep` de `sorry`, `admit`, `axiom`, `native_decide` y `unsafe` en los dos archivos: 0 coincidencias.
  - `ConjeturaCompleta.lean`: `numPaper` y `denPaper` (l. 166–177) transcriben literalmente N* y H* de (gTt1), con l = j+1, r = j+1+d, A₂ = (c_{r+1}−T)/(c_{r+1}−c_r), B₂, A₁ y B₁ correctos. `den_eq` y `num_eq` son el Lema 1. `conjetura_1` (l. 256–259) supone `StrictMono c`, c_j < t ≤ c_{j+1}, c_{j+1+d} < T ≤ c_{j+2+d}, `t < c (j+1) ∨ 1 ≤ d` y 0 < θ < θ′, y concluye `gPaper … θ < gPaper … θ'`. Es exactamente el Corolario `cor:poudyal` a partir de la fórmula literal, como dicen la nota (l. 27, 142) y README.md:155.
  - `tp2_exp` usa Cauchy (`exists_ratio_hasDerivAt_eq_ratio_slope`), y `media_estricta` es la identidad de doble suma. Coinciden con la l. 142.
- Novedad: la nota no dice más que PRUEBA.md:20–26 ni que revision.md:168–174. El título y el abstract no dicen que la técnica sea nueva.
- Recuadro y declaración de IA: la revisión fue hecha por "an independent AI agent … not a human referee"; "No human referee has checked this work, and the author has not yet read this draft. All results … will be reviewed by the author before any submission". Methods (l. 142) también aclara que el chequeo fue "AI-assisted … not a human referee". No hay contradicciones entre el recuadro y la declaración.
- Autoría: nombre, afiliación y ORCID correctos. La IA no figura como autora.

| # | Línea(s) .tex | Qué dice la nota | Qué dicen la prueba o la revisión | Tipo | Severidad |
|---|---|---|---|---|---|
| 1 | 27 (abstract), 34 (recuadro), 142 (Methods) | Abstract: "For the exponential case the full statement, starting from the paper's formula, has been checked in Lean~4 with Mathlib." Recuadro: "The proof passed an internal review …". Methods: "the whole statement of Corollary~\ref{cor:poudyal}, starting from the literal formula \eqref{eq:g}, is formalised in Lean~4 … Lemma~\ref{lem:mix} is proved by telescoping and reindexing." | La revisión cubrió sólo `ConjeturaPoudyal.lean` (revision.md:3, :22: "El Lema 1 no está en Lean, como se declara"; :139). `ConjeturaCompleta.lean` (c8215f6), que tiene el Lema 1 y `conjetura_1`, nunca pasó por la revisión. Que compila sin errores y con axiomas estándar lo afirma sólo README.md:155, sin una compilación independiente; yo no la compilé. La nota no dice que esa parte de la verificación no tuvo revisión. | falta salvedad | media |
| 2 | 16 (título) | "A proof of Poudyal's conjecture on the linearised truncated mean for grouped data" | Tal como está enunciada, la conjetura es falsa en el caso borde t = c_l, r = l (revision.md:115; PRUEBA.md:92; nota l. 112). El abstract lo aclara ("whenever the window meets at least two groups"), pero el título no. | más fuerte | baja |
| 3 | 34 (recuadro) | "That review checked the mixture identity symbolically in all boundary configurations" | revision.md:44–53: grilla genérica con m = 6, todos los 1 ≤ l ≤ r ≤ 5 y cuatro posiciones, es decir 60 casos. Methods (l. 142) lo dice bien ("with up to six groups"); el recuadro omite ese límite. | más fuerte | baja |
| 4 | 96 (`thm:main`) | "Then $g_{tT}$ is nondecreasing in $\theta$." | PRUEBA.md:85: "g_{tT} es no decreciente en {θ : F_G(T) − F_G(t) > 0}". Para una familia MLR general el denominador puede anularse (por ejemplo, con soporte acotado) y g no está definida. El Lema `lem:mix` sí pide "nonzero denominator". | falta salvedad | baja |
| 5 | 127 (Scope, punto 3) | "If $T>c_m$ … the truncated ogive density still has a nondecreasing likelihood ratio in $x$, so its mean is still nondecreasing in $\theta$." | Es una observación de la revisión, fuera del alcance del paper y sin numérica propia (PRUEBA.md:112). revision.md:73: "Es una observación fuera del alcance del paper. Si se menciona, que sea como tal." La nota la presenta sin decir que queda fuera del enunciado del paper ni que es sólo un esbozo. | falta salvedad | baja |
| 6 | 48 | "the linearised population mean is \cite[eq.~(gTt1)]{Poudyal2024}" | "gTt1" es la etiqueta interna del TeX de arXiv (PRUEBA.md:11; INTENTOS.md:177), no el número de ecuación de la versión publicada en *Risks*, que es la que cita refs.bib. Un lector no puede ubicar "(gTt1)" en el artículo. | número | baja |
| 7 | 27, 84 | El abstract describe la prueba ("weights that are totally positive of order two") y el Lema `lem:tp2` cita a Karlin para la fórmula de composición, pero la nota no dice en ningún lugar que la técnica sea clásica. | PRUEBA.md:26: "La herramienta que usamos (TP2 y orden de razón de verosimilitud, al estilo de Karlin) es clásica. Lo nuevo es solo la observación de que alcanza." revision.md:174: "La observación de que la técnica (TP2 / Karlin) es clásica y lo nuevo es aplicarla es honesta y debe quedar así." | crédito-novedad | baja |

**Observación sobre el Lean (no sobre la nota).** Los docstrings de `ConjeturaCompleta.lean` (l. 10–12 y 253–255) dicen "la ventana no está contenida en un solo grupo (t < c_l o r > l)". Es la paráfrasis que revision.md:111 señaló como no equivalente. La hipótesis formal `hdos` es la correcta, así que el teorema está bien; conviene cambiar el texto por "corta al menos dos grupos en longitud positiva".

---

## Correcciones requeridas

1. **(1)** En el recuadro y en Methods, decir que la formalización completa (`ConjeturaCompleta.lean`, Lema 1 incluido) no pasó por la revisión interna, que sólo revisó el núcleo `ConjeturaPoudyal.lean`. Otra opción es hacer revisar y compilar ese archivo (con `#print axioms PoudyalCompleta.conjetura_1`) antes de circular la nota.
2. **(2)** Cambiar el título a "… holds whenever the window meets two groups" o "A proof of Poudyal's conjecture (outside a degenerate case)".
3. **(3)** En el recuadro, escribir "in all boundary configurations with up to six groups".
4. **(4)** En el Teorema `thm:main`, agregar "on $\{\theta: \text{denominator}>0\}$".
5. **(5)** En el punto 3 de Scope, agregar "(outside the setting of \cite{Poudyal2024}; a sketch)".
6. **(6)** Citar el número de ecuación de la versión publicada en *Risks*, o escribir "the formula for $g_{tT}$ in \cite[Sect.~…]{Poudyal2024}".
7. **(7)** Agregar una frase como la de PRUEBA.md:26: "The tools (TP2 kernels, likelihood-ratio order) are classical \cite{Karlin1968,SS2007}; the contribution is the observation that they suffice." Hoy `SS2007` está en refs.bib pero la nota no lo cita.
8. **(Observación)** En los docstrings de `ConjeturaCompleta.lean`, cambiar "no está contenida en un solo grupo" por "corta al menos dos grupos en longitud positiva".
