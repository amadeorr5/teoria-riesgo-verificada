# Revisión independiente: proyecto 23 (`PRUEBA.md`)

Fecha: 2026-12-03. Revisado: `PRUEBA.md` y `README.md`, y `experimentos/exp07_salida.txt` como referencia.

Script: `experimentos/revision.py`. Usa racionales exactos, no importa código del proyecto y termina en `TODO OK`.

Fuente: Riis–Paterson, arXiv:2601.16580v2 (05/10/2026). Leí el HTML: §IV-A, la Prop. 15, el Cor. 17, la Prop. 48, el Lema 49, los Teoremas 41 y 42 y la Pregunta 44.

## Resumen de veredictos

| Punto | Veredicto |
|---|---|
| (1) Modelo del paper y resultados usados | **Correcto.** Los nombres "Coefficientwise stochastic order" y "Independent random-tie comparison" son la **Prop. 48** y el **Lema 49**. Hay que citar los números. |
| (2) Fórmula de orden 1 | **Correcta.** Coincide exactamente con la derivada calculada por la cadena producto en los 623 pares de la misma clase con L ≤ 6. |
| (3) De "g separa perfiles" a "orden débil estricto" | **Correcta.** Igual perfil ⇒ misma ley para todo p (Prop. 15, que vale para p general). El argumento de familia finita da un η_L uniforme. |
| (4) exp07 | **Reproducido de forma independiente para L ≤ 10.** Coinciden los conteos de clases, la separación mínima en 4 cifras, la inyectividad de g y su orden lexicográfico. |
| (5) Lema C | **Correcto.** Las constantes 3/4 y 13/16 son exactas, y 2/(13/16) ≈ 2,4615 > 2,46. Lo condicional está declarado con honestidad. |
| (6) ℓ(p) > 20 cerca de 1/2 | **Correcto y uniforme** sobre todas las ternas de longitud ≤ 20. η no es explícito, como ya se dice. |

## (1) El paper

- **Modelo (§IV-A).** "Two independent copies of the i.i.d. source are generated in parallel". Los empates se sortean: "ties (simultaneous finishes) are broken uniformly at random". El puntaje es Win(A>B) = P(T₁<T₂) + ½ P(T₁=T₂). Coincide con el README.
- **Prop. 48 (Coefficientwise stochastic order).** Para una fuente uniforme, es decir p = 1/2 en binario:
  - E[W_U] < E[W_V] ⟺ W_U ≺_st W_V;
  - "equality of the means is equivalent to equality in distribution";
  - la prueba del apéndice muestra que medias iguales implican conjuntos de bordes iguales.
- **Lema 49 (Independent random-tie comparison).** Si X ⪯_st Y son independientes, entonces P(X<Y) + ½P(X=Y) ≥ ½, "strictly if the stochastic order is strict". Con leyes iguales vale la igualdad.
- **Consecuencia.** En p = 1/2, E[W] = Σ_{b∈B} 2^b determina B (por la escritura en base 2), y B contiene a L. Entonces:
  - Win = 1/2 ⟺ igual clase (L, B);
  - si no, gana estrictamente el de menor E[W].

  Es exactamente lo que usa el Paso 1. Verificado: los 784 pares de clases distintas con L ≤ 4 cumplen esto con Win exacto.
- **Prop. 15 (Border-equivalence).** "Same multiset of borders with the same letter-counts at each border length ⇒ identically distributed". Vale para cualquier dado con soporte completo, no sólo en 1/2. Es exactamente "mismo perfil".
- **Pregunta 44.** "For a non-fair binary source, must there always be finite patterns A,B,C forming a non-transitive random-tie cycle…". Teorema 41: no hay ternas no transitivas con longitudes ≤ 4. Teorema 42: con ≤ 5 hay una sola familia, con ventana angosta.

## (2) Fórmula de orden 1

- **Derivada directa.** Win(X>Y)(p) se calcula exacto en la cadena producto de los dos autómatas KMP. La derivada sale de h′ = (I−Q)⁻¹(c′ + Q′h) en p = 1/2, sin pasar por la f.g.
- **El lado derecho, en forma independiente del método de residuos del proyecto.**
  - P(V = v) = αᵀ G(M) Mᵛ r. Acá M es la matriz transitoria del autómata en dos etapas, que modela W₁ + W₂, y G(z) = z^{L−1}/D(z).
  - Es cálculo funcional holomorfo: los autovalores de M están en el disco unidad, y D no se anula en el disco cerrado.
  - Controles: la f.g. z^L/D coincide coeficiente a coeficiente con el autómata en 1020 casos (L ≤ 8, p = 1/2 y 1/3), y P(V = v) coincide con sumas truncadas.
