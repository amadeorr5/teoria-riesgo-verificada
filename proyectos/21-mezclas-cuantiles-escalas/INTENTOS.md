# 21 — Intentos

## Intento 1 (2026-12-03): masas atómicas
- `exp01`: compara máx_c de la masa atómica (izquierda) con máx_c (derecha). No aparece diferencia. **El diseño estaba mal**: en una ley dada el átomo está en un c fijo, y hay que comparar en el mismo c.
- Chequeo en papel: el VaR de mejor caso (Makarov) y el de peor caso (Thm 3 de la fuente) no separan.
- `exp02`: LP exacto por celdas con varios átomos (función soporte de la región de masas). Da diferencias positivas, incluso con F uniforme.
- `exp03`: búsqueda exacta en racionales con un átomo y dos escalones; hay 2578 casos. El más limpio es f = (2, 2/3) con corte 1/4, a = 1/2, c = 1/2: 5/9 > 1/3.
- `exp04`: densidades suaves. La potencia x^{-1/2} (ley de U²) separa. La forma cerrada √(2c)(√(1+s)−1)/s > (2−√2)√c vale para todo a ≠ 1 (prueba por t = √(1+s)). La exponencial truncada no separa en los casos probados.
- Uniforme, dos átomos {2/3, 5/4} con a = 2/3: 15/16 contra 5/6, con prueba a mano (`PRUEBA.md` §3b).
- **Resultado:** (i) y (iii) son falsas con n = 2. Abierto: n ≥ 3.

## Intento 2 (2026-12-03): n ≥ 3
- Con uniformes y n ≥ 3, (iii) vale: es la Prop. 2 de la fuente (MWW19, Thm 5: D_n = C_n). Por eso un contraejemplo necesita F no uniforme.
- `exp05`–`exp06`: LP reticular de masa atómica con n = 3. Los "éxitos" cerca de c ≈ 3 son artefactos del borde de la red. Con escalón empinado (3, 1/3) aparecen diferencias robustas.
- `exp07`: cota dual afín continua. Hay brecha en λ = (1/4,1/4,1/2) y c = 3/4, pero la dual no es ajustada.
- `exp08`: el LP reticular converge a 7/12 (izquierda) y 1/2 (derecha). Las dos cotas tienen prueba corta, que se generaliza a todo n ≥ 3 (`PRUEBA_n3.md`). Lo verifican `exp09` (exacto, n ≤ 8) y `exp10` (Monte Carlo).
- Correcciones de la revisión (a84d308) aplicadas: Sección 9, Conjecture 1; c ≤ min(a, 2−a); M_D leído como "no creciente"; cita de He.
