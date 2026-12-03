# Proyecto 24: revisión independiente de PRUEBA_2.md

Fecha: 2026-12-03.

**Alcance.** Prop. 1.1, Prop. 1.2 (contraejemplo con un solo cruce), §2 (X no discreta) y Prop. 3.1 (programación dinámica).

**Script.** `experimentos/revision_2.py`.
- Es independiente del código del proyecto.
- Usa racionales exactos en §1 y §2 y tarda unos 12 s.
- La salida está en `experimentos/revision_2_salida.txt` y termina en "TODO OK".

**Contexto.** La revisión de `PRUEBA.md` está en `revision.md`. Ahí se verificaron los Teoremas 1–3, que esta parte usa.

## Resumen

| Afirmación | Veredicto |
|---|---|
| Prop. 1.1 (a) h ordenadas, (b) K ≤ 3; y la observación sobre "transformación cóncava" | **Correctas** |
| Prop. 1.2: un solo cruce no alcanza (14621/1200 frente a J = 44341/3600) | **Correcta.** Verificada en aritmética racional exacta |
| Prop. 3.1: programación dinámica O(2^K K²) | **Correcta.** Coincide exacto con la enumeración |
| Forma por niveles de C | **Correcta.** Falta un detalle de rigor |
| Prop. 2.1: cota inferior □⁻ ≥ V(μ) | **Correcta** |
| Prop. 2.1: cota por discretización | **Correcta salvo el enunciado:** debe decir inf_s, no "existe s" |
| Prop. 2.2: igualdad con una uniforme independiente | **Correcta** |
| Lema 2.3, Cor. 2.4, alcance, Conj. 3.2 | **Sólo esbozados o conjeturales.** Están bien rotulados [C] |

## 1. Prop. 1.1 y Prop. 1.2

**Prop. 1.1.**
- (a) es el Cor. 1 de la fuente.
- (b) se sigue del Teorema 3 junto con la correspondencia V ↔ jackpot, Λ ↔ scapegoat, que se verificó en `revision.md` §4.
- La observación sobre φ es correcta: si φ es cóncava, creciente, con φ(0) = 0 y φ(1) = 1, entonces φ(s) ≥ s y h_2 ≥ h_1.

**Prop. 1.2: correcta. Todo se rehízo en racionales exactos (script §1).**
- **Concavidad.** Las pendientes son 15/8 > 5/12 para h_1 y 3 > 7/9 para h_2.
- **Un solo cruce.** d = h_2 − h_1 vale 0 en 0 y en 1, es positiva en 1/10 y negativa en 2/5.
  - El cruce interior es único, en **c = 16/79**. Lo chequeé en una grilla de paso 1/1000.
  - El argumento general del texto ("dos cóncavas de dos tramos se cruzan a lo sumo una vez") es correcto. d es lineal por tramos con tres tramos y se anula en los dos extremos. El último tramo es lineal y termina en 0, así que no puede volver a cruzar.
- **Valores.**
  - J = 44341/3600 y S = 2983/240. Este último coincide con ρ_{h_1}(X); además ρ_{h_2}(X) = 5657/450.
  - El mínimo sobre las 24 permutaciones es **14621/1200**, en el orden (0, 12, 10, 35).
- **La asignación.** X_1 = (0, 12, 12, 37) y X_2 = (0, −2, 0, −2) en los átomos (0, 10, 12, 35).
  - Suma X y es contramonótona en todos los pares.
  - Su costo, calculado por la definición, es 14621/1200.
  - La brecha es min(J, S) − costo = **239/1800**. ✓

## 2. Prop. 3.1 (programación dinámica): correcta

- En C(π), el paso de π(j) a π(j+1) cuesta D⁺h_1(T_j) − D⁻h̃_2(T_j), con D = x_{π(j+1)} − x_{π(j)} y T_j = 1 − masa del prefijo.
- Así, el costo depende sólo del conjunto ya recorrido y del último átomo. Es exactamente la recurrencia de Held–Karp, con 2^K·K estados y K transiciones cada uno: **O(2^K K²)**. ✓
- Script §2:
  - en 60 casos con K = 3–7, la DP coincide **exactamente** (en racionales) con la enumeración de las K! permutaciones;
  - el orden reconstruido realiza el valor;
  - en la Prop. 1.2 da 14621/1200.
- **Conj. 3.2 [C].** Es sólo evidencia numérica, no prueba.
  - En 300 casos al azar (h de dos tramos, K = 4–10), el orden óptimo tuvo 0 extremos interiores en 298 casos y 1 en 2. Ninguno tuvo más de 2.
  - Concuerda con lo [N] del texto. Al azar, las formas N o И son raras.

