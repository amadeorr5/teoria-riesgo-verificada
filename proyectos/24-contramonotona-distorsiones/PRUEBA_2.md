# Proyecto 24: pruebas, segunda parte

Marcas: **[D]** demostrado acá; **[N]** verificado numéricamente; **[C]** conjetura o esbozo sin cerrar.
Notación y resultados de `PRUEBA.md` (Teoremas 1–3). Lo escribió Amadeo Rodríguez Ribas (FCE-UBA, ORCID 0009-0006-9363-9605); la IA se usó para explorar, probar ideas numéricamente y redactar.

Todo es para n = 2: por el Teorema 2, el caso n ≥ 3 se reduce a pares. Se escribe P(X) := min_π C(π) (Teorema 3) para X discreta, y V(μ) para la versión con ley μ general (§2).

## Resumen

1. **Condiciones para □⁻ = min(J, S).**
   - Que h_1 y h_2 se crucen una sola vez **no alcanza**: hay un contraejemplo exacto con K = 4 y h_1, h_2 de dos tramos cada una (Prop. 1.2).
   - "Una es una transformación cóncava de la otra" es el caso trivial: implica h_2 ≥ h_1, así que □⁻ = ρ_{h_1}.
   - Lo que sí vale [D]: K ≤ 3, o h_1 y h_2 ordenadas.
2. **X no discreta.**
   - [D] □⁻(X) ≥ V(μ) ≥ inf_s P(X_{N,s}) − 1/N para todo N (valores discretizados).
   - [D] Igualdad □⁻(X) = V(μ) si hay una uniforme independiente de X.
   - [C, esbozo] Igualdad en general si los órdenes óptimos discretos tienen pocos extremos (o(N)), y entonces □⁻(X) = lím_N inf_s P(X_{N,s}).
   - Que el ínfimo se alcance queda abierto.
3. **Estructura del mínimo sobre K! órdenes.**
   - [D] Programación dinámica exacta en O(2^K K²): el costo de cada paso depende sólo del par de átomos y de la masa del prefijo.
   - [N] En todos los casos en que se registró la forma (1.050 al azar con K = 4–12, más las 8 fallas de `exp07`, `exp08` y `exp10`), el orden óptimo tiene **a lo sumo 2 extremos interiores**: formas V o Λ (jackpot o scapegoat) y N o И.
   - [C] Conjetura: siempre es así.

## 1. Condiciones para □⁻ = min(J, S)

**Proposición 1.1 [D].** □⁻ = min(J, S) en cada uno de estos casos:
- (a) h_1 ≤ h_2 o h_2 ≤ h_1 en [0, 1]. Es el Cor. 1 de la fuente: □⁻ = ρ_{min h_i}, alcanzado por σ ≡ j, que es jackpot y scapegoat a la vez.
- (b) X tiene a lo sumo 3 átomos. Con K ≤ 3 toda permutación es monótona o tiene un solo extremo interior, o sea es una V o una Λ. Por el Teorema 3 y la correspondencia V ↔ jackpot, Λ ↔ scapegoat (`PRUEBA.md` §3), queda □⁻ = min(J, S).

**Sobre la condición "una es una transformación cóncava de la otra".** Si h_2 = φ∘h_1 con φ cóncava y creciente, φ(0) = 0 y φ(1) = 1, entonces φ(s) ≥ s y h_2 ≥ h_1. Es el caso (a). Si φ es convexa, h_2 ≤ h_1, también (a). La condición no agrega nada nuevo.

**Proposición 1.2 (un solo cruce no alcanza) [D, aritmética racional exacta].** Verificación en `experimentos/exp09_chequeo_exacto.py exp09_un_cruce_limpio.json 1000000`, salida en `exp09_salida_un_cruce_limpio.txt`.

Datos:
- h_1 lineal por tramos por (0,0), (2/5, 3/4), (1,1): pendientes 15/8 y 5/12;
- h_2 lineal por tramos por (0,0), (1/10, 3/10), (1,1): pendientes 3 y 7/9;
- **se cruzan exactamente una vez:** h_2 > h_1 en (0, c) y h_2 < h_1 en (c, 1). Por ejemplo, h_1(1/10) = 3/16 < 3/10 y h_1(2/5) = 3/4 > h_2(2/5) = 8/15. Dos funciones cóncavas de dos tramos se cruzan a lo sumo una vez;
- X con átomos 0, 10, 12, 35 y probabilidades 1/50, 2/5, 14/25, 1/50.

