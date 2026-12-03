# Auditoría de la nota contra la prueba — proyecto 22

**Fecha:** 2026-12-03. **Autor del trabajo auditado:** Amadeo Rodríguez Ribas (FCE-UBA, ORCID 0009-0006-9363-9605). Auditoría hecha con IA como herramienta, a pedido de Amadeo.

**Archivos comparados**
- Nota: `nota/main.tex` (commit `fcd4750`), `nota/refs.bib` (commit `fcd4750`).
- Prueba: `PRUEBA.md` (commit `7f73e8f`), `PRUEBA_SUP.md` (commit `7f73e8f`), `README.md` (commit `fcd4750`).
- Revisión: `revision.md` (commit `a6e21e8`).
- Consulté `INTENTOS.md` (commit `fcd4750`) para ver qué correcciones de la revisión se aplicaron, y `bitacora/2026-11-30.md` sobre quién hace las revisiones internas.

**Lo que está bien (chequeado):**
- Marco (main.tex:49): L^∞, medida de riesgo antítona y cash-aditiva, 𝒰(ℝ) dos veces derivable (no C²), 𝒰_v, ≤_v, 𝔢_λ. Coincide con PRUEBA.md:12–19 y revision.md:36–45.
- Los dos hechos de la fuente y la cita textual de la pregunta abierta (main.tex:51) coinciden con PRUEBA.md:10, :22 y revision.md:51 (l. 1006 y l. 1036 de la fuente).
- Teorema 1 (main.tex:53–60) es exactamente el Teorema 3.3' de PRUEBA_SUP.md:35–41, que revision.md:200–204 da por correcto, incluido "⇐" con R_v discontinua.
- Lema 2 (paso elemental), Lema 3 (Taylor–Peano: π_s = ½ + R_v(x₀)s/4 + o(s)) y Lema 4 (dos puntos, cadena homogénea en z + sℤ, a′ y b′, parada opcional para submartingala, caso z ≥ b) coinciden con PRUEBA_SUP.md:14–31. El signo ρ(X) = ρ(X+t) + t (main.tex:76) es el corregido (revision.md:71). El caso z ≥ b (corrección 3 de revision.md:227) está.
- Prueba del Teorema: discretización con ±1/n, Strassen vía S&S 4.A.6(1) y 3.A.4 (verifiqué el cambio de signo W = −Z), celdas de largo h, la condición h < −φ(max Y) si β > 0 (corrección 4 de revision.md:228, aplicada), particiones en dos puntos, holgura δ/N con γ < β por continuidad. Coincide con PRUEBA.md:102–128.
- R_v = x²(sin x + 1) fuera de `thm:unbounded` porque liminf R_v = 0 en las dos colas (main.tex:62; revision.md:139–143).
- Remark del umbral (main.tex:128–130): b* ≤ s̄, la entrópica −CE_β no es v-Meyer si R_v(x₀) > β, Pompeiu extendido periódicamente a ℝ con ceros en los extremos, y "would fail in the converse direction". Son las correcciones 3 de revision.md:227 y PRUEBA_SUP.md:45–62.
- Números del Remark de dos puntos (3.3955, 3.3072, −1.1465, 300 pares) y de la sección de métodos (margen 0.058, 135 pasos y 0.500095, s = 0.05 con 2269 pasos y 0.500016) coinciden con PRUEBA.md:139–140, :162–164, PRUEBA_SUP.md:67–68 y revision.md:98–100, :162–165, :196. "Nothing here is formalised in Lean" es correcto.
- La caja aclara que los números de S&S se confirmaron por citas y no contra el libro (PRUEBA_SUP.md:70–79). La bib coincide con las referencias de PRUEBA.md:183–186 y PRUEBA_SUP.md:81–85, y Caballé–Esteban y MPST con PRUEBA.md:176–177.
- Autoría, afiliación y ORCID (main.tex:28–30) cumplen la regla 9.

**Chequeo especial: hipótesis "sin átomos" en cada enunciado.** La prueba la necesita para realizar mezclas con pesos arbitrarios y para el acoplamiento por cuantiles (PRUEBA.md:130–133; PRUEBA_SUP.md:10; revision.md:168–170).

