/-
Proyecto 07 — Contraejemplo a la Conjetura 5.1 de Su–Guan–Zou–Hu con n = 4 (generado por
`experimentos/gen_lean_general.py` desde `exp12_cert_familia_n4.json`, índice 0).
X = ['1/256', '0', '0', '0', '49/768', '0', '0', '0', '19/256', '0', '0', '0', '659/768']
Y = ['0', '1/64', '0', '0', '0', '0', '55/512', '0', '0', '0', '29/1536', '0', '659/768']   (sobre {0,…,12})
-/
import Mathlib
open MeasureTheory

namespace SepNConvexo.FamiliaN4
set_option maxHeartbeats 4000000

noncomputable def pp (x : ℝ) : ℝ := max x 0
lemma pp_nonneg (x : ℝ) : 0 ≤ pp x := le_max_right _ _
lemma pp_of_le {x : ℝ} (h : x ≤ 0) : pp x = 0 := max_eq_right h
lemma pp_of_ge {x : ℝ} (h : 0 ≤ x) : pp x = x := max_eq_left h
lemma cont_pp : Continuous pp := continuous_id.max continuous_const

theorem momentos :
    ((1/256:ℝ) * 0^1 + (49/768:ℝ) * 4^1 + (19/256:ℝ) * 8^1 + (659/768:ℝ) * 12^1) = ((1/64:ℝ) * 1^1 + (55/512:ℝ) * 6^1 + (29/1536:ℝ) * 10^1 + (659/768:ℝ) * 12^1) ∧
    ((1/256:ℝ) * 0^2 + (49/768:ℝ) * 4^2 + (19/256:ℝ) * 8^2 + (659/768:ℝ) * 12^2) = ((1/64:ℝ) * 1^2 + (55/512:ℝ) * 6^2 + (29/1536:ℝ) * 10^2 + (659/768:ℝ) * 12^2) ∧
    ((1/256:ℝ) * 0^3 + (49/768:ℝ) * 4^3 + (19/256:ℝ) * 8^3 + (659/768:ℝ) * 12^3) < ((1/64:ℝ) * 1^3 + (55/512:ℝ) * 6^3 + (29/1536:ℝ) * 10^3 + (659/768:ℝ) * 12^3) := by
  norm_num

noncomputable def SX (t : ℝ) : ℝ := (1/256:ℝ) * pp (0 - t)^3 + (49/768:ℝ) * pp (4 - t)^3 + (19/256:ℝ) * pp (8 - t)^3 + (659/768:ℝ) * pp (12 - t)^3
noncomputable def SY (t : ℝ) : ℝ := (1/64:ℝ) * pp (1 - t)^3 + (55/512:ℝ) * pp (6 - t)^3 + (29/1536:ℝ) * pp (10 - t)^3 + (659/768:ℝ) * pp (12 - t)^3
noncomputable def AX (t : ℝ) : ℝ := (1/256:ℝ) * pp (0 - t)^2 + (49/768:ℝ) * pp (4 - t)^2 + (19/256:ℝ) * pp (8 - t)^2 + (659/768:ℝ) * pp (12 - t)^2

