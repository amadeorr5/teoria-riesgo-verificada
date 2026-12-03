# Intentos — 08 productos dependientes

## Intento 1 (2026-12-02): el caso de signos ±1
- LP sobre los 2^d patrones de signo. Conjeturé la fórmula δ = max(0, max_{|S| impar}(1 − g(S))) y la probé: la cota inferior sale de 1 − |TΔS| ≤ 1{impar}, y la construcción con un átomo en S más el politopo par (Jeroslow).
- Verificación: 3000 casos LP contra fórmula, 0 diferencias (`exp01`).

## Intento 2 (2026-12-02): densidades lineales con falla de paridad
- LP multimarginal discretizado (`exp02`). Reproduce los BRA del paper.
- Signos nivel a nivel con módulos comonótonos: muy por debajo del óptimo. El óptimo rompe la comonotonía.
- Estructura de "tres patas" (dos coordenadas comonótonas y una antimonótona) → conjetura para el caso continuo.

## Intento 3 (2026-12-02): conjetura de tres patas con θ = −1, y su refutación
- Patas (Q(U), Q(U), Q(1 − U/2)), U ~ U[0, 2/3]. Valor exacto 3√2/2·arcsin√(2/3) − 16√3/15 ≈ 0,1790117 (`exp03`).
- El potencial dual queda determinado por las patas y viola la desigualdad (≈ −8,6·10⁻⁴ cerca de la unión). No es óptimo.
- Dos fases (patas hasta u = s más LP en el bloque negativo, con valor exacto de un plan válido): M₃ ≥ 0,179024 (`exp04`). Refutación [N].
- Conjetura refinada [C]: en el bloque negativo, la estructura de Wang–Wang (producto constante más una cola). Certificación pendiente.