## 3. X no discreta: qué está probado y qué no

**Forma por niveles de C [D]: correcta.**
- Cada subida en u pesa h_1(1 − u), es decir h_1 de la masa a la derecha.
- Cada bajada pesa −h̃_2(1 − u) = h_2(u) − 1.
- Para una componente interior (l, r) de B_y, el costo es h_1(R) + h_2(L) − 1. Una que toca 0 cuesta h_2(L), y una que toca 1 cuesta h_1(R).
- Chequeo con q constante: C = a + (c − a)·1 = c. ✓
- Las componentes interiores cuestan > 0, porque R + L = 1 + (r − l) > 1 y h_i(t) ≥ t.
- **Detalle de rigor.** "Las componentes de {q > y}" depende de la versión puntual de q: un punto aislado puede partir una componente.
  - Conviene fijar la versión continua a derecha, o definir los cruces con las medidas μ^±, como en §3 (c) de `PRUEBA.md`.
  - El paso "{q ≥ c} y {q > c} difieren en un conjunto nulo" sólo vale en ese sentido.

**Prop. 2.1, primera desigualdad, □⁻(X) ≥ V(μ) [D]: correcta.**
- Son los pasos (a)–(c) del Teorema 3, que no usan que X sea discreta.

**Prop. 2.1, discretización [D]: correcta, salvo el enunciado.**
- Lo que funciona:
  - vale {g_{N,s}(q) > y} = {q ≥ s + (k+1)/N};
  - el promedio en s de la suma de Riemann desplazada es exactamente ∫ c_y dy;
  - la coárea da finitos cruces para casi todo nivel y, por lo tanto, finitos saltos de g_s∘q para casi todo s;
  - después se cierra con (d)–(e) del Teorema 3.
- **El problema.** El s que se obtiene depende de q. Lo que sale es:
  - para cada q existe s_q con C(q) ≥ P(X_{N,s_q}) − 1/N;
  - y por lo tanto **V(μ) ≥ inf_s P(X_{N,s}) − 1/N**.
- El enunciado "existe s tal que V(μ) ≥ P(X_{N,s}) − 1/N" no se sigue, salvo que se agregue un ε o se pruebe que el ínfimo en s se alcanza.
- Lo mismo vale para "min_s" en el Resumen y en el Cor. 2.4: debería ser inf_s.

**Prop. 2.2 [D]: correcta.**
- Con V uniforme independiente de X, U = G(X, V) es la transformación cuantil condicional de la desintegración κ. U es uniforme y q(U) = X casi seguramente.
- La asignación X_1 = q(0+) + μ⁺((0, U]) es contramonótona, acotada y cuesta C(q) por §3 (b).
- Entonces □⁻ ≤ V, y junto con la Prop. 2.1 queda □⁻ = V(μ).
- Que □⁻ dependa sólo de la ley vale bajo esa hipótesis. Es la misma hipótesis 𝒳^⊥ de la fuente.

**Lema 2.3 [C]: es un esbozo, como dice el texto.**
- Sin prueba: los átomos de μ, los bordes, y la cota de costo ≤ 1 por nivel en picos y valles.
- No lo verifiqué.

**Cor. 2.4 [C]: está condicionado al Lema 2.3 y a e_N = o(N).**
- La lógica condicional es correcta: dados el Lema 2.3 y la Prop. 2.1, el sándwich cierra.
- Usa min_s donde debería decir inf_s.

**Alcance del ínfimo: abierto, como dice el texto.**
- Helly más tres tramos da compacidad.
- Falta la semicontinuidad de C, que el texto marca [C].

**En síntesis: probado** con X general:
- la cota inferior □⁻ ≥ V(μ) ≥ inf_s P(X_{N,s}) − 1/N;
- la igualdad □⁻ = V(μ) si hay aleatorización independiente.

**No probado:** la igualdad sin aleatorización, la fórmula límite y el alcance.

## 4. Recomendaciones

1. Corregir el enunciado de la Prop. 2.1, y el "min_s" del Resumen y del Cor. 2.4, a inf_s, o agregar un ε.
2. Fijar en la forma por niveles qué versión de q se usa (la continua a derecha, o los cruces vía μ^±).
3. En la Prop. 1.2, dar el punto de cruce c = 16/79 y ρ_{h_2}(X) = 5657/450. Y notar que S = ρ_{h_1}(X).
