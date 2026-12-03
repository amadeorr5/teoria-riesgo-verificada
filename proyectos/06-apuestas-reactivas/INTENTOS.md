# INTENTOS — 06 apuestas reactivas (R10)

## Intento 1 (2026-12-02): enunciado y novedad
- Leí §5 de arXiv:2512.10754v2 (la última versión, del 22/09/2026). La pregunta textual es: "for which p ∈ (0, 1/2) does N(z) ≤ 1 hold for every z?". El paper certifica N(2¹³⁰⁰) > 1 en p ∈ [0,49998, 1/2) y no localiza el umbral. No encontré trabajos posteriores. **Abierta.**
- Del paper uso la fórmula (5.7), la dicotomía del Cor. 5.4 (o N ≤ 1 en todo z, o sup N = ∞) y la reescritura con acarreos de la prueba de la Prop. 5.5.

## Intento 2 (2026-12-02): polinomios exactos y la serie de g
- `exp01`: N(z) como polinomio exacto en t para z ≤ 128. **La dominación coeficiente a coeficiente N(z) ≤ N(2^k) es falsa** (ya en z = 3: N(3) = 2t² + t³ y N(4) = t + t² + 3t³ + t⁴). Así que una inyección combinatoria directa no sirve; la desigualdad sólo puede valer numéricamente, en t ≤ 1/4.
- `exp02`: los coeficientes de N(2^k) se estabilizan. g(t) = Σc_n tⁿ con c_n = 1, 1, 3, 7, 23, 63, 231, 729, 2595, … (suma exacta sobre acarreos, PRUEBA §3).
- `exp03` (punto flotante, n ≤ 200; todos los términos son positivos): c_n 4^{−n} decae aproximadamente como n^{−1.08} y la pendiente local tiende lentamente a −1. n·c_n4^{−n} ≈ 0,07 → 0,06 entre n = 40 y n = 200. Así que g(1/4) es finita con convergencia muy lenta, o infinita. Las sumas parciales en t = 1/4 son 0,675 en n = 200.

## Intento 3 (2026-12-02): cotas por popcount y por el bit más alto (descartadas)
- `exp04`: N(z) ≤ N(2^K)^{b(z)} **falla** (por mucho en z = 2^K − 1). El cociente máximo N(z + 2^k)/N(z) supera 1 en t = 1/4 ya con k = 14, aunque N(2^14) < 1. "Agregar un bit arriba no aumenta N" sería suficiente pero es falso; no es el camino.
- En cambio, el máximo de N en 1 ≤ z ≤ 2^16 está siempre en z = 2^16 (t = 0,15 a 0,25).

## Intento 4 (2026-12-02): operadores de arriba hacia abajo y supersolución
- Representación N(z) = (T_{b_{K−1}}⋯T_{b_0}w)(1) y criterio de supersolución (PRUEBA §4). h = lím T_0^K w cumple h(1) = g.
- `exp05`: T_1h ≤ h numéricamente, con margen, para c < 150 y t = 0,15 a 0,249. h no es monótona, así que no hay prueba término a término. → **Conjetura A** ⇒ sup_{z≥1} N = g ⇒ t* = t_g.
- Probado: existe el umbral, t* ≥ 1/24 (cota de conteo), N(2z) ≥ N(z), y t* ≤ t_g (PRUEBA §§2–3).

## Intento 5 (2026-12-02): g(t) cerca de 1/4 con la cadena de acarreos
- `exp06` (estados completos), `exp07` (banda |f′ − f| ≤ 5√f + 1, que coincide con los completos) y `exp08` (vectorizado, con escala D = 2^{f′+2f}D̃, que deja todas las entradas ≤ 1). Iteración de punto fijo desde 0, monótona; da cotas inferiores salvo redondeo.
- Valores de g (acarreos ≤ F):

| p | F=40 | 80 | 160 | 320 | 640 | 1280 |
|---|---|---|---|---|---|---|
| 0,45 | 0,5849 | 0,5849 | 0,5849 | 0,5849 | | |
| 0,48 | 0,6977 | 0,7027 | 0,7029 | 0,7029 | | |
| 0,49 | 0,7457 | 0,7732 | 0,7791 | 0,7793 | | |
| 0,495 | 0,7633 | 0,8130 | 0,8409 | 0,8472 | | |
| 0,496 | | | | | 0,8679 | |
| 0,497 | | | 0,8686 | 0,8897 | 0,8931 | |
| 0,498 | 0,7689 | 0,8290 | 0,8801 | 0,9143 | 0,9261 | |
| 0,4985 | | | 0,8846 | 0,9260 | 0,9464 | 0,9498 |
| 0,499 | | | 0,8880 | 0,9358 | 0,9681 | 0,9795 |
| 0,4995 | | | 0,8901 | 0,9425 | | **1,0171** |
| 0,5 | 0,7700 | 0,8324 | 0,8908 | 0,9449 | 0,9948 | |

