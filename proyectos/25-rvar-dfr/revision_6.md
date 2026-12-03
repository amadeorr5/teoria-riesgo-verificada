# Revisión 6 — Proyecto 25, PRUEBA §3.10 (NWU con sólo la media), commit 1e20e5a

**Fecha:** 2026-12-03
**Trabajo de:** Amadeo Rodríguez Ribas (FCE-UBA, ORCID 0009-0006-9363-9605). Esta revisión independiente la hizo un agente de IA con código propio. Se usó un solo proceso de CPU.
**Script:** `experimentos/revision_6.py`. **Salida:** `experimentos/revision_6_salida.txt`, con **56 de 56 chequeos OK**.
**Alcance:** PRUEBA.md líneas 550–604, `nota/main.tex:239` y `:245`, y `apunte/apunte_rvar_dfr.tex:280` y `:292`.

## Veredicto global

**ACEPTADA, con 5 observaciones de redacción y una de presentación. Ninguna afecta a la conclusión.** La conjetura sup_NWU = sup_DFRA es falsa, y eso está demostrado [D]:
- de forma elemental, por la ley geométrica, en los cuatro pares de la tabla;
- por la familia rampa–meseta en (0,9; 0,99), donde recalculé el valor de forma independiente: 9,2646399290866544… > 9,2253256740.

La refutación tampoco depende de la convención sobre el átomo en 0 ni de que la ley sea reticular. El valor α/(1−α) se aproxima también con leyes NWU que tienen densidad y cumplen P(X>0) = 1.

## (1) Ley geométrica, Proposición 7 (PRUEBA:554–566)

**1a. La representación es correcta.** P(⌊Y/a⌋ ≥ k) = e^{−ka} = q^k. Por lo tanto X = s⌊Y/a⌋ con s = α/(1−α) = (1−q)/q (chequeo G1).
- *Observación O5 (menor).* PRUEBA:555, la nota (:239) y el apunte (:280) escriben "g(y) = ⌊y/y_α⌋" sin la escala s.
- La g de X es s⌊y/a⌋. Como la versión continua por izquierda es s(⌈y/a⌉−1), la ley es la misma.
- Conviene agregar el factor, o escribir "salvo escala".

**1b. Es NWU según la definición estándar.**
- ⌊u+v⌋ ≥ ⌊u⌋+⌊v⌋, así que g es superaditiva. Por la equivalencia de la revisión 5 (Λ subaditiva ⟺ g superaditiva), la ley es NWU.
- También lo verifiqué de forma directa: F̄(x+y) ≥ F̄(x)F̄(y) con F̄(x) = q^{⌊x⌋+1} en la escala de K. La desigualdad ⌊x+y⌋+1 ≤ ⌊x⌋+⌊y⌋+2 de PRUEBA:555 es correcta (chequeos G3 y G3′).
- **Veredicto: correcto.**

**1c. Media 1.** E K = Σ_{k≥1} q^k = q/(1−q), así que E X = 1 (sympy y suma directa; chequeos G2 y G5). **Veredicto: correcto.**

**1d. RVaR = α/(1−α) si b ≤ 2a.**
- K = 1 exactamente cuando Y ∈ [a, 2a), es decir, cuando u ∈ [α, 1−(1−α)²).
- Con cuadratura obtuve RVaR = 4, 9, 19 y 99 a 10⁻⁹ (chequeo G5).
- **Veredicto: correcto.**

**1e. Comparación con DFRA.**
- Con sympy: α/(1−α) − sup_DFRA = (δ − (1−α)(1+a))/((1−α)(1+a)). Por lo tanto la equivalencia "α/(1−α) > sup_DFRA ⟺ δ > (1−α)(1+y_α)" es exacta (chequeo G6).
- La tabla de PRUEBA:559–564 coincide en las cuatro filas con mi cálculo, a las 4 cifras publicadas. Las columnas son sup_DFRA, geométrica y sup_NWUE (chequeo G5):

