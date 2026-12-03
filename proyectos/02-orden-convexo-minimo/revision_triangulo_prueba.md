# Revisión independiente — `triangulo_prueba.md` (proyecto 02, commit d12de9c)

**Qué se revisó:** `triangulo_prueba.md` en d12de9c, la prueba propia de (T): par, impar y reducción de n ≥ 4 a n = 3. También `experimentos/tri_06_prueba_T.py`, del que usé sólo la salida que cita el texto.

**Quién:** revisión asistida por IA, hecha por un agente de IA independiente que no participó en la prueba. Es el mismo agente que escribió `revision_triangulo.md`, donde está el error de pesos de la prueba de arXiv. El trabajo es de Amadeo Rodríguez Ribas (FCE-UBA, ORCID 0009-0006-9363-9605). La IA no es autora. (2026-12-03)

**Código propio:** `experimentos/revision_triangulo_prueba.py`, con salida en `experimentos/revision_triangulo_prueba_salida.txt`.
- Lo escribí a partir del texto (§2, §4–§6), sin leer `tri_06`.
- Además de las marginales finales, comprueba en exacto (Fraction) la suma y las marginales de **cada pieza**, tal como el texto las afirma, en cada llamada recursiva.

## Veredicto

**Se acepta (T): el caso par para todo n, el caso impar para n = 3 y la reducción.**
- Rehice a mano todas las cuentas de marginales y de pesos.
- El código propio no encontró ninguna falla.
- Las observaciones son de redacción (§7).

| Punto | Veredicto |
|---|---|
| (1) Parametrización a, b, c y exhaustividad y disjunción de los cinco casos | Correcto |
| (2) Caso c = 0 | Correcto |
| (2) Caso Cic, a = b = c | Correcto |
| (2) Caso S, c < b | Correcto: pesos, piezas, marginales e instancia menor |
| (2) Caso E1, b = c = 1 < a | Correcto, con n par y con n impar |
| (2) Caso E, 2 ≤ b = c < a | Correcto: pesos, piezas, marginales e instancia menor |
| (2) Buena fundación de la inducción | Correcta: la longitud total baja 2 en S y 4 en E |
| (3) Lema P (Pólya) y Corolario B | Correcto |
| (4) Reducción n ≥ 4, ejemplo (1,1,1,3) y caso impar | Correcto |
| (5) Verificación exacta propia | Todo bien: 3311 pares con C ≤ 40, 550 impares con C ≤ 20, 777 con n = 4 (ℓ ≤ 12), 607 con n = 5 (ℓ ≤ 8) y 30 al azar sin ordenar con n = 4, 5, 6 |
| (6) De qué depende D_L | (A1) queda [D] por esta prueba; (A2) sigue [C] |

## 1. Parametrización y casos

- Con s = (A+B+C)/2, a = s−A, b = s−B y c = s−C se tiene A = b+c, B = c+a y C = a+b. Las tres cuentas dan bien, por ejemplo b + c = 2s − B − C = A.
- A ≤ B ≤ C equivale a a ≥ b ≥ c, y C ≤ A+B equivale a c ≥ 0. Sin ordenar, el triángulo equivale a a, b, c ≥ 0.
- **Exhaustivos y disjuntos.**
  - O c = 0, o c ≥ 1.
  - Con c ≥ 1, o c < b (S) o c = b.
  - Con c = b, o a = c (Cic) o a > c.
  - Con a > c, o c = 1 (E1) o c ≥ 2 (E).
  
  Es un árbol de decisión, así que los casos son disjuntos. En el texto, la frase "Si c ≥ 1, o c < b (caso S), o c = b; …" se lee mal (ver §7), pero la tabla de condiciones es correcta.
- **Relación con las longitudes.** c < b equivale a B < C, porque C − B = b − c. Con b = c, también B = C.

## 2. Los casos

### c = 0
C = A+B. Es la pieza de borde con l = 0 y s = (A+B+C)/2 = 0 + (A+B+C)/2. Cubre la base A+B+C = 0. ✓