- Lectura (corregida con F = 1280). Para p ≤ 0,48 el valor se estabiliza enseguida. Más cerca de 1/2, los incrementos por cada duplicación de F decrecen. En p = 0,4985, el incremento de 640 a 1280 fue de sólo 0,0034 (cociente 0,17): la saturación llega antes de lo que daba mi primera extrapolación geométrica, que sobreestimaba. En p = 1/2 no se estabiliza: sube ≈ 0,05 por duplicación, lo que es consistente con g(1/4) = ∞.
- **Modelo empírico de escala:** g(p) ≈ g_crit(F ≈ 0,5/ε), con ε = 1/2 − p y g_crit(F) = el valor en p = 1/2 con acarreos ≤ F. Ajusta p = 0,497, 0,498, 0,4985 y 0,499 con c ≈ 0,5. Con g_crit(640) ≈ 0,995 y +0,05 por duplicación, g = 1 da F ≈ 690 y ε ≈ 7·10⁻⁴.
- **Estimación (numérica, no rigurosa):** g(0,4985) ≈ 0,950, g(0,499) ≈ 0,986 y g(0,4995) > 1,017. **t_g corresponde a p ≈ 0,4993 (entre 0,499 y 0,4995).** Con la Conjetura A, ése es p*.

## Intento 6 (2026-12-02): cota inferior segura en p = 0,4995
- Con F = 1280, la suma retenida en p = 0,4995 da 1,0171 > 1 (punto flotante, exp08). Como la suma retenida tras r iteraciones es ≤ N(2^{r+1}) (chequeado contra la FFT) y N(2^k) crece en t, esto daría **N(2^{12086}) > 1 para todo p ∈ [0,4995; 1/2)**, y por lo tanto p* < 0,4995. Mejora 40 veces la distancia a 1/2 del paper: ε = 5·10⁻⁴ contra 2·10⁻⁵.
- `exp09_cota_inferior_segura.py` rehace la cuenta con factores de seguridad hacia abajo: entradas ×(1 − 10⁻⁹) y cada iteración ×(1 − 10⁻¹²). **No es un certificado formal**, porque depende de la libm. Para que lo sea falta una versión con aritmética entera, como la del paper (redondeo hacia abajo a múltiplos de 2⁻⁴⁸).
- **Resultados.** `exp09` en p = 0,4995, con F = 1280 y r = 12000: **N(2^{12001}) ≥ 1,017143675**, ya con los factores de seguridad. `exp08` en p = 0,4994 con F = 1280: g ≥ 1,0094 (sin factores de seguridad; se está corriendo la versión segura). Esto corrige la estimación anterior: t_g está por debajo de p = 0,4994, así que el modelo empírico de escala (c ≈ 0,5) subestimaba la saturación incompleta.
- **Más resultados (F = 1280).** exp08 da g ≥ 0,99393 en p = 0,4992 (sin saturar) y g ≥ 1,00159 en p = 0,4993. La versión segura exp09 da **N(2^{10301}) ≥ 1,001590 en p = 0,4993**, N(2^{11201}) ≥ 1,009402 en p = 0,4994 y N(2^{12001}) ≥ 1,017144 en p = 0,4995. El margen (1,6·10⁻³) es enorme frente a los factores de seguridad (~10⁻⁸).
- **Conclusión del intento:**
  - **p* < 0,4993**, con una cota en punto flotante y análisis de error a priori, todavía sin aritmética entera.
  - Por lo tanto N > 1 en algún z (y sup N = ∞) para todo p ∈ [0,4993; 1/2).
  - Estimación numérica: t_g en p ≈ 0,4992 (entre 0,4991 y 0,4993; g(0,4992) con F = 1280 todavía no satura).
  - Con la Conjetura A, p* ≈ 0,4992.