theorem orden_wcx (t : ℝ) : SX t ≤ SY t := by
  unfold SX SY
  rcases le_or_gt t 0 with h0 | h0
  · have hs : (0:ℝ) ≤ -t := by linarith
    rw [pp_of_ge (show (0:ℝ) ≤ 0 - t by linarith)]
    rw [pp_of_ge (show (0:ℝ) ≤ 1 - t by linarith)]
    rw [pp_of_ge (show (0:ℝ) ≤ 4 - t by linarith)]
    rw [pp_of_ge (show (0:ℝ) ≤ 6 - t by linarith)]
    rw [pp_of_ge (show (0:ℝ) ≤ 8 - t by linarith)]
    rw [pp_of_ge (show (0:ℝ) ≤ 10 - t by linarith)]
    rw [pp_of_ge (show (0:ℝ) ≤ 12 - t by linarith)]
    linarith [pow_nonneg hs 1, pow_nonneg hs 2, pow_nonneg hs 3]
  rcases le_or_gt t 1 with h1 | h1
  · have ha : (0:ℝ) ≤ t := by linarith
    have hb : t ≤ (1:ℝ) := h1
    rw [pp_of_le (show (0:ℝ) - t ≤ 0 by linarith)]
    rw [pp_of_ge (show (0:ℝ) ≤ 1 - t by linarith)]
    rw [pp_of_ge (show (0:ℝ) ≤ 4 - t by linarith)]
    rw [pp_of_ge (show (0:ℝ) ≤ 6 - t by linarith)]
    rw [pp_of_ge (show (0:ℝ) ≤ 8 - t by linarith)]
    rw [pp_of_ge (show (0:ℝ) ≤ 10 - t by linarith)]
    rw [pp_of_ge (show (0:ℝ) ≤ 12 - t by linarith)]
    linarith [(mul_nonneg (mul_nonneg (sub_nonneg.2 hb) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 ha))]
  rcases le_or_gt t 2 with h2 | h2
  · have ha : (1:ℝ) ≤ t := by linarith
    have hb : t ≤ (2:ℝ) := h2
    rw [pp_of_le (show (0:ℝ) - t ≤ 0 by linarith)]
    rw [pp_of_le (show (1:ℝ) - t ≤ 0 by linarith)]
    rw [pp_of_ge (show (0:ℝ) ≤ 4 - t by linarith)]
    rw [pp_of_ge (show (0:ℝ) ≤ 6 - t by linarith)]
    rw [pp_of_ge (show (0:ℝ) ≤ 8 - t by linarith)]
    rw [pp_of_ge (show (0:ℝ) ≤ 10 - t by linarith)]
    rw [pp_of_ge (show (0:ℝ) ≤ 12 - t by linarith)]
    linarith [(mul_nonneg (mul_nonneg (sub_nonneg.2 hb) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 ha))]
  rcases le_or_gt t 3 with h3 | h3
  · have ha : (2:ℝ) ≤ t := by linarith
    have hb : t ≤ (3:ℝ) := h3
    rw [pp_of_le (show (0:ℝ) - t ≤ 0 by linarith)]
    rw [pp_of_le (show (1:ℝ) - t ≤ 0 by linarith)]
    rw [pp_of_ge (show (0:ℝ) ≤ 4 - t by linarith)]
    rw [pp_of_ge (show (0:ℝ) ≤ 6 - t by linarith)]
    rw [pp_of_ge (show (0:ℝ) ≤ 8 - t by linarith)]
    rw [pp_of_ge (show (0:ℝ) ≤ 10 - t by linarith)]
    rw [pp_of_ge (show (0:ℝ) ≤ 12 - t by linarith)]
    linarith [(mul_nonneg (mul_nonneg (sub_nonneg.2 hb) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 ha))]
  rcases le_or_gt t 4 with h4 | h4
  · have ha : (3:ℝ) ≤ t := by linarith
    have hb : t ≤ (4:ℝ) := h4
    rw [pp_of_le (show (0:ℝ) - t ≤ 0 by linarith)]
    rw [pp_of_le (show (1:ℝ) - t ≤ 0 by linarith)]
    rw [pp_of_ge (show (0:ℝ) ≤ 4 - t by linarith)]
    rw [pp_of_ge (show (0:ℝ) ≤ 6 - t by linarith)]
    rw [pp_of_ge (show (0:ℝ) ≤ 8 - t by linarith)]
    rw [pp_of_ge (show (0:ℝ) ≤ 10 - t by linarith)]
    rw [pp_of_ge (show (0:ℝ) ≤ 12 - t by linarith)]
    linarith [(mul_nonneg (mul_nonneg (sub_nonneg.2 hb) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 ha))]
  rcases le_or_gt t 5 with h5 | h5
  · have ha : (4:ℝ) ≤ t := by linarith
    have hb : t ≤ (5:ℝ) := h5
    rw [pp_of_le (show (0:ℝ) - t ≤ 0 by linarith)]
    rw [pp_of_le (show (1:ℝ) - t ≤ 0 by linarith)]
    rw [pp_of_le (show (4:ℝ) - t ≤ 0 by linarith)]
    rw [pp_of_ge (show (0:ℝ) ≤ 6 - t by linarith)]
    rw [pp_of_ge (show (0:ℝ) ≤ 8 - t by linarith)]
    rw [pp_of_ge (show (0:ℝ) ≤ 10 - t by linarith)]
    rw [pp_of_ge (show (0:ℝ) ≤ 12 - t by linarith)]
    linarith [(mul_nonneg (mul_nonneg (sub_nonneg.2 hb) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 ha))]
  rcases le_or_gt t 6 with h6 | h6
  · have ha : (5:ℝ) ≤ t := by linarith
    have hb : t ≤ (6:ℝ) := h6
    rw [pp_of_le (show (0:ℝ) - t ≤ 0 by linarith)]
    rw [pp_of_le (show (1:ℝ) - t ≤ 0 by linarith)]
    rw [pp_of_le (show (4:ℝ) - t ≤ 0 by linarith)]
    rw [pp_of_ge (show (0:ℝ) ≤ 6 - t by linarith)]
    rw [pp_of_ge (show (0:ℝ) ≤ 8 - t by linarith)]
    rw [pp_of_ge (show (0:ℝ) ≤ 10 - t by linarith)]
    rw [pp_of_ge (show (0:ℝ) ≤ 12 - t by linarith)]
    linarith [(mul_nonneg (mul_nonneg (sub_nonneg.2 hb) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 ha))]
  rcases le_or_gt t 7 with h7 | h7
  · have ha : (6:ℝ) ≤ t := by linarith
    have hb : t ≤ (7:ℝ) := h7
    rw [pp_of_le (show (0:ℝ) - t ≤ 0 by linarith)]
    rw [pp_of_le (show (1:ℝ) - t ≤ 0 by linarith)]
    rw [pp_of_le (show (4:ℝ) - t ≤ 0 by linarith)]
    rw [pp_of_le (show (6:ℝ) - t ≤ 0 by linarith)]
    rw [pp_of_ge (show (0:ℝ) ≤ 8 - t by linarith)]
    rw [pp_of_ge (show (0:ℝ) ≤ 10 - t by linarith)]
    rw [pp_of_ge (show (0:ℝ) ≤ 12 - t by linarith)]
    linarith [(mul_nonneg (mul_nonneg (sub_nonneg.2 hb) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 ha))]
  rcases le_or_gt t 8 with h8 | h8
  · have ha : (7:ℝ) ≤ t := by linarith
    have hb : t ≤ (8:ℝ) := h8
    rw [pp_of_le (show (0:ℝ) - t ≤ 0 by linarith)]
    rw [pp_of_le (show (1:ℝ) - t ≤ 0 by linarith)]
    rw [pp_of_le (show (4:ℝ) - t ≤ 0 by linarith)]
    rw [pp_of_le (show (6:ℝ) - t ≤ 0 by linarith)]
    rw [pp_of_ge (show (0:ℝ) ≤ 8 - t by linarith)]
    rw [pp_of_ge (show (0:ℝ) ≤ 10 - t by linarith)]
    rw [pp_of_ge (show (0:ℝ) ≤ 12 - t by linarith)]
    linarith [(mul_nonneg (mul_nonneg (sub_nonneg.2 hb) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 ha))]
  rcases le_or_gt t 9 with h9 | h9
  · have ha : (8:ℝ) ≤ t := by linarith
    have hb : t ≤ (9:ℝ) := h9
    rw [pp_of_le (show (0:ℝ) - t ≤ 0 by linarith)]
    rw [pp_of_le (show (1:ℝ) - t ≤ 0 by linarith)]
    rw [pp_of_le (show (4:ℝ) - t ≤ 0 by linarith)]
    rw [pp_of_le (show (6:ℝ) - t ≤ 0 by linarith)]
    rw [pp_of_le (show (8:ℝ) - t ≤ 0 by linarith)]
    rw [pp_of_ge (show (0:ℝ) ≤ 10 - t by linarith)]
    rw [pp_of_ge (show (0:ℝ) ≤ 12 - t by linarith)]
    linarith [(mul_nonneg (mul_nonneg (sub_nonneg.2 hb) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 ha))]
  rcases le_or_gt t 10 with h10 | h10
  · have ha : (9:ℝ) ≤ t := by linarith
    have hb : t ≤ (10:ℝ) := h10
    rw [pp_of_le (show (0:ℝ) - t ≤ 0 by linarith)]
    rw [pp_of_le (show (1:ℝ) - t ≤ 0 by linarith)]
    rw [pp_of_le (show (4:ℝ) - t ≤ 0 by linarith)]
    rw [pp_of_le (show (6:ℝ) - t ≤ 0 by linarith)]
    rw [pp_of_le (show (8:ℝ) - t ≤ 0 by linarith)]
    rw [pp_of_ge (show (0:ℝ) ≤ 10 - t by linarith)]
    rw [pp_of_ge (show (0:ℝ) ≤ 12 - t by linarith)]
    linarith [(mul_nonneg (mul_nonneg (sub_nonneg.2 hb) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 ha))]
  rcases le_or_gt t 11 with h11 | h11
  · have ha : (10:ℝ) ≤ t := by linarith
    have hb : t ≤ (11:ℝ) := h11
    rw [pp_of_le (show (0:ℝ) - t ≤ 0 by linarith)]
    rw [pp_of_le (show (1:ℝ) - t ≤ 0 by linarith)]
    rw [pp_of_le (show (4:ℝ) - t ≤ 0 by linarith)]
    rw [pp_of_le (show (6:ℝ) - t ≤ 0 by linarith)]
    rw [pp_of_le (show (8:ℝ) - t ≤ 0 by linarith)]
    rw [pp_of_le (show (10:ℝ) - t ≤ 0 by linarith)]
    rw [pp_of_ge (show (0:ℝ) ≤ 12 - t by linarith)]
    linarith [(mul_nonneg (mul_nonneg (sub_nonneg.2 hb) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 ha))]
  rcases le_or_gt t 12 with h12 | h12
  · have ha : (11:ℝ) ≤ t := by linarith
    have hb : t ≤ (12:ℝ) := h12
    rw [pp_of_le (show (0:ℝ) - t ≤ 0 by linarith)]
    rw [pp_of_le (show (1:ℝ) - t ≤ 0 by linarith)]
    rw [pp_of_le (show (4:ℝ) - t ≤ 0 by linarith)]
    rw [pp_of_le (show (6:ℝ) - t ≤ 0 by linarith)]
    rw [pp_of_le (show (8:ℝ) - t ≤ 0 by linarith)]
    rw [pp_of_le (show (10:ℝ) - t ≤ 0 by linarith)]
    rw [pp_of_ge (show (0:ℝ) ≤ 12 - t by linarith)]
    linarith [(mul_nonneg (mul_nonneg (sub_nonneg.2 hb) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 ha))]
  · rw [pp_of_le (show (0:ℝ) - t ≤ 0 by linarith)]
    rw [pp_of_le (show (1:ℝ) - t ≤ 0 by linarith)]
    rw [pp_of_le (show (4:ℝ) - t ≤ 0 by linarith)]
    rw [pp_of_le (show (6:ℝ) - t ≤ 0 by linarith)]
    rw [pp_of_le (show (8:ℝ) - t ≤ 0 by linarith)]
    rw [pp_of_le (show (10:ℝ) - t ≤ 0 by linarith)]
    rw [pp_of_le (show (12:ℝ) - t ≤ 0 by linarith)]
    simp

