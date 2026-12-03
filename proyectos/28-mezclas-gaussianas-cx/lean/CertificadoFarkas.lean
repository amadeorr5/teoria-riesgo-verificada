/-
Proyecto 28 — Certificado de Farkas exacto: la condición (1.5) de Jourdain–Pagès falla en el ejemplo
racional con λ = 19/10. Ver `../PRUEBA.md` (Proposición 1) y `../PRUEBA_2.md`.

Datos (coordenadas racionales): Σ = diag(1, 1/3), pesos 1/3, Σ_i = λ² v_i v_iᵀ con
v = (1,0), (1/2,1/2), (−1/2,1/2). Como las componentes tienen rango uno, todo acoplamiento gaussiano
es Z_i = λ v_i g_i con (g_i) de correlación R, y (1.5) dice que W R Wᵀ − Σ es semidefinida positiva,
con W = [p_i λ v_i] (matriz 2×3). Probamos que eso no pasa para ninguna matriz de correlación R.

Certificado: Λ = diag(1,3), y = (λ²/6)(1,1,1); diag(y) − WᵀΛW = (361/1800)·v vᵀ con v = (1,−1,1).
Se usa sólo vᵀ R v ≥ 0 (R semidefinida) y las entradas (1,1), (2,2) de W R Wᵀ − Σ.
-/
import Mathlib

namespace JPCertificado

open Matrix

/-- W = [p_i λ v_i] con p_i = 1/3 y λ = 19/10. -/
noncomputable def W : Matrix (Fin 2) (Fin 3) ℝ := !![19/30, 19/60, -19/60; 0, 19/60, 19/60]

/-- Σ = diag(1, 1/3). -/
noncomputable def Sig : Matrix (Fin 2) (Fin 2) ℝ := !![1, 0; 0, 1/3]

/-- Ninguna matriz de correlación R (semidefinida positiva con diagonal 1) cumple W R Wᵀ ⪰ Σ. -/
theorem sin_acoplamiento_gaussiano (R : Matrix (Fin 3) (Fin 3) ℝ) (hR : R.PosSemidef)
    (hd : ∀ i, R i i = 1) : ¬ (W * R * Wᵀ - Sig).PosSemidef := by
  intro hA
  have hsym : Rᵀ = R := hR.1
  have s01 : R 1 0 = R 0 1 := by
    have := congrFun (congrFun hsym 0) 1; simpa [transpose_apply] using this
  have s02 : R 2 0 = R 0 2 := by
    have := congrFun (congrFun hsym 0) 2; simpa [transpose_apply] using this
  have s12 : R 2 1 = R 1 2 := by
    have := congrFun (congrFun hsym 1) 2; simpa [transpose_apply] using this
  have h0 := hd 0
  have h1 := hd 1
  have h2 := hd 2
  have hv := hR.dotProduct_mulVec_nonneg ![1, -1, 1]
  have ha := hA.dotProduct_mulVec_nonneg ![1, 0]
  have hb := hA.dotProduct_mulVec_nonneg ![0, 1]
  simp [dotProduct, mulVec, vecMul, Fin.sum_univ_three, Fin.sum_univ_two, Matrix.mul_apply, W, Sig,
    Matrix.sub_apply, s01, s02, s12, h0, h1, h2] at hv ha hb
  nlinarith [hv, ha, hb]

end JPCertificado