- **Pendiente.**
  1. Reescribir exp09 con aritmética entera (redondeo hacia abajo, como el paper) o en un verificador independiente, para que la cota p* < 0,4993 sea un certificado formal.
  2. Hacer F = 2560 en p = 0,4991–0,4992 para ajustar la estimación.
  3. Cota superior rigurosa (N ≤ 1) para p cerca de 0,49: hace falta una supersolución φ ≈ h con cola analítica, lo que requiere cotas puntuales de la cola de v_a (v_a ~ a^{−1−s}, s = log₂(q/p)).
  4. Probar la Conjetura A.

## Intento 7 (2026-12-02): certificado entero exacto, **p* < 0,4993 certificado**
- `certificado/genera.py` y `certificado/comun.py`:
  - Primera versión: entradas enteras ⌊C(n,k)·τ(f′) / 2^{n+W−48}⌋ con math.comb. Era demasiado lenta para F = 1280 (unas 2 h sólo de construcción), así que la descarté.
  - Versión final: la tabla binomial Bl[n][k] ≤ 2⁶²·C(n,k)2^{−n} sale por la recursión con piso Bl[n][k] = ⌊(Bl[n−1][k−1] + Bl[n−1][k])/2⌋. Con τ(f′) = ⌊2⁶²(4t)^{f′}⌋, la entrada es ⌊Bl·τ/2⁷⁶⌋. Todo es entero, determinista y cota inferior. La construcción para F = 1280 tarda 41 s (6,1·10⁷ entradas).
  - La iteración y ← s + ⌊T y / 2⁴⁸⌋ se hace exacta con int64, partiendo vector y matriz en limbs de 24 bits. No hay overflow: las filas tienen largo ≤ 330, los productos son < 2⁴⁸ y las sumas < 2⁵⁷.
  - Se guardan puntos de control cada 1000 iteraciones y el hash de la matriz.
- `certificado/verifica.py`, independiente (no importa el generador):
  - Reconstruye la matriz con su propio código (enteros de Python, la misma definición) y compara el hash. Además controla Bl[n][k]·2ⁿ ≤ 2⁶²C(n,k) contra math.comb en 2000 pares al azar.
  - Rehace cada tramo entre puntos de control en paralelo, combinando los productos parciales con enteros de Python exactos (sin pisos anidados).
  - Recalcula la cota con Fraction.
- Probado en F = 120 y 160: coincide con el cálculo en punto flotante (0,889397863 contra 0,889398) y el verificador da todos los tramos OK.
- Por qué es válido: todas las entradas y la fuente son cotas inferiores, el piso es monótono y y_k es ≤ 2⁴⁸ por la suma exacta de los caminos de largo ≤ k. Esa suma es ≤ N(2^{k+1}), porque cada camino es un bloque final de acarreos de largo ≤ k+1 (§3) y la banda sólo descarta términos ≥ 0.

- **Resultado:**
  - `genera.py 4993 10000 1280 10300 1000`: 264.984 estados y 6,09·10⁷ entradas, en 50 min. Da N(2^{10301}) ≥ g_r = 352403295944076532749783541947 / 351843720888320000000000000000 = 1,001590407964… > 1.
  - Hash de la matriz: sha256 01f825ba…5bfaf.
  - `verifica.py` (5 procesos) dio: hash coincide; los 11 tramos OK; la cota exacta es > 1 ("todo verificado: True"). Ver `certificado/genera_log.txt` y `verifica_log.txt`.
  - El npz con los puntos de control (15 MB, sha256 d68e612f…4652b) queda local y fuera de git. Se regenera de forma determinista con el mismo comando.
  - **Conclusión:** como t = p(1−p) es creciente en p < 1/2 y t* es un umbral, p* < 0,4993, con prueba asistida por computadora y aritmética exacta.

## Intento 8 (2026-12-02): Conjetura A → Conjetura B
- Una forma local más fuerte (Conjetura B, PRUEBA §4): agregar un bit por debajo del bit más bajo no aumenta N. Su versión de operadores es B′: T_1 f_j ≤ T_0 f_j. Numéricamente se cumple con margen (cocientes ≤ 0,85 en t = 1/4 para z < 2¹⁷; margen relativo de B′ ≥ 7 % en t = 0,249). B implica sup N = g directamente.
- Intenté una prueba por inducción con la recursión de abajo hacia arriba y no cierra: los términos no se aparean (v_3 > v_2, h(7) > h(6)). Queda abierta.