noncomputable def Psi (z : ℝ) : ℝ := (((((((((-9289351/45158008:ℝ) * z^0) + (6901/9980:ℝ) * z^1) + (-5113/7278:ℝ) * z^2) + (1591/8368:ℝ) * z^3) + (423/3682:ℝ) * pp (z - (19/4:ℝ))^2) + (2530/9501:ℝ) * pp (z - (5:ℝ))^2) + (176/747:ℝ) * pp (z - (35/4:ℝ))^2) + (1551/9698:ℝ) * pp (z - (9:ℝ))^2) + (-1603/7179:ℝ) * pp (z - (3/2:ℝ))^3

theorem psi_nopos (z : ℝ) : Psi z ≤ 0 := by
  unfold Psi
  rcases le_or_gt z (-1:ℝ) with h0 | h0
  · have hs : (0:ℝ) ≤ (-1:ℝ) - z := by linarith
    rw [pp_of_le (show z - (3/2:ℝ) ≤ 0 by linarith)]
    rw [pp_of_le (show z - (19/4:ℝ) ≤ 0 by linarith)]
    rw [pp_of_le (show z - (5:ℝ) ≤ 0 by linarith)]
    rw [pp_of_le (show z - (35/4:ℝ) ≤ 0 by linarith)]
    rw [pp_of_le (show z - (9:ℝ) ≤ 0 by linarith)]
    linarith [pow_nonneg hs 1, pow_nonneg hs 2, pow_nonneg hs 3]
  rcases le_or_gt z (1/4:ℝ) with g0 | g0
  · have ha : (-1:ℝ) ≤ z := by linarith
    have hb : z ≤ (1/4:ℝ) := g0
    rw [pp_of_le (show z - (3/2:ℝ) ≤ 0 by linarith)]
    rw [pp_of_le (show z - (19/4:ℝ) ≤ 0 by linarith)]
    rw [pp_of_le (show z - (5:ℝ) ≤ 0 by linarith)]
    rw [pp_of_le (show z - (35/4:ℝ) ≤ 0 by linarith)]
    rw [pp_of_le (show z - (9:ℝ) ≤ 0 by linarith)]
    linarith [(mul_nonneg (mul_nonneg (sub_nonneg.2 hb) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 ha))]
  rcases le_or_gt z (9/16:ℝ) with g1 | g1
  · have ha : (1/4:ℝ) ≤ z := by linarith
    have hb : z ≤ (9/16:ℝ) := g1
    rw [pp_of_le (show z - (3/2:ℝ) ≤ 0 by linarith)]
    rw [pp_of_le (show z - (19/4:ℝ) ≤ 0 by linarith)]
    rw [pp_of_le (show z - (5:ℝ) ≤ 0 by linarith)]
    rw [pp_of_le (show z - (35/4:ℝ) ≤ 0 by linarith)]
    rw [pp_of_le (show z - (9:ℝ) ≤ 0 by linarith)]
    linarith [(mul_nonneg (mul_nonneg (sub_nonneg.2 hb) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 ha))]
  rcases le_or_gt z (41/64:ℝ) with g2 | g2
  · have ha : (9/16:ℝ) ≤ z := by linarith
    have hb : z ≤ (41/64:ℝ) := g2
    rw [pp_of_le (show z - (3/2:ℝ) ≤ 0 by linarith)]
    rw [pp_of_le (show z - (19/4:ℝ) ≤ 0 by linarith)]
    rw [pp_of_le (show z - (5:ℝ) ≤ 0 by linarith)]
    rw [pp_of_le (show z - (35/4:ℝ) ≤ 0 by linarith)]
    rw [pp_of_le (show z - (9:ℝ) ≤ 0 by linarith)]
    linarith [(mul_nonneg (mul_nonneg (sub_nonneg.2 hb) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 ha))]
  rcases le_or_gt z (23/32:ℝ) with g3 | g3
  · have ha : (41/64:ℝ) ≤ z := by linarith
    have hb : z ≤ (23/32:ℝ) := g3
    rw [pp_of_le (show z - (3/2:ℝ) ≤ 0 by linarith)]
    rw [pp_of_le (show z - (19/4:ℝ) ≤ 0 by linarith)]
    rw [pp_of_le (show z - (5:ℝ) ≤ 0 by linarith)]
    rw [pp_of_le (show z - (35/4:ℝ) ≤ 0 by linarith)]
    rw [pp_of_le (show z - (9:ℝ) ≤ 0 by linarith)]
    linarith [(mul_nonneg (mul_nonneg (sub_nonneg.2 hb) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 ha))]
  rcases le_or_gt z (7/8:ℝ) with g4 | g4
  · have ha : (23/32:ℝ) ≤ z := by linarith
    have hb : z ≤ (7/8:ℝ) := g4
    rw [pp_of_le (show z - (3/2:ℝ) ≤ 0 by linarith)]
    rw [pp_of_le (show z - (19/4:ℝ) ≤ 0 by linarith)]
    rw [pp_of_le (show z - (5:ℝ) ≤ 0 by linarith)]
    rw [pp_of_le (show z - (35/4:ℝ) ≤ 0 by linarith)]
    rw [pp_of_le (show z - (9:ℝ) ≤ 0 by linarith)]
    linarith [(mul_nonneg (mul_nonneg (sub_nonneg.2 hb) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 ha))]
  rcases le_or_gt z (3/2:ℝ) with g5 | g5
  · have ha : (7/8:ℝ) ≤ z := by linarith
    have hb : z ≤ (3/2:ℝ) := g5
    rw [pp_of_le (show z - (3/2:ℝ) ≤ 0 by linarith)]
    rw [pp_of_le (show z - (19/4:ℝ) ≤ 0 by linarith)]
    rw [pp_of_le (show z - (5:ℝ) ≤ 0 by linarith)]
    rw [pp_of_le (show z - (35/4:ℝ) ≤ 0 by linarith)]
    rw [pp_of_le (show z - (9:ℝ) ≤ 0 by linarith)]
    linarith [(mul_nonneg (mul_nonneg (sub_nonneg.2 hb) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 ha))]
  rcases le_or_gt z (25/8:ℝ) with g6 | g6
  · have ha : (3/2:ℝ) ≤ z := by linarith
    have hb : z ≤ (25/8:ℝ) := g6
    rw [pp_of_ge (show (0:ℝ) ≤ z - (3/2:ℝ) by linarith)]
    rw [pp_of_le (show z - (19/4:ℝ) ≤ 0 by linarith)]
    rw [pp_of_le (show z - (5:ℝ) ≤ 0 by linarith)]
    rw [pp_of_le (show z - (35/4:ℝ) ≤ 0 by linarith)]
    rw [pp_of_le (show z - (9:ℝ) ≤ 0 by linarith)]
    linarith [(mul_nonneg (mul_nonneg (sub_nonneg.2 hb) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 ha))]
  rcases le_or_gt z (63/16:ℝ) with g7 | g7
  · have ha : (25/8:ℝ) ≤ z := by linarith
    have hb : z ≤ (63/16:ℝ) := g7
    rw [pp_of_ge (show (0:ℝ) ≤ z - (3/2:ℝ) by linarith)]
    rw [pp_of_le (show z - (19/4:ℝ) ≤ 0 by linarith)]
    rw [pp_of_le (show z - (5:ℝ) ≤ 0 by linarith)]
    rw [pp_of_le (show z - (35/4:ℝ) ≤ 0 by linarith)]
    rw [pp_of_le (show z - (9:ℝ) ≤ 0 by linarith)]
    linarith [(mul_nonneg (mul_nonneg (sub_nonneg.2 hb) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 ha))]
  rcases le_or_gt z (265/64:ℝ) with g8 | g8
  · have ha : (63/16:ℝ) ≤ z := by linarith
    have hb : z ≤ (265/64:ℝ) := g8
    rw [pp_of_ge (show (0:ℝ) ≤ z - (3/2:ℝ) by linarith)]
    rw [pp_of_le (show z - (19/4:ℝ) ≤ 0 by linarith)]
    rw [pp_of_le (show z - (5:ℝ) ≤ 0 by linarith)]
    rw [pp_of_le (show z - (35/4:ℝ) ≤ 0 by linarith)]
    rw [pp_of_le (show z - (9:ℝ) ≤ 0 by linarith)]
    linarith [(mul_nonneg (mul_nonneg (sub_nonneg.2 hb) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 ha))]
  rcases le_or_gt z (139/32:ℝ) with g9 | g9
  · have ha : (265/64:ℝ) ≤ z := by linarith
    have hb : z ≤ (139/32:ℝ) := g9
    rw [pp_of_ge (show (0:ℝ) ≤ z - (3/2:ℝ) by linarith)]
    rw [pp_of_le (show z - (19/4:ℝ) ≤ 0 by linarith)]
    rw [pp_of_le (show z - (5:ℝ) ≤ 0 by linarith)]
    rw [pp_of_le (show z - (35/4:ℝ) ≤ 0 by linarith)]
    rw [pp_of_le (show z - (9:ℝ) ≤ 0 by linarith)]
    linarith [(mul_nonneg (mul_nonneg (sub_nonneg.2 hb) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 ha))]
  rcases le_or_gt z (19/4:ℝ) with g10 | g10
  · have ha : (139/32:ℝ) ≤ z := by linarith
    have hb : z ≤ (19/4:ℝ) := g10
    rw [pp_of_ge (show (0:ℝ) ≤ z - (3/2:ℝ) by linarith)]
    rw [pp_of_le (show z - (19/4:ℝ) ≤ 0 by linarith)]
    rw [pp_of_le (show z - (5:ℝ) ≤ 0 by linarith)]
    rw [pp_of_le (show z - (35/4:ℝ) ≤ 0 by linarith)]
    rw [pp_of_le (show z - (9:ℝ) ≤ 0 by linarith)]
    linarith [(mul_nonneg (mul_nonneg (sub_nonneg.2 hb) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 ha))]
  rcases le_or_gt z (5:ℝ) with g11 | g11
  · have ha : (19/4:ℝ) ≤ z := by linarith
    have hb : z ≤ (5:ℝ) := g11
    rw [pp_of_ge (show (0:ℝ) ≤ z - (3/2:ℝ) by linarith)]
    rw [pp_of_ge (show (0:ℝ) ≤ z - (19/4:ℝ) by linarith)]
    rw [pp_of_le (show z - (5:ℝ) ≤ 0 by linarith)]
    rw [pp_of_le (show z - (35/4:ℝ) ≤ 0 by linarith)]
    rw [pp_of_le (show z - (9:ℝ) ≤ 0 by linarith)]
    linarith [(mul_nonneg (mul_nonneg (sub_nonneg.2 hb) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 ha))]
  rcases le_or_gt z (55/8:ℝ) with g12 | g12
  · have ha : (5:ℝ) ≤ z := by linarith
    have hb : z ≤ (55/8:ℝ) := g12
    rw [pp_of_ge (show (0:ℝ) ≤ z - (3/2:ℝ) by linarith)]
    rw [pp_of_ge (show (0:ℝ) ≤ z - (19/4:ℝ) by linarith)]
    rw [pp_of_ge (show (0:ℝ) ≤ z - (5:ℝ) by linarith)]
    rw [pp_of_le (show z - (35/4:ℝ) ≤ 0 by linarith)]
    rw [pp_of_le (show z - (9:ℝ) ≤ 0 by linarith)]
    linarith [(mul_nonneg (mul_nonneg (sub_nonneg.2 hb) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 ha))]
  rcases le_or_gt z (125/16:ℝ) with g13 | g13
  · have ha : (55/8:ℝ) ≤ z := by linarith
    have hb : z ≤ (125/16:ℝ) := g13
    rw [pp_of_ge (show (0:ℝ) ≤ z - (3/2:ℝ) by linarith)]
    rw [pp_of_ge (show (0:ℝ) ≤ z - (19/4:ℝ) by linarith)]
    rw [pp_of_ge (show (0:ℝ) ≤ z - (5:ℝ) by linarith)]
    rw [pp_of_le (show z - (35/4:ℝ) ≤ 0 by linarith)]
    rw [pp_of_le (show z - (9:ℝ) ≤ 0 by linarith)]
    linarith [(mul_nonneg (mul_nonneg (sub_nonneg.2 hb) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 ha))]
  rcases le_or_gt z (1015/128:ℝ) with g14 | g14
  · have ha : (125/16:ℝ) ≤ z := by linarith
    have hb : z ≤ (1015/128:ℝ) := g14
    rw [pp_of_ge (show (0:ℝ) ≤ z - (3/2:ℝ) by linarith)]
    rw [pp_of_ge (show (0:ℝ) ≤ z - (19/4:ℝ) by linarith)]
    rw [pp_of_ge (show (0:ℝ) ≤ z - (5:ℝ) by linarith)]
    rw [pp_of_le (show z - (35/4:ℝ) ≤ 0 by linarith)]
    rw [pp_of_le (show z - (9:ℝ) ≤ 0 by linarith)]
    linarith [(mul_nonneg (mul_nonneg (sub_nonneg.2 hb) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 ha))]
  rcases le_or_gt z (515/64:ℝ) with g15 | g15
  · have ha : (1015/128:ℝ) ≤ z := by linarith
    have hb : z ≤ (515/64:ℝ) := g15
    rw [pp_of_ge (show (0:ℝ) ≤ z - (3/2:ℝ) by linarith)]
    rw [pp_of_ge (show (0:ℝ) ≤ z - (19/4:ℝ) by linarith)]
    rw [pp_of_ge (show (0:ℝ) ≤ z - (5:ℝ) by linarith)]
    rw [pp_of_le (show z - (35/4:ℝ) ≤ 0 by linarith)]
    rw [pp_of_le (show z - (9:ℝ) ≤ 0 by linarith)]
    linarith [(mul_nonneg (mul_nonneg (sub_nonneg.2 hb) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 ha))]
  rcases le_or_gt z (265/32:ℝ) with g16 | g16
  · have ha : (515/64:ℝ) ≤ z := by linarith
    have hb : z ≤ (265/32:ℝ) := g16
    rw [pp_of_ge (show (0:ℝ) ≤ z - (3/2:ℝ) by linarith)]
    rw [pp_of_ge (show (0:ℝ) ≤ z - (19/4:ℝ) by linarith)]
    rw [pp_of_ge (show (0:ℝ) ≤ z - (5:ℝ) by linarith)]
    rw [pp_of_le (show z - (35/4:ℝ) ≤ 0 by linarith)]
    rw [pp_of_le (show z - (9:ℝ) ≤ 0 by linarith)]
    linarith [(mul_nonneg (mul_nonneg (sub_nonneg.2 hb) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 ha))]
  rcases le_or_gt z (35/4:ℝ) with g17 | g17
  · have ha : (265/32:ℝ) ≤ z := by linarith
    have hb : z ≤ (35/4:ℝ) := g17
    rw [pp_of_ge (show (0:ℝ) ≤ z - (3/2:ℝ) by linarith)]
    rw [pp_of_ge (show (0:ℝ) ≤ z - (19/4:ℝ) by linarith)]
    rw [pp_of_ge (show (0:ℝ) ≤ z - (5:ℝ) by linarith)]
    rw [pp_of_le (show z - (35/4:ℝ) ≤ 0 by linarith)]
    rw [pp_of_le (show z - (9:ℝ) ≤ 0 by linarith)]
    linarith [(mul_nonneg (mul_nonneg (sub_nonneg.2 hb) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 ha))]
  rcases le_or_gt z (9:ℝ) with g18 | g18
  · have ha : (35/4:ℝ) ≤ z := by linarith
    have hb : z ≤ (9:ℝ) := g18
    rw [pp_of_ge (show (0:ℝ) ≤ z - (3/2:ℝ) by linarith)]
    rw [pp_of_ge (show (0:ℝ) ≤ z - (19/4:ℝ) by linarith)]
    rw [pp_of_ge (show (0:ℝ) ≤ z - (5:ℝ) by linarith)]
    rw [pp_of_ge (show (0:ℝ) ≤ z - (35/4:ℝ) by linarith)]
    rw [pp_of_le (show z - (9:ℝ) ≤ 0 by linarith)]
    linarith [(mul_nonneg (mul_nonneg (sub_nonneg.2 hb) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 ha))]
  rcases le_or_gt z (21/2:ℝ) with g19 | g19
  · have ha : (9:ℝ) ≤ z := by linarith
    have hb : z ≤ (21/2:ℝ) := g19
    rw [pp_of_ge (show (0:ℝ) ≤ z - (3/2:ℝ) by linarith)]
    rw [pp_of_ge (show (0:ℝ) ≤ z - (19/4:ℝ) by linarith)]
    rw [pp_of_ge (show (0:ℝ) ≤ z - (5:ℝ) by linarith)]
    rw [pp_of_ge (show (0:ℝ) ≤ z - (35/4:ℝ) by linarith)]
    rw [pp_of_ge (show (0:ℝ) ≤ z - (9:ℝ) by linarith)]
    linarith [(mul_nonneg (mul_nonneg (sub_nonneg.2 hb) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 ha))]
  rcases le_or_gt z (45/4:ℝ) with g20 | g20
  · have ha : (21/2:ℝ) ≤ z := by linarith
    have hb : z ≤ (45/4:ℝ) := g20
    rw [pp_of_ge (show (0:ℝ) ≤ z - (3/2:ℝ) by linarith)]
    rw [pp_of_ge (show (0:ℝ) ≤ z - (19/4:ℝ) by linarith)]
    rw [pp_of_ge (show (0:ℝ) ≤ z - (5:ℝ) by linarith)]
    rw [pp_of_ge (show (0:ℝ) ≤ z - (35/4:ℝ) by linarith)]
    rw [pp_of_ge (show (0:ℝ) ≤ z - (9:ℝ) by linarith)]
    linarith [(mul_nonneg (mul_nonneg (sub_nonneg.2 hb) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 ha))]
  rcases le_or_gt z (12:ℝ) with g21 | g21
  · have ha : (45/4:ℝ) ≤ z := by linarith
    have hb : z ≤ (12:ℝ) := g21
    rw [pp_of_ge (show (0:ℝ) ≤ z - (3/2:ℝ) by linarith)]
    rw [pp_of_ge (show (0:ℝ) ≤ z - (19/4:ℝ) by linarith)]
    rw [pp_of_ge (show (0:ℝ) ≤ z - (5:ℝ) by linarith)]
    rw [pp_of_ge (show (0:ℝ) ≤ z - (35/4:ℝ) by linarith)]
    rw [pp_of_ge (show (0:ℝ) ≤ z - (9:ℝ) by linarith)]
    linarith [(mul_nonneg (mul_nonneg (sub_nonneg.2 hb) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 ha))]
  · have hs : (0:ℝ) ≤ z - (12:ℝ) := by linarith
    rw [pp_of_ge (show (0:ℝ) ≤ z - (3/2:ℝ) by linarith)]
    rw [pp_of_ge (show (0:ℝ) ≤ z - (19/4:ℝ) by linarith)]
    rw [pp_of_ge (show (0:ℝ) ≤ z - (5:ℝ) by linarith)]
    rw [pp_of_ge (show (0:ℝ) ≤ z - (35/4:ℝ) by linarith)]
    rw [pp_of_ge (show (0:ℝ) ≤ z - (9:ℝ) by linarith)]
    linarith [pow_nonneg hs 1, pow_nonneg hs 2, pow_nonneg hs 3]

