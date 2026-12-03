# Proyecto 27 — Intentos

## Intento 1 (2026-12-03)
- Fuente leída (TeX de arXiv:2603.11129): s_n = Var(ln M_n), probado por Doumas; la monotonía figura como abierta (marzo de 2026).
- Prueba propia [D] por orden dispersivo: ψ′ = t r(u)/r(v) < 1 ⇔ K(s)/s decreciente ⇔ (1−a)/(−ln a) + a/(−ln(1−a)) > 1, que sale de −ln x < (1−x)/x. Vale para x real y da Var estrictamente decreciente.
- Numérica `exp01` (mpmath, 200 dígitos): identidad de varianza, s_n decreciente para n ≤ 300, ψ′ < 1 en grilla.
- **Chequeo de novedad (después de la prueba):** OpenAlex lista entre los que citan Doumas 2022 a Giam, "Decreasing nature of a sequence related to the Coupon Collector's problem", SPL 236 (2026) 110790. No se pudo leer (403). Proyecto pausado hasta compararlo.
- Lección: el chequeo de citas en OpenAlex del paper que plantea la conjetura (no sólo del último paper) tiene que ir antes de probar.
