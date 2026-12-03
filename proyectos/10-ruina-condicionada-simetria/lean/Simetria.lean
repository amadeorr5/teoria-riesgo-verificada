/-
Proyecto 10 — Conjetura 2.9 de Lorek–Markowski (Methodol. Comput. Appl. Probab. 27(3), 2025;
arXiv:1812.00687): en la ruina del jugador en {0,…,N} con q(i)/p(i) = r constante, la ley de
la duración condicionada a ganar, W_{0:i:N}, no cambia al intercambiar p con q.

Modelo. `w N p q n i` = P_i(T = n, X_T = N): probabilidad de que la cadena que arranca en i
llegue a N por primera vez en el paso n sin haber tocado 0 antes. Se define por análisis del
primer paso (la recursión estándar de la cadena absorbida):
  w 0 i = [i = N],
  w (n+1) i = p(i) w n (i+1) + q(i) w n (i−1) + (1 − p(i) − q(i)) w n i   si 1 ≤ i < N,
  w (n+1) i = 0                                                          si i = 0 o i = N.
La ley de W_{0:i:N} es n ↦ w n i / ρ(i), con ρ(i) = Σ_n w n i = P_i(τ_N < τ_0).

Se certifica:
 * `escala`: si q(i) = r p(i) para 1 ≤ i < N, entonces r^i · w'(n,i) = r^N · w(n,i)
   (w' es la misma cantidad con p y q intercambiados), para todo n y todo i ≤ N.
   No hace falta r ≠ 0 ni p + q ≤ 1: es una identidad algebraica.
 * `ley_condicional_simetrica`: con r > 0, w'(n,i)/ρ'(i) = w(n,i)/ρ(i) para todo n:
   la ley de W_{0:i:N} es simétrica en p y q (Conjetura 2.9).
 * `escala_perder`, `ley_perder_simetrica`: lo mismo para la duración condicionada a perder
   B_{0:i:N}, con factor r^(−i): r^i · v'(n,i) = v(n,i).
 * `nucleo_h_transformada`: la identidad de núcleos de la transformada h de Doob,
   p(i) ρ(i+1)/ρ(i) = q(i) ρ'(i+1)/ρ'(i) y q(i) ρ(i−1)/ρ(i) = p(i) ρ'(i−1)/ρ'(i),
   con ρ(i) = (1 − r^i)/(1 − r^N) (r ≠ 1): las dos cadenas condicionadas son la misma.
Fuera de Lean queda la identificación de la recursión con la ley de la cadena de Markov
(análisis del primer paso) y la fórmula clásica de ρ.
-/
import Mathlib

namespace RuinaCond

/-- w N p q n i = P_i(T = n, X_T = N), por análisis del primer paso. -/
noncomputable def w (N : ℕ) (p q : ℕ → ℝ) : ℕ → ℕ → ℝ
  | 0, i => if i = N then 1 else 0
  | n + 1, i =>
      if 1 ≤ i ∧ i < N then
        p i * w N p q n (i + 1) + q i * w N p q n (i - 1) + (1 - p i - q i) * w N p q n i
      else 0

/-- Identidad clave: intercambiar p y q multiplica la probabilidad de cada trayectoria ganadora
de largo n por r^(N−i). -/
theorem escala (N : ℕ) (p q : ℕ → ℝ) (r : ℝ) (hr : ∀ i, 1 ≤ i → i < N → q i = r * p i) :
    ∀ n i, i ≤ N → r ^ i * w N q p n i = r ^ N * w N p q n i := by
  intro n
  induction n with
  | zero =>
    intro i hi
    by_cases h : i = N
    · subst h; simp [w]
    · simp [w, h]
  | succ n ih =>
    intro i hi
    by_cases h : 1 ≤ i ∧ i < N
    · obtain ⟨h1, h2⟩ := h
      simp only [w, h1, h2, and_self, ite_true]
      have a1 := ih (i + 1) (by omega)
      have a2 := ih (i - 1) (by omega)
      have a3 := ih i hi
      have hq := hr i h1 h2
      have hi' : r ^ i = r * r ^ (i - 1) := by
        rw [← pow_succ']; congr 1; omega
      have e1 : r ^ i * (q i * w N q p n (i + 1)) = p i * (r ^ (i + 1) * w N q p n (i + 1)) := by
        rw [hq, pow_succ]; ring
      have e2 : r ^ i * (p i * w N q p n (i - 1)) = q i * (r ^ (i - 1) * w N q p n (i - 1)) := by
        rw [hq, hi']; ring
      have e3 : r ^ i * ((1 - q i - p i) * w N q p n i) = (1 - p i - q i) * (r ^ i * w N q p n i) := by
        ring
      calc r ^ i * (q i * w N q p n (i + 1) + p i * w N q p n (i - 1) + (1 - q i - p i) * w N q p n i)
          = r ^ i * (q i * w N q p n (i + 1)) + r ^ i * (p i * w N q p n (i - 1))
            + r ^ i * ((1 - q i - p i) * w N q p n i) := by ring
        _ = p i * (r ^ (i + 1) * w N q p n (i + 1)) + q i * (r ^ (i - 1) * w N q p n (i - 1))
            + (1 - p i - q i) * (r ^ i * w N q p n i) := by rw [e1, e2, e3]
        _ = r ^ N * (p i * w N p q n (i + 1) + q i * w N p q n (i - 1)
            + (1 - p i - q i) * w N p q n i) := by rw [a1, a2, a3]; ring
    · simp only [w, h, ite_false, mul_zero]

/-- Probabilidad de ganar: ρ(i) = Σ_n P_i(T = n, X_T = N). -/
noncomputable def rho (N : ℕ) (p q : ℕ → ℝ) (i : ℕ) : ℝ := ∑' n, w N p q n i

/-- Salvedad: `rho` es un `tsum` sin hipótesis de sumabilidad ni de positividad. Para una cadena
genuina (p, q ≥ 0, p + q ≤ 1) w(·, i) ≥ 0 es sumable y ρ(i) ∈ (0, 1] si 1 ≤ i ≤ N; eso queda fuera de
Lean. Si w no fuera sumable, los dos lados valdrían 0.

**Conjetura 2.9 (Lorek–Markowski).** Con q(i) = r p(i), r > 0, la ley de la duración
condicionada a ganar es la misma para (p, q) y para (q, p): para todo n,
P'(W = n) = P(W = n). -/
theorem ley_condicional_simetrica (N : ℕ) (p q : ℕ → ℝ) (r : ℝ) (hr0 : 0 < r)
    (hr : ∀ i, 1 ≤ i → i < N → q i = r * p i) (i : ℕ) (hi : i ≤ N) (n : ℕ) :
    w N q p n i / rho N q p i = w N p q n i / rho N p q i := by
  have hc : ∀ m, w N q p m i = (r ^ N / r ^ i) * w N p q m i := by
    intro m
    have := escala N p q r hr m i hi
    have hri : r ^ i ≠ 0 := pow_ne_zero _ hr0.ne'
    field_simp
    linarith [this]
  have hcne : r ^ N / r ^ i ≠ 0 := div_ne_zero (pow_ne_zero _ hr0.ne') (pow_ne_zero _ hr0.ne')
  have hrho : rho N q p i = (r ^ N / r ^ i) * rho N p q i := by
    unfold rho; simp_rw [hc]; exact tsum_mul_left
  rw [hrho, hc n, mul_div_mul_left _ _ hcne]

/-- v N p q n i = P_i(T = n, X_T = 0): perder exactamente en el paso n. -/
noncomputable def v (N : ℕ) (p q : ℕ → ℝ) : ℕ → ℕ → ℝ
  | 0, i => if i = 0 then 1 else 0
  | n + 1, i =>
      if 1 ≤ i ∧ i < N then
        p i * v N p q n (i + 1) + q i * v N p q n (i - 1) + (1 - p i - q i) * v N p q n i
      else 0

/-- Para perder, el factor es r^(−i): r^i · v'(n,i) = v(n,i). -/
theorem escala_perder (N : ℕ) (p q : ℕ → ℝ) (r : ℝ) (hr : ∀ i, 1 ≤ i → i < N → q i = r * p i) :
    ∀ n i, r ^ i * v N q p n i = v N p q n i := by
  intro n
  induction n with
  | zero =>
    intro i
    by_cases h : i = 0
    · subst h; simp [v]
    · simp [v, h]
  | succ n ih =>
    intro i
    by_cases h : 1 ≤ i ∧ i < N
    · obtain ⟨h1, h2⟩ := h
      simp only [v, h1, h2, and_self, ite_true]
      have a1 := ih (i + 1)
      have a2 := ih (i - 1)
      have a3 := ih i
      have hq := hr i h1 h2
      have hi' : r ^ i = r * r ^ (i - 1) := by
        rw [← pow_succ']; congr 1; omega
      rw [← a1, ← a2, ← a3, hq, pow_succ, hi']
      ring
    · simp only [v, h, ite_false, mul_zero]

/-- La ley de la duración condicionada a perder, B_{0:i:N}, también es simétrica. -/
theorem ley_perder_simetrica (N : ℕ) (p q : ℕ → ℝ) (r : ℝ) (hr0 : 0 < r)
    (hr : ∀ i, 1 ≤ i → i < N → q i = r * p i) (i n : ℕ) :
    v N q p n i / (∑' m, v N q p m i) = v N p q n i / (∑' m, v N p q m i) := by
  have hc : ∀ m, v N q p m i = (r ^ i)⁻¹ * v N p q m i := by
    intro m
    have := escala_perder N p q r hr m i
    have hri : r ^ i ≠ 0 := pow_ne_zero _ hr0.ne'
    rw [← this, ← mul_assoc, inv_mul_cancel₀ hri, one_mul]
  have hcne : (r ^ i)⁻¹ ≠ 0 := inv_ne_zero (pow_ne_zero _ hr0.ne')
  simp_rw [hc]
  rw [tsum_mul_left, mul_div_mul_left _ _ hcne]

/-! ### La transformada h de Doob: las dos cadenas condicionadas coinciden -/

/-- Probabilidad clásica de ganar con cociente r ≠ 1. Salvedad: en este archivo no se prueba que
coincida con `rho` (= Σ' w); es la fórmula clásica, que se toma de la literatura. -/
noncomputable def rhoF (N : ℕ) (r : ℝ) (i : ℕ) : ℝ := (1 - r ^ i) / (1 - r ^ N)

/-- ρ' = ρ con r ↦ 1/r cumple ρ'(i) r^i = ρ(i) r^N. -/
lemma rhoF_inv (N : ℕ) (r : ℝ) (hr0 : 0 < r) (hr1 : r ≠ 1) (hN : 1 ≤ N) (i : ℕ) :
    rhoF N r⁻¹ i * r ^ i = rhoF N r i * r ^ N := by
  unfold rhoF
  have hrN : r ^ N ≠ 1 := by
    intro h; exact hr1 ((pow_eq_one_iff_of_nonneg hr0.le (by omega)).mp h)
  have h1 : 1 - r ^ N ≠ 0 := sub_ne_zero.mpr (Ne.symm hrN)
  have h2 : 1 - (r⁻¹) ^ N ≠ 0 := by
    rw [inv_pow]; intro h
    have : (r ^ N)⁻¹ = 1 := by linarith
    exact hrN (inv_eq_one.mp this)
  have hrpos : r ^ N ≠ 0 := pow_ne_zero _ hr0.ne'
  have hri : r ^ i ≠ 0 := pow_ne_zero _ hr0.ne'
  rw [inv_pow, inv_pow]
  field_simp
  ring

/-- Identidad de núcleos de la transformada h: probabilidades de subir y de bajar de la cadena
condicionada a ganar, para (p, q) y para (q, p). -/
theorem nucleo_h_transformada (N : ℕ) (p q : ℕ → ℝ) (r : ℝ) (hr0 : 0 < r) (hr1 : r ≠ 1)
    (hN : 1 ≤ N) (hr : ∀ i, 1 ≤ i → i < N → q i = r * p i) (i : ℕ) (h1 : 1 ≤ i) (h2 : i < N) :
    q i * rhoF N r⁻¹ (i + 1) / rhoF N r⁻¹ i = p i * rhoF N r (i + 1) / rhoF N r i ∧
    p i * rhoF N r⁻¹ (i - 1) / rhoF N r⁻¹ i = q i * rhoF N r (i - 1) / rhoF N r i := by
  have hq := hr i h1 h2
  have hri : ∀ k, r ^ k ≠ 0 := fun k => pow_ne_zero _ hr0.ne'
  have s : ∀ k, rhoF N r⁻¹ k = rhoF N r k * r ^ N / r ^ k := by
    intro k; rw [← rhoF_inv N r hr0 hr1 hN k]; field_simp [hri k]
  have hi' : r ^ i = r * r ^ (i - 1) := by rw [← pow_succ']; congr 1; omega
  constructor
  · rw [s, s, hq, pow_succ]
    by_cases hz : rhoF N r i = 0
    · simp [hz]
    · field_simp
  · rw [s, s, hq, hi']
    by_cases hz : rhoF N r i = 0
    · simp [hz]
    · field_simp

/-! ### Pruebas de cordura -/

/-- Con N = 2 y arranque en 1: ganar en un paso tiene probabilidad p(1). -/
example (p q : ℕ → ℝ) : w 2 p q 1 1 = p 1 := by simp [w]

/-- Con N = 2, ganar en exactamente dos pasos: quedarse y después subir. -/
example (p q : ℕ → ℝ) : w 2 p q 2 1 = (1 - p 1 - q 1) * p 1 := by simp [w]

/-- Las hipótesis son satisfacibles: p ≡ 1/4, q ≡ 1/2 (r = 2). -/
example : ∀ i, 1 ≤ i → i < 5 → (fun _ => (1/2 : ℝ)) i = 2 * (fun _ => (1/4 : ℝ)) i := by
  intro i _ _; norm_num

end RuinaCond

#print axioms RuinaCond.escala
#print axioms RuinaCond.ley_condicional_simetrica
#print axioms RuinaCond.nucleo_h_transformada
#print axioms RuinaCond.ley_perder_simetrica
