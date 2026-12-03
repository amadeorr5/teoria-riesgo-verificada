# Intentos — 11 bienestar de los reaseguradores

## Intento 1 (2026-12-02): lectura
- Fuente de arXiv (versión aceptada). La afirmación está en la Sec. 3 y su control numérico en la Sec. 4, ec. (4.1)–(4.3).
- Rareza de notación: Y_i = X_i − λ_i X_j, pero las fórmulas usan λ_j. Como la afirmación es simétrica, no importa.

## Intento 2 (2026-12-02): verificación simbólica
- (3.5) es el punto crítico correcto. **(4.1) está mal:** le falta un factor δ₀ en el segundo término del corchete (`exp01`).

## Intento 3 (2026-12-02): barrido numérico
- 20.000 casos al azar: con la fórmula correcta no hay ninguna violación; con la (4.1) impresa, ≈ 30 % (`exp02`).

## Intento 4 (2026-12-02): prueba
- Por envolvente, m(x, k) = mín_t tasa da una forma cerrada sorprendentemente simple (`exp03`), con m_x < 0 y m_k > 0.
- Prueba sin derivadas:
  - φ crece en x, decrece en k, y φ(x)/x decrece (`exp04`);
  - punto fijo comparado vía ψ(t)/t, así que las primas bajan;
  - m sube.
- tasa − m resultó ser un cuadrado (`exp05`), así que φ es el minimizador global.

## Intento 5 (2026-12-02): Lean
- `lean/Bienestar.lean`. Hubo dos arreglos: `field_simp` directo en `tasa_sub_m`, y explicitar las positividades en `mul_le_mul`. Compila sin `sorry`, con axiomas estándar.

## Intento 6 (2026-12-02): novedad
- 8 citas en OpenAlex; ninguna trata esta monotonía según el título.

## Intento 7 (2026-12-02): correcciones de la revisión (`revision.md`, c8b5d93)
- Figuras 12–13, muestreo detrás del ≈ 30 %, erratas menores (σ en dW, δᵢ por δ₀ en V₀*, λᵢ/λⱼ) y convención de bienestar.
