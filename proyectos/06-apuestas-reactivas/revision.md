# Revisión independiente — proyecto 06, Teorema 11 (p* < 0,4993) y Lemas 7, 9, Cor. 10

**Fecha:** 2026-12-03. **Revisor:** referee adversarial independiente (IA usada como herramienta de revisión, a pedido de Amadeo).
**Objeto:** `PRUEBA.md` §§1, 3, 5–7; `certificado/` (`comun.py`, `genera.py`, `verifica.py` y los logs); INTENTOS, intento 7.
**Fuente:** bajé la fuente de arXiv:2512.10754 (`survival_reactive_gambling.tex`, la v2 del 22/09/2026). Leí la Prop. `fibbinary`, la fórmula (5.7) (`eq:profile-sum`), el Lema de repetición de bloques, el Cor. de dicotomía y la Prop. `certificate`, con su prueba.
**Script propio:** `experimentos/revision.py`. Se corre con `python experimentos/revision.py certificado/cert_p4993_F1280.npz`. C1–C2 no usan código del autor; C3–C4 importan `comun`/`genera` a propósito, para medir su redondeo contra valores exactos.

## Veredicto por afirmación

| Afirmación | Veredicto |
|---|---|
| (a) Cadena lógica: N(2^{10301}) ≥ 1,0016 en p = 0,4993 ⇒ p* < 0,4993 | **Correcta.** Ver §1. |
| (a) Reducción del problema original a la iteración finita (acarreos, estados (f′, f), escalas, factores 8 y 16, F = 1280, banda) | **Correcta.** Lo deduje a mano y lo comprobé exactamente (C1, C2). |
| (b) Todo es cota inferior: tabla binomial, τ, entradas, fuente, iteración con piso, aritmética por limbs | **Correcto.** En ningún lugar hace falta una cota superior. |
| (c) `verifica.py` es independiente de `genera.py` | **En el código sí; en el modelo no.** Reimplementa sin importar nada, pero codifica la misma definición de la matriz. El modelo lo verifiqué yo por separado (C1–C2). |
| (c) Corrida completa del verificador | **La rehíce: el hash coincide, los 11 tramos dan OK y la cota exacta es > 1** (25 min con 6 procesos). |
| (d) Lema 7, Lema 9, Corolario 10 | **Correctos.** Ver §5. |

**Conclusión: el Teorema 11 es correcto.** Para todo p ∈ [0,4993; 1/2) existe z (z = 2^{10301}) con N(z) > 1. Por lo tanto el umbral cumple p* < 0,4993, con certificado entero exacto. Esto mejora el 0,49998 del paper. La afirmación es una cota superior para p*; la cota inferior rigurosa y la Conjetura A siguen abiertas, como ya dice el README.

## 1. Cadena lógica (a)
1. **Definición.** El paper define 1/Q(x) = Π_{j≥0} V(x^{2^j}) = Σ N(z)x^z, con V = 1/(1 − pq·x·V(x²)), y pregunta "for which p ∈ (0,1/2) does N(z) ≤ 1 hold for every z?". PRUEBA usa exactamente esa N, y la (5.7) que cita es la del paper.
   - Un matiz de índices: el paper escribe Π_{j≥0} C(ℓ_j + ℓ_{j+1}, ℓ_j) y PRUEBA escribe Π_{j≥1} C(α_{j−1} + α_j, α_j). Son el mismo producto por la simetría del binomial.
   - C1 lo comprueba exactamente en t = 6/25, 1/4 y 1/7: la serie del producto, la suma de perfiles (5.7) y mi suma de acarreos de arriba hacia abajo coinciden para N(2^R) con R ≤ 7, y también para varios z no diádicos.
