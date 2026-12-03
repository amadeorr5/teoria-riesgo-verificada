# Revisión independiente: reducción a niveles (Teorema R) y motores exp76 / exp78

Fecha: 2026-12-03. Textos revisados, en el commit `85df0a6`:
- `reduccion_niveles.md`;
- `INTENTOS.md`, entradas 52–54;
- `experimentos/exp76_r5_perezoso.py`, `exp78_r5_r3.py` y `exp77_nivel.py`;
- los registros `exp76_c4_G2*.txt`, `exp76_c4_G29.txt.gz` y `exp76_c4_G30.txt`.

Script: `experimentos/revision_niveles.py`. Reutiliza sólo el código propio de la revisión anterior (`revision_c3.py`). El código del autor se corre en una sola parte, X78, para obtener el árbol, que después se verifica con código propio.

## Resumen de veredictos

| Punto | Veredicto |
|---|---|
| (a) Lemas 1 y 2 (pegado) | **Correctos.** Detalle de redacción con μ entero. |
| (b) Lema 3 e inducción | **Correctos.** Cubren todo μ ≥ 3 con N₃..N₇. Con esta vía N₇ hace falta. |
| (c) Hipótesis ocultas | **Ninguna.** T > 1 es automático con μ ≥ 3. N_c tiene que valer para todo n, y así está enunciado. |
| (d) Numérica, μ ≥ 8 | **80/80** familias (n = 6, 7) admiten S ∈ {⌊μ⌋, ⌊μ⌋+1}. El pegado construido explícitamente funciona en 60/60. |
| exp76 (R5 perezosa) | **Sólida.** c = 4: G23 completa (2973 hojas, 3830 nodos internos) y G21, G22, G24–G27 y G30 verificadas. G29: estructura completa (162 597 hojas, 318 839 nodos internos) y una muestra de 3000 hojas y 400 nodos internos, sin fallas. |
| exp78 (R3 propagada) | **Sólida dada π̄.** c = 3, G13: 334 hojas verificadas con mi propia R3 propagada. |

## (a) Pegado

**Lema 1.** Sean V₁ = a + B₁ y V₂ = b + B₂, con Bₖ ~ Bernoulli(fₖ). En el acoplamiento contramonótono:
- si f₁ + f₂ ≤ 1, los eventos {B₁ = 1} y {B₂ = 1} se toman disjuntos, y B₁ + B₂ ∈ {0, 1};
- si no, se toman disjuntos {B₁ = 0} y {B₂ = 0}, y B₁ + B₂ ∈ {1, 2}.

Los casos degenerados fₖ ∈ {0, 1} entran en alguno de los dos. **Correcto.**

**Lema 2.**
- Sea Vₖ con la ley de Sₖ bajo πₖ, y sorteemos el vector del grupo Jₖ según πₖ(· | Sₖ = Vₖ). Los condicionales sólo se usan en valores de probabilidad positiva.
- La ley del vector del grupo Jₖ es Σ_v P(Sₖ = v) πₖ(· | Sₖ = v) = πₖ. Entonces cada marginal X_i, con i ∈ Jₖ, es la de πₖ, que es la correcta.
- La dependencia entre grupos no afecta las marginales. Es un acoplamiento válido de toda la familia, y S = V₁ + V₂.

**Minimalidad.** Toda S posible es entera y tiene media μ. Para t entero, E(S−t)₊ ≥ (μ−t)₊ por Jensen, y la ley en {k, k+1} (con k = ⌊μ⌋) alcanza esa cota en todo t entero. Como las dos funciones son lineales entre enteros, la ley de dos puntos es la mínima convexa. **Correcto.**

**Detalle.** El texto dice "esos enteros son ⌊μ⌋ y ⌈μ⌉". Si μ es entero, ⌈μ⌉ = ⌊μ⌋, y la ley es δ_μ (masa 0 en el otro punto). Conviene escribir {⌊μ⌋, ⌊μ⌋+1}, como en el enunciado de N_c.

**Control L.** En 60 familias con μ ≥ 7.5 y n = 6..8:
- partí la familia con el Lema 3;
- resolví cada parte por LP de dos puntos;
- pegué las partes **explícitamente**, contramonótono más condicionales.

Las marginales coinciden con error ≤ 1e-8 y S ∈ {⌊μ⌋, ⌊μ⌋+1}.

## (b) Partición e inducción

- **E X ≤ 3/2.** Una pmf no creciente en {0..3} es mezcla de uniformes en {0..k}, de media k/2 ≤ 3/2. Comprobado además en 20000 pmf racionales.
- **Lema 3.** Se agregan índices, en cualquier orden, hasta que μ_J ≥ 3. Antes del último paso μ_J < 3, así que μ_J < 3 + 3/2 = 9/2, y μ_{Jᶜ} > μ − 9/2 ≥ 3.
  - El borde μ = 15/2 funciona porque la desigualdad es estricta.
  - Ambas partes son no vacías.
  - Comprobado en Q en 20000 familias desordenadas.
