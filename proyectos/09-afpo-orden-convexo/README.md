# 09 — Estática comparativa en orden convexo de las reglas AFPO (Niakh, Conj. 5.3)

**Estado:** Conjetura refutada (contraejemplo exacto en Lean, sin `sorry`); caracterización para n = 2 demostrada en papel; falta revisión independiente.
**Inicio:** 2026-12-02

## Enunciado
Niakh, *A fixed point approach for computing actuarially fair Pareto optimal risk-sharing rules*, Eur. Actuar. J. 15(1):297–334 (2025; online 11/11/2024), doi:10.1007/s13385-024-00405-4, arXiv:2303.05421, **Conjetura 5.3**:

> Si S = ΣX_i, S̃ = ΣX̃_i, E X_i = E X̃_i para todo i y S ≤_cx S̃, entonces h_i(S) ≤_cx h̃_i(S̃) para todo i,

donde h y h̃ son las reglas de reparto AFPO (Pareto óptimas y actuarialmente justas) de cada pool. Las definiciones exactas están en `TEOREMA.md` §1.

## Resultados (detalle en `TEOREMA.md`)
- **Teorema 1 [D][L].** Hay un contraejemplo exacto con v_1 = x²/2 y v_2 = x³/3, que es la familia σ_2 = 2σ_1 de la Prop. 5.4 del paper:
  - S ∈ {2, 12, 72} con probabilidades (1/4, 7/10, 1/20) y S̃ ∈ {2, 72} con (17/20, 3/20);
  - E X_1 = 39/4 y E X_2 = 11/4;
  - la conclusión falla para los dos participantes.
  - Lean: `lean/Contraejemplo.lean` (`AFPO.conjetura_5_3_falsa`).
- **§3 [D].** El mismo contraejemplo vale dentro de los Supuestos 2.1–2.2 al pie de la letra (pérdidas acotadas, Inada en el máximo), modificando v_i' sólo por encima de 65.
- **Teorema 2 [D].** Es la obstrucción general para n = 2. Supongamos que S y S̃ comparten el mínimo m > 0 (o el máximo M < ∞) y que el peso de Borch cambia (λ̃ ≠ λ). Entonces:
  - la conjetura falla para un participante;
  - si comparten los dos extremos, falla para los dos.
  - Con potencias σ_1 ≠ σ_2 y S ≠ S̃, el peso siempre cambia.
- **Corolario 2' [D].** La conjetura falla también en el esquema del propio paper: se dispersa sólo X_2, en forma independiente de X_1, conservando el rango. Ejemplo numérico en `exp04` [N].
- **Teorema 3 [D].** Caracterización para n = 2, con desutilidades en [0, ∞) e Inada en 0 y en ∞. La conjetura vale para todos los pools ⇔ todas las reglas de Borch son proporcionales ⇔ v_i'(x) = c_i x^σ con el mismo σ.
- **Lado positivo.** La Prop. 5.4 (Gamma) es consistente numéricamente para los dos participantes [N]; el paper sólo prueba el 2. Pregunta abierta [C]: ¿la conjetura vale cuando los soportes son [0, ∞)?

## Novedad / estado del arte
- La conjetura figura como abierta en arXiv v2. Los trabajos que citan el paper (OpenAlex, 02/12/2026) no la tratan.
- No se pudo leer la versión de EAJ (Springer pide login). **Pendiente: confirmar el enunciado y la numeración en el PDF publicado.**

## Estado de la formalización
- `lean/Contraejemplo.lean`: compila sin `sorry` (≈ 30 s); `#print axioms` da sólo `propext`, `Classical.choice` y `Quot.sound`.
- Qué cubre: la regla cerrada del paper es la raíz de Borch (existencia y unicidad), justicia actuarial, unicidad del peso, S ≤_cx S̃ para toda φ convexa en ℝ, y la falla de ≤_cx para h_1 y h_2.
- Qué queda fuera de Lean: el teorema de Borch (Pareto óptimo ⇔ condición de Borch, Teo. 2.3 del paper) y la lectura de E[·] de una ley finita como suma ponderada.
- Los Teoremas 2 y 3 están sólo en papel.

## Experimentos
- `exp01_radar.py` reconstruye el ejemplo del radar (σ = (1, 3)) con 50 dígitos [N].
- `exp02_contraejemplo_exacto.py` hace el control exacto del Teorema 1 con `fractions`.
- `exp03_prop54_gamma.py` hace el control numérico de la Prop. 5.4 (Gamma) para los dos participantes.
- `exp04_dispersion_individual.py` cubre el Corolario 2': dispersión sólo de X_2, independiente.

## Decisiones
- 2026-12-02: se eligió σ = (1, 2) en lugar del (1, 3) del radar. Con σ = (1, 2) la regla es la fórmula cerrada del paper y los átomos se eligen para que todo sea racional, con la raíz de Borch exacta. Así el contraejemplo cae dentro de la familia de la Prop. 5.4.
- 2026-12-02: no se redacta mail a Niakh; lo decide Amadeo.

## Fuentes
- F. Niakh, EAJ 15(1) (2025) 297–334; arXiv:2303.05421v2 (fuente LaTeX leída el 02/12/2026).
- K. Borch (1962), Econometrica 30 (Teorema de Borch, citado en el paper).
- Shaked–Shanthikumar (2007), *Stochastic Orders* (orden convexo, ess inf/ess sup).
