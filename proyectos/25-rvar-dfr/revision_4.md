# Revisión 4 — Proyecto 25: correcciones de la revisión 3, DFRA con media (Teorema 4) y con segundo momento (Teorema 5)

Fecha: 2026-12-03. Revisión del trabajo de Amadeo Rodríguez Ribas (ORCID 0009-0006-9363-9605).

**Qué se revisa.**
- `PRUEBA.md` en el commit fa3d104: §3.7 (l. 338–392) y §3.8 (l. 394–457).
- `nota/main.tex` en el commit f337722.
- Que estén aplicadas las correcciones de `revision_3.md`.

**Script.** `experimentos/revision_4.py`, con salida en `experimentos/revision_4_salida.txt` ("RESULTADO: TODO OK", 20 chequeos). Es código propio y no importa `exp09`–`exp12`. Las fórmulas DFR las toma de mi `revision_3.py`.

**Programa.** Trabaja en la parametrización g(y) = y·h(y), con h escalonada, no decreciente, ≥ 0 y continua por izquierda. Los saltos están en una grilla de paso 0,01 que contiene a y_α e y_β. La media y RVaR son lineales en h, y E g² = Σ v_j h_j² es diagonal. No usa los rayos ni la reducción a dos puntos.

## Resumen

- **Correcciones de la revisión 3: todas aplicadas**, en PRUEBA y en la nota.
  - El abstract y el recuadro DRAFT ya no afirman más de lo demostrado.
  - El abstract está bien para DFR y β < 1.
  - El recuadro describe bien qué revisión cubrió cada resultado.
  - DFRA figura como "in progress": la nota todavía no incluye los Teoremas 4 y 5.
- **Teorema 4 (DFRA con media): correcto.**
  - El Lema A y la representación por los rayos k_c = y·1{y > c} son correctos.
  - Mi LP en h reproduce el sup κ/((1−α)(1+y_α)) y el inf a 10⁻⁹ en 7 pares, incluidos α = 0 y β = 1.
  - El h óptimo salta exactamente en y_α.
- **Teorema 5 (DFRA con media y segundo momento): correcto.**
  - Los cuatro regímenes, los umbrales q_α y q_β y el certificado KKT son correctos.
  - La cuasi-convexidad vale porque ψ′ = ce^{−c}B, con B monótona por tramos.
  - η > 0 y hay unicidad.
  - Mi programa reproduce los 4 regímenes a 10⁻⁶ en 4 pares.
  - La consistencia con DFR vale: sup DFRA ≥ sup DFR e inf DFRA ≤ inf DFR, en 6 pares × 9 valores de m₂.
- **Novedad.** Conseguí el artículo de Sengupta (1994) por el repositorio del ISI (dspace.isical.ac.in, handle 10263/4361).
  - Su Tabla 2 da la cota DFRA F̄(x) ≤ δ_x, con δ_x + ∫_1^∞ r y^{r−1} δ_x^y dy = μ_r/x^r. El caso r = 1 es δ(1 − 1/ln δ) = μ/x.
  - El extremo de Sengupta es el mismo rayo con átomo y hueco: Λ = ax en [0,x) y Λ = ay después.
  - Comprobé que el límite VaR de la §3.7, y_α/((1−α)(1+y_α)), es exactamente esa cota invertida. **El caso VaR es clásico.**
  - Sengupta trata un solo momento por vez (cualquier r) y sólo cotas de F̄. No trata RVaR ni dos momentos a la vez. Por eso los Teoremas 4 (RVaR con 0 < α < β < 1) y 5 no aparecen ahí.
  - En la búsqueda abierta, el abstract y los papers que lo citan, no encontré otra fuente que los dé.

Hay una precisión menor: la l. 77 de la §2 conserva el viejo esbozo de DFRA ("estaría generado por y·1{y ≥ c}"). La §3.7 lo reemplaza, pero conviene tacharlo o remitir a la §3.7.

## (1) Correcciones de la revisión 3 — **aplicadas**

