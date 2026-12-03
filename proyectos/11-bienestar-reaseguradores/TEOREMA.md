# Proyecto 11 — El bienestar de los reaseguradores decrece con la competencia (Liang–Xia–Zou)

Autor: Amadeo Rodríguez Ribas (FCE-UBA, ORCID 0009-0006-9363-9605). La IA se usó para explorar y probar ideas, buscar literatura y llevar la demostración a Lean.

Etiquetas: **[D]** demostrado en papel · **[L]** verificado en Lean · **[N]** numérico · **[C]** conjetura.

## 1. Marco exacto (arXiv:2405.06235, versión aceptada; IME 119 (2024), doi:10.1016/j.insmatheco.2024.09.002)

- **Agentes.** Una aseguradora y dos reaseguradores, todos con utilidad exponencial (aversiones δ₀, δ₁, δ₂). El riesgo es dL = μ dt + σ dW. El reaseguro es proporcional (p₁, p₂), con prima de varianza de recargo θ_i.
- **Aseguradora (Teo. 3.1).** p_i = δ₀θ_j / D, con D = δ₀θ₁ + δ₀θ₂ + 2θ₁θ₂.
- **Reasegurador i (Teo. 3.2).** Maximiza E U_i(Y_i(T)), con dY_i = σ²(θ_i p_i² − λ_j θ_j p_j²)dt − σ(p_i − λ_j p_j)dW.
  - El paper define Y_i = X_i − λ_i X_j, pero en (3.4)–(3.8) aparece λ_j. Como la afirmación es simétrica en λ₁ y λ₂, eso no cambia nada.
  - Valor: V_i = −(1/δ_i) e^{−δ_i y + f_i(t)}, con f_i(t) = ∫_t^T [−δ_i·(deriva) + ½δ_i²·(volatilidad)²] ds.
  - Mejor respuesta φ_i(x): ec. (3.5).
- **Equilibrio (Teo. 3.3).** Si 0 < λ₁λ₂ < 1, hay un único punto fijo constante θ* = (φ₁(θ₂*), φ₂(θ₁*)).
- **Afirmación (Sec. 3, después del Cor. 3.5):** "the reinsurers' welfare decreases when competition intensifies". Sólo está "numerically confirm[ed]" (Sec. 4, ec. (4.1)–(4.3), Figs. 12–13). En fórmulas: f_i* es creciente en λ₁ y en λ₂, para i = 1, 2.

## 2. La fórmula (4.1) del paper tiene un error [D]

De (3.7) sale, con x = θ_j*, t = θ_i* y k = λ_j:

  f_i* = σ² δ_i δ₀² (x − k t)/D² · [ −t x + ½ δ_i (x − k t) ] · (T − t).

El paper escribe σ²δ₀δ_i (x − kt)/D² · [−δ₀ t x + ½δ_i(x − kt)]. La diferencia es σ²δ₀δ_i²(δ₀ − 1)(x − kt)²/(2D²). Sólo coinciden si δ₀ = 1, y los valores por defecto del paper usan δ₀ = 5. Verificado con sympy en `exp01`.

Con la fórmula tal como está impresa, la monotonía falla en ≈ 30 % de 20.000 casos al azar, con δ₀, δ₁, δ₂ log-uniformes en [0,05; 50] y λ₁λ₂ < 0,99; con otros muestreos la proporción es muy distinta (≈ 2 % según la revisión) (`exp02`) [N]. Con la fórmula correcta no falla en ninguno [N]. Esto se prueba abajo.

## 3. Forma cerrada [D] [L]

Sea tasa(t; x, k) el integrando de f_i/σ² cuando i cobra t y el competidor cobra x. Entonces

  tasa(t; x, k) − m(x, k) = δ₀² δ_i (t·De(x) − Nu(x))² / (2 B D² C) ≥ 0,

con φ = Nu/De de (3.5), B = δ₀(1+k) + 2x, C = δ₀δ_i(1+k) + 2(δ₀+δ_i)x y

  **m(x, k) = −δ₀² δ_i x² / (2 B C).**

