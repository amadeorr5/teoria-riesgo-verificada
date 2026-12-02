/-
Proyecto 04 — Contraejemplo exacto al orden de credibilidad completo con frecuencia
binomial negativa (geométrica) de media R.

Modelo (ver `../experimentos/exp01_contraejemplo_exacto.py` y `../TEOREMA.md`, Ejemplo 1):
* previa de R en dos puntos {1, 2}, con peso 1/2 cada uno;
* N | R = r geométrica de media r: P(N = n | r) = (1/(1+r)) (r/(1+r))^n  (clase (a,b,0), a = r/(1+r), b = 0);
* Y | R = r exponencial de media r: densidad (1/r) e^{-y/r};
* h : un período sin siniestros;  h' : un período con un siniestro de monto y = 2 log(6/5).

Se certifica que P(S₂ > 0 | h') < P(S₂ > 0 | h) y que E[S₂ | h'] < E[S₂ | h],
lo que refuta [S₂ | h] ≤_st [S₂ | h'] aunque h ≤_H h'.
La traducción "probabilidad posterior = fórmula de abajo" es la regla de Bayes con dos átomos
(ver TEOREMA.md); acá se certifica la cuenta, no la teoría de la medida.
-/
import Mathlib

namespace Credibilidad

noncomputable section

/-- P(N = 0 | r) para la geométrica de media r. -/
def p0 (r : ℝ) : ℝ := 1 / (1 + r)

/-- P(N = 1 | r). -/
def p1 (r : ℝ) : ℝ := (1 / (1 + r)) * (r / (1 + r))

/-- Densidad exponencial de media r en y. -/
def dens (r y : ℝ) : ℝ := (1 / r) * Real.exp (-y / r)

/-- Peso posterior del átomo r = 2 con previa (1/2, 1/2) y verosimilitud `L`. -/
def w2 (L : ℝ → ℝ) : ℝ := (1 / 2 * L 2) / (1 / 2 * L 1 + 1 / 2 * L 2)

/-- P(S > 0) predictiva = P(N ≥ 1) predictiva, dado el peso posterior `w` de r = 2. -/
def probPos (w : ℝ) : ℝ := (1 - w) * (1 - p0 1) + w * (1 - p0 2)

/-- E[S | r] = E[N | r] E[Y | r] = r · r; media predictiva con peso `w` en r = 2. -/
def mediaS (w : ℝ) : ℝ := (1 - w) * (1 * 1) + w * (2 * 2)

/-- El monto del siniestro agregado. -/
def yy : ℝ := 2 * Real.log (6 / 5)

lemma exp_y_1 : Real.exp (-yy / 1) = 25 / 36 := by
  have h : -yy / 1 = Real.log ((5 / 6) ^ 2) := by
    rw [Real.log_pow, show (5 : ℝ) / 6 = (6 / 5)⁻¹ by norm_num, Real.log_inv, yy]
    push_cast; ring
  rw [h, Real.exp_log (by norm_num)]; norm_num

lemma exp_y_2 : Real.exp (-yy / 2) = 5 / 6 := by
  have h : -yy / 2 = Real.log (5 / 6) := by
    rw [show (5 : ℝ) / 6 = (6 / 5)⁻¹ by norm_num, Real.log_inv, yy]; ring
  rw [h, Real.exp_log (by norm_num)]

/-- Peso posterior de r = 2 sin siniestros: 2/5. -/
lemma w2_h : w2 p0 = 2 / 5 := by
  unfold w2 p0; norm_num

/-- Peso posterior de r = 2 tras un siniestro de monto yy: 8/23 (baja). -/
lemma w2_h' : w2 (fun r => p1 r * dens r yy) = 8 / 23 := by
  unfold w2 p1 dens
  simp only []
  rw [exp_y_1, exp_y_2]; norm_num

/-- **Contraejemplo.** Agregar un siniestro chico baja P(S₂ > 0): 77/138 < 17/30. -/
theorem viola_orden_estocastico :
    probPos (w2 (fun r => p1 r * dens r yy)) < probPos (w2 p0) := by
  rw [w2_h, w2_h']; unfold probPos p0; norm_num

/-- Y también baja la prima neta: 47/23 < 11/5. -/
theorem baja_la_prima :
    mediaS (w2 (fun r => p1 r * dens r yy)) < mediaS (w2 p0) := by
  rw [w2_h, w2_h']; unfold mediaS; norm_num

/-- El monto agregado es positivo (es un siniestro legítimo). -/
lemma yy_pos : 0 < yy := by
  unfold yy; have := Real.log_pos (show (1 : ℝ) < 6 / 5 by norm_num); linarith

end

end Credibilidad
