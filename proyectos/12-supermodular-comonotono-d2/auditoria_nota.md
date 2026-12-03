# Auditoría de la nota contra la prueba — Proyecto 12

Fecha: 2026-12-03.

Archivos comparados:
- `nota/main.tex` (commit d002ec0).
- `TEOREMA.md` (commit d002ec0), `README.md`, `INTENTOS.md`.
- `revision.md`.
- `lean/Potenciales.lean`, sólo el enunciado de `existen_potenciales`.
- Para las dos menciones atribuidas a Côté–Wang (Tchen, Teorema 5, y Villani, Teorema 5.10), que ningún archivo de revisión cubría: la versión HTML de arXiv:2502.17803. Las dos menciones están en el paper.

## Qué se revisó y está bien

- El teorema principal, con φ Borel y esperanzas bien definidas, y su consecuencia para $\le_{\mathrm{sm}}^\dagger$.
- El corolario en toda dimensión.
- El Lema de potenciales: cotas $K(u,0)\le a(u)\le-K(0,u)$ y la medibilidad por monotonía a cada lado.
- Los pasos 0 y 2 y la cota inferior. Coinciden con TEOREMA §2–3 y con revision.md §2–3.
- Ejemplo de renovación. Lo recalculé:
  - las marginales;
  - los valores de φ sobre el soporte;
  - las fracciones parciales;
  - $\sum 2(n-1)/(n(n+1)(n+2))=1/2$, $E\varphi=1/3$ y el valor comonótono $1/2$;
  - $E\varphi(X,y_0)=\infty$.
- La reformulación de CSS según Kołodziejek (TEOREMA §7), con la salvedad de que el original no se leyó (recuadro y l. 64).
- Créditos a Schachermayer–Teichmann (Prop. 2.1), BGMS (Prop. 1.5), Rockafellar y Simons. Coinciden con revision.md §6, y la novedad está rebajada como pidió la revisión.
- Citas de Côté–Wang (Def. 3, Ej. 1, Prop. 5, Teo. 7, Cor. 1) y la frase textual de la pregunta abierta.
- Lean: el enunciado de `SupermodD2.existen_potenciales` coincide con la nota; toolchain v4.36.0 y Mathlib fc4f59e; sin `sorry`; axiomas estándar (revision.md §5). Lo que queda fuera de Lean está bien declarado.
- Autoría, afiliación y ORCID correctos.

## Hallazgos

| # | Líneas .tex | Qué dice la nota | Qué dicen la prueba o la revisión | Tipo | Severidad |
|---|---|---|---|---|---|
| 1 | 36 (resumen) | "The comparison under a marginal integrability condition goes back to Cambanis, Simons and Stout (1976)" | TEOREMA.md:88 y 95: el original **no se leyó**, y la condición viene de la reformulación de Kołodziejek (2018). El recuadro (l. 43) y la l. 64 lo dicen, pero el resumen afirma qué contiene CSS sin la salvedad. | crédito-novedad | baja |
| 2 | 147 vs 43 | "All results, proofs and references were reviewed by the author" | El recuadro de la l. 43 dice "DRAFT pending the author's reading". | autoría | baja |

No encontré discrepancias de fondo. Los enunciados, las hipótesis, el ejemplo y el alcance de Lean coinciden con TEOREMA.md y con la revisión.

## Correcciones requeridas

1. Resumen: decir "goes back, as restated in [Kołodziejek 2018], to Cambanis, Simons and Stout (1976)", o dejar la frase hasta haber leído el original.
2. Declaración de IA: dejar "reviewed by the author" para después de la lectura de Amadeo.
