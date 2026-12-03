# Prueba propia y completa de (T): uniformes discretas mezclables

Autor: Amadeo Rodríguez Ribas (FCE-UBA, ORCID 0009-0006-9363-9605). La IA se usó para buscar literatura, revisar la prueba de arXiv, ajustar los pesos y escribir la verificación exacta.

Archivo nuevo (2026-12-03). Complementa `triangulo_uniformes.md` §1–§2. **Estado: [D] con verificación exacta [N] de la construcción para todo A ≤ B ≤ C ≤ 40. Revisado:** chequeo independiente asistido por IA (`revision_triangulo_prueba.md`, de35131). La revisión re-implementó la construcción desde el texto y la verificó exactamente: ternas pares hasta C ≤ 40, impares hasta 20, y familias con n = 4 y n = 5. Las cuatro correcciones de redacción se aplicaron el 2026-12-03.

## 0. Por qué hace falta

- (T) está enunciado como Prop. 15 de Perchet, Rigollet y Le Gouic (Operations Research 72(5), 2024; arXiv:2202.07318).
- La revisión de `triangulo_uniformes.md` (`revision_triangulo.md`) encontró que la prueba de arXiv v3 **no está completa**:
  - en el caso 1 (A = B = C) los pesos dados suman más que 1 (8/7 con ℓ = 6, 29/27 con ℓ = 8);
  - los casos 2 y 3 tienen erratas;
  - en ninguno de los tres casos se verifican las marginales de las piezas.
- La versión de arXiv v2 (31/05/2022, la que sirve NSF-PAR) tiene la misma prueba. La versión publicada en OR no la pude ver (sección 7).
- Acá va una prueba completa, con todas las marginales verificadas.
  - Sigue la idea de sus casos 2 y 3: pelar los extremos de la coordenada más larga, más piezas de Pólya, más una instancia menor.
  - Los pesos son nuevos, deducidos de las marginales.
  - Para A = B = C y para un subcaso de A < B = C uso construcciones explícitas por permutaciones, distintas de las suyas.

## 1. Enunciados

Notación:
- U_k es la uniforme en {0,…,k}, e I[u..v] la uniforme en {u,…,v}.
- Una familia es **JM con suma s** si tiene un acoplamiento con X_1 + … + X_n ≡ s.
- La **condición del polígono** para longitudes ℓ_1,…,ℓ_n es max ℓ_i ≤ Σ_{j≠i} ℓ_j.

**Teorema (T, par).** Sean ℓ_1,…,ℓ_n ≥ 0 con Σℓ_i par. Entonces (U_{ℓ_1},…,U_{ℓ_n}) es JM con suma Σℓ_i/2 si y sólo si vale el polígono.

**Teorema (T, impar).** Sean 0 ≤ A ≤ B ≤ C con A+B+C impar y m = (A+B+C)/2. Hay un acoplamiento de (U_A, U_B, U_C) con X+Y+Z ∈ {m−½, m+½} si y sólo si C ≤ A+B+1.

## 2. Herramientas

**Lema 1 (mezcla con pesos comunes).** Supongamos que, para cada pieza r, (P_1^r,…,P_n^r) es JM con la misma suma s. Si w_r ≥ 0 y Σw_r = 1, entonces (Σ_r w_r P_1^r, …, Σ_r w_r P_n^r) es JM con suma s.
- Se mezclan los acoplamientos con los pesos w_r.

**Lema P (Pólya).** Sean p, q ≥ 0 y

  π(x, y) = C(p,x) C(q,y) / ((p+q+1) · C(p+q, x+y)),  con 0 ≤ x ≤ p y 0 ≤ y ≤ q.

Entonces π es una probabilidad con marginales U_p y U_q, y X+Y ~ U_{p+q}.

*Prueba.* Por la integral Beta,

  ∫₀¹ C(p,x) θ^x (1−θ)^{p−x} · C(q,y) θ^y (1−θ)^{q−y} dθ = C(p,x) C(q,y) · (x+y)! (p+q−x−y)! / (p+q+1)! = π(x,y).