lemma abs_pow_le (z : ℝ) {k m : ℕ} (h : k ≤ m) : |z|^k ≤ 1 + |z|^m := by
  rcases le_total |z| 1 with h1 | h1
  · have := pow_le_one₀ (abs_nonneg z) h1 (n := k); have := pow_nonneg (abs_nonneg z) m; linarith
  · have := pow_le_pow_right₀ h1 h; linarith

variable (μ : Measure ℝ) [IsProbabilityMeasure μ]

lemma int_abs_pow {k m : ℕ} (hm : Integrable (fun z : ℝ => |z|^m) μ) (h : k ≤ m) :
    Integrable (fun z : ℝ => |z|^k) μ :=
  ((integrable_const (1:ℝ)).add hm).mono' (continuous_abs.pow k).aestronglyMeasurable
    (Filter.Eventually.of_forall (fun z => by
      rw [Real.norm_eq_abs, abs_of_nonneg (pow_nonneg (abs_nonneg _) _)]; exact abs_pow_le z h))

lemma int_pow {k m : ℕ} (hm : Integrable (fun z : ℝ => |z|^m) μ) (h : k ≤ m) :
    Integrable (fun z : ℝ => z^k) μ :=
  (int_abs_pow μ hm h).mono' (continuous_pow k).aestronglyMeasurable
    (Filter.Eventually.of_forall (fun z => by rw [Real.norm_eq_abs, abs_pow]))