| Enunciado | Línea(s) | ¿Lleva la hipótesis? |
|---|---|---|
| Título | 26 | No. |
| Abstract, "We show that there are none." | 37 | No en esa oración; la siguiente empieza con "On an atomless space". |
| Abstract, caracterización con sup R_v y peor caso | 37 | Sí ("On an atomless space"). |
| Abstract, "Atomlessness cannot be dropped." | 37 | No corresponde (es la afirmación sobre la hipótesis; ver fila 1 de la tabla). |
| Marco general | 49 | Sí ("Let (Ω,𝓕,ℙ) be an \emph{atomless} probability space"). Es la hipótesis de trabajo de toda la nota. |
| Teorema 1 (i), (ii) y "In particular… negative" | 53–60 | Sí, explícita ("Let (Ω,𝓕,ℙ) be atomless"). |
| Comentario tras el Teorema 1 (extiende `thm:unbounded`; la representación describe todas las v-Meyer) | 62 | Sí, por remitir al Teorema 1. |
| Invariancia en ley y uso de la hipótesis | 66 | Sí, explícita ("Atomlessness is used in exactly two ways"). |
| Lema 2 (paso elemental) | 68–73 | Sólo implícita, por el marco de l. 49. El enunciado no la repite. |
| Lema 3 (Taylor) | 79–81 | No la necesita: es un enunciado sobre v y CE_γ. |
| Lema 4 (dos puntos) | 87–92 | Sólo implícita, por el marco de l. 49. La usa (mezclas y A ≤_st L_n). |
| Remark "atomlessness is essential" | 124–126 | Trata del caso con átomos; no corresponde. |
| Remark del umbral (−CE_β no es v-Meyer; Pompeiu) | 128–130 | Implícita por el marco; la frase final remite al Teorema 1, que la lleva. |
| Remark de dominios I ≠ ℝ | 132–134 | No la menciona; es un enunciado abierto. |
| Remark de trabajos relacionados | 136–138 | No corresponde. |
| Métodos | 141–148 | No corresponde (números). |
| Conclusiones | — | La nota no tiene sección de conclusiones. |

Veredicto: todos los enunciados con valor de teorema (abstract, Teorema 1 y sus consecuencias) llevan la hipótesis, explícita o por remisión al Teorema 1. Los Lemas 2 y 4 la llevan sólo por el marco general, y el título y la primera oración del abstract no la llevan.