Es decir, π es la ley de (Bin(p,θ), Bin(q,θ)), condicionalmente independientes, con θ ~ U[0,1]. Las tres afirmaciones salen de ∫₀¹ C(k,x) θ^x (1−θ)^{k−x} dθ = 1/(k+1), aplicado con k = p, q y p+q. ∎

*Condicional de Pólya.* Dado X+Y = w, la ley de X es hipergeométrica:

  P(X = u | X+Y = w) = C(p,u) C(q,w−u) / C(p+q,w).

Sale de dividir π por 1/(p+q+1).

**Corolario B (pieza de borde).** Sean intervalos J_i = {l_i,…,l_i+L_i}, i = 1, 2, 3, tales que:
- la longitud mayor es la suma de las otras dos: L_k = L_i + L_j;
- l_1 + l_2 + l_3 + (L_1+L_2+L_3)/2 = s.

Entonces (Unif J_1, Unif J_2, Unif J_3) es JM con suma s.

*Prueba.* Tomo X_i = l_i + U y X_j = l_j + V, con (U, V) ~ π para (p, q) = (L_i, L_j), y X_k = s − X_i − X_j.
- La segunda hipótesis dice s = l_i + l_j + l_k + L_k.
- Entonces X_k = l_k + (L_k − (U+V)), y L_k − (U+V) ~ U_{L_k}. ∎

Casos degenerados que también son "piezas de borde":
- L_i = 0: una coordenada fija y las otras dos antítonas, uniformes en intervalos de igual largo;
- L_i = L_j = 0: un punto.

**Parametrización.** Sea A ≤ B ≤ C con A+B+C par y s = (A+B+C)/2. Defino

  a = s−A,  b = s−B,  c = s−C.

Son enteros, a ≥ b ≥ c, y A = b+c, B = c+a, C = a+b.
- El triángulo C ≤ A+B equivale a c ≥ 0.
- Para cualquier terna, sin ordenar, el triángulo equivale a que los tres parámetros sean ≥ 0. Esto se usa para ver que las instancias menores son válidas.

## 3. Necesidad

**Caso par.** Si (X, Y, Z) es JM con suma s, entonces s = E(X+Y+Z) = (A+B+C)/2. El evento {Z = C} tiene probabilidad positiva, y en él X+Y = s − C ≥ 0. Por lo tanto C ≤ A+B.
- Con n componentes es igual: en {X_n = ℓ_n}, la suma de las demás es s − ℓ_n ≥ 0.

**Caso impar** (corrección de la revisión). En {Z = C}, X+Y = S − C ≥ 0 para algún valor S de la suma. Como S ≤ m + ½, queda C ≤ m + ½ = (A+B+C+1)/2, es decir C ≤ A+B+1.

## 4. Suficiencia para n = 3, caso par

Inducción en A+B+C. En cada paso, A ≤ B ≤ C son las longitudes ordenadas; una terna sin ordenar se trata permutando las coordenadas. Los casos son exhaustivos:

| caso | condición | construcción |
|---|---|---|
| 0 | c = 0 | pieza de borde |
| Cic | a = b = c ≥ 1 | permutación cíclica |
| S | 1 ≤ c < b | picos de Z, dos piezas de Pólya, instancia (A, B, C−2) |
| E1 | b = c = 1 < a | identidad y emparejamientos |
| E | 2 ≤ b = c < a | picos de Y y Z, pieza X ≡ c, dos piezas de Pólya, instancia (2c, n−2, n−2) |

Los casos forman un árbol de decisión. Como c ≤ b ≤ a, cada terna cae en exactamente una hoja:
- si c = 0, caso 0;
- si c ≥ 1 y c < b, caso S;
- si c ≥ 1 y c = b, y además a = c, caso Cic;
- si c ≥ 1, c = b y a > c, caso E1 cuando c = 1 y caso E cuando c ≥ 2.

