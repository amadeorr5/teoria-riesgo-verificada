# Auditoría de la nota contra la prueba — proyecto 23

**Fecha:** 2026-12-03. **Autor del trabajo auditado:** Amadeo Rodríguez Ribas (FCE-UBA, ORCID 0009-0006-9363-9605). Auditoría hecha con IA como herramienta, a pedido de Amadeo.

**Archivos comparados**
- Nota: `nota/main.tex` (commit `30fffe5`), `nota/refs.bib` (commit `03f896a`).
- Prueba: `PRUEBA.md` (commit `e36856f`), `LEMA_Q.md` (commit `e36856f`), `README.md` (commit `33cc75a`).
- Revisiones: `revision.md` (commit `0df03f1`, PRUEBA.md), `revision_2.md` (commit `72b8b17`, re-certificación de exp07 para L = 2..20) y `revision_lema_q.md` (commit `0b948a4`, Lema Q′ para L ≥ 19).
- Consulté `INTENTOS.md` (commit `31bbd2d`, intentos 2–5), `experimentos/exp10_salida.txt` y `bitacora/2026-11-30.md`.

**Lo que está bien (chequeado):**
- Las cinco correcciones de revision.md:99–105 están aplicadas:
  - Prop. 48, Lema 49 y Prop. 15 citados por número (main.tex:57, :109, :117).
  - P(W = n) > 0 justificado con c^{n−L}X, c ≠ X₁ (main.tex:153).
  - Orden invertido para p < 1/2, en el abstract ("reversed for $p<1/2$", main.tex:35), en el Teorema (main.tex:78) y en la prueba (main.tex:260).
  - ℓ(p) = ∞ si no hay ciclo (main.tex:61), y η_L uniforme por finitud (main.tex:258).
  - Segunda certificación (main.tex:46, :246), que es revision_2.md.
- Rangos de L y rótulos:
  - Certificación exacta para L ≤ 20 (main.tex:35, :102, :238, :246, :253), con 714 clases, 8629 perfiles y separación mínima 1,79·10⁻⁶ en L = 20 (PRUEBA.md:61–63; revision_2.md:31–35).
  - Re-certificación "for every L = 2,…,20" (main.tex:46), igual que revision_2.md:27 ("L = 2..20 completo").
  - Lema Q′ para L ≥ 19 (main.tex:35, :102, :191–194, :254), igual que LEMA_Q.md:36 y revision_lema_q.md:121 ("Lema Q′ para L ≥ 19: demostrado").
  - La estructura de la prueba (L ≤ 20 por certificación; L ≥ 19 por Q′ + Lema C) coincide con LEMA_Q.md:18–23. La nota no usa exp08 (L ≤ 18), que revision_lema_q.md:108 no revisó.
  - El teorema para todo L figura como probado, que es correcto después de LEMA_Q.md y revision_lema_q.md. La §6 está rotulada como numérica o heurística (main.tex:265), y ℓ(p) ≍ log₂(1/|p−1/2|) como no probado (main.tex:277).
- Las observaciones de revision_lema_q.md:100–104 están aplicadas: ρ ≤ 10/19 y 100/171 (main.tex:204, :206), "decreasing for L ≥ 4" (main.tex:232), el paso e·6,56·L⁵8^{−L} (main.tex:230) y "here we use L ≥ 19" (main.tex:207).
- Proposición 3.1: rehíce ∂_ε(1/π_b) = −2^{b+1}d_b, ∂H = δz^L/D² y la suma por partes con Σ_t u(t+b)(f(t)+f(t+1)) = P(V=b) + P(V=b−1). Coinciden con PRUEBA.md:42–47.
- Lema C: las constantes 3/4 y 13/16 (con igualdad en π = 3), (2r−2)⁺2^{1−π} ≤ (π−2)2^{2−π} y 6(π−2)2^{−π} = 4(π−2)2^{−π} + 2(π−2)2^{−π}. Coinciden con PRUEBA.md:73–80 y revision.md:72–86.
- Lema Q′: las constantes 0,415, 0,65, 1,0001, [μ − 1,0001L, 1,0002μ], 0,1352/μ, 0,0676·2^{−L}, L²2^{−L}, 6,56L2^{−L}, 264 y 2,4·10⁻³, y el cociente 1,0024/0,9976 coinciden con LEMA_Q.md:39–82 y con la tabla de revision_lema_q.md:59–69.
- Números de la §6: 1,22·10⁻², 4,49·10⁻³, 1,79·10⁻³, 7,43·10⁻⁴; 2^Lε (recalculado: 0,195, 0,144, 0,115, 0,095); Bradley–Terry 0,25, 0,167, 0,125, 0,1; 0,0074 ≈ 0,47·2^{−6}; barrido con paso 3·10⁻⁶ hasta 0,5076. Coinciden con INTENTOS.md:75–80.
- La declaración de IA ("will be reviewed by the author before submission") es coherente con la caja ("DRAFT pending the author's reading"). Menciona "to draft text". Autoría, afiliación y ORCID (main.tex:26–28) cumplen la regla 9.