### Cic (A = B = C = 2m)
- X = i y Y = (i+m) mod (2m+1) son biyecciones de {0,…,2m}.
- Z = 2m − 2i para i ≤ m, que recorre los pares; Z = 4m+1−2i para i ≥ m+1, que recorre los impares 1, …, 2m−1.

Las tres marginales son uniformes y la suma es 3m. ✓ El ejemplo con m = 2 da bien.

### S (1 ≤ c < b ≤ a)
- **P0.** X ∈ [b..b+c] = [b..A] y Y = s−X ∈ [s−b−c..s−b] = [a..a+c] = [a..B], con Z ≡ 0. Las longitudes son (c, c, 0) y la suma es s. ✓
- **P1.** X ∈ [0..c], Y = c−X y Z ≡ C, con suma c + a + b = s. ✓
- **Q1.** Las longitudes son (b−c−2, a+c, a+b−2), con (b−c−2) + (a+c) = a+b−2.
  - Condición de suma del Corolario B: l + L/2 = (c+1) + 0 + 1 + (2a+2b−4)/2 = a+b+c = s. ✓
- **Q2.** Es simétrica a Q1. ✓
- **Pesos omitidos.** Si b = c+1, el peso w1 es 0. Si a = c+1, el peso w2 es 0, y entonces también b = c+1.
- **R.** La instancia (A, B, C−2) tiene suma s−1 y parámetros (a−1, b−1, c+1). Los tres son ≥ 0 porque b > c ≥ 1 da b ≥ 2. Desplazar Z en 1 devuelve la suma s. ✓
- **Pesos.** Con D = (C+1)(c+1):
  - suman 2/(C+1) + (a+b−2c−2)/D + 1 − (a+b)/D = 1 + 2/(C+1) − 2(c+1)/D = 1; ✓
  - w3 = 1 − C/D ≥ 0. ✓
- **Marginal de Z.** El 0 lo pone sólo P0 y el C sólo P1, cada uno con 1/(C+1). Al interior le toca (1 − 2/(C+1))/(C−1) = 1/(C+1). ✓
- **Marginal de X.**
  - P1, Q1 y P0 ponen 1/D en [0..c], [c+1..b−1] y [b..A], que parten {0..A} porque c < b.
  - w2 + w3 = 1 − (C−a+c+1)/D = 1 − (b+c+1)/D = 1 − (A+1)/D.
  - Total por punto: 1/D + 1/(A+1) − 1/D. ✓
- **Marginal de Y.** Es análoga: w1 + w3 = 1 − (a+c+1)/D = 1 − (B+1)/D. ✓

### E1 (A = 2, B = C = n = a+1 ≥ 3)
- X = 1 + σ(y) − y ∈ {0, 1, 2}, y Y y Z son uniformes porque σ es biyección.
- **n impar.** M1 es un emparejamiento perfecto de las n+1 posiciones. La mezcla ⅓·Id + ⅔·M1 da ⅓ a cada valor de d.
- **n par.** n ≥ 4, M1 fija n, M2 fija 0, y cada una tiene n/2 transposiciones.
  - P(d = +1) = 2 · (n+1)/(3n) · (n/2)/(n+1) = 1/3.
  - P(d = 0) = (n−2)/(3n) + 2 · (n+1)/(3n) · 1/(n+1) = 1/3. ✓
- **Pesos.** Son ≥ 0, y (n−2)/(3n) ≥ 0 porque n ≥ 3. ✓

### E (A = 2c, B = C = n = a+c, s = n+c, 2 ≤ c < a)
- **E1 y E2.**
  - E1: X ∈ [0..c−1], Y = c − X ∈ [1..c] y Z = n, con suma c + n = s.
  - E2: X ∈ [c+1..2c] y Y = s − X ∈ [s−2c..s−c−1] = [a..n−1], con Z = 0.
