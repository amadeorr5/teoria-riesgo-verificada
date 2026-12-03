# Auditoría de la nota contra la prueba — proyecto 30 (`nota/main.tex`)

**Fecha:** 2026-12-03. **Autor del trabajo auditado:** Amadeo Rodríguez Ribas (FCE-UBA, ORCID 0009-0006-9363-9605). Auditoría hecha con IA como herramienta (agente independiente), a pedido de Amadeo. No se modificó ningún archivo existente.

**Archivos comparados**
- Nota: `nota/main.tex` (commit `35d641e`), `nota/refs.bib` y `nota/main.blg` (0 advertencias).
- Pruebas: `PRUEBA.md`, `PRUEBA_2.md`, `PRUEBA_3.md` y `PRUEBA_4.md`.
- Revisión: `revision.md` (commit `7e3c805`).
- Antecedentes: `proyectos/relevamientos/prior_art_zenodo.md`, sección "Proyecto 30".
- Salidas de los scripts: `experimentos/exp01_salida.txt`, `exp02_salida_global.txt`, `exp03_salida.txt`, `exp06_salida.txt`, `exp08_salida.txt`, `exp08_salida_b15.txt` y `exp11_salida.txt`.
- Además corrí una copia de `exp01_certificado.py` en el scratchpad para medir los anchos de los intervalos.

**Conflicto de interés:** no escribí `revision.md` ni ninguna de las pruebas.

## Resumen

| # | Punto pedido | Veredicto |
|---|---|---|
| 1 | Prioridad: nada de Paiva presentado como propio, ni al revés; título y abstract | **Bien** |
| 2 | α\* rotulado como numérico en todas partes; conjetura y rango (1/2, α\*) presentados como tales | **Bien** |
| 3 | El Teorema 5 (α ≤ 1/2) declara que depende de Simon 2011 | **Bien** |
| 4 | Tabla del certificado contra las salidas reales | **Bien**, con dos imprecisiones menores (A2, A3) y redondeo no hacia afuera en la tabla del índice 1 (A4) |
| 5 | Declaración de IA y recuadro DRAFT | **Bien**, con una frase del recuadro que afirma de más (A1) |
| 6 | PRUEBA.md l. 115 ("f̃ ≤ 0,45") | **La nota no la arrastra.** El caso 2 usa el Lema 5 (f̃ ≤ 1/e). La línea sigue sin corregir en PRUEBA.md (A5) |

No hay errores matemáticos ni de atribución. Hay cinco correcciones menores.

## Lo que está bien (chequeado)

**Título y abstract.**
- El título reclama "a counterexample at index 24/25 and a proof for every index up to 1/2". El abstract dice "inside this family the answer is negative", es decir, sólo dentro de la familia positiva α < 1.
- **No** dice que refute "las dos conjeturas" ni que resuelva la familia α = 1. Atribuye a Paiva el índice uno ("had already been answered by Paiva") y presenta lo propio sólo como "an alternative proof of the first fact through the left tail".

**Prioridad.**
- El recuadro (ítem *Priority*), "What was known" (§1) y la §6 ("The results of this section are due to Paiva") atribuyen a Paiva:
  - la Lévy;
  - S(1,β) no super Cauchy;
  - S(α,β₁) ≰ S(α,β₂);
  - la respuesta negativa a la Pregunta 2.
- El Teorema 6 se titula "[Paiva]" y está **sin** rótulo de revisado. La nota dice explícitamente que la revisión no verificó su expansión de segundo orden. Coincide con `revision.md` §10.
- La Observación 5(c) atribuye a Paiva el caso α = 1/2 contenido en el Teorema 5.
- Como nuevos se reclaman sólo el Teorema 3 (contraejemplo), el Teorema 5 y el umbral. Coincide con la nota de prioridad de PRUEBA.md, con `revision.md` §10 y con la tabla de `prior_art_zenodo.md`.
- Wang–Guo aparece como quien respondió la pregunta discreta, lo que coincide con `prior_art_zenodo.md`.

