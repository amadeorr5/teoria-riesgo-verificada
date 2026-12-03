# Intentos — 07 separación n-convexa

## Intento 1 (2026-12-02): búsqueda por LP con la condición sobre Y en una grilla de t
- **Idea.** Elegir X al azar e Y como vértice del poliedro de las Y que dominan a X en el orden 4-wcx. Después, LP de existencia de Z (`exp01`).
- **Resultado.** Hubo "candidatos", pero eran inválidos: entre puntos de la grilla, E(X−t)₊³ ≤ E(Y−t)₊³ fallaba (mínimo ≈ −10⁻³).
- **Decisión.** Imponer el orden con coeficientes de Bernstein, que son exactos y lineales.

## Intento 2 (2026-12-02): pares con Bernstein (`exp02`) y redondeo (`exp03`)
- **Resultado.** Con N ≤ 4 no hubo candidatos en 300 pares. Con N = 5 y 6 hubo 12 y 14, infactibles en grillas de Z de hasta 1/128.
- **Problema.** Redondear X después de elegir Y volvía factible el LP: la infactibilidad depende de qué restricciones quedan activas.
- **Decisión.** Tomar X racional desde el principio y reconstruir Y como vértice exacto (`exp04`).

## Intento 3 (2026-12-02): par exacto y certificado de Farkas — **contraejemplo**
- **Qué se hizo.**
  - `exp04`: X = (3/50, 0, 11/20, 1/100, 19/50, 0) e Y = (0, 111/400, 0, 119/200, 1/20, 31/400), con el LP de Z infactible en las grillas 8, 32 y 64.
  - `exp05`: dual por LP, redondeado y verificado en forma exacta (Bernstein en [1,5]). Hay un certificado con μ en t = 5/2 y t = 3, y ninguna restricción 4-cx salvo el soporte.
  - `exp06`: certificado con racionales chicos, verificado con sympy.
  - `exp07`: certificado **global en ℝ**, con el término −300(51/50 − z)₊³ − (z−5)₊³; da val = 1467/2000000 > 0.
- **Lean.** `gen_lean.py` genera `lean/Contraejemplo.lean`, que compila sin `sorry` y con axiomas estándar. Contiene `momentos`, `orden_4wcx`, `psi_nopos` y `no_existe_Z` (para toda medida de probabilidad en ℝ).
- **Resultado [D, L].** La Conjetura 5.1 de Su–Guan–Zou–Hu es falsa para n = 4.

## Intento 4 (2026-12-02): revisión y Conjetura 5.2
- Apliqué las observaciones de `revision.md`:
  - prueba directa del Lema 1;
  - aclaré en el README que el paso de Z a su ley μ queda fuera de Lean;
  - saqué `i3`, que ahora se deriva de `i3a` dentro del Lean;
  - tiempo de compilación de 55 a 59 s.
- **Conj. 5.2 [D]:** con las definiciones exactas del paper (§5), el par refuta 5.2(1) con (4,2) y (4,1), y 5.2(2) con (4,3,2) y (4,3,1). Para (4,1) se usa que X ≤_cx Z₁ con E Z₁² = E X² implica Z₁ =d X.

## Intento 5 (2026-12-02): n general, tubería exacta y Lean automático
- **Herramientas.** `exp08_general_n.py` (LP en punto flotante), `exp09_pipeline.py` (vértice exacto + certificado de Farkas global verificado en racionales) y `gen_lean_general.py`. En Lean, los tramos salen con `linarith` y las pistas de Bernstein; nlinarith se colgaba en las colas.
- **supp X ⊂ [min Y, max Y] [D, L]: refutada.** Contraejemplo con n = 4 en {0..6}, X en {1..5} y masa de Y en 0 igual a 1/1000 (`lean/Casco.lean`). Con masa de Y en los extremos ≥ 1/50 y N ≤ 7 no apareció ninguno.
- **n = 6 [D, L].** 25 certificados exactos con N = 9. Elegí el de mayor val (≈ 0,016) para `lean/ContraejemploN6.lean`, que compila en unos 80 s. Ese ejemplo también cumple supp X ⊂ [min Y, max Y].
- **n = 8 [D, L].** 3 certificados exactos con N = 11, en 97 pares. El de val ≈ 0,044 está en `lean/ContraejemploN8.lean` (compila en unos 90 s).
- **n = 5 y 7 [N].** Ningún certificado. Los candidatos del LP flotante con n = 5 se vuelven factibles al ampliar la grilla de Z hacia la izquierda. Si se fuerza Z ≥ 0, el 9 % de 100 pares queda infactible; con Z ≥ −1, ninguno. → **Conjetura 3 [C]:** 5.1 vale si n es impar y falla si n es par.
- **Denuit–Liu–Meyer.** Busqué el DP LIDAM 2014040 (sin PDF abierto: RePEc apunta a research.dial.uclouvain.be y DIAL está restringido) y papers que lo citen (sólo Su et al.). Sigue **a verificar**.

