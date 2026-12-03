/-
Proyecto 11 — Conjetura de Liang–Xia–Zou (Insurance Math. Econom. 119, 2024; arXiv:2405.06235,
Sección 3): en el juego de reaseguro de dos capas, el bienestar de equilibrio de cada reasegurador
decrece cuando aumenta cualquiera de los dos grados de competencia λ₁, λ₂.

Notación (σ = 1; el factor σ²(T − t) > 0 no cambia signos). Para el reasegurador i, con
a = δ₀ (aversión de la aseguradora), d = δᵢ, k = el grado de competencia que aparece en su problema
(el paper escribe λⱼ) y x = θⱼ la prima del competidor:
  * `tasa a d k t x`: integrando de fᵢ cuando i cobra t (ec. (3.7) con las pᵢ de (3.2)–(3.3));
  * `phi a d k x`: la mejor respuesta φᵢ(x) del paper (ec. (3.5));
  * `m a d k x = −a² d x² / (2 (a(1+k) + 2x)(a d (1+k) + 2(a+d)x))`: el mínimo de la tasa.
Con V*ᵢ = −(1/δᵢ) exp(−δᵢ y + f*ᵢ) y f*ᵢ = σ²(T−t)·m(θ*ⱼ), "el bienestar decrece" ⇔ f*ᵢ crece.

Se certifica:
 * `tasa_sub_m`, `tasa_ge_m`, `tasa_phi`: φ es el minimizador global y el mínimo vale m
   (con esto se corrige la fórmula (4.1) del paper: ver TEOREMA.md).
 * Monotonías: φ crece en x, decrece en k, φ(x)/x decrece; m crece en k y decrece en x.
 * `equilibrio_decrece`: si (θ_A, θ_B) y (θ'_A, θ'_B) son equilibrios (puntos fijos de las mejores
   respuestas) con k_B < k'_B, entonces θ'_A < θ_A y θ'_B < θ_B.
 * `bienestar_decrece`: en ese caso m_A y m_B crecen estrictamente: los dos reaseguradores
   empeoran. Por simetría A ↔ B esto cubre ∂/∂λ₁ y ∂/∂λ₂ para los dos reaseguradores.
Fuera de Lean: el modelo, las HJB y la verificación (Teoremas 3.1–3.2 del paper) que dan la tasa.
-/
import Mathlib

namespace Reaseguro

/-- Numerador y denominador de la mejor respuesta φ (ec. (3.5) del paper). -/
def Nu (a d k x : ℝ) : ℝ := (a + 2*d)*x^2 + (1 + k)*a*d*x
def De (a d k x : ℝ) : ℝ := 2*x^2 + ((1 + 2*k)*a + 2*k*d)*x + k*(1 + k)*a*d

noncomputable def phi (a d k x : ℝ) : ℝ := Nu a d k x / De a d k x

/-- Integrando de fᵢ (σ = 1) cuando el reasegurador cobra t y el competidor x. -/
noncomputable def tasa (a d k t x : ℝ) : ℝ :=
  -d * (t * (a*x/(a*t + a*x + 2*t*x))^2 - k*x*(a*t/(a*t + a*x + 2*t*x))^2)
    + 1/2 * d^2 * (a*x/(a*t + a*x + 2*t*x) - k*(a*t/(a*t + a*x + 2*t*x)))^2

def Bf (a k x : ℝ) : ℝ := a*(1 + k) + 2*x
def Cf (a d k x : ℝ) : ℝ := a*d*(1 + k) + 2*(a + d)*x

/-- Mínimo de la tasa. -/
noncomputable def m (a d k x : ℝ) : ℝ := -(a^2*d*x^2) / (2 * Bf a k x * Cf a d k x)

section
variable {a d k x t h : ℝ}

lemma De_pos (ha : 0 < a) (hd : 0 < d) (hk : 0 < k) (hx : 0 < x) : 0 < De a d k x := by
  unfold De; positivity
lemma Nu_pos (ha : 0 < a) (hd : 0 < d) (hk : 0 < k) (hx : 0 < x) : 0 < Nu a d k x := by
  unfold Nu; positivity
lemma phi_pos (ha : 0 < a) (hd : 0 < d) (hk : 0 < k) (hx : 0 < x) : 0 < phi a d k x :=
  div_pos (Nu_pos ha hd hk hx) (De_pos ha hd hk hx)

/-! ### φ es el minimizador global y el mínimo es m -/