| Corrección de `revision_3.md` | Estado |
|---|---|
| §3.3, l. 255: α = 0 | Corregido (l. 257, tachado con la explicación) |
| §3.3(b): D₋′ = −r′ | Corregido (l. 238). En la nota, l. 152 |
| §3.4: "tal cual" | Corregido (l. 266–270): mismos valores y regímenes, con la excepción del régimen 1 explicada |
| §3.4: inf de TVaR con α = 0 | Corregido (l. 271) |
| §3.4: "para el sup de TVaR" (Thm 4.4) | Corregido (l. 288) y nota l. 175 |
| Nota, abstract con κ < 1 y max(2, ·) | Corregido: "With second moment m₂ and κ > 1 …", "If κ ≤ 1 it equals κ for every m₂" y max(2, 2e^{κ−2}) |
| Nota: "solved" → "reduced" | Corregido |
| Nota: recuadro "two rounds" | Corregido: "Each result passed one round …", con el detalle por resultado |
| Nota l. 101: "or g = y (κ ≤ 1)" | Corregido |
| Nota l. 153, 166, 177: (c) numérico, α = 0 abierto | Corregido. (c) es teorema con la prueba de la §3.6, y α = 0 está incluido |
| Nota l. 170: "verbatim" e inf no alcanzado | Corregido: régimen 1 aparte, y α > 0 |
| Nota l. 55: Barlow–Marshall | Suavizado a "the usual one in reliability theory". Es aceptable |

**Abstract y recuadro frente a lo demostrado.**
- El abstract enuncia sólo resultados demostrados y revisados: Teoremas 1–3, para β < 1.
- "below that threshold it has the mirror structure, also in closed form or through a scalar equation" es exacto, por el Teorema 3(c) y la §3.6.
- El recuadro no menciona DFRA, y es coherente que no lo haga porque la nota no lo incluye.
- Si se agregan los Teoremas 4 y 5, hay que actualizar el abstract, la l. 47 ("Other ageing notions are not treated"), la l. 177 ("in progress") y el recuadro.

## (2) §3.7: Teorema 4 (DFRA con media)

| Afirmación | Veredicto |
|---|---|
| **Convención DFRA** (l. 342): Λ(x)/x no creciente en x > 0, con átomo en 0 y huecos admitidos | **Correcta y estándar.** La fuente no define DFRA: sólo define IFR y DFR con densidad (Def. 2.1). La definición coincide con la de Barlow–Proschan y con la de Sengupta (1994, §1), que trabaja con Λ_F(0−) = 0 y valores en [0,∞) ∪ {∞}, lo que admite un átomo en 0. Su extremo DFRA (Tabla 1, por simetría) es Λ = ax en [0,x) y ay después, que es el rayo k_x reescalado: un átomo en 0 y un hueco. Prohibir saltos de Λ en x > 0 equivale a prohibir átomos en x > 0, y es correcto. |
| **Lema A**, DFRA ⟺ g/y no decreciente (l. 344–358) | **Correcto.** En (⇒), Λ(x′) < y₁ es estricto porque g es continua por izquierda. El paso al límite x′ ↑ x₁ da Λ(x) ≤ xy₁/x₁ para x > x₁, y en x = x₁ vale por monotonía. De ahí g(y₂) ≥ x₁y₂/y₁. En (⇐) se puede tomar directamente y″ = Y₂, porque {g ≤ x₂} = [0, Y₂]. Numérico: 20 mezclas al azar de rayos dan Λ(x)/x no creciente, calculada desde la supervivencia; g = min(y,1) + (y−2)_+, con g/y no monótona, viola DFRA. |
| **Cono generado por k_c** (l. 360–364) | **Correcto.** h = g/y es no decreciente, ≥ 0 y continua por izquierda, así que h(y) = μ([0,y)), y g = ∫k_c dμ. Los k_c son los rayos extremos. El cono es cerrado por convergencia puntual, porque monotonía y signo pasan al límite, y la clase DFRA es cerrada débilmente. Para el sup y el inf con sólo la media no hace falta compacidad: el valor es sup/inf de s(c), y los extremos se dan explícitamente. |
| E k_c = (1+c)e^{−c}; S(c) por tramos | **Correcto** (cuadratura, error 4·10⁻¹⁶). |
| **sup = κ/((1−α)(1+y_α)) = s(y_α)** | **Correcto.** s(c) = κe^c/(1+c) es creciente en [0, y_α]. En [y_α, y_β), e^c/(1+c) crece, así que s decrece. s es continua en y_α. LP: coincide a 10⁻⁹ en (0,3; 0,6), (0,5; 0,9), (0,9; 0,99) y (0,95; 0,975), y el h óptimo salta en y = y_α. |
| Alcance: sólo la ley αδ₀ + (1−α)·ley de (y_α+E)/((1−α)(1+y_α)) si α > 0 y β < 1 | **Correcto.** El máximo de s es único, y π = δ_{y_α} da exactamente esa ley. Con densidad no se alcanza, porque k_{y_α} salta; la aproximación g_ε es correcta. |
| α = 0: sup κ con Exp(1) | **Correcto** (LP (0; 0,5): 0,30685282). |
| β = 1: sup = 1/(1−α) | **Correcto, pero no único**, porque s es constante = 1/(1−α) en [y_α, ∞). El LP elige otro salto (en y = 6,69 con α = 0,5), con el mismo valor. El texto sólo afirma unicidad para β < 1, así que está bien. |
| **inf** = 0 (β < 1), 1 + y_α (β = 1) | **Correcto.** Con β = 1, s ≥ κ = 1 + y_α en [0, y_α] con igualdad sólo en 0, y s = e^{y_α} ≥ 1 + y_α después. LP exacto. |
| Corolario sobre distorsiones | **Correcto**, por la linealidad de ρ en g sobre el cono (aditividad comonótona). |
| Límite VaR y_α/((1−α)(1+y_α)), no alcanzado | **Correcto, y clásico.** Es la cota DFRA de Sengupta con r = 1 invertida: con δ = 1−α, δ(1 − 1/ln δ) = 1/x da exactamente ese x (comprobado). Hay que quitar "No lo verifiqué contra el artículo" (l. 384) y citar Tabla 2 de Sengupta (1994). |

