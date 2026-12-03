# Auditoría de la nota contra la prueba — proyecto 02 (nota `c3_soporte3.tex`)

**Fecha:** 2026-12-03. **Autor del trabajo auditado:** Amadeo Rodríguez Ribas (FCE-UBA, ORCID 0009-0006-9363-9605). Auditoría hecha con IA como herramienta, a pedido de Amadeo.

**Archivos comparados**
- Nota: `nota/c3_soporte3.tex` (commit `e95694c`) y `nota/c3_refs.bib`.
- Pruebas: `teorema_L3.md` y `teorema_niveles.md` (commit `5c9f149`), `teorema_c3.md`, `lema_sigma_cm.md`, `reduccion_niveles.md` y `teorema_L2.md`.
- Revisiones: `revision_teorema_A.md`, `revision_K3.md`, `revision_c3.md`, `revision_niveles.md`, `revision_niveles_4_5.md` (`ee1d768`) y `revision_niveles_6_7.md`.
- Datos: `experimentos/exp83_registros_sha256.txt` y los registros `.gz`. Además comprobé que existen todos los archivos que cita la nota: 17 rutas, entre ellas `exp84_c3a5.txt`, `exp72_*`, `exp65_registro.txt` y `verifica_lema_P*.py`. Los cinco `exp77_c<c>_registro_exp83.txt.gz` están versionados.

**Conflicto de interés:** escribí tres de las revisiones que la nota resume (`revision_c3.md`, `revision_niveles.md` y `revision_niveles_4_5.md`).

## Lo que está bien (chequeado)

**Enunciado del Teorema L3 (l. 155–162).** Coincide con `teorema_L3.md:16–22`:
- hipótesis: $n$ arbitrario y pmf no crecientes en $\{0,..,3\}$, escritas con las cuatro desigualdades;
- caso (1), $T\le1$: acoplamiento excluyente;
- caso (2), $T>1$ y $\mu<3$: soporte en $\{1,2,3\}$;
- caso (3), $\mu\ge3$: ley en $\{\lfloor\mu\rfloor,\lfloor\mu\rfloor+1\}$, con "$\mu\ge3\Rightarrow T>1$" justificado en la Observación (a), l. 152.

El rótulo dice "computer-assisted; all components checked by independent AI agents". No afirma más de lo verificado.

**Teorema K3 y Lema Σ-CM.**
- Lema 3 ($S\ge1$ si hay Σ-CM y $T>1$, sin usar monotonía) y las 9 clases, 8 con $S(x)=2$ y "a lo sumo 4 coordenadas vivas, $n\le5$": coinciden con `lema_sigma_cm.md:32–40` y `:60–69`.
- 8 clases raíz, 50 nodos y 29 hojas: coincide con `lema_sigma_cm.md:180`.
- La corrección de $\bar\pi$ (10 de 29 hojas): coincide con `lema_sigma_cm.md:164`.
- El control de 400 instancias con $\le5\cdot10^{-11}$: coincide con `revision_K3.md:25`.

**Nivel $c=3$.**
- (G) y (B), el cierre, las 19 + 7 clases y la fuerza bruta con $n=7$: coinciden con `revision_c3.md`.
- 16 clases (G) con 56 hojas y 7 (B) con 29 hojas: coinciden con `teorema_c3.md`.
- R5: 9 hojas, raíz, y 2636 hojas con 3602 internos: coincide con `teorema_c3.md:43–49`. Total 2646.
- Profundidad $\ge19$, cuantificadores de R5, $\bar\pi$ necesario para R5, uso de la media sólo en hojas R5, y el control de 200 instancias con $8\cdot10^{-8}$: coincide con `revision_c3.md:113`.

**Teorema R.**
- El pegado, $EX_i\le3/2$, la partición ($\mu_J<9/2$, $\mu_{J^c}>3$) y la inducción: coinciden con `reduccion_niveles.md`.
- $\mathcal N_7$ necesario, con los ejemplos (1.4⁴, 0.7) y 1.45⁵.
- 99 de 547 sin dos puntos: coincide con `reduccion_niveles.md:37`.
- "$\mathcal N_c$ para todo $n$".
- La Observación (e) de niveles, que $\mathcal N_7$ sólo hace falta en $[7,7.5)$, es correcta: $\lfloor\mu\rfloor\le7$ con $\mu<15/2$.

**Tabla de niveles (l. 176–192).** Coincide con `teorema_niveles.md` y con las dos revisiones de niveles.

| $c$ | clases | hojas | internos |
|---|---|---|---|
| 3 | 26 | 601 | 568 |
| 4 | 47 | 34 908 | 36 344 |
| 5 | 75 | 17 701 | 18 466 |
| 6 | 116 | 590 | 508 |
| 7 | 172 | 714 | 575 |

Las sumas de la fila 4–7 son correctas: 410 clases, 53 913 hojas y 55 893 internos. La columna "independent check" resume bien las dos revisiones, incluido que $c=3$ es sólo control.

