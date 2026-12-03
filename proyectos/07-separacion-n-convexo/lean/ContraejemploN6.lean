/-
Proyecto 07 — Contraejemplo a la Conjetura 5.1 de Su–Guan–Zou–Hu con n = 6 (generado por
`experimentos/gen_lean_general.py` desde `exp09_cert_n6_libre_s3.json`, índice 7).
X = ['1/20', '4/25', '2/25', '19/100', '3/100', '0', '29/100', '0', '1/10', '1/10']
Y = ['156/11275', '12851/45100', '0', '0', '18159/56375', '0', '441/45100', '11411/45100', '0', '26229/225500']   (sobre {0,…,9})
-/
import Mathlib
open MeasureTheory

namespace SepNConvexo.ContraejemploN6

noncomputable def pp (x : ℝ) : ℝ := max x 0
lemma pp_nonneg (x : ℝ) : 0 ≤ pp x := le_max_right _ _
lemma pp_of_le {x : ℝ} (h : x ≤ 0) : pp x = 0 := max_eq_right h
lemma pp_of_ge {x : ℝ} (h : 0 ≤ x) : pp x = x := max_eq_left h
lemma cont_pp : Continuous pp := continuous_id.max continuous_const

theorem momentos :
    ((1/20:ℝ) * 0^1 + (4/25:ℝ) * 1^1 + (2/25:ℝ) * 2^1 + (19/100:ℝ) * 3^1 + (3/100:ℝ) * 4^1 + (29/100:ℝ) * 6^1 + (1/10:ℝ) * 8^1 + (1/10:ℝ) * 9^1) = ((156/11275:ℝ) * 0^1 + (12851/45100:ℝ) * 1^1 + (18159/56375:ℝ) * 4^1 + (441/45100:ℝ) * 6^1 + (11411/45100:ℝ) * 7^1 + (26229/225500:ℝ) * 9^1) ∧
    ((1/20:ℝ) * 0^2 + (4/25:ℝ) * 1^2 + (2/25:ℝ) * 2^2 + (19/100:ℝ) * 3^2 + (3/100:ℝ) * 4^2 + (29/100:ℝ) * 6^2 + (1/10:ℝ) * 8^2 + (1/10:ℝ) * 9^2) = ((156/11275:ℝ) * 0^2 + (12851/45100:ℝ) * 1^2 + (18159/56375:ℝ) * 4^2 + (441/45100:ℝ) * 6^2 + (11411/45100:ℝ) * 7^2 + (26229/225500:ℝ) * 9^2) ∧
    ((1/20:ℝ) * 0^3 + (4/25:ℝ) * 1^3 + (2/25:ℝ) * 2^3 + (19/100:ℝ) * 3^3 + (3/100:ℝ) * 4^3 + (29/100:ℝ) * 6^3 + (1/10:ℝ) * 8^3 + (1/10:ℝ) * 9^3) = ((156/11275:ℝ) * 0^3 + (12851/45100:ℝ) * 1^3 + (18159/56375:ℝ) * 4^3 + (441/45100:ℝ) * 6^3 + (11411/45100:ℝ) * 7^3 + (26229/225500:ℝ) * 9^3) ∧
    ((1/20:ℝ) * 0^4 + (4/25:ℝ) * 1^4 + (2/25:ℝ) * 2^4 + (19/100:ℝ) * 3^4 + (3/100:ℝ) * 4^4 + (29/100:ℝ) * 6^4 + (1/10:ℝ) * 8^4 + (1/10:ℝ) * 9^4) = ((156/11275:ℝ) * 0^4 + (12851/45100:ℝ) * 1^4 + (18159/56375:ℝ) * 4^4 + (441/45100:ℝ) * 6^4 + (11411/45100:ℝ) * 7^4 + (26229/225500:ℝ) * 9^4) ∧
    ((1/20:ℝ) * 0^5 + (4/25:ℝ) * 1^5 + (2/25:ℝ) * 2^5 + (19/100:ℝ) * 3^5 + (3/100:ℝ) * 4^5 + (29/100:ℝ) * 6^5 + (1/10:ℝ) * 8^5 + (1/10:ℝ) * 9^5) < ((156/11275:ℝ) * 0^5 + (12851/45100:ℝ) * 1^5 + (18159/56375:ℝ) * 4^5 + (441/45100:ℝ) * 6^5 + (11411/45100:ℝ) * 7^5 + (26229/225500:ℝ) * 9^5) := by
  norm_num