- **Resultado.** En **los 623 pares de la misma clase con L ≤ 6**:
  - Win = 1/2 en p = 1/2;
  - d/dp Win = Σ_b 2^b q_b (d_b(X) − d_b(Y)), **igualdad exacta en ℚ**.
- **Positividad de q_b.** W₁ = W₂ = L y W₃ = 2L−b tienen probabilidad positiva, porque P(W = n) > 0 para todo n ≥ L: basta tomar c^{n−L}X con c ≠ X[0]. El paso 6 lo da sin justificar; conviene agregar esa línea.

## (3) Lógica del orden débil estricto

- **Igual perfil.** La f.g. depende de p sólo a través de π_b = p^{m_b}(1−p)^{b−m_b}, b ∈ B, y m_b = (b + d_b)/2. Igual perfil implica la misma ley para todo p, que es la Prop. 15. Leyes iguales e independientes dan Win ≡ 1/2. Verificado exacto en 105 pares de igual perfil, en p = 1/3, 3/5 y 9/10.
- **Analiticidad.** Win_XY(p) es una función racional sin polos en (0,1). Hay tres casos:
  - clases distintas: Win − 1/2 ≠ 0 en p = 1/2;
  - igual clase y distinto perfil: Win − 1/2 = (p − 1/2)(g(X) − g(Y)) + O((p−1/2)²), con g(X) ≠ g(Y) certificado;
  - igual perfil: idénticamente 1/2.

  La familia de patrones de longitud ≤ L es finita, así que alcanza un solo η_L > 0.
- **El orden.** E[W] determina la clase. La relación es "menor E[W]; a igual clase, mayor g", con empates exactamente en igual perfil. Es un orden débil estricto.
- **El lado p < 1/2.** La simetría 0↔1 conserva longitudes y bordes, y cambia d_b por −d_b. Sale el orden con g invertido, también débil estricto.
- **Detalle.** El enunciado dice p ∈ (1/2, 1/2+η_L) en el cuerpo y (1/2−η_L, 1/2+η_L) en "en particular". Está bien, pero conviene decir que en el lado izquierdo el orden dentro de la clase se invierte.

## (4) exp07, re-ejecutado con código propio (L ≤ 10)

Coinciden con `exp07_salida.txt`:
- clases con ≥ 2 perfiles: 1, 3, 3, 6, 7, 10, 12, 17, 20 para L = 2..10;
- separaciones mínimas: 2,144; 1,273; 0,1119; …; 1,891·10⁻³;
- g es inyectivo, y su orden coincide **exactamente** con el lexicográfico de (d_L, d_{b_k}, …, d_{b_1}).

De paso, el **Lema Q** (P(V = v) no decreciente en 0 ≤ v ≤ L) vale en todas las clases con L ≤ 10, calculado con mi método.

L = 11..20 no lo re-ejecuté. Mi método es exacto, pero con matrices de 2L × 2L en ℚ es lento.

## (5) Lema C

- **Paso 1.** Si m ∈ B, el prefijo P_m es sufijo de X, así que b < m es borde de P_m ⟺ es borde de X. X e Y comparten clase, y por lo tanto también el período π de P_m. Correcto.
- **Caso no periódico.**
  - Los bordes cumplen b ≤ m − π y |Δd_b| ≤ 2b.
  - Σ_{b≤K} 2b·2^{b−m} = (K−1)2^{K+2−m} + 2^{2−m} ≤ (π−2)2^{2−π} + 2^{1−π}.
  - El máximo sobre π es **3/4**, en π = 3.
- **Caso periódico.**
  - Fine–Wilf da que los bordes ≥ π son m − tπ, con 1 ≤ t ≤ q−1.
  - Los prefijos son P_π^{q−t}P_r, así que Δd = (q−t)c + Δd_r.
  - Si c ≤ 0, la cadena está toda en ≥ A.
  - Si c ≥ 2, cada término es ≥ 2 − 2r, y la parte negativa queda acotada por ρ(2r−2)⁺·2^{−π}/(1−2^{−π}) ≤ ρ(π−2)2^{2−π}.
  - Los bordes < π aportan ≤ ρ[(π−2)2^{1−π} + 4^{1−π}], usando m ≥ 2π.
  - El total es 6(π−2)2^{−π} + 4^{1−π}, con máximo **13/16** en π = 3.