| (α, β) | b/a | sup_DFRA | geom. | sup_NWUE | δ | (1−α)(1+y_α) |
|---|---|---|---|---|---|---|
| (0,8; 0,9) | 1,431 | 3,6718 | 4 | 4,3069 | 0,6931 | 0,5219 |
| (0,9; 0,95) | 1,301 | 7,9012 | 9 | 9,3069 | 0,6931 | 0,3303 |
| (0,95; 0,99) | 1,537 | 17,9861 | 19 | 19,5976 | 0,4024 | 0,1998 |
| (0,99; 0,999) | 1,500 | 95,4356 | 99 | 99,7442 | 0,2558 | 0,0561 |

- **Veredicto: correcto.**

**1f. La geométrica queda ≤ sup_NWUE.**
- α/(1−α) ≤ 1/(1−α) − δ ⟺ δ ≤ 1.
- δ < 1 siempre. Con u = 1−α y v = 1−β, δ = v·ln(u/v)/(u−v) < 1 porque ln x < x−1. Además δ es estrictamente decreciente en β (chequeo G7a, en 120 × 400 puntos).
- Esto es coherente con NWU ⊂ NWUE.
- **Veredicto: correcto.**

**1g. "No es DFRA" (PRUEBA:555): la conclusión es correcta, pero el motivo que se da es incorrecto (O1).**
- El texto dice: "una ley reticular tiene Λ(x)/x → ∞ en 0⁺".
- Eso no distingue nada. La convención de la §3.7 (PRUEBA:85) admite Λ(0+) > 0, y la ley extrema de DFRA del Teorema 4 tiene átomo α en 0. Esa ley tiene Λ(0+) = y_α, así que también cumple Λ(x)/x → ∞ (chequeo G4a).
- El motivo correcto es otro:
  - Λ salta hacia arriba, de a a 2a, en x = s. La §3.7 lo prohíbe explícitamente en x > 0.
  - Equivalentemente, por el Lema A, g(y)/y = s/y es decreciente en [a, 2a) (chequeos G4b y G4c).
- **Corrección sugerida:** "No es DFRA: Λ salta hacia arriba en x = s (equivalentemente, g/y decrece en [a, 2a))".

**1h. Convención: átomo en 0 y ley reticular.**
- La geométrica tiene átomo P(K=0) = α en 0, la misma masa y la misma convención que las leyes extremas de DFRA (§3.7) y de NWUE (§3.9). PRUEBA:552 lo declara explícitamente.
- La clase NWU, definida por Λ subaditiva (o por F̄(x+y) ≥ F̄(x)F̄(y)), no exige densidad. Las leyes reticulares están adentro, así que todo es coherente con la clase tal como la define la nota.
- **Robustez (chequeos G8 y G8′).** La refutación no depende de la convención:
  - *Sin átomo en 0.* g_ε = s⌊y/a⌋ + εy es superaditiva, porque es suma de una superaditiva y una lineal, y cumple P(X>0) = 1. Con ε = 10⁻⁴ da 8,99936 y 3,99979, que tienden a 9 y 4.
  - *Con densidad.* g = max_j j·min(y/j − a, t)_+ + εy, que es la familia con c = 0, es continua y estrictamente creciente, con pendiente ≥ ε, así que tiene densidad. En (0,9; 0,95) da 8,9648 con t = 10⁻² y 8,9964 con t = 10⁻³; sin ε, 8,99965 con t = 10⁻⁴. Tiende a 9 > 7,901.
  - Por lo tanto sup_NWU > sup_DFRA también si se exige densidad y P(X>0) = 1. Lo único que cambia es que el valor ya no se alcanza.
- *Sugerencia (O6, presentación):* agregar una línea con esto a PRUEBA:556 y a la nota. Cierra la objeción más previsible de un referí.
- **Veredicto: compatible con la clase; la conclusión es robusta.**

