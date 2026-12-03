# Auditoría de la nota contra la prueba — proyecto 25

**Fecha:** 2026-12-03. **Autor del trabajo auditado:** Amadeo Rodríguez Ribas (FCE-UBA, ORCID 0009-0006-9363-9605). Auditoría hecha con IA como herramienta, a pedido de Amadeo.

**Archivos comparados**
- Nota: `nota/main.tex` (commit `1e20e5a`), `nota/refs.bib` (commit `404027b`).
- Prueba: `PRUEBA.md` (commit `1e20e5a`), `README.md` (commit `1e20e5a`), `INTENTOS.md` (commit `1e20e5a`).
- Revisiones: `revision.md` (commit `bf19c57`, R1), `revision_2.md` (commit `63fb513`, R2), `revision_3.md` (commit `7918034`, R3), `revision_4.md` (commit `033b840`, R4), `revision_5.md` (commit `f40dc81`, R5).
- Consulté `experimentos/exp02`, `exp04`, `exp05`, `exp06`, `exp10`, `exp14b` y `exp14c` sólo para contrastar números de la sección Methods y de la §3.10.

**Lo que está bien (chequeado):**
- Teorema `thm:mean`: enunciado, unicidad del extremo y no alcanzabilidad con densidad coinciden con PRUEBA.md:43–65 y con R1 (revision.md:91–97). El Remark de piezas clásicas (Barlow–Marshall, TVaR trivial, orden convexo, Thm 3.4 de SHZ) coincide con PRUEBA.md:67–75 y revision.md:73–81.
- Teorema `thm:mv`: (a), (b) y los tres regímenes coinciden con PRUEBA.md:94–111. La corrección R1 de revision_2.md:188 (no alcanzado con "=" en el régimen 1) está en la l. 105. "or g = y (when κ ≤ 1)" (l. 101) es la corrección de revision_3.md:140.
- Proposición `prop:unique` (l. 138–146) coincide con el paso 10 (PRUEBA.md:199–218), revisado en R3.
- Teorema `thm:inf`: (a), (b) con D₋′ = −r′ explícito (revision_3.md:142, aplicada en la l. 152) y (c) con F(t), t₁, c₁⁻ y α = 0 incluido coinciden con PRUEBA.md:231–333 (§3.3 y §3.6).
- Corolario `cor:tvar`: la excepción del régimen 1, la no unicidad y "for α > 0" coinciden con PRUEBA.md:266–271 y con las correcciones 2 y 3 de revision_3.md:24–29.
- DFRA: convención, Lema `lem:dfra`, Teorema `thm:dfra`, cita de Sengupta (Tabla 2 invertida) y Teorema `thm:dfra2` con α = 0 coinciden con PRUEBA.md:338–457 y con R4. Las dos correcciones del abstract pedidas en revision_5.md:128–130 (umbrales q(y_α), q(y_β), "starting at y_α (resp. y_β) on the scale of Y", y "cone of functions") están aplicadas. El DOI de Sengupta está unificado (10.2307/3215155, refs.bib), como pedía revision_5.md:140.
- Teorema `thm:mrl` y Lema `lem:mrl`: valores, leyes extremas, convención de DMRL y de IMRL (O3 de R5, l. 224) coinciden con PRUEBA.md:462–531 y revision_5.md:22–33. Recalculé 1/(1−α) − δ = κ + e^{y_α} − 1 − y_α.
- El cálculo de la §3.10 que aparece en la nota es correcto: con q = 1 − α, P(K ≤ 1) = 1 − (1−α)², así que RVaR = α/(1−α) si β ≤ 1 − (1−α)². α/(1−α) > κ/((1−α)(1+y_α)) ⇔ δ > (1−α)(1+y_α). En (0,9; 0,95): δ = ln 2 = 0,6931, κ = 2,6094 y sup_DFRA = 7,9012 < 9. El valor 9,2646 coincide con exp14b_salida.txt:24 (9,26463992908665) y exp14c (9,26463995). La cota 9,64 es el 9,635 de PRUEBA.md:591, redondeado hacia arriba.
- Abstract e introducción no mencionan NWU: no presentan ningún resultado de la §3.10 como revisado.
- Recuadro y declaración de IA: dicen que las revisiones las hicieron agentes de IA y no árbitros humanos, y que el autor revisará todo antes de cualquier envío. No se contradicen: el recuadro dice "DRAFT pending the author's reading" y la declaración, "will be reviewed by the author before any submission".
- Autoría: nombre, afiliación y ORCID correctos. La IA no figura como autora.

