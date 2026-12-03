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
