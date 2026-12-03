# Revisión: Lema de absorción y Corolario (a2_bases.md §7, commit 809cf1c)

Fecha: 2026-12-03. Revisión independiente pedida por Amadeo Rodríguez Ribas (autor). No se tocó ningún archivo existente. Lo nuevo es este archivo, `experimentos/revision_absorcion.py` (Fraction, sin reutilizar código del autor; LP sólo para elegir soportes en la parte 4, que después se resuelven en racionales) y `experimentos/revision_absorcion_salida.txt`.

Leí `DL.md`, `triangulo_uniformes.md` §4 (movidas, Lema R, bases), el Lema P de `triangulo_prueba.md` (l. 36–46) y `a2_bases.md` (encabezado y §7–§8).

## Veredicto

| # | Afirmación | Veredicto |
|---|---|---|
| 1 | W = (1−ω)U_a + ω·Unif[a+1..b], ω = t/(b+1) | **Correcto**, identidad exacta |
| 2 | Las dos ramas de Pólya, la mezcla, W′ y "no creciente ⇔ k+a+t ≤ b" | **Correcto** |
| 3 | Re-verificación exacta con código propio, b ≤ 20 | **0 fallas** en 8645 casos; con b ≤ 25 obtengo los mismos 20 150 casos que el autor |
| 4 | Corolario: (A2-4\*) → (A2-3) válida, con levantamiento por pegado | **Correcto**; pegado verificado exactamente en 147 casos |
| 5 | Estado de D_L | **D_L para todo L ⇐ (A2-3)**. Todo lo demás de la cadena está probado y revisado |

No encontré errores. El lema es corto, elemental y está bien.

## 1. Descomposición por bloques (§7, paso 1) [correcto]

Con la parametrización de `a2_bases.md` (l. 10–12): W = λU_a + (1−λ)U_b, d = b−a, t = (1−λ)d ∈ {1,…,d−1}.
- En v ∈ [0..a]: W(v) = λ/(a+1) + (1−λ)/(b+1). En v ∈ [a+1..b]: W(v) = (1−λ)/(b+1). Constante en cada bloque.
- Masa del bloque alto: (1−λ)(b−a)/(b+1) = t/(b+1) = ω.
- Entonces W = (1−ω)·U_a + ω·Unif[a+1..b]. Es una identidad, no una aproximación.

Parte P1: identidad exacta en Fraction para los 1330 (a, b, t) con b ≤ 20.

## 2. Las dos ramas (§7, pasos 2–6) [correcto]

- **Rama baja (peso 1−ω).** Lema P con (p, q) = (k, a): X ~ U_k, V ~ U_a, X+V ~ U_{a+k}. Correcto.
- **Rama alta (peso ω).** Hace falta d−1−k ≥ 0. Vale: k + a + t ≤ b y t ≥ 1 dan k ≤ d−1. Lema P con (k, d−1−k): X ~ U_k, S′ ~ U_{d−1−k}, X+S′ ~ U_{d−1}.
  - V = b − (X+S′) es uniforme en [b−d+1..b] = [a+1..b].
  - X + V = b − S′ es uniforme en [b−(d−1−k)..b] = [a+k+1..b].
- **Mezcla.** X ~ U_k en las dos ramas, así que X ~ U_k. V ~ (1−ω)U_a + ω·Unif[a+1..b] = W, por el punto 1. X+V ~ W′ = (1−ω)Unif[0..a+k] + ω·Unif[a+k+1..b]. Es un acoplamiento de (U_k, W) porque cada rama lo es y los pesos de rama coinciden con los de los bloques.
- **No creciente.** (1−ω)/(a+k+1) ≥ ω/(b−a−k) ⇔ (b+1−t)(b−a−k) ≥ t(a+k+1) ⇔ (b+1)(b−a−k) ≥ t(b+1) ⇔ k+a+t ≤ b. Es una equivalencia exacta. La igualdad da densidades iguales, o sea W′ = U_b.
- **Forma de W′.** Para k+a+t < b, λ′ = 1 − t/(d−k) ∈ (0,1). La densidad del bloque alto de λ′U_{a+k} + (1−λ′)U_b es (1−λ′)/(b+1) = t/((d−k)(b+1)) = ω/(b−a−k), que coincide. La del bloque bajo coincide por masa total. t′ = (1−λ′)(d−k) = t. La media es (a+k+t)/2 = k/2 + (a+t)/2, consistente.

Partes P2:
- construcción exacta en los 8645 casos con k+a+t ≤ b, b ≤ 20 (1330 de borde, con W′ = U_b). Comprueba marginales, ley de la suma, λ′, t′ = t, no negatividad y monotonía;
- "el escalón de dos bloques es no creciente ⇔ k+a+t ≤ b" en los 14 630 casos con k = 0..d−1. Incluye los que violan la condición, así que el "sólo si" también queda comprobado.

## 3. Re-verificación exacta [0 fallas]

Ver `experimentos/revision_absorcion_salida.txt`, generada con `python revision_absorcion.py 20 12 16 10`. Con b ≤ 25 cuento los mismos 20 150 casos que `a2_09_absorcion.py 25 12`, y con k ≤ 12, b ≤ 15 las mismas 498 familias (A2-4\*).

