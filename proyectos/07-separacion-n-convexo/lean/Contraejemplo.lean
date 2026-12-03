/-
Proyecto 07 — Contraejemplo a la Conjetura 5.1 de Su–Guan–Zou–Hu (arXiv:2610.37025) con n = 4.

X y Y viven en {0,…,5}:
  X = (3/50, 0, 11/20, 1/100, 19/50, 0),   Y = (0, 111/400, 0, 119/200, 1/20, 31/400).
Se certifica:
 * `momentos`: E X = E Y, E X² = E Y², E X³ < E Y³.
 * `orden_4wcx`: E(X − t)₊³ ≤ E(Y − t)₊³ para todo t real (o sea, X ≤_{4-wcx} Y).
 * `psi_nopos`: la función de Farkas Ψ es ≤ 0 en todo ℝ.
 * `no_existe_Z`: no hay ninguna medida de probabilidad μ en ℝ (con momento absoluto de orden 3)
   con momentos 1–3 iguales a los de Y, E_μ(z − t)₊² ≥ E(X − t)₊² en t = 5/2, 3, y
   E_μ(z − t)₊³ ≤ E(Y − t)₊³ en t = 51/50, 5. Toda Z con X ≤_{3-cx} Z ≤_{4-cx} Y cumple eso.
Archivo generado por `experimentos/gen_lean.py` a partir de `experimentos/exp07_certificado.json`.
-/
import Mathlib

open MeasureTheory

namespace SepNConvexo

/-- parte positiva -/
noncomputable def pp (x : ℝ) : ℝ := max x 0

lemma pp_nonneg (x : ℝ) : 0 ≤ pp x := le_max_right _ _
lemma pp_of_le {x : ℝ} (h : x ≤ 0) : pp x = 0 := max_eq_right h
lemma pp_of_ge {x : ℝ} (h : 0 ≤ x) : pp x = x := max_eq_left h

theorem momentos :
    ((3/50:ℝ) * 0^0 + (0:ℝ) * 1^0 + (11/20:ℝ) * 2^0 + (1/100:ℝ) * 3^0 + (19/50:ℝ) * 4^0 + (0:ℝ) * 5^0) = ((0:ℝ) * 0^0 + (111/400:ℝ) * 1^0 + (0:ℝ) * 2^0 + (119/200:ℝ) * 3^0 + (1/20:ℝ) * 4^0 + (31/400:ℝ) * 5^0) ∧
    ((3/50:ℝ) * 0^1 + (0:ℝ) * 1^1 + (11/20:ℝ) * 2^1 + (1/100:ℝ) * 3^1 + (19/50:ℝ) * 4^1 + (0:ℝ) * 5^1) = ((0:ℝ) * 0^1 + (111/400:ℝ) * 1^1 + (0:ℝ) * 2^1 + (119/200:ℝ) * 3^1 + (1/20:ℝ) * 4^1 + (31/400:ℝ) * 5^1) ∧
    ((3/50:ℝ) * 0^2 + (0:ℝ) * 1^2 + (11/20:ℝ) * 2^2 + (1/100:ℝ) * 3^2 + (19/50:ℝ) * 4^2 + (0:ℝ) * 5^2) = ((0:ℝ) * 0^2 + (111/400:ℝ) * 1^2 + (0:ℝ) * 2^2 + (119/200:ℝ) * 3^2 + (1/20:ℝ) * 4^2 + (31/400:ℝ) * 5^2) ∧
    ((3/50:ℝ) * 0^3 + (0:ℝ) * 1^3 + (11/20:ℝ) * 2^3 + (1/100:ℝ) * 3^3 + (19/50:ℝ) * 4^3 + (0:ℝ) * 5^3) < ((0:ℝ) * 0^3 + (111/400:ℝ) * 1^3 + (0:ℝ) * 2^3 + (119/200:ℝ) * 3^3 + (1/20:ℝ) * 4^3 + (31/400:ℝ) * 5^3) := by
  norm_num

/-- E(X − t)₊³ -/
noncomputable def SX (t : ℝ) : ℝ := (3/50:ℝ) * pp (0 - t)^3 + (11/20:ℝ) * pp (2 - t)^3 + (1/100:ℝ) * pp (3 - t)^3 + (19/50:ℝ) * pp (4 - t)^3
/-- E(Y − t)₊³ -/
noncomputable def SY (t : ℝ) : ℝ := (111/400:ℝ) * pp (1 - t)^3 + (119/200:ℝ) * pp (3 - t)^3 + (1/20:ℝ) * pp (4 - t)^3 + (31/400:ℝ) * pp (5 - t)^3

