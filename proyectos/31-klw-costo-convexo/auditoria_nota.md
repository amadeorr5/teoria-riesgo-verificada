# Auditoría de la nota — Proyecto 31 (`nota/main.tex` en 23f54ce)

**Qué se auditó:** `nota/main.tex` en el commit 23f54ce, el último que toca el archivo. Se cotejó contra `caracterizacion/CARACTERIZACION.md`, `caracterizacion/SINGULAR.md`, `caracterizacion/ANCHOS_IGUALES.md`, `README.md` y las tres revisiones (`revision.md`, `revision_2.md`, `revision_3.md`).

**Quién:** auditoría asistida por IA, hecha por un agente de IA independiente que no participó en la prueba. **Conflicto de interés:** el mismo agente escribió las tres revisiones que la nota resume (`revision.md`, `revision_2.md`, `revision_3.md`). Por eso esta auditoría no es una verificación independiente de esas revisiones. Sí controla que la nota diga lo que las revisiones y los `.md` dicen. El trabajo es de Amadeo Rodríguez Ribas (FCE-UBA, ORCID 0009-0006-9363-9605). La IA no es autora. (2026-12-03)

## Veredicto

**La nota está bien.** El teorema de caracterización enuncia la clase exacta, el rango de n y k, y qué cuantifica "válida". No sugiere que la caracterización valga para cualquier clase ni para M general. El ejemplo n = 3 es coherente con el corolario. Los rótulos coinciden con las revisiones, y la declaración de IA es correcta. Quedan correcciones menores de redacción (N1 a N4) y de estados viejos en los `.md` (N5 y N6). Ninguna toca la matemática.

| Punto | Veredicto |
|---|---|
| Clase de marginales, n, k y "válida" en `cor:char` / `thm:sing` | Bien. Ver §1. |
| No sugiere otras clases ni M general | Bien. El resumen podría nombrar M_k en la frase de la caracterización (N1). |
| Ejemplo n = 3 (f no cuadrática con JM óptima para una F fija) | Coherente. Ver §3. |
| Alcance de Lean (sólo n = 3) | Correcto, pero implícito (N2). |
| Rótulos y recuadro | Coinciden con las revisiones. Un detalle (N3). |
| Declaración de IA y autoría | Correcta. |
| Preguntas abiertas | Bien, y coinciden con el README. |
| Correcciones de la ronda 3 | Aplicadas en la nota y en el README. Quedan estados viejos en los `.md` (N5, N6). |

## 1. El teorema de caracterización

- **Clase.** La §4 define 𝓕_U = {(1/n) Σ_l Unif[x_l − h, x_l + h]}, con centros repetibles y h > 0 común. Son pesos iguales y anchos iguales, como en `ANCHOS_IGUALES.md` y en la línea 9 de `SINGULAR.md`.
- **Rango.** "Fix n ≥ 3 and 2 ≤ k ≤ n−1", repetido en `thm:sing` y en `cor:char`. Los casos k ∈ {1, n} se tratan aparte y bien: con k = 1 el objetivo no depende del acoplamiento, y con k = n vale Jensen.
- **Qué cuantifica "válida".** La definición dice: "for every n-CM F ∈ 𝓕_U, some JM minimises (P) with M = M_k". Agrega que la validez es una propiedad de f sola, no del par (f, F). `cor:char` lo repite dentro del enunciado. Coincide con el Corolario de `ANCHOS_IGUALES.md`.
- **F de `thm:sing`.** Es ((k−1)/n)Unif[p ± h] + ((n−k+1)/n)Unif[p′ ± h], que está en 𝓕_U: k−1 centros en p, n−k+1 en p′ y el mismo h. Coincide con el Teorema E′.
- **Prueba de `thm:sing`.** Es un esbozo, y el esbozo sigue los Pasos 0 a 5 de `ANCHOS_IGUALES.md`. Lo controlé de nuevo:
  - los centros de los grupos con otra composición son a − jδ, con j = 1, …, k−1;
  - el argumento de c* > 0 es correcto y usa k ≤ n−1;
  - la cota Φ_a(t) + Φ_a(−t) ≥ (t/2)ν(B(a, t/2)) es correcta;
  - por convexidad, Φ_a es monótona a cada lado de 0, y eso es lo que permite pasar de P(W_j ≥ δ₀) ≥ η a la cota.