- **E3, E4 y E5.** E3 y E4 son E1 y E2 con Y y Z intercambiadas. E5 tiene X ≡ c, Y ~ U_n y Z = n − Y. ✓
- **QY.** Las longitudes son (2c, a−c−2, n−2), con 2c + a−c−2 = n−2.
  - Condición de suma: 0 + (c+1) + 1 + (2c + a−c−2 + n−2)/2 = c + 2 + n − 2 = s. ✓
  - QZ es simétrica.
  - Con a = c+1, q = 0.
- **R.** La instancia (2c, n−2, n−2) tiene suma s−2 y parámetros (a−2, c, c).
  - Son ≥ 0 porque a ≥ c+1 ≥ 3.
  - La instancia puede quedar desordenada: con a = c+1 es (2c, 2c−1, 2c−1). Eso está cubierto por "se permuta".
- **Pesos.**
  - Suman e·(4c + 2 + 2(a−c−1) + ac − 2a + c² − c + 2) = e·(c(a+c+1) + 2) = 1. ✓
  - ρ = e·(a(c−2) + c(c−1) + 2) > 0 para c ≥ 2.
  - Con c = 1, ρ = (2−a)e < 0 si a ≥ 3. Por eso c = 1 va aparte, en E1. ✓
- **Marginal de X.**
  - [0..c−1] recibe e de E1 y e de E3, porque cada una pone ce/c.
  - [c+1..2c] recibe e de E2 y e de E4.
  - c recibe 2e de E5.
  - QY, QZ y R son uniformes en {0..2c}.
  
  Cada punto recibe lo mismo, así que la marginal es uniforme. ✓
- **Marginal de Y.**
  - y = 0 recibe ce de E4 y 2e/(n+1) de E5. E2 no llega a 0 porque a ≥ 3, y E1 tampoco porque empieza en 1. Total e·(c(n+1)+2)/(n+1) = 1/(n+1).
  - y = n se trata igual, con E3.
  - En el interior, E1, QY y E2 ponen densidad e en [1..c], [c+1..a−1] y [a..n−1], que lo parten porque c < a. E5, QZ y R son constantes en el interior. ✓

### Inducción
- La longitud total baja 2 en S y 4 en E.
- c = 0, Cic y E1 no llaman a la recursión.
- Las instancias menores cumplen el triángulo y la paridad, y el ordenamiento se rehace permutando.

Es una inducción bien fundada en A+B+C. ✓

## 3. Lema P y Corolario B

- **Lema P.** La integral Beta da (x+y)!(p+q−x−y)!/(p+q+1)!, y de ahí sale la fórmula de π.
  - Las marginales salen de ∫ C(k,x)θ^x(1−θ)^{k−x} dθ = 1/(k+1).
  - Dado θ, X+Y ~ Bin(p+q, θ), así que X+Y ~ U_{p+q}. ✓
  - Lo comprobé en exacto para p, q ≤ 8.
- **Condicional hipergeométrica.** Es correcta.
- **Corolario B.**
  - La hipótesis de suma da s = l_i + l_j + l_k + L_k.
  - Entonces X_k = l_k + (L_k − (U+V)), que es uniforme en el intervalo J_k.
  - Así la pieza tiene suma constante y marginales uniformes en los intervalos. ✓
- **Casos degenerados.** Con L_i = 0 o L_i = L_j = 0 la pieza se arma con la misma fórmula, porque π con p = 0 es la antítona. ✓

## 4. Reducción de n ≥ 4, ejemplo y caso impar

- **Fusión.** Si ℓ′ = ℓ_1 + ℓ_2 > ℓ_n, entonces ℓ′ ≤ ℓ_3 + ℓ_4 ≤ resto, lo que usa n ≥ 4 y que se fusionan las dos más chicas. Si el máximo sigue siendo ℓ_n, la desigualdad es la misma de antes.
- **Pegado.** Como W ~ U_{ℓ′} es la ley de X+Y bajo π, sortear X_1 con la hipergeométrica reproduce π exactamente. ✓
- **Ejemplo (1,1,1,3).**
  - La fusión de las dos más chicas da (2,1,3), que es válida.
  - Fusionar 1 y 3 da (4,1,1), con 4 > 2, que no es válida.
  - El script lo confirma y además arma la JM de (1,1,1,3). ✓
