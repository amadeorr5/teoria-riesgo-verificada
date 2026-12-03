# 23 — Sin ciclos cerca de p = 1/2: prueba

**Autor:** Amadeo Rodríguez Ribas (FCE-UBA, ORCID 0009-0006-9363-9605). La IA se usó para explorar, calcular y redactar borradores.
**Fecha:** 2026-12-03.
**Etiquetas:** [D] demostrado, [N] numérico, [C] conjetura.

## Notación
- Moneda con P(1) = p y carreras independientes. Win(X > Y) = P(W_X < W_Y) + ½ P(W_X = W_Y), con W_X y W_Y independientes.
- Para un patrón X de longitud L, B(X) ⊆ {1, …, L} es el conjunto de bordes, **incluido L**: b ∈ B(X) si el prefijo de largo b es igual al sufijo de largo b. La **clase** de X es (L, B(X)).
- d_b(X) = 2·(cantidad de unos en el prefijo de largo b) − b.
- El **perfil** de X es (L, B(X), (d_b(X))_{b ∈ B(X)}).

## Teorema principal
**Teorema [D para L ≤ 20; D para todo L condicionado al Lema Q].** Para cada L hay η_L > 0 tal que, para todo p ∈ (1/2, 1/2 + η_L), la relación "gana" entre patrones de longitud ≤ L es el siguiente orden débil estricto: X le gana a Y si y sólo si

1. E[W_X] < E[W_Y] en p = 1/2 (equivalentemente, W_X ≺_st W_Y en p = 1/2); o bien
2. X e Y son de la misma clase y (d_L, d_{b_k}, …, d_{b_1})(X) es lexicográficamente mayor que la de Y. Aquí b_1 < … < b_k < L son los bordes propios.

En particular no hay ciclos de ninguna longitud entre patrones de longitud ≤ L para p ∈ (1/2 − η_L, 1/2 + η_L). El lado p < 1/2 sale por la simetría 0 ↔ 1. Esa simetría preserva las clases y cambia d_b por −d_b, así que para p ∈ (1/2 − η_L, 1/2) el punto 1 queda igual y el orden dentro de cada clase se **invierte**: gana el de vector (d_L, d_{b_k}, …) lexicográficamente menor.

**Uniformidad de η_L.** Hay finitos pares de patrones de longitud ≤ L. Cada par tiene su propio η > 0, y η_L es el mínimo de esos η, así que el mismo η_L sirve para toda la familia.

**Corolario.** Sea ℓ(p) la menor longitud máxima de un ciclo de tres patrones en p, con ℓ(p) = ∞ si en p no hay ciclos. Entonces ℓ(p) > 20 para todo p ≠ 1/2 suficientemente cerca de 1/2 [D]. Si vale el Lema Q, ℓ(p) → ∞ cuando p → 1/2 [D condicional]. La versión débil del Lema Q está probada en `LEMA_Q.md`. Esto responde en parte la segunda mitad de la Pregunta 44 de Riis–Paterson (cómo depende de p la longitud mínima).

**Lectura del punto 2.** Entre patrones de igual correlación, con p apenas mayor que 1/2 gana el que tiene más unos. Si empatan, gana el que tiene más unos en el borde más largo, y así sucesivamente.

## Paso 1: orden 0 [D, para todo L]
- En p = 1/2, Riis–Paterson (arXiv:2601.16580v2, Proposición 48, "Coefficientwise stochastic order") prueban que E[W_U] < E[W_V] ⟺ W_U ≺_st W_V. También prueban que la igualdad de medias equivale a la igualdad en distribución, que a su vez equivale a tener el mismo conjunto de bordes (incluida la longitud), porque E[W] = Σ_{b ∈ B} 2^b.
- Su Lema 49 ("Independent random-tie comparison") da Win > 1/2 estrictamente si la dominancia es estricta.
- Por lo tanto, en p = 1/2: Win(X > Y) = 1/2 ⟺ X e Y son de la misma clase. Si no lo son, el ganador es el de menor E[W].
- Win_XY(p) es continua en p (función racional sin polos en (0,1)). Por lo tanto, para pares de clases distintas el signo de Win − 1/2 se mantiene cerca de 1/2.
- Esto reemplaza el chequeo numérico `exp06` del intento 2: ya no hace falta computar nada.

## Paso 2: fórmula exacta de la derivada dentro de una clase [D, para todo L]
Sea f⁰ la ley común de W en p = 1/2 para la clase (L, B), con S⁰(t) = P(W > t). Sean W_1, W_2, W_3 copias independientes con ley f⁰, y V = W_1 + W_2 − W_3.

**Proposición.** Para X e Y de la clase (L, B):

  d/dp Win(X > Y) |_{p = 1/2} = Σ_{b ∈ B} κ_b (d_b(X) − d_b(Y)),  con κ_b = 2^b q_b y q_b = P(V = b) + P(V = b − 1) > 0.