noncomputable def SX (t : ℝ) : ℝ := (1/20:ℝ) * pp (0 - t)^5 + (4/25:ℝ) * pp (1 - t)^5 + (2/25:ℝ) * pp (2 - t)^5 + (19/100:ℝ) * pp (3 - t)^5 + (3/100:ℝ) * pp (4 - t)^5 + (29/100:ℝ) * pp (6 - t)^5 + (1/10:ℝ) * pp (8 - t)^5 + (1/10:ℝ) * pp (9 - t)^5
noncomputable def SY (t : ℝ) : ℝ := (156/11275:ℝ) * pp (0 - t)^5 + (12851/45100:ℝ) * pp (1 - t)^5 + (18159/56375:ℝ) * pp (4 - t)^5 + (441/45100:ℝ) * pp (6 - t)^5 + (11411/45100:ℝ) * pp (7 - t)^5 + (26229/225500:ℝ) * pp (9 - t)^5
noncomputable def AX (t : ℝ) : ℝ := (1/20:ℝ) * pp (0 - t)^4 + (4/25:ℝ) * pp (1 - t)^4 + (2/25:ℝ) * pp (2 - t)^4 + (19/100:ℝ) * pp (3 - t)^4 + (3/100:ℝ) * pp (4 - t)^4 + (29/100:ℝ) * pp (6 - t)^4 + (1/10:ℝ) * pp (8 - t)^4 + (1/10:ℝ) * pp (9 - t)^4