**α\* y lo abierto.** α\* aparece siempre como numérico:
- abstract ("Numerically");
- §1 (iii) ("Numerically");
- §5 ("All statements in this section are [numerical]");
- la Conjetura, con rótulo [conjecture];
- §7, ítems 1–2.

El rango (1/2, α\*) figura como abierto en el abstract, en §1 (iii), en §5 y en §7.

Valores:
- [0,9553441; 0,9553442] está contenido en el intervalo de `exp03_salida.txt`, [0,955344116; 0,955344131].
- Minimizador s ≈ 1,425: coincide con 1,42501.
- La tabla de mín Q (0,93; 0,70; 0,50; 0,30; 0,098; 0,0167) coincide con `exp02_salida_global.txt` (0,9256; 0,7003; 0,5000; 0,3; 0,09808; 0,01668).
- La frase "for α ≤ 0,7 the minimum sits at the edge" coincide con la salida: con α = 0,9 el mínimo está en s = 3,55.
- El barrido de cuerdas (−1,8·10⁻⁵ y +3,0·10⁻⁶) coincide con `revision.md` §3.

**Dependencia de Simon.**
- El rótulo del Teorema 5 es "[proved on paper, given Simon (2011); reviewed]".
- La línea siguiente dice "The only external input is the following theorem", y la Proposición 6 enuncia el resultado de Simon.
- La Observación 5(b) lista los tres usos (ℓ no creciente, ℓ ≤ f̃/F̃, h no decreciente).
- El abstract también lo dice. Coincide con `revision.md` §9.

**Contenido del Teorema 5 contra PRUEBA_2 y PRUEBA_4.**
- El Lema 7 (h ≤ α) está escrito en los tres pasos que pidió `revision.md` §11.2.
- El Lema 8 (f̃ ≤ k/e) usa la A(u) de Kanter. La reescritura de la nota es algebraicamente igual a la de PRUEBA_2 (sin^{α/(1−α)}(αu)·sin((1−α)u)/sin^{1/(1−α)}u).
- El Lema 9 (varianza; cota 1/(12M²)), los cuatro casos, ψ ≤ 2 para x ≥ 0,21835 y (M′) coinciden con PRUEBA_4.
- La Observación 5(d) usa S̃(y_m) ≈ 0,68, que coincide con 0,6827 de `exp11_salida.txt`.

**Tabla del certificado (Tabla 1) contra `exp01_salida.txt`.**
- Puntos: (5/4, 7/5, 31/20) y (6/5, 3/2, 2).
- G: 0,879818…, 0,913821…, 0,933075… y 0,888029…, 0,944340…, 0,970012….
- K: 2,5215…, 3,6029…, 4,6860… y 2,7246…, 5,6604…, 10,5832….
- Cuerda − K: 8,16181953…·10⁻⁴ y 1,11192636…·10⁻².
- Control α = 1/2: G = 0,617075…, 0,683091…, 0,723673… y −3,2209·10⁻².

Todo coincide, truncando sin redondear hacia arriba. Las demás cifras:
- **N = 400 y 40 dígitos** coinciden con el script (`N = 400`, `iv.dps = 40`).
- **"x < 0,84"**: el peor punto es s = 6/5 con α = 0,97, donde x = 0,838.
- **"Remainder < 10⁻³²"**: x^{401}/(π·401·(1−x)) ≈ 8·10⁻³⁴.
- **"Widths below 10⁻³⁰"**: lo medí. El ancho de la cuerda es 7,5·10⁻³⁸ (α = 24/25) y 2,6·10⁻³² (α = 97/100), y los anchos de G están entre 2·10⁻⁴⁰ y 1,6·10⁻³³.
- **Observación 4** (recomputación): 146–553 términos, acuerdo entre 10⁻⁴⁷ y 3·10⁻²⁰, erfc con error 10⁻⁵¹ y Mellin a 15 dígitos. Todo coincide con `revision.md` §2.

