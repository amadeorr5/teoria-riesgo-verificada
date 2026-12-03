# Revisión independiente: Teorema K3 (Lema 8, prueba asistida por computadora)

Textos revisados:
- `lema_sigma_cm.md` en el commit `cda1c4c`. Las líneas citadas son de esa versión.
- `experimentos/exp65_prueba_ciclos.py` en `88e9e9c`.
- `experimentos/exp65_registro.txt` en `39de4a0`.

Script: `experimentos/revision_K3.py`. No importa código del autor y termina en `TODO OK`. Tiene tres partes:
- E: el catálogo del Lema 5 por fuerza bruta;
- D: los 29 certificados re-verificados en Q con reglas reimplementadas;
- F: LP lexicográfico con n ≤ 6.

## Resumen de veredictos

| Afirmación | Líneas | Veredicto |
|---|---|---|
| Lema 3 (S ≥ 1) | 32–39 | **Correcto.** |
| Lema 6 (caso S = 1) | 69–90 | **Correcto.** Verificado paso a paso. |
| Lema 5, como base de las raíces | 59–67 | **Correcto** (fuerza bruta propia con n ≤ 5: 8 clases con S(x) = 2; con S(x) ≤ 1, sólo e_m + 3e_i). |
| (a) R1, R2, R4 | 162–165 | **Correctas.** |
| (a) R3, tal como está enunciada | 161, 164 | **Laguna real, que se repara.** Ver (a). |
| (b) Abstracción por tipos, uniforme en n | 155–158, 167–171 | **Correcta.** No hay ninguna cota tácita sobre la cantidad de genéricas. |
| (c) Ramificación | 173–175 | **Exhaustiva.** Requiere la misma elección de π* que (a). |
| (d) 29 certificados de Farkas | registro | **29/29 verificados en Q,** con reglas propias. La cantidad de tipos permitidos coincide con el registro en cada hoja. |
| (f) Numérica independiente | — | **400 instancias** (80 para cada n = 2..6): el máximo de P(S ∉ {1,2,3}) sobre **toda la cara óptima** es ≤ 5·10⁻¹¹. |
| Teorema K3 | 191–198 | **Correcto, con la reparación de (a).** Hay que agregar un párrafo al texto. |

## (a) Solidez de R1–R4

**R1 y R2 (l.162–163).** Son correctas.
- Un reordenamiento coordenada a coordenada de 2 o 3 puntos del soporte conserva las marginales.
- Si mejora lexicográficamente (Σf₂, ΣS²), el plan π − ε(…) + ε(…) mejora (E f₂, E S²) y contradice la optimalidad de π*.
- Al materializar un tipo, cada valor genérico va a una coordenada fresca donde los presentes valen 0. Eso es exacto: por definición, las genéricas son las coordenadas donde todos los presentes valen 0.

**R4 (l.165).** Correcta, con una aclaración.
- Hay que tomar ε < min(π(a), π(b)) y no ε = min, como en el Lema 1 (l.16). Si no, uno de los dos presentes puede desaparecer de π′.
- Con ε chico, π′ es óptimo, porque el objetivo es lineal, y contiene a todos los presentes y a los puntos nuevos.

**R3 (l.164) es el punto débil.** l.161 dice que las reglas valen "para cualquier acoplamiento lexicográficamente óptimo cuyo soporte contenga a los presentes". Con esa semántica:
- un intercambio neutro lleva de π a otro óptimo π′;
- si el producto t′ está excluido **por una hipótesis de rama** ("π no tiene puntos de tipo t′"), no hay contradicción, porque esa hipótesis es sobre π y no sobre π′.

El motor sí usa así las exclusiones de rama:
- en `permitidos`, `ok.get(tz, False)` (l.177 de exp65) cuenta como excluidos a los tipos excluidos por rama;
- además, el cierre R4 puede agregar presentes que después se comparan con las exclusiones de rama (l.296–298).

**No es un detalle.** Con R3 restringida a exclusiones por R1/R2, la variante D′ del script, **10 de las 29 hojas ya no cierran**:
- C1: 2 hojas;
- C3: 4;
- C5: 1;
- C6: 3.