theorem orden_wcx (t : ℝ) : SX t ≤ SY t := by
  unfold SX SY
  rcases le_or_gt t 0 with h0 | h0
  · have hs : (0:ℝ) ≤ -t := by linarith
    rw [pp_of_ge (show (0:ℝ) ≤ 0 - t by linarith)]
    rw [pp_of_ge (show (0:ℝ) ≤ 1 - t by linarith)]
    rw [pp_of_ge (show (0:ℝ) ≤ 2 - t by linarith)]
    rw [pp_of_ge (show (0:ℝ) ≤ 3 - t by linarith)]
    rw [pp_of_ge (show (0:ℝ) ≤ 4 - t by linarith)]
    rw [pp_of_ge (show (0:ℝ) ≤ 6 - t by linarith)]
    rw [pp_of_ge (show (0:ℝ) ≤ 7 - t by linarith)]
    rw [pp_of_ge (show (0:ℝ) ≤ 8 - t by linarith)]
    rw [pp_of_ge (show (0:ℝ) ≤ 9 - t by linarith)]
    linarith [pow_nonneg hs 1, pow_nonneg hs 2, pow_nonneg hs 3, pow_nonneg hs 4, pow_nonneg hs 5]
  rcases le_or_gt t 1 with h1 | h1
  · have ha : (0:ℝ) ≤ t := by linarith
    have hb : t ≤ (1:ℝ) := h1
    rw [pp_of_le (show (0:ℝ) - t ≤ 0 by linarith)]
    rw [pp_of_ge (show (0:ℝ) ≤ 1 - t by linarith)]
    rw [pp_of_ge (show (0:ℝ) ≤ 2 - t by linarith)]
    rw [pp_of_ge (show (0:ℝ) ≤ 3 - t by linarith)]
    rw [pp_of_ge (show (0:ℝ) ≤ 4 - t by linarith)]
    rw [pp_of_ge (show (0:ℝ) ≤ 6 - t by linarith)]
    rw [pp_of_ge (show (0:ℝ) ≤ 7 - t by linarith)]
    rw [pp_of_ge (show (0:ℝ) ≤ 8 - t by linarith)]
    rw [pp_of_ge (show (0:ℝ) ≤ 9 - t by linarith)]
    linarith [(mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (sub_nonneg.2 hb) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 ha))]
  rcases le_or_gt t 2 with h2 | h2
  · have ha : (1:ℝ) ≤ t := by linarith
    have hb : t ≤ (2:ℝ) := h2
    rw [pp_of_le (show (0:ℝ) - t ≤ 0 by linarith)]
    rw [pp_of_le (show (1:ℝ) - t ≤ 0 by linarith)]
    rw [pp_of_ge (show (0:ℝ) ≤ 2 - t by linarith)]
    rw [pp_of_ge (show (0:ℝ) ≤ 3 - t by linarith)]
    rw [pp_of_ge (show (0:ℝ) ≤ 4 - t by linarith)]
    rw [pp_of_ge (show (0:ℝ) ≤ 6 - t by linarith)]
    rw [pp_of_ge (show (0:ℝ) ≤ 7 - t by linarith)]
    rw [pp_of_ge (show (0:ℝ) ≤ 8 - t by linarith)]
    rw [pp_of_ge (show (0:ℝ) ≤ 9 - t by linarith)]
    linarith [(mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (sub_nonneg.2 hb) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 ha))]
  rcases le_or_gt t 3 with h3 | h3
  · have ha : (2:ℝ) ≤ t := by linarith
    have hb : t ≤ (3:ℝ) := h3
    rw [pp_of_le (show (0:ℝ) - t ≤ 0 by linarith)]
    rw [pp_of_le (show (1:ℝ) - t ≤ 0 by linarith)]
    rw [pp_of_le (show (2:ℝ) - t ≤ 0 by linarith)]
    rw [pp_of_ge (show (0:ℝ) ≤ 3 - t by linarith)]
    rw [pp_of_ge (show (0:ℝ) ≤ 4 - t by linarith)]
    rw [pp_of_ge (show (0:ℝ) ≤ 6 - t by linarith)]
    rw [pp_of_ge (show (0:ℝ) ≤ 7 - t by linarith)]
    rw [pp_of_ge (show (0:ℝ) ≤ 8 - t by linarith)]
    rw [pp_of_ge (show (0:ℝ) ≤ 9 - t by linarith)]
    linarith [(mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (sub_nonneg.2 hb) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 ha))]
  rcases le_or_gt t 4 with h4 | h4
  · have ha : (3:ℝ) ≤ t := by linarith
    have hb : t ≤ (4:ℝ) := h4
    rw [pp_of_le (show (0:ℝ) - t ≤ 0 by linarith)]
    rw [pp_of_le (show (1:ℝ) - t ≤ 0 by linarith)]
    rw [pp_of_le (show (2:ℝ) - t ≤ 0 by linarith)]
    rw [pp_of_le (show (3:ℝ) - t ≤ 0 by linarith)]
    rw [pp_of_ge (show (0:ℝ) ≤ 4 - t by linarith)]
    rw [pp_of_ge (show (0:ℝ) ≤ 6 - t by linarith)]
    rw [pp_of_ge (show (0:ℝ) ≤ 7 - t by linarith)]
    rw [pp_of_ge (show (0:ℝ) ≤ 8 - t by linarith)]
    rw [pp_of_ge (show (0:ℝ) ≤ 9 - t by linarith)]
    linarith [(mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (sub_nonneg.2 hb) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 ha))]
  rcases le_or_gt t 5 with h5 | h5
  · have ha : (4:ℝ) ≤ t := by linarith
    have hb : t ≤ (5:ℝ) := h5
    rw [pp_of_le (show (0:ℝ) - t ≤ 0 by linarith)]
    rw [pp_of_le (show (1:ℝ) - t ≤ 0 by linarith)]
    rw [pp_of_le (show (2:ℝ) - t ≤ 0 by linarith)]
    rw [pp_of_le (show (3:ℝ) - t ≤ 0 by linarith)]
    rw [pp_of_le (show (4:ℝ) - t ≤ 0 by linarith)]
    rw [pp_of_ge (show (0:ℝ) ≤ 6 - t by linarith)]
    rw [pp_of_ge (show (0:ℝ) ≤ 7 - t by linarith)]
    rw [pp_of_ge (show (0:ℝ) ≤ 8 - t by linarith)]
    rw [pp_of_ge (show (0:ℝ) ≤ 9 - t by linarith)]
    linarith [(mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (sub_nonneg.2 hb) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 ha))]
  rcases le_or_gt t 6 with h6 | h6
  · have ha : (5:ℝ) ≤ t := by linarith
    have hb : t ≤ (6:ℝ) := h6
    rw [pp_of_le (show (0:ℝ) - t ≤ 0 by linarith)]
    rw [pp_of_le (show (1:ℝ) - t ≤ 0 by linarith)]
    rw [pp_of_le (show (2:ℝ) - t ≤ 0 by linarith)]
    rw [pp_of_le (show (3:ℝ) - t ≤ 0 by linarith)]
    rw [pp_of_le (show (4:ℝ) - t ≤ 0 by linarith)]
    rw [pp_of_ge (show (0:ℝ) ≤ 6 - t by linarith)]
    rw [pp_of_ge (show (0:ℝ) ≤ 7 - t by linarith)]
    rw [pp_of_ge (show (0:ℝ) ≤ 8 - t by linarith)]
    rw [pp_of_ge (show (0:ℝ) ≤ 9 - t by linarith)]
    linarith [(mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (sub_nonneg.2 hb) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 ha))]
  rcases le_or_gt t 7 with h7 | h7
  · have ha : (6:ℝ) ≤ t := by linarith
    have hb : t ≤ (7:ℝ) := h7
    rw [pp_of_le (show (0:ℝ) - t ≤ 0 by linarith)]
    rw [pp_of_le (show (1:ℝ) - t ≤ 0 by linarith)]
    rw [pp_of_le (show (2:ℝ) - t ≤ 0 by linarith)]
    rw [pp_of_le (show (3:ℝ) - t ≤ 0 by linarith)]
    rw [pp_of_le (show (4:ℝ) - t ≤ 0 by linarith)]
    rw [pp_of_le (show (6:ℝ) - t ≤ 0 by linarith)]
    rw [pp_of_ge (show (0:ℝ) ≤ 7 - t by linarith)]
    rw [pp_of_ge (show (0:ℝ) ≤ 8 - t by linarith)]
    rw [pp_of_ge (show (0:ℝ) ≤ 9 - t by linarith)]
    linarith [(mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (sub_nonneg.2 hb) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 ha))]
  rcases le_or_gt t 8 with h8 | h8
  · have ha : (7:ℝ) ≤ t := by linarith
    have hb : t ≤ (8:ℝ) := h8
    rw [pp_of_le (show (0:ℝ) - t ≤ 0 by linarith)]
    rw [pp_of_le (show (1:ℝ) - t ≤ 0 by linarith)]
    rw [pp_of_le (show (2:ℝ) - t ≤ 0 by linarith)]
    rw [pp_of_le (show (3:ℝ) - t ≤ 0 by linarith)]
    rw [pp_of_le (show (4:ℝ) - t ≤ 0 by linarith)]
    rw [pp_of_le (show (6:ℝ) - t ≤ 0 by linarith)]
    rw [pp_of_le (show (7:ℝ) - t ≤ 0 by linarith)]
    rw [pp_of_ge (show (0:ℝ) ≤ 8 - t by linarith)]
    rw [pp_of_ge (show (0:ℝ) ≤ 9 - t by linarith)]
    linarith [(mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (sub_nonneg.2 hb) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 ha))]
  rcases le_or_gt t 9 with h9 | h9
  · have ha : (8:ℝ) ≤ t := by linarith
    have hb : t ≤ (9:ℝ) := h9
    rw [pp_of_le (show (0:ℝ) - t ≤ 0 by linarith)]
    rw [pp_of_le (show (1:ℝ) - t ≤ 0 by linarith)]
    rw [pp_of_le (show (2:ℝ) - t ≤ 0 by linarith)]
    rw [pp_of_le (show (3:ℝ) - t ≤ 0 by linarith)]
    rw [pp_of_le (show (4:ℝ) - t ≤ 0 by linarith)]
    rw [pp_of_le (show (6:ℝ) - t ≤ 0 by linarith)]
    rw [pp_of_le (show (7:ℝ) - t ≤ 0 by linarith)]
    rw [pp_of_le (show (8:ℝ) - t ≤ 0 by linarith)]
    rw [pp_of_ge (show (0:ℝ) ≤ 9 - t by linarith)]
    linarith [(mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (sub_nonneg.2 hb) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 ha))]
  · rw [pp_of_le (show (0:ℝ) - t ≤ 0 by linarith)]
    rw [pp_of_le (show (1:ℝ) - t ≤ 0 by linarith)]
    rw [pp_of_le (show (2:ℝ) - t ≤ 0 by linarith)]
    rw [pp_of_le (show (3:ℝ) - t ≤ 0 by linarith)]
    rw [pp_of_le (show (4:ℝ) - t ≤ 0 by linarith)]
    rw [pp_of_le (show (6:ℝ) - t ≤ 0 by linarith)]
    rw [pp_of_le (show (7:ℝ) - t ≤ 0 by linarith)]
    rw [pp_of_le (show (8:ℝ) - t ≤ 0 by linarith)]
    rw [pp_of_le (show (9:ℝ) - t ≤ 0 by linarith)]
    simp