**1i. Observación O2: la hipótesis "b ≤ 2a" sobra donde aparece junto a la condición sobre δ.**
- En b = 2a, δ = (1−α)a/α. Entonces δ − (1−α)(1+a) = (1−α)(a/α − 1 − a) < 0, porque a < α/(1−α), es decir, −ln q < (1−q)/q (chequeo G7c).
- Como δ decrece en β, la condición δ > (1−α)(1+y_α) **implica b < 2a estricto**. Se verificó en una grilla de 48 000 pares (chequeo G7b).
- Consecuencias:
  - En C1 (PRUEBA:602), "b ≤ 2a" es redundante.
  - En b = 2a exacto, la geométrica nunca le gana a DFRA. Por ejemplo, en (0,9; 0,99) y (0,8; 0,96) se necesita la familia.
  - PRUEBA:568 dice "Hay pares con b ≥ 2a donde la geométrica no alcanza", pero la tabla siguiente incluye (0,7; 0,9), con b/a = 1,91 < 2. Conviene decir "pares con δ ≤ (1−α)(1+y_α)".
- *Sugerencia:* enunciar la Proposición 7 como "si δ > (1−α)(1+y_α) (lo que fuerza b < 2a)".

**1j. Observación O3: la explicación de por qué exp13 no vio la geométrica es incompleta (PRUEBA:566).**
- Los 4 pares del LP NWU de exp13 son (0,5; 0,9), (0,9; 0,99), (0,3; 0,7) y (0,1; 0,5) (`exp13_nwue_dmrl.py:265`). Todos tienen b ≥ 2a, así que en ninguno la geométrica supera a DFRA.
- Además, una g lineal a trozos con paso 0,06 aproxima escalones con rampas empinadas.
- El motivo principal es la elección de los pares, no la falta de escalones. Sugiero decirlo así.

## (2) Familia rampa–meseta (PRUEBA:568–583)

**2a. Superaditividad [D].**
- ψ(y) = min(c + y − a, c + t) es cóncava y no decreciente en [a, ∞), y ψ(a) = c ≥ 0.
- Por Jensen, jψ(y/j) es el máximo de Σψ(y_i) sobre las particiones de y en j trozos ≥ a. Así g es el sup sobre particiones con trozos ≥ a, y los trozos < a no aportan, porque ψ es no decreciente y conviene fundirlos.
- La concatenación de particiones da la superaditividad. El argumento de PRUEBA:569 es correcto, pero **omite el paso de Jensen**: sin la concavidad de ψ, el máximo sobre trozos iguales no es el máximo sobre particiones. Sugiero agregar "(ψ cóncava, así que los trozos iguales son óptimos)".
- Numéricamente:
  - superaditividad en 10⁵ pares al azar, con mínimo −1,1·10⁻¹⁴ (P1a);
  - ninguna partición al azar supera jψ(y/j), con exceso máximo de 3,6·10⁻¹⁵ (P1b);
  - monotonía (P1c).
- **Veredicto: correcto.**

**2b. Valor en (0,9; 0,99) con c = 1,06177103 y t = 1,31986643.** Usé mi propio integrador exacto por tramos con mpmath a 40 dígitos. Los quiebres son ja, j(a+t) y todos los cruces entre rectas de distintos j; cada recta se reconstruye en puntos interiores. Obtuve:
- RVaR(g) = 1,72937366487642986…
- media = 0,18666388312048717…
- cota de la cola más allá de y = 80: ≤ 1,5·10⁻³³
- **RVaR/media = 9,26463992908665…**, contra sup_DFRA = 9,2253256740. El exceso es 0,0393143 (P2a).

Controles independientes del integrador:
- quad por tramos: 9,2646399291 (P2b);
- suma de Riemann: 9,26458 (P2c).

Media 1 tras normalizar. **Veredicto: correcto, como cota inferior rigurosa.**

