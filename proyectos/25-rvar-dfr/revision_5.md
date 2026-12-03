# Revisión 5 — Proyecto 25: §3.9, Teorema 6 (NWUE, IMRL y DMRL con media dada), NWU y correcciones de la revisión 4

Fecha: 2026-12-03. Revisión del trabajo de Amadeo Rodríguez Ribas (ORCID 0009-0006-9363-9605).

**Qué se revisa.**
- `PRUEBA.md` en el commit 404027b: §3.9, l. 462–540.
- La nota `nota/main.tex`: abstract, recuadro y la sección DFRA nueva.

**Script.** `experimentos/revision_5.py`, con salida en `experimentos/revision_5_salida.txt` ("RESULTADO: TODO OK", 16 chequeos). Es código propio y no importa `exp13` ni `exp13b`.

**Cómo se verifica cada clase.** Siempre clasifico por la **m(t) directa**, E[(X−t)₊]/P(X>t) calculada desde la ley de X = g(Y), sin pasar por τ.
- El LP de NWUE impone la **definición** m(t) ≥ 1 para leyes escalonadas con cola exponencial, sin τ ni el Lema B.
- El LP de DMRL trabaja en τ, y su óptimo se verifica con la m directa.

**Definiciones de referencia.** Barlow–Proschan y Shaked–Shanthikumar.
- NWUE: m(t) ≥ μ para todo t ≥ 0.
- IMRL / DMRL: m no decreciente / no creciente donde F̄ > 0.
- NWU: F̄(x+y) ≥ F̄(x)F̄(y).

## Resumen

**El Teorema 6 es correcto** en las tres clases, con las convenciones que fija el texto.

| Clase | sup | inf |
|---|---|---|
| NWUE | 1/(1−α) − δ | 0 si β < 1 |
| IMRL | igual al sup DFR | — |
| DMRL | 1 + y_α | min(1, κ) |

- **Lema B.** Es correcto, y sus traducciones también: NWUE ⟺ τ′ ≥ 1, DMRL ⟺ τ cóncava (con P(X>0) = 1), IMRL ⟹ τ′ no decreciente con τ′(0+) = 1. En 60 leyes al azar, la clasificación por la m directa coincide siempre con la condición sobre M.
- **NWUE.** Mi LP con la definición reproduce la fórmula; la brecha baja de 1·10⁻² a 1·10⁻⁴ al crecer α. La estructura del óptimo es exactamente la predicha: átomo α en 0 y primer valor positivo α/(1−α). La ley extrema es NWUE, verificado directamente.
- **IMRL.** 115 leyes IMRL al azar (clasificadas por la m directa) nunca superan el sup DFR.
- **DMRL.** Mi LP en τ da exactamente 1 + y_α y min(1, κ), y su óptimo es DMRL según la m directa.
- **Inclusiones.** Valen en 1500 pares: sup DFR = sup IMRL ≤ sup DFRA ≤ sup NWUE ≤ 1/(1−α).
- **Correcciones de la revisión 4.** Todas aplicadas. La sección DFRA de la nota es correcta.

Precisiones:

1. **NWU: la recíproca que el texto deja abierta es fácil y vale.** El texto dice (l. 530) "No probé la recíproca". Prueba: si Λ es subaditiva, g(y) = inf{x : Λ(x) ≥ y} es superaditiva. Dado x < g(y₁) + g(y₂), se parte x = x₁ + x₂ con x_i < g(y_i). Entonces Λ(x_i) < y_i, así que Λ(x) ≤ Λ(x₁) + Λ(x₂) < y₁ + y₂, y por lo tanto x < g(y₁+y₂). Se usa que Λ es continua por derecha, así que Λ(g(y)) ≥ y.
   - Por lo tanto **NWU ⟺ g superaditiva**, y el LP de `exp13` recorre la clase correcta, salvo por la grilla.
   - Sin esta recíproca, el LP sólo daría una cota inferior del sup NWU.
2. **NWU sigue siendo conjetura, y está marcada así en el cuerpo y en el README.** Pero el encabezado de la §3.9 dice "NWU [N]". Conviene escribir "[N, C]".
   - En (0,9; 0,99) el LP da 9,2300, por encima de sup_DFRA = 9,2253. Como el LP sobre la grilla relaja la superaditividad, no es un contraejemplo. Pero tampoco apoya la conjetura en ese par.