theorem orden_4wcx (t : ℝ) : SX t ≤ SY t := by
  unfold SX SY
  rcases le_or_gt t 0 with h0 | h0
  · -- t ≤ 0: queda E Y³ − E X³ − (polinomio nulo) > 0
    rw [pp_of_ge (show (0:ℝ) ≤ 0 - t by linarith)]
    rw [pp_of_ge (show (0:ℝ) ≤ 1 - t by linarith)]
    rw [pp_of_ge (show (0:ℝ) ≤ 2 - t by linarith)]
    rw [pp_of_ge (show (0:ℝ) ≤ 3 - t by linarith)]
    rw [pp_of_ge (show (0:ℝ) ≤ 4 - t by linarith)]
    rw [pp_of_ge (show (0:ℝ) ≤ 5 - t by linarith)]
    nlinarith [sq_nonneg t]
  rcases le_or_gt t 1 with h1 | h1
  · have ha : (0:ℝ) ≤ t := by linarith
    have hb : t ≤ (1:ℝ) := h1
    rw [pp_of_le (show (0:ℝ) - t ≤ 0 by linarith)]
    rw [pp_of_ge (show (0:ℝ) ≤ 1 - t by linarith)]
    rw [pp_of_ge (show (0:ℝ) ≤ 2 - t by linarith)]
    rw [pp_of_ge (show (0:ℝ) ≤ 3 - t by linarith)]
    rw [pp_of_ge (show (0:ℝ) ≤ 4 - t by linarith)]
    rw [pp_of_ge (show (0:ℝ) ≤ 5 - t by linarith)]
    nlinarith [mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 ha), mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 hb), mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 hb)) (sub_nonneg.2 hb), mul_nonneg (mul_nonneg (sub_nonneg.2 hb) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)]
  rcases le_or_gt t 2 with h2 | h2
  · have ha : (1:ℝ) ≤ t := by linarith
    have hb : t ≤ (2:ℝ) := h2
    rw [pp_of_le (show (0:ℝ) - t ≤ 0 by linarith)]
    rw [pp_of_le (show (1:ℝ) - t ≤ 0 by linarith)]
    rw [pp_of_ge (show (0:ℝ) ≤ 2 - t by linarith)]
    rw [pp_of_ge (show (0:ℝ) ≤ 3 - t by linarith)]
    rw [pp_of_ge (show (0:ℝ) ≤ 4 - t by linarith)]
    rw [pp_of_ge (show (0:ℝ) ≤ 5 - t by linarith)]
    nlinarith [mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 ha), mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 hb), mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 hb)) (sub_nonneg.2 hb), mul_nonneg (mul_nonneg (sub_nonneg.2 hb) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)]
  rcases le_or_gt t 3 with h3 | h3
  · have ha : (2:ℝ) ≤ t := by linarith
    have hb : t ≤ (3:ℝ) := h3
    rw [pp_of_le (show (0:ℝ) - t ≤ 0 by linarith)]
    rw [pp_of_le (show (1:ℝ) - t ≤ 0 by linarith)]
    rw [pp_of_le (show (2:ℝ) - t ≤ 0 by linarith)]
    rw [pp_of_ge (show (0:ℝ) ≤ 3 - t by linarith)]
    rw [pp_of_ge (show (0:ℝ) ≤ 4 - t by linarith)]
    rw [pp_of_ge (show (0:ℝ) ≤ 5 - t by linarith)]
    nlinarith [mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 ha), mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 hb), mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 hb)) (sub_nonneg.2 hb), mul_nonneg (mul_nonneg (sub_nonneg.2 hb) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)]
  rcases le_or_gt t 4 with h4 | h4
  · have ha : (3:ℝ) ≤ t := by linarith
    have hb : t ≤ (4:ℝ) := h4
    rw [pp_of_le (show (0:ℝ) - t ≤ 0 by linarith)]
    rw [pp_of_le (show (1:ℝ) - t ≤ 0 by linarith)]
    rw [pp_of_le (show (2:ℝ) - t ≤ 0 by linarith)]
    rw [pp_of_le (show (3:ℝ) - t ≤ 0 by linarith)]
    rw [pp_of_ge (show (0:ℝ) ≤ 4 - t by linarith)]
    rw [pp_of_ge (show (0:ℝ) ≤ 5 - t by linarith)]
    nlinarith [mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 ha), mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 hb), mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 hb)) (sub_nonneg.2 hb), mul_nonneg (mul_nonneg (sub_nonneg.2 hb) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)]
  rcases le_or_gt t 5 with h5 | h5
  · have ha : (4:ℝ) ≤ t := by linarith
    have hb : t ≤ (5:ℝ) := h5
    rw [pp_of_le (show (0:ℝ) - t ≤ 0 by linarith)]
    rw [pp_of_le (show (1:ℝ) - t ≤ 0 by linarith)]
    rw [pp_of_le (show (2:ℝ) - t ≤ 0 by linarith)]
    rw [pp_of_le (show (3:ℝ) - t ≤ 0 by linarith)]
    rw [pp_of_le (show (4:ℝ) - t ≤ 0 by linarith)]
    rw [pp_of_ge (show (0:ℝ) ≤ 5 - t by linarith)]
    nlinarith [mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 ha), mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 hb), mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 hb)) (sub_nonneg.2 hb), mul_nonneg (mul_nonneg (sub_nonneg.2 hb) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)]
  · -- t > 5: todo se anula
    rw [pp_of_le (show (0:ℝ) - t ≤ 0 by linarith)]
    rw [pp_of_le (show (1:ℝ) - t ≤ 0 by linarith)]
    rw [pp_of_le (show (2:ℝ) - t ≤ 0 by linarith)]
    rw [pp_of_le (show (3:ℝ) - t ≤ 0 by linarith)]
    rw [pp_of_le (show (4:ℝ) - t ≤ 0 by linarith)]
    rw [pp_of_le (show (5:ℝ) - t ≤ 0 by linarith)]
    simp