## Intento 9 (2026-12-02): colas de v
- Lema 7 (PRUEBA §5), probado: τ(A) ≤ C′A^{−s}, s = log₂(q/p), por una desigualdad funcional para δ(u) = V(1) − V(1−u). `exp10` lo confirma con holgura (constante real ~0,2–0,8, contra C′ ~5–10).
- La cota puntual v_a ≲ a^{−1−s} sigue pendiente. La heurística está escrita: v_a ≈ (p/2q)·v_{a/2} en promedio de paridad.
- **Cota puntual: lo que da una inducción directa (esbozo, no probado en detalle).** Separando por paridad, V_o = tVV_e y V_e = 1/(1 − t²yV²), así que v_{2b+1} = tΣ_{i+j=b} v_i v_{2j} y v_{2b} = tΣ_{i+j=b−1} v_i v_{2j+1}. Una inducción v_a ≤ K(a+1)^{−γ} se puede intentar con constantes separadas por paridad y la cola del Lema 7 para los términos intermedios. Con el máximo de las dos constantes en el índice mitad, se cierra sólo si 2^γ < (1−p²)²/(pq(1+p²)): por ejemplo γ < 0,90 en p = 0,49. Eso queda por debajo del exponente verdadero 1 + s. Además, para una supersolución con cola φ ~ c^{−β} (β > log₂(1/q) ≈ 1) hace falta γ > 1. **Conclusión:** la inducción directa no alcanza cerca de 1/2. Hay que promediar la paridad a lo largo de las mitades sucesivas, en un argumento por bloques diádicos, en vez de tomar el máximo. Queda pendiente.

## Intento 10 (2026-12-02): pedido del coordinador (B para j ≥ 1, cota puntual, bajar p*)
- **Bajar p* con el certificado: no es posible por debajo de ≈ 0,4992.** El certificado acota N(2^k) por debajo, y N(2^k) ≤ g. En p = 0,499, g ≥ 0,9795 con F = 1280. Los incrementos por duplicación de F son 0,032 (de 320 a 640) y 0,0114 (de 640 a 1280), con razón 0,36, lo que extrapola a g(0,499) ≈ 0,986 < 1. Para 0,498 la tabla da todavía menos (0,926 con F = 640).
  - Con la Conjetura A, sup N = g < 1 ahí, y ningún certificado de este tipo puede llegar a 0,499 o 0,498. Para eso habría que usar z que no sean potencias de 2, y la Conjetura B dice que no ayudan.
  - Lo único alcanzable sería p ≈ 0,4992. g(0,4992) ≥ 0,99393 con F = 1280, sin saturar, y no está claro que pase 1.
  - Costo de F = 2560: 757.322 estados y 2,50·10⁸ entradas, unas 4,1 veces lo de F = 1280. En punto flotante (exploratorio) serían ~2–3 h; el certificado entero, ~5–6 h para ~15–20 mil iteraciones, con ~6 GB de RAM.
  - **No se corrió.** Queda a decisión del coordinador.
- **Conjetura B para j ≥ 1:** reformulación exacta (Lema 12: B_j ⟺ D_jP ≥ 0) y condición suficiente H_j = D_jV ≥ 0 (Corolario 13), con fórmula cerrada.
  - Numéricamente H_j ≥ 0 en todo lo calculado (exp14–15), con un margen que parece tender a ≈ 0,035 en t = 1/4.
  - El primer intento con FFT (exp13) mostró negativos en t = 0,1, pero eran ruido numérico; las convoluciones directas los eliminan.
  - Abierto: probar H_j ≥ 0.
- **Cota puntual por bloques diádicos:** reducida a una desigualdad de Harnack (Lema 14), que vale numéricamente con c ≈ 0,45 (exp17).
  - La monotonía por paridad, que daría la cota directamente, es falsa (exp16).
  - Abierto: probar Harnack.

## Intento 11 (2026-12-02): prueba de H_0 ≥ 0 (no cierra)
- Reformulación combinatoria (Lema 15, PRUEBA §10): H_0 ≥ 0 ⟺ v_{2m+2} ≤ v_{2m+1}, sobre bosques planos con peso diádico por profundidad. Margen numérico de 20 % en t = 1/4 (exp18).
- Condición suficiente: Q_2 = (1 + t²yV²)V(1 − tV) ≥ 0, que vale numéricamente.
- No logré una prueba: inyecciones (borrar hoja, fusionar raíces, promover hoja), recursiones de paridad (circulares) y descomposición de V_e en bloques. Tampoco encontré una ruta para Harnack. Queda abierto y paso a otro ítem del PLAN, por decisión del coordinador.