**2c. Optimización de la familia y tabla de PRUEBA:573–581.**
- La reoptimicé con Nelder–Mead desde 4 arranques más el rayo DFRA, y reproduje las 7 filas a 2·10⁻⁶ (P3). Los óptimos (c/a, t/a) coinciden.
- En las filas "= DFRA", el rayo k_a (c = a, t → ∞) da sup_DFRA exacto, y el óptimo de la familia es c = a con t indiferente desde cierto valor.
- En (0,8; 0,9), (0,9; 0,95) y (0,95; 0,99), el máximo de la familia es exactamente α/(1−α), con t → 0 (P3′). Esto confirma "t → 0 da la geométrica".
- **Veredicto: correcto.**

**2d. Observación O4 (redacción, PRUEBA:583).**
- El texto dice: "el verdadero es mayor (3,9·10⁻²)".
- El sup no se conoce: 3,9·10⁻² es una cota inferior del exceso.
- Sugiero "el exceso real es al menos 3,9·10⁻²".

## (3) Cotas por LP (PRUEBA:585–599)

**3a. Validez de (U).**
- Si g es superaditiva y no decreciente con g(0) = 0, entonces L_i = g(ih) es superaditiva y no decreciente en la grilla.
- En la celda i, g ≤ L_{i+1}, que acota el RVaR por arriba, y g ≥ L_i, que acota la media por abajo. Más allá de Kh, g ≥ L_K.
- La restricción Σ m_i L_i + e^{−Kh} L_K ≤ 1 es por lo tanto una relajación válida, y Kh = 5a ≥ b en los pares usados. **Veredicto: válida.** Lo único que queda fuera es la tolerancia de HiGHS.

**3b. Validez de (F).**
- La caracterización es correcta: ⌊(x+y)/h⌋ ∈ {i+j, i+j+1}, así que una escalonada es superaditiva si y sólo si G es superaditiva en la grilla y no decreciente, con G₀ = 0.
- La envolvente mínima G_n = max_{i+j=n}(G_i+G_j) da superaditividad y monotonía (G_n ≥ G_{n−1} + G_1).
- La cota de la cola G_n ≤ n·max_k G_k/k vale porque toda partición se arma con trozos ≤ K. Entonces E[g 1{Y>Y₃}] ≤ (s/h)(Y₃+1)e^{−Y₃}, y val/(media + cola) es el RVaR/media de una ley NWU concreta, es decir, una cota inferior.
- **Veredicto: válida.**

**3c. Reproducción con mi LP.** Escribí mi propio LP, con extensión hasta 4K en lugar de 3K y un chequeo de superaditividad de la G extendida. Reproduje las 5 corridas que pude repetir a 10⁻³ (chequeo L):

| (α,β), N | (F) | (U) |
|---|---|---|
| (0,9; 0,99), 20 | 9,244292 | 10,420868 |
| (0,9; 0,99), 40 | 9,254375 | 9,825397 |
| (0,9; 0,95), 20 | 9,000000 | 10,220829 |
| (0,5; 0,9), 10 | 1,515028 | 1,645096 |
| (0,5; 0,9), 20 | 1,519878 | 1,584007 |

- No repetí N = 60.
- La cota 9,635 y la forma del óptimo con N = 60 las tomé del `.npy` guardado. Ese archivo da 0 hasta i = 60 = a/h, un salto, una rampa de incremento constante 0,20091 por celda, y una meseta en i = 95…121 (hasta 2a + h). Es exactamente la forma rampa–meseta descrita en PRUEBA:599 (chequeo X).

**3d. Afirmaciones derivadas.**
- "En (0,9; 0,99) el sup está en [9,2646; 9,635], por debajo de sup_NWUE = 9,7442": correcto.
- "En (0,9; 0,95) está en [9; 9,307]": correcto, porque la cota superior viene de NWU ⊂ NWUE.
- "En (0,5; 0,9) el LP es compatible con sup_NWU = sup_DFRA": correcto, porque 1,5199 ≤ 1,5247 ≤ 1,584.
- "Baja como O(h)": los excesos sobre 9,2646 son 2,46, 1,16, 0,56 y 0,37 para N = 10, 20, 40 y 60, consistentes con O(h).
- La nota (:239) redondea la cota a 9,64, hacia arriba, así que sigue siendo una cota válida.
- **Veredicto: correcto.**