/-- función de Farkas -/
noncomputable def Psi (z : ℝ) : ℝ :=
  (99/100:ℝ) + (-9379/5000:ℝ) * z + (10753/10000:ℝ) * z^2 + (-1947/10000:ℝ) * z^3 + (3069/5000:ℝ) * pp (z - 5/2)^2 + (1931/5000:ℝ) * pp (z - 3)^2 - (300:ℝ) * pp ((51/50:ℝ) - z)^3 - (1:ℝ) * pp (z - 5)^3

theorem psi_nopos (z : ℝ) : Psi z ≤ 0 := by
  unfold Psi
  rcases le_or_gt z 0 with h0 | h0
  · have hs : (0:ℝ) ≤ -z := by linarith
    rw [pp_of_le (show z - 5/2 ≤ 0 by linarith)]
    rw [pp_of_le (show z - 3 ≤ 0 by linarith)]
    rw [pp_of_ge (show (0:ℝ) ≤ (51/50:ℝ) - z by linarith)]
    rw [pp_of_le (show z - 5 ≤ 0 by linarith)]
    nlinarith [mul_nonneg hs hs, mul_nonneg (mul_nonneg hs hs) hs]
  rcases le_or_gt z (51/100:ℝ) with g0 | g0
  · have ha : (0:ℝ) ≤ z := by linarith
    have hb : z ≤ (51/100:ℝ) := g0
    rw [pp_of_le (show z - 5/2 ≤ 0 by linarith)]
    rw [pp_of_le (show z - 3 ≤ 0 by linarith)]
    rw [pp_of_ge (show (0:ℝ) ≤ (51/50:ℝ) - z by linarith)]
    rw [pp_of_le (show z - 5 ≤ 0 by linarith)]
    nlinarith [mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 ha), mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 hb), mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 hb)) (sub_nonneg.2 hb), mul_nonneg (mul_nonneg (sub_nonneg.2 hb) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)]
  rcases le_or_gt z (153/200:ℝ) with g1 | g1
  · have ha : (51/100:ℝ) ≤ z := by linarith
    have hb : z ≤ (153/200:ℝ) := g1
    rw [pp_of_le (show z - 5/2 ≤ 0 by linarith)]
    rw [pp_of_le (show z - 3 ≤ 0 by linarith)]
    rw [pp_of_ge (show (0:ℝ) ≤ (51/50:ℝ) - z by linarith)]
    rw [pp_of_le (show z - 5 ≤ 0 by linarith)]
    nlinarith [mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 ha), mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 hb), mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 hb)) (sub_nonneg.2 hb), mul_nonneg (mul_nonneg (sub_nonneg.2 hb) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)]
  rcases le_or_gt z (357/400:ℝ) with g2 | g2
  · have ha : (153/200:ℝ) ≤ z := by linarith
    have hb : z ≤ (357/400:ℝ) := g2
    rw [pp_of_le (show z - 5/2 ≤ 0 by linarith)]
    rw [pp_of_le (show z - 3 ≤ 0 by linarith)]
    rw [pp_of_ge (show (0:ℝ) ≤ (51/50:ℝ) - z by linarith)]
    rw [pp_of_le (show z - 5 ≤ 0 by linarith)]
    nlinarith [mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 ha), mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 hb), mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 hb)) (sub_nonneg.2 hb), mul_nonneg (mul_nonneg (sub_nonneg.2 hb) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)]
  rcases le_or_gt z (153/160:ℝ) with g3 | g3
  · have ha : (357/400:ℝ) ≤ z := by linarith
    have hb : z ≤ (153/160:ℝ) := g3
    rw [pp_of_le (show z - 5/2 ≤ 0 by linarith)]
    rw [pp_of_le (show z - 3 ≤ 0 by linarith)]
    rw [pp_of_ge (show (0:ℝ) ≤ (51/50:ℝ) - z by linarith)]
    rw [pp_of_le (show z - 5 ≤ 0 by linarith)]
    nlinarith [mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 ha), mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 hb), mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 hb)) (sub_nonneg.2 hb), mul_nonneg (mul_nonneg (sub_nonneg.2 hb) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)]
  rcases le_or_gt z (1581/1600:ℝ) with g4 | g4
  · have ha : (153/160:ℝ) ≤ z := by linarith
    have hb : z ≤ (1581/1600:ℝ) := g4
    rw [pp_of_le (show z - 5/2 ≤ 0 by linarith)]
    rw [pp_of_le (show z - 3 ≤ 0 by linarith)]
    rw [pp_of_ge (show (0:ℝ) ≤ (51/50:ℝ) - z by linarith)]
    rw [pp_of_le (show z - 5 ≤ 0 by linarith)]
    nlinarith [mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 ha), mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 hb), mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 hb)) (sub_nonneg.2 hb), mul_nonneg (mul_nonneg (sub_nonneg.2 hb) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)]
  rcases le_or_gt z (51/50:ℝ) with g5 | g5
  · have ha : (1581/1600:ℝ) ≤ z := by linarith
    have hb : z ≤ (51/50:ℝ) := g5
    rw [pp_of_le (show z - 5/2 ≤ 0 by linarith)]
    rw [pp_of_le (show z - 3 ≤ 0 by linarith)]
    rw [pp_of_ge (show (0:ℝ) ≤ (51/50:ℝ) - z by linarith)]
    rw [pp_of_le (show z - 5 ≤ 0 by linarith)]
    nlinarith [mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 ha), mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 hb), mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 hb)) (sub_nonneg.2 hb), mul_nonneg (mul_nonneg (sub_nonneg.2 hb) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)]
  rcases le_or_gt z (44/25:ℝ) with g6 | g6
  · have ha : (51/50:ℝ) ≤ z := by linarith
    have hb : z ≤ (44/25:ℝ) := g6
    rw [pp_of_le (show z - 5/2 ≤ 0 by linarith)]
    rw [pp_of_le (show z - 3 ≤ 0 by linarith)]
    rw [pp_of_le (show (51/50:ℝ) - z ≤ 0 by linarith)]
    rw [pp_of_le (show z - 5 ≤ 0 by linarith)]
    nlinarith [mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 ha), mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 hb), mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 hb)) (sub_nonneg.2 hb), mul_nonneg (mul_nonneg (sub_nonneg.2 hb) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)]
  rcases le_or_gt z (213/100:ℝ) with g7 | g7
  · have ha : (44/25:ℝ) ≤ z := by linarith
    have hb : z ≤ (213/100:ℝ) := g7
    rw [pp_of_le (show z - 5/2 ≤ 0 by linarith)]
    rw [pp_of_le (show z - 3 ≤ 0 by linarith)]
    rw [pp_of_le (show (51/50:ℝ) - z ≤ 0 by linarith)]
    rw [pp_of_le (show z - 5 ≤ 0 by linarith)]
    nlinarith [mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 ha), mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 hb), mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 hb)) (sub_nonneg.2 hb), mul_nonneg (mul_nonneg (sub_nonneg.2 hb) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)]
  rcases le_or_gt z (5/2:ℝ) with g8 | g8
  · have ha : (213/100:ℝ) ≤ z := by linarith
    have hb : z ≤ (5/2:ℝ) := g8
    rw [pp_of_le (show z - 5/2 ≤ 0 by linarith)]
    rw [pp_of_le (show z - 3 ≤ 0 by linarith)]
    rw [pp_of_le (show (51/50:ℝ) - z ≤ 0 by linarith)]
    rw [pp_of_le (show z - 5 ≤ 0 by linarith)]
    nlinarith [mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 ha), mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 hb), mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 hb)) (sub_nonneg.2 hb), mul_nonneg (mul_nonneg (sub_nonneg.2 hb) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)]
  rcases le_or_gt z (3:ℝ) with g9 | g9
  · have ha : (5/2:ℝ) ≤ z := by linarith
    have hb : z ≤ (3:ℝ) := g9
    rw [pp_of_ge (show (0:ℝ) ≤ z - 5/2 by linarith)]
    rw [pp_of_le (show z - 3 ≤ 0 by linarith)]
    rw [pp_of_le (show (51/50:ℝ) - z ≤ 0 by linarith)]
    rw [pp_of_le (show z - 5 ≤ 0 by linarith)]
    nlinarith [mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 ha), mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 hb), mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 hb)) (sub_nonneg.2 hb), mul_nonneg (mul_nonneg (sub_nonneg.2 hb) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)]
  rcases le_or_gt z (4:ℝ) with g10 | g10
  · have ha : (3:ℝ) ≤ z := by linarith
    have hb : z ≤ (4:ℝ) := g10
    rw [pp_of_ge (show (0:ℝ) ≤ z - 5/2 by linarith)]
    rw [pp_of_ge (show (0:ℝ) ≤ z - 3 by linarith)]
    rw [pp_of_le (show (51/50:ℝ) - z ≤ 0 by linarith)]
    rw [pp_of_le (show z - 5 ≤ 0 by linarith)]
    nlinarith [mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 ha), mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 hb), mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 hb)) (sub_nonneg.2 hb), mul_nonneg (mul_nonneg (sub_nonneg.2 hb) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)]
  rcases le_or_gt z (5:ℝ) with g11 | g11
  · have ha : (4:ℝ) ≤ z := by linarith
    have hb : z ≤ (5:ℝ) := g11
    rw [pp_of_ge (show (0:ℝ) ≤ z - 5/2 by linarith)]
    rw [pp_of_ge (show (0:ℝ) ≤ z - 3 by linarith)]
    rw [pp_of_le (show (51/50:ℝ) - z ≤ 0 by linarith)]
    rw [pp_of_le (show z - 5 ≤ 0 by linarith)]
    nlinarith [mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 ha), mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 hb), mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 hb)) (sub_nonneg.2 hb), mul_nonneg (mul_nonneg (sub_nonneg.2 hb) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)]
  · have hs : (0:ℝ) ≤ z - 5 := by linarith
    rw [pp_of_ge (show (0:ℝ) ≤ z - 5/2 by linarith)]
    rw [pp_of_ge (show (0:ℝ) ≤ z - 3 by linarith)]
    rw [pp_of_le (show (51/50:ℝ) - z ≤ 0 by linarith)]
    rw [pp_of_ge (show (0:ℝ) ≤ z - 5 by linarith)]
    nlinarith [mul_nonneg hs hs, mul_nonneg (mul_nonneg hs hs) hs]

