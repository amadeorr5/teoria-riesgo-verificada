# Auditoría de la nota contra la prueba — proyecto 28

**Fecha:** 2026-12-03. **Autor del trabajo auditado:** Amadeo Rodríguez Ribas (FCE-UBA, ORCID 0009-0006-9363-9605). Auditoría hecha con IA como herramienta, a pedido de Amadeo.

**Archivos comparados**
- Nota: `nota/main.tex` (commit `628139f`), `nota/refs.bib` (commit `167e26b`).
- Prueba: `PRUEBA.md` (commit `628139f`), `PRUEBA_2.md` (commit `628139f`), `README.md` (commit `628139f`), `INTENTOS.md` (commit `dc521a8`).
- Lean: `lean/CertificadoFarkas.lean` (commit `dc521a8`).
- Revisiones: `revision.md` (commit `c82b198`, R1, sobre `PRUEBA.md` en c8aaa26) y `revision_2.md` (commit `56c6682`, R2, sobre `PRUEBA_2.md`, los cambios de `PRUEBA.md`, el Lean y la nota en 167e26b).
- Consulté `experimentos/exp05_*.py` para la grilla de 400 strikes.

**Lo que está bien (chequeado):**
- Marco y citas: (1.5), (1.6) y (1.7) y su numeración coinciden con PRUEBA.md:9–11 y revision.md:20–24. La frase de Jourdain–Pagès ("could not exhibit an example …"), Guéant (n = 2, n ≥ 3 abierto) y Zenodo (no decide si el orden vale sin (1.5)) coinciden con PRUEBA.md:15–18 y revision.md:26–36. La corrección de R1 (no atribuir Q1 a JP; revision.md:13, :33) está aplicada en la l. 49: Q1 se atribuye a Guéant y a Zenodo.
- Proposición `prop:fam`: (a) mínimo λ/√3 = λ√3/3 y (b) certificado Λ = I, y = (λ²/6)·1, R = G para λ ≥ 2. Coinciden con PRUEBA.md:36–48. Recalculé el certificado racional de la l. 79: (361/1800)·‖v‖² = 361/600, tr(Λ′Σ) − Σy = 2 − 1,805 = 39/200.
- Teorema `thm:main`: α, β, α + β, la regla de elección, la martingala y la ley de Y coinciden con PRUEBA.md:52–76 y con R1 (revision.md:53–63). π/√3 ≈ 1,8138 y el 1,0077 en λ = 1,8 coinciden con PRUEBA.md:84 y revision.md:55. La heurística que R1 marcó sin prueba (revision.md:64) ya no está en la nota: la reemplaza la Proposición `prop:indep`, que sí está probada.
- Corolario `cor:pd`: Y_i, η, 761/400 + (22421/1444)δ, 4693/651100 ≈ 0,0072 y λ_min ≈ 3,25·10⁻³ coinciden con PRUEBA.md:86–92 y revision_2.md:39–44.
- Lema `lem:arcsine`: L, K, D, D′, la cota de D″ y los valores D(1/√3) ≈ 0,1718 y D(2/3) ≈ 0,1846 coinciden con PRUEBA_2.md:141–145 y revision_2.md:30. La notación K está unificada (revision_2.md:116).
- Teorema `thm:sharp`: la regla baricéntrica, la ley de |m|, Strassen con aleatoriedad nueva y la escala para λ > √3 coinciden con PRUEBA_2.md:119–147 y revision_2.md:27–34. Las covarianzas racionales en λ = √3 son correctas.
- Remark `rem:homog` rotulado "sketch", como pide revision_2.md:35, :95. Proposición `prop:indep` coincide con PRUEBA_2.md:160–163 y revision_2.md:46–54.
- §Open: Q2 abierta y la evidencia del LP (λ = 1,9 con 9 corrimientos; λ = √3 con t = 0,05 y la corrida de HiGHS con status 4) coinciden con PRUEBA_2.md:155–159. Está rotulada "weak", con "Feasibility of this relaxation proves nothing about $X$".
- Lean: `grep` de `sorry`, `admit`, `axiom` y `native_decide`: 0 coincidencias. `W = !![19/30, 19/60, -19/60; 0, 19/60, 19/60]` son las columnas (λ/3)Mu_i con λ = 19/10, y `Sig = diag(1, 1/3)`. El enunciado de `sin_acoplamiento_gaussiano` (R PSD, R i i = 1 ⇒ ¬(W R Wᵀ − Sig).PosSemidef) coincide con Methods (l. 162). Los tres pasos que quedan en papel son los de revision_2.md:69–73. R2 compiló el archivo y obtuvo axiomas estándar (revision_2.md:58–61).
- Methods: el umbral 1,73208 del LP angular, Monte Carlo con 2·10⁶ muestras y 2,2 errores estándar, y la grilla de 400 strikes (exp05, `j/400`) coinciden con PRUEBA.md:96–100 y PRUEBA_2.md:151.
- Recuadro y declaración de IA: las revisiones las hicieron "independent AI agents, that is, separate AI instances …, not human referees"; "No human referee has checked this work, and the author has not yet read this draft. All results … will be reviewed by the author before any submission". No se contradicen. No hay frases "independent reviewer" que oculten que el revisor fue una IA.
- Autoría: nombre, afiliación y ORCID correctos. La IA no figura como autora.

| # | Línea(s) .tex | Qué dice la nota | Qué dicen la prueba o la revisión | Tipo | Severidad |
|---|---|---|---|---|---|
| 1 | 38 (recuadro) | "all numbered results (Proposition~\ref{prop:fam}, Theorem~\ref{thm:main}, Corollary~\ref{cor:pd}, Lemma~\ref{lem:arcsine}, Theorem~\ref{thm:sharp} and Proposition~\ref{prop:indep}) are proved and passed two rounds of internal review" | R1 revisó sólo `PRUEBA.md` en c8aaa26 (revision.md:3): la Proposición 1, el Teorema 2 y la robustez con δ < 0,0072 sin la cota exacta (revision.md:49). El Lema 4, el Teorema 3 y la proposición del índice independiente están en `PRUEBA_2.md`, que sólo vio R2 (revision_2.md:6, :15–19). revision_2.md:93 confirma dos rondas ("revisión 1 más esta") sólo para `prop:fam`, `thm:main` y `cor:pd`, y en :94 dice que `thm:sharp`, `lem:arcsine` y `prop:indep` "pueden pasar a 'reviewed'" con esa única revisión. | más fuerte | media |
| 2 | 31 (abstract) | "The infeasibility certificate at $\lambda=19/10$ is verified in exact arithmetic and in Lean~4 with Mathlib." | Lean verifica sólo el enunciado reducido (W R Wᵀ − Σ no PSD para R de correlación). La reducción desde (1.5) tiene tres pasos en papel (revision_2.md:69–73; PRUEBA_2.md:174), que Methods (l. 162) sí declara. El abstract no lo dice. | falta salvedad | baja |

---

## Correcciones requeridas

1. **(1)** En el recuadro, separar las rondas: "Proposition~\ref{prop:fam}, Theorem~\ref{thm:main} and Corollary~\ref{cor:pd} passed two rounds of internal review; Lemma~\ref{lem:arcsine}, Theorem~\ref{thm:sharp} and Proposition~\ref{prop:indep} passed one (round 2)."
2. **(2)** En el abstract, escribir "is verified in exact arithmetic and, after a reduction done on paper, in Lean~4 with Mathlib".
