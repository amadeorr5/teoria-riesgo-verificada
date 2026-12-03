# Revisión 7: Proyecto 25, PRUEBA §3.11 (Teorema 8, NWU), commit 9c8f6f7

**Fecha:** 2026-12-03
**Trabajo de:** Amadeo Rodríguez Ribas (FCE-UBA, ORCID 0009-0006-9363-9605). Esta revisión independiente la hizo un agente de IA con código propio, en un solo proceso de CPU.
**Script:** `experimentos/revision_7.py`. Reusa el integrador exacto y el evaluador rápido de `revision_6.py`, que también son código propio.
**Salida:** `experimentos/revision_7_salida.txt`, con **67 de 67 chequeos OK**.
**Alcance:** PRUEBA.md:608–669. Además, el estado de la §3.10 y de la nota después de d4d6e83.

## Veredicto global

**ACEPTADO.** El Teorema 8 está demostrado [D]: sup_NWU RVaR_{α,β} = α/(1−α) si y sólo si β ≤ β* = α + α²(1−α)/(2−α).
- La prueba de (a) es un certificado dual correcto y completo. Vale sobre **todas** las leyes NWU con media 1 (g superaditiva), con átomo en 0 admitido.
- La prueba de (b) también es correcta.

Las observaciones de abajo son de redacción. Ninguna afecta al resultado.

## (a) La cota superior para β ≤ β* (PRUEBA:620–649)

**Paso 1 (dualidad).**
- Fubini da V·M − N = ∫(Ve^{−t} − W)dg. Además ∫Φ dg = ∫ν[k g(s) − g(ks)] ≤ 0, porque la superaditividad iterada da g(ks) ≥ k g(s).
- Entonces V·M − N ≥ ∫C dg con dg ≥ 0, así que C ≥ 0 basta. La integrabilidad vale: g(ka+Z) ≤ g((k+1)a) ≤ M/((1−q)q^{k+1}), y los pesos son (1−q)²q^{k−1}.
- **Veredicto: correcto.**
- *Observación R1 (completar).* La representación g(y) = ∫_{(0,∞)} 1{y ≥ t} dg(t) necesita g(0+) = 0. Eso no está dicho, pero sale de la superaditividad: con L = g(0+), g(2y) ≥ 2g(y) da L ≥ 2L, así que L = 0. Conviene una línea.
- *Observación R2 (refuerzo).* El certificado sólo usa g(ks) ≥ k g(s) en tuplas iguales. La cota vale entonces en la clase más grande de las g no decrecientes con g(kx) ≥ k g(x), lo que se podría mencionar. La igualdad la sigue dando la geométrica.

**Paso 2 (la medida).** Los pesos son w_k = (1−q)²q^{k−1}, con k ≥ 2.
- Σ w_k = (1−q)q y Σ w_k(k−1) = q, ambos exactos en racionales (chequeos S1 y S1′).
- **Veredicto: correcto.**

**Paso 3 (C por tramos).** Rehice los tres casos a mano y los verifiqué.
- **t ≤ a.** Φ = q y W = 1. Así C = Ve^{−t} − 1 + q ≥ 0, con C(a) = 0 (S9).
- **t = a + x.** Para que s_k ≥ t hace falta Z ≥ kx. Además ks_k = ka + Z ≥ 2a ≥ t. Por lo tanto Φ = (1−q)Σ k q^{k−1}(e^{−kx}−q)_+ − (1−q)q, y C = H(x) como en PRUEBA:633.
- **t = ja + z con j ≥ 2.** Como s_k < 3a/2 < t, el primer indicador vale 0. El segundo vale 1 si k ≥ j+1, o si k = j y Z ≥ z. Con b < 2a, W = 0. Entonces C ≡ 0 exactamente (sympy, S8).
- **Control independiente (A1).** Calculé C(t) **directamente desde la definición de ν**: sumas en k y probabilidades de Z por cuadratura de su densidad, sin usar las fórmulas de PRUEBA. Lo hice en una red de 780 puntos de (0, 6a], refinada logarítmicamente cerca de a, en 7 pares con β ≤ β*:
  - (0,9; 0,95), (0,9; β*), (0,8; 0,85), (0,8; β*), (0,5; β*), (0,95; β*) y (0,3; β*);
  - resultado: min C ≥ −5,8·10⁻¹⁶ (redondeo) y |C| ≤ 1,1·10⁻¹⁶ en (2a, 6a].
