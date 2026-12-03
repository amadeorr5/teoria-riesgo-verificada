# Auditoría de la nota contra la prueba — proyecto 21

**Fecha:** 2026-12-03. **Autor del trabajo auditado:** Amadeo Rodríguez Ribas (FCE-UBA, ORCID 0009-0006-9363-9605). Auditoría hecha con IA como herramienta, a pedido de Amadeo.

**Archivos comparados**
- Nota: `nota/main.tex` (commit `b8c1a8a`), `nota/refs.bib` (commit `3d53386`).
- Prueba: `PRUEBA.md` (commit `5b539fc`, n = 2), `PRUEBA_n3.md` (commit `581d014`, n ≥ 3), `README.md` (commit `581d014`), `lean/Contraejemplo.lean`, `lean/NMayor3.lean`.
- Revisiones: `revision.md` (commit `a84d308`, n = 2) y `revision_2.md` (commit `da4ea74`, n ≥ 3).
- Consulté `INTENTOS.md` (commit `5b539fc`), `lean-toolchain` y `lake-manifest.json` de la raíz.

**Lo que está bien (chequeado):**
- Ubicación y texto de la conjetura: "Section 9, Conjecture 1 in arXiv v2" (main.tex:42) y las versiones (i)–(iii) (main.tex:44–46) coinciden con PRUEBA.md:8–13 y con revision.md:22–23. La corrección 1 de revision.md:86 está aplicada.
- Lectura de M_D como "non-increasing" (main.tex:42 y :119), con la salvedad de que U² es estrictamente decreciente: es la corrección 3 de revision.md:88, aplicada.
- Lema 1 (main.tex:54–60): enunciado y prueba coinciden con PRUEBA.md:21–26 y revision.md:35–37.
- Teorema U² (main.tex:66–80): hipótesis a ∈ (0,2), a ≠ 1, b = 2 − a, 0 < c ≤ min(a,b); fórmulas √(2c)(√(1+s)−1)/s y (2−√2)√c; x* = bc/2; t = √(1+s) ∈ (1,√2). Coinciden con PRUEBA.md:32–45. La corrección 2 de revision.md:87 (c ≤ min(a, 2−a)) está aplicada, y el Remark (main.tex:82–84) reproduce el contraejemplo a = 1,5, c = 0,8 (0,28 contra 0,53; revision.md:46: 0,2831 y 0,5346).
- Ejemplo escalonado (main.tex:86–88): densidades 4, 4/3, 4/3, 4/9 y el total 4/9·1/8 + 4/3·3/8 = 5/9 contra 1/3 coinciden con PRUEBA.md:51–56 y revision.md:52–54.
- Teorema uniforme (main.tex:90–96): 15/16, 7/16, V ∈ [1/4,7/12) y (5/12,2/3], 5/12, 7/12, P(Sᶜ) ≥ 1/6, igual que PRUEBA.md:61–74 y revision.md:58–62. La respuesta a la pregunta de n = 2 para uniformes (main.tex:48, :50) coincide con revision.md:30 y :64.
- Teorema n ≥ 3 (main.tex:100–108): s, β, α, λ, c, la cota nβ/2, la masa β[(n−1)(1−s)+s], la diferencia β[(n−3)/2 + 1/(2(n−1))] y el caso n = 3 (7/12 contra 1/2) coinciden con PRUEBA_n3.md:8–34 y revision_2.md:20–58. Rehíce la suma de cabezas: Σh_i = s·Σk_i = ns = c.
- Remark de la cota óptima (main.tex:110–112): β ≤ 1/(n(1−s)), y para n = 3, β = 4/9, 7/9 contra 2/3. Recalculé: β[(2)(3/4)+1/4] = 7/9 y 3·(4/9)/2 = 2/3. Es la sugerencia 1 de revision_2.md:87, aplicada.
- Sección de métodos: grillas 1/36–1/144 (PRUEBA.md:80), n ≤ 8 exacto (PRUEBA_n3.md:46), Monte Carlo 0,583 (PRUEBA_n3.md:47: 0,5828). Toolchain v4.36.0 y Mathlib `fc4f59e` coinciden con `lean-toolchain` y `lake-manifest.json`; los commits `f6ffc62` y `5b539fc` son los que agregan los archivos Lean. Axiomas estándar: revision.md:69 y revision_2.md:66.
- Crédito a He (main.tex:48): refuta la principal y (ii) con dos marginales distintas y deja (i) y (iii) sin resolver (revision.md:78). La caja aclara que los números de [CLLW2021] son de arXiv v2.
- Autoría, afiliación y ORCID (main.tex:21–23) cumplen la regla 9, y la declaración dice que la IA no es autora.