## 4. Corolario (§7) [correcto]

Sea (U_{k1}, U_{k2}, U_{k3}, W) una (A2-4\*): k₁ ≤ k₂ ≤ k₃ < b, (N), k₃ + a + t < b. La equivalencia con la definición original k₁ + k₂ + b > 2M sale de 2M = Σk + a + t. Lo comprobé también en P3.

- **Hipótesis del lema.** Para todo i, k_i + a + t ≤ k₃ + a + t < b. La desigualdad es estricta, así que W′ = λ′U_{a+k_i} + (1−λ′)U_b es una mezcla genuina con a′ = a + k_i < b y el mismo t ∈ {1,…,d′−1}, d′ = d − k_i.
- **(N) de la terna nueva**, que es la definición de (A2-3).
  - Misma M: 2M = k_j + k_l + a′ + t.
  - Cota inferior: max(k_j, k_l, b) ≤ M sale de (N) de la familia original.
  - Cota superior: con S′ = k_j + k_l + b, vale S′ − 2M = b − a′ − t > 0, así que S′ − ℓ > 2M − ℓ ≥ M para cada ℓ.
  - El argumento del autor ("la media de W′ es < b/2") es éste.
- **Levantamiento.** Dado un acoplamiento (Y_j, Y_l, V′) de la terna con suma ≡ M, se sortea (X, V) con la ley del lema condicionada a X + V = V′. Esto está bien definido porque V′ ~ W′ = ley de X+V, en un espacio finito. Entonces (Y_j, Y_l, X, V) tiene las cuatro marginales correctas y la suma es Y_j + Y_l + V′ = M.
- P3: 648 familias (A2-4\*) con k ≤ 12, b ≤ 16. Para cada una de las tres elecciones de i la terna es (A2-3) válida. 0 fallas.
- P4: pegado hecho de verdad en las 147 combinaciones (familia, i) con b ≤ 10. El acoplamiento de la (A2-3) reducida sale de un LP; su soporte se resuelve en racionales y se comprueba no negativo. Pegado con el de absorción, se verifican en Fraction las cuatro marginales y la suma = M en todo el soporte. 0 fallas.

## 5. Qué sostiene a D_L para todo L después de este lema

La cadena es:
1. `DL.md`, Lemas 1–3: reducción a vértices (A1) y (A2) y a familias irreducibles. Probado y revisado (`revision_DL.md`).
2. (A1) para todo L: por (T) (`triangulo_prueba.md`, aceptado en `revision_triangulo_prueba.md`) y la reducción de `triangulo_uniformes.md` §3.
3. (A2) ⇒ (A2-gen) con (N) automática; movida m1 (usa (T) par); Lema R. Reduce a 2 uniformes, que es (A2-3), o a 3 uniformes. Con 3 uniformes, o la fusión canónica funciona (se baja a 2) o la familia es (A2-4\*). Revisado en `revision_triangulo.md`.
4. **(A2-4\*) ⇒ (A2-3)**: Lema de absorción y Corolario, aceptados acá.

Entonces: **D_L para todo L ⇐ (A2-3)**, es decir, para todos A, B ≥ 0, 0 ≤ a < b y t ∈ {1,…,d−1} con 2M = A+B+a+t y max(A,B,b) ≤ M ≤ min(A+B, A+b, B+b), la familia (U_A, U_B, λU_a + (1−λ)U_b) es JM con suma M.

Precisiones:
- **Para un L fijo** alcanza (A2-3) con b ≤ L (ni m1 ni la absorción cambian b). A y B no quedan acotados por L, porque m1 produce U_{p+q−2j}, pero sí por M, y M está acotada para las irreducibles de cada L. Es un conjunto finito: L ≤ 7 ya está cubierto por la verificación de `DL.md`, y hay chequeos de (A2-3) más amplios en `triangulo_uniformes.md` §5.
- Lo único no probado es **(A2-3)**. Está verificado numéricamente con certificados exactos en rangos (1206 casos con A, B ≤ 10, b ≤ 8, y la condición es exactamente la necesaria), sin prueba a mano. Es equivalente a WW-disc con n = 3 restringida a dos uniformes y una mezcla.
- Ingredientes citados y no re-probados en esta revisión: ninguno nuevo. Usa sólo el Lema P (integral Beta, que re-derivé) y lo ya revisado.

**Nota de consistencia (no es un error de este lema):** `DL.md` (l. 8 y "Consecuencias") todavía dice "D_L para todo L ⇐ (A2-3) y (A2-4\*)". Después de este lema se puede actualizar a "⇐ (A2-3)", citando esta revisión. No lo toqué, por la regla de no editar archivos existentes.

## Reproducir

```
cd proyectos/02-orden-convexo-minimo/experimentos
python revision_absorcion.py 20 12 16 10     # P1-P4, ~20 s
python revision_absorcion.py 25 12 15 0      # sólo para comparar conteos con a2_09 (P4 vacía)
```
