# 27 — Conjetura de Doumas (coleccionista de cupones con n jugadores)

**Estado:** Prueba propia [D] (sin revisión) de que s_n = Var(ln M_n) decrece estrictamente, vía orden dispersivo. **Probablemente ya resuelta por otro autor:** Giam, SPL 236 (2026) 110790, no leído (403). Pausado hasta leer ese paper.
**Inicio:** 2026-12-03 (radar R30)

## Enunciado
c_n = −(1/n) Σ_{j=1}^n (−1)^j C(n,j) ln j, w_n = −(1/n) Σ_{j=1}^n (−1)^j C(n,j) (ln j)². Conjetura (Doumas 2022): s_n = π²/6 + n w_n − n² c_n² es decreciente en n.

## Novedad / estado del arte
- Doumas, SPL 185 (2022) 109426 (conjetura); Doumas, SPL (2026) 110735, arXiv:2603.11129 (prueba s_n = Var(ln M_n) > 0 y dice que la monotonía "remains open").
- **K. K. Giam, "Decreasing nature of a sequence related to the Coupon Collector's problem", SPL 236 (2026) 110790** (en línea 21/04/2026; SSRN 6447308). Por el título, la resuelve. Sin acceso al texto.

## Plan de la demostración
Ver `PRUEBA.md`: ψ = G_{n+1}^{−1}∘G_n es una contracción estricta porque K(s)/s decrece, y eso se reduce a −ln x < (1−x)/x.

## Decisiones
- 2026-12-03: no se escribe nota ni apunte hasta comparar con Giam (2026). No se contacta a nadie.

## Fuentes
- A. V. Doumas, Statist. Probab. Lett. 185 (2022) 109426, doi:10.1016/j.spl.2022.109426.
- A. V. Doumas, Statist. Probab. Lett. (2026) 110735, doi:10.1016/j.spl.2026.110735; arXiv:2603.11129.
- K. K. Giam, Statist. Probab. Lett. 236 (2026) 110790, doi:10.1016/j.spl.2026.110790.
