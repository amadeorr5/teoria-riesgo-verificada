# Auditoría de la nota contra la prueba — proyecto 24

**Fecha:** 2026-12-03. **Autor del trabajo auditado:** Amadeo Rodríguez Ribas (FCE-UBA, ORCID 0009-0006-9363-9605). Auditoría hecha con IA como herramienta, a pedido de Amadeo.

**Archivos comparados**
- Nota: `nota/main.tex` (commit `dc621c4`), `nota/refs.bib` (commit `dc621c4`).
- Prueba: `PRUEBA.md` (commit `ac67ec9`; Teoremas 1, 1′, 2, 3 y Props. 4–5), `PRUEBA_2.md` (commit `dc621c4`; Props. 1.1, 1.2, 2.1, 2.2, Lema 2.3, Cor. 2.4, Prop. 3.1, Conj. 3.2), `README.md` (commit `dc621c4`).
- Revisiones: `revision.md` (commit `bee3858`, PRUEBA.md) y `revision_2.md` (commit `011be89`, PRUEBA_2.md).
- Consulté `INTENTOS.md` (commit `dc621c4`), `bitacora/2026-11-30.md` y los textos de GRW2025 y GRW2026 en `proyectos/relevamientos/radar/sweep/txt/`.

**Lo que está bien (chequeado):**
- Marco y definiciones (main.tex:48–58): espacio sin átomos, 𝓗, ρ_h con supervivencia "≥", dual h̃(t) = 1 − h(1−t), h(t) ≥ t ≥ h̃(t), contramonotonía de a pares. Coinciden con PRUEBA.md:16–26 y revision.md:31–37.
- La cita de la Conclusión de GRW2026 (main.tex:56) es literal (revision.md:43; texto de la fuente en `pub_10.1016_j.insmatheco.2026.103236.txt`:1188). "The thesis repeats this" coincide con revision.md:153. "Introduced in [GRW2025]" coincide con la §1 del texto de GRW2025 ("Section 3 introduces the new concept of counter-monotonic inf-convolution").
- Teorema 1 (main.tex:64–75): fórmulas de J y S, paso m < x₁, concavidad en d, vértices = σ, paso a −X. Coincide con PRUEBA.md:36–63 y revision.md:48–63.
- Teorema 2 de la nota (Teorema 1′ de PRUEBA.md; main.tex:79–91): Bauer, s.c.i., y la salvedad de que sólo se realizan los extremos. Es la observación 3 de revision.md:169, aplicada.
- Teorema 3 de la nota (Teorema 2 de PRUEBA.md; main.tex:95–104), con la equivariancia □⁻_{ij}(Y+c) = □⁻_{ij}(Y) + c escrita explícitamente (observación 1 de revision.md:167, aplicada).
- Teorema 4 de la nota (Teorema 3 de PRUEBA.md; main.tex:106–121): representación, costo, Jordan, bloques y sublinealidad de D ↦ D⁺h₁(T) − D⁻h̃₂(T) (observación 2 de revision.md:168, aplicada). Coincide con PRUEBA.md:96–141.
- Prop. 5 de la nota (Prop. 4 de PRUEBA.md; main.tex:127–129): 1073/50, 10739/500, J = 537/25 = ρ_{h₁}(X), ρ_{h₂}(X) = 2696/125 (observación 4 de revision.md:170, aplicada), y X₁, X₂ en los átomos 0, 23, 22, 24. Coincide con PRUEBA.md:148–163 y revision.md:119–127. Rehíce 10739/500 − 1073/50 = 9/500.
- n = 3 (main.tex:131; Prop. 5 de PRUEBA.md) coincide con PRUEBA.md:169–172 y revision.md:129–132.
- Prop. 6 de la nota (Prop. 1.2 de PRUEBA_2.md; main.tex:133–135): datos, 14621/1200, J = 44341/3600 = min(J, S) y 239/1800. Coinciden con PRUEBA_2.md:32–43 y revision_2.md:34–45. Rehíce 44341/3600 − 14621/1200 = 478/3600 = 239/1800.
- DP O(2^K K²) (main.tex:141) coincide con PRUEBA_2.md:106–110 y revision_2.md:47–54.
- §7 (main.tex:156): "V(μ) ≥ inf_s P(X_{N,s}) − 1/N" ya dice inf_s y no "existe s" (recomendación 1 de revision_2.md:112, aplicada). La igualdad con uniforme independiente coincide con PRUEBA_2.md:76–81. El Lema 2.3 se presenta como esbozo.
- La Conjetura 7 (main.tex:143–145) está rotulada como conjetura. La evidencia (1050 casos con K ≤ 12; búsqueda adversarial hasta K = 14 con brecha negativa) coincide con PRUEBA_2.md:21, :119–124.
- Métodos (main.tex:159): fuerza bruta con 7 y 8 celdas y Teorema 3 de la nota con asignaciones enteras sin usar LLW2023. Coincide con revision.md:136–148. "Nothing here is formalised in Lean" es correcto.
- Autoría, afiliación y ORCID (main.tex:27–29) cumplen la regla 9, y la declaración dice que la IA no es autora.

