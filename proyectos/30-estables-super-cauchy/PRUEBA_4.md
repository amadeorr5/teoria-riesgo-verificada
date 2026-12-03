# Proyecto 30, PRUEBA_4: Z_α es super Cauchy para todo α ≤ 1/2 [D, sin revisión]

Autor: Amadeo Rodríguez Ribas (FCE-UBA, ORCID 0009-0006-9363-9605). La IA se usó para facilitar la exploración, la verificación con intervalos y la redacción.

> **Nota de prioridad (2026-12-03).** El caso α = 1/2 (Lévy) lo prueba analíticamente G. C. de M. Paiva, zenodo.24467497 v2 (23/11/2026), Prop. 3.6, punto (a). Para α < 1/2 no se encontró antecedente: Paiva no compara la Cauchy con Z_α.

Este archivo cierra el hueco (0,4889; 1/2) del Teorema 6 (PRUEBA_2). PRUEBA.md, PRUEBA_2.md y PRUEBA_3.md están en revisión y no se tocan. La notación es la de PRUEBA_2:
- Y = log Z_α tiene densidad f̃, cdf F̃ y supervivencia S̃ = 1 − F̃;
- ℓ = (log f̃)′ y h = f̃/S̃ es el hazard;
- la moda es y_m;
- ψ(x) = x/(1−x) + 2πx cot(πx), de modo que S̃·w(F̃) = ψ(S̃).

## Idea

En el Teorema 6, el caso 4 (F̃ > 1/2 y ℓ > 0) se acotaba en el peor punto de todo el rango S̃ ∈ (0, 1/2). Pero ℓ > 0 sólo pasa a la izquierda de la moda, y ahí S̃ ≥ S̃(y_m).

La pieza nueva es una cota inferior de S̃(y_m) que sale de la varianza, con cuentas elementales:
- la varianza obliga a que el pico de la densidad sea alto;
- el hazard ≤ α obliga a que, con un pico alto, quede mucha masa a la derecha de la moda.

Con eso el caso 4 queda en S̃ ≥ 0,225, que está lejos de la zona mala de ψ (S̃ ≈ 0,09). Esta es una versión débil de (M), y sí se puede probar.

## Enunciado

**Teorema 8.** Para todo α ∈ (0, 1/2], Z_α es super Cauchy. Además vale (M′): F̃(y_m) ≤ 1 − 1/(π√(2(1−α²))) ≤ 1 − 1/(π√2) ≈ 0,775.

Con la Proposición 2 (Lévy), el Teorema 6 y PRUEBA_3, el lado positivo de la familia positiva queda probado en todo (0, 1/2]. El rango (1/2, α*) sigue abierto.

## Lo que se usa (todo ya está en PRUEBA / PRUEBA_2)

- (a) f̃ es log-cóncava para α ≤ 1/2 (Simon 2011). De ahí: ℓ es no creciente, ℓ ≤ f̃/F̃, h es no decreciente y f̃(y_m) = sup f̃.
- (b) h → α en +∞, así que h ≤ α.
- (c) Var Y = σ² = (π²/6)(α⁻² − 1), por Mellin. Esto es el cálculo de PRUEBA, Prop. 3 (c), sin la cita de Bobkov–Chistyakov, que ya no se usa.
- Lema 5: f̃ ≤ k/e ≤ 1/e. Se usa sólo en el caso 2.

## Prueba

**Lema 9 (elemental).** Si una densidad cumple f ≤ M, su varianza es ≥ 1/(12M²).

*Prueba.* Sea c la media, r = 1/(2M) y g = M·1{|y − c| ≤ r}.
- f − g es ≤ 0 en la banda y ≥ 0 fuera de ella, y ∫(f − g) = 0.
- Entonces ∫(f − g)((y−c)² − r²) ≥ 0, y por lo tanto ∫(y−c)² f ≥ ∫(y−c)² g = 1/(12M²). ∎

**Paso 1, (M′).**
- Sea M = f̃(y_m). Por el Lema 9 y (c), M ≥ 1/(√12 σ).
- Por (b), M = h(y_m)·S̃(y_m) ≤ α S̃(y_m).
- Juntando: S̃(y_m) ≥ 1/(α√12 σ) = 1/(π√(2(1−α²))) ≥ 1/(π√2) = 0,22507…

**Paso 2, el caso 4.**
- Si ℓ(y) > 0, entonces y < y_m, porque ℓ es no creciente y ℓ(y_m) = 0. Luego S̃(y) > S̃(y_m) ≥ 1/(π√2).
- Si además F̃(y) > 1/2, entonces S̃(y) ∈ [1/(π√2), 1/2).
- Como en el Teorema 6: (∗) izquierda − derecha ≤ f̃·w(F̃) − 1 ≤ α ψ(S̃) − 1.
- Por la cota analítica de PRUEBA_2:

  ψ(x) ≤ 2 + x − (2π²/3 − 2)x² ≤ 2   para x ≥ 1/(2π²/3 − 2) = 0,21835…,

  y 0,22507 > 0,21835. Así que α ψ(S̃) ≤ 2α ≤ 1.
- Los casos 1, 2 y 3 son los del Teorema 6 y valen para todo α ≤ 1/2. ∎

## Controles

`exp11_caso4.py` y `exp11_salida.txt`:
- 1/(π√2) > 1/(2π²/3 − 2), comprobado con mpmath.iv a 30 dígitos.
- Una cota por cajas, independiente de la anterior, da sup ψ ≤ 1,94569 < 2 en [1/(π√2), 1/2]. Usa que x/(1−x) crece y 2πx cot(πx) decrece.
- Los valores de σ y de las cotas en α = 0,4889 y 1/2 [N]: S̃(y_m) ≥ 0,258 y 0,260.
- Con α = 1/2 el valor exacto es S̃(y_m) = 1 − 2Φ̄(1) = 0,683. exp05b da F̃(y_m) ≤ 0,367 en toda la grilla. La cota es floja pero alcanza.

## Comentarios

- **Holgura.** El margen de la constante es chico (0,2251 contra 0,2184), pero es exacto. Usar el factor √(1−α²) o el valor numérico de ψ (≤ 1,946) da más holgura.
- **Qué se volvió redundante.** El Teorema 6 con su constante c (α ≤ 0,4867) y la Proposición 2 (Lévy) quedan como casos particulares. La Proposición 3 con (M) ya no hace falta.
- **Qué queda a cargo de la revisión.** Todo depende de lo que está en revisión: Simon 2011 (a), el límite del hazard (b), la varianza por Mellin (c) y el Lema 5. Si la revisión encuentra algo en (b), en la serie o en la parametrización, esto cae con ellos.