## (3) §3.8: Teorema 5 (DFRA con media y segundo momento)

| Afirmación | Veredicto |
|---|---|
| E[Yk̃_c] = (c²+2c+2)/(1+c); E k̃_c² = q(c) = (c²+2c+2)e^c/(1+c)² | **Correcto** (sympy). |
| Q_c(u) = 2 + u·2c²/(1+c) + u²E(k̃−Y)², creciente en [0,1], Q_c(1) = q(c) | **Correcto** (sympy). Q_c′(0) = 2c²/(1+c) ≥ 0 y Q_c es convexa. |
| q creciente | **Correcto.** (ln q)′ = (c³+3c²+4c)/((c²+2c+2)(1+c)) > 0. El texto lo usa en "Umbrales" sin probarlo; conviene agregar esta línea. |
| q_β < 2/(1−β) | **Correcto**: equivale a c² + 2c > 0. |
| **ψ′ = ce^{−c}B(c)**, con B = λ + 2ηg*(c) − 1_{(a,b′)}/(β−α) | **Correcto.** d/dc E k_c = −ce^{−c}, d/dc E[k_c g*] = −c g*(c)e^{−c} y S′ = −ce^{−c}/(β−α) en (a,b′). |
| B no decreciente en [0,a) y en [a,∞) | **Correcto.** En a el indicador baja B en 1/(β−α), y g* sube en θ₁a. Las dos cosas ocurren en el borde, así que no afectan la monotonía dentro de cada tramo. En b′ el indicador sube B. Como ce^{−c} > 0, ψ′ cambia de signo a lo sumo de − a +, así que ψ es cuasi-convexa en cada tramo. Con ψ(0) = ψ(a) = 0 y ψ → 0 en ∞, ψ ≤ 0. |
| Multiplicadores del sup: λe₁ = −2ηθ₀(2 − T(a)) y κ = 2η[θ₀a²e^{−a}/e₁ + θ₁T(a)] | **Correcto** (sympy, resolviendo los dos contactos). 2 − T(a) = 2e^{−a}(e^a − 1 − a − a²/2) > 0, así que **η > 0** y λ < 0. |
| Multiplicadores del inf: λ = 2ηT(b′)(θ₀+θ₁)/e₁′ y κ = 2η[θ₀(T/e₁′ − 2) + θ₁T(1/e₁′ − 1)] | **Correcto** (sympy). T/e₁′ = (b′²+2b′+2)/(1+b′) > 2 y e₁′ < 1, así que **η > 0**. |
| B₋ no creciente en [0,b′] y en [b′,∞), así que ψ₋ es cuasi-cóncava y ψ₋ ≥ 0 | **Correcto.** |
| Suficiencia y **unicidad** | **Correctas.** Es la cadena de Cauchy–Schwarz con η > 0, como en los pasos 8 y 10. E g*² = m₂ por la elección de u. |
| **Los cuatro regímenes**: sup (mezcla en y_α si m₂ ≤ q_α; s_α si m₂ ≥ q_α) e inf (mezcla en y_β si m₂ ≤ q_β; 0 si m₂ ≥ q_β) | **Correctos.** Mi programa en h coincide a 10⁻⁶ en (0,3; 0,6), (0,5; 0,9), (0,8; 0,95) y (0,9; 0,99), con m₂ en los cuatro regímenes. Hay convergencia: la cota del corte coincide con el valor factible. |
| Sup con "=" no alcanzado si m₂ > q_α; inf 0 alcanzado con un solo rayo k̃_C, q(C) = m₂, C ≥ y_β | **Correcto.** El maximizador de sólo media es único con m₂ = q_α. Mezclar con un rayo lejano reescala RVaR hacia abajo. q es creciente y continua. |
| **Certificados por cuadratura** | En 3 pares, con E[k_c g*] integrado y λ, η obtenidos de los contactos: η > 0, max ψ ≤ 0 (sup), min ψ₋ ≥ −10⁻¹⁶ (inf), y RVaR(g*) = λ ± 2ηm₂ a 10⁻⁸. |
| **Consistencia con DFR** | **Correcta**, porque DFR ⊂ DFRA en la misma convención. sup DFRA − sup DFR ≥ 8,4·10⁻³ e inf DFR − inf DFRA ≥ 0 en 6 pares × 9 valores de m₂ ∈ [2,05; 200], con las fórmulas de los Teoremas 2 y 3. Ejemplo (0,9; 0,99), m₂ = 4: sup 5,35839 contra 4,74637, e inf 2,70784 contra 2,79112. Coincide con lo que reporta PRUEBA (l. 451). |
| Hipótesis 0 < α | **Correcta y necesaria para el enunciado.** Con α = 0, s_α = κ y el sup es κ para todo m₂ (Exp(1)). Conviene decirlo en una línea. |
| "Lectura" (l. 453–457): forma cerrada por la cuasi-convexidad de los rayos con salto | **Correcto como explicación.** Con DFRA el quiebre queda fijo en y_α (o en y_β) para todo m₂, y por eso no hay régimen mixto como en DFR. |