3. **Convención de IMRL.** Para DMRL el texto fija P(X>0) = 1; para IMRL no dice nada. La ley extrema del sup IMRL (la del Teorema 1, con átomo 1 − e^{1−κ} en 0) es IMRL sólo si se admite un átomo en 0, y con ese átomo m es constante. Con P(X>0) = 1, el sup para κ > 1 se aproxima pero no se alcanza, igual que para DFR. Lo mismo vale para el inf 0. Conviene decirlo en una línea.

## (1) Lema B y traducción de las clases (l. 478–495)

| Afirmación | Veredicto |
|---|---|
| τ(y) = e^y∫_y^∞ g e^{−z}dz = TVaR_{1−e^{−y}}, τ(0) = 1, τ′ = M = τ − g c.t.p., M ≥ 0, τ ≤ e^y | **Correcto.** |
| (β−α)RVaR = e^{−a}τ(a) − e^{−b}τ(b), y κ = 1 + a − δ | **Correcto** (y 1/(1−α) − δ = κ + e^a − 1 − a, comprobado). |
| m(t) = τ(Λ(t)) − t, porque {X > t} = {Y > Λ(t)} | **Correcto**, ya que g es continua por izquierda y {g ≤ t} = [0, Λ(t)]. Numérico: error ≤ 1,5·10⁻⁴ (discretización) en 60 leyes. |
| **(i) NWUE ⟺ M ≥ 1**, con átomo en 0 admitido | **Correcto en las dos direcciones.** En (⇒), Λ(t) < s para t < g(s), por continuidad por izquierda, y τ es continua. En (⇐), la desigualdad estricta τ(s) − t > M(s) pasa al límite como ≥. Que M sea continua por izquierda hace equivalentes "para todo s" y "c.t.p.". La convención (átomo en 0 admitido, m(0) = E[X \| X>0]) es la de "variable aleatoria no negativa" de Shaked–Shanthikumar. |
| **(ii) DMRL ⟺ τ cóncava**, con P(X>0) = 1 | **Correcto.** En (⇐), los casos y₁ = y₂ (hueco, pendiente −1) e y₁ < y₂ usan M(y₁+) ≥ M(y₂) y g(Λ(t)) ≤ t ≤ g(Λ(t)+). En (⇒), un átomo interior hace saltar m hacia arriba en τ(y₂) − τ(y₁) > 0, porque hay masa por encima. Entonces no hay tramos planos salvo en el tope, y M(s) = m(g(s)−) es no creciente. Los huecos están permitidos: L_c tiene uno. |
| Átomo en 0 ⇒ τ = e^y cerca de 0, que no es cóncava; con átomo admitido, {0, 1/p} es DMRL en el sentido de m y el sup sería 1/(1−α) | **Correcto** (verificado directamente: m no creciente y RVaR = 1/(1−α)). La convención es necesaria y está bien declarada. |
| **(iii) IMRL ⟹** sin huecos, g(0+) = 0, M no decreciente y M(0+) = 1 | **Correcto.** Un hueco hace bajar m con pendiente −1. En los tramos planos (átomos, que están permitidos) M = τ − x₀ es creciente. Para la cota sólo hace falta esta dirección, porque el extremo es DFR ⊂ IMRL. |
| **Numérico** | En 60 leyes (convexas, cóncavas, con hueco, con átomo y mixtas), la m directa y la condición en M coinciden siempre para NWUE (60/60) y DMRL (60/60). Las 12 leyes IMRL cumplen M no decreciente y M(0+) = 1. |

## (2) NWUE (l. 499–509) — **correcto**

- **Cota.** Correcta: (β−α)RVaR = (e^{−a} − e^{−b})τ(a) − e^{−b}(τ(b) − τ(a)) ≤ (β−α)e^a − (1−β)(b−a). La igualdad vale ⟺ g = 0 en (0, a] (es decir, τ(a) = e^a) y M = 1 en (a, b).
- **Ley extrema** αδ₀ + (1−α)·(α/(1−α) + Exp(1)). Verificación directa:
  - media 1;
  - m(t) = 1/(1−α) − t ≥ 1 dentro del hueco y m = 1 después, así que min m = 1 y **es NWUE**;
  - el RVaR directo coincide con 1/(1−α) − δ a 10⁻⁴ (discretización), en (0,3; 0,7), (0,9; 0,99) y (0,5; 1).
  - **No es NWU**: con x = y cerca de α/(1−α), F̄(2x) = (1−α)e^{−x} < (1−α)², porque α/(1−α) > −ln(1−α). Coincide con lo que dice el texto.
