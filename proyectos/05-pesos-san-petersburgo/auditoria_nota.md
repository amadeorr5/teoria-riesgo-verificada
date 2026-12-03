# Auditoría de la nota contra la prueba — proyecto 05

**Fecha:** 2026-12-03. **Autor del trabajo auditado:** Amadeo Rodríguez Ribas (FCE-UBA, ORCID 0009-0006-9363-9605). Auditoría hecha con IA como herramienta, a pedido de Amadeo.

**Archivos comparados**
- Nota: `nota/main.tex` (commit `dd68539`), `nota/refs.bib` (commit `dd68539`).
- Prueba: `TEOREMA.md` (commit `46a4972`), `README.md` (commit `dd68539`), `lean/Contraejemplos.lean` (commit `e3e33b8`).
- Revisión: `revision.md` (commit `814e733`, R2).
- Consulté `INTENTOS.md` (commit `dd68539`, intentos 8–12) para ver qué correcciones se aplicaron y cuándo apareció el Teorema 6.

**Lo que está bien (chequeado):**
- Lema `lem:thr`, Lema `lem:one` (fórmulas de d(θ) y ρ(θ)) y Proposición `prop:bound`: coinciden con TEOREMA.md:22–57. Rehice la cuenta 4/(η²x²)·½ = 2^{−2m}/(2η²) y el umbral m₀ = ⌊log₂(1/(2η²D))⌋ + 1.
- Teorema `thm:n2`: (a) 7/16 + 1/8 = 9/16; (b) la fórmula exacta, la condición c > 2 ⇔ 2^{m+2} > 2 + 1/ε y m* = k − 1 para ε = 2^{−k}. La corrección 2 de revision.md:109 (descartar a ≤ m) está aplicada en la l. 111.
- Teorema `thm:avg` y Teorema `thm:phase`: coinciden con TEOREMA.md:87–120; la cota de Bonferroni 2·4^{−s} es correcta. La l. 130 dice bien que el Teorema 4 recupera sólo ⊆ y el caso no entero (revision.md:84, corrección 5).
- Teorema `thm:e2`: el enunciado y el esbozo coinciden con TEOREMA.md:155–180 (Proposición 7 y Teorema 6). Recalculé Δe₂ = 3/64 y Δe₃ = 5/256 para A, B (l. 157).
- Lean (l. 166): `no_domina_3_4` (1/2 < 9/16) y `no_domina_17_32` (15/16 < 121/128) coinciden con el archivo. 121/128 sale también de la fórmula del Teorema 2 con ε = 1/32. Toolchain v4.36.0 y Mathlib `fc4f59e` coinciden con `lean-toolchain` y `lake-manifest.json`. El commit `e3e33b8` es el último que tocó el archivo Lean. La salvedad "certificates for two instances … not a measure-theoretic definition" está, como pide revision.md:80.
- Números de Métodos: 5520 pares (ε, m) y k ≤ 5, ℓ ≤ 6 coinciden con INTENTOS (intentos 3 y 4). "Below 2^{17}" para A ≤ B coincide con revision.md:90. El testigo x = 9/4 coincide con revision.md:89.
- Citas: la cita textual de Vincent (Obs. 6.2, v3) coincide con revision.md:23. CHWZ Prop. 3 y Ej. 1, y el caso (1 − ε, ε) de Müller, coinciden con revision.md:25 y :102. La corrección 4 de revision.md (Conjetura 5 con el par A, B) está aplicada.
- Autoría: nombre, afiliación y ORCID correctos. La IA no figura como autora.