- **Con β apenas por encima de β*** el certificado falla, como debe: −2,9·10⁻⁶ en (0,9; β*+10⁻⁴), −9,0·10⁻⁷ en (0,8; β*+10⁻⁴) y −1,0·10⁻² en (0,9; 0,98).
- La fórmula H(x) de PRUEBA:633 coincide con este C directo a 5·10⁻¹⁶ (A1″).
- **Veredicto: correcto.**

**Paso 4 (H ≥ 0).**
- En (b−a, a], la cota H ≥ (1−q)(e^{−x}−q) ≥ 0 es correcta.
- En (0, b−a] se usa (v)_+ ≥ v. Como ahí qe^{−x} ≥ r, el término de W es exacto.
- La forma cerrada H_F(u) = (1−q)u/(1−qu)² − q/(1−q) − (qu−r)/(q−r) coincide con la serie en tres puntos racionales, a 10⁻⁴⁰ (S2).
- H_F(1) = 0 (S3).
- (u/(1−qu)²)″ = 2q(2+qu)/(1−qu)⁴ > 0, así que H_F es convexa (S4).
- H_F′(1) = (1+q)/(1−q)² − q/(q−r) (S5), y vale 0 exactamente en β = β* (S6).
- Una función convexa con H_F(1) = 0 y H_F′(1) ≤ 0 queda por encima de su tangente en 1, que es ≥ 0 en u ≤ 1.
- **Veredicto: correcto.**

**Pregunta del coordinador: ¿es una cota válida sobre TODAS las leyes NWU?** **Sí.** Las únicas propiedades que usa la prueba son:
- g no decreciente, g ≥ 0, g(0) = 0 (con g(0+) = 0, ver R1);
- g(ks) ≥ k g(s);
- media finita.

Todas valen para cualquier g superaditiva, que por la revisión 5 es lo mismo que cualquier ley NWU. Se admite átomo en 0 y no se exige densidad.

**LP propio (A2).** Usé la relajación (U), que es una cota superior válida, y la familia escalonada (F), que da leyes NWU concretas. Para β ≤ β*:

| (α, β) | V | (F) con N = 20/40/60 | (U) con N = 20/40/60 | extrapolación O(h) de U |
|---|---|---|---|---|
| (0,9; 0,95) | 9 | 9,000000 ×3 | 10,221 / 9,593 / 9,392 | 8,990 |
| (0,9; β* = 0,973636) | 9 | 9,000000 ×3 | 10,221 / 9,593 / 9,392 | 8,990 |
| (0,8; β* = 0,906667) | 4 | 4,000000 ×3 | 4,424 / 4,211 / 4,142 | 4,004 |
| (0,5; β* = 0,583333), N = 10/20/40 | 1 | 1,000000 ×3 | 1,145 / 1,072 / 1,037 | 1,001 |

- Cómo se extrapoló: para α = 0,9 y 0,8, con (40, 60) y U ≈ S + c/N, es decir 3U₆₀ − 2U₄₀. Para α = 0,5, con 2U₄₀ − U₂₀ = 1,0013.
  - Aclaración sobre la salida: para α = 0,5 el texto impreso "Rich(20,40) = 0,9994" en realidad es el par (10, 20).
- (F) nunca supera a V: ninguna ley NWU escalonada le gana a la geométrica.
- (U) baja como O(h), y su extrapolación lineal en h da V a ≤ 0,4 %.
- La relajación no cierra a ninguna N finita, así que esto es evidencia [N] y no una prueba. La prueba es el certificado.
- En cambio, en (0,9; 0,98), con β > β*, (F) da 9,0122 con N = 40 y 9,0175 con N = 60, ambos > 9. El LP confirma la estrictez de forma independiente de la familia.

**Búsqueda al azar (A3).** Generé 300 g superaditivas al azar, como envolventes de escalonadas aleatorias, más una malla de 25×26 sobre la familia rampa–meseta, en (0,9; β*) y (0,8; β*). Ninguna supera a V: el máximo de RVaR − V es −4,3·10⁻¹⁰, el empate de la escalera.