theorem tasa_sub_m (ha : 0 < a) (hd : 0 < d) (hk : 0 < k) (hx : 0 < x) (ht : 0 < t) :
    tasa a d k t x - m a d k x =
      a^2 * d * (t * De a d k x - Nu a d k x)^2 /
        (2 * Bf a k x * (a*t + a*x + 2*t*x)^2 * Cf a d k x) := by
  have hD : 0 < a*t + a*x + 2*t*x := by positivity
  have hB : 0 < Bf a k x := by unfold Bf; positivity
  have hC : 0 < Cf a d k x := by unfold Cf; positivity
  unfold tasa m Bf Cf De Nu
  field_simp
  ring

theorem tasa_ge_m (ha : 0 < a) (hd : 0 < d) (hk : 0 < k) (hx : 0 < x) (ht : 0 < t) :
    m a d k x ≤ tasa a d k t x := by
  have h := tasa_sub_m ha hd hk hx ht
  have hB : 0 < Bf a k x := by unfold Bf; positivity
  have hC : 0 < Cf a d k x := by unfold Cf; positivity
  have : 0 ≤ a^2 * d * (t * De a d k x - Nu a d k x)^2 /
        (2 * Bf a k x * (a*t + a*x + 2*t*x)^2 * Cf a d k x) := by positivity
  linarith

