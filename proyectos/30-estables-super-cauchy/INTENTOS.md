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