lemma pp_refl3 (z t : ℝ) : pp (t - z)^3 = pp (z - t)^3 - (z - t)^3 := by
  rcases le_total z t with h | h
  · rw [pp_of_ge (by linarith), pp_of_le (by linarith)]; ring
  · rw [pp_of_le (by linarith), pp_of_ge (by linarith)]; ring

lemma cont_pp : Continuous pp := continuous_id.max continuous_const

lemma int_pp2 (μ : Measure ℝ) [IsProbabilityMeasure μ] (t : ℝ)
    (i1 : Integrable (fun z : ℝ => z) μ) (i2 : Integrable (fun z : ℝ => z^2) μ) :
    Integrable (fun z => pp (z - t)^2) μ := by
  have hg : Integrable (fun z : ℝ => z^2 - 2*t*z + t^2) μ :=
    ((i2.sub (i1.const_mul (2*t))).add (integrable_const _))
  refine hg.mono' ((cont_pp.comp (continuous_id.sub continuous_const)).pow 2).aestronglyMeasurable ?_
  refine Filter.Eventually.of_forall (fun z => ?_)
  rw [Real.norm_eq_abs, abs_of_nonneg (pow_nonneg (pp_nonneg _) 2)]
  rcases le_total z t with h | h
  · rw [pp_of_le (by linarith)]; nlinarith [sq_nonneg (z - t)]
  · rw [pp_of_ge (by linarith)]; nlinarith [sq_nonneg (z - t)]