| # | Línea(s) .tex | Qué dice la nota | Qué dicen la prueba o la revisión | Tipo | Severidad |
|---|---|---|---|---|---|
| 1 | 42 (recuadro) | "Each result passed one round of internal independent review (3 December 2026): … Theorem~\ref{thm:mrl} (NWUE, IMRL, DMRL) in round 5. The corrections of all five rounds are included." El recuadro no menciona NWU. | Los resultados sobre NWU de la l. 239 (la ley geométrica refuta sup_NWU = sup_DFRA, la familia rampa–meseta, la cota del LP) son la §3.10 de PRUEBA.md:550, rotulada "(2026-12-03, sin revisión)". README.md:26: "(§3.10, 2026-12-03, sin revisión)". R5 sólo vio la conjetura vieja, marcada [C] (revision_5.md:111–116). Como la §3.10 está en la misma sección que `thm:mrl` (`sec:mrl`), "Each result passed one round" la incluye. | rótulo | alta |
| 2 | 239 | "For new worse than used (NWU) … its supremum can exceed the DFRA one. The geometric law … is NWU … but not DFRA. If $\beta\le1-(1-\alpha)^2$, its $\RVaR_{\alpha,\beta}$ equals $\alpha/(1-\alpha)$, which exceeds the DFRA supremum if and only if … for instance $9>7.901$ at $(0.9,0.95)$." Sigue "… gives $9.2646>9.2253$ (exact piecewise integration; not yet reviewed). The NWU supremum itself is open; grid linear programmes bound it, e.g.\ by $9.64$". | La salvedad "not yet reviewed" cubre sólo la frase de la rampa–meseta. La refutación por la geométrica es la Proposición 7 de la §3.10 (PRUEBA.md:554–566), tampoco revisada. La cota 9,635 es [N], "salvo la tolerancia de HiGHS" (PRUEBA.md:585–591), y tampoco está revisada. La nota las presenta como resultados firmes. | falta salvedad | media |
| 3 | 245 | "\emph{Open:} the NWU supremum (it exceeds the DFRA value for some $(\alpha,\beta)$, see above)" | Lo mismo que en la fila 2: que supera a DFRA es la §3.10, sin revisión (PRUEBA.md:550). | falta salvedad | baja |
| 4 | 248 (Methods) | "An independent reviewer's own cutting-plane programs reproduced 12 cases … and the reviewer's own program in the parametrisation $g=y\,h(y)$ … (the reviewer used their own code in each case)." | Los "reviewers" son agentes de IA (revision.md … revision_5.md; recuadro l. 42). En Methods, "An independent reviewer" y "their own code" se leen como un revisor humano. El recuadro lo aclara, pero Methods no remite a él. | autoría | media |
| 5 | 248 (Methods) | "the one-dimensional reductions were compared with SLSQP over $121$--$241$ discretised rays (maximum gap $5.5\cdot10^{-4}$, always attributable to the grid)" | Los SLSQP usan 241 rayos (exp02), 161 (exp05), 101 (exp06; PRUEBA.md:279) y 201 (exp10; PRUEBA.md:454). Ninguno usa 121. La brecha llega a 4·10⁻³ en exp06 (PRUEBA.md:279: "por ≤ 4·10⁻³") y en exp10 (PRUEBA.md:454); 5,5·10⁻⁴ es sólo la de exp03 (PRUEBA.md:193). | número | baja |
| 6 | 224 | "if $P(X>0)=1$ is required, the values below are unchanged but the IMRL supremum with $\kappa>1$ and the infima $0$ are approached and not attained." | El sup NWUE con α > 0 lo alcanza sólo una ley con átomo α en 0 (l. 229; PRUEBA.md:503, :511). Con P(X > 0) = 1 tampoco se alcanza: PRUEBA.md:511 ("Si se exige densidad, el sup se aproxima pero no se alcanza"). La nota sólo lo dice para IMRL y para los ínfimos. | falta salvedad | baja |
| 7 | 229 | "(not uniquely if $\beta<1$: the law beyond $y_\beta$ is free)" | revision_5.md:67: "Con β = 1 tampoco hay unicidad: el LP encuentra otra ley óptima, con átomo 0,97 en 0." Tal como está escrita, la frase sugiere que con β = 1 el maximizador es único. | distinto | baja |
| 8 | 198 (`thm:dfra2`(a)) | "… and $s_\alpha$ if $m_2\ge q(y_\alpha)$" | PRUEBA.md:412: "Si m₂ ≥ q_α: V = s_α (Teorema 4). Con "=" no se alcanza si m₂ > q_α" (confirmado en revision_4.md:94). La nota omite la no alcanzabilidad, que sí da para DFR (l. 105). | falta salvedad | baja |
| 9 | 239 | "(it corresponds to $g(y)=\lfloor y/y_\alpha\rfloor$)" | ⌊Y/y_α⌋ tiene la ley de K, cuya media es (1−α)/α. El cuantil de X = K(1−q)/q, de media 1, es (α/(1−α))⌊y/y_α⌋. PRUEBA.md:555 tiene la misma omisión. Es cuestión de escala, sin efecto en las conclusiones. | número | baja |
| 10 | 35 (abstract) | "With the mean alone, the suprema for … (NWUE), (IMRL) and (DMRL) are $1/(1-\alpha)-\delta$, the DFR value, and $1+y_\alpha$" | El valor DMRL vale con P(X > 0) = 1. Con un átomo en 0 admitido, el sup DMRL es la cota trivial 1/(1−α) (l. 224; PRUEBA.md:496). El abstract no da la convención, y en la misma frase NWUE e IMRL sí admiten el átomo. | falta salvedad | baja |