**Observaciones de PRUEBA:646–649.**
- (i) La holgura complementaria es correcta. Además g(ka+Z) = k·g(a+Z/k) para la escalera, así que la desigualdad de Φ es igualdad. Está verificado con C(a) = 0 y C ≡ 0 en t ≥ 2a.
- (ii) Correcta.
- (iii) Correcta. Donde dice "No lo probé en detalle" puede citar la revisión 6 (G8): εy + s⌊y/a⌋ es superaditiva y el valor se aproxima.

## (b) Estrictez para β > β* (PRUEBA:651–658)

- **b > 2a.** La geométrica vale 2s en (1−q², β), así que RVaR > s. Correcto.
- **b ≤ 2a.**
  - Fórmula de bloques. Verifiqué numéricamente g_t(ka+z) = k + min(z, kt) para k ≤ 1/t+1, a 10⁻¹⁴ (B2). La prueba es la de PRUEBA:653: los términos j < k valen a lo sumo (k−1)(1+t) ≤ k.
  - Fórmulas de N y M. N(g_t)(β−α) = (q−r) + q[(1−e^{−t}) − tr/q] sale de ∫₀^L min(z,t)e^{−z}dz = (1−e^{−t}) − te^{−L} (sympy, S11). El desarrollo de M(g_t) también es correcto (S12).
  - Cociente. El desarrollo del cociente coincide exactamente con el coeficiente de PRUEBA:657 (sympy, S10). Equivale a V·(t²/2)[(1+q)/(1−q)² − q/(q−r)], que es > 0 exactamente cuando β > β*.
  - Bloques con k > 1/t. Su peso es q^{1/t}·poly(1/t). Eso es superexponencialmente chico frente a t², así que no cambian el signo.
- **Cociente exacto contra la predicción (B3, mpmath a 40 dígitos, c = 1).** El error relativo |exceso/predicho − 1| baja como O(t):

| (α, β) | t = 10⁻² | t = 10⁻³ | t = 10⁻⁴ | signo |
|---|---|---|---|---|
| (0,9; 0,98) | 3,1·10⁻² | 3,1·10⁻³ | 3,1·10⁻⁴ | + |
| (0,75; 0,9) | 2,9·10⁻² | 2,9·10⁻³ | 2,9·10⁻⁴ | + |
| (0,9; 0,975) | 8,9·10⁻² | 9,1·10⁻³ | 9,1·10⁻⁴ | + |
| (0,8; 0,91) | 1,1·10⁻¹ | 1,1·10⁻² | 1,1·10⁻³ | + |
| (0,9; 0,97), con β < β* | 1,4·10⁻² | 1,4·10⁻³ | 1,4·10⁻⁴ | − (correcto) |

  El valor de PRUEBA:664, 4,846·10⁻⁷ contra 4,861·10⁻⁷ predicho con t = 0,001 en (0,9; 0,98), lo reproduzco exactamente: 4,84601·10⁻⁷ contra 4,86111·10⁻⁷.
- **Valores optimizados de la familia (B1, mpmath a 40 dígitos, cota inferior rigurosa).**
  - **(0,9; 0,98): 9,0306276 > 9.** Coincide con el 9,0306 reportado; el óptimo está en c/a = 0,1335 y t/a = 0,1356.
  - (0,75; 0,9): 3,0543554 > 3, que coincide con el 3,0544 reportado.
  - Justo por encima de β*: (0,9; 0,975) da 9,0011002, (0,8; 0,91) da 4,0006575 y (0,95; 0,994) da 19,0093487. Los tres superan a V.
- **Veredicto: correcto.**
- *Observación R3 (redacción, PRUEBA:656).* "Como se cancela exactamente, las correcciones del denominador son de tercer orden" es una frase confusa. Lo que pasa es que N/(q−r) y M/M₀ tienen el mismo término lineal 1 + t, así que el cociente es 1 + (B−A)t² + O(t³). Sugiero escribirlo así.

## (c) β* y coherencia

- **Fórmulas.**
  - β* = α + α²(1−α)/(2−α).
  - La equivalencia β ≤ β* ⟺ (q−r)(1+q) ≤ q(1−q)² es la condición H_F′(1) ≤ 0 (S6).
  - 1 − β* = q²(2+α)/(2−α) > q², así que b < 2a en (a) (S7, C6).
  - Los valores 0,9736364, 0,9066667 y 0,9929762 son correctos (C1), y la bisección de exp17b los reproduce a 10⁻⁵.