lemma int_pp3 (μ : Measure ℝ) [IsProbabilityMeasure μ] (t : ℝ)
    (i1 : Integrable (fun z : ℝ => z) μ) (i2 : Integrable (fun z : ℝ => z^2) μ)
    (i3a : Integrable (fun z : ℝ => |z|^3) μ) :
    Integrable (fun z => pp (z - t)^3) μ := by
  set c := |t|
  have hg : Integrable (fun z : ℝ => |z|^3 + 3*c*z^2 + 3*c^2*|z| + c^3) μ :=
    ((i3a.add (i2.const_mul (3*c))).add (i1.abs.const_mul (3*c^2))).add (integrable_const _)
  refine hg.mono' ((cont_pp.comp (continuous_id.sub continuous_const)).pow 3).aestronglyMeasurable ?_
  refine Filter.Eventually.of_forall (fun z => ?_)
  rw [Real.norm_eq_abs, abs_of_nonneg (pow_nonneg (pp_nonneg _) 3)]
  have hz : 0 ≤ |z| := abs_nonneg z
  have hc : 0 ≤ c := abs_nonneg t
  have hle : pp (z - t) ≤ |z| + c := by
    unfold pp; apply max_le
    · have := le_abs_self z; have := neg_abs_le t; linarith
    · linarith
  have h3 : pp (z - t)^3 ≤ (|z| + c)^3 := pow_le_pow_left₀ (pp_nonneg _) hle 3
  have hsq : |z|^2 = z^2 := sq_abs z
  nlinarith [h3, hsq]