| # | Línea(s) .tex | Qué dice la nota | Qué dicen la prueba o la revisión | Tipo | Severidad |
|---|---|---|---|---|---|
| 1 | 36 (abstract) | "Exact rational counterexamples show that none of the terms can be dropped" (se refiere a los tres términos para n ≥ 3: jackpot, scapegoat y pares) | Los ejemplos exactos muestran sólo que min(J,S) no alcanza con n = 2 (Props. 5 y 6 de la nota) y que el término de pares hace falta con n = 3 (main.tex:131; PRUEBA.md:169–172). Para n ≥ 3 no hay ningún ejemplo, exacto ni numérico, con J < min(S, pares) ni con S < min(J, pares). "S < J" aparece exacto sólo con n = 2 (Prop. 5 de la nota: S = 10739/500 < J = 537/25) y como [N] en exp02 (PRUEBA.md:67–69, 2 de 60 casos); en el ejemplo con n = 3 el término de pares queda por debajo de J y de S, y revision.md:148 dice que el caso estricto con n = 3 "está cubierto sólo por la Prop. 5" (de PRUEBA.md). | más fuerte | media |
| 2 | 156 | "A matching upper bound without extra randomisation would follow from a lifting lemma, of which we have only a sketch. … Conjecture~\ref{conj:shape} would therefore give $\cm(X)=\lim_N\inf_sP(X_{N,s})$" | PRUEBA_2.md:96: "Corolario 2.4 [C, **condicionado al Lema 2.3**]"; revision_2.md:92–96: el Lema 2.3 es un esbozo no verificado, con huecos en átomos de μ, bordes y la cota de picos y valles. "would therefore give" atribuye la conclusión sólo a la Conjetura, cuando también depende del lema no probado. | falta salvedad | media |
| 3 | 43 (caja), 159 ("Independent reviewers re-derived the proofs"), 162 (AI use declaration) | "passed internal independent reviews (3 December 2026)". La declaración menciona ideas, literatura, cómputos y redacción, pero no la revisión. | bitacora/2026-11-30.md:25: las rondas de revisión "fueron con revisores simulados por IA"; revision.md y revision_2.md no tienen autor humano. "Independent reviewers" sin más se lee como revisión humana. | autoría | media |
| 4 | 43 (caja) y 162 (AI use declaration) | Caja: "\textbf{DRAFT pending the author's reading.}" Declaración: "All results, proofs and references were reviewed by the author, who takes full responsibility for the content." | Las dos frases se contradicen. README.md:3 dice "listos para revisión". | autoría | media |
| 5 | 151 | "For $K=6,7$ and every ordering with at least three extrema there is always a move to an ordering with fewer extrema and no larger cost … But each of these families fails alone for some orderings." | PRUEBA_2.md:126–128: con K = 6, mover un solo bloque "alcanza siempre"; las fallas de cada familia sola son sólo con K = 7. Además, el chequeo es sobre 12 instancias (K = 6) y 8 (K = 7), no sobre todas: "every ordering" vale dentro de esas instancias. | distinto | baja |
| 6 | 133–135 | La Prop. 6 afirma "These cross exactly once" y da sólo J. | revision_2.md:114 (recomendación 3) pidió dar el punto de cruce c = 16/79 y ρ_{h₂}(X) = 5657/450, y notar que S = ρ_{h₁}(X) (= 2983/240). No está aplicada. | falta salvedad | baja |
| 7 | 36 (abstract), 56 | "We settle the case…", "We treat this unsolved case." | revision.md:163: "No revisé los cuatro trabajos que la citan (OpenAlex). El proyecto los descartó por título y resumen" (README.md:35–39). La caja no lista esa lectura como pendiente. | crédito-novedad | baja |