**Reparación (válida, de una línea).**
- Entre los acoplamientos lexicográficamente óptimos, hay que tomar π̄ en el **interior relativo de la cara óptima**. El conjunto argmin de E S² sobre Π₂ es una cara de un politopo, porque ambos objetivos son lineales.
- Su soporte es la unión de los soportes de todos los óptimos. En particular, todo π′ obtenido por intercambios neutros cumple supp(π′) ⊆ supp(π̄).
- Entonces cada exclusión de rama sobre π̄ vale también para π′, y R3 y el cierre R4 quedan bien con todas las exclusiones. De paso desaparece el problema de ε.
- El Lema 8 y K3 se trasladan a cualquier π*, porque supp(π*) ⊆ supp(π̄):
  - si π̄ tiene un punto con S = 1, el Lema 6 aplicado a π̄ da S ≤ 3 en supp(π̄);
  - si no, el Lema 8 aplicado a π̄ da lo mismo.
- **Hay que escribirlo** en l.161 y en la prueba de K3 (l.194). Con eso, (a) queda correcta.

## (b) Abstracción por tipos y uniformidad en n

Es correcta y uniforme en n.
- Las desigualdades sobre genéricas son sólo las agregadas, Σⱼ[pⱼ(v) − pⱼ(v+1)] ≥ 0 con v = 1, 2. Son más débiles que las individuales, y por lo tanto válidas.
- Σⱼ pⱼ(v) con v ≥ 1 es Σₜ πₜ · #{genéricas de t con valor v}, que depende sólo del tipo.
- La desigualdad con v = 0 no se usa nunca (l.169; `lam_g[0] = 0`).
- Si hay 0 genéricas, las sumas agregadas son 0 ≥ 0 y los tipos con valores frescos son imposibles. La sobreaproximación es inocua.
- R1, R2 y R3 miran un solo punto de tipo genérico frente a presentes, así que nunca hace falta saber cuántas genéricas hay ni si dos puntos comparten una.
- La cota 2 ≤ S ≤ 5 viene de la hipótesis y del Lema 5 frente a x. Con valores ≤ 3, eso hace finitos los tipos.
- La función `primal` es sólo una heurística para elegir dónde ramificar. No afecta la solidez.

## (c) Ramificación

Las ramas (a) "ningún punto de tipo t" y (b) "algún punto de tipo t" son exhaustivas.
- En (b), nombrar como especiales nuevas a las genéricas que usa ese punto no necesita simetría. Basta con nombrarlas: cada coordenada tiene una pmf arbitraria y decreciente, y las reglas no distinguen coordenadas. "Por simetría" (l.175) sobra.
- La proyección de las exclusiones viejas al sistema nuevo, donde los valores de las especiales nuevas pasan a ser frescos, es correcta. La reimplementé por separado y coincide.
- Lo único que hace falta es lo de (a): la exclusión de rama tiene que referirse a π̄.

## (d) Certificados

La sección D de `revision_K3.py` hace lo siguiente:
- lee el registro;
- reconstruye las exclusiones de rama desde cada ruta;
- recalcula el cierre de presentes por intercambios neutros, con código propio. Los presentes del registro quedan todos justificados;
- recalcula los tipos permitidos con R1, R2 y R3 propias:
  - R1, enumerando subconjuntos;
  - R2, con las sumas alcanzables de los tríos;
  - R3, como punto fijo;
- verifica en `Fraction` que col(t) ≤ 0 en todo tipo permitido y que Σ col(presentes) ≤ −1.

**Resultado:** 29/29. La cantidad de tipos permitidos coincide con la del registro en cada hoja (29, 16, 21, …).

Otros controles:
- **Reproducibilidad:** volví a correr el `exp65` actual en una copia. Da los mismos 50 nodos y 29 hojas, y las mismas λ más dos ceros finales.
- **Formato del registro:** es de `39de4a0`, anterior a la versión con `MEDIA`. Por eso tiene 3K+2 multiplicadores en lugar de 3K+4.

## (e) Lema 3 y Lema 6 en papel

**Lema 3: correcto.**
- Con 0 en el soporte, un punto y con dos coordenadas no nulas viola la Σ-CM con I = {i}.
- Entonces los eventos {Xᵢ ≥ 1} son disjuntos, y T ≤ 1.