- **Prueba de `cor:char`.** ⟹ sale de `thm:sing` (ν_s = 0) más `thm:char`(a) (g constante). ⟸ es el Teorema 4 de KLW, porque toda F ∈ 𝓕_U tiene varianza finita. Bien.

## 2. ¿Sugiere más de lo probado?

No.
- **El resumen** acota la caracterización a 𝓕_U y a 2 ≤ k ≤ n−1. La extensión a "every class of finite-variance n-CM marginals that contains 𝓕_U" es correcta: la necesidad se hereda por inclusión y la suficiencia es KLW. La Remark `rem:sing`(e) lo justifica.
- **El título de la §4**, "Which convex costs work for every marginal?", es exacto por esa misma extensión, porque la clase de todas las F n-CM de varianza finita contiene a 𝓕_U.
- **M.** En las secciones de caracterización aparece sólo M_k. La lista de abiertos dice explícitamente que M_all y los otros M simétricos no están caracterizados.

**N1 (menor).** En el resumen, la frase "For every n ≥ 3 and 2 ≤ k ≤ n−1, some joint mix is optimal for every n-CM F ∈ 𝓕_U if and only if f is quadratic" no nombra M_k. Se entiende por la frase anterior ("With M the laws on the subsets of a fixed size k"), pero conviene decir "with M = M_k" en la misma frase. Así nadie lo lee como válido para M_all.

## 3. El ejemplo n = 3 frente al teorema

- `prop:n3` dice que, para F = U{0,1,2}, k = 2, alguna JM es óptima ⟺ Δ²f(2) ≤ Δ²f(1) + Δ²f(3). La `revision.md` (§4) lo probó: suficiencia por rayos y necesidad por w*.
- **Ejemplo r^x.** Δ²f(j) = r^{j−1}(r−1)², así que la condición es r ≤ 1 + r², que vale siempre. La nota escribe r² ≤ r + r³, que es lo mismo multiplicado por r. Bien.
- **Ejemplo (x−1)₊**, en `rem:sing`(d). Δ²f = (1, 0, 0), así que la condición es 0 ≤ 1 + 0. Cumple y no es cuadrática. Bien.
- **Coherencia.** No hay contradicción. El corolario cuantifica sobre toda la clase: para f no cuadrática existe *alguna* F ∈ 𝓕_U en la que falla. `prop:n3` es sobre una F fija, y además U{0,1,2} ni siquiera está en 𝓕_U, porque es discreta. La nota lo dice dos veces: "It is a property of f alone, not of a pair (f, F)" y `rem:sing`(d). El resumen también lo dice en su última frase.

## 4. Lean

- El alcance de Lean es correcto. Remark (c) de la §2 dice que se formalizó "the first row" (n = 3, U{0,1,2}, k = 2, f = (x−2)₊), sobre ℚ y sin `sorry`. Los tres enunciados que cita coinciden con `jm_valor`, `cota_inferior` y `acoplamiento_wstar`, tal como los verifiqué en `revision.md`. El README dice lo mismo.
- **N2 (menor).** La nota no dice en ningún lado que *nada más* está formalizado. Conviene agregar a Remark (c), o a la sección Methods, una frase como: "No other result (Proposition `prop:n3`, the other rows of Table 1, Section 4) is formalised." Ese es el riesgo de lectura más plausible: que la palabra "Lean" en el recuadro de un paper con caracterización general haga pensar que la §4 está verificada.

## 5. Rótulos, recuadro y declaración de IA

