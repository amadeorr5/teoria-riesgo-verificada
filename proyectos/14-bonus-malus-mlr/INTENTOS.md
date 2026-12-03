# Intentos — 14 bonus-malus MLR

## Intento 1 (2026-12-02): reproducir el contraejemplo del relevamiento
- Ecuaciones de corte contra álgebra lineal, a 60 dígitos: coinciden. El cociente baja de 9,108 a 7,210 entre las clases 5 y 6.

## Intento 2 (2026-12-02): achicar el contraejemplo
- Búsqueda en reglas de tres columnas: aparecen violaciones con K = 4, 5 y 6, y ninguna con K = 2 o 3.
- El de K = 4 tiene una regla natural (+1 con un siniestro, al tope con dos o más). El desarrollo da π(4)/π(3) = 1 − 2λ + O(λ²).
- La primera búsqueda con reglas uniformes dio violaciones falsas por cancelación en e^λ − Σλ^k/k!; se corrigió sumando la cola directamente.

## Intento 3 (2026-12-02): Teorema A
- Con un siniestro efectivo, la recursión es un promedio sobre ventanas que se corren a la derecha. Prueba por inducción, sin derivadas.
- El control numérico en doble precisión dio falsos positivos (probabilidades ~10⁻²⁰); en mpmath no hay violaciones.

## Intento 4 (2026-12-02): Lean
- `Contraejemplo.lean`: balance con `field_simp; ring`. Para la desigualdad, la identidad exacta del polinomio en d = E − lo y cotas d^k ≤ d·h^{k−1}. El primer intento con `nlinarith` directo se quedó sin tiempo; con `linarith` sobre los monomios funcionó.
- `UnSiniestro.lean`: recursión con `attach` para la terminación; lemas de promedio en ventanas `Ico`.

## Pendiente
- (b) uniforme: buscar una prueba (TP2 de la sucesión de renovación).
- (Hecho) PDF leído: marco reflejado, Teorema 4 (+1/−d), Ej. 6 (vale) y Ej. 7 (falla con ley no MLR).

## Intento 5 (2026-12-02): caso (b) uniforme
- Reducción a la TP2 de los coeficientes a_{j,n}. Los menores consecutivos son ≥ 0 para h = 1, 2, 3 (`exp04`). Falta la prueba.

## Empaquetado (2026-12-03)
- Nota en inglés `nota/main.tex` (DRAFT) con el Teorema A, el contraejemplo K = 4 y la reducción h = 1 presentada como problema abierto. Apunte de estudio `apunte/apunte_bonus_malus_mlr.tex`.
- Se rechequeó con sympy que los pesos del contraejemplo salen de las ecuaciones de corte, y la serie 1 − 2λ + (67/6)λ².
- La descripción combinatoria de b_{j,n} = n! a_{j,n} queda probada en una línea, desarrollando Π f(s_k). La TP2 sigue siendo numérica (n ≤ 26).

## 2026-12-03 — Aplicación de revision_2.md (83836b0)
- La reducción h = 1 (REDUCCION_h1.md, prop:red) quedó revisada, sin errores.
- O1: alcanza con 1 ≤ t ≤ j+1 (t > j da m_t(j) = 0), y con j ≤ K−1 para K fijo. Incorporado en REDUCCION, nota y apunte.
- O2: t = 1 es la pregunta de (w∗w)_j/w_j no decreciente; enlazado con §4.
- Nota: prop:red pasa a "reviewed"; nada nuevo demostrado.
