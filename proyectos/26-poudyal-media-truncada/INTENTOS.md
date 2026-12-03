# Proyecto 26 — Intentos

## Intento 1 (2026-12-03): prueba completa
- Fuente verificada en el TeX de arXiv:2401.14593 (v4 = versión de Risks): Conjetura 1, contexto exponencial en θ = 1/α, Teorema 1 condicionado. Novedad: una sola cita, que no la trata.
- Reescritura como mezcla de uniformes por trozos (Lema 1); comprobada contra la fórmula del paper (`exp01`, dif. ≤ 7e-5 por cancelación en float; exacta con mpmath).
- Prueba: TP2 de las probabilidades de grupo bajo MLR (Lema 2) + media ponderada con pesos TP2 (Lema 3). [D]
- Corolarios: Teorema 1 del paper sin la conjetura; límite θ → ∞ es (t+T)/2; errata menor en el caso t = c_l (u_l/A₁ = 0/0).
- Necesidad: ventana en un grupo ⇒ g constante; lognormal en σ (no MLR) da g no monótona (`exp02`, [N]).
- Lean: `lean/ConjeturaPoudyal.lean`, 0 sorry. La TP2 de la exponencial se hizo con Cauchy (valor medio) para evitar integrales dobles; un primer intento usó `simp only at h` innecesario (sin progreso), corregido.