| # | Línea(s) .tex | Qué dice la nota | Qué dicen la prueba o la revisión | Tipo | Severidad |
|---|---|---|---|---|---|
| 1 | 35 (abstract) | "and asked whether cycles exist for every $p\neq 1/2$ and how the minimal pattern length depends on $p$. We answer the second half near the fair coin." | Se prueba sólo que ℓ(p) → ∞ (main.tex:84). Cómo depende ℓ(p) de p (la tasa ℓ(p) ≍ log₂(1/\|p−1/2\|)) es heurístico y "We have proved neither bound" (main.tex:277), y η_L no es explícito (main.tex:93). PRUEBA.md:23: "Esto responde **en parte** la segunda mitad de la Pregunta 44". | más fuerte | media |
| 2 | 42 (caja), 46, 246 ("reproduced independently"), 282 ("by an independent reviewer", "recomputed by a reviewer"), 285 (AI use declaration) | "Every piece of the proof was checked by an independent reviewer, in three internal rounds." La declaración enumera ideas, literatura, chequeos y redacción, pero no la revisión. | bitacora/2026-11-30.md:25: las rondas de revisión "fueron con revisores simulados por IA". revision.md, revision_2.md y revision_lema_q.md no tienen autor humano (revision_lema_q.md:5 habla de "otra persona"). Un lector entiende verificación humana independiente. | autoría | media |
| 3 | 58–60 | Un entorno `quote` con "for every $p\neq1/2$, do cycles exist, and how does the minimal length of a cycle depend on $p$?" | revision.md:34 da el texto de la Pregunta 44: "For a non-fair binary source, must there always be finite patterns A,B,C forming a non-transitive random-tie cycle…". La nota pone una paráfrasis con formato de cita textual, y pierde que la pregunta es sobre ternas A, B, C. | distinto | baja |
| 4 | 61 | "Their census contains a cycle of lengths $(6,5,6)$ in a window at distance $0.0074$ from $1/2$" | revision.md:97: "La cita 'la familia #6 del paper da η₆ ≤ 0,0074' no la pude confirmar en el texto que leí". La respaldan la lectura del apéndice del TeX y `carrera.py` (PRUEBA.md:96; INTENTOS.md:80), no la revisión. | falta salvedad | baja |
| 5 | 57, 109 | "For a fair coin, Blom's theorem \cite{Blom1984} implies that the relation is a total preorder", "Proposition~48 … (Blom's theorem with a coefficientwise proof)" | Ningún archivo del proyecto (PRUEBA.md:28, revision.md:23–27, INTENTOS.md) menciona a Blom: la prueba y la revisión atribuyen el resultado a la Prop. 48 de Riis–Paterson. La atribución a Blom 1984, y que la Prop. 48 sea "Blom's theorem", no están cotejadas. | crédito-novedad | baja |
| 6 | 282 | "The decomposition in Lemma~\ref{lem:Q} was checked numerically against exact values for $L=8,\dots,14$" | Contra valores exactos sólo L = 8, 10, 12 (`exp10_salida.txt`; LEMA_Q.md:60). L = 8..14 es la comparación del revisor, por suma directa en punto flotante con truncamiento y FFT, no exacta (revision_lema_q.md:82–85). | número | baja |
| 7 | 279 | "These are islands of width about $10^{-3}$, separated by gaps of at least $5\cdot10^{-3}$" | INTENTOS.md:28 y README.md:27: "islas de ancho ≲ 2·10⁻³". | número | baja |
| 8 | 277 | "the smallest $\|\Win_{1/2}-1/2\|$ between different classes of length at most $L$ is about $0.45\cdot2^{-L}$ for $L\le12$" | INTENTOS.md:78 dice "∼ 0,45·2^{−L} numéricamente", sin rango de L. No encontré en los archivos de prueba ni en las salidas el respaldo de "$L\le12$". | número | baja |
| 9 | 273 | "a scan of $p\in(1/2,\,0.5076]$ with step $3\cdot10^{-6}$ finds … no window other than that $(6,5,6)$ window" | INTENTOS.md:80 agrega: "Podría haber ventanas de ancho < 3·10⁻⁶ que la grilla no ve". La nota omite esa salvedad. | falta salvedad | baja |

---

## Correcciones requeridas

1. **(1)** En el abstract, cambiar "We answer the second half near the fair coin" por "We answer the second half qualitatively near the fair coin: the minimal length tends to infinity" o "We partly answer the second half", como en PRUEBA.md:23.
2. **(2)** Decir en la caja y en la declaración de IA que las rondas de revisión interna se hicieron con IA ("internal AI-assisted review"), y no presentarlas como revisión independiente sin más.
3. **(3)** Citar textualmente la Pregunta 44 (con A, B, C) o sacar el entorno `quote` y dejar la paráfrasis como tal.
4. **(4)** Dar la fila del censo (row 6: 000111, 11111, 100001; ventana (0,50739…, 0,50740…)) y decir que la ventana se recalculó con código propio.
5. **(5)** Cotejar en Riis–Paterson que atribuyen la Prop. 48 a Blom 1984 y anotarlo en PRUEBA.md. Si no es así, citar sólo la Prop. 48 y el Lema 49.
6. **(6)** Escribir "against exact values for $L=8,10,12$, and by direct summation for $L=8,\dots,14$".
7. **(7)** Cambiar "width about $10^{-3}$" por "width at most about $2\cdot10^{-3}$".
8. **(8)** Respaldar "$L\le12$" con la salida del experimento correspondiente, o sacarlo.
9. **(9)** Agregar "(windows narrower than the step could be missed)".