2. **Monotonía.** N(z) es un polinomio en t = p(1−p) con coeficientes ≥ 0, y t es creciente en p ∈ (0, 1/2). Entonces N(2^{10301})(t) > 1 en t₀ = t(0,4993) = 24999951/10⁸ implica N(2^{10301}) > 1 para todo p ∈ [0,4993; 1/2).
3. **Umbral.** El conjunto bueno {p : N(z) ≤ 1 ∀z} es una intersección de cerrados, así que es cerrado en (0, 1/2), y es un intervalo (Prop. 1). Es no vacío, porque t ≤ 1/24 está adentro. Su supremo p* pertenece al conjunto y 0,4993 no, así que **p* < 0,4993, estricto**. Correcto.
4. **De la iteración a N(2^{r+1}).** Para m = 2^R, los acarreos son todos nulos salvo un bloque final [R−L+1, R] con c_R = 1. Lo deduje con la regla de bloques de §1, que verifiqué.
   - Leído de arriba hacia abajo: e_0 = 1, 1 ≤ e_i ≤ 2e_{i−1}, a_i = 2e_{i−1} − e_i (con e_L = 0), |α| = 1 + Σe y producto de binomiales Π_{i=1}^{L−1} C(a_i + a_{i+1}, a_i). Además α_R = 0 y L ≤ R. Sin bloque (L = 0), el término es t.
   - **El modelo del autor, deducido.** El estado (f′, f) = (e_i, e_{i−1}). La transición a (f″, f′) lleva C(n, k), con n = a_i + a_{i+1} = 2f + f′ − f″ y k = a_{i+1} = 2f′ − f″, junto con el factor t^{f′}. La fuente (f″ = 0) lleva C(2f + f′, 2f′)·t^{f′}.
   - **Las escalas.** Las entradas llevan 2^{−n}·4^{f′} y la fuente 2^{−n}. A lo largo de un camino, el producto vale 2^{2E − 2e_{L−1} − (2 + 2E + e_1 − 2e_{L−1})} = 2^{−2−e_1}, con E = Σ_{i≥1} e_i.
   - **De ahí sale exactamente** N(2^R) ⊇ t + t²(1 + 8D(1,1) + 16D(2,1)), con e_1 ∈ {1, 2}. Esa es la fórmula `cota_final`.
   - D_k suma los caminos con ≤ k estados, es decir L ≤ k + 1. Con k = r da L ≤ r + 1 = R, que es la restricción correcta.
   - **C2 lo comprueba sin redondeo.** Con F y banda grandes, la cota matricial calculada con Fractions es **igual** a N(2^{r+1}) para r = 1..6, en t = 6/25 y 1/4.
   - Con la banda del autor y F = 2, 4, 8, 16 queda ≤ N(2^8) y converge a N(2^8) cuando crece F.
5. **Truncación F = 1280 y banda |f′ − f| ≤ ⌊√(81f/4)⌋ + 1.** Sólo eliminan estados, es decir términos ≥ 0. Toda fila y toda columna retenida cumple 1 ≤ f″ ≤ 2f′ (dentro de la banda), así que a, k ≥ 0 y no entra ningún término espurio. La dirección es la correcta: dan una cota inferior.

## 2. Redondeo (b)
- **Tabla binomial.** Bl[n][k] = ⌊(Bl[n−1][k−1] + Bl[n−1][k])/2⌋ ≤ 2⁶²C(n,k)2^{−n}, por inducción: el piso del promedio de cotas inferiores es una cota inferior.
  - C3 lo verifica en **todas** las entradas con n ≤ 194: 0 fallas. El verificador del autor sólo mira 2000 pares, pero la inducción lo cubre igual.
  - En uint64, la suma es ≤ 2⁶³, así que no hay overflow.
- **τ(k) = ⌊2⁶²(4t)^k⌋.** Se calcula exacto con enteros de Python (`(num^k << 62) // den^k`). Como 4t < 1, τ ≤ 2⁶².
- **Entradas y fuente.**
  - Entrada: ⌊Bl·τ/2⁷⁶⌋ ≤ 2⁴⁸·C(n,k)2^{−n}(4t)^{f′}.
  - Fuente: ⌊Bl·τ/2^{76+2f′}⌋ ≤ 2⁴⁸·C 2^{−n} t^{f′}.
  - Las dos son cotas inferiores ≥ 0. Con n ≤ 3F, la tabla con nmax = 3F + 2 alcanza.
- **Iteración.** y_{k+1} = s + ⌊Ty_k/2⁴⁸⌋. Por inducción, y_k ≤ 2⁴⁸D_k: las entradas son ≥ 0 y cotas inferiores, y el piso es monótono.
- **Limbs.** Con T = 2²⁴A₁ + A₀ e y = 2²⁴y₁ + y₀, la expresión de `genera.paso` es A₁y₁ + ⌊(A₁y₀ + A₀y₁ + ⌊A₀y₀/2²⁴⌋)/2²⁴⌋. Es **igual** a ⌊Ty/2⁴⁸⌋, por ⌊(X + ⌊Y⌋)/n⌋ = ⌊(X+Y)/n⌋ con X entero.
  - **Overflow.** En el npz, max y_r = 1,64·10¹⁴ ≈ 2^{47,2}, y y_k es creciente en k (lo comprobé en los puntos de control). Con filas ≤ 325 entradas (B(1280) = 162), todos los productos parciales quedan < 2^{58}. No hay overflow en int64.
  - `verifica.py` hace los mismos productos parciales en int64, así que un overflow sería común a los dos. Por eso conviene esta cota explícita. **Sugiero agregar un `assert y.max() < 2**50` también en `verifica.py`.**