Resultado:
- El orden (0, 12, 10, 35) (forma N) da X_1 = (0, 12, 12, 37) y X_2 = (0, 0, −2, −2) en los átomos 0, 12, 10, 35. Es contramonótona.
- Costo 14621/1200 ≈ 12.1842. J = 44341/3600 ≈ 12.3169, S = 2983/240 ≈ 12.4292.
- **min(J, S) − costo = 239/1800 ≈ 0.133.** Es el mínimo sobre las 24 permutaciones.

**Numérico [N].**
- `exp08`: con h_i al azar (2 a 5 tramos) que se cruzan exactamente una vez, min_π C < min(J, S) en 1 de 600 casos (K = 5–8) y en 0 de 200 (K = 9–10). El caso de K = 7 se verificó exacto (`exp09_salida_semilla21_D1000.txt`, diferencia 4.3·10⁻²).
- `exp10`: con h_i de dos tramos que se cruzan, falla en 6 de 800 casos (K = 4–8). Todos los óptimos tienen forma N o И.

**Qué queda.**
- No encontré una condición no trivial sobre (h_1, h_2) sola que alcance.
- La cota por niveles (cada nivel cuesta ≥ (h_1 ∧ h_2)(P(X > y)), que da la cota ρ_{h_1∧h_2} de la fuente) no se alcanza cuando las h_i se cruzan. El anidamiento obliga a un compromiso entre niveles, y ese compromiso puede ser una N.
- [C] Pregunta: ¿alcanza alguna condición conjunta sobre (h_1, h_2, ley de X), por ejemplo masas p_k monótonas?

## 2. X no discreta

