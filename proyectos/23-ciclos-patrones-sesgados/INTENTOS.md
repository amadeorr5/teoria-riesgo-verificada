# 23 — Intentos

## Intento 1 (2026-12-03): calculadora y censo
- `experimentos/carrera.py`: distribución de W por el autómata KMP hasta T0, con cola geométrica (1 − r = a(T0+1)/S(T0)), y Win como producto de matrices. Censo en `exp01_censo.py`.
- **Validación.** Reproduce la ventana del ciclo mínimo (2,5,5) del paper: hay ciclo en p = P(1) = 0,721, 0,7219 y 0,7225, y no en 0,73. Como espejo, (00, 11111, 01111) en la convención P(1) = p. Ventana del paper: (0,72097…, 0,72283…).
- **Censo en grilla** (`exp01_L9.txt`: longitudes ≤ 9, p ∈ [0,5025; 0,8975], paso 0,0025) [N].
  - Sólo 4 puntos de la grilla caen en una ventana con ciclo: 0,6725, 0,7225, 0,73 y 0,76. Las ventanas son tan angostas (∼10⁻³) que la grilla no sirve para medir cobertura; hay que buscar ventanas por pares.
  - Familias vistas: (C corto, 1ⁿ, 1ⁿ con un 0 insertado), con ventanas que se corren hacia 1 al crecer n: 0,722 (n = 5), 0,73 (n = 6), 0,76 (n = 8).
- **Cerca de 1/2** (`exp02_L10_cerca.txt`, `exp02_L11_cerca.txt`) [N]: ningún ciclo con longitudes ≤ 11 en p ∈ {0,501; 0,502; 0,505; 0,51; 0,52}.

## Observación estructural cerca de p = 1/2 [D, esbozo]
- Win(A>B) = 𝔅(f_A, f_B) := Σ_t f_A(t)(S_B(t) + ½ f_B(t)) es bilineal, y 𝔅(x,y) + 𝔅(y,x) = (Σx)(Σy).
- Sea p = 1/2 + ε. Cada distribución es analítica en ε: f_X = f⁰_X + ε f¹_X + ε² f²_X + …, con Σ f^k_X = 0 para k ≥ 1.
- **Orden 0.** En p = 1/2, el paper prueba que la dominancia estocástica da un preorden total. Los pares no empatados tienen un signo fijo cerca de 1/2.
- **Orden 1.** Si A y B están empatados en p = 1/2 (f⁰_A = f⁰_B = f⁰), entonces d/dε Win(A>B) = g(A) − g(B), con g(X) = 𝔅(f¹_X, f⁰). Es un **potencial**, así que no da ciclos.
- **Orden 2.** Si además g(A) = g(B), el coeficiente de ε² es h(A) − h(B) + ω(f¹_A, f¹_B), donde ω(x,y) = 𝔅(x,y) es **antisimétrica** sobre vectores de masa cero. Ese término no es un potencial y puede dar ciclos.
- **Consecuencia [D].** Para toda familia finita de patrones hay η > 0 tal que en (1/2, 1/2+η) el torneo es constante. Un ciclo ahí exige tres patrones empatados a órdenes 0 y 1. Con longitudes acotadas, la existencia de ciclos para todo p cerca de 1/2 obliga a que la longitud mínima crezca (salvo que esos empates existan).
- **Próximo paso.**
  - Buscar clases de patrones empatadas a órdenes 0 y 1 (misma correlación en p = 1/2 y mismo g) y evaluar la forma ω: si hay ciclos ahí, valen para todo p ∈ (1/2, 1/2+η).
  - Si no, construir familias con longitud ∼ log(1/ε) para cada ε.
  - En paralelo, buscar ventanas por pares (cruces de Win = 1/2) en las familias (C, 1ⁿ, 1^a 0 1^b) para ver si cubren un intervalo hacia p → 1.

