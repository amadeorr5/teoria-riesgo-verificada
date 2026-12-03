# Intentos — 08 productos dependientes

## Intento 1 (2026-12-02): el caso de signos ±1
- LP sobre los 2^d patrones de signo. Conjeturé la fórmula δ = max(0, max_{|S| impar}(1 − g(S))) y la probé: la cota inferior sale de 1 − |TΔS| ≤ 1{impar}, y la construcción con un átomo en S más el politopo par (Jeroslow).
- Verificación: 3000 casos LP contra fórmula, 0 diferencias (`exp01`).

## Intento 2 (2026-12-02): densidades lineales con falla de paridad
- LP multimarginal discretizado (`exp02`). Reproduce los BRA del paper.
- Signos nivel a nivel con módulos comonótonos: muy por debajo del óptimo. El óptimo rompe la comonotonía.
- Estructura de "tres patas" (dos coordenadas comonótonas y una antimonótona) → conjetura para el caso continuo.