---

## Correcciones requeridas

1. **(1)** En el abstract, decir lo que muestran los ejemplos: "Exact rational counterexamples show that jackpot and scapegoat allocations alone are not optimal already for $K=4$ (also when $h_1$ and $h_2$ cross only once), and that the pair term is needed for $n=3$". Sacar "none of the terms can be dropped" o agregar ejemplos para n ≥ 3 donde J y S sean cada uno estrictamente necesarios.
2. **(2)** Reescribir: "Conjecture 7, together with the lifting lemma (only sketched), would give …".
3. **(3)** Decir en la caja, en Métodos y en la declaración de IA que las revisiones internas se hicieron con IA.
4. **(4)** Unificar caja y declaración de IA: mientras la nota esté pendiente de lectura, la declaración no puede decir que el autor revisó todo.
5. **(5)** Precisar: "On 12 instances with $K=6$ relocating one block always suffices; on 8 instances with $K=7$ each family fails alone for some orderings, but their union never does."
6. **(6)** Agregar a la Prop. 6 el cruce en $c=16/79$, $\rho_{h_2}(X)=5657/450$ y $S=\rho_{h_1}(X)=2983/240$.
7. **(7)** Agregar a la caja la lectura pendiente de los cuatro trabajos que citan a GRW2026 (arXiv:2510.18236, 2601.04067, 2512.09208, 2611.09452).

## Correcciones aplicadas (2026-12-03)

Aplicadas con el OK de Amadeo, con IA como herramienta. La nota recompila (`latexmk -pdf`) sin referencias indefinidas.

1. **Hecho (primera opción).** Abstract: se sacó "none of the terms can be dropped"; ahora dice que jackpot y scapegoat solos no son óptimos ya con n = 2 y K = 4 (también con un solo cruce) y que el término de pares hace falta con n = 3. No se agregaron ejemplos nuevos para n ≥ 3.
2. **Hecho.** §7: "Conjecture 7, together with the lifting lemma (only sketched, not proved), would therefore give …".
3. **Hecho.** Caja, Métodos y declaración: los chequeos internos fueron verificación independiente asistida por IA, no árbitros humanos. Se sacó "Independent reviewers".
4. **Hecho.** La declaración dice que el autor va a revisar todo antes de cualquier envío; la caja DRAFT queda.
5. **Hecho.** Evidencia de la conjetura: 12 instancias con K = 6 (mover un bloque alcanza siempre) y 8 con K = 7 (cada familia falla sola, la unión nunca), según `PRUEBA_2.md`:126–128.
6. **Hecho.** Prop. 6: cruce en c = 16/79, S = ρ_{h₁}(X) = 2983/240 y ρ_{h₂}(X) = 5657/450. Los números están en `revision_2.md`:37 y :40 y S en `PRUEBA_2.md`:42; se recalcularon a mano antes de ponerlos (15c/8 = 3/10 + 7(c − 1/10)/9 da c = 16/79; ρ_h(X) = 10h(49/50) + 2h(29/50) + 23h(1/50) da 2983/240 y 5657/450).
7. **Hecho.** La caja lista como pendiente la lectura de los cuatro trabajos que citan a GRW2026 (arXiv:2510.18236, 2601.04067, 2512.09208, 2611.09452), descartados sólo por título y resumen.