- **Caso impar.**
  - La terna (A+1, B, C) es par y cumple el triángulo. Si A+1 > C, entonces A = B = C, que es impar y ≥ 1, y A+1 ≤ 2A.
  - P(X = x) = [(A+1−x) + (x+1)]/((A+2)(A+1)) = 1/(A+1).
  - Bordes: con X′ = 0, E = 0; con X′ = A+1, E = 1. Así X ∈ [0..A].
  - Las sumas caen en {m−½, m+½}.
  - La necesidad, C ≤ A+B+1, es correcta. ✓

## 5. Verificación exacta propia

```
Lema P: p,q <= 8 ok
(T) par, A<=B<=C<=40: 3311 ternas ok; casos (memo, incluye recursion): {'c0': 441, 'cic': 20, 'E1': 38, 'S': 2470, 'E': 342}
(T) impar, C<=20: 550 ternas ok
n=4, l<=12: 777 familias ok
n=5, l<=8: 607 familias ok
muestra al azar sin ordenar n=4,5,6: 30 familias ok
(1,1,1,3): fusion 1+1 -> (2, 1, 3) poligono True ; fusion 1+3 -> (4, 1, 1) poligono False
(1,1,1,3) JM ok
```

- Los conteos coinciden con los de `triangulo_prueba.md` §7: 3311 ternas, 2470 de S, 342 de E, 38 de E1, 20 de Cic y 441 de borde; 550 impares; 777 con n = 4.
- El pedido era C ≤ 30. Corrí C ≤ 40.
- La corrida tardó unos 2 minutos, con un solo proceso.

## 6. De qué depende ahora D_L para L general

- **(A1).** Familias de uniformes con k_i ≤ L ≤ m = Σk_i/2, que cumplen el polígono. Quedan **[D]**:
  - con m entero, por (T, par) para todo n (§4–§5 de `triangulo_prueba.md`);
  - con m semientero y n = 3, por §6;
  - con m semientero y cualquier n, agregando U_1 como en `triangulo_uniformes.md` §3. La familia aumentada cumple el polígono y tiene suma par, y se usa (T, par) con n+1 componentes.
  
  Ya no hace falta la cita de Perchet–Rigollet–Le Gouic.
- **(A2).** Una componente λU_a + (1−λ)U_b. Sigue **abierto como prueba**.
  - Las movidas m1 y m2 y el Lema R [D] lo reducen a las bases (A2-3) y (A2-4\*).
  - Esas bases están sólo verificadas [C] en los rangos de `triangulo_uniformes.md` §5.
  - Las movidas usan (T, par) con n = 3, que ahora está [D].
- **En resumen.** D_L para todo L está [C] y es equivalente a (A2-3) más (A2-4\*). Con L = 2, …, 5 está probado por verificación finita, en `DL.md` y `revision_DL.md`.

## 7. Observaciones de redacción (no cambian nada)

1. **§4, frase de exhaustividad.** "Si c ≥ 1, o c < b (caso S), o c = b; …" debería decir "Si c ≥ 1: o c < b (S), o c = b; en ese caso, …".
2. **§4.3, n par.** El corchete [(n−2)(n+1)/(3n) + 2(n+1)/(3n)]/(n+1) mezcla pesos con conteos de puntos fijos. Es más claro escribir P(d = 0) = (n−2)/(3n) + 2·(n+1)/(3n)·1/(n+1).
3. **§4.4, R.** Conviene anotar que la instancia (2c, n−2, n−2) puede quedar desordenada (con a = c+1, n−2 < 2c), y que eso se resuelve permutando.
4. **Encabezado.** "Falta revisión independiente" ya se puede reemplazar por la referencia a este archivo. En `triangulo_uniformes.md` §7, la fila de (T, impar) dice "certificado para C ≤ 12"; ahora está construido y verificado en exacto para C ≤ 20.