- **Inducción en n.** Una familia con μ ∈ [3, 15/2) usa N_c con c = ⌊μ⌋ ∈ {3, …, 7}. Con μ ≥ 15/2, las dos partes tienen μ ≥ 3 y menos componentes, se aplica la inducción y se pegan. Cubre todo μ ≥ 3.
- **N₇ se usa sólo para μ ∈ [7, 7.5)**, y con esta vía hace falta. Los ejemplos del texto no tienen ninguna partición con ambas partes ≥ 3, verificado por enumeración en Q:
  - (1.4 ×4, 0.7): μ = 6.3;
  - (1.45 ×5): μ = 7.25.

  En los dos, las medias se realizan con pmf no crecientes, porque son ≤ 3/2.

## (c) Hipótesis laterales

- **T > 1 es automático.** μ ≤ 3T, con igualdad sólo si cada X_i ∈ {0, 3}. Una pmf no creciente con p(1) = p(2) = 0 tiene p(3) = 0, y entonces μ = 0. Así que μ ≥ 3 implica T > 1. Verificado en 20000 familias racionales. La prueba de N₃ no usa T de todos modos.
- **Uniformidad en n.** N_c se aplica a subfamilias de cualquier tamaño, de modo que tiene que valer para todo n. Así está enunciado, y N₃ (`teorema_c3.md`) es uniforme en n.
- **Conclusión global.** Para la frase final ("la suma mínima existe para toda familia"), K3 cubre μ < 3 con T > 1 y `teorema_L2.md` cubre T ≤ 1. El texto ya lo dice.

## (d) Numérica con μ ≥ 8

El LP de factibilidad se plantea sobre los vectores con S ∈ {⌊μ⌋, ⌊μ⌋+1}. Las pmf son mezclas de uniformes con mucho peso en k = 3.
- Resultado: 35 familias con n = 6 y 45 con n = 7, todas con μ ≥ 8. **Todas** admiten el acoplamiento de dos puntos.
- Es punto flotante: funciona como control.

## Motores

**exp76 (R5 perezosa).**
- La regla es la de exp71: un conjunto incompatible (∃ presentes ∀ ubicaciones: mejora) no puede estar entero en supp(π̄).
- Que los incompatibles se busquen sólo en el soporte primal cambia nada más que **qué** conjunto se elige. La ramificación sigue siendo exhaustiva.
- La caché va por conjunto de tipos, con presentes fijos dentro de cada clase, así que es correcta.
- Ahora el registro trae los nodos internos (E, I). Con eso la cobertura se verifica sin re-ejecutar: cada hijo E∪{t} de un nodo interno es un nodo registrado (los aciertos de memo están registrados en otra parte del registro), y los conjuntos sólo crecen, así que el árbol está bien fundado.
- Verificación en c = 4, con código propio:
  - en cada clase, presentes (R4) y |T| (R1–R3) coinciden con el registro;
  - **G23 completa:** 2973/2973 hojas con Farkas en Q y 3830/3830 nodos internos con un incompatible confirmado por mi R5 (122 conjuntos distintos);
  - G21, G22, G24–G27 y G30 cierran en la raíz, verificados;
  - **G29** (`.gz`, 162 597 hojas y 318 839 nodos internos): estructura completa verificada (raíz, todos los hijos registrados y conjuntos disjuntos de E). En muestra: 3000 hojas al azar verificadas en Q y 400 nodos internos al azar con incompatible confirmado por mi R5 (105 conjuntos distintos). Sin fallas. |T| = 61 y 2 presentes, como en el registro.

**exp78 (R3 propagada a las exclusiones).** El argumento:
- En un nodo E (hipótesis: ningún punto de supp(π̄) es de un tipo de E), sea t con un intercambio neutro con un presente.
- Si t ∈ supp(π̄), el intercambio con ε < min da otro óptimo π′. Como π̄ está en el interior relativo, supp(π′) ⊆ supp(π̄).
- Entonces los productos estarían en supp(π̄). Si alguno está excluido (en E, o fuera de T, que es una exclusión válida en la raíz), t también lo está.
- El punto fijo es una inducción sobre esa regla.

Es la misma justificación que validó la revisión de K3 para R3 con exclusiones de rama. **Sólida, siempre que las hipótesis de rama se refieran a π̄**, como ya está escrito.

Detalles:
- Los presentes nunca se excluyen, porque los conjuntos de R5 salen de tipos no presentes. Entonces la hoja "presente excluido (R3 con exclusiones)" no puede darse. Es inocua.
- **Verificación:** re-ejecuté exp78 en c = 3, G13 (x = 3e₁, y = 3e₂+2e₃). Cierra con 334 hojas y 379 nodos internos, como dice el intento 54. Las 334 hojas verifican en Q con **mi** R3 propagada, y los 53 incompatibles distintos se confirman con mi R5.
- Los registros `exp78_c4_G20.txt` y `exp78_c5_B17.txt` están vacíos (corridas en curso), así que no se revisan.

## Correcciones requeridas