- **Recuadro.**
  - Ronda 1: secciones 2 y 3; reprodujo las 8 filas sin imponer simetría, probó `prop:n3` y encontró fiel el Lean. Coincide con `revision.md`.
  - Ronda 2: `thm:char`, con constantes de orden h² a 50 dígitos. Coincide con `revision_2.md`.
  - Ronda 3: `thm:sing`, `cor:char` y `rem:sing`; 13 LPs exactos y orden h a 50 dígitos. Coincide con `revision_3.md` (§Veredicto y parte C).
- **Rótulos.**
  - `lem:sym`, `thm:main` y `prop:n3` llevan su rótulo.
  - La §4 lleva un rótulo general, "proved on paper; reviewed", con la ronda de cada resultado.
  - `rem:sing`(b) lleva [numerical] y `rem:sing`(c) [computer-assisted, exact]. Bien.
- **N3 (menor).** El recuadro dice que la ronda 3 "confirmed the order-h gap for an atom at 50 digits against the spherical JM". Esa ilustración se hizo en la construcción de anchos distintos (Teorema E), no en la de `thm:sing`. `rem:sing`(b) sí lo aclara. Conviene agregar "(in the unequal-width construction)" también en el recuadro.
- **N4 (menor).** `thm:sing` tiene "Proof sketch" y la prueba completa vive en `ANCHOS_IGUALES.md`, pero el enunciado no lo remite. La única referencia está en `rem:sing`(a). Conviene poner "Full proof in `caracterizacion/ANCHOS_IGUALES.md`" al final del esbozo, como corresponde a un resultado rotulado "proved on paper".
- **Declaración de IA.** La herramienta está nombrada, con sus usos: ideas, literatura, cuentas, Lean y borrador. La nota dice que la revisión interna la hicieron instancias de IA y que "it is not peer review". El autor asume la responsabilidad, y la IA no figura como autora. El autor, la afiliación y el ORCID están en la portada. Cumple la regla 9 del CLAUDE.md.
- **Numeración de KLW.** Teorema 4 y Proposición 5 del arXiv v4, con la salvedad de que la versión de MOR no se chequeó. Coincide con el README.

## 6. Preguntas abiertas

La subsección "What remains open" lista tres cosas:
- clases que no contienen a 𝓕_U (red, unimodales, familia paramétrica fija);
- M distinto de M_k, incluido M_all;
- para f fija, describir las F con JM óptima, hecho sólo en el caso de `prop:n3`.

Coincide con la sección "Abierto" del README. No queda ninguna afirmación de "open" vieja: la Remark (b) de `thm:char` remite a `thm:sing`, y el entorno `conjecture` está definido pero ya no se usa.

## 7. Correcciones de la ronda 3 y estados viejos

En la nota están aplicadas las dos correcciones de la ronda 3:
- la Remark (b) ya no dice "left open";
- la conjetura pasó a `cor:char`.

En el README la línea del Teorema D está corregida, y `SINGULAR.md` tiene la nota de actualización que remite a `ANCHOS_IGUALES.md`. Quedan estos restos:

- **N5 (README, menor).** En el ítem del Teorema E todavía dice "En 𝓕_U (anchos iguales) sigue abierto con 3 ≤ k ≤ n−2". Contradice la línea anterior y el ítem del Teorema E′. Hay que tacharlo o agregar "(cerrado por E′)".
- **N6 (encabezados de los `.md`, menor).** Los encabezados de estado siguen diciendo "sin revisión", aunque las revisiones ya están hechas:
  - `CARACTERIZACION.md` líneas 1 y 12, revisado en `revision_2.md`;
  - `SINGULAR.md` línea 3, revisado en `revision_3.md`;
  - `ANCHOS_IGUALES.md` línea 3, revisado en `revision_3.md`, y su línea 6 dice "Teorema E, en revisión".
  
  El README y la nota dicen bien el estado; sólo los encabezados quedaron viejos.

Ninguna de N1 a N6 cambia un enunciado ni una prueba.