- **Cota final.** Se calcula con Fraction, exacta. Mi recálculo desde el npz da 352403295944076532749783541947/351843720888320000000000000000 = 1,001590407964…, igual al log.
- **Contra el valor exacto (C3).** Con la misma banda y F chicos (p = 0,49, F = 24, r = 60; p = 0,4993, F = 20, r = 40; p = 1/2, F = 16, r = 50), la iteración entera del autor queda ≤ el valor exacto en Fractions. La diferencia es ~5·10⁻¹³.
- **En ningún paso hace falta una cota superior.** Todo el argumento es "cota inferior > 1".

## 3. Casos predecibles (c)
Con la iteración entera del autor:
- p = 0,45, F = 80, r = 400 da 0,584915, es decir **< 1: el certificado falla, como debe**. Coincide con la tabla de INTENTOS (0,5849).
- p = 0,495, F = 160, r = 3000 da 0,840864, contra 0,8409 en la tabla.

## 4. Independencia y corrida del verificador (c)
- **Código.** `verifica.py` no importa `genera`/`comun`. Reconstruye la matriz con enteros de Python y compara el hash. Rehace los 11 tramos entre puntos de control, desde y_0 = 0 (lo verifica con un assert), con la combinación final en enteros exactos. Recalcula la cota con Fraction. La cadena de tramos es una verificación completa: cada y_b se recalcula a partir del y_a ya verificado.
- **Modelo.** Comparte la definición de la matriz, y lo dice en su docstring ("ver comun.py del generador"). Así que no verifica que la matriz represente N. Ese hueco lo cubren mis C1–C2, que no usan su código.
- **Corrida propia** (03/12/2026, `verifica.py cert_p4993_F1280.npz 6`, 25 min). El npz tiene sha256 d68e612f…, igual al registrado.
  - El hash de la matriz coincide.
  - Los 11 tramos (0→1000, …, 10000→10300) dan OK.
  - La cota da N(2^10301) ≥ 1,001590407964 > 1, y la salida es "todo verificado: True".

## 5. Lemas 7, 9 y Corolario 10 (d)
**Lema 7: correcto.**
- V(1) = 1/q, porque V = φ_p/q y φ_p(1) = 1, y δ(1) = p/q.
- La identidad 1/V(x) − 1/V(1) = t[(1−x)V(1) + x(V(1) − V(x²))] es correcta.
- La cota ≤ t[u/q + δ(2u)] usa 1 − x² = 2u − u² ≤ 2u y δ creciente.
- El lado izquierdo es δ(u)/(V(x)V(1)) ≥ q²δ(u), y t/q² = p/q.
- La iteración hasta 2^m u ∈ (1/2, 1] usa 2p/q > 1 ⇔ p > 1/3, 2^m ≤ 1/u y (p/q)^m = 2^{−sm} < (2u)^s. Da exactamente la C del enunciado.
- La cola: τ(A)(1 − (1−u)^A) ≤ δ(u), con u = 1/A, y (1 − 1/A)^A ≤ e^{−1}.

**Lema 9: correcto.**
- La parte impar de V = 1 + t·x·V(x²)V(x) es t·x·V(x²)V_e(x²), así que V_o = t·V·V_e.
- De ahí, N(z+1) = Σ_b v_{2b+1}N(z/2 − b) = tΣ_i v_i Σ_j v_{2j} N(z/2 − i − j), y Σ_j v_{2j}N(y − j) = N(2y) por P(x) = V(x)P(x²).

**Corolario 10: correcto.**
- Para z = 2y′: N(z+1) = Σ_j v_{2j}M(y′ − j) y N(z) = Σ_j v_{2j}N(y′ − j), con v ≥ 0. Entonces M ≤ N implica N(z+1) ≤ N(z).
- Además M = [x^y] tV²P(x²) y N = [x^y] VP(x²), y P(x²) tiene coeficientes ≥ 0. Por eso t(v*v)_a ≤ v_a basta.
- Está bien rotulado como "caso j = 0 de la Conjetura B" y no como prueba de la conjetura.

## 6. Observaciones menores
1. PRUEBA §7 dice "§3 (cadena de acarreos) y la construcción de comun.py dan una cota inferior". Conviene escribir en PRUEBA, en dos líneas, la deducción de §1 punto 4: el estado (e_i, e_{i−1}), los n y k, y el factor 2^{−2−e_1} que produce el 8 y el 16. Hoy sólo está implícita en el docstring de `comun.py`.
2. Agregar en `verifica.py` el assert de que y < 2⁵⁰ (ver §2).
3. El npz queda fuera de git. Se regenera de forma determinista en unos 50 minutos y su sha256 (d68e612f…) coincide con el registrado.