## Intento 6 (2026-12-02): n impar (prueba) y familia para n par
- **Idea del coordinador para n impar: Z = X más un átomo lejano a la izquierda.**
  - El átomo ε·δ_{−M} con ε M^d → Δ suma Δ al momento par d y O(1/M) a los demás. Por eso es el "Z óptimo" en el límite.
  - Construirlo exacto choca con un hecho: H = G_Z − G_X tiene que ser no creciente con 0 ≤ H ≤ D. Esto obliga a sacar masa de la zona de X y a la vez a abrir lo que queda, para no bajar las colas.
  - No llegué a una construcción exacta.
- **Lo que sí quedó [D]: Teorema 4 (TEOREMA §6.1).** Si n es impar, ningún certificado de Farkas Ψ ≤ 0 en ℝ da val > 0. La cuenta es val = EΨ(X) + λ_d Δ − Σ ν D(s), con λ_d ≤ 0 porque d es par y Ψ ≤ 0 en −∞.
  - Esto explica la paridad: con n par, λ_d ≥ 0, y los certificados de n = 4, 6 y 8 tienen todos λ_d > 0.
  - Falta la dualidad sin salto para concluir que Z existe [C].
- **Lema 5 (toque) [D], para cualquier n ≥ 4:** si D(t0) = 0, Z coincide con X en (t0, ∞). Si además X tiene un solo átomo en (−∞, t0], no existe Z.
  - Busqué esa configuración con `exp10_toque.py` (Bernstein, grilla entera, r = 1, e = 0; n = 4, 5, 6) y no apareció: el LP de Y fue siempre infactible. Con n par eso es un efecto de la grilla (ver Teorema 6).
- **Familia para n par con Y determinada** (Z forzada a ser Y): no sirve. El LP no encuentra X ≤_{n-wcx} Y que viole el orden (n−1)-cx (n = 4 y 6). No hay familia explícita todavía.
- **n = 10 [D, L]:** 2 certificados con N = 13, en 54 pares. El índice 0 está en `lean/ContraejemploN10.lean`; sin subir `maxHeartbeats` daba timeouts.

## Intento 7 (2026-12-02): familia para todo n par y dualidad para n impar
- **Toque con un solo átomo (r = 1, e = 0).** La búsqueda `toque2` (ahora `exp15_toque_grilla.py`), con D ≥ 0 sólo en una grilla de t, daba "configuraciones" para n par (120 de 140 con n = 4, 6, 8) y ninguna para n = 5, 7. **Después vi que eran artefactos de la grilla** (Intento 8). Igual me llevó a la construcción exacta, que es independiente de esa búsqueda.
- **Teorema 6 [D]: la Conj. 5.1 es falsa para todo n par ≥ 4.** La construcción:
  - X tiene un átomo p en 0, e Y un átomo q = 2^{d−1}p en 1/2;
  - P(t) = p[1/2 + 2^{d−1}(t − 1/2)^d − t^d] cumple P(1) = P'(1) = 0 y es creciente en (1, ∞);
  - un corte C^{d−1} da S = Pφ ≥ 0, y ω = ±dS^{(d)}/d! es la diferencia Y⁺ − X⁺;
  - por el Lema 5, no existe Z.

  La versión discreta usa nodos 2..d+2 y la positividad se verifica caso por caso (`exp11`, exacta para n = 4–12). El miembro con n = 4, escalado, tiene un certificado de Farkas y está en Lean (`FamiliaN4.lean`).
- **n impar.** Lema 7 (dualidad en [−M, b], por Hahn–Banach, compacto contra cerrado) [D]. Falta acotar los λ_k uniformemente en M, o usar el enfoque de Kemperman con pesos. Obstáculo identificado: hay que excluir el toque con P_X|(−∞,t0] en la frontera del espacio de momentos.

## Intento 8 (2026-12-02): n impar, toques en la frontera
- **Lema 5' [D].** Toques con 2r + e ≤ d − 1 (donde r es el número de átomos por debajo de t0 y e indica si hay uno en t0) impiden que exista Z. La prueba usa Q = (t0 − z)^e Π(z − x)² ≥ 0 y Vandermonde.
- **Búsqueda (`exp13`, relajación por grilla, varios (r, e)).** Con D ≥ 0 impuesto sólo en la grilla de t, aparecían "toques" para todo n (por ejemplo n = 5 con r = 1, e = 1: 36 de 40). En grilla fina D se hace negativa (`exp15b_artefactos.py`): **eran artefactos**, tanto los de `exp13` como los de `toque2`. Corregí TEOREMA §7 y el Intento 7.
- **Búsqueda exacta (`exp14`, Bernstein en celdas, n = 5, r = 1, e = 1).** El LP de Y es infactible en 40 de 40 casos. No es concluyente, porque Bernstein es sólo suficiente.
- **Conclusión.** El caso n impar ≥ 5 queda como **problema abierto**, escrito en TEOREMA §9 con todo lo que sabemos: Teorema 4, Lema 7, Lema 5' y la evidencia numérica.