| # | Línea(s) .tex | Qué dice la nota | Qué dicen la prueba o la revisión | Tipo | Severidad |
|---|---|---|---|---|---|
| 1 | 37 (caja) y 128 (AI use declaration) | Caja: "\textbf{DRAFT pending the author's reading.}" Declaración: "All results, proofs and references were reviewed by the author, who takes full responsibility for the content." | Las dos frases se contradicen: o el autor ya revisó todo o la lectura está pendiente. README.md:31 también describe la nota como "paquete de lectura" en DRAFT. | autoría | media |
| 2 | 122 | "we checked the arithmetic cores: … and, for every $n\ge3$ and $\beta>0$, the strict inequality of Theorem~\ref{thm:n3} together with $\alpha\ge\beta$." | `alpha_ge_beta` (NMayor3.lean:26) tiene la hipótesis `hβ1 : β ≤ 1`, y revision_2.md:68 dice "prueba α ≥ β si β ≤ 1". α ≥ β no vale para todo β > 0. | falta salvedad | baja |
| 3 | 122 | "the inequality between the two closed forms of Theorem~\ref{thm:U2}" | revision.md:70: `izquierda_gt_derecha` enuncia la desigualdad con la forma sin simplificar (1/√a + 1/√(2−a) − √a/(√2√(2−a)) − √(2−a)/(√2√a)), es decir m/√c "antes de simplificar". La igualdad con √2(√(1+s)−1)/s se verificó con sympy (revision.md:45), no en Lean. | distinto | baja |
| 4 | 48, 54–60 | "He \cite{He2026} disproved the main statement and (ii) with two different marginals, using the size of an atom". El Lema 1 se presenta sin atribución. | revision.md:82: "El método (un átomo vía ∫min) es el mismo tipo de obstrucción que usa He. La novedad está en aplicarlo a la familia de escala y en el caso uniforme con dos átomos. Conviene citarlo así." La nota menciona el átomo de He pero no dice que el Lema 1 es la misma obstrucción ni dónde está la novedad. | crédito-novedad | baja |
| 5 | 30 (abstract) | "with $F$ the law of $U^2$, the inclusion fails for every non-uniform $\lambda$" | El teorema (main.tex:71, PRUEBA.md:37) dice λ ≠ (1/2,1/2). "non-uniform λ" es correcto pero, en una frase que enseguida habla de "F uniform", se puede confundir con uniformidad de F. | distinto | baja |
| 6 | 37 (caja) y 128 (AI use declaration) | "All results passed internal review in two rounds". La declaración enumera los usos de la IA (ideas, literatura, cómputos, Lean) y no menciona la revisión. | bitacora/2026-11-30.md:25: las rondas de revisión "fueron con revisores simulados por IA"; revision.md y revision_2.md no tienen autor humano. La declaración omite ese uso, y "internal review" puede leerse como revisión humana. | autoría | baja |

Observación fuera de la nota (no la afecta, porque la nota no da α): PRUEBA_n3.md:41 dice "β = 4/9 y α = 28/9" y revision_2.md:52 dice "β = 4/9 (α = 7/3)". Con α = (1 − β(1−s))/s, s = 1/4 y β = 4/9 sale α = (1 − 1/3)·4 = 8/3. Los dos valores están mal. Además, README.md:31 dice todavía "n ≥ 3 está marcado como sin revisar", que ya no es cierto: la caja de la nota (main.tex:37) habla de dos rondas, como corresponde.

---

## Correcciones requeridas

1. **(1)** Unificar caja y declaración de IA: mientras la nota esté pendiente de lectura, la declaración no puede decir que el autor revisó todo. Por ejemplo, dejar en la declaración "will be reviewed by the author before circulation" hasta que Amadeo la lea, y entonces sacar la caja.
2. **(2)** Escribir "and $\alpha\ge\beta$ for $\beta\le1$" (o "under the hypotheses of the theorem").
3. **(3)** Decir que Lean verifica la desigualdad en la forma sin simplificar de Lemma 1 y que la simplificación a √(2c)(√(1+s)−1)/s es una identidad algebraica verificada aparte.
4. **(4)** Agregar una frase en §1 o tras el Lema 1: "The atom bound is the same obstruction used by He; what is new here is its use inside one scale family and the two-atom argument for uniform marginals."
5. **(5)** En el abstract, cambiar "every non-uniform $\lambda$" por "every $\lambda\neq(1/2,1/2)$".
6. **(6)** Agregar a la declaración de IA que las dos rondas de revisión interna se hicieron con IA, y decirlo también en la caja ("internal AI-assisted review").
7. **(Fuera de la nota)** Corregir α = 8/3 en PRUEBA_n3.md:41 y revision_2.md:52 (no es un error de la nota), y actualizar README.md:31.

## Correcciones aplicadas (2026-12-03)

Aplicadas con el OK de Amadeo, con IA como herramienta. La nota recompila (`latexmk -pdf`) sin referencias indefinidas.

1. **Hecho.** La declaración ya no dice que el autor revisó todo: dice que el autor va a revisar resultados, pruebas y referencias antes de cualquier envío. La caja DRAFT queda y dice lo mismo.
2. **Hecho.** Sección Lean: "and $\alpha\ge\beta$ for $\beta\le1$", separado de la desigualdad estricta (que sí vale para todo β > 0).
3. **Hecho.** Sección Lean: Lean verifica la desigualdad con el lado izquierdo en la forma sin simplificar del Lema 1; la simplificación a √(2c)(√(1+s)−1)/s se verificó aparte con álgebra computacional, no en Lean.
4. **Hecho.** En §1, tras la mención de He: la cota del átomo es el mismo tipo de obstrucción; lo nuevo es su uso dentro de una familia de escala y el argumento de dos átomos para uniformes.
5. **Hecho.** Abstract: "every $\lambda\neq(1/2,1/2)$".
6. **Hecho.** Caja y declaración: las dos rondas fueron chequeos internos hechos con verificación independiente asistida por IA, no por árbitros humanos.
7. **Hecho en parte.** `PRUEBA_n3.md`:41 corregido a α = 8/3 y `README.md`:31 actualizado (la revisión cubre n = 2 y n ≥ 3). **No se tocó `revision_2.md`:52** (α = 7/3 sigue ahí): es el archivo de la revisión y se pidió expresamente no editarlo.