### 4.0 Caso c = 0

C = A+B. Es la pieza de borde con l = (0, 0, 0) y L = (A, B, C). En particular, esto cubre A+B+C = 0, la base de la inducción.

### 4.1 Caso Cic: A = B = C = 2m, m ≥ 1, s = 3m

Defino, para i ∈ {0,…,2m} con probabilidad 1/(2m+1) cada uno:

  X = i,  Y = (i+m) mod (2m+1),  Z = 3m − X − Y.

- Si i ≤ m: Y = i+m, y Z = 2m − 2i recorre {0, 2, …, 2m}.
- Si i ≥ m+1: Y = i−m−1, y Z = 4m+1−2i recorre {1, 3, …, 2m−1}.

X, Y y Z son biyecciones de {0,…,2m}, así que las tres marginales son U_{2m}. ∎

Por ejemplo, con m = 2 los puntos son (0,2,4), (1,3,2), (2,4,0), (3,0,3), (4,1,1).

### 4.2 Caso S: 1 ≤ c < b ≤ a, es decir B < C

Sea D = (C+1)(c+1). Las piezas, todas con suma s, son:

| pieza | X | Y | Z | peso |
|---|---|---|---|---|
| P0 | I[b..b+c] | s − X ∈ I[a..a+c] | ≡ 0 | 1/(C+1) |
| P1 | I[0..c] | c − X ∈ I[0..c] | ≡ C | 1/(C+1) |
| Q1 | I[c+1..b−1] | U_B | I[1..C−1] | w1 = (b−c−1)/D |
| Q2 | U_A | I[c+1..a−1] | I[1..C−1] | w2 = (a−c−1)/D |
| R | U_A | U_B | 1 + U_{C−2} | w3 = 1 − C/D |

**Por qué cada pieza es JM con suma s.**
- P0 y P1 son piezas de borde con longitudes (c, c, 0). Las sumas son b + (s−b) + 0 = s y c + C = s.
- Q1 tiene longitudes (b−c−2, a+c, a+b−2), y (b−c−2) + (a+c) = a+b−2. La suma de las medias es (b+c)/2 + (a+c)/2 + (a+b)/2 = s. Es pieza de borde.
- Q2 tiene longitudes (b+c, a−c−2, a+b−2), con la misma cuenta. Es pieza de borde.
- Q1 aparece sólo si b ≥ c+2. Si b = c+1, su peso es 0 y se omite. Q2 aparece si a ≥ c+2.
- R es (X, Y, Z′+1), con (X, Y, Z′) un acoplamiento de (T) para (A, B, C−2) con suma s−1.
  - Sus parámetros son (a−1, b−1, c+1), todos ≥ 0 porque b > c ≥ 1 implica a ≥ b ≥ 2.
  - La longitud total baja en 2, así que vale la hipótesis inductiva.

**Pesos.**
- Todos son ≥ 0: b ≥ c+1, a ≥ c+1 y D > C.
- Suman 1: 2/(C+1) + (a+b−2c−2)/D + 1 − (a+b)/D = 2/(C+1) − 2(c+1)/D + 1 = 1.

**Marginal de Z.**
- Z = 0 sólo aparece en P0, con masa 1/(C+1). Z = C sólo aparece en P1, con masa 1/(C+1).
- Cada z ∈ {1,…,C−1} recibe (w1+w2+w3)/(C−1) = (1 − 2/(C+1))/(C−1) = 1/(C+1).

**Marginal de X.**
- Los intervalos [0..c], [c+1..b−1] y [b..b+c] parten {0,…,A}, porque c < b. En ellos P1, Q1 y P0 ponen densidad 1/D cada una: Q1 pone w1/(b−c−1) = 1/D.
- Q2 y R ponen (w2+w3)/(A+1) en todo punto. Como w2 + w3 = 1 − (C−a+c+1)/D = 1 − (A+1)/D, cada x recibe

  1/D + 1/(A+1) − 1/D = 1/(A+1).