1. `reduccion_niveles.md`, Lema 2: escribir {⌊μ⌋, ⌊μ⌋+1} en lugar de {⌊μ⌋, ⌈μ⌉}, para no confundir cuando μ es entero.
2. Agregar al Lema 2 una línea con el cálculo de las marginales (Σ_v P(Sₖ = v) πₖ(· | Sₖ = v) = πₖ) y la observación de que T > 1 es automático con μ ≥ 3.
3. En el estado: C3 para L = 3 queda reducida a N₄..N₇. Hoy c = 4 tiene 46/47 clases, con G20 abierta, y c = 5, 6 y 7 están incompletos. El Teorema R es correcto, pero **no** debe leerse como C3 probada.
4. Para G29, cuya verificación completa es cara: mantener el registro con los nodos internos (ya está) y el sha256. Cuando terminen las corridas de exp78, guardar sus registros con los nodos internos, igual que exp76.

## Salida de `revision_niveles.py`
```
(partes corridas por separado: P L N 52 s; X76 1180 s; X78 195 s)
OK  P: E X <= 3/2 en 20000 pmf no crecientes racionales (máx 1.4898989898989898)
OK  P: Lema 3 (voraz) da mu_J en [3, 9/2) y mu_Jc >= 3 en todas las familias con mu >= 15/2
OK  P: los ejemplos (1.4 x4, 0.7) y (1.45 x5) no admiten partición con ambas partes >= 3
OK  P: mu >= 3 implica T > 1 (20000 familias racionales)
OK  L: pegado explícito (Lemas 1-2) en 60 familias con mu >= 7.5, n = 6..8: marginales exactas (err <= 1e-8) y S en {floor mu, floor mu + 1}
OK  N: {6: 35, 7: 45} familias con mu >= 8 (n = 6, 7): todas admiten S en {floor mu, floor mu + 1} (LP)
RESULTADO: TODO OK  (52s)
OK  X76 c=4 G21 x=(3, 1, 0, 0) y=(0, 1, 3, 2): |T| = 80, 4 presentes; árbol bien formado (0 internos, 1 hojas); 1 hojas verificadas en Q, 0 nodos internos con incompatible propio (0 conjuntos distintos)
OK  X76 c=4 G22 x=(3, 1, 0, 0) y=(0, 1, 3, 3): |T| = 52, 6 presentes; árbol bien formado (0 internos, 1 hojas); 1 hojas verificadas en Q, 0 nodos internos con incompatible propio (0 conjuntos distintos)
OK  X76 c=4 G23 x=(3, 1, 0) y=(0, 3, 3): |T| = 63, 4 presentes; árbol bien formado (3830 internos, 2973 hojas); 2973 hojas verificadas en Q, 3830 nodos internos con incompatible propio (122 conjuntos distintos)
OK  X76 c=4 G24 x=(3, 1, 0, 0) y=(1, 1, 2, 2): |T| = 54, 6 presentes; árbol bien formado (0 internos, 1 hojas); 1 hojas verificadas en Q, 0 nodos internos con incompatible propio (0 conjuntos distintos)
OK  X76 c=4 G25 x=(3, 1, 0) y=(1, 3, 2): |T| = 34, 6 presentes; árbol bien formado (0 internos, 1 hojas); 1 hojas verificadas en Q, 0 nodos internos con incompatible propio (0 conjuntos distintos)
OK  X76 c=4 G26 x=(3, 1, 0) y=(2, 1, 3): |T| = 48, 2 presentes; árbol bien formado (0 internos, 1 hojas); 1 hojas verificadas en Q, 0 nodos internos con incompatible propio (0 conjuntos distintos)
OK  X76 c=4 G27 x=(3, 0) y=(3, 3): |T| = 21, 2 presentes; árbol bien formado (0 internos, 1 hojas); 1 hojas verificadas en Q, 0 nodos internos con incompatible propio (0 conjuntos distintos)
OK  X76 c=4 G30 x=(3, 1, 0) y=(3, 1, 3): |T| = 31, 2 presentes; árbol bien formado (0 internos, 1 hojas); 1 hojas verificadas en Q, 0 nodos internos con incompatible propio (0 conjuntos distintos)
OK  X76 G29: |T| = 61, presentes 2 (registro 61, 2)
OK  X76 G29: 162597 hojas y 318839 nodos internos leídos del .gz
OK  X76 c=4 G29 (muestra): |T| = 61, 2 presentes; árbol bien formado (318839 internos, 162597 hojas); 3000 hojas verificadas en Q, 400 nodos internos con incompatible propio (105 conjuntos distintos)
RESULTADO: TODO OK  (1180s)
    exp78 c=3 G13 x=(3, 0, 0) y=(0, 3, 2): CERRADA (hojas 334, nodos internos 379, |T|=44, presentes 4) (187s)
OK  X78 c=3 G13: 334 hojas verificadas con R3 propagada propia, 379 internos, 53 incompatibles confirmados con R5 propia
RESULTADO: TODO OK  (195s)
```
