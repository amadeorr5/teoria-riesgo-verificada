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
- **DFRA: revisado** (`revision_4.md`, 033b840; las correcciones O1–O5 están aplicadas, y la nota y el apunte incluyen DFRA).
  - Sólo media: Teorema 4 (§3.7) [D, N]. El caso VaR es clásico (Sengupta 1994, Tabla 2, verificado en la revisión 4).
    Valor: sup = κ/((1−α)(1+y_α)), con el extremo α·δ₀ + cola exponencial corrida.
  - Media y segundo momento: Teorema 5 (§3.8) [D, N], en forma cerrada.
    - sup: Exp(1) mezclada con una cola desde y_α;
    - inf: lo mismo con una cola desde y_β; vale 0 si m₂ ≥ (y_β²+2y_β+2)/((1−β)(1+y_β)²).
- **NWUE, IMRL y DMRL con sólo la media: Teorema 6 (§3.9) [D], revisado** (`revision_5.md`, f40dc81). Las correcciones O1–O5 están aplicadas, y la nota y el apunte incluyen el Teorema 6.
  - El método usa τ(y) = TVaR_{1−e^{−y}}. NWUE ⟺ τ′ ≥ 1, DMRL ⟺ τ cóncava, IMRL ⟹ τ′ no decreciente con τ′(0) = 1.
  - NWUE: sup = 1/(1−α) − δ.
  - IMRL: el mismo sup que DFR.
  - DMRL: sup = 1 + y_α, inf = min(1, κ).
  - Chequeos en exp13 y exp13b.
- **NWU ⟺ g superaditiva [D]** (la recíproca, por la revisión 5). Con un LP (exp13), el sup coincide con el de DFRA en 3 de 4 pares; en (0,9; 0,99) queda 5·10⁻³ por encima, dentro de la relajación de la grilla. Conjetura [C].
- **NWU: la conjetura sup_NWU = sup_DFRA es falsa [D] (§3.10, 2026-12-03), revisado** (`revision_6.md`, 4a958c8; O1–O6 aplicadas, nota y apunte recompilados). La ley geométrica (g = (α/(1−α))⌊y/a⌋) es NWU y da RVaR = α/(1−α) si b ≤ 2a, por encima de DFRA cuando δ > (1−α)(1+y_α); por ejemplo, 9 > 7,901 en (0,9; 0,95). En (0,9; 0,99), una familia rampa–meseta da 9,2646 > 9,2253. El sup exacto sigue abierto [C]: está en [9,2646; 9,635] según los LP de exp14.
- **NWU, Teorema 8 [D] (§3.11, 2026-12-03), revisado** (`revision_7.md`, 4c8d173; R1–R5 aplicadas; en la nota es la Proposición `prop:nwu`, y también está en el apunte): sup_NWU RVaR_{α,β} = α/(1−α) (geométrica) si y sólo si β ≤ β* = α + α²(1−α)/(2−α). La prueba de (a) usa un certificado dual explícito (k-tuplas g(ka+Z) ≥ k g(a+Z/k), con pesos (1−q)²q^{k−1}), y la de (b) una perturbación de segundo orden de la escalera. La conjetura C1 de la §3.10 era falsa tal como estaba enunciada: por ejemplo, en (0,9; 0,98) la familia da 9,0306 > 9.
- **NWUE y DMRL con media y segundo momento: Teorema 9 (§3.12) [D, N], sin revisión** (2026-12-03).
  - Clave: con M = τ′ (τ(y) = TVaR_{1−e^{−y}}), RVaR = 1 + ∫wM es lineal y **E X² = 1 + ∫M²e^{−y}** (Lema C). NWUE ⟺ M ≥ 1 con Me^{−y} no creciente; DMRL ⟺ M no creciente en [0,1].
  - NWUE: sup = κ + r − ln(1+r), r = √(e^{a}(m₂−2)), hasta m₂ = e^{a}+e^{−a}; inf = b − ln(1+r_b) o κ − c_b(r_b − ln(1+r_b)), r_b = √(e^{b}(m₂−2)), y 0 desde m₂ = e^{b}+e^{−b}. Formas cerradas, por certificado de Lagrange.
  - DMRL: sup = 1 + a√((m₂−1)/α) si m₂ ≤ 1+α; después, una minimización escalar (no convexa, reducida por puntos extremos). inf = 1 − √(s/β)(1−κ) si κ ≤ 1; si κ ≥ 1, la misma minimización escalar con otros parámetros.
- **Abierto:** sup exacto de NWU para β > β* (conjetura C2 de la §3.10; en (0,9; 0,95) el sup es exactamente 9), IMRL con segundo momento, e inf de NBUE.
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