**3e. "Dónde la familia vale DFRA".**
- En (0,5; 0,75), (0,5; 0,9), (0,3; 0,7) y (0,9; 0,999), mi optimización tampoco supera a DFRA (P3).
- Esto es [N] sobre la familia, no sobre NWU. PRUEBA lo presenta así, dentro de C2. **Veredicto: correcto como [N].**

## (4) Conjeturas C1 y C2 (PRUEBA:601–604)

- Las dos están rotuladas **[C] (sin probar)**, y la última línea lo repite. El encabezado de la §3.10 dice "sup exacto abierto [N, C]". **Veredicto: correctamente rotuladas.**
- C1: aplica O2 (la hipótesis b ≤ 2a sobra). El apoyo citado (t → 0 en los pares de ese tipo) lo reproduje en P3′.
- C2: hice un test propio, más allá de lo pedido (P4), con una familia ampliada: arranque d libre en lugar de a, y ψ con tres tramos (rampa, segunda pendiente, meseta). En 4 pares **no supera** a la rampa–meseta: 9,264455 contra 9,264640, porque el optimizador local no llega al subcaso de la familia, y empata en los otros tres. Es apoyo débil, no una prueba.
- El estado de C2 sigue siendo [C].

## (5) Frases nuevas de la nota y del apunte

- **nota/main.tex:239.**
  - Correctas: la clase es exactamente la de las g superaditivas; el sup puede superar al de DFRA; la geométrica es NWU y no es DFRA; RVaR = α/(1−α) si β ≤ 1−(1−α)²; la equivalencia con δ; 9 > 7,901; la fórmula de la familia; 9,2646 > 9,2253; y la cota 9,64.
  - Observaciones: falta la escala (O5); "not yet reviewed" puede pasar a "reviewed in round 6"; y conviene agregar la frase de robustez (O6).
  - La sección Methods (:248) no menciona los chequeos de NWU. Es opcional.
- **nota/main.tex:245:** "it exceeds the DFRA value for some (α,β)". Correcta.
- **apunte:280:** correcta, salvo por O5, la escala.
- **apunte:292:** correcta. Detalle tipográfico: empieza con minúscula ("el sup exacto…"), igual que antes en el entorno `problema`.
- El README (líneas del commit) es consistente con la §3.10.

## Lista de observaciones

| # | Lugar | Tipo | Texto |
|---|---|---|---|
| O1 | PRUEBA:555 | motivo incorrecto, conclusión correcta | "No es DFRA" no se sigue de Λ(x)/x → ∞ en 0⁺, porque la ley extrema DFRA también lo cumple. El motivo es el salto de Λ en x = s, o que g/y decrece en [a, 2a) |
| O2 | PRUEBA:556–557, :568, :602 | redundancia e inexactitud | δ > (1−α)(1+y_α) ⟹ b < 2a. "b ≤ 2a" sobra en C1. En b = 2a la geométrica nunca gana. "b ≥ 2a" en :568 no describe la tabla, que incluye b/a = 1,91 |
| O3 | PRUEBA:566 | explicación incompleta | exp13 no probó ningún par con b < 2a |
| O4 | PRUEBA:583 | redacción | "al menos 3,9·10⁻²", no "el verdadero es" |
| O5 | PRUEBA:555, nota:239, apunte:280 | falta escala | g = (α/(1−α))⌊y/y_α⌋ |
| O6 | PRUEBA:552–556, nota:239 | presentación | Agregar que el valor se aproxima con densidad y P(X>0) = 1 (g_ε = s⌊y/a⌋ + εy; familia con c = 0) |
| — | PRUEBA:569 | completar | Mencionar Jensen (ψ cóncava) en la prueba de superaditividad |

**Estado sugerido para la §3.10:** "la conjetura sup_NWU = sup_DFRA es falsa [D] revisado (revisión 6)". El sup exacto sigue abierto, con C1 y C2 en [C].