Sea μ la ley de X ∈ L^∞. Se define V(μ) := inf{C(q) : q de variación acotada en (0, 1), q_#Leb = μ}, con C(q) como en `PRUEBA.md` §3 (c).

**Forma por niveles de C [D].** Se usa la versión continua a derecha de q (la que determinan las medidas μ±; cambiar q en un conjunto nulo no cambia ni la ley ni C). Para casi todo y, B_y := {u : q(u) > y} es una unión de intervalos (componentes), finita para casi todo y por la coárea. Para un intervalo de B_y,
- sea L la masa de (0, u) hasta su extremo derecho, y R la masa desde su extremo izquierdo hasta 1;
- su costo es h_1(R) + h_2(L) − 1;
- c_y := la suma de esos costos sobre las componentes;
- entonces C(q) = a + ∫_a^∞ c_y dy para cualquier a ≤ ess inf q.

Se obtiene de §3 (c) contando cada subida que cruza y con peso h_1 (masa a la derecha) y cada bajada con −h̃_2 (masa a la derecha) = h_2(masa a la izquierda) − 1. Si una componente toca 0, su costo es h_2(L). Si toca 1, es h_1(R).

**Proposición 2.1 (cota inferior) [D].** □⁻(X) ≥ V(μ). Además, para cada N, V(μ) ≥ inf_{s ∈ [0, 1/N)} P(X_{N,s}) − 1/N, donde X_{N,s} = g_{N,s}(X) y g_{N,s}(x) = s + ⌊N(x − s)⌋/N.
*Prueba.*
- **Primera desigualdad.** Son los pasos (a)–(c) de la prueba del Teorema 3, que no usan que X sea discreta.
- **Discretización de q.** Sea q de variación acotada con ley μ. Para y ∈ [s + k/N, s + (k+1)/N) vale {g(q) > y} = {q ≥ s + (k+1)/N}. Por la forma por niveles,
  C(g∘q) = a′ + Σ_k (1/N) c_{s+(k+1)/N}(q).
  - {q ≥ c} y {q > c} difieren en un conjunto nulo salvo para una cantidad numerable de c, que se evitan.
- **Promedio en s.** Promediando en s uniforme en [0, 1/N), la suma de Riemann promedia a ∫ c_y dy. La base a′ difiere en a lo sumo 1/N. Entonces, para cada q, existe s = s(q), fuera de un conjunto nulo, con C(g_s∘q) ≤ C(q) + 1/N. El s depende de q.
- **Finitos saltos.** Por la fórmula de coárea, ∫ #(cruces de q por el nivel y) dy ≤ VT(q) < ∞. Así, para casi todo s, g_s∘q tiene finitos saltos.
- **Cierre.** Para casi todo s, g_s∘q es entonces una sucesión finita de bloques con ley discreta (g_s)_#μ. Por los pasos (d)–(e) de la prueba del Teorema 3, C(g_s∘q) ≥ P(X_{N,s}). Así, C(q) ≥ P(X_{N,s(q)}) − 1/N ≥ inf_s P(X_{N,s}) − 1/N, y se toma ínfimo sobre q. ∎

**Proposición 2.2 (igualdad con aleatorización) [D].** Si existe una uniforme independiente de X (X ∈ 𝒳^⊥ en la notación de la fuente), entonces □⁻(X) = V(μ). En particular, □⁻ depende sólo de la ley de X.
*Prueba.*
- Sea q de variación acotada con q_#Leb = μ, y sea κ(x, ·) la desintegración de Leb respecto de q (la ley de U dada q(U) = x).
- Con V uniforme independiente de X, se define U := G(X, V), donde G(x, ·) es la función cuantil de κ(x, ·). Es medible.
- U es uniforme, porque ∫ κ(x, ·) μ(dx) = Leb, y q(U) = X c.s.
- La asignación X_1 = q(0+) + μ⁺((0, U]), X_2 = X − X_1 es contramonótona y cuesta C(q). ∎

**Lema 2.3 (levantamiento) [C, esbozo; falta escribir los detalles].** Hipótesis: h_1 y h_2 continuas en 0, y μ sin átomos. Sea π un orden óptimo para X_{N,s} con e_N extremos interiores. Entonces hay q̃ con ley μ, realizable sin aleatorización extra, tal que
C(q̃) ≤ P(X_{N,s}) + (e_N + 2)/N + (esssup X − essinf X + 1) · ω(max_k μ(celda k)),
con ω(δ) = h_1(δ) + h_2(δ) → 0.

*Idea de la prueba.*
- **Construcción.** Se reemplaza cada bloque (celda k) por un arreglo monótono de μ restringida a la celda:
  - creciente en un tramo de subida, decreciente en uno de bajada, y cualquiera en un pico o un valle;
  - es realizable, con U función de X.
- **Comparación por niveles.** Para y dentro de la celda k, B_y(q̃) es B_hi (los bloques más altos) más un trozo del bloque k. Cuando el bloque está en un tramo monótono, el trozo está pegado a un vecino más alto: cambia R o L de una sola componente en λ ≤ μ(celda k), con costo ≤ h(λ) por nivel.
- **Picos y valles.** Crean o parten una componente, con costo ≤ 1 por nivel, en un ancho 1/N.
- **Suma.** Al sumar sobre celdas sale la cota.
- **A verificar.** Los átomos de μ (una celda con átomo no tiene masa chica) y los bordes.

**Corolario 2.4 [C, condicionado al Lema 2.3].** Supongamos que los órdenes óptimos discretos tienen e_N = o(N) extremos interiores; por ejemplo, ≤ 2, como en la Conjetura 3.2. Entonces, para μ sin átomos y h_i continuas en 0,
□⁻(X) = V(μ) = lím_N inf_s P(X_{N,s}).
Por la Prop. 2.1, □⁻ ≥ V ≥ inf_s P(X_{N,s}) − 1/N. Por el Lema 2.3, que vale para cada s con error uniforme en s, □⁻ ≤ inf_s P(X_{N,s}) + o(1). La Conjetura 3.2 cerraría así el caso general sin aleatorización.

**Alcance (attainment).** Abierto. La variación de q cerca de u = 0 y u = 1 es casi gratis cuando h_1(t) − h̃_2(t) → 0. Entonces no hay una cota uniforme de la variación total, y la compacidad no sale directamente.
- Si vale la Conjetura 3.2, las q candidatas tienen a lo sumo 3 tramos monótonos.
- Ahí sí hay compacidad: las q monótonas por tramos con 3 tramos y valores en [ess inf, ess sup] forman, vía Helly, un conjunto compacto en L¹. Faltaría ver la semicontinuidad de C [C].

## 3. Estructura del mínimo sobre K! órdenes

**Proposición 3.1 (programación dinámica exacta) [D].** En C(π), el costo del paso de π(j) a π(j+1) depende sólo del par (π(j), π(j+1)) y de T_j = 1 − masa({π(1), …, π(j)}). Por lo tanto
g(S ∪ {b}, b) = min_{a ∈ S} [ g(S, a) + paso(x_b − x_a, 1 − p(S)) ],  con g({b}, b) = x_b,
da P(X) = min_b g([K], b) en O(2^K K²) operaciones. Con K = 12 tarda segundos.
- Implementación: `exp07_dp_cruces.py`.
- Validación contra fuerza bruta: 40 casos con K = 3–7, máx |dif| = 1.1·10⁻¹⁴.

**Formas observadas [N].** Se cuenta el número e de extremos interiores de la sucesión de valores x_{π(1)}, …, x_{π(K)} en el orden óptimo:
- `exp07`, 600 casos con K = 4–7: e = 0 en 594 casos, e = 1 en 6.
- `exp07`, 150 casos con K = 8–10: e ≤ 2 en todos.
- `exp08` y `exp10`: todos los casos en que min(J, S) falla tienen e = 2 (forma N o И).
- `exp11`, K = 10–12, 300 casos (h_i al azar o de dos tramos, que se cruzan): e = 0 en 297 casos, e = 1 en 3.
- Los óptimos con e = 2 son raros. Sólo aparecen donde min(J, S) falla.

**Pruebas de estrés de la conjetura (intento 4) [N].**
- `exp12`: búsqueda adversarial. Una programación dinámica con estado (subconjunto, último, dirección, número de extremos) da M2 (mejor orden con ≤ 2 extremos) y M3 (mejor con ≥ 3). Se hace ascenso local sobre quiebres de h_i (3 a 6 por función), átomos y masas, maximizando M2 − M3.
  - 80 reinicios con K = 6–9: máx(M2 − M3) = −8.8·10⁻³.
  - 30 reinicios con K = 10–12: −5.7·10⁻³.
  - 12 reinicios con K = 13–14: −1.1·10⁻².
  - Nunca positivo.
- `exp13`: ¿qué movida serviría para un argumento de intercambio? Para cada orden π con ≥ 3 extremos se busca π′ con menos extremos y C(π′) ≤ C(π):
  - con K = 6 (12 casos, 5064 órdenes), mover un solo bloque alcanza siempre;
  - con K = 7 (8 casos, 32624 órdenes), cada familia falla sola en algunos órdenes: mover un bloque en 73, invertir un segmento en 216, mover un segmento en 56;
  - **la unión de las tres familias no falla nunca.**
  - Conclusión: un argumento de intercambio necesita al menos tres tipos de movida, con un análisis de casos que no logré cerrar.

**Conjetura 3.2 [C].** Para todo K, h_1 y h_2 cóncavas y X discreta, hay un orden óptimo con a lo sumo 2 extremos interiores. Es decir, el óptimo es V, Λ (jackpot o scapegoat), N o И.

Interpretación de la forma N (sube, baja, sube):
- el agente 1 se queda con la variación ascendente;
- el agente 2 toma un tramo intermedio "scapegoat";
- el agente 1 se queda con la cola de arriba.

**Consecuencias si vale la Conjetura 3.2 [C].**
- **Menos candidatos.** Basta recorrer 4 formas. Para cada una, cada átomo va a uno de 3 tramos monótonos, así que hay 3^K asignaciones en lugar de K!.
- **Concavidad por forma.** Con la forma y la asignación de átomos a tramos fijas, el costo por niveles se escribe con las masas por tramo encima de cada nivel y los totales de cada tramo. Es cóncavo en las fracciones de cada átomo asignadas a cada tramo, así que hay vértices, como en el Teorema 1 (d).
  - Hay que cuidar el nivel del valle, donde se funden las componentes. Si se ignora la fusión, la fórmula queda ≥ la verdadera.
- **Algoritmo polinomial.** Sería una programación dinámica por niveles con estado igual a los totales por tramo. Queda abierto [C].
- **Caso general.** Se cerraría el Corolario 2.4.