| # | Línea(s) .tex | Qué dice la nota | Qué dicen la prueba o la revisión | Tipo | Severidad |
|---|---|---|---|---|---|
| 1 | 40 (recuadro) | "Theorems~\ref{thm:main}--\ref{thm:e2} passed one internal review round (all statements were re-checked in exact rational arithmetic with independent code; the Lean file was rebuilt)." | El rango incluye el Teorema `thm:e2` (= Teorema 6 de TEOREMA.md:176). La revisión (revision.md:3) se hizo sobre "`TEOREMA.md` (136 líneas) … commit `1b0a3da`", es decir, Teoremas 1–4 y Conjetura 5. El Teorema 6, la Proposición 7 y el cálculo de γ y h₃ aparecieron después (INTENTOS, intento 10). revision.md no los menciona, y en :121 dice "Conjetura 6: no la revisé". La única re-derivación numérica del Teorema 6 es `exp12`, que es código del autor (README.md:36; INTENTOS, intento 11), no código independiente. | más fuerte | alta |
| 2 | 33 (abstract), 144 | Abstract: "for dyadic weights, the sum of squares cannot increase (with a third-order condition in case of equality)", presentado como resultado probado. El cuerpo da sólo "\begin{proof}[Sketch]". | La prueba completa está sólo en TEOREMA.md:155–180, sin revisión (ver fila 1). El abstract no avisa que es un esbozo. La l. 163 sí lo aclara, pero recién en Métodos. | falta salvedad | media |
| 3 | 40 (recuadro) vs 172 (AI use declaration) | Recuadro: "DRAFT pending the author's reading." Declaración: "All results, proofs and references were reviewed by the author, who takes full responsibility for the content." | Son incompatibles: si el borrador está pendiente de lectura, el autor todavía no revisó todo. README.md:57 ("paquete de lectura") confirma que la lectura está pendiente. | autoría | media |
| 4 | 70 (Lema `lem:one`), 88 | El lema enuncia "For $y\ge2$, $\Prob(X\ge y)=\dots\le2/y$". La prueba de la Proposición lo usa con y = ηx/θ_i: "By independence and $\Prob(X\ge y)\le2/y$". | Como η ≤ ½, ese y puede ser < 2. TEOREMA.md:54 lo cubre explícitamente: "($P(X\ge y)\le2/y$, válido también para $y<2$)". La nota omite ese caso, que es trivial (P ≤ 1 ≤ 2/y). | falta salvedad | baja |
| 5 | 138 | "In exact computations over dyadic vectors with denominators up to $2^5$ and length up to $7$, every dominating pair satisfies $\theta\succ\varphi$" | En esa búsqueda la dominancia se comprobó sólo en umbrales ≤ 2^9 (TEOREMA.md:239: "umbrales $\le2^9$"; INTENTOS, intento 9: `exp07_mayorizacion.py 5 7 512`). "Dominating pair" significa "domina hasta 2^9". La nota no da el corte. | falta salvedad | baja |
| 6 | 134–138 | "\begin{conjecture}[open]" para el refinamiento por mitades, y a continuación "We believe the ``only if'' direction is false". | revision.md:97 recomendó "retirar o reformular la Conjetura 5 antes de difundirla", por ejemplo como "el orden de refinamiento es suficiente; no es necesario". Usar el entorno "Conjecture" para un enunciado que el autor cree falso confunde; "Question" sería más fiel. | rótulo | baja |
| 7 | 157 (Remark `rem:tail`) | "the expansion gives dominance in the tail at every threshold of the type allowed in the proof of Theorem~\ref{thm:e2}." | La Proposición 7 (TEOREMA.md:155) fija L y v y hace m → ∞, con un O(ε⁴) sin constante explícita. Da D > 0 "para N grande" en cada fase sin bandera (TEOREMA.md:185), no de manera uniforme. README.md:17: "Faltan las fases con bandera y las constantes explícitas". La frase de la nota puede leerse como uniforme. | falta salvedad | baja |

**Observación sobre la prueba (no sobre la nota).** TEOREMA.md:179 dice que v − c "tiene al menos 3 unos y la Proposición 7 aplica". Con 3 unos v − c sería suma de tres potencias de 2 y la Proposición 7 no aplicaría. En realidad hay al menos 4 unos: los bits L−1, L−3, L−4 y al menos uno de 2^s − c ≥ 1, que está por debajo del bit s. Conviene corregir el número en TEOREMA.md, porque la nota (l. 163) remite a ese archivo para la prueba completa.

---

## Correcciones requeridas

1. **(1)** En el recuadro, limitar "passed one internal review round" a los Teoremas `thm:main`–`thm:phase`, y decir que el Teorema `thm:e2` (y la expansión que usa) no tuvo revisión independiente. Otra opción es pedir esa revisión antes de circular la nota.
2. **(2)** En el abstract, decir que la condición de segundo y tercer orden se prueba en forma de esbozo, o incluir la prueba completa de la Proposición 7 y del cálculo de γ y h₃.
3. **(3)** Hacer coherentes el recuadro y la declaración de IA. Mientras el borrador esté pendiente de lectura, escribir, como en la nota 20, "All results, proofs and references will be reviewed by the author before submission".
4. **(4)** En el Lema `lem:one`, enunciar P(X ≥ y) ≤ 2/y para todo y > 0, o agregar en la prueba de la Proposición "(trivial for $y<2$)".
5. **(5)** En la l. 138, agregar "at all thresholds up to $2^9$".
6. **(6)** Reformular la Conjetura `conj:refine` como pregunta, o como "refinement is sufficient; whether it is necessary is open (we believe not)".
7. **(7)** En el Remark `rem:tail`, decir "for each such threshold type, for $m$ large enough (the constants are not explicit)".
8. **(Observación)** En TEOREMA.md:179, cambiar "al menos 3 unos" por "al menos 4 unos".
