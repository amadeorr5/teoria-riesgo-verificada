# Auditoría de la nota contra la prueba — Proyecto 07

Fecha: 2026-12-03.

Archivos comparados:
- `nota/main.tex` (commit 077b03e).
- `TEOREMA.md` (commit 077b03e), `README.md`.
- `revision.md`, `revision_2.md`, `revision_3.md`, `revision_4.md`.
- Enunciados de `no_existe_Z` en `lean/*.lean`.

## Qué se revisó y está bien

- Definiciones y Conjetura 5.1.
- Lema de la dirección fácil.
- Teorema n = 4: las leyes, los momentos ($53/20$, $837/100$, $2899/100<2923/100$, $6/25$), $\Psi$ con todos sus coeficientes, $t_1=51/50$, el 300 y el valor $1467/2\,000\,000$.
- Lema del toque: el enunciado incluye $\Delta>0$ y $n\ge4$.
- Teorema para todo n par: $P$, $P'$, $\omega$, los momentos, $\Delta=p/2$ y $D\ge0$ (revisión 3).
- Versión discreta para n = 4..12 y el par con $p=1/256$.
- Proposición del soporte: el par coincide con TEOREMA §5.1.
- Reducciones de la Conjetura 5.2.
- Teorema impar con "finitely many terms": es el matiz de la revisión 4.
- Lema del toque en la frontera con $\Delta>0$: es la corrección de la revisión 4.
- Unas 2650 búsquedas [N] y la conjetura para n impar marcada como conjetura.
- Recuadro sobre Denuit–Liu–Meyer: coincide con revision.md:92–98 y con README.
- Lean: las hipótesis de `no_existe_Z` (integrabilidad de $\lvert z\rvert^d$, momentos, `∀ t` en las dos familias) coinciden con lo que describe la nota. Ningún archivo contiene `sorry`.
- Autoría, afiliación y ORCID correctos.

## Hallazgos

| # | Líneas .tex | Qué dice la nota | Qué dicen la prueba o la revisión | Tipo | Severidad |
|---|---|---|---|---|---|
| 1 | 35 (resumen) | "If the gap $\E(Y-t)_+^{n-1}-\E(X-t)_+^{n-1}$ vanishes at a point below which $X$ has a single atom, no intermediate $Z$ exists." | Falta $\Delta=\E Y^{n-1}-\E X^{n-1}>0$, y también $n\ge4$. El Lema del toque (nota l. 121; TEOREMA.md:189) lo exige. Sin esa hipótesis la frase es **falsa**: con $X=Y=\tfrac12\delta_0+\tfrac12\delta_2$ y $t_0=1$, la diferencia se anula, $X$ tiene un solo átomo debajo de 1 y $Z=X$ sirve. Es el mismo contraejemplo de revision_4.md:30–32 para el Lema 5′. | más fuerte | alta |
| 2 | 35, 222, 226 (y 42) | "certified instances for $n=6,8,10$"; "All files compile without sorry"; "The results were checked in four internal review rounds" | `ContraejemploN10.lean` no fue revisado en ninguna ronda. revision_2.md:5 cubre N6, N8 y Casco; revision_3.md cubre FamiliaN4; revision.md cubre Contraejemplo.lean. Que compile y no tenga `sorry` sólo lo afirma el autor (TEOREMA.md:203). | falta salvedad | baja |
| 3 | 121, 124 | El enunciado dice "at most one atom"; la prueba sólo trata "If $P_X\vert_{(-\infty,t_0]}=p\,\delta_{x_1}$" | Falta el caso sin masa, que TEOREMA.md:197 cubre: $\sigma\ge0$ con masa 0. Es trivial, pero la prueba de la nota no lo dice. | falta salvedad | baja |
| 4 | 229 vs 42 | "All results, proofs and references were reviewed by the author" | El recuadro de la l. 42 dice "DRAFT pending the author's reading". | autoría | baja |

## Correcciones requeridas

1. Resumen, l. 35: agregar "and $\E X^{n-1}<\E Y^{n-1}$". Por ejemplo: "If $X$ is strictly below $Y$ in the $(n-1)$-th moment and the gap … vanishes at a point below which $X$ has at most one atom, no intermediate $Z$ exists ($n\ge4$)".
2. l. 222 y 226: revisar `ContraejemploN10.lean` (compilar, `#print axioms`, fidelidad del par) o indicar en la nota que el caso n = 10 no pasó revisión independiente.
3. l. 124: agregar una línea para el caso en que $X$ no tiene masa en $(-\infty,t_0]$.
4. Declaración de IA: dejar "reviewed by the author" para después de la lectura de Amadeo.