- **Conclusión.** Los negativos suman ≤ (13/16)ρ < 2 ≤ A ⟺ ρ < 32/13 ≈ 2,4615. La constante **2,46 es correcta** (por debajo de 32/13), y "0,41ρ" es 13/32·ρ.
- **Chequeo.** El peor cociente negativos/A con pesos 2^{b−m}, sobre todos los pares de la misma clase con L ≤ 14, es 1/16, igual que lo que reporta exp09.
- **Uso del Lema Q.** Si P(V = ·) es monótona en [0, L], entonces q_b ≤ q_m y ρ = 1. La versión débil (max/min < 2,46) también alcanza, porque q_b/q_m ≤ max/min.
- **Honestidad.** El Lema C es [D] como implicación. El teorema para todo L y ℓ(p) → ∞ están marcados como condicionados al Lema Q [C], que se verificó exacto sólo para L ≤ 18 (y yo lo verifiqué para L ≤ 10). El README dice lo mismo. Bien declarado.

## (6) ℓ(p) > 20

ℓ(p) es la menor longitud máxima de un ciclo de tres patrones en p. Con η := η₂₀, que se toma sobre la familia **finita** de todos los patrones de longitud ≤ 20 (incluidas mezclas de longitudes, porque E[W] compara entre clases), no hay ninguna terna cíclica con longitudes ≤ 20 para 0 < |p − 1/2| < η. Entonces ℓ(p) > 20. El vecindario es uniforme sobre todas las ternas.

Si no hay ciclos, ℓ(p) = ∞. Conviene decirlo en la definición.

La cita "la familia #6 del paper da η₆ ≤ 0,0074" no la pude confirmar en el texto que leí, que no muestra la ventana de la familia #6.

## Correcciones sugeridas

1. Citar los resultados del paper por número: Prop. 48 (Coefficientwise stochastic order), Lema 49 (Independent random-tie comparison) y Prop. 15 (Border-equivalence, válida para p general con igual cantidad de letras en cada borde).
2. Paso 2, punto 6: justificar que P(W = n) > 0 para todo n ≥ L, con la sucesión c^{n−L}X, c ≠ X[0].
3. Teorema principal: aclarar que para p < 1/2 el orden dentro de cada clase es el lexicográfico invertido.
4. Corolario: definir ℓ(p) = ∞ si no hay ciclos, y decir explícitamente que η₂₀ es uniforme porque la familia es finita.
5. Opcional: re-ejecutar exp07 para L = 11..20 con otro método exacto (por ejemplo, el de este script, que no necesita que D* sea libre de cuadrados) para tener una segunda certificación.

**Conclusión:** el teorema para L ≤ 20 [D] y el condicional para todo L están bien probados y bien rotulados.

## Salida de `revision.py`
```
OK  F: f.g. de Guibas-Odlyzko = autómata KMP, coeficiente a coeficiente, en 1020 casos (L <= 8, p = 1/2 y 1/3)
OK  V: P(V=v) por cálculo funcional coincide con sumas truncadas (error < 1e-12) en 7 patrones
OK  D: 623 pares de la misma clase (L <= 6): Win = 1/2 en p = 1/2 y d/dp Win = Σ 2^b q_b Δd_b exacto
OK  D: 105 pares de igual perfil: Win = 1/2 exacto en p = 1/3, 3/5, 9/10 (border-equivalence, Prop. 15)
OK  D: 784 pares de clases distintas (L <= 4): Win ≠ 1/2 en p = 1/2 y gana el de menor E[W] = Σ 2^b
    L=2..10: clases y separaciones = exp07 (1/2.144, 3/1.273, 3/0.1119, 6/0.05917, 7/0.03043, 10/0.01543, 12/0.00731, 17/0.003777, 20/0.001891)
OK  E: L <= 10: g inyectivo en cada clase, orden de g = lexicográfico (d_L, d_bk, ..., d_b1); conteos y separaciones = exp07
OK  E: Lema Q (P(V=v) no decreciente en 0 <= v <= L) en todas las clases con L <= 10
OK  C: constantes: caso no periódico 3/4, periódico 13/16; 2/(13/16) = 2.4615 > 2.46
OK  C: peor (negativos/A) con pesos 2^(b-m), L <= 14: 1/16 = 0.0625 (cota de la prueba 13/32·ρ)
RESULTADO: TODO OK (cada parte corrida por separado)
```
