# Auditoría de la nota contra la prueba — proyecto 20

**Fecha:** 2026-12-03. **Autor del trabajo auditado:** Amadeo Rodríguez Ribas (FCE-UBA, ORCID 0009-0006-9363-9605). Auditoría hecha con IA como herramienta, a pedido de Amadeo.

**Archivos comparados**
- Nota: `nota/main.tex` (commit `947e64e`), `nota/refs.bib` (commit `78a7c93`).
- Prueba: `TEOREMA.md`, `CARACTERIZACION.md`, `CARACTERIZACION_GENERAL.md` (commit `25c1877`), `INMERSION_INFCONV.md` (commit `78a7c93`), `README.md` (commit `78a7c93`), `lean/VarianteFinita.lean` (commit `25c1877`).
- Revisiones: `revision.md` (commit `bcdd2f6`, ronda 1), `revision_2.md` (commit `6780e08`), `revision_3.md` (commit `73aaafe`), `revision_4.md` (commit `a07e31c`).
- Consulté `INTENTOS.md` (commit `25c1877`, intentos 3–5) y la cabecera de `experimentos/exp02_teorema6.py`.

**Lo que está bien (chequeado):**
- Teorema `thm:main`: recalculé con fracciones la tabla de costos (las nueve entradas), los conjuntos S_A = [0,2] ∪ [100,102] y S_B = [0,2] ∪ [10,12], y las asignaciones de las cotas superiores (ℙ₂(A∖E₁) = 1/10, ℙ₂(B∖E₁) = 3/16 ≤ 1/5). Los cuatro valores y los pasos 1–4 coinciden con TEOREMA.md:40–79 y revision.md:139–143.
- Proposición `prop:robust`: la forma sup, la desigualdad estricta y {X ≥ x} coinciden con revision.md:128–133. El punto (3) ya dice "four uniform conventions … sandwich", como pidió revision_2.md:120–125.
- Teorema `thm:finite`: S_A = [0,2] ∪ [10,12] ∪ [100,102] y S_B = [0,2] ∪ [10,12] ∪ [20,22] (recalculados), los cuatro valores y la descripción de Lean (más fuerte que lo enunciado) coinciden con revision_2.md:89–114.
- §`sec:char`: Lemas `lem:A` y `lem:B`, Teorema `thm:char` y Corolario `cor:infconv` coinciden con CARACTERIZACION.md:30–64. Están aplicadas las tres frases de revision_2.md:116–130 ("half-line, ∅ or ℝ" en las l. 83 y 257; "restricted to finite Ω and under (N2)"; el recuadro actualizado). También la cita de la l. 369 del TeX (revision_2.md:63) y el dato de 288 pares (revision_2.md:86).
- §`sec:general`: Lema `lem:Agen`, Proposición `prop:lex` (incluida la salvedad M1, S′*_∅ = ℝ) y el esbozo del Teorema `thm:emb` coinciden con CARACTERIZACION_GENERAL.md:98–200. M2 (Debreu vía Bridges–Mehta, inclusiones débiles), M3, M4 (sin arctan) y M5 (l. 302, "provided the representation … We checked that representation only on finite spaces") están aplicadas.
- Teorema `thm:notch`: δ, M, y₀ = −9/40, Λ₂(y₀) = 9/80, L²_{v₀} = (−∞, −v₀), el reparto óptimo único F = R′, los eventos C_a y O_a para a ∈ [−1/2, −9/20] y la cadena w(C_a) < w(O_a) < w(C_{a′}) coinciden con INMERSION_INFCONV.md:27–105. Las correcciones 1, 3 y 4 de revision_4.md:268–271 están aplicadas: la línea de "todo S_E es semirrecta" (l. 321), la robustez en las tres formas de representación (enunciado y l. 323) y ρ₂(0) = 0 con Λ₁ ≥ δ (l. 319). Métodos (a = −0,475 y −0,5, control sin muesca) coincide con INTENTOS, intento 5, y con `exp02_teorema6.py`.
- Recuadro: rondas 1–4, 5832 familias, 563 eventos y 21 valores de a coinciden con las revisiones. Citas textuales de Liu–Schied y de LTW §3.1 verificadas en revision.md:126, :146 y revision_2.md:134. "In the reading of Liu and Schied" aplica el matiz de revision.md:146.
- Autoría y declaración de IA: nombre, afiliación y ORCID correctos. La IA no figura como autora. La declaración ("will be reviewed by the author before submission") **es coherente** con el recuadro "DRAFT pending the author's reading".

### Chequeo especial: salvedad de la convención "≤" en el Teorema `thm:notch` (revision_4.md)

| Pedido de revision_4.md | Estado en la nota |
|---|---|
| (b) Línea que prueba que todo S_E es semirrecta (corrección 1, :268) | **Aplicado**, l. 321: "every contribution $L^1_u+L^2_{v'}$ is $\R$, $\emptyset$ or a left half-line: the one missing point of $L^2_{v'}$ is either interior or added to $\R$. So every $S_E$ is too." |
| (c) Robustez del lado de la representación (corrección 3, :270) | **Aplicado** en el enunciado (l. 313: "nor $\LVaR^{+,w}$, nor of the strict-inequality or $\{X\ge x\}$ forms") y en la l. 323. |
| (a) Salvedad "≤" de los agentes (corrección 2, :269; :264 "Hay que decirlo para no sobrevender") | **Aplicado sólo en parte.** Está en el Remark `rem:conv` (l. 326–330), que viene **después** del esbozo de prueba (l. 316–324), y en la última oración de la l. 332 ("Under the paper's convention, …"). **No está** en el enunciado del Teorema (l. 308–314), ni en el abstract (l. 37), que anuncia el resultado ("we show that this can fail for an inf-convolution whose acceptance sets are nested half-lines. In that example one agent's $\Lambda$ is decreasing and the other's differs from it at a single point"), ni en la hoja de ruta de la introducción (l. 69), ni en la apertura de la sección (l. 306: "One might hope … It is not."). |