- **Revisión 6, (0,9; 0,95).** Como β ≤ β*, el sup es exactamente 9, y el intervalo [9; 9,307] que dejó la revisión 6 se cierra en 9. Coherente.
- **Revisión 6, (0,9; 0,99).** Como β > β*, sup > 9, y en efecto 9,264640 > 9. Coherente.
- **C1 es falsa tal como estaba enunciada.** En (0,9; 0,98), δ = 0,40236 > (1−α)(1+y_α) = 0,33026, pero la familia da 9,0306 > 9. En (0,75; 0,9), δ = 0,61086 > 0,59657, y da 3,0544 > 3 (C4).
  - Nota de autocrítica: en la revisión 6 di C1 por bien rotulada como [C], y lo estaba. Pero su apoyo (P3′) sólo miraba pares con β < β*, y yo no busqué contraejemplos.
- **Coherencia con DFRA ⊂ NWU (C5).**
  - Para β ≤ β* hace falta V ≥ sup_DFRA, es decir, δ ≥ (1−α)(1+y_α). Si no, el Teorema 8 contradiría al Teorema 4.
  - Lo comprobé en 300 valores de α ∈ (0,001; 0,999) y 50 valores de β ∈ (α, β*]. El margen mínimo es 2,5·10⁻⁷ > 0, con α → 0.
  - **Veredicto: coherente.**

## (d) Revisión 6 y auditoría aplicadas (d4d6e83 y fa6ccc2)

- **O1 a O6 y Jensen: aplicados** en PRUEBA §3.10. En la nota (:239) y el apunte (:280) se aplicó lo que corresponde a cada uno (D1–D7):
  - O1, el salto de Λ: PRUEBA y nota.
  - O2, δ ⟹ b < 2a: PRUEBA y nota.
  - O3, los pares de exp13: PRUEBA.
  - O4, "al menos": PRUEBA.
  - O5, la escala: PRUEBA, nota y apunte.
  - O6, la robustez sin átomo: PRUEBA, nota y apunte.
  - Jensen: PRUEBA y nota.
- **Auditoría (fa6ccc2).**
  - El recuadro de la nota dice que la discusión NWU se revisó en la ronda 6 y que las cotas por LP son sólo numéricas. Correcto.
  - El abstract dice "Brief remarks show that for NWU laws the supremum can exceed the DFRA one". Correcto.
  - Methods menciona los revisores como agentes de IA. Correcto.
- **Frases de la nota sobre NWU (:239 y :245).** Son correctas para lo que afirman. Ahora **quedan desactualizadas**: dicen "The NWU supremum itself is open", y con el Teorema 8 aceptado eso sólo vale para β > β*. La nota no menciona el Teorema 8, lo que era correcto mientras no estaba revisado (D8).
  - *Sugerencia R4:* agregar el Teorema 8 a la nota como proposición, porque la prueba cabe en media página. Ajustar "open" a "open for β > β*" y actualizar el recuadro (ronda 7). Hacer lo mismo en el apunte (:280 y :292) y en el README.
- **Estado de la §3.11.** El encabezado puede pasar a "[D] revisado (revisión 7)". La afirmación de la §3.11 sobre C1 corresponde a la línea de C1 en la §3.10 (PRUEBA:604), que ya remite al Teorema 8.

## Observaciones

| # | Lugar | Tipo | Texto |
|---|---|---|---|
| R1 | PRUEBA:622 | completar | g(0+) = 0 sale de la superaditividad (L ≥ 2L) y hace falta para g = ∫1{y ≥ t}dg |
| R2 | PRUEBA:622–627 | refuerzo opcional | La cota sólo usa g(ks) ≥ kg(s), así que vale en esa clase más grande |
| R3 | PRUEBA:656 | redacción | Explicar la cancelación: N/(q−r) y M/M₀ tienen el mismo término lineal 1 + t |
| R4 | nota:239 y :245, apunte:280 y :292, README | actualizar | Agregar el Teorema 8; "open" pasa a "open for β > β*" |
| R5 | PRUEBA:649 (iii) | cita | Remitir a la revisión 6 (G8) para la aproximación sin átomo |