**Veredicto sobre el rótulo de NWU (§3.10, sin revisión).** El rótulo está aplicado sólo en parte. El abstract y la introducción no mencionan NWU, así que no hay problema ahí. En el cuerpo, la l. 239 marca "not yet reviewed" sólo el valor 9,2646 de la familia rampa–meseta. La refutación por la ley geométrica ("its supremum can exceed the DFRA one", "9 > 7.901") y la cota 9,64 del LP aparecen sin salvedad. La l. 245 repite que se supera a DFRA, y el recuadro (l. 42) dice que "each result" pasó una ronda, sin excluir NWU (filas 1–3).

---

## Correcciones requeridas

1. **(1)** En el recuadro, agregar: "The NWU discussion at the end of Section~\ref{sec:mrl} (the geometric and ramp--plateau examples, and the LP bounds) has not been reviewed." También se puede cambiar "Each result" por "Each numbered result".
2. **(2)** En la l. 239, poner la salvedad al principio del párrafo, no sólo en la rampa–meseta. Por ejemplo: "The following NWU observations are recent and have not been reviewed." Marcar la cota del LP como numérica: "numerically, up to solver tolerance, by $9.64$".
3. **(3)** En la l. 245, agregar "(unreviewed)" después de "see above".
4. **(4)** En Methods, cambiar "An independent reviewer" por "An independent AI reviewer (see the box above)", y "the reviewer used their own code" por "the AI reviewer used its own code".
5. **(5)** En Methods, escribir "over $101$--$241$ discretised rays (maximum gap $4\cdot10^{-3}$, always attributable to the grid)", o separar las brechas por experimento.
6. **(6)** En la l. 224, agregar el sup NWUE con α > 0 a la lista de valores que, con P(X > 0) = 1, se aproximan sin alcanzarse.
7. **(7)** En la l. 229, escribir "(not uniquely; e.g.\ for $\beta<1$ the law beyond $y_\beta$ is free)".
8. **(8)** En `thm:dfra2`(a), agregar "(with $\E X^2=m_2$ not attained if $m_2>q(y_\alpha)$)".
9. **(9)** En la l. 239, escribir "it corresponds to $g(y)=\frac{\alpha}{1-\alpha}\lfloor y/y_\alpha\rfloor$" o "up to scale". Corregir lo mismo en PRUEBA.md:555.
10. **(10)** En el abstract, escribir "decreasing mean residual life (DMRL, without an atom at $0$)".
