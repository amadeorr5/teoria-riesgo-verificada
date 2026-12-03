# Auditoría de la nota contra la prueba — proyecto 06 (apuestas reactivas, umbral de N(z) ≤ 1)

**Fecha:** 2026-12-03. **Autor del trabajo auditado:** Amadeo Rodríguez Ribas (FCE-UBA, ORCID 0009-0006-9363-9605). Auditoría hecha con IA como herramienta, a pedido de Amadeo.

**Archivos comparados**
- Nota: `nota/main.tex` (commit `4ddf4f7`).
- Prueba: `PRUEBA.md` (commit `e4c2ae9`), `README.md`.
- Revisión: `revision.md` (commit `a50447a`). Según `git ls-files` y `git status`, **está versionado; no es un archivo sin seguimiento**.
- Consulté `INTENTOS.md`, `certificado/genera_log.txt` y `experimentos/exp08_*.txt` para los números.

**Lo que está bien (chequeado):**
- El Teorema 1: intervalo (0, p*], 0,0436 ≤ p* < 0,4993 y N(2^{10301}) ≥ 1,001590407964, que coincide con el racional exacto de `genera_log.txt` y revision.md:50.
- La cota 8t/(1 − 16t) y t* ≥ 1/24 ⇔ p ≥ (1 − √(5/6))/2. Rehice la cuenta.
- Los c_n de la Prop. `prop:double` (PRUEBA.md:28).
- La reducción a matriz de transferencia: |α| = 2 + E, escala 2^{−2−e₁}, factores 8 y 16, caminos con ≤ R − 1 estados.
- La aritmética entera (2⁻⁴⁸, 2⁶², limbs de 24 bits, y < 2⁵⁰).
- La corrida (F = 1280, 264.984 estados, 6,09·10⁷ entradas, 10.300 iteraciones; INTENTOS.md:73).
- La tabla de g, que coincide con INTENTOS.md:29–36 (0,5849 también con revision.md:56).
- El rótulo de las Conjeturas A y B y de las cifras 0,85 y 20 %, que coinciden con PRUEBA.md:51 y :127.
- La descripción de la Prop. 5.5 del paper (r = 1300, corte 1024, Bernoulli, D = 1 + 1300·1024 ≈ 1,33·10⁶). El repo no la registra; la confirmé en el HTML de arXiv:2512.10754v2.
- "Nothing here is formalised in Lean", que es correcto.
- La autoría y la declaración de IA, que cumplen la regla 9.

| # | Línea(s) .tex | Qué dice la nota | Qué dicen la prueba o la revisión | Tipo | Severidad |
|---|---|---|---|---|---|
| 1 | 32 (abstract), 109 | "The certificate is checked by an independent verifier." / "An independent verifier, which does not import the generator, rebuilds the matrix…" | revision.md:15: "`verifica.py` es independiente de `genera.py`: **En el código sí; en el modelo no.** Reimplementa sin importar nada, pero codifica la misma definición de la matriz". revision.md:61: "no verifica que la matriz represente N. Ese hueco lo cubren mis C1–C2". La l. 109 menciona el chequeo del modelo por la revisión, pero ni el abstract ni l. 109 dicen que el verificador comparte la definición de la matriz. "Independent" sin calificar es más fuerte de lo que la revisión avala. | falta salvedad | media |
| 2 | 39 (caja) | "Theorem [main], Lemma [carry] and the reduction … were checked in one internal adversarial review round … Propositions [interval] and [double] were not part of that review." | El alcance de la revisión es "PRUEBA.md §§1, 3, 5–7" (revision.md:4). Por eso: (a) la cota inferior p* ≥ 0,0436 del Teorema 1 sale de la Prop. `prop:interval`(b) (PRUEBA §2), que no se revisó, y la caja dice que el Teorema 1 sí se revisó; (b) también quedan fuera de la revisión la representación N(z) = (T…w)(1), el criterio de supersolución, "Conjecture B implies sup N = g" y la reducción del caso j = 0 a v_{2m+2} ≤ v_{2m+1} (PRUEBA §4, §8 y §10, Lema 15), que §4 de la nota (l. 134 y 144) usa como hechos. PRUEBA.md:4 todavía dice "sin revisión independiente" para esas pruebas cortas. | rótulo | baja |

## Correcciones requeridas

1. En el abstract y en l. 109, calificar el verificador: "an independent re-implementation (it shares the definition of the transfer matrix, whose correctness was checked separately against exact values of $N(2^{r+1})$)".
2. En la caja de la p. 1, decir que la revisión cubrió la cota superior del Teorema 1, y no la cota inferior (Prop. `prop:interval`). Agregar que tampoco se revisaron las implicaciones de §4 (representación por operadores, criterio de supersolución, B ⇒ sup N = g, caso j = 0).
3. (Fuera de la nota) Actualizar PRUEBA.md:4, que todavía dice "sin revisión independiente" para todo el archivo aunque §7 ya está revisado.