- **No unicidad** (β < 1, por la continuación libre más allá de y_β): correcto. Con β = 1 tampoco hay unicidad: el LP encuentra otra ley óptima, con átomo 0,97 en 0.
- **inf.** 0 si β < 1, con la misma ley con β en lugar de α. Si β = 1, el inf es 1 + a, porque τ(a) − a ≥ τ(0) = 1. Correcto. El LP da 0 y 1,6966 (contra 1,6931; grilla).
- **Aproximación con densidad.** F̄ = 1 − αt/ε en [0, ε]: m(0) es la media y m′(0+) ≈ α/ε − 1 > 0 si ε < α, así que m ≥ media. Es correcto después de reescalar la media, y la condición es invariante por escala.
- **Mi LP con la definición** (celdas de paso 0,01 en y, más una cola g_N + s·Exp(1) con s ≥ 1). Siempre da ≤ fórmula. La estructura del óptimo es exactamente átomo α y primer valor α/(1−α):

| (α, β) | LP | fórmula | brecha |
|---|---|---|---|
| (0,1; 0,5) | 0,37272 | 0,37638 | 9,7·10⁻³ |
| (0,3; 0,7) | 0,78993 | 0,79310 | 4,0·10⁻³ |
| (0,5; 0,9) | 1,59563 | 1,59764 | 1,3·10⁻³ |
| (0,7; 0,95) | 2,97319 | 2,97498 | 6,0·10⁻⁴ |
| (0,9; 0,99) | 9,74288 | 9,74416 | 1,3·10⁻⁴ |
| (0; 0,5) | 0,30339 | 0,30685 | 1,1·10⁻² |

## (3) IMRL (l. 511–516) — **correcto**

- **Reducción.** W = M(a) ∈ [1, e^a], ∫_0^a M ≤ W(1 + a − ln W) − 1 y ∫_a^b M ≥ (b−a)W, así que RVaR ≤ W(κ − ln W). Las cuentas están bien. max_W W(κ − ln W) = Teorema 1, comprobado en 4 pares.
- **El extremo DFR es IMRL**: su m(t) es constante e^c (verificado).
- **Numérico.** 115 leyes generadas desde ln M con pendientes en [0,1] y clasificadas como IMRL por la m directa. Ninguna supera el sup DFR; max(RVaR − sup) = −5·10⁻⁶ (casi alcanzado).
- **Inf.** Correcto, con la salvedad 3 sobre la convención.

## (4) DMRL (l. 518–528) — **correcto**

- **Cono.** τ′ = ∫1{y<c}ν(dc), con ν una probabilidad en [0, ∞]. La masa en c = 0 es g(0+) = 1 − τ′(0+): el rayo τ₀ ≡ 1 es δ₁. Así ν es de verdad una probabilidad aunque τ′(0+) < 1. Conviene decirlo, porque el texto sólo dice "τ′(0+) ≤ 1". c = ∞ es Exp(1).
- **Rayos L_c.** Verificado directamente: media 1, m ≡ 1 en [0, c) y m = c + 1 − t después (DMRL), y RVaR según los tres tramos del texto.
- **sup = 1 + y_α, alcanzado sólo por L_{y_α} si β < 1; inf = min(1, κ).** Correcto, porque el RVaR del rayo crece hasta c = a, decrece hasta b y es constante después.
- **Recíproca** (τ cóncava ⇒ ley DMRL de media 1): correcta, porque g = τ − M es no decreciente y ≥ 0.
- **Mi LP en τ** (cóncava, τ(0) = 1, 0 ≤ τ′ ≤ 1, quiebres cada 0,005). Da exactamente sup = 1 + y_α e inf = min(1, κ) en 6 pares, incluidos α = 0 y β = 1. El óptimo, reconstruido como ley, tiene m no creciente (directa) y RVaR directo igual a la fórmula a 10⁻³.
- **Leyes IFR ⊂ DMRL.** 8 leyes (Weibull y Gamma con k > 1, uniforme y beta) quedan dentro de [min(1,κ), 1 + y_α].
- **Consistencia con la fuente.** inf DMRL = min(1, κ) coincide con el inf IFR del Thm 3.7 de la fuente, como debe: IFR ⊂ DMRL y δ₁ y Exp(1) son IFR.
- **NBUE.** La observación es correcta: TVaR_α = τ(a) ≤ 1 + a.

## (5) Inclusiones — **consistentes**