lemma int_pp {k m : ℕ} (hm : Integrable (fun z : ℝ => |z|^m) μ) (h : k ≤ m) (t : ℝ) :
    Integrable (fun z : ℝ => pp (z - t)^k) μ := by
  have hg : Integrable (fun z : ℝ => 2^(k-1) * (|z|^k + |t|^k)) μ :=
    ((int_abs_pow μ hm h).add (integrable_const _)).const_mul _
  refine hg.mono' ((cont_pp.comp (continuous_id.sub continuous_const)).pow k).aestronglyMeasurable
    (Filter.Eventually.of_forall (fun z => ?_))
  rw [Real.norm_eq_abs, abs_of_nonneg (pow_nonneg (pp_nonneg _) _)]
  have hle : pp (z - t) ≤ |z| + |t| := by
    unfold pp; apply max_le
    · have := le_abs_self z; have := neg_abs_le t; linarith
    · positivity
  calc pp (z - t)^k ≤ (|z| + |t|)^k := pow_le_pow_left₀ (pp_nonneg _) hle k
    _ ≤ 2^(k-1) * (|z|^k + |t|^k) := add_pow_le (abs_nonneg _) (abs_nonneg _) k

/-- **No existe Z.** -/
theorem no_existe_Z (hd : Integrable (fun z : ℝ => |z|^3) μ)
    (hm1 : ∫ z, z^1 ∂μ = (535/48:ℝ))
    (hm2 : ∫ z, z^2 ∂μ = (388/3:ℝ))
    (hm3 : ∫ z, z^3 ∂μ = (292771/192:ℝ))
    (hlow : ∀ t : ℝ, AX t ≤ ∫ z, pp (z - t)^2 ∂μ)
    (hup : ∀ t : ℝ, ∫ z, pp (z - t)^3 ∂μ ≤ SY t) : False := by
  have hm0 : ∫ z, z^0 ∂μ = 1 := by simp
  have j1 : Integrable (fun z : ℝ => (-9289351/45158008:ℝ) * z^0) μ := (int_pow μ hd (by norm_num : 0 ≤ 3)).const_mul _
  have j2 : Integrable (fun z : ℝ => ((-9289351/45158008:ℝ) * z^0) + (6901/9980:ℝ) * z^1) μ := j1.add ((int_pow μ hd (by norm_num : 1 ≤ 3)).const_mul _)
  have j3 : Integrable (fun z : ℝ => (((-9289351/45158008:ℝ) * z^0) + (6901/9980:ℝ) * z^1) + (-5113/7278:ℝ) * z^2) μ := j2.add ((int_pow μ hd (by norm_num : 2 ≤ 3)).const_mul _)
  have j4 : Integrable (fun z : ℝ => ((((-9289351/45158008:ℝ) * z^0) + (6901/9980:ℝ) * z^1) + (-5113/7278:ℝ) * z^2) + (1591/8368:ℝ) * z^3) μ := j3.add ((int_pow μ hd (by norm_num : 3 ≤ 3)).const_mul _)
  have j5 : Integrable (fun z : ℝ => (((((-9289351/45158008:ℝ) * z^0) + (6901/9980:ℝ) * z^1) + (-5113/7278:ℝ) * z^2) + (1591/8368:ℝ) * z^3) + (423/3682:ℝ) * pp (z - (19/4:ℝ))^2) μ := j4.add ((int_pp μ hd (by norm_num : 2 ≤ 3) (19/4:ℝ)).const_mul _)
  have j6 : Integrable (fun z : ℝ => ((((((-9289351/45158008:ℝ) * z^0) + (6901/9980:ℝ) * z^1) + (-5113/7278:ℝ) * z^2) + (1591/8368:ℝ) * z^3) + (423/3682:ℝ) * pp (z - (19/4:ℝ))^2) + (2530/9501:ℝ) * pp (z - (5:ℝ))^2) μ := j5.add ((int_pp μ hd (by norm_num : 2 ≤ 3) (5:ℝ)).const_mul _)
  have j7 : Integrable (fun z : ℝ => (((((((-9289351/45158008:ℝ) * z^0) + (6901/9980:ℝ) * z^1) + (-5113/7278:ℝ) * z^2) + (1591/8368:ℝ) * z^3) + (423/3682:ℝ) * pp (z - (19/4:ℝ))^2) + (2530/9501:ℝ) * pp (z - (5:ℝ))^2) + (176/747:ℝ) * pp (z - (35/4:ℝ))^2) μ := j6.add ((int_pp μ hd (by norm_num : 2 ≤ 3) (35/4:ℝ)).const_mul _)
  have j8 : Integrable (fun z : ℝ => ((((((((-9289351/45158008:ℝ) * z^0) + (6901/9980:ℝ) * z^1) + (-5113/7278:ℝ) * z^2) + (1591/8368:ℝ) * z^3) + (423/3682:ℝ) * pp (z - (19/4:ℝ))^2) + (2530/9501:ℝ) * pp (z - (5:ℝ))^2) + (176/747:ℝ) * pp (z - (35/4:ℝ))^2) + (1551/9698:ℝ) * pp (z - (9:ℝ))^2) μ := j7.add ((int_pp μ hd (by norm_num : 2 ≤ 3) (9:ℝ)).const_mul _)
  have j9 : Integrable (fun z : ℝ => (((((((((-9289351/45158008:ℝ) * z^0) + (6901/9980:ℝ) * z^1) + (-5113/7278:ℝ) * z^2) + (1591/8368:ℝ) * z^3) + (423/3682:ℝ) * pp (z - (19/4:ℝ))^2) + (2530/9501:ℝ) * pp (z - (5:ℝ))^2) + (176/747:ℝ) * pp (z - (35/4:ℝ))^2) + (1551/9698:ℝ) * pp (z - (9:ℝ))^2) + (-1603/7179:ℝ) * pp (z - (3/2:ℝ))^3) μ := j8.add ((int_pp μ hd le_rfl (3/2:ℝ)).const_mul _)
  have key : ∫ z, Psi z ∂μ ≤ 0 := integral_nonpos psi_nopos
  unfold Psi at key
  rw [integral_add j8 ((int_pp μ hd le_rfl (3/2:ℝ)).const_mul _), integral_add j7 ((int_pp μ hd (by norm_num : 2 ≤ 3) (9:ℝ)).const_mul _), integral_add j6 ((int_pp μ hd (by norm_num : 2 ≤ 3) (35/4:ℝ)).const_mul _), integral_add j5 ((int_pp μ hd (by norm_num : 2 ≤ 3) (5:ℝ)).const_mul _), integral_add j4 ((int_pp μ hd (by norm_num : 2 ≤ 3) (19/4:ℝ)).const_mul _), integral_add j3 ((int_pow μ hd (by norm_num : 3 ≤ 3)).const_mul _), integral_add j2 ((int_pow μ hd (by norm_num : 2 ≤ 3)).const_mul _), integral_add j1 ((int_pow μ hd (by norm_num : 1 ≤ 3)).const_mul _)] at key
  simp only [integral_const_mul] at key
  have a_15 := hlow (19/4:ℝ)
  rw [show AX (19/4:ℝ) = (140963/3072:ℝ) by unfold AX pp; norm_num [max_def]] at a_15
  have a_17 := hlow (5:ℝ)
  rw [show AX (5:ℝ) = (8201/192:ℝ) by unfold AX pp; norm_num [max_def]] at a_17
  have a_19 := hlow (35/4:ℝ)
  rw [show AX (35/4:ℝ) = (111371/12288:ℝ) by unfold AX pp; norm_num [max_def]] at a_19
  have a_21 := hlow (9:ℝ)
  rw [show AX (9:ℝ) = (1977/256:ℝ) by unfold AX pp; norm_num [max_def]] at a_21
  have b_23 := hup (3/2:ℝ)
  rw [show SY (3/2:ℝ) = (1558595/1536:ℝ) by unfold SY pp; norm_num [max_def]] at b_23
  rw [hm0, hm1, hm2, hm3] at key
  linarith

#print axioms no_existe_Z

end SepNConvexo.FamiliaN4