**Salvedades de niveles (l. 194–196).**
- (a) El catálogo no depende de $f$: es el argumento de `revision_niveles_4_5.md`.
- (b) R1–R5 y R3 usan sólo la convexidad de $f_c$; sin R3 propagada fallan la mayoría de las hojas. Eso dicen los controles negativos: 152/222 y 145/216 en 4_5.
- (c) exp84 no se completó en $c=6,7$, así que la verificación completa es la del revisor (`revision_niveles_6_7.md:21`).
- (d) Los `.gz` son la referencia. `exp83_registros_sha256.txt:2` ya aclara que la línea "(texto)" es el hash del contenido descomprimido.
- (f) La cache del control de exp80.

**Certificados (l. 218).**
- Monotonía genérica sólo con $v=1,2$ y multiplicadores de media agregados.
- "$\sum\mathrm{col}\le-1$ sobre los presentes": lo comprobé en una muestra de 483 hojas de $c=4,5$ y en todas vale $\le-1$.
- La ventana de ancho $\le6$ y la uniformidad en $n$ coinciden con las revisiones.

**Otros datos.**
- Lean: `cx_de_stoploss` existe en `RiesgoVerificado/OrdenConvexoMinimo.lean:295` y el archivo tiene 0 `sorry`. La caja dice correctamente que eso es lo único formalizado.
- Introducción: 550 familias ($n=3$, $L\le5$: 400; $n=4$, $L\le3$: 150) y ~7 %, según `BITACORA.md:156–158`.
- Teorema A: 755 LP como control, ~4,8 millones de desigualdades (`teorema_L2.md:4`), 57/300 sin $r\ge p$ (`revision_teorema_A.md:75`), 23,9 millones y 1498 LP exactos (`revision_teorema_A.md:45`, `:67`).

**Declaración de IA y caja (l. 46, 199, 262).** Cumplen lo pedido:
- dicen que las revisiones internas las hicieron agentes de IA independientes y que no son arbitraje humano;
- dicen que el autor revisará todo antes de cualquier envío, sin afirmar que ya lo revisó;
- la caja "DRAFT pending the author's reading" es coherente con eso;
- la IA no figura como autora; afiliación y ORCID están.

**Limitaciones (l. 198–199).** Están: prueba asistida por computadora, nada en Lean salvo lo dicho, y chequeos por IA que no son arbitraje.

## Problemas

| # | Línea(s) .tex | Qué dice la nota | Qué dicen la prueba o la revisión | Tipo | Severidad |
|---|---|---|---|---|---|
| 1 | 39 (abstract) | "the minimal sum exists when the mean $\mu$ is below $3$ (Theorem~K3)" | K3 pide $T>1$ (`lema_sigma_cm.md:195`; Teorema K3 de la nota, l. 115). Con $T\le1$ la existencia sale del acoplamiento excluyente, no de K3. La afirmación global es cierta, pero se la atribuye a K3 sin su hipótesis. | falta salvedad | baja |
| 2 | 110 (Lema 3(4)) | "For a minimiser with $k=2$, a support point with $S=1$ forces $S\le3$" | El Lema 6 (`lema_sigma_cm.md:69–70`) pide marginales **no crecientes** en $\{0,..,3\}$ y un minimizante **lexicográfico** ($Ef_2$ y después $ES^2$). La nota sólo nombra la monotonía dentro del paréntesis ("using $f_m(0)\ge f_m(1)$…") y dice "minimiser", sin "lexicographic". | falta salvedad | baja |
| 3 | 242 (tabla de revisiones, fila `revision_niveles.md`) | "Verified part of $c=4$ (Table~\ref{tab:status})" | Lo que verificó `revision_niveles.md` (X76: G21–G27, G30 completos y muestra de G29) son corridas de **exp76**. La propia nota dice que son superadas y no se usan en la prueba (l. 227). La Tabla `tab:status` no menciona esa verificación. La referencia a la tabla confunde. | distinto | baja |
| 4 | 259 (Methods) | "re-verified by a reviewer with independently written code" | La revisión fue de un agente de IA, como dicen bien la caja, l. 199 y l. 262. En Methods "a reviewer" a secas se puede leer como persona. Además, `revision_niveles_4_5.py` reutiliza código propio de revisiones anteriores, no de cero; es independiente del autor, no "written from scratch" (eso sólo vale para 6_7). | autoría | baja |

No encontré afirmaciones más fuertes que lo verificado, números que no coincidan ni salvedades de las revisiones que falten.

**Fuera de la nota (inconsistencia del proyecto).** `README.md:29` sigue diciendo "Los niveles 4–7 todavía no tienen revisión independiente; hasta entonces no se informa como demostrada". Eso contradice `teorema_L3.md:3`, `teorema_niveles.md:3` y la nota. Hay que actualizarlo antes de difundir la nota.

## Correcciones requeridas
1. Abstract, l. 39: "when $T>1$ and the mean $\mu$ is below 3 (Theorem K3; the case $T\le1$ is the exclusive coupling)".
2. Lema 3(4), l. 110: "For a lexicographic minimiser (of $\E f_2$, then $\E S^2$) with nonincreasing marginals on $\{0,\dots,3\}$, …".
3. Tabla de revisiones, l. 242: reemplazar "(Table tab:status)" por "of the earlier exp76 runs, superseded by the final run".
4. Methods, l. 259: "by an independent AI agent (Section~\ref{sec:reviews}) with its own exact code".
5. Fuera de la nota: actualizar `README.md:29`.