## (4) Novedad: Sengupta (1994)

**Fuente.** D. Sengupta, "Another look at the moment bounds on reliability", J. Appl. Prob. 31 (1994) 777–787. El texto completo está en el repositorio del ISI (handle 10263/4361; PDF escaneado, que leí completo).

**Qué contiene.**
- Cotas superiores e inferiores de F̄(x) para IFR, IFRA, NBU, DFR, DFRA y NWU, con un momento conocido de orden r (Tabla 2), y relativas a una ley G conocida (Tabla 3).
- Para DFRA: F̄(x) ≤ δ_x, con δ_x + ∫_1^∞ r y^{r−1}δ_x^y dy = μ_r/x^r, y F̄ ≥ 0. Su Remark 3 dice que esta cota no estaba documentada antes salvo los casos IFR/IFRA inferiores.
- El método es el mismo que el de la §3.7: rayos extremos de la clase de tasas acumuladas.

**Qué es clásico y qué no.**
- **Clásico:** el caso VaR de la §3.7 (cota de F̄ invertida), la representación por la tasa acumulada y los extremos con átomo y hueco.
- **No está en Sengupta:**
  - RVaR con 0 < α < β < 1: sus cotas son puntuales en x, y la integral de cuantiles no se reduce a ellas;
  - dos momentos a la vez (Teorema 5): sólo trata un momento r por vez.
- **Recomendación.** Citar Sengupta (1994) en la §3.7 y en la nota, como fuente del caso VaR y de la técnica para DFRA, y presentar como nuevas sólo las formas cerradas de RVaR (Teorema 4 con 0 < α < β < 1, y Teorema 5).
  - En PRUEBA l. 390, cambiar "muy probablemente" por "es": verificado.

## Observaciones

- **O1 (l. 384 y 390).** Reemplazar "No lo verifiqué" y "muy probablemente" por la cita verificada (Sengupta 1994, Tabla 2, DFRA, r = 1).
- **O2 (l. 444–447).** Agregar la prueba de que q es creciente: (ln q)′ = (c³+3c²+4c)/((c²+2c+2)(1+c)).
- **O3 (l. 406).** Decir qué pasa con α = 0 (sup = κ para todo m₂).
- **O4 (l. 77).** Tachar el esbozo viejo de DFRA de la §2 o remitir a la §3.7.
- **O5 (nota).** Si se incorporan los Teoremas 4 y 5:
  - actualizar el abstract, la l. 47, la l. 177 y el recuadro;
  - citar a Sengupta;
  - aclarar que la convención DFRA admite un átomo en 0 y huecos, como en Sengupta.

## Veredicto global

| Parte | Veredicto |
|---|---|
| Correcciones de la revisión 3 | Aplicadas |
| Teorema 4 (Lema A, cono, sup, inf, alcance) | Correcto [D], con verificación numérica independiente exacta |
| Teorema 5 (cuatro regímenes, q, certificado, η > 0, unicidad) | Correcto [D], con verificación numérica independiente a 10⁻⁶ |
| Consistencia con DFR | Verificada |
| Novedad | El caso VaR es clásico (Sengupta 1994). Las formas cerradas de RVaR bajo DFRA, con media sola y con dos momentos, no aparecen en esa fuente ni en la búsqueda abierta. |