**Observaciones 13–14 (índice uno).**
- La prueba alternativa por la cola izquierda resume bien PRUEBA_3: (H1)–(H3), Δ ≥ c log y/y² − C/y², cot u ≥ 1/u − u y D(−y) → −∞. Rotulada [proved on paper; reviewed], que coincide con `revision.md` §8.
- La tabla de certificados coincide con `exp06_salida.txt` y `exp08_salida*.txt` en puntos y grillas (n = 20 000, 50 000 y 200 000), salvo el redondeo (A4).
- "Agreement ≤ 1,2·10⁻¹¹" coincide con `revision.md` §7.

**Declaración de IA y DRAFT.**
- La primera línea es un comentario DRAFT, y el título y el recuadro también dicen DRAFT.
- La sección "AI use declaration" dice que la IA no es autora, que ningún humano revisó el trabajo y que el autor todavía no leyó el borrador. El recuadro dice que la revisión interna la hicieron agentes de IA, no referís.
- El autor, la afiliación y el ORCID están bien.

**Bibliografía.** Las 11 entradas tienen DOI, salvo Feller, como declara el `.bib`. Paiva aparece como "Not peer reviewed", lo que coincide con lo que dice el texto.

## Correcciones

**A1 (menor, recuadro).** "Every numbered result passed one round of internal independent review … That review re-derived each proof" afirma de más.
- El Teorema 6 es de Paiva y la revisión **no** re-derivó su expansión de segundo orden; la §6 lo dice.
- La Proposición 6 (Simon) es una cita.
- La Conjetura no se "revisa".
- Sugerencia: "Every numbered result of ours (all except Theorem 6 and Proposition 6, which are cited) passed one round…".

**A2 (menor, Observación 5(a)).** Dice que el margen 0,22507 > 0,21835 "was certified in interval arithmetic at 40 digits". `exp11_caso4.py` usa `iv.dps = 30`. Los 40 dígitos son los de la revisión (`revision.md` §9). Hay que decir "30 digits (exp11); the review re-certified it at 40".

**A3 (menor, prueba del Teorema 3).** Dice "(The code adds the larger interval ±x^{N+1}/((N+1)(1−x)).)". En `exp01_certificado.py` ese intervalo se suma **antes** de dividir por π (`tot = tot + iv.mpf([-cola.b, cola.b]); return tot / iv.pi`), así que el intervalo efectivo es exactamente ±x^{N+1}/(π(N+1)(1−x)), no uno mayor. El certificado es correcto igual. Hay que corregir la frase, por ejemplo: "the code adds this interval to the sum before the factor 1/π".

**A4 (cosmético, tabla de la Observación 14).** Los extremos se redondearon al más cercano y no hacia afuera, así que algunos números impresos quedan fuera del encierro real:

| β | Salida | Impreso | Hacia afuera |
|---|---|---|---|
| 1 | [0,070628; 0,076915] | [0,0706; 0,0769] | [0,0706; 0,0770] |
| 1/2 | [0,126771; 0,131116] | [0,1268; 0,1311] | [0,1267; 0,1312] |
| 1/5 | [0,022517; 0,023121] | [0,02252; 0,02312] | [0,02251; 0,02313] |

La positividad no cambia.

**A5 (fuera de la nota, PRUEBA.md l. 115).** El caso 2 de la Proposición 3 todavía dice "vale porque w ≤ 2 y f̃ ≤ 0,45". La cota 0,45 venía de la cita de Bobkov–Chistyakov, que la l. 110 ya tachó.
- La nota **no** arrastra esa afirmación: su caso 2 usa f̃ ≤ k/e ≤ 1/e (Lema 8) y da 2/e < 1. En `main.tex` no aparecen ni "0,45" ni Bobkov.
- Hay que agregar en PRUEBA.md l. 115 la misma remisión que en la l. 110: "f̃ ≤ 1/e (Lema 5 de PRUEBA_2), así que f̃·w ≤ 2/e < 1".

**Opcional.** El abstract dice "the only external input is Simon's theorem". La prueba también usa la representación de Kanter, el Tauberiano de Feller y Bagnoli–Bergstrom, que son resultados clásicos y están citados. Se podría decir "the only non-classical input".