**Marginal de Y.** Es igual que la de X.
- [0..c] (de P1), [c+1..a−1] (de Q2, con w2/(a−c−1) = 1/D) y [a..a+c] (de P0) parten {0,…,B}, porque c < a.
- w1 + w3 = 1 − (B+1)/D. Cada y recibe 1/(B+1).

Por el Lema 1, la mezcla es JM con suma s y tiene marginales U_A, U_B, U_C. ∎

### 4.3 Caso E1: b = c = 1 < a; A = 2, B = C = n := a+1 ≥ 3, s = n+1

Sea σ una permutación de {0,…,n} con |σ(y) − y| ≤ 1. Defino

  Y = y uniforme,  Z = n − σ(y),  X = s − Y − Z = 1 + σ(y) − y ∈ {0, 1, 2}.

Y y Z son uniformes porque σ es biyección. Falta que d = σ(Y) − Y tome los valores −1, 0, 1 con probabilidad 1/3 cada uno. Uso tres permutaciones:
- Id: la identidad;
- M1 = (0 1)(2 3)…;
- M2 = (1 2)(3 4)….

**Si n+1 es par.** M1 es un emparejamiento perfecto: (n+1)/2 puntos con d = +1 y otros tantos con d = −1. Mezclo (1/3)·Id + (2/3)·M1. Entonces P(d=0) = 1/3 y P(d = ±1) = (2/3)(1/2) = 1/3.

**Si n es par.** M1 fija n y M2 fija 0; cada una tiene n/2 transposiciones. Mezclo con pesos

  (n−2)/(3n) · Id + (n+1)/(3n) · M1 + (n+1)/(3n) · M2,

todos ≥ 0 porque n ≥ 3. Entonces:
- P(d = +1) = 2 · (n+1)/(3n) · (n/2)/(n+1) = 1/3, y lo mismo para d = −1;
- P(d = 0) = (peso de Id)·1 + (peso de M1 + peso de M2)·1/(n+1). La identidad fija los n+1 puntos y cada M_i fija uno. Queda (n−2)/(3n) + 2·(n+1)/(3n)·1/(n+1) = (n−2)/(3n) + 2/(3n) = 1/3.

Así X ~ U_2. ∎

### 4.4 Caso E: 2 ≤ b = c < a; A = 2c, B = C = n := a+c, s = n+c

Sea e = 1/(c(n+1) + 2). Las piezas, todas con suma s, son:

| pieza | X | Y | Z | peso |
|---|---|---|---|---|
| E1 | I[0..c−1] | c − X ∈ I[1..c] | ≡ n | c·e |
| E2 | I[c+1..2c] | s − X ∈ I[a..n−1] | ≡ 0 | c·e |
| E3 | I[0..c−1] | ≡ n | c − X ∈ I[1..c] | c·e |
| E4 | I[c+1..2c] | ≡ 0 | s − X ∈ I[a..n−1] | c·e |
| E5 | ≡ c | U_n | n − Y | 2e |
| QY | U_{2c} | I[c+1..a−1] | I[1..n−1] | q = (a−c−1)e |
| QZ | U_{2c} | I[1..n−1] | I[c+1..a−1] | q |
| R | U_{2c} | 1 + U_{n−2} | 1 + U_{n−2} | ρ = (ac − 2a + c² − c + 2)e |

**Por qué cada pieza es JM con suma s.**
- E1–E5 son piezas de borde degeneradas, con una coordenada fija.
  - Sumas: c + n, (c+1) + (s−c−1) + 0, etc. Todas dan s.
  - En E2: s − 2c = a y s − (c+1) = a+c−1 = n−1.