**Lema 6: correcto.**
- **Punto de partida:** S(x) = 0 es imposible, y entonces x = e_m e y = e_m + 3e_i. Comprobado por fuerza bruta en E.
- **(a)** Se intercambia la coordenada m entre y y w, con w_m = 0:
  - s = 0 o s = 1: E f₂ baja de 2 a 1. El texto sólo trata s = 1, pero s = 0 da la misma mejora, así que el Lema 6 no necesita T > 1;
  - s = 2: f₂ queda igual y ΣS² baja de 20 a 18;
  - s = 3: el intercambio es neutro. x = e_m sobrevive en π′ porque no participa (w_m = 0 ≠ x_m), y el Lema 5 frente a x da w = 3e_j;
  - s ≥ 4: obligaría a w_m = 1, absurdo.
- **(b)** Se cumplen las dos partes:
  - el intercambio de la coordenada j entre x y z con S(z) ≥ 3 lleva {1, S} a {2, S−1}, y f₂ baja en 1 (Lema 4, que no usa T);
  - para z_j = 2, la Σ-CM frente a x con I = {j} da (2)(S(z) − 3) ≤ 0. El texto escribe "2 ≥ S(z) − 1": es lo mismo, pero conviene escribir el producto.
- **(c)** El conteo es correcto. Los cuatro puntos con X_m = 1 son distintos (sumas 1, 4, 2 y 3), y se cumple P(X_m = 1) ≥ π(x) + π(y) + 2a > a = P(X_m = 0).
- **"Uso"** (l.50–57): también es correcto. Como S toma valores enteros, E(S−t)₊ es lineal entre enteros, así que alcanzar m_k en cada entero k basta para el orden convexo.

## (f) Numérica

La sección F trabaja con pmf decrecientes al azar, incluidas casi uniformes, con colas pesadas y mezclas con δ₀ para tener μ < 3 con n grande. Se exige T > 1 y μ < 3, y n va de 2 a 6, con 80 instancias para cada n.
- Hace tres LP:
  1. min E f₂;
  2. min E S², con E f₂ ≤ m₂ + 10⁻¹⁰;
  3. **max P(S ∉ {1,2,3})** sobre la cara óptima resultante.
- El tercer LP controla **todos** los π* óptimos, no sólo un vértice.
- **Resultado:** el máximo es 5·10⁻¹¹, del orden de la tolerancia.
- Es aritmética de punto flotante, no exacta. Funciona como control y no como prueba.

## Correcciones sugeridas (no editadas)

1. l.161 y l.194: fijar π̄ en el interior relativo de la cara lexicográficamente óptima y trasladar el resultado a todo π* por inclusión de soportes. **Sin esto, 10 de las 29 hojas no están justificadas.**
2. l.16 y l.74: en R3, R4 y el intercambio neutro, ε < min(π(x), π(y)), para no perder puntos. Con π̄ deja de importar.
3. l.77: agregar el caso s = 0 (E f₂ también baja). El Lema 6 no usa T > 1.
4. l.84: escribir la desigualdad de Σ-CM como 2·(S(z) − 3) ≤ 0.
5. l.175: sacar "por simetría"; alcanza con nombrar las coordenadas.
6. Regenerar `exp65_registro.txt` con la versión actual del motor, para que el formato de λ coincida con el código.

## Salida de `revision_K3.py`
```
OK  Lema 5: con S(x)=2 hay 8 clases y coinciden con las 8 raíces de exp65
OK  Lema 5: S(x)<=1 sólo da x=e_m, y=e_m+3e_i (base del Lema 6)
OK  D: 29/29 certificados verificados en Q con reglas propias (presentes justificados por cierre)
OK  D: cantidad de tipos permitidos coincide con el registro en todas las hojas
    D': 19/29 hojas siguen cerrando sin usar exclusiones de rama en R3 (informativo)
OK  F: 400 instancias ({2: 80, 3: 80, 4: 80, 5: 80, 6: 80}): máx P(S∉{1,2,3}) sobre la cara óptima = 5.0e-11
RESULTADO: TODO OK
```
