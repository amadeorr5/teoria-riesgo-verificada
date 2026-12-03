# Intentos — 13 dados cargados L¹

## Intento 1 (2026-12-02): búsqueda numérica
- `exp01`: no hay contraejemplos para n ≤ 10, pero la búsqueda pierde fuerza con n.

## Intento 2 (2026-12-02): cota de tres puntos
- Extremos y centro, con desigualdad AM-GM: da 2(2√3 − 3)u ≈ 0,928u.
- Probé certificados lineales fijos (y independiente de p): no sirven, porque el problema es bilineal; con p = ½(e₀ + e_{n−1}) el certificado y = −e₀ + e_{n−1} − e_{2n−2} da exactamente u, pero sólo si p₀ = p_{n−1}.
- La prueba directa con (−1)^k da u sólo cuando P(−1)Q(−1) ≤ 0.

## Intento 3 (2026-12-02): relajación por bloques
- Masa en [1, n−2] y en [n, 2n−3] más la de p'∗q' repartida libremente. El mínimo es el mismo 0,928203·u (`exp02`): los bloques no agregan nada.
- La primera versión, con un LP adentro, era demasiado lenta; se reemplazó por la solución cerrada (llenar déficits primero).

## Intento 4 (2026-12-02): Lean
- `CotaInferior.lean` compila sin `sorry`.
