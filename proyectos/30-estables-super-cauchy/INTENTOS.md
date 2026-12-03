# 30 — Intentos

## 2026-12-03: verificación de la fuente, novedad, certificado
- **Fuente leída** (arXiv:2411.10139v2, el texto que tenía el radar). Revisé las Defs. 2.7 y 2.9, el criterio (6), el Teorema 2.5 (las estables de D⁻) y la Sección 4 (las dos conjeturas). El sentido del orden y la parametrización están chequeados (ver PRUEBA §0). Control: con Fréchet(1), que el paper prueba super Cauchy, el criterio da r no decreciente.
- **Novedad.**
  - OpenAlex lista 18 citantes de doi:10.1017/asb.2025.10054. Bajamos y buscamos "super-Cauchy"/"stable" en las versiones de arXiv de 2606.22884 (UVS), 2609.25452 (infinitamente divisibles), 2505.01739 (Chen–Hu–Shneer: estables sólo para (SD), no para ≤_skew), 2511.00764, 2507.16265, 2603.07842, 2611.27485 y 2512.07787. Ninguno decide si las estables son super Cauchy.
  - arXiv de Müller después de 2411.10139: 2609.26398 (el caso discreto), y nada más sobre el tema.
  - Ojo: la serie de citantes es activa (WUVS, etc.). Conviene avisar rápido.
- **Primer error mío:** la serie de 1 − G tenía Γ(nα+1) en lugar de Γ(nα), y daba un mínimo de Q negativo con α = 1/2. Lo corregí comparando contra la forma cerrada de Lévy y contra la integral. La serie corregida coincide con la integral.
- **Certificado** (`exp01`): con α = 24/25 y 97/100, K = −cot(πG) no es cóncava en tres puntos racionales. Usa intervalos con la serie convergente y una cota de cola explícita. Margen 8·10⁻⁴ (24/25).
- **Umbral** (`exp02`, `exp03`): α* ≈ 0,9553441 [N].
- **Positivo:**
  - Lévy probada a mano (Prop. 2).
  - Para α ≤ 1/2, reducción a la hipótesis (M) "moda de log Z ≤ mediana", vía la unimodalidad multiplicativa fuerte de Simon (2011) (Prop. 3). (M) se verificó numéricamente (`exp05`).
- **α = 1, β = 1** (`exp04`, `exp06`).
  - Primero probé mpmath con la integral de Nolan: demasiado lento, sin salida en 10 minutos, así que lo corté. Pasé a scipy en doble precisión (con log V para evitar inf·0).
  - Resultado: r baja desde x ≈ 3,6, una caída de alrededor de 5 %.
  - Certificado riguroso: V es creciente, así que alcanzan cotas de Riemann monótonas con `mpmath.iv` y n = 20000. Margen 0,07.
- **`exp05`/`exp05b`** ((M) para α ≤ 1/2). mpmath es lento; scipy dio la grilla completa. F̃(moda de log Z) ∈ [0,317; 0,368] ≤ 1/2.
  - Corrección mía: había escrito 2Φ̄(√2) para α = 1/2, pero lo correcto es 2Φ̄(1) = 0,317 (s g(s) = xφ(x)).

## 2026-12-03, segunda tanda (`PRUEBA_2.md`)
- **La cita de Bobkov–Chistyakov (sup f ≤ 1/σ):** no la pude verificar (arXiv no devolvió el texto). La reemplacé por una cota directa: con la representación de Kanter, k·log Z = log A(U) + Gumbel, así que f̃ ≤ k/e (Lema 5).
- **(M):** no la probé en general. Intenté reducirla a t_m·A(0) ≥ 0,47 con el truco E[(X − X²)e^{−X}] = 0; con α = 1/2 el margen es casi nulo (0,5).
- **El rango positivo sin (M):** con la cota del hazard h ≤ α y f̃ = hS̃ en la región F̃ > 1/2, salen todos los α ≤ 1/c ≈ 0,4867 (analítico; el método da hasta 0,48892) [D, sin revisión]. Más α = 1/2 (Lévy). El hueco (0,489; 1/2) queda abierto.
- **(1/2, α*):** no logré un α₀ explícito. Sin MSU para α > 1/2 se pierden las tres herramientas. La alternativa es computacional (cajas con intervalos).
- **S(1,β):**
  - Numérica con scipy y Nolan: r baja en la cola izquierda para todo β ∈ [0,02; 0,9].
  - Hay una heurística: corrección logarítmica en la cola, que daría β* = 0.
  - Certificados para β = 1/5 y 1/2 (`exp08`). V es creciente para todo β ∈ (0,1], por AM-GM.
  - La fórmula de Nolan con scipy falla para β chico en las colas (x ≈ 10): ahí se usa sólo scipy `levy_stable`.
- 2026-12-03: β* = 0 probado (`PRUEBA_3.md`). No hizo falta Zolotarev: X =d (1−β)C + βY + s, y la media truncada de Y ~ (2/π) log t da (1−β)/(πy) − T(y) ≳ log y/y². Eso hace D(−y) = K(−y) + y/(1−β) → −∞, cosa que la concavidad prohíbe (D no creciente). Controles: exp09 (segundo orden, coeficiente 2β(1−β)/π² [C]) y exp10 (descomposición y Laplace) [N].
- 2026-12-03: hueco (0,4889; 1/2) cerrado (`PRUEBA_4.md`). El caso 4 sólo ocurre a la izquierda de la moda. Ahí S̃ ≥ S̃(y_m) ≥ 1/(π√2), porque sup f̃ ≥ 1/(√12σ) (cualquier densidad acotada) y sup f̃ = h S̃ ≤ αS̃. Con S̃ ≥ 0,2251 > 0,2184 vale ψ ≤ 2. No hizo falta la perturbación desde Lévy ni mejorar k/e.
- 2026-12-03: antecedente de Paiva (zenodo.24467497 v2, Prop. 3.6), leído en el PDF. (a) Lévy es super Cauchy. (b) S(α,β₁,0) ≰_skew S(α,β₂,0) con el mismo α, usando la cola derecha, así que ninguna S(1,β), β ∈ (0,1], es super Cauchy. No compara la Cauchy con Z_α, α < 1. Agregué notas de prioridad en PRUEBA, PRUEBA_2, PRUEBA_3, PRUEBA_4 y el README. Lección: antes de probar, buscar en Zenodo el título y los autores de la fuente y su término clave ("super-Cauchy").
