# Auditoría de las notas contra las pruebas — proyecto 03

**Fecha:** 2026-12-03. **Autor del trabajo auditado:** Amadeo Rodríguez Ribas (FCE-UBA, ORCID 0009-0006-9363-9605). Auditoría hecha con IA como herramienta, a pedido de Amadeo.

El proyecto tiene dos notas. Cada una tiene su sección.

---

## A. `nota/determinantes_ruina.tex` (Grigutis–Jankauskas, Teorema G, bi-estacional)

**Archivos comparados**
- Nota: `nota/determinantes_ruina.tex` (commit `077b03e`), `nota/refs_dn.bib`.
- Prueba: `PRUEBA.md` (commit `ec05924`), `README.md`, `lean/DeterminantesRuina.lean`.
- Revisión: `revision.md` (R14).
- Consulté `INTENTOS.md` (intento 9) para ver qué correcciones de la revisión se aplicaron.

**Lo que está bien (chequeado):** el enunciado del Teorema 1 (hipótesis h ≥ 0, h₀ > 0, Σh ≤ 1; 0 ≤ σ_j ≤ 1 − h₀ − h₁; r_j ≥ 1), los Lemas 2–3 y la prueba, que coinciden con PRUEBA §7 y con Lean (`inv_all`, `D_succ`). Los axiomas declarados coinciden. El signo de la Conjetura 1 de AG (D₀ = −(1+a+b+s₀)/s₀) y las dos erratas de la p. 6 coinciden con revision.md:51–52. Los números de los chequeos (700 leyes con n ≤ 23; 40 pares con n ≤ 12) coinciden con `exp01_log.txt`, PRUEBA.md:145 y :284. Las correcciones de revision.md:88 ya están aplicadas: "skip-free" reemplazado, cita de AG completa (vol. 52, pp. 6161–6178), Coffman 2021 y erratas mencionadas. La autoría y la declaración de IA cumplen la regla 9.

| # | Línea(s) .tex | Qué dice la nota | Qué dicen la prueba o la revisión | Tipo | Severidad |
|---|---|---|---|---|---|
| A1 | 38–40 (abstract), 146–152 (Remark), 166–168 (Teorema G) | "probabilistically, $1/r_n$ is the probability that the surplus process, started at $n$, first exceeds level $n$ by jumping to $n+2$". El Teorema G incluye en su enunciado: "equivalently the probability that the killed chain started at $n$ first enters $[n+1,\infty)$ at $n+\kappa$". El Remark afirma "Then $c_{i,j}$ and $d_{i,j}$ are the probabilities…" | La identificación probabilística nunca se prueba. PRUEBA.md:31: "La prueba de abajo es puramente algebraica: la probabilidad sólo sirve como guía". :56 y :248 la presentan como "Lectura probabilística", entre paréntesis. La revisión verificó el álgebra y no esta equivalencia. Además, el abstract omite "antes de la ruina" (PRUEBA.md:31: "antes de arruinarse"). | más fuerte | media |
| A2 | 42–43 (abstract), 184, 190 | "As corollaries we settle the non-vanishing conjectures of Alencenovič and Grigutis". En el cuerpo: "We only sketch the argument here; the full computation is in the project files" y "Corollary [proof sketched above]" | revision.md:69 y :88 pidieron incluir en la nota el argumento de PRUEBA §9.2 (identidad de ρ_{n+1} y desigualdad L(ρ_{n+1}) ≥ π_nL(ρ_n)). Según INTENTOS (intento 9), sólo se lo marcó como esbozo. El abstract presenta como resueltas dos conjeturas cuya prueba no está en la nota, y no avisa que es un esbozo. | falta salvedad | media |
| A3 | 40–42 (abstract) | "The proof is elementary and has been formalized in Lean 4 with Mathlib. The same argument gives the κ×κ analogue … and … any killed chain…" | En Lean sólo está el Teorema 1 (README.md:21–22; revision.md:90: "Lo de §8, §9 y B1/B2 no está en Lean"). Con este orden de frases se puede leer que las extensiones también están formalizadas. §5 de la nota lo aclara; el abstract no. | falta salvedad | baja |
| A4 | 213–214 | "Theorem 1 is formalized … (file DeterminantesRuina.lean, theorem grigutis_jankauskas')" | `grigutis_jankauskas'` (lean l. 279–283) enuncia sólo las cuatro desigualdades de la conjetura. La fórmula de paso y r_j ≥ 1 están en `D_succ` (l. 191–194), y D_j ≠ 0 en `inv_all`. La cota 0 ≤ σ_j ≤ 1 − h₀ − h₁ y la fórmula producto D_n = (−1)^n ∏ r_j no aparecen como enunciados en Lean. | distinto | baja |
| A5 | 218–219 | "and as an identity of rational functions for $n\le5$" | PRUEBA.md:146: "identidad de funciones racionales en $h_0,\dots,h_3$ simbólicos, $N\le5$". Es decir, sólo para leyes con soporte en {0,…,3}. | falta salvedad | baja |
| A6 | 35–36 | "Before this note it was known only for claims without odd values, for Bernoulli and geometric claims, and asymptotically." | README.md:14 dice que se leyó Grigutis, AIMS Math. 2023, en arXiv v1, y aclara: "No revisé si la versión publicada en AIMS difiere de arXiv v1". La búsqueda de citas es del 02/12/2026 (README.md:13). La caja de la p. 1 no lista la revisión de novedad entre los pendientes. | crédito-novedad | baja |