theorem tasa_phi (ha : 0 < a) (hd : 0 < d) (hk : 0 < k) (hx : 0 < x) :
    tasa a d k (phi a d k x) x = m a d k x := by
  have h := tasa_sub_m ha hd hk hx (phi_pos ha hd hk hx)
  have hz : phi a d k x * De a d k x - Nu a d k x = 0 := by
    unfold phi; rw [div_mul_cancel₀ _ (De_pos ha hd hk hx).ne']; ring
  rw [hz] at h
  simp at h
  linarith

/-- φ es el único minimizador: si t > 0 alcanza el mínimo, t = φ(x). -/
theorem minimizador_unico (ha : 0 < a) (hd : 0 < d) (hk : 0 < k) (hx : 0 < x) (ht : 0 < t)
    (hmin : tasa a d k t x = m a d k x) : t = phi a d k x := by
  have h := tasa_sub_m ha hd hk hx ht
  rw [hmin, sub_self] at h
  have hB : 0 < Bf a k x := by unfold Bf; positivity
  have hC : 0 < Cf a d k x := by unfold Cf; positivity
  have hD : 0 < a*t + a*x + 2*t*x := by positivity
  have hden : (2 * Bf a k x * (a*t + a*x + 2*t*x)^2 * Cf a d k x) ≠ 0 := by positivity
  have h2 := h.symm
  rw [div_eq_zero_iff] at h2
  rcases h2 with h2 | h2
  · have : (t * De a d k x - Nu a d k x)^2 = 0 := by
      have ha2 : a^2 * d ≠ 0 := by positivity
      exact (mul_eq_zero.mp h2).resolve_left ha2
    have : t * De a d k x - Nu a d k x = 0 := by simpa using this
    unfold phi; rw [eq_div_iff (De_pos ha hd hk hx).ne']; linarith
  · exact absurd h2 hden

/-! ### Monotonías de φ -/

theorem phi_strictMono_x (ha : 0 < a) (hd : 0 < d) (hk : 0 < k) (hx : 0 < x) (hh : 0 < h) :
    phi a d k x < phi a d k (x + h) := by
  have e : phi a d k (x + h) - phi a d k x = h * (a^2*d^2*k^3 + 2*a^2*d^2*k^2 + a^2*d^2*k
      + a^2*d*h*k^2 + a^2*d*h*k + 2*a^2*d*k^2*x + 2*a^2*d*k*x + 2*a^2*h*k*x + a^2*h*x
      + 2*a^2*k*x^2 + a^2*x^2 + 2*a*d^2*h*k^2 + 2*a*d^2*h*k + 4*a*d^2*k^2*x + 4*a*d^2*k*x
      + 4*a*d*h*k*x + 4*a*d*k*x^2 + 4*d^2*h*k*x + 4*d^2*k*x^2)
      / (De a d k x * De a d k (x + h)) := by
    have h1 := De_pos ha hd hk hx
    have h2 := De_pos ha hd hk (by linarith : 0 < x + h)
    unfold phi
    rw [div_sub_div _ _ h2.ne' h1.ne', div_eq_div_iff (by positivity) (by positivity)]
    unfold Nu De; ring
  have : 0 < h * (a^2*d^2*k^3 + 2*a^2*d^2*k^2 + a^2*d^2*k
      + a^2*d*h*k^2 + a^2*d*h*k + 2*a^2*d*k^2*x + 2*a^2*d*k*x + 2*a^2*h*k*x + a^2*h*x
      + 2*a^2*k*x^2 + a^2*x^2 + 2*a*d^2*h*k^2 + 2*a*d^2*h*k + 4*a*d^2*k^2*x + 4*a*d^2*k*x
      + 4*a*d*h*k*x + 4*a*d*k*x^2 + 4*d^2*h*k*x + 4*d^2*k*x^2)
      / (De a d k x * De a d k (x + h)) := by
    have h1 := De_pos ha hd hk hx
    have h2 := De_pos ha hd hk (by linarith : 0 < x + h)
    positivity
  linarith

theorem phi_strictAnti_k (ha : 0 < a) (hd : 0 < d) (hk : 0 < k) (hx : 0 < x) (hh : 0 < h) :
    phi a d (k + h) x < phi a d k x := by
  have h1 := De_pos ha hd hk hx
  have h2 := De_pos ha hd (by linarith : 0 < k + h) hx
  have e : phi a d k x - phi a d (k + h) x = h * x * (a^2*d^2*h*k + a^2*d^2*h + a^2*d^2*k^2
      + 2*a^2*d^2*k + a^2*d^2 + a^2*d*h*x + 2*a^2*d*k*x + 2*a^2*d*x + 2*a^2*x^2 + 2*a*d^2*h*x
      + 4*a*d^2*k*x + 4*a*d^2*x + 4*a*d*x^2 + 4*d^2*x^2) / (De a d k x * De a d (k + h) x) := by
    unfold phi
    rw [div_sub_div _ _ h1.ne' h2.ne', div_eq_div_iff (by positivity) (by positivity)]
    unfold Nu De; ring
  have : 0 < h * x * (a^2*d^2*h*k + a^2*d^2*h + a^2*d^2*k^2
      + 2*a^2*d^2*k + a^2*d^2 + a^2*d*h*x + 2*a^2*d*k*x + 2*a^2*d*x + 2*a^2*x^2 + 2*a*d^2*h*x
      + 4*a*d^2*k*x + 4*a*d^2*x + 4*a*d*x^2 + 4*d^2*x^2) / (De a d k x * De a d (k + h) x) := by
    positivity
  linarith

theorem phi_div_strictAnti (ha : 0 < a) (hd : 0 < d) (hk : 0 < k) (hx : 0 < x) (hh : 0 < h) :
    phi a d k (x + h) / (x + h) < phi a d k x / x := by
  have h1 := De_pos ha hd hk hx
  have h2 := De_pos ha hd hk (by linarith : 0 < x + h)
  have hxh : 0 < x + h := by linarith
  have e : phi a d k x / x - phi a d k (x + h) / (x + h) = h * (a^2*d*k^2 + 2*a^2*d*k + a^2*d
      + 2*a*d*h*k + 2*a*d*h + 4*a*d*k*x + 4*a*d*x + 2*a*h*x + 2*a*x^2 + 4*d*h*x + 4*d*x^2)
      / (De a d k x * De a d k (x + h)) := by
    unfold phi
    rw [div_div, div_div, div_sub_div _ _ (by positivity) (by positivity),
      div_eq_div_iff (by positivity) (by positivity)]
    unfold Nu De; ring
  have : 0 < h * (a^2*d*k^2 + 2*a^2*d*k + a^2*d
      + 2*a*d*h*k + 2*a*d*h + 4*a*d*k*x + 4*a*d*x + 2*a*h*x + 2*a*x^2 + 4*d*h*x + 4*d*x^2)
      / (De a d k x * De a d k (x + h)) := by positivity
  linarith

/-! ### Monotonías de m -/

theorem m_strictMono_k (ha : 0 < a) (hd : 0 < d) (hk : 0 < k) (hx : 0 < x) (hh : 0 < h) :
    m a d k x < m a d (k + h) x := by
  have e : m a d (k + h) x - m a d k x = a^3*d*h*x^2*(a*d*h + 2*a*d*k + 2*a*d + 2*a*x + 4*d*x)
      / (2 * Bf a k x * Cf a d k x * Bf a (k + h) x * Cf a d (k + h) x) := by
    unfold m Bf Cf
    rw [div_sub_div _ _ (by positivity) (by positivity),
      div_eq_div_iff (by positivity) (by positivity)]
    ring
  have : 0 < a^3*d*h*x^2*(a*d*h + 2*a*d*k + 2*a*d + 2*a*x + 4*d*x)
      / (2 * Bf a k x * Cf a d k x * Bf a (k + h) x * Cf a d (k + h) x) := by
    unfold Bf Cf; positivity
  linarith

theorem m_strictAnti_x (ha : 0 < a) (hd : 0 < d) (hk : 0 < k) (hx : 0 < x) (hh : 0 < h) :
    m a d k (x + h) < m a d k x := by
  have e : m a d k x - m a d k (x + h) = a^3*d*h*(k + 1)*(a*d*h*k + a*d*h + 2*a*d*k*x + 2*a*d*x
      + 2*a*h*x + 2*a*x^2 + 4*d*h*x + 4*d*x^2)
      / (2 * Bf a k x * Cf a d k x * Bf a k (x + h) * Cf a d k (x + h)) := by
    unfold m Bf Cf
    rw [div_sub_div _ _ (by positivity) (by positivity),
      div_eq_div_iff (by positivity) (by positivity)]
    ring
  have : 0 < a^3*d*h*(k + 1)*(a*d*h*k + a*d*h + 2*a*d*k*x + 2*a*d*x
      + 2*a*h*x + 2*a*x^2 + 4*d*h*x + 4*d*x^2)
      / (2 * Bf a k x * Cf a d k x * Bf a k (x + h) * Cf a d k (x + h)) := by
    unfold Bf Cf; positivity
  linarith

/-- Versiones con dos puntos cualesquiera. -/
lemma phi_lt_of_lt_x (ha : 0 < a) (hd : 0 < d) (hk : 0 < k) {x y : ℝ} (hx : 0 < x) (hxy : x < y) :
    phi a d k x < phi a d k y := by
  have := phi_strictMono_x ha hd hk hx (sub_pos.mpr hxy); simpa using this
lemma phi_lt_of_lt_k (ha : 0 < a) (hd : 0 < d) {k k' : ℝ} (hk : 0 < k) (hkk : k < k')
    (hx : 0 < x) : phi a d k' x < phi a d k x := by
  have := phi_strictAnti_k ha hd hk hx (sub_pos.mpr hkk); simpa using this
lemma phi_div_le (ha : 0 < a) (hd : 0 < d) (hk : 0 < k) {x y : ℝ} (hx : 0 < x) (hxy : x ≤ y) :
    phi a d k y / y ≤ phi a d k x / x := by
  rcases hxy.lt_or_eq with h | h
  · have := phi_div_strictAnti ha hd hk hx (sub_pos.mpr h); simp at this; exact this.le
  · rw [h]
lemma m_lt_of_lt_k (ha : 0 < a) (hd : 0 < d) {k k' : ℝ} (hk : 0 < k) (hkk : k < k')
    (hx : 0 < x) : m a d k x < m a d k' x := by
  have := m_strictMono_k ha hd hk hx (sub_pos.mpr hkk); simpa using this
lemma m_lt_of_lt_x (ha : 0 < a) (hd : 0 < d) (hk : 0 < k) {x y : ℝ} (hx : 0 < x) (hxy : x < y) :
    m a d k y < m a d k x := by
  have := m_strictAnti_x ha hd hk hx (sub_pos.mpr hxy); simpa using this

end

/-! ### Estática comparativa del equilibrio -/

/-- (θ_A, θ_B) es un equilibrio de Nash de primas: cada uno es mejor respuesta al otro. -/
def EsEq (a dA dB kA kB θA θB : ℝ) : Prop :=
  0 < θA ∧ 0 < θB ∧ θA = phi a dA kA θB ∧ θB = phi a dB kB θA

/-- Si sube el parámetro de competencia k_B (manteniendo k_A), bajan las dos primas de equilibrio. -/
theorem equilibrio_decrece {a dA dB kA kB kB' θA θB θA' θB' : ℝ}
    (ha : 0 < a) (hdA : 0 < dA) (hdB : 0 < dB) (hkA : 0 < kA) (hkB : 0 < kB) (hk : kB < kB')
    (he : EsEq a dA dB kA kB θA θB) (he' : EsEq a dA dB kA kB' θA' θB') :
    θA' < θA ∧ θB' < θB := by
  obtain ⟨pA, pB, eA, eB⟩ := he
  obtain ⟨pA', pB', eA', eB'⟩ := he'
  have hkB' : 0 < kB' := hkB.trans hk
  -- ψ(t) = φ_A(φ_B(t; kB)) y ψ'(t) = φ_A(φ_B(t; kB')); ψ' < ψ y ψ(t)/t decrece.
  have hA : θA' < θA := by
    by_contra hc
    rw [not_lt] at hc
    -- θA ≤ θA'
    have q1 : phi a dB kB' θA' < phi a dB kB θA' := phi_lt_of_lt_k ha hdB hkB hk pA'
    have q2 : phi a dA kA (phi a dB kB' θA') < phi a dA kA (phi a dB kB θA') :=
      phi_lt_of_lt_x ha hdA hkA (phi_pos ha hdB hkB' pA') q1
    -- ψ(θA')/θA' ≤ ψ(θA)/θA = 1
    have r1 : phi a dB kB θA' / θA' ≤ phi a dB kB θA / θA := phi_div_le ha hdB hkB pA hc
    have mono : phi a dB kB θA ≤ phi a dB kB θA' := by
      rcases hc.lt_or_eq with h | h
      · exact (phi_lt_of_lt_x ha hdB hkB pA h).le
      · rw [h]
    have r2 : phi a dA kA (phi a dB kB θA') / phi a dB kB θA'
        ≤ phi a dA kA (phi a dB kB θA) / phi a dB kB θA :=
      phi_div_le ha hdA hkA (phi_pos ha hdB hkB pA) mono
    have pos1 := phi_pos ha hdB hkB pA
    have pos2 := phi_pos ha hdB hkB pA'
    have pos3 := phi_pos ha hdA hkA pos2
    -- ψ(θA') / θA' = r2-lado-izq · r1-lado-izq ≤ … = ψ(θA)/θA = 1
    have key : phi a dA kA (phi a dB kB θA') / θA' ≤ phi a dA kA (phi a dB kB θA) / θA := by
      have e1 : phi a dA kA (phi a dB kB θA') / θA'
          = (phi a dA kA (phi a dB kB θA') / phi a dB kB θA') * (phi a dB kB θA' / θA') := by
        field_simp
      have e2 : phi a dA kA (phi a dB kB θA) / θA
          = (phi a dA kA (phi a dB kB θA) / phi a dB kB θA) * (phi a dB kB θA / θA) := by
        field_simp
      rw [e1, e2]
      exact mul_le_mul r2 r1 (div_pos pos2 pA').le (div_pos (phi_pos ha hdA hkA pos1) pos1).le
    have one : phi a dA kA (phi a dB kB θA) / θA = 1 := by
      rw [← eB, ← eA]; exact div_self pA.ne'
    have one' : phi a dA kA (phi a dB kB' θA') / θA' = 1 := by
      rw [← eB', ← eA']; exact div_self pA'.ne'
    have : phi a dA kA (phi a dB kB' θA') / θA' < phi a dA kA (phi a dB kB θA') / θA' :=
      div_lt_div_of_pos_right q2 pA'
    linarith
  refine ⟨hA, ?_⟩
  -- θB' = φ_B(θA'; kB') < φ_B(θA'; kB) < φ_B(θA; kB) = θB
  rw [eB, eB']
  calc phi a dB kB' θA' < phi a dB kB θA' := phi_lt_of_lt_k ha hdB hkB hk pA'
    _ < phi a dB kB θA := phi_lt_of_lt_x ha hdB hkB pA' hA

/-- **Conjetura de Liang–Xia–Zou (Sección 3), con la fórmula corregida de f*ᵢ.**
Si sube k_B, los dos reaseguradores quedan estrictamente peor:
f*_A = m(θ_B; k_A) y f*_B = m(θ_A; k_B) crecen estrictamente. -/
theorem bienestar_decrece {a dA dB kA kB kB' θA θB θA' θB' : ℝ}
    (ha : 0 < a) (hdA : 0 < dA) (hdB : 0 < dB) (hkA : 0 < kA) (hkB : 0 < kB) (hk : kB < kB')
    (he : EsEq a dA dB kA kB θA θB) (he' : EsEq a dA dB kA kB' θA' θB') :
    m a dA kA θB < m a dA kA θB' ∧ m a dB kB θA < m a dB kB' θA' := by
  obtain ⟨hA, hB⟩ := equilibrio_decrece ha hdA hdB hkA hkB hk he he'
  have pA' := he'.1
  have pB' := he'.2.1
  refine ⟨m_lt_of_lt_x ha hdA hkA pB' hB, ?_⟩
  calc m a dB kB θA < m a dB kB θA' := m_lt_of_lt_x ha hdB hkB pA' hA
    _ < m a dB kB' θA' := m_lt_of_lt_k ha hdB hkB hk pA'

end Reaseguro

#print axioms Reaseguro.bienestar_decrece
#print axioms Reaseguro.tasa_phi
#print axioms Reaseguro.minimizador_unico