De esto salen dos cosas:
- φ(x) es el **único minimizador global** en t > 0, lo que verifica de forma independiente la mejor respuesta del paper;
- **f_i* = σ²(T − t) · m(θ_j*, λ_j) = −σ² δ₀² δ_i (θ_j*)² (T−t) / (2 B C).**

Lean: `tasa_sub_m`, `tasa_ge_m`, `tasa_phi`, `minimizador_unico`.

## 4. Teorema (la conjetura es verdadera) [D] [L]

Para δ₀, δ₁, δ₂ > 0 y λ₁, λ₂ > 0, en cualquier par de equilibrios con λ₁ < λ₁' (y λ₂ fijo):
- θ₁* y θ₂* bajan estrictamente;
- f₁* y f₂* suben estrictamente, o sea V₁* y V₂* bajan estrictamente para todo (t, y) con t < T.

Lo mismo vale para λ₂, por la simetría 1 ↔ 2.

*Prueba.*
1. **Monotonías de φ y de m.** Cada una se reduce a un polinomio con todos los coeficientes positivos (`gen_polinomios.py`):
   - φ crece en x y decrece en k;
   - φ(x)/x decrece en x;
   - m crece en k y decrece en x.
2. **Las primas bajan.** θ₁* es punto fijo de ψ(t) = φ₁(φ₂(t; λ₁); λ₂). Al subir λ₁, φ₂ baja punto a punto y φ₁ es creciente, así que ψ' < ψ. Además ψ(t)/t = [φ₁(u)/u]·[φ₂(t)/t] con u = φ₂(t) creciente, de modo que ψ(t)/t decrece.
   - Si θ₁*' ≥ θ₁*, entonces 1 = ψ'(θ₁*')/θ₁*' < ψ(θ₁*')/θ₁*' ≤ ψ(θ₁*)/θ₁* = 1, absurdo. Por lo tanto θ₁*' < θ₁*.
   - Luego θ₂*' = φ₂(θ₁*'; λ₁') < φ₂(θ₁*; λ₁) = θ₂*.
   - Esto re-demuestra el Cor. 3.4 del paper en su parte de λ.
3. **Los dos empeoran.**
   - f₁* = σ²(T−t)·m(θ₂*; λ₂): con λ₂ fijo y θ₂* que baja, m sube.
   - f₂* = σ²(T−t)·m(θ₁*; λ₁): θ₁* baja y λ₁ sube, y las dos cosas suben m. ∎

Lean: `equilibrio_decrece` y `bienestar_decrece` en `lean/Bienestar.lean`, sin `sorry` y con axiomas estándar. El enunciado no necesita λ₁λ₂ < 1: compara cualquier par de equilibrios. La existencia y la unicidad son el Teo. 3.3 del paper.

Además, el argumento de ψ(t)/t decreciente, con ψ(t)/t → 1/(λ₁λ₂) cuando t → 0 y ψ acotada, re-demuestra la existencia y unicidad del Teo. 3.3 [D]. No está en Lean.

Fuera de Lean quedan el modelo y las HJB/verificación del paper (Teos. 3.1–3.2), que dan la tasa.

## 4 bis. Observaciones de la revisión (02/12/2026, `revision.md`)

- **Figuras 12–13 del paper.** Se calcularon con la (4.1) impresa: tres de las cuatro curvas coinciden con la fórmula impresa hasta ~3·10⁻⁹, con la normalización (4.1)/(σ²δ₀(T−t)). La conclusión cualitativa sobrevive, porque con la fórmula correcta la monotonía vale (§4).
- **Erratas menores del paper:**
  - falta σ en el término dW;
  - en el exponente de V₀* aparece δᵢ donde va δ₀;
  - Y_i se define con λᵢ, pero las fórmulas usan λⱼ.
- **Convención de bienestar.** y = X_i − λ_i X_j cambia de significado cuando cambia λ: "el bienestar decrece" compara funciones de valor en el mismo argumento y, no la misma riqueza propia.

## 5. Novedad

- OpenAlex (02/12/2026): 8 trabajos citan el paper. Por título, ninguno trata esta monotonía; no se leyeron en detalle.
- Es una afirmación del paper que sólo tenía respaldo numérico, y ese respaldo descansaba sobre una fórmula con error. El resultado nuevo combina la forma cerrada de f_i*, la prueba y la corrección de (4.1).