---

## B. `nota/grigutis_petkelis.tex` (Conjetura 1 de Grigutis–Petkelis)

**Archivos comparados**
- Nota: `nota/grigutis_petkelis.tex` (commit `06566db`), `nota/refs_gp.bib`.
- Prueba: `R3_PRUEBA.md` (commit `e4c2ae9`), `README.md`.
- Revisiones: `revision_R3.md` (primera ronda) y `revision_R3_2.md` (segunda ronda, que valida §6).

**Lo que está bien (chequeado):**
- Las hipótesis (independencia, N-periodicidad, p^{(j)}_{m_j} > 0, D < 0, E S_N < 0) y el enunciado sobre ℂ^κ. Esta era la corrección 2 de revision_R3.md:116.
- El alcance completo, incluido algún m_j > 0 con el sistema reducido. revision_R3_2.md:9 lo valida.
- La identidad R_{ℓ−1} = G_{X_{ℓ−1}}R_ℓ − T_{ℓ−1}(G_{S_N} − 1), escrita como identidad algebraica y sin las g_j. Era el pedido 1 de revision_R3_2.md:82.
- U(ω) = P′(ω)/B′(ω) ≠ 0, la inducción bien fundada del Paso 0 y la errata (2.5) con su convención.
- El conteo de raíces por Rouché/Hurwitz.
- Los números de la Observación 3, que coinciden con `exp05_log.txt` (1,693·10⁻⁴) y `exp07_log.txt` (60 casos).
- "Not formalised in Lean", que es correcto.
- La cita "remains elusive" y la mención del caso Vandermonde de [GN2024], que confirmé en el HTML de arXiv:2607.11275v1.
- La autoría y la declaración de IA, que cumplen la regla 9.

| # | Línea(s) .tex | Qué dice la nota | Qué dicen la prueba o la revisión | Tipo | Severidad |
|---|---|---|---|---|---|
| B1 | 106–108 | "Theorem [first entrance for killed chains; companion note, Theorem G]. Let $K(u,k)\ge0$, $u\ge0$, $0\le k\le u+\kappa$…" | El Teorema G de la nota compañera (determinantes_ruina.tex:160–162; PRUEBA.md:232) pide $1\le k\le u+\kappa$: el estado 0 no está en el núcleo. Además, su enunciado no incluye la conclusión sobre las coordenadas, que aparece sólo en la prueba. R3_PRUEBA.md:66 dice que hace falta la versión "cuando el estado 0 aparece a la derecha … con la misma prueba", y revision_R3.md:80 verifica esa extensión. La nota la atribuye a la compañera sin decir que es una extensión. | distinto | baja |
| B2 | 22 (título), 33 (abstract) | "a proof of a conjecture of Grigutis and Petkelis … We prove this conjecture." | No hay ningún chequeo documentado de trabajos posteriores al 13/07/2026 que pudieran haber probado la conjetura. El de INTENTOS (intento 1) y README.md:13 es sólo para Grigutis–Jankauskas. La caja de la p. 1 no lo anota como pendiente, a diferencia de las demás notas. | crédito-novedad | baja |

---

## Correcciones requeridas

1. **(A1)** Sacar la identificación probabilística del enunciado del Teorema G y del abstract, o presentarla como "interpretación" ("can be read as"). Otra opción es probarla: unicidad de la solución acotada del problema de primera entrada. Agregar "before ruin" en el abstract.
2. **(A2)** Incluir en la nota el argumento de PRUEBA §9.2–9.3, como pidió revision.md:69. Si no se incluye, el abstract tiene que decir que los corolarios bi-estacionales se esbozan y que la prueba completa está en los archivos del proyecto.
3. **(A3)** En el abstract, decir que sólo el teorema principal (κ = 2) está en Lean.
4. **(A4)** En §5, citar también `D_succ` e `inv_all` como los enunciados en Lean de la fórmula de paso y de la no anulación. Decir que la cota de σ_j y la fórmula producto se obtienen de ellos y no están enunciadas aparte.
5. **(A5)** Precisar "for symbolic $h_0,\dots,h_3$".
6. **(A6, B2)** Agregar a la caja de la p. 1 la revisión de novedad pendiente: la versión publicada de AIMS para la nota A, y trabajos posteriores al 13/07/2026 para la nota B.
7. **(B1)** Escribir "Theorem G of the companion note, extended with the same proof to kernels that may jump to state 0".