noncomputable def Psi (z : ℝ) : ℝ := (((((((((((-37131713/39580476:ℝ) * z^0) + (24245/8617:ℝ) * z^1) + (-10452/3509:ℝ) * z^2) + (4571/3476:ℝ) * z^3) + (-650/2549:ℝ) * z^4) + (167/9287:ℝ) * z^5) + (4804/9657:ℝ) * pp (z - (11/2:ℝ))^4) + (67/1853:ℝ) * pp (z - (23/4:ℝ))^4) + (1239/9091:ℝ) * pp (z - (29/4:ℝ))^4) + (2542/9691:ℝ) * pp (z - (15/2:ℝ))^4) + (-416/6137:ℝ) * pp (z - (4:ℝ))^5

theorem psi_nopos (z : ℝ) : Psi z ≤ 0 := by
  unfold Psi
  rcases le_or_gt z (-1:ℝ) with h0 | h0
  · have hs : (0:ℝ) ≤ (-1:ℝ) - z := by linarith
    rw [pp_of_le (show z - (4:ℝ) ≤ 0 by linarith)]
    rw [pp_of_le (show z - (11/2:ℝ) ≤ 0 by linarith)]
    rw [pp_of_le (show z - (23/4:ℝ) ≤ 0 by linarith)]
    rw [pp_of_le (show z - (29/4:ℝ) ≤ 0 by linarith)]
    rw [pp_of_le (show z - (15/2:ℝ) ≤ 0 by linarith)]
    linarith [pow_nonneg hs 1, pow_nonneg hs 2, pow_nonneg hs 3, pow_nonneg hs 4, pow_nonneg hs 5]
  rcases le_or_gt z (1/4:ℝ) with g0 | g0
  · have ha : (-1:ℝ) ≤ z := by linarith
    have hb : z ≤ (1/4:ℝ) := g0
    rw [pp_of_le (show z - (4:ℝ) ≤ 0 by linarith)]
    rw [pp_of_le (show z - (11/2:ℝ) ≤ 0 by linarith)]
    rw [pp_of_le (show z - (23/4:ℝ) ≤ 0 by linarith)]
    rw [pp_of_le (show z - (29/4:ℝ) ≤ 0 by linarith)]
    rw [pp_of_le (show z - (15/2:ℝ) ≤ 0 by linarith)]
    linarith [(mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (sub_nonneg.2 hb) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 ha))]
  rcases le_or_gt z (7/8:ℝ) with g1 | g1
  · have ha : (1/4:ℝ) ≤ z := by linarith
    have hb : z ≤ (7/8:ℝ) := g1
    rw [pp_of_le (show z - (4:ℝ) ≤ 0 by linarith)]
    rw [pp_of_le (show z - (11/2:ℝ) ≤ 0 by linarith)]
    rw [pp_of_le (show z - (23/4:ℝ) ≤ 0 by linarith)]
    rw [pp_of_le (show z - (29/4:ℝ) ≤ 0 by linarith)]
    rw [pp_of_le (show z - (15/2:ℝ) ≤ 0 by linarith)]
    linarith [(mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (sub_nonneg.2 hb) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 ha))]
  rcases le_or_gt z (3/2:ℝ) with g2 | g2
  · have ha : (7/8:ℝ) ≤ z := by linarith
    have hb : z ≤ (3/2:ℝ) := g2
    rw [pp_of_le (show z - (4:ℝ) ≤ 0 by linarith)]
    rw [pp_of_le (show z - (11/2:ℝ) ≤ 0 by linarith)]
    rw [pp_of_le (show z - (23/4:ℝ) ≤ 0 by linarith)]
    rw [pp_of_le (show z - (29/4:ℝ) ≤ 0 by linarith)]
    rw [pp_of_le (show z - (15/2:ℝ) ≤ 0 by linarith)]
    linarith [(mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (sub_nonneg.2 hb) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 ha))]
  rcases le_or_gt z (11/4:ℝ) with g3 | g3
  · have ha : (3/2:ℝ) ≤ z := by linarith
    have hb : z ≤ (11/4:ℝ) := g3
    rw [pp_of_le (show z - (4:ℝ) ≤ 0 by linarith)]
    rw [pp_of_le (show z - (11/2:ℝ) ≤ 0 by linarith)]
    rw [pp_of_le (show z - (23/4:ℝ) ≤ 0 by linarith)]
    rw [pp_of_le (show z - (29/4:ℝ) ≤ 0 by linarith)]
    rw [pp_of_le (show z - (15/2:ℝ) ≤ 0 by linarith)]
    linarith [(mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (sub_nonneg.2 hb) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 ha))]
  rcases le_or_gt z (27/8:ℝ) with g4 | g4
  · have ha : (11/4:ℝ) ≤ z := by linarith
    have hb : z ≤ (27/8:ℝ) := g4
    rw [pp_of_le (show z - (4:ℝ) ≤ 0 by linarith)]
    rw [pp_of_le (show z - (11/2:ℝ) ≤ 0 by linarith)]
    rw [pp_of_le (show z - (23/4:ℝ) ≤ 0 by linarith)]
    rw [pp_of_le (show z - (29/4:ℝ) ≤ 0 by linarith)]
    rw [pp_of_le (show z - (15/2:ℝ) ≤ 0 by linarith)]
    linarith [(mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (sub_nonneg.2 hb) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 ha))]
  rcases le_or_gt z (4:ℝ) with g5 | g5
  · have ha : (27/8:ℝ) ≤ z := by linarith
    have hb : z ≤ (4:ℝ) := g5
    rw [pp_of_le (show z - (4:ℝ) ≤ 0 by linarith)]
    rw [pp_of_le (show z - (11/2:ℝ) ≤ 0 by linarith)]
    rw [pp_of_le (show z - (23/4:ℝ) ≤ 0 by linarith)]
    rw [pp_of_le (show z - (29/4:ℝ) ≤ 0 by linarith)]
    rw [pp_of_le (show z - (15/2:ℝ) ≤ 0 by linarith)]
    linarith [(mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (sub_nonneg.2 hb) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 ha))]
  rcases le_or_gt z (11/2:ℝ) with g6 | g6
  · have ha : (4:ℝ) ≤ z := by linarith
    have hb : z ≤ (11/2:ℝ) := g6
    rw [pp_of_ge (show (0:ℝ) ≤ z - (4:ℝ) by linarith)]
    rw [pp_of_le (show z - (11/2:ℝ) ≤ 0 by linarith)]
    rw [pp_of_le (show z - (23/4:ℝ) ≤ 0 by linarith)]
    rw [pp_of_le (show z - (29/4:ℝ) ≤ 0 by linarith)]
    rw [pp_of_le (show z - (15/2:ℝ) ≤ 0 by linarith)]
    linarith [(mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (sub_nonneg.2 hb) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 ha))]
  rcases le_or_gt z (23/4:ℝ) with g7 | g7
  · have ha : (11/2:ℝ) ≤ z := by linarith
    have hb : z ≤ (23/4:ℝ) := g7
    rw [pp_of_ge (show (0:ℝ) ≤ z - (4:ℝ) by linarith)]
    rw [pp_of_ge (show (0:ℝ) ≤ z - (11/2:ℝ) by linarith)]
    rw [pp_of_le (show z - (23/4:ℝ) ≤ 0 by linarith)]
    rw [pp_of_le (show z - (29/4:ℝ) ≤ 0 by linarith)]
    rw [pp_of_le (show z - (15/2:ℝ) ≤ 0 by linarith)]
    linarith [(mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (sub_nonneg.2 hb) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 ha))]
  rcases le_or_gt z (13/2:ℝ) with g8 | g8
  · have ha : (23/4:ℝ) ≤ z := by linarith
    have hb : z ≤ (13/2:ℝ) := g8
    rw [pp_of_ge (show (0:ℝ) ≤ z - (4:ℝ) by linarith)]
    rw [pp_of_ge (show (0:ℝ) ≤ z - (11/2:ℝ) by linarith)]
    rw [pp_of_ge (show (0:ℝ) ≤ z - (23/4:ℝ) by linarith)]
    rw [pp_of_le (show z - (29/4:ℝ) ≤ 0 by linarith)]
    rw [pp_of_le (show z - (15/2:ℝ) ≤ 0 by linarith)]
    linarith [(mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (sub_nonneg.2 hb) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 ha))]
  rcases le_or_gt z (29/4:ℝ) with g9 | g9
  · have ha : (13/2:ℝ) ≤ z := by linarith
    have hb : z ≤ (29/4:ℝ) := g9
    rw [pp_of_ge (show (0:ℝ) ≤ z - (4:ℝ) by linarith)]
    rw [pp_of_ge (show (0:ℝ) ≤ z - (11/2:ℝ) by linarith)]
    rw [pp_of_ge (show (0:ℝ) ≤ z - (23/4:ℝ) by linarith)]
    rw [pp_of_le (show z - (29/4:ℝ) ≤ 0 by linarith)]
    rw [pp_of_le (show z - (15/2:ℝ) ≤ 0 by linarith)]
    linarith [(mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (sub_nonneg.2 hb) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 ha))]
  rcases le_or_gt z (15/2:ℝ) with g10 | g10
  · have ha : (29/4:ℝ) ≤ z := by linarith
    have hb : z ≤ (15/2:ℝ) := g10
    rw [pp_of_ge (show (0:ℝ) ≤ z - (4:ℝ) by linarith)]
    rw [pp_of_ge (show (0:ℝ) ≤ z - (11/2:ℝ) by linarith)]
    rw [pp_of_ge (show (0:ℝ) ≤ z - (23/4:ℝ) by linarith)]
    rw [pp_of_ge (show (0:ℝ) ≤ z - (29/4:ℝ) by linarith)]
    rw [pp_of_le (show z - (15/2:ℝ) ≤ 0 by linarith)]
    linarith [(mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (sub_nonneg.2 hb) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 ha))]
  rcases le_or_gt z (9:ℝ) with g11 | g11
  · have ha : (15/2:ℝ) ≤ z := by linarith
    have hb : z ≤ (9:ℝ) := g11
    rw [pp_of_ge (show (0:ℝ) ≤ z - (4:ℝ) by linarith)]
    rw [pp_of_ge (show (0:ℝ) ≤ z - (11/2:ℝ) by linarith)]
    rw [pp_of_ge (show (0:ℝ) ≤ z - (23/4:ℝ) by linarith)]
    rw [pp_of_ge (show (0:ℝ) ≤ z - (29/4:ℝ) by linarith)]
    rw [pp_of_ge (show (0:ℝ) ≤ z - (15/2:ℝ) by linarith)]
    linarith [(mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (sub_nonneg.2 hb) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 ha))]
  · have hs : (0:ℝ) ≤ z - (9:ℝ) := by linarith
    rw [pp_of_ge (show (0:ℝ) ≤ z - (4:ℝ) by linarith)]
    rw [pp_of_ge (show (0:ℝ) ≤ z - (11/2:ℝ) by linarith)]
    rw [pp_of_ge (show (0:ℝ) ≤ z - (23/4:ℝ) by linarith)]
    rw [pp_of_ge (show (0:ℝ) ≤ z - (29/4:ℝ) by linarith)]
    rw [pp_of_ge (show (0:ℝ) ≤ z - (15/2:ℝ) by linarith)]
    linarith [pow_nonneg hs 1, pow_nonneg hs 2, pow_nonneg hs 3, pow_nonneg hs 4, pow_nonneg hs 5]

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
theorem no_existe_Z (hd : Integrable (fun z : ℝ => |z|^5) μ)
    (hm1 : ∫ z, z^1 ∂μ = (89/20:ℝ))
    (hm2 : ∫ z, z^2 ∂μ = (2761/100:ℝ))
    (hm3 : ∫ z, z^3 ∂μ = (19459/100:ℝ))
    (hm4 : ∫ z, z^4 ∂μ = (29321/20:ℝ))
    (hm5 : ∫ z, z^5 ∂μ = (519861841/45100:ℝ))
    (hlow : ∀ t : ℝ, AX t ≤ ∫ z, pp (z - t)^4 ∂μ)
    (hup : ∀ t : ℝ, ∫ z, pp (z - t)^5 ∂μ ≤ SY t) : False := by
  have hm0 : ∫ z, z^0 ∂μ = 1 := by simp
  have j1 : Integrable (fun z : ℝ => (-37131713/39580476:ℝ) * z^0) μ := (int_pow μ hd (by norm_num : 0 ≤ 5)).const_mul _
  have j2 : Integrable (fun z : ℝ => ((-37131713/39580476:ℝ) * z^0) + (24245/8617:ℝ) * z^1) μ := j1.add ((int_pow μ hd (by norm_num : 1 ≤ 5)).const_mul _)
  have j3 : Integrable (fun z : ℝ => (((-37131713/39580476:ℝ) * z^0) + (24245/8617:ℝ) * z^1) + (-10452/3509:ℝ) * z^2) μ := j2.add ((int_pow μ hd (by norm_num : 2 ≤ 5)).const_mul _)
  have j4 : Integrable (fun z : ℝ => ((((-37131713/39580476:ℝ) * z^0) + (24245/8617:ℝ) * z^1) + (-10452/3509:ℝ) * z^2) + (4571/3476:ℝ) * z^3) μ := j3.add ((int_pow μ hd (by norm_num : 3 ≤ 5)).const_mul _)
  have j5 : Integrable (fun z : ℝ => (((((-37131713/39580476:ℝ) * z^0) + (24245/8617:ℝ) * z^1) + (-10452/3509:ℝ) * z^2) + (4571/3476:ℝ) * z^3) + (-650/2549:ℝ) * z^4) μ := j4.add ((int_pow μ hd (by norm_num : 4 ≤ 5)).const_mul _)
  have j6 : Integrable (fun z : ℝ => ((((((-37131713/39580476:ℝ) * z^0) + (24245/8617:ℝ) * z^1) + (-10452/3509:ℝ) * z^2) + (4571/3476:ℝ) * z^3) + (-650/2549:ℝ) * z^4) + (167/9287:ℝ) * z^5) μ := j5.add ((int_pow μ hd (by norm_num : 5 ≤ 5)).const_mul _)
  have j7 : Integrable (fun z : ℝ => (((((((-37131713/39580476:ℝ) * z^0) + (24245/8617:ℝ) * z^1) + (-10452/3509:ℝ) * z^2) + (4571/3476:ℝ) * z^3) + (-650/2549:ℝ) * z^4) + (167/9287:ℝ) * z^5) + (4804/9657:ℝ) * pp (z - (11/2:ℝ))^4) μ := j6.add ((int_pp μ hd (by norm_num : 4 ≤ 5) (11/2:ℝ)).const_mul _)
  have j8 : Integrable (fun z : ℝ => ((((((((-37131713/39580476:ℝ) * z^0) + (24245/8617:ℝ) * z^1) + (-10452/3509:ℝ) * z^2) + (4571/3476:ℝ) * z^3) + (-650/2549:ℝ) * z^4) + (167/9287:ℝ) * z^5) + (4804/9657:ℝ) * pp (z - (11/2:ℝ))^4) + (67/1853:ℝ) * pp (z - (23/4:ℝ))^4) μ := j7.add ((int_pp μ hd (by norm_num : 4 ≤ 5) (23/4:ℝ)).const_mul _)
  have j9 : Integrable (fun z : ℝ => (((((((((-37131713/39580476:ℝ) * z^0) + (24245/8617:ℝ) * z^1) + (-10452/3509:ℝ) * z^2) + (4571/3476:ℝ) * z^3) + (-650/2549:ℝ) * z^4) + (167/9287:ℝ) * z^5) + (4804/9657:ℝ) * pp (z - (11/2:ℝ))^4) + (67/1853:ℝ) * pp (z - (23/4:ℝ))^4) + (1239/9091:ℝ) * pp (z - (29/4:ℝ))^4) μ := j8.add ((int_pp μ hd (by norm_num : 4 ≤ 5) (29/4:ℝ)).const_mul _)
  have j10 : Integrable (fun z : ℝ => ((((((((((-37131713/39580476:ℝ) * z^0) + (24245/8617:ℝ) * z^1) + (-10452/3509:ℝ) * z^2) + (4571/3476:ℝ) * z^3) + (-650/2549:ℝ) * z^4) + (167/9287:ℝ) * z^5) + (4804/9657:ℝ) * pp (z - (11/2:ℝ))^4) + (67/1853:ℝ) * pp (z - (23/4:ℝ))^4) + (1239/9091:ℝ) * pp (z - (29/4:ℝ))^4) + (2542/9691:ℝ) * pp (z - (15/2:ℝ))^4) μ := j9.add ((int_pp μ hd (by norm_num : 4 ≤ 5) (15/2:ℝ)).const_mul _)
  have j11 : Integrable (fun z : ℝ => (((((((((((-37131713/39580476:ℝ) * z^0) + (24245/8617:ℝ) * z^1) + (-10452/3509:ℝ) * z^2) + (4571/3476:ℝ) * z^3) + (-650/2549:ℝ) * z^4) + (167/9287:ℝ) * z^5) + (4804/9657:ℝ) * pp (z - (11/2:ℝ))^4) + (67/1853:ℝ) * pp (z - (23/4:ℝ))^4) + (1239/9091:ℝ) * pp (z - (29/4:ℝ))^4) + (2542/9691:ℝ) * pp (z - (15/2:ℝ))^4) + (-416/6137:ℝ) * pp (z - (4:ℝ))^5) μ := j10.add ((int_pp μ hd le_rfl (4:ℝ)).const_mul _)
  have key : ∫ z, Psi z ∂μ ≤ 0 := integral_nonpos psi_nopos
  unfold Psi at key
  rw [integral_add j10 ((int_pp μ hd le_rfl (4:ℝ)).const_mul _), integral_add j9 ((int_pp μ hd (by norm_num : 4 ≤ 5) (15/2:ℝ)).const_mul _), integral_add j8 ((int_pp μ hd (by norm_num : 4 ≤ 5) (29/4:ℝ)).const_mul _), integral_add j7 ((int_pp μ hd (by norm_num : 4 ≤ 5) (23/4:ℝ)).const_mul _), integral_add j6 ((int_pp μ hd (by norm_num : 4 ≤ 5) (11/2:ℝ)).const_mul _), integral_add j5 ((int_pow μ hd (by norm_num : 5 ≤ 5)).const_mul _), integral_add j4 ((int_pow μ hd (by norm_num : 4 ≤ 5)).const_mul _), integral_add j3 ((int_pow μ hd (by norm_num : 3 ≤ 5)).const_mul _), integral_add j2 ((int_pow μ hd (by norm_num : 2 ≤ 5)).const_mul _), integral_add j1 ((int_pow μ hd (by norm_num : 1 ≤ 5)).const_mul _)] at key
  simp only [integral_const_mul] at key
  have a_17 := hlow (11/2:ℝ)
  rw [show AX (11/2:ℝ) = (30289/1600:ℝ) by unfold AX pp; norm_num [max_def]] at a_17
  have a_19 := hlow (23/4:ℝ)
  rw [show AX (23/4:ℝ) = (351249/25600:ℝ) by unfold AX pp; norm_num [max_def]] at a_19
  have a_21 := hlow (29/4:ℝ)
  rw [show AX (29/4:ℝ) = (1241/1280:ℝ) by unfold AX pp; norm_num [max_def]] at a_21
  have a_23 := hlow (15/2:ℝ)
  rw [show AX (15/2:ℝ) = (41/80:ℝ) by unfold AX pp; norm_num [max_def]] at a_23
  have b_25 := hup (4:ℝ)
  rw [show SY (4:ℝ) = (1918011/4510:ℝ) by unfold SY pp; norm_num [max_def]] at b_25
  rw [hm0, hm1, hm2, hm3, hm4, hm5] at key
  linarith

#print axioms no_existe_Z

end SepNConvexo.ContraejemploN6