Veredicto: la salvedad está cerca del teorema, pero no es prominente: no figura en el enunciado ni en los lugares donde se anuncia el resultado (abstract, introducción y apertura de la §`sec:notch`).

| # | Línea(s) .tex | Qué dice la nota | Qué dicen la prueba o la revisión | Tipo | Severidad |
|---|---|---|---|---|---|
| 1 | 37 (abstract), 69, 306, 308–314 | El abstract anuncia el ejemplo de la muesca sin salvedad. El enunciado del Teorema `thm:notch` define $\rho=\LVaR_1^{\Prob_1}\infc\LVaR_2^{\Prob_2}$ sin decir que el resultado depende de la convención "≤" de los agentes. La salvedad aparece recién en el Remark `rem:conv` (l. 326–330), después del esbozo. | revision_4.md:146: "**En el lado de los agentes no** [es robusto]: si ρ₁ y ρ₂ se definen con desigualdad estricta, la muesca es invisible y el ejemplo desaparece. Hay que decirlo." :264: "Hay que decirlo para no sobrevender." INMERSION_INFCONV.md:15–20 pone la advertencia en un recuadro al lado del enunciado, y README.md:203–204 la repite. La nota la deja fuera del enunciado y del abstract. | falta salvedad | media |
| 2 | 332 | "Together with Theorem~\ref{thm:emb}, Theorems~\ref{thm:main} and \ref{thm:notch} exhibit the only two ways in which the inf-convolution can fail to be a $\LVaR^w$ when $\Omega$ is never acceptable" | La dicotomía usa el Teorema `thm:emb`, que es para funcionales inducidos por downsets. Para la inf-convolución en Ω infinito, la representación de la Prop. 8 como funcional inducido "only on finite spaces" está comprobada (l. 302; recuadro, ítem (ii); revision_3.md:231, M5; CARACTERIZACION_GENERAL.md:207, "[Condicional …]"). La l. 332 no repite esa condición. | falta salvedad | baja |
| 3 | 37 (abstract) vs 64, 110, 157 | Abstract: "not $\LVaR^w$ for any function $\Lambda$ and any capacity $w$". Teoremas `thm:intro` y `thm:main`: "for any $\Lambda:\R\to[0,1]$". Paso 1 de la prueba: "if $\Lambda(x_0)=1$". | Para Λ real cualquiera el paso 1 tiene que decir "Λ(x₀) ≥ 1". El argumento vale igual (revision.md:143 lo comprobó para Λ: ℝ → [0,1]), pero el abstract dice más que los enunciados. | distinto | baja |
| 4 | 316–324 | El esbozo del Teorema `thm:notch` dice "in suitable ranges" en lugar de la hipótesis (H), y no remite a la prueba completa. | INMERSION_INFCONV.md:65 da (H) explícita, y revision_4.md:177 advierte: "Sin (H) el lema no vale: por ejemplo, E ⊆ R con r = 3/40 tiene S_E = ℝ". En cambio, el Teorema `thm:emb` (l. 299) sí remite a su archivo. | falta salvedad | baja |
| 5 | 67 | "For homogeneous beliefs and general $\Lambda$ the inf-convolution was described by Liu \cite{Liu2025} and by \cite[Theorem~3.4]{LTW2026}." | TEOREMA.md:107: "Liu–Tsanakas–Wei, Teorema 3.4, lo prueban con un supuesto de atingibilidad". La nota omite esa hipótesis. | falta salvedad | baja |

---

## Correcciones requeridas

1. **(1)** Agregar la salvedad al enunciado del Teorema `thm:notch`. Por ejemplo, después de definir ρ: "(with the agents' functionals defined with the weak inequality ``$\le$'' of \cite{LiuSchied2025}; see Remark~\ref{rem:conv})". Agregarla también al abstract ("under the paper's weak-inequality convention for the agents"), a la l. 69 y a la l. 306. Conviene mover el Remark `rem:conv` justo después del enunciado, antes del esbozo.
2. **(2)** En la l. 332, agregar "provided the representation of Proposition~8 of \cite{LiuSchied2025} holds on $\Omega$ (checked here on finite spaces)".
3. **(3)** Unificar abstract y enunciados. Una opción es escribir "for any $\Lambda:\R\to\R$" en los Teoremas `thm:intro` y `thm:main`, con "$\Lambda(x_0)\ge1$" en el paso 1. La otra es escribir "$\Lambda:\R\to[0,1]$" en el abstract.
4. **(4)** En el esbozo, escribir (H) explícitamente o decir "under the conditions (H) of the project file", y remitir a `INMERSION_INFCONV.md` para la prueba completa, como en la l. 299.
5. **(5)** En la l. 67, agregar "under an attainability assumption" al citar \cite[Theorem~3.4]{LTW2026}.