*Prueba.*
1. **Función generatriz.** Para p cualquiera (Guibas–Odlyzko; Th. 1 de Riis–Paterson), Σ_t P(W_X > t) z^t = Ĉ(z) / (z^L + (1 − z) Ĉ(z)), con Ĉ(z) = Σ_{b ∈ B} z^{L−b} / π_b y π_b = P(prefijo de largo b) = p^{m_b} (1−p)^{b−m_b}. Así, Σ_t f(t) z^t = z^L / D(z) con D = z^L + (1 − z) Ĉ.
2. **Derivada de Ĉ.** Con p = 1/2 + ε, ∂_ε (1/π_b) |_0 = −2^{b+1} d_b. Entonces ∂Ĉ = δ(z) := −Σ_b 2^{b+1} d_b z^{L−b}.
3. **Derivada de la cola.** Derivando H = Ĉ/D se obtiene ∂H = δ z^L / D² = δ(z) F⁰(z)² z^{−L}. Es decir, S'_X(t) = Σ_b (−2^{b+1} d_b) u(t + b), donde u = f⁰ * f⁰ es la ley de W_1 + W_2.
4. **Derivada de Win.** Win = 𝔅(f_X, f_Y), con 𝔅(x, y) = Σ_{s<t} x_s y_t + ½ Σ_t x_t y_t, y 𝔅(x, y) + 𝔅(y, x) = (Σx)(Σy). Como Σ f' = 0, d Win = g(X) − g(Y), con g(X) = Σ_t f'_X(t) w(t) y w(t) = S⁰(t) + ½ f⁰(t).
5. **Suma por partes.** g(X) = −½ Σ_t S'_X(t) (f⁰(t) + f⁰(t+1)) = Σ_b 2^b d_b [P(V = b) + P(V = b−1)], porque Σ_t u(t+b) f⁰(t) = P(V = b).
6. **Positividad.** P(W = n) > 0 para todo n ≥ L: la cadena c^{n−L} X, con c ≠ X[0], no contiene a X antes del final. Una aparición anterior empezaría con c, y una que empiece dentro de X terminaría después de n. Entonces q_b > 0: tomar W_1 = W_2 = L y W_3 = 2L − b ≥ L.
7. **Justificación del intercambio.** Todo es analítico en ε, con colas geométricas uniformes. ∎

*Validación [N].* Las separaciones mínimas que da la fórmula coinciden con las de `exp04` (diferencias finitas sobre la cadena producto) en todos los dígitos impresos, para L = 2…12.

