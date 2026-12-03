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
