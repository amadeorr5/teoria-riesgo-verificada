# 25 — Peor caso de RVaR bajo DFR (radar R20)

**Estado:** En exploración (03/12/2026).
- **Sólo media:** resuelto en forma cerrada y revisado (`revision.md`, bf19c57: correcto). sup RVaR = κ o e^{κ−1}, con κ = RVaR(Exp(1)); inf = 0 si β < 1. Es la parte de **media** del primer ítem de §6 de la fuente, no el ítem entero.
- **Convención.** En la convención de Barlow–Proschan (átomo en 0 permitido) el sup es un **máximo**, alcanzado por (1−p)δ₀ + p·Exp(media 1/p). En la lectura literal de la Def. 2.1 de la fuente (con densidad) no se alcanza.
- **Media y segundo momento, β < 1: respondido.**
  - **Sup: Teorema 2 [D, N] revisado** (`revision_2.md`, 63fb513).
    - Tres regímenes: Teorema 1 si m₂ ≥ 2e^{κ−1}; (m₂/2)(κ − ln(m₂/2)) si 2e^{κ−2} ≤ m₂ ≤ 2e^{κ−1}; y un régimen mixto con tasa de falla de dos escalones, dado por una ecuación escalar.
    - La unicidad de la raíz (paso 10) está revisada (revisión 3).
    - Con "= m₂", en el régimen 1 el sup no se alcanza.
  - **Inf: Teorema 3 [D, N], revisado** (`revision_3.md`, 7918034). W = 0 ⟺ m₂ ≥ 2/(1−β). Los regímenes están probados para todo α ≥ 0 (§3.6).
- **β = 1 (TVaR) con segundo momento:** revisado. El sup tiene los valores y regímenes del Teorema 2; en el régimen 1 el maximizador no es único y el sup se alcanza con "=". El inf es TVaR(Exp(1)), y no se alcanza si α > 0.
- **DFRA (en curso, 2026-12-03).**
  - Sólo media: Teorema 4 (§3.7) [D, N], sin revisión: sup = κ/((1−α)(1+y_α)), con el extremo α·δ₀ + cola exponencial corrida.
  - Media y segundo momento: Teorema 5 (§3.8) [D, N], sin revisión, en forma cerrada.
    - sup: Exp(1) mezclada con una cola desde y_α;
    - inf: lo mismo con una cola desde y_β; vale 0 si m₂ ≥ (y_β²+2y_β+2)/((1−β)(1+y_β)²).
- **Abierto:** otras nociones de envejecimiento (NWU, NWUE, DMRL).
- **Paquete:** nota en inglés (BORRADOR) y apunte en español en `nota/` y `apunte/`.
**Inicio:** 2026-12-03

## Enunciado
Su, Hu & Zou, *Extreme-case Range Value-at-Risk under increasing failure rate*, arXiv:2506.23073, Conclusión: "How to find the extreme-case RVaR under the mean/variance ambiguity sets of distributions with DFR property or other ageing notions?" Dadas la media (y la varianza) de X ≥ 0 con ley DFR, hallar sup e inf de RVaR_{α,β}(X) y las leyes extremas. Verificado en la fuente TeX (v1, única versión).

## Novedad / estado del arte
- **Clásico:** Barlow–Marshall (1964) para VaR, el caso TVaR (trivial), el inf coherente (orden convexo) y la representación por la tasa acumulada.
- **Nuevo:** la forma cerrada del sup de RVaR_{α,β} con 0 < α < β < 1 y su vínculo con la pregunta de Su–Hu–Zou. No es una técnica nueva.
- No hay trabajos posteriores sobre DFR (arXiv, OpenAlex, Crossref y la revisión; búsqueda del 2026-12-03).

## Plan
1. Leer la fuente y fijar convenciones (RVaR, DFR, conjuntos de ambigüedad).
2. Caso sólo media, DFR: conjetura de extremos tipo Barlow–Marshall (masa en 0 + exponencial).
3. Exploración exacta y numérica (máximo 2 procesos de CPU).

## Decisiones
- 2026-12-03: se elige R20 entre los ítems sin atacar. R6 tiene dos grupos activos y es combinatoria pura; R8 probablemente está refutado (Zenodo); R12 ya está resuelto; R15 es reformalización; R29 ya tiene prueba en el radar y sólo falta empaquetarla. R20 es investigación abierta y actuarial.

- 2026-12-03: se aplicaron las precisiones de la revisión: alcance, las dos convenciones, encuadre de la novedad, finitud en el Corolario, DFRA como esbozo, y la observación sobre 𝓕* y el Thm 3.4.
- 2026-12-03: para media y varianza se eligió KKT (separación en ℝ³ más análisis de convexidad de ψ por tramos) en lugar de intercambio. Da la estructura por necesidad, y el régimen u = 1 por un certificado de suficiencia autocontenido.

## Fuentes
- arXiv:2506.23073.