- QY tiene longitudes (2c, a−c−2, n−2), y 2c + (a−c−2) = n−2. La suma de las medias es c + n/2 + n/2 = s. Es pieza de borde. QZ es simétrica.
- QY y QZ aparecen si a ≥ c+2. Si a = c+1, q = 0 y se omiten.
- R es (X, Y′+1, Z′+1), con (X, Y′, Z′) un acoplamiento de (T) para (2c, n−2, n−2) con suma s−2.
  - Sus parámetros son (a−2, c, c), todos ≥ 0 porque a ≥ c+1 ≥ 3.
  - La longitud total baja en 4.
  - La terna (2c, n−2, n−2) puede salir desordenada: si a−2 < c, entonces 2c > n−2. Igual que las demás instancias menores (también R en el caso S), se trata permutando las coordenadas; la hipótesis inductiva vale para cualquier orden.

**Pesos.**
- q ≥ 0 porque a ≥ c+1.
- ρ = [a(c−2) + c(c−1) + 2]·e > 0 porque c ≥ 2. Con c = 1 sería (2−a)·e, que es negativo si a ≥ 3; por eso c = 1 va aparte, en E1.
- Suman 1: 4ce + 2e + 2(a−c−1)e + (ac − 2a + c² − c + 2)e = e·(c(a+c+1) + 2) = e·(c(n+1) + 2) = 1.

**Marginal de X.** Hay que ver que todos los valores reciben lo mismo.
- Si x ∈ [0..c−1], recibe 2e: E1 y E3 ponen ce/c cada una.
- Si x ∈ [c+1..2c], recibe 2e, de E2 y E4.
- Si x = c, recibe 2e, de E5.
- QY, QZ y R suman la misma constante en todo x.

Como la masa total es 1, cada x recibe 1/(2c+1).

**Marginal de Y.** La de Z es simétrica, intercambiando E1↔E3, E2↔E4 y QY↔QZ; R y E5 son simétricas.
- **y = 0.** Sólo E4 (masa ce) y E5 (2e/(n+1)) ponen masa: QY, QZ y R no tocan 0, y E1, E2 tampoco porque a ≥ c+1. Da e·(c(n+1) + 2)/(n+1) = 1/(n+1).
- **y = n.** Igual, con E3 y E5.
- **y ∈ {1,…,n−1}.** Los intervalos [1..c], [c+1..a−1] y [a..n−1] parten {1,…,n−1}.
  - En ellos E1, QY y E2 ponen densidad e: QY pone q/(a−c−1) = e.
  - Además E5, QZ y R ponen 2e/(n+1) + (q+ρ)/(n−1) en todo punto.
  - Entonces todos los y interiores reciben lo mismo. Como la masa total es 1 y los extremos llevan 1/(n+1) cada uno, cada interior recibe (1 − 2/(n+1))/(n−1) = 1/(n+1).

Por el Lema 1, listo. ∎

## 5. Reducción de n ≥ 4 a n = 3

Sean ℓ_1 ≤ ℓ_2 ≤ … ≤ ℓ_n, con n ≥ 4, Σℓ_i par y el polígono. Fusiono **las dos más chicas**: ℓ′ = ℓ_1 + ℓ_2.

**La familia (ℓ′, ℓ_3, …, ℓ_n) cumple el polígono.** El máximo es ℓ_n o ℓ′.
- Si es ℓ_n: ℓ_n ≤ ℓ′ + ℓ_3 + … + ℓ_{n−1} es la misma desigualdad de antes.
- Si es ℓ′ > ℓ_n: ℓ′ = ℓ_1 + ℓ_2 ≤ ℓ_3 + ℓ_4 ≤ ℓ_3 + … + ℓ_n, porque ℓ_1 ≤ ℓ_3 y ℓ_2 ≤ ℓ_4. Acá se usa que n ≥ 4 y que se fusionan las dos más chicas.
- La paridad y la suma s = Σℓ_i/2 no cambian.

**Ejemplo de que el orden importa.** En (1, 1, 1, 3), fusionar las dos más chicas da (2, 1, 3), que es válida. Fusionar 1 y 3 da (4, 1, 1), que no lo es.