## Intento 2 (2026-12-03): ventanas de la familia (C, 1ⁿ, 1^a 0 1^b) y acíclicidad cerca de 1/2 (longitudes ≤ 12)

### Ventanas hacia p → 1 [N, negativo para esta familia]
- `experimentos/exp03_familia.py` (salida `exp03_n14.txt`): A = 1ⁿ (n ≤ 14), B = 1ⁿ con un 0 en cualquier posición, C cualquier patrón de longitud ≤ 5. Grilla p ∈ [0,65; 0,95], paso 5·10⁻⁴, T0 = 4000.
- Reproduce las ventanas del paper: (00, 11111, 01111) en 0,7210–0,7225 (#1) y (001, 111111, 011111) en 0,7430–0,7440 (#2). Aparecen otras hasta p ≈ 0,8465 (n = 14).
- **No cubren un intervalo.** Las ventanas son islas de ancho ≲ 2·10⁻³, con huecos de ancho ≥ 5·10⁻³ entre ellas. Por ejemplo, ningún punto de la grilla tiene ciclo en (0,7225; 0,7295), (0,7305; 0,7355), (0,7445; 0,7600) ni (0,8470; 0,95).
- Las ventanas se corren hacia 1 al crecer n, pero no se solapan. Con C de longitud ≤ 5 y n ≤ 14, esta familia no da "ciclos para todo p en un intervalo".
- Queda abierto si C más largo (o n más grande) llena los huecos. Los huecos de 10⁻² no parecen achicarse con n.

### Cerca de 1/2: el torneo es acíclico en un entorno, para longitudes ≤ 12 [D + N]
**Proposición.** Sea 𝒫_L el conjunto de patrones binarios de longitud entre 1 y L, con L ≤ 12. Existe η_L > 0 tal que, para todo p ∈ (1/2 − η_L, 1/2 + η_L), la relación "A le gana a B" es un orden débil estricto en 𝒫_L. En particular, no hay ciclos (de ninguna longitud) entre patrones de longitud ≤ L.

**Prueba.**
1. **Analiticidad.** Para un par (A, B), Win_AB(p) es una función racional de p sin polos en (0,1): es la probabilidad de absorción de una cadena finita, (I − Q(p))⁻¹ r(p), con I − Q invertible para p ∈ (0,1). Por lo tanto es continua y derivable en 1/2.
2. **Orden 0.**
   - En p = 1/2 el paper prueba que la relación es un preorden total. Además, la ley de W_X depende sólo de la longitud y del conjunto de bordes de X. Llamamos *clase* a cada par (longitud, conjunto de bordes).
   - Chequeo [N] (`exp06_salida.txt`, `exp06_salida_L11.txt`, `exp06_salida_L12.txt`; longitudes ≤ 10, ≤ 11, ≤ 12): todo par de clases distintas cumple |Win − 1/2| ≥ 1,07·10⁻⁴ (≥ 4,6·10⁻⁴ con L ≤ 10; ≥ 2,1·10⁻⁴ con L ≤ 11). El error numérico es ≤ 4·10⁻¹⁵, medido como |M + Mᵀ − 1|. Por lo tanto los empates en 1/2 son exactamente los pares de la misma clase.
   - Para A y B de clases distintas, el signo de Win_AB − 1/2 es constante en un entorno de 1/2 (por continuidad) e igual al de p = 1/2.
3. **Orden 1.**
   - Para A y B de la misma clase, sea f⁰ la ley común en p = 1/2. Win = 𝔅(f_A, f_B), con 𝔅(x,y) = Σ_{s<t} x_s y_t + ½ Σ_t x_t y_t, y 𝔅(x,y) + 𝔅(y,x) = (Σx)(Σy).
   - Derivando en p = 1/2, y usando que Σ f'_X = 0 porque la masa total es 1: d/dp Win_AB = 𝔅(f'_A, f⁰) + 𝔅(f⁰, f'_B) = g(A) − g(B), con g(X) := 𝔅(f'_X, f⁰). Derivar término a término está justificado porque las colas son geométricas, uniformemente en un entorno de 1/2.