/-- E(X − t)₊² -/
noncomputable def AX (t : ℝ) : ℝ :=
  (3/50:ℝ) * pp (0 - t)^2 + (11/20:ℝ) * pp (2 - t)^2 + (1/100:ℝ) * pp (3 - t)^2 + (19/50:ℝ) * pp (4 - t)^2
-- `SY` (E(Y − t)₊³) es la misma definición de arriba.

/-- Ψ escrito con un polinomio y partes positivas hacia la derecha -/
lemma psi_eq (z : ℝ) : Psi z =
    (((((((-793431/2500:ℝ) + (4672421/5000:ℝ) * z) + (-9169247/10000:ℝ) * z^2) + (2998053/10000:ℝ) * z^3)
      + (3069/5000:ℝ) * pp (z - 5/2)^2) + (1931/5000:ℝ) * pp (z - 3)^2)
      - (300:ℝ) * pp (z - 51/50)^3) - pp (z - 5)^3 := by
  unfold Psi; rw [pp_refl3 z (51/50)]; ring

/-- **No existe Z.** Si la ley μ de Z tiene los momentos 1–3 de Y, domina a X en el orden 3-cx
(colas integradas de orden 2) y queda debajo de Y en el orden 4-cx (colas de orden 3), hay contradicción. -/
theorem no_existe_Z (μ : Measure ℝ) [IsProbabilityMeasure μ]
    (i1 : Integrable (fun z : ℝ => z) μ) (i2 : Integrable (fun z : ℝ => z^2) μ)
    (i3a : Integrable (fun z : ℝ => |z|^3) μ)
    (hm1 : ∫ z, z ∂μ = 53/20) (hm2 : ∫ z, z^2 ∂μ = 837/100) (hm3 : ∫ z, z^3 ∂μ = 2923/100)
    (h3cx : ∀ t : ℝ, AX t ≤ ∫ z, pp (z - t)^2 ∂μ)
    (h4cx : ∀ t : ℝ, ∫ z, pp (z - t)^3 ∂μ ≤ SY t) : False := by
  have i3 : Integrable (fun z : ℝ => z^3) μ :=
    i3a.mono' (continuous_pow 3).aestronglyMeasurable
      (Filter.Eventually.of_forall (fun z => by rw [Real.norm_eq_abs, abs_pow]))
  have ha := h3cx (5/2)
  have hb := h3cx 3
  have hc := h4cx (51/50)
  have hd := h4cx 5
  have eA1 : AX (5/2) = 343/400 := by
    unfold AX pp; norm_num [max_def]
  have eA2 : AX 3 = 19/50 := by
    unfold AX pp; norm_num [max_def]
  have eS1 : SY (51/50) = 541388711/50000000 := by
    unfold SY pp; norm_num [max_def]
  have eS2 : SY 5 = 0 := by
    unfold SY pp; norm_num [max_def]
  have p2a := int_pp2 μ (5/2) i1 i2
  have p2b := int_pp2 μ 3 i1 i2
  have p3a := int_pp3 μ (51/50) i1 i2 i3a
  have p3b := int_pp3 μ 5 i1 i2 i3a
  have j1 : Integrable (fun z : ℝ => (-793431/2500:ℝ) + (4672421/5000:ℝ) * z) μ :=
    (integrable_const _).add (i1.const_mul _)
  have j2 : Integrable (fun z : ℝ => ((-793431/2500:ℝ) + (4672421/5000:ℝ) * z) + (-9169247/10000:ℝ) * z^2) μ :=
    j1.add (i2.const_mul _)
  have j3 : Integrable (fun z : ℝ => (((-793431/2500:ℝ) + (4672421/5000:ℝ) * z) + (-9169247/10000:ℝ) * z^2)
      + (2998053/10000:ℝ) * z^3) μ := j2.add (i3.const_mul _)
  have j4 : Integrable (fun z : ℝ => ((((-793431/2500:ℝ) + (4672421/5000:ℝ) * z) + (-9169247/10000:ℝ) * z^2)
      + (2998053/10000:ℝ) * z^3) + (3069/5000:ℝ) * pp (z - 5/2)^2) μ := j3.add (p2a.const_mul _)
  have j5 : Integrable (fun z : ℝ => (((((-793431/2500:ℝ) + (4672421/5000:ℝ) * z) + (-9169247/10000:ℝ) * z^2)
      + (2998053/10000:ℝ) * z^3) + (3069/5000:ℝ) * pp (z - 5/2)^2) + (1931/5000:ℝ) * pp (z - 3)^2) μ :=
    j4.add (p2b.const_mul _)
  have j6 : Integrable (fun z : ℝ => ((((((-793431/2500:ℝ) + (4672421/5000:ℝ) * z) + (-9169247/10000:ℝ) * z^2)
      + (2998053/10000:ℝ) * z^3) + (3069/5000:ℝ) * pp (z - 5/2)^2) + (1931/5000:ℝ) * pp (z - 3)^2)
      - (300:ℝ) * pp (z - 51/50)^3) μ := j5.sub (p3a.const_mul _)
  have key : ∫ z, Psi z ∂μ ≤ 0 := integral_nonpos psi_nopos
  have e : ∫ z, Psi z ∂μ = (-793431/2500:ℝ) + (4672421/5000:ℝ) * ∫ z, z ∂μ + (-9169247/10000:ℝ) * ∫ z, z^2 ∂μ
      + (2998053/10000:ℝ) * ∫ z, z^3 ∂μ + (3069/5000:ℝ) * ∫ z, pp (z - 5/2)^2 ∂μ
      + (1931/5000:ℝ) * ∫ z, pp (z - 3)^2 ∂μ - 300 * ∫ z, pp (z - 51/50)^3 ∂μ - ∫ z, pp (z - 5)^3 ∂μ := by
    simp_rw [psi_eq]
    rw [integral_sub j6 p3b, integral_sub j5 (p3a.const_mul _), integral_add j4 (p2b.const_mul _),
      integral_add j3 (p2a.const_mul _), integral_add j2 (i3.const_mul _), integral_add j1 (i2.const_mul _),
      integral_add (integrable_const _) (i1.const_mul _)]
    simp only [integral_const, integral_const_mul, smul_eq_mul, one_mul, probReal_univ]
    rw [integral_const_mul]
  rw [eA1] at ha; rw [eA2] at hb; rw [eS1] at hc; rw [eS2] at hd
  rw [e, hm1, hm2, hm3] at key
  nlinarith [ha, hb, hc, hd, key]


#print axioms no_existe_Z

end SepNConvexo