**Pegado.** Por inducción en n, con base n = 3 (§4), la familia fusionada es JM con suma s, con W ~ U_{ℓ′} en el lugar fusionado.
- Dado W = w, sorteo (X_1, X_2) con la condicional de Pólya: P(X_1 = u | w) = C(ℓ_1,u) C(ℓ_2,w−u)/C(ℓ′,w), y X_2 = w − X_1.
- Entonces (X_1, X_2) tiene la ley π del Lema P, con marginales U_{ℓ_1} y U_{ℓ_2}, y la suma total sigue siendo s. ∎

Con n = 2, el polígono es ℓ_1 = ℓ_2, y basta tomar Y = ℓ − X. Con n = 1 sólo vale ℓ_1 = 0.

## 6. Caso impar (n = 3)

Sean A ≤ B ≤ C con A+B+C impar y C ≤ A+B+1.

**La terna (A+1, B, C) es par y cumple el triángulo.**
- C ≤ (A+1) + B es la hipótesis.
- Si A+1 > C, entonces A = B = C ≥ 1, porque A = B = C = 0 tiene suma par. En ese caso A+1 ≤ 2A.
- B ≤ (A+1) + C es inmediato.

**Construcción.** Por §4 hay un acoplamiento (X′, Y, Z) con suma m+½. Dado X′ = x′, sorteo E ~ Bernoulli(x′/(A+1)) y pongo X = X′ − E.
- P(X = x) = (1/(A+2))·[(A+1−x)/(A+1) + (x+1)/(A+1)] = 1/(A+1).
- X + Y + Z = m + ½ − E ∈ {m−½, m+½}. ∎

## 7. Verificación mecánica [N, exacta]

`experimentos/tri_06_prueba_T.py` implementa la construcción tal cual está escrita en §4–§6:
- piezas de borde con la ley π de Pólya, permutaciones y recursión;
- **sin LP**, todo en `Fraction`.

Comprueba exactamente que los pesos son ≥ 0, que cada punto tiene la suma pedida, que todo cae en rango y que las marginales son exactamente uniformes.

```
$ python tri_06_prueba_T.py 40 20 12
(T) par, A<=B<=C<=40: {'total': 3311, 'S': 2470, 'E': 342, 'E1': 38, 'cic': 20, 'borde': 441} fallas: 0 []
(T) impar, C<=20: 550 ternas, fallas: 0 []
n = 4, l4<=12: 777 familias, fallas: 0 []
```

- Se ejercitan los cinco casos. La recursión pasa por instancias menores de cualquier tipo.
- El caso impar usa la partición de §6.
- n = 4 usa la fusión de las dos más chicas y la condicional de Pólya de §5.

## 8. La versión publicada (pedido (b))

Intenté ver la prueba de la Prop. 15 en la versión publicada:

- **Operations Research 72(5) (2024) 2061–2075**, doi 10.1287/opre.2023.0049. La página de INFORMS devuelve 403 o un desafío de Cloudflare. No pude leer el artículo ni el e-companion.
- **NSF-PAR** (par.nsf.gov/servlets/purl/10342222). Es arXiv v2 (31/05/2022). La prueba tiene la misma estructura que v3, con la misma descomposición en tres casos.
- **MIT DSpace** (1721.1/146432). Es el resumen extendido de EC'22. El enlace al PDF devuelve una página HTML, no el archivo.
- **HAL.** Hay dos registros: hal-03941399, que apunta a arXiv, y hal-05234036, que apunta al DOI. Los dos son sólo noticias, sin archivo.

**Conclusión.** No pude comprobar si la versión publicada corrige la prueba. El enunciado se cita a Perchet–Rigollet–Le Gouic. La prueba completa y verificada es la de este archivo, que sirve como prueba independiente si la publicada resulta correcta.

## 9. Relación con lo demás

- Las movidas m1 y m2 de `triangulo_uniformes.md` §4 usan (T, par) para n = 3. Ahora (T, par) queda demostrado acá, sin depender de la cita.
- (A1) de D_L (`triangulo_uniformes.md` §3) queda [D] por §4–§6.
- (A2) sigue abierto (`a2_bases.md`).