4. **Perfiles.**
   - El *perfil* de X es (longitud, bordes, cantidad de unos de X y de cada borde). Determina la ley de W_X para todo p (Prop. de equivalencia por bordes del paper). Patrones con el mismo perfil empatan para todo p, lo que no es una arista estricta.
   - Chequeo [N] (`exp04_salida.txt`): dentro de cada clase, perfiles distintos tienen g distinto, con |g(A) − g(B)| ≥ 4,6·10⁻⁴ para longitudes ≤ 12 (135 clases con ≥ 2 perfiles). La derivada se resuelve exactamente en la cadena producto (sistema lineal y su derivada, float64), y en p = 1/2 se cumple |Win − 1/2| < 10⁻⁹.
5. **Conclusión.**
   - Hay finitos pares, así que tomamos η_L como el mínimo de los η de cada par. En (1/2, 1/2 + η_L), A le gana a B si y sólo si: (A ≻ B en p = 1/2), o (A y B son de la misma clase y g(A) > g(B)).
   - Es el orden lexicográfico de la clave (rango en 1/2, g), que es un orden débil estricto, así que no tiene ciclos.
   - El lado (1/2 − η_L, 1/2) sale por la simetría 0 ↔ 1, que manda p en 1 − p.

**Alcance y límites.**
- η_L no es explícito: la prueba da existencia. La familia #6 del paper (longitudes 6, 5, 6, con ventana en p ≈ 0,50739) muestra que η_6 ≤ 0,0074.
- Los pasos 2 y 4 son verificaciones en punto flotante con márgenes ≥ 10¹⁰ veces el error, no aritmética de intervalos. Para un enunciado [D] completo habría que repetirlas en aritmética exacta (racional) o de intervalos.
- **Conjetura [C].** Las dos condiciones valen para todo L: los empates en 1/2 sólo ocurren dentro de una clase, y g es inyectivo sobre los perfiles de cada clase. Si es así, ninguna longitud acotada da ciclos cerca de 1/2. Respecto de la pregunta 44, la longitud mínima de un ciclo en p tendería a ∞ cuando p → 1/2.
- El margen mínimo de g se reduce a la mitad con cada unidad de longitud: 3,8·10⁻³ (L = 9), 1,9·10⁻³ (L = 10), 9,6·10⁻⁴ (L = 11), 4,6·10⁻⁴ (L = 12). Sugiere que g separa los perfiles con una escala ∼ 2^{−L}, sin empates.
- **Observación [N]** (`exp05_media.py`). Dentro de cada clase, g es casi proporcional a la derivada de E[W] = Σ_{b ∈ bordes ∪ {L}} 1/P(prefijo de largo b), pero no exactamente: el residuo relativo va de 5·10⁻³ (L = 4) a 4·10⁻⁵ (L = 9). No sirve como prueba de la inyectividad, aunque explica por qué no hay empates. Una prueba de la conjetura podría salir de acotar g − c·dE[W].

## Intento 3 (2026-12-03): versión exacta y reducción del caso general (ver `PRUEBA.md`)
- **Orden 0 [D, todo L].** Sale del paper sin computar: Prop. "Coefficientwise stochastic order" más el Lema "Independent random-tie comparison". En p = 1/2 se empata sii se tiene la misma clase. Reemplaza a `exp06`.
- **Fórmula exacta [D].** d/dp Win(X > Y) = Σ_{b ∈ B} 2^b q_b Δd_b, con q_b = P(V ∈ {b−1, b}) y V = W_1 + W_2 − W_3. P(V = v) se obtiene como traza en ℚ[z]/(D*).
- **Certificación exacta (`exp07`) [D].** Para L ≤ 20 (714 clases, 8629 perfiles), g es inyectivo y su orden es el lexicográfico desde arriba de (d_L, d_{b_k}, …). El teorema queda [D] para L ≤ 20 y reemplaza a `exp04`.
- **Lema C [D].** Si κ_b/κ_m ≤ ρ 2^{b−m} con ρ < 2,46, el orden es lexicográfico desde arriba. La prueba separa casos periódico y no periódico (Fine–Wilf).
- **Lema Q [C, exacto L ≤ 18].** P(V = v) es creciente en [0, L]. Es lo único que falta para todo L, y con él ℓ(p) → ∞ cuando p → 1/2.
- Estancado en la prueba general del Lema Q. Rutas: raíces de D al estilo Guibas–Odlyzko, o la identidad de solapamiento promediada.