- DFR ⊂ IMRL ⊂ NWUE (m(t) ≥ m(0) = μ) y DFR ⊂ DFRA ⊂ NWU ⊂ NWUE son las inclusiones estándar, y valen en la convención con átomo en 0.
- En 50 × 30 pares (α, β): sup DFR = sup IMRL ≤ sup DFRA ≤ sup NWUE ≤ 1/(1−α).
  - Las dos primeras desigualdades son igualdades sólo con α = 0.
  - El margen mínimo de la última es 6,9·10⁻³.
- Ejemplo (0,9; 0,99): DFR 7,7426, DFRA 9,2253, NWUE 9,7442 y DMRL 3,3026. DMRL no es comparable, porque no hay inclusión.

## (6) LP propios

Ver (2) para NWUE (dominio de cuantiles, con la definición) y (4) para DMRL (en τ, con verificación directa del óptimo).

## (7) NWU — **bien marcado como conjetura en el cuerpo y en el README; falta en el encabezado**

- "Si g es superaditiva, la ley es NWU [D]": la prueba es correcta.
- La recíproca vale: precisión 1 del resumen.
- La conjetura sup_NWU = sup_DFRA está marcada [C], con la advertencia del caso (0,9; 0,99).
- El encabezado de la §3.9 debería decir "NWU [N, C]".

## (8) Correcciones de la revisión 4 y la sección DFRA de la nota

| Observación de la revisión 4 | Estado |
|---|---|
| O1: cita verificada de Sengupta | Aplicada (l. 383 y 390). Los dos DOI que aparecen (10.2307/3215155 en la nota y 10.1017/S0021900200045332 en PRUEBA) existen en Crossref y apuntan al mismo artículo; conviene usar uno solo. |
| O2: q creciente | Aplicada (l. 449), con la fórmula de (ln q)′ |
| O3: α = 0 en el Teorema 5 | Aplicada (l. 408 y en la nota) |
| O4: esbozo viejo de DFRA | Tachado (l. 77) |
| O5: DFRA en la nota | Aplicada. Convención, Lema A, Teorema 4 con alcance, cita de Sengupta con la Tabla 2 invertida, Teorema 5 con α = 0, y prueba con ψ′ = ce^{−c}B. Todo coincide con lo revisado en la revisión 4. |

**Abstract.** Agrega bien DFRA con media: sup κ/((1−α)(1+y_α)). Hay dos imprecisiones menores:
- "with a second moment each extremum mixes Exp(1) with a single shifted exponential tail starting at VaR_α or VaR_β" vale sólo debajo de los umbrales q(y_α) y q(y_β). Por encima, el sup es s_α y el inf es 0, alcanzado por un rayo k̃_C con C ≥ y_β (q(C) = m₂). Sugiero "below the thresholds q(y_α), q(y_β)". También: "starting at y_α (resp. y_β)" en la escala de Y.
- "the extreme rays of a cone of convex functions" ya no describe DFRA, cuyos rayos no son convexos. Sugiero "of a cone of functions".

**Recuadro DRAFT.** Es exacto: Teoremas 4 y 5 revisados en la ronda 4. El Teorema 6 no está en la nota, y en la l. 177 sigue como "Open: … NWUE, IMRL, DMRL", lo cual es coherente. Si se incorpora, hay que actualizar el recuadro y "Open".

## Observaciones para el autor

- **O1 (l. 530).** Agregar la recíproca (Λ subaditiva ⇒ g superaditiva) con la prueba de arriba. Así NWU ⟺ g superaditiva [D].
- **O2 (l. 462).** Encabezado "NWU [N, C]".
- **O3 (l. 490 y 511).** Fijar la convención de IMRL: átomo en 0 admitido, que es la que usa la ley extrema. Con P(X>0) = 1, el sup con κ > 1 y el inf 0 no se alcanzan.
- **O4 (l. 518).** Aclarar que ν({0}) = 1 − τ′(0+), donde el rayo τ₀ ≡ 1 es δ₁.
- **O5 (nota).** Ajustar el abstract (umbrales y "convex"), y unificar el DOI de Sengupta.

## Veredicto global

| Parte | Veredicto |
|---|---|
| Lema B | Correcto [D] |
| Teorema 6(a) NWUE | Correcto [D], con LP independiente |
| Teorema 6(b) IMRL | Correcto [D]. Fijar la convención del átomo. |
| Teorema 6(c) DMRL | Correcto [D], con LP y verificación directa |
| Inclusiones | Consistentes |
| NWU | Bien marcado como [C] en el cuerpo. La recíproca que faltaba vale, así que el LP sobre g superaditiva es la clase correcta. |
| Correcciones de la revisión 4 | Aplicadas. Abstract: dos ajustes menores. |