| # | Línea(s) .tex | Qué dice la nota | Qué dicen la prueba o la revisión | Tipo | Severidad |
|---|---|---|---|---|---|
| 1 | 37 (abstract) | "Atomlessness cannot be dropped." | El único respaldo es el ejemplo de dos puntos, cuya propiedad v-Meyer es sólo numérica: PRUEBA.md:139 "ρ es v-Meyer **[N]** … No hay prueba analítica todavía [C]"; revision.md:171 "Es una demostración numérica [N]". El propio Remark (main.tex:125) lo dice ("this part is numerical, not proved"), pero el abstract lo presenta como resultado. | más fuerte | alta |
| 2 | 37 (abstract), 124–125 | El abstract dice "Atomlessness cannot be dropped" justo después de la caracterización y de "We show that there are none"; el Remark se titula "atomlessness is essential". | El ejemplo (aun aceptando el [N]) sólo muestra que ρ viola la γ-SD-consistencia para γ > −1.1465 (main.tex:125; revision.md:165). No muestra que ρ no sea γ-SD-consistente para algún γ ≤ −1.1465. Es decir, en el espacio de dos puntos falla la caracterización con s̄ = −1 (Teorema 1(i)), pero no está mostrado que falle la respuesta "none do". PRUEBA.md:141 ("La respuesta 'none do' depende del marco sin átomos") dice más de lo que el ejemplo da. | más fuerte | media |
| 3 | 125 ("The example is due to the internal reviewer."), 148 ("An independent reviewer reproduced these numbers"), 44 (caja), 151 (AI use declaration) | La nota acredita un ejemplo a "the internal reviewer" y menciona un "independent reviewer". La declaración dice que la IA se usó "to explore ideas, to search the literature and to run the computations". | bitacora/2026-11-30.md:25: las rondas de revisión "fueron con revisores simulados por IA". revision.md no tiene autor humano. Así, la nota atribuye una contribución matemática a un "revisor" que es la IA, sin decirlo, y la declaración omite que la IA hizo la revisión interna y propuso el contraejemplo. | autoría | media |
| 4 | 43 (caja) y 151 (AI use declaration) | Caja: "\textbf{DRAFT pending the author's reading.}" Declaración: "All results, proofs and references were reviewed by the author, who takes full responsibility for the content." | Las dos frases se contradicen. | autoría | media |
| 5 | 51, 62, 76, 119 | "\cite[Thm.~\texttt{thm:unbounded}]{LL2025}", "Theorem~\texttt{thm:MARA}", "\cite[Thm.~\texttt{thm:repEXPSD}]{LL2025}", "\cite[Lemma~\texttt{lem:certainty}(a)]{LL2025}", "\cite[Lemma~\texttt{lem:worst}]{LL2025}" | Son etiquetas internas del TeX de la fuente (PRUEBA.md:23, revision.md:55, :57), no números de enunciado. La caja dice "Statement and line numbers of LL2025 refer to arXiv:2509.24747 v2", pero no se da ningún número: un lector no puede ubicar los enunciados en el PDF. | número | media |
| 6 | 119 | "Conversely, $\rho(0)-\operatorname{ess\,inf}X$ is $v$-Meyer \cite[Lemma~\texttt{lem:worst}]{LL2025}." | Ni PRUEBA.md (§3, prueba de (ii), l. 124–128) ni PRUEBA_SUP.md ni revision.md (§1, §4) citan ni cotejan `lem:worst`. La dirección "⇐" de (ii) ("exactly") descansa en una cita que no se verificó en los archivos del proyecto. | falta salvedad | baja |
| 7 | 68–73, 87–92 | Los enunciados de los Lemas 2 y 4 no mencionan la hipótesis sin átomos. | revision.md:225 (recomendación 1) pidió ponerla en los enunciados de los lemas (3.1, 3.2 y 3.2'); PRUEBA_SUP.md:14 la tiene en el Lema 3.2'. En la nota sólo vale por el marco de l. 49. | falta salvedad | baja |
| 8 | 26 (título), 37 ("We show that there are none.") | Título "Every $v$-Meyer risk measure is $\lambda$-SD-consistent with $\lambda=\sup R_v$"; la primera afirmación del abstract no menciona el espacio. | Por las filas 1–2, la conclusión depende de la hipótesis sin átomos (PRUEBA_SUP.md:10: "Es esencial"). | falta salvedad | baja |
| 9 | 137 y 44 (caja) | "Neither addresses cash-additive functionals consistent with $\vsd$, and we found no prior proof of Theorem~\ref{thm:main}." | PRUEBA.md:177–180: el registro UAB wp 50602 no se pudo abrir y que sea Caballé–Esteban "es una suposición que falta confirmar". revision.md:176: la v1 de la fuente ("When risk defies order…") no se comparó. La caja no lista estos chequeos de novedad pendientes. | crédito-novedad | baja |

---

## Correcciones requeridas

1. **(1)** En el abstract, cambiar "Atomlessness cannot be dropped" por algo como "A two-point example, checked numerically, indicates that atomlessness cannot be dropped". Otra opción es probar analíticamente que Φ es v-Meyer en el espacio de dos puntos, como sugiere revision.md:171.
2. **(2)** Precisar qué falla sin la hipótesis: la caracterización con λ = sup R_v (el ejemplo viola la γ-SD-consistencia para todo γ > −1.1465). Decir que no se sabe si en ese espacio ρ es γ-SD-consistente para algún γ ≤ −1.1465, o calcularlo. Corregir también PRUEBA.md:141 (fuera de la nota).
3. **(3)** Decir en la nota que la revisión interna se hizo con IA y que el ejemplo de dos puntos surgió de esa revisión, y agregarlo a la declaración de uso de IA ("…and to carry out an internal review, which suggested the two-point example of Remark 5"). Sacar "due to the internal reviewer" como atribución de autoría.
4. **(4)** Unificar caja y declaración de IA: mientras la nota esté pendiente de lectura, la declaración no puede decir que el autor revisó todo.
5. **(5)** Reemplazar las etiquetas `thm:unbounded`, `thm:MARA`, `thm:repEXPSD`, `lem:certainty`, `lem:worst` por los números de enunciado de arXiv v2 (y la sección).
6. **(6)** Cotejar `lem:worst` en la fuente y anotarlo en PRUEBA.md, o probar en una línea que el peor caso es v-Meyer.
7. **(7)** Agregar "On an atomless space" (o "Under the standing assumption that Ω is atomless") a los enunciados de los Lemas 2 y 4.
8. **(8)** Agregar la hipótesis en la primera oración del abstract ("On an atomless space, we show that there are none") y, si se quiere, en el título ("… on atomless spaces").
9. **(9)** Agregar a la caja los chequeos de novedad pendientes: abrir el registro UAB wp 50602 y comparar la v1 de la fuente.

## Correcciones aplicadas (2026-12-03)

Aplicadas con el OK de Amadeo, con IA como herramienta. La nota recompila (`latexmk -pdf`) sin referencias indefinidas.

1. **Hecho (primera opción).** Abstract: el ejemplo de dos puntos, cuya propiedad v-Meyer es numérica y no está probada, "indica" que la caracterización falla sin la hipótesis. No se intentó la prueba analítica.
2. **Hecho.** Abstract y Remark (ahora "the role of atomlessness"): lo que falla, aceptando la parte numérica, es la caracterización con λ = sup R_v = −1; no se sabe si ρ es γ-SD-consistente para algún γ ≤ −1.1465, así que el ejemplo no muestra que falle la respuesta "none do". No se calculó ese γ. `PRUEBA.md` (título del ejemplo y l. 141) corregido en el mismo sentido.
3. **Hecho.** Se sacó "due to the internal reviewer" y "An independent reviewer": la caja, el Remark, Métodos y la declaración dicen que los chequeos internos fueron verificación independiente asistida por IA, no árbitros humanos, y que el ejemplo de dos puntos surgió de esos chequeos.
4. **Hecho.** La declaración dice que el autor va a revisar todo antes de cualquier envío; la caja DRAFT queda.
5. **No se pusieron números.** El texto de arXiv:2509.24747 v2 no está en el repo (se buscó en `proyectos/relevamientos/radar/` y en el proyecto; sólo hay etiquetas TeX y números de línea de la fuente en `PRUEBA.md` y `revision.md`). Para no adivinar, las etiquetas `thm:unbounded`, `thm:MARA`, `thm:repEXPSD`, `lem:certainty` y `lem:worst` se reemplazaron por descripciones en palabras, y la caja dice que los números de enunciado y de sección hay que completarlos desde la fuente. **Pendiente.**
6. **Hecho con salvedad.** No se pudo cotejar `lem:worst` (misma razón). Se agregó una prueba directa corta de que el peor caso es v-Meyer: si ess inf Y < c < a = ess inf X, u_k = −exp(−k(v − v(a))) ∈ 𝒰_v (R_{u_k} = R_v + k v′ ≥ R_v), E u_k(X) ≥ −1 y E u_k(Y) ≤ −P(Y < c)·e^{k(v(a)−v(c))} → −∞. Ese argumento es nuevo del 2026-12-03, no pasó por la revisión interna ni está en `PRUEBA.md`; la caja lo dice y pide compararlo con el lema de la fuente. **Pendiente:** anotarlo en `PRUEBA.md` y revisarlo.
7. **Hecho.** "On an atomless space" en los enunciados de los Lemas 2 y 4.
8. **Hecho.** Abstract ("on an atomless probability space there are none") y título ("… on an atomless space …").
9. **Hecho.** La caja lista los chequeos de novedad pendientes: registro UAB wp 50602 sin abrir (que sea Caballé–Esteban es una suposición) y v1 de la fuente sin comparar.

Nota: los dos avisos "Overfull \hbox" del log (l. 97 y l. 129 del .tex) están en párrafos que no se tocaron.
