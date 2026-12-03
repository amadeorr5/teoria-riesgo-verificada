# Auditoría de la nota contra la prueba — proyecto 10

**Fecha:** 2026-12-03. **Autor del trabajo auditado:** Amadeo Rodríguez Ribas (FCE-UBA, ORCID 0009-0006-9363-9605). Auditoría hecha con IA como herramienta, a pedido de Amadeo.

**Archivos comparados**
- Nota: `nota/main.tex` (commit `0f5718b`), `nota/refs.bib` (commit `0f5718b`).
- Prueba: `TEOREMA.md` (commit `df8675c`), `README.md` (commit `0f5718b`), `lean/Simetria.lean` (commit `df8675c`).
- Revisión: `revision.md` (commit `c3cd387`).
- Consulté `INTENTOS.md` (commit `0f5718b`, intentos 7 y "empaquetado") para ver qué correcciones de la revisión se aplicaron.

**Lo que está bien (chequeado):**
- El marco (l. 44) y el enunciado de la Conjetura 2.9 coinciden con TEOREMA.md:9–13 y con revision.md:31–34.
- Teorema `thm:scale` (r^i w′ = r^N w, para todo n y 0 ≤ i ≤ N), el argumento por trayectorias y la recursión de primer paso coinciden con TEOREMA.md:17–35. Corolario `cor:conj`, para W y para B, coincide con TEOREMA.md:39–45.
- La transformada h (l. 74): rehice q(i)ρ′(i+1)/ρ′(i) = r p(i)·r^{−1}ρ(i+1)/ρ(i).
- Proposición `prop:chains`: g(i+1)/g(i) = 1/r(i) y = 1/r(i+1), con N ≥ 3. Coincide con revision.md:54.
- N = 3: los dos numeradores coinciden literalmente con revision.md:56–57. N = 4, i = 1: la caracterización coincide con revision.md:60.
- Ejemplo `ex:N4`: recalculé con fracciones exactas q = (2/5, 1/21, 2/5), w/w′ = 3/4 desde i = 1 y 3/2 desde i = 2 para n ≤ 7, y desde i = 3 los cocientes 1/2, 1/2, 57/89. El argumento de recurrencias de orden ≤ 6 coincide con TEOREMA.md:72.
- Conjetura final y evidencia (60 arranques, N = 4, 5) rotuladas como numéricas, como en TEOREMA.md:73–75.
- Atribución: la l. 76 aplica los pedidos 1 y 2 de revision.md:86–87. El método se atribuye a Beyer–Waterman, la identidad en funciones generadoras a Lengyel (Teo. 6), y "Lorek and Markowski cite both works for the constant case". Lo que se reclama como propio coincide con revision.md:79–82. La l. 88 ("state the only if direction … without proof") coincide con revision.md:74.
- Lean (l. 111): los nombres `RuinaCond.escala`, `ley_condicional_simetrica`, `ley_perder_simetrica` y `nucleo_h_transformada` existen con esos enunciados. La lista de lo que queda fuera de Lean (sumabilidad, ρ > 0, `rhoF` no ligada a `rho`) coincide con revision.md:49–50 y README.md:121–125. El commit `df8675c` es el último que tocó `Simetria.lean`. Toolchain y Mathlib coinciden con la raíz del repositorio.
- Bibliografía: BW 1977 (Math. Mag. 50(1), 42–45) y Lengyel 2009 (AML 22(3), 351–355) coinciden con README.md:143–144.
- Autoría: nombre, afiliación y ORCID correctos. La IA no figura como autora.

| # | Línea(s) .tex | Qué dice la nota | Qué dicen la prueba o la revisión | Tipo | Severidad |
|---|---|---|---|---|---|
| 1 | 39 (recuadro) vs 114 (AI use declaration) | Recuadro: "DRAFT pending the author's reading." Declaración: "All results, proofs and references were reviewed by the author, who takes full responsibility for the content." | Son incompatibles: el borrador está pendiente de lectura del autor (README.md:137, "nota corta … DRAFT"). | autoría | media |
| 2 | 32 (abstract) | "We record a path-reweighting proof, formalised in Lean~4" | Lo que está en Lean es la prueba por inducción sobre la recursión de primer paso, no la reponderación de trayectorias (TEOREMA.md:28: "Prueba (por inducción, la de Lean)"). Además quedan fuera de Lean la identificación de la recursión con la ley de la cadena, la sumabilidad y ρ > 0 (l. 111; revision.md:49). El abstract no da esas salvedades. | falta salvedad | baja |
| 3 | 74, 85 | "For $r\ne1$ the winning probability is …"; la Proposición `prop:chains` dice que "the converse is Section~\ref{sec:lit}". | La §3 sólo cubre r ≠ 1. El caso r = 1 (p = q, los dos sistemas son la misma cadena) es trivial, pero la nota no lo dice. TEOREMA.md:60 sí: "Con r = 1 la conjetura es trivial, porque p = q". | falta salvedad | baja |
| 4 | 91–92 | "Write $a_i=p(i)$." A continuación los numeradores usan $p_1,q_2,p_2,q_1$ y nunca $a_i$. | La notación $a_i$ viene de revision.md:60 (coeficientes de N = 4) y no se usa en la nota. $p_i$, $q_i$ no están definidos (en la l. 44 se escribe $p(i)$). | distinto | baja |

---

## Correcciones requeridas

1. **(1)** Hacer coherentes el recuadro y la declaración de IA. Mientras el borrador esté pendiente de lectura: "All results, proofs and references will be reviewed by the author before submission; the author takes full responsibility for the content."
2. **(2)** En el abstract: "We record a path-reweighting proof; its inductive form is formalised in Lean~4 (the link between the recursion and the chain is not formalised)."
3. **(3)** En la §3 o en la prueba de la Proposición `prop:chains`, agregar "for $r=1$ we have $p=q$ and there is nothing to prove".
4. **(4)** En la l. 91, reemplazar "Write $a_i=p(i)$" por "Write $p_i=p(i)$, $q_i=q(i)$".