## Intento 4 (2026-12-03): Lema Q débil probado para todo L (ver `LEMA_Q.md`)
- **Método.** Raíz dominante y contorno. Sea R = 1 + 1/L.
  - Por Rouché, D tiene un único cero ζ_0 ∈ (1, 1 + 2/μ) en |x| < R. Se usa |c(w)| > 0,415 en |w| ≤ 0,5264, porque los períodos no nulos son ≥ 2 salvo para a^L.
  - Moviendo el contorno de |z| = 1 a |z| = 1/R: P(V = v) = K ζ_0^{v+1} + E_v, con |E_v| ≤ 264 L⁵ 4^{−L} K para L ≥ 19.
- **Resultado [D].** Para L ≥ 19, max/min de P(V = v) en [0, L] es < 1,01. Para L ≤ 18 vale por el cálculo exacto (exp08). Con el Lema C, el teorema de `PRUEBA.md` vale para todo L, y ℓ(p) → ∞ cuando p → 1/2.
- **Validación [N] (`exp10`).** La descomposición coincide con los valores exactos hasta 2·10⁻⁷ (L = 12).

## Intento 5 (2026-12-03): η_L y dónde aparecen los ciclos [N, heurística]
- **η_L numérico** (`exp11`): el primer cambio del torneo con longitudes ≤ L está en ε ≈ 1,22·10⁻², 4,49·10⁻³, 1,79·10⁻³, 7,43·10⁻⁴ (L = 4…7). Es decir, 2^L ε ≈ 0,195, 0,144, 0,115, 0,095.
- **Quién cruza primero.** Siempre 0^{L−1}1 contra 101^{L−2}: dos clases distintas cuyas medias en 1/2 difieren en 2. Bradley–Terry, con ∂_p log μ ≈ −2 d_L, predice ε ≈ 2^{−L}/(2(L−2)), que concuerda. Ese primer cambio es una inversión de medias, no un ciclo.
- **Heurística sobre los ciclos.** Bradley–Terry es transitivo, así que un ciclo necesita la parte no exponencial de las leyes, de tamaño relativo ∼ L 2^{−L}. Eso sugiere ciclos de longitud L a distancia ∼ 2^{−L}·poly(L) de 1/2. La fila 6 del censo (ε ≈ 0,47·2^{−6}) encaja. Conjetura: ℓ(p) ≍ log₂(1/|p − 1/2|).
- **Cota inferior explícita para ℓ(p).** Haría falta acotar ∂²Win cerca de 1/2 y los huecos de orden 0 (∼ 0,45·2^{−L} numéricamente). No sale barato; queda abierta.
- **Paquete.** `nota/main.tex` (DRAFT en inglés) y `apunte/apunte_ciclos_patrones.tex`.
- **Ventanas cerca de 1/2** (`exp12`, paso 3·10⁻⁶) [N]. Con longitudes ≤ 6 en (1/2; 0,515] hay una sola ventana, la fila 6 del censo, en [0,507392; 0,507398]. Con longitudes ≤ 7 en (1/2; 0,5076] no aparece ninguna otra. La ventana más cercana no se acerca a 1/2 al pasar de L = 6 a L = 7, así que la acumulación no está confirmada. Podría haber ventanas de ancho < 3·10⁻⁶ que la grilla no ve.