**Cálculo exacto de P(V = v) para v ≤ L.**
- Todas las raíces de D están fuera del disco unidad: F⁰ = z^L/D es una f.g.p. con radio mayor que 1, y D(0) = 2^L ≠ 0.
- Por residuos sobre |z| = 1, con D*(z) = z^L D(1/z):

  P(V = v) = Σ_{t} u(t+v) f⁰(t) = Σ_{D*(β) = 0} β^{2L−v−1} / (D(β)² D*'(β)).

- Si D* es libre de cuadrados, esto es la traza de β^{2L−v−1} / (D² D*') en ℚ[z]/(D*), que se calcula en aritmética racional exacta con sumas de potencias de Newton (`experimentos/exp07_exacto.py`). La condición se verifica exactamente: en todas las clases con ≥ 2 perfiles para L ≤ 20, D* resultó libre de cuadrados.

## Paso 3: certificación exacta para L ≤ 20 [D]
`exp07_exacto.py` (salida `exp07_salida.txt`) recorre todas las clases con ≥ 2 perfiles y L ≤ 20: 714 clases y 8629 perfiles. Para cada una calcula κ_b en ℚ y compara g en forma exacta. Resultado:
- g es inyectivo sobre los perfiles de cada clase. La menor separación entre valores consecutivos de g es 1,79·10⁻⁶, en L = 20.
- El orden de g coincide **exactamente** con el orden lexicográfico de (d_L, d_{b_k}, …, d_{b_1}).

Con los pasos 1 y 2, esto prueba el teorema para L ≤ 20. Patrones del mismo perfil tienen la misma ley para todo p (Riis–Paterson, Proposición 15, border-equivalence), así que empatan siempre y no forman aristas.

Esto reemplaza al chequeo en punto flotante `exp04` del intento 2. El intento 2 cubría L ≤ 12 y era [D + N]; ahora es [D] con L ≤ 20.

## Paso 4: reducción del caso general a una desigualdad sobre V
**Lema C [D, para todo L].** Sea (L, B) una clase con pesos κ_b > 0. Supongamos que, para todos b < m en B, κ_b/κ_m ≤ ρ · 2^{b−m} con ρ < 32/13 (≈ 2,46). Entonces, para X e Y de la clase, el signo de Σ_b κ_b (d_b(X) − d_b(Y)) es el del primer índice (desde arriba) en que difieren los d_b.

*Prueba.*
1. **Reducción al prefijo.** Sea m el mayor b ∈ B con Δd_m ≠ 0, y supongamos A := Δd_m ≥ 2 (los Δd_b son pares). Los prefijos de largo m de X e Y tienen los mismos bordes {b ∈ B: b ≤ m}: un b < m es borde del prefijo P_m sii es borde de X, porque P_m es también sufijo. Basta ver que la suma de los términos negativos con b < m, dividida por κ_m, es menor que A. Sea π = m − (mayor borde propio de P_m), el período mínimo de P_m, que es común a X e Y.
2. **Caso no periódico, π > m/2.** Todo borde b < m cumple b ≤ m − π ≤ π − 1 y |Δd_b| ≤ 2b. Los negativos están acotados por ρ Σ_{b=1}^{m−π} 2b·2^{b−m} ≤ ρ[(π−2) 2^{2−π} + 2^{1−π}] ≤ (3/4) ρ.
3. **Caso periódico, π ≤ m/2.** Escribimos m = qπ + r con 0 ≤ r < π. Los bordes ≥ π son exactamente m − tπ, para 1 ≤ t ≤ q − 1 (Fine–Wilf). Los demás son menores que π. Sea c = Δd(P_π). Como el prefijo de largo m − tπ es P_π^{q−t} P_r, vale Δd_{m−tπ} = (q−t)c + Δd_r y A = qc + Δd_r.
   - Si c ≤ 0, todos los términos de la cadena son ≥ A > 0.
   - Si c ≥ 2, cada término de la cadena es ≥ 2 − 2r, y su parte negativa suma a lo sumo ρ (2r−2)⁺ 2^{1−π} ≤ ρ (π−2) 2^{2−π}.
   - Los bordes < π aportan a lo sumo ρ[(π−2) 2^{1−π} + 4^{1−π}], usando m ≥ 2π.
   - En total, los negativos suman ≤ ρ[6(π−2) 2^{−π} + 4^{1−π}] ≤ (13/16) ρ.
4. **Conclusión.** En ambos casos los negativos son ≤ (13/16) ρ, que es < 2 ≤ A si ρ < 32/13. ∎

*Chequeo [N].* Con pesos 2^{b−m}, el cociente negativos/A nunca supera 1/16 para L ≤ 16 (`exp09_lema_c.py`). La cota de la prueba, negativos/A ≤ (13/32) ρ, es holgada.

**Lema Q [C; verificado exactamente para L ≤ 18].** Para toda clase (L, B), v ↦ P(V = v) es no decreciente en 0 ≤ v ≤ L. En particular q_b ≤ q_m para b < m, y el Lema C aplica con ρ = 1.
- Basta mucho menos: max_{0 ≤ v ≤ L} P(V = v) < 2,46 · min_{0 ≤ v ≤ L} P(V = v).
- Datos exactos (`exp08_lema_q.py`, `exp08_salida.txt`, todas las clases L ≤ 18): monotonía en todos los casos. El cociente max/min vale 1,70 (L = 3), 1,0029 (L = 12) y 1,00007 (L = 18).
- **Heurística.** V tiene escala 2^L y el intervalo [0, L] queda muy por debajo de su moda. En el límite continuo (W ≈ L + Exp(2^L)), la derivada de la densidad de V en esa zona es positiva, con margen 1/4 en unidades naturales.
- **Rutas de prueba.**
  - (a) Análisis de raíces: P(V = v) = Σ_β β^{2L−v−1} / (D(β)² D*'(β)), con una raíz dominante β_0 ∈ (0,1), que da un término creciente en v. Haría falta acotar |β| y los residuos de las demás raíces, al estilo Guibas–Odlyzko. Para la versión con factor 2,46 alcanza con cotas groseras.
  - (b) La identidad de solapamiento promediada: Σ_{j ∈ B} 2^j P(V = y − j) = P(V ≤ y − 1) para y ≤ 2L, que sale de f(t) = 2^{−L} S(t−L) − Σ_{j<L, j∈B} 2^{j−L} f(t−L+j). No la cerré.

**Teorema condicional [D].** Lema Q (o la versión con 2,46) ⇒ el teorema principal vale para todo L, y ℓ(p) → ∞ cuando p → 1/2.

## Qué queda abierto
- El Lema Q para todo L. Es lo único que falta para la versión general.
- η_L explícito. Hay una cota superior: la fila 6 de la tabla del censo de Riis–Paterson (apéndice "census") da longitudes (6,5,6), patrones 000111, 11111, 100001 y ventana (0,50739…, 0,50740…). Las ventanas son simétricas respecto de 1/2, así que ℓ(p) ≤ 6 a distancia 0,0074 de 1/2, y η_6 ≤ 0,0074. Lo verifiqué con `carrera.py`: hay ciclo en p = 0,507395 para los complementos (convención P(1) = p) y en 0,492605 para los patrones originales.
- Ventanas hacia p → 1: ver INTENTOS, intento 2. Esa familia no cubre un intervalo.

## Archivos
- `experimentos/exp07_exacto.py` y `exp07_salida.txt`: certificación exacta para L ≤ 20.
- `experimentos/exp08_lema_q.py` y `exp08_salida.txt`: Lema Q exacto para L ≤ 18.
- `experimentos/exp09_lema_c.py` y `exp09_salida.txt`: holgura del Lema C.
- `experimentos/exp04_orden1.py` y `exp06_empates_mitad.py`: chequeos float del intento 2, ahora reemplazados.
