/-
Proyecto 20 (R19) — variante finita del contraejemplo (TEOREMA.md §4).

Definiciones de Liu–Schied (arXiv:2511.00717v1, §2 y §5):
* ΛVaR^w(X) = inf{x ∈ ℝ : w(X > x) ≤ Λ(x)}, con inf ∅ = +∞. Por eso usamos `EReal`:
  `sInf` de un conjunto vacío de `EReal` es `⊤`, y el de uno no acotado es `⊥`.
* Inf-convolución: (ρ₁ □ ρ₂)(X) = inf{ρ₁(X₁) + ρ₂(X₂) : X₁ + X₂ = X}, que escribimos como
  inf sobre X₁ de ρ₁(X₁) + ρ₂(X − X₁).

Modelo: Ω = Fin 4 (los puntos 1, 2, 3, 4 de TEOREMA §4 son 0, 1, 2, 3), dos agentes
idénticos con la misma Λ y la misma capacidad w.
* Λ = 1/2 en [0,1], 3/10 en [10,11], 1/5 en [100,101] y 1/10 fuera (valores en (0,1)).
* w({0}) = 1/2, w({1}) = 1/5, w({2}) = w({3}) = 3/10, w = 1 en conjuntos de ≥ 2 puntos, w(∅) = 0.

Teorema `no_es_lambdaVaR`: no existen Λ' : ℝ → ℝ (cualquiera) y w' monótona en los conjuntos
tales que ρ □ ρ = Λ'VaR^{w'}. (Ni siquiera hace falta pedir w'(∅) = 0, w'(Ω) = 1 ni Λ' ∈ [0,1].)
-/
import Mathlib

open Finset

namespace LambdaVaRNoMonotona

/-- El espacio de estados. -/
abbrev Ω := Fin 4

/-- ΛVaR^w(X) = inf{x : w(X > x) ≤ Λ(x)}, con valores en `EReal` (inf ∅ = ⊤). -/
noncomputable def lvar (w : Finset Ω → ℝ) (Λ : ℝ → ℝ) (X : Ω → ℝ) : EReal :=
  sInf ((fun x : ℝ => (x : EReal)) '' {x : ℝ | w (univ.filter (fun ω => x < X ω)) ≤ Λ x})

/-- Inf-convolución de dos medidas de riesgo. -/
noncomputable def infconv (ρ₁ ρ₂ : (Ω → ℝ) → EReal) (X : Ω → ℝ) : EReal :=
  sInf {e | ∃ X₁ : Ω → ℝ, e = ρ₁ X₁ + ρ₂ (X - X₁)}

/-- La capacidad multiplicada por 10, con valores naturales para poder chequearla por `decide`. -/
def wn (s : Finset Ω) : ℕ :=
  if 2 ≤ s.card then 10
  else if (0 : Ω) ∈ s then 5
  else if (1 : Ω) ∈ s then 2
  else if (2 : Ω) ∈ s then 3
  else if (3 : Ω) ∈ s then 3
  else 0

/-- `wn / 10` es una capacidad: monótona, nula en ∅ y 1 en Ω. -/
theorem wn_capacidad :
    (∀ s t : Finset Ω, s ⊆ t → wn s ≤ wn t) ∧ wn ∅ = 0 ∧ wn univ = 10 := by
  decide +kernel

/-- La capacidad: w({0}) = 1/2, w({1}) = 1/5, w({2}) = w({3}) = 3/10, w = 1 con ≥ 2 puntos. -/
noncomputable def w (s : Finset Ω) : ℝ := (wn s : ℝ) / 10

theorem w_capacidad :
    (∀ s t : Finset Ω, s ⊆ t → w s ≤ w t) ∧ w ∅ = 0 ∧ w univ = 1 := by
  obtain ⟨h1, h2, h3⟩ := wn_capacidad
  refine ⟨fun s t h => ?_, ?_, ?_⟩
  · unfold w
    have : (wn s : ℝ) ≤ wn t := by exact_mod_cast h1 s t h
    linarith
  · unfold w; rw [h2]; simp
  · unfold w; rw [h3]; norm_num

/-- La función Λ (no monótona). -/
noncomputable def Λ (x : ℝ) : ℝ :=
  if 0 ≤ x ∧ x ≤ 1 then 1 / 2
  else if 10 ≤ x ∧ x ≤ 11 then 3 / 10
  else if 100 ≤ x ∧ x ≤ 101 then 1 / 5
  else 1 / 10

theorem Λ_en_01 (x : ℝ) : 0 < Λ x ∧ Λ x < 1 := by
  unfold Λ; split_ifs <;> norm_num

/-- λ⁻ = inf Λ ≥ 1/10 > 0, como pide la Proposición 8 de Liu–Schied. -/
theorem Λ_ge (x : ℝ) : 1 / 10 ≤ Λ x := by
  unfold Λ; split_ifs <;> norm_num

theorem Λ_le (x : ℝ) : Λ x ≤ 1 / 2 := by
  unfold Λ; split_ifs <;> norm_num

/-- La medida de riesgo de cada agente. -/
noncomputable def ρ : (Ω → ℝ) → EReal := lvar w Λ

/-! ### Lemas sobre Λ y w -/

lemma Λ_ge_half {x : ℝ} (h : 1 / 2 ≤ Λ x) : 0 ≤ x ∧ x ≤ 1 := by
  unfold Λ at h; split_ifs at h with h1 h2 h3 <;> first | exact h1 | norm_num at h

lemma Λ_ge_3_10 {x : ℝ} (h : 3 / 10 ≤ Λ x) : (0 ≤ x ∧ x ≤ 1) ∨ (10 ≤ x ∧ x ≤ 11) := by
  unfold Λ at h; split_ifs at h with h1 h2 h3
  · exact Or.inl h1
  · exact Or.inr h2
  · norm_num at h
  · norm_num at h

lemma Λ_ge_1_5 {x : ℝ} (h : 1 / 5 ≤ Λ x) :
    (0 ≤ x ∧ x ≤ 1) ∨ (10 ≤ x ∧ x ≤ 11) ∨ (100 ≤ x ∧ x ≤ 101) := by
  unfold Λ at h; split_ifs at h with h1 h2 h3
  · exact Or.inl h1
  · exact Or.inr (Or.inl h2)
  · exact Or.inr (Or.inr h3)
  · norm_num at h

/-- Un conjunto aceptable tiene a lo sumo un punto (w = 1 en los demás, y Λ ≤ 1/2). -/
lemma card_le_one_of_acept {T : Finset Ω} {x : ℝ} (h : w T ≤ Λ x) : T.card ≤ 1 := by
  by_contra hc
  have h2 : 2 ≤ T.card := by omega
  have : w T = 1 := by unfold w wn; simp [h2]
  have := Λ_le x
  linarith

lemma eq_singleton_of_card {T : Finset Ω} {a : Ω} (hT : T.card ≤ 1) (ha : a ∈ T) : T = {a} := by
  ext b
  simp only [mem_singleton]
  constructor
  · intro hb; exact Finset.card_le_one.mp hT b hb a ha
  · rintro rfl; exact ha

lemma w0 : w {0} = 1 / 2 := by unfold w; rw [show wn {0} = 5 by decide]; norm_num
lemma w1 : w {1} = 1 / 5 := by unfold w; rw [show wn {1} = 2 by decide]; norm_num
lemma w2 : w {2} = 3 / 10 := by unfold w; rw [show wn {2} = 3 by decide]; norm_num
lemma w3 : w {3} = 3 / 10 := by unfold w; rw [show wn {3} = 3 by decide]; norm_num

/-! ### Lemas generales sobre `lvar` e `infconv` -/

/-- Si `x` es aceptable, ΛVaR ≤ x. -/
lemma lvar_le {w' : Finset Ω → ℝ} {Λ' : ℝ → ℝ} {X : Ω → ℝ} {x : ℝ}
    (h : w' (univ.filter (fun ω => x < X ω)) ≤ Λ' x) : lvar w' Λ' X ≤ (x : EReal) :=
  sInf_le ⟨x, h, rfl⟩

/-- Si todo `x` aceptable es ≥ t, ΛVaR ≥ t. -/
lemma le_lvar {w' : Finset Ω → ℝ} {Λ' : ℝ → ℝ} {X : Ω → ℝ} {t : ℝ}
    (h : ∀ x : ℝ, w' (univ.filter (fun ω => x < X ω)) ≤ Λ' x → t ≤ x) :
    (t : EReal) ≤ lvar w' Λ' X := by
  apply le_sInf
  rintro _ ⟨x, hx, rfl⟩
  show (t : EReal) ≤ (x : EReal)
  exact_mod_cast h x hx

/-- Para la `ρ` de los agentes, el conjunto de niveles aceptables nunca es vacío. -/
lemma acept_nonempty (X : Ω → ℝ) :
    ∃ x : ℝ, w (univ.filter (fun ω => x < X ω)) ≤ Λ x := by
  refine ⟨∑ ω, |X ω|, ?_⟩
  have hempty : univ.filter (fun ω => (∑ ω, |X ω|) < X ω) = ∅ := by
    apply Finset.filter_false_of_mem
    intro ω _
    have h1 : X ω ≤ |X ω| := le_abs_self _
    have h2 : |X ω| ≤ ∑ ω, |X ω| :=
      Finset.single_le_sum (f := fun ω => |X ω|) (fun _ _ => abs_nonneg _) (mem_univ ω)
    linarith
  rw [hempty, w_capacidad.2.1]
  exact (Λ_en_01 _).1.le

/-- Cota inferior para una suma de dos ínfimos en `EReal`. -/
lemma le_add_of_forall {S₁ S₂ : Set ℝ} (h₁ : S₁.Nonempty) (h₂ : S₂.Nonempty) {t : ℝ}
    (h : ∀ a ∈ S₁, ∀ b ∈ S₂, t ≤ a + b) :
    (t : EReal) ≤ sInf ((fun x : ℝ => (x : EReal)) '' S₁)
      + sInf ((fun x : ℝ => (x : EReal)) '' S₂) := by
  set I₁ := sInf ((fun x : ℝ => (x : EReal)) '' S₁)
  set I₂ := sInf ((fun x : ℝ => (x : EReal)) '' S₂)
  obtain ⟨a₀, ha₀⟩ := h₁
  obtain ⟨b₀, hb₀⟩ := h₂
  -- cotas: I₁ ≥ t − b para todo b ∈ S₂
  have hI₁ : ∀ b ∈ S₂, ((t - b : ℝ) : EReal) ≤ I₁ := by
    intro b hb
    apply le_sInf
    rintro _ ⟨a, ha, rfl⟩
    have := h a ha b hb
    show ((t - b : ℝ) : EReal) ≤ (a : EReal)
    exact_mod_cast (by linarith : t - b ≤ a)
  have hI₁top : I₁ ≠ ⊤ := ne_top_of_le_ne_top (EReal.coe_ne_top a₀) (sInf_le ⟨a₀, ha₀, rfl⟩)
  have hI₁bot : I₁ ≠ ⊥ := ne_bot_of_le_ne_bot (EReal.coe_ne_bot _) (hI₁ b₀ hb₀)
  set r₁ := I₁.toReal
  have hr₁ : I₁ = (r₁ : EReal) := (EReal.coe_toReal hI₁top hI₁bot).symm
  have hI₂ : ((t - r₁ : ℝ) : EReal) ≤ I₂ := by
    apply le_sInf
    rintro _ ⟨b, hb, rfl⟩
    have h' := hI₁ b hb
    rw [hr₁] at h'
    have : t - b ≤ r₁ := by exact_mod_cast h'
    show ((t - r₁ : ℝ) : EReal) ≤ (b : EReal)
    exact_mod_cast (by linarith : t - r₁ ≤ b)
  have hI₂top : I₂ ≠ ⊤ := ne_top_of_le_ne_top (EReal.coe_ne_top b₀) (sInf_le ⟨b₀, hb₀, rfl⟩)
  have hI₂bot : I₂ ≠ ⊥ := ne_bot_of_le_ne_bot (EReal.coe_ne_bot _) hI₂
  set r₂ := I₂.toReal
  have hr₂ : I₂ = (r₂ : EReal) := (EReal.coe_toReal hI₂top hI₂bot).symm
  have h3 : t - r₁ ≤ r₂ := by
    have h4 := hI₂
    rw [hr₂] at h4
    exact_mod_cast h4
  rw [hr₁, hr₂, ← EReal.coe_add]
  exact_mod_cast (by linarith : t ≤ r₁ + r₂)

/-- Si toda pareja de niveles aceptables suma ≥ t, la inf-convolución es ≥ t. -/
lemma le_infconv {X : Ω → ℝ} {t : ℝ}
    (h : ∀ X₁ : Ω → ℝ, ∀ x₁ x₂ : ℝ,
      w (univ.filter (fun ω => x₁ < X₁ ω)) ≤ Λ x₁ →
      w (univ.filter (fun ω => x₂ < (X - X₁) ω)) ≤ Λ x₂ → t ≤ x₁ + x₂) :
    (t : EReal) ≤ infconv ρ ρ X := by
  apply le_sInf
  rintro _ ⟨X₁, rfl⟩
  obtain ⟨y₁, hy₁⟩ := acept_nonempty X₁
  obtain ⟨y₂, hy₂⟩ := acept_nonempty (X - X₁)
  exact le_add_of_forall ⟨y₁, hy₁⟩ ⟨y₂, hy₂⟩ (fun a ha b hb => h X₁ a b ha hb)

/-- Cota superior por una asignación explícita. -/
lemma infconv_le {X X₁ : Ω → ℝ} {x₁ x₂ : ℝ}
    (h₁ : w (univ.filter (fun ω => x₁ < X₁ ω)) ≤ Λ x₁)
    (h₂ : w (univ.filter (fun ω => x₂ < (X - X₁) ω)) ≤ Λ x₂) :
    infconv ρ ρ X ≤ ((x₁ + x₂ : ℝ) : EReal) := by
  calc infconv ρ ρ X ≤ ρ X₁ + ρ (X - X₁) := sInf_le ⟨X₁, rfl⟩
    _ ≤ (x₁ : EReal) + (x₂ : EReal) := add_le_add (lvar_le h₁) (lvar_le h₂)
    _ = ((x₁ + x₂ : ℝ) : EReal) := (EReal.coe_add _ _).symm

/-- Lema de cubrimiento: si x₁ + x₂ < X ω, el punto ω está en alguna de las colas. -/
lemma cubre {X X₁ : Ω → ℝ} {x₁ x₂ : ℝ} {ω : Ω} (h : x₁ + x₂ < X ω) :
    ω ∈ univ.filter (fun ω => x₁ < X₁ ω) ∪ univ.filter (fun ω => x₂ < (X - X₁) ω) := by
  by_contra hc
  simp only [mem_union, mem_filter, mem_univ, true_and, not_or, not_lt, Pi.sub_apply] at hc
  linarith [hc.1, hc.2]

/-! ### Los riesgos de prueba -/

/-- X_A^c = c + ½·1_A, con A = {0,1}. -/
noncomputable def XA (c : ℝ) : Ω → ℝ := fun ω => if ω = 0 ∨ ω = 1 then c + 1 / 2 else c
/-- X_B^c = c + ½·1_B, con B = {2,3}. -/
noncomputable def XB (c : ℝ) : Ω → ℝ := fun ω => if ω = 2 ∨ ω = 3 then c + 1 / 2 else c

/-- Dos colas de a lo sumo un punto no cubren tres puntos distintos. -/
lemma no_cubre_tres {T₁ T₂ : Finset Ω} (h₁ : T₁.card ≤ 1) (h₂ : T₂.card ≤ 1)
    {a b c : Ω} (hab : a ≠ b) (hac : a ≠ c) (hbc : b ≠ c)
    (ha : a ∈ T₁ ∪ T₂) (hb : b ∈ T₁ ∪ T₂) (hc : c ∈ T₁ ∪ T₂) : False := by
  have hsub : ({a, b, c} : Finset Ω) ⊆ T₁ ∪ T₂ := by
    intro z hz; simp only [mem_insert, mem_singleton] at hz
    rcases hz with rfl | rfl | rfl <;> assumption
  have h3 : ({a, b, c} : Finset Ω).card = 3 := by
    rw [card_insert_of_notMem, card_pair hbc]; simp [hab, hac]
  have := card_le_card hsub
  have := card_union_le T₁ T₂
  omega

/-- Cota inferior general: ρ □ ρ (X_A^c) ≥ c y ρ □ ρ (X_B^c) ≥ c (Ω no se puede cubrir). -/
lemma infconv_XA_ge (c : ℝ) : (c : EReal) ≤ infconv ρ ρ (XA c) := by
  apply le_infconv
  intro X₁ x₁ x₂ h₁ h₂
  by_contra hlt; push Not at hlt
  have hcov : ∀ ω : Ω, x₁ + x₂ < XA c ω := by
    intro ω; unfold XA; split_ifs <;> linarith
  exact no_cubre_tres (card_le_one_of_acept h₁) (card_le_one_of_acept h₂)
    (a := 0) (b := 1) (c := 2) (by decide) (by decide) (by decide)
    (cubre (hcov 0)) (cubre (hcov 1)) (cubre (hcov 2))

/-- Núcleo de las cotas inferiores finas: si las colas cubren dos puntos `a ≠ b`,
cada una es un singleton y una contiene a `a`, la otra a `b`. -/
lemma reparto {T₁ T₂ : Finset Ω} (h₁ : T₁.card ≤ 1) (h₂ : T₂.card ≤ 1) {a b : Ω} (hab : a ≠ b)
    (ha : a ∈ T₁ ∪ T₂) (hb : b ∈ T₁ ∪ T₂) :
    (T₁ = {a} ∧ T₂ = {b}) ∨ (T₁ = {b} ∧ T₂ = {a}) := by
  rw [mem_union] at ha hb
  rcases ha with ha | ha <;> rcases hb with hb | hb
  · exact absurd (Finset.card_le_one.mp h₁ a ha b hb) hab
  · exact Or.inl ⟨eq_singleton_of_card h₁ ha, eq_singleton_of_card h₂ hb⟩
  · exact Or.inr ⟨eq_singleton_of_card h₁ hb, eq_singleton_of_card h₂ ha⟩
  · exact absurd (Finset.card_le_one.mp h₂ a ha b hb) hab

/-- ρ □ ρ (X_A^{20,5}) ≥ 21: S_A = [0,2] ∪ [10,12] ∪ [100,102] no corta [20,5; 21). -/
lemma cota_A_baja : ((21 : ℝ) : EReal) ≤ infconv ρ ρ (XA (41 / 2)) := by
  apply le_infconv
  intro X₁ x₁ x₂ h₁ h₂
  by_contra hlt; push Not at hlt
  have hc1 := card_le_one_of_acept h₁
  have hc2 := card_le_one_of_acept h₂
  by_cases hlow : x₁ + x₂ < 41 / 2
  · have hcov : ∀ ω : Ω, x₁ + x₂ < XA (41 / 2) ω := by
      intro ω; unfold XA; split_ifs <;> linarith
    exact no_cubre_tres hc1 hc2 (a := 0) (b := 1) (c := 2) (by decide) (by decide) (by decide)
      (cubre (hcov 0)) (cubre (hcov 1)) (cubre (hcov 2))
  · push Not at hlow
    have hA : ∀ ω : Ω, ω = 0 ∨ ω = 1 → x₁ + x₂ < XA (41 / 2) ω := by
      intro ω hω; unfold XA; rw [if_pos hω]; linarith
    rcases reparto hc1 hc2 (a := 0) (b := 1) (by decide)
      (cubre (hA 0 (Or.inl rfl))) (cubre (hA 1 (Or.inr rfl))) with ⟨e1, e2⟩ | ⟨e1, e2⟩
    · rw [e1, w0] at h₁; rw [e2, w1] at h₂
      have k1 := Λ_ge_half h₁
      rcases Λ_ge_1_5 h₂ with k2 | k2 | k2 <;> linarith [k1.1, k1.2, k2.1, k2.2]
    · rw [e1, w1] at h₁; rw [e2, w0] at h₂
      have k2 := Λ_ge_half h₂
      rcases Λ_ge_1_5 h₁ with k1 | k1 | k1 <;> linarith [k1.1, k1.2, k2.1, k2.2]

/-- ρ □ ρ (X_B^{100,5}) ≥ 101: S_B = [0,2] ∪ [10,12] ∪ [20,22] no corta [100,5; 101). -/
lemma cota_B_baja : ((101 : ℝ) : EReal) ≤ infconv ρ ρ (XB (201 / 2)) := by
  apply le_infconv
  intro X₁ x₁ x₂ h₁ h₂
  by_contra hlt; push Not at hlt
  have hc1 := card_le_one_of_acept h₁
  have hc2 := card_le_one_of_acept h₂
  by_cases hlow : x₁ + x₂ < 201 / 2
  · have hcov : ∀ ω : Ω, x₁ + x₂ < XB (201 / 2) ω := by
      intro ω; unfold XB; split_ifs <;> linarith
    exact no_cubre_tres hc1 hc2 (a := 0) (b := 1) (c := 2) (by decide) (by decide) (by decide)
      (cubre (hcov 0)) (cubre (hcov 1)) (cubre (hcov 2))
  · push Not at hlow
    have hB : ∀ ω : Ω, ω = 2 ∨ ω = 3 → x₁ + x₂ < XB (201 / 2) ω := by
      intro ω hω; unfold XB; rw [if_pos hω]; linarith
    rcases reparto hc1 hc2 (a := 2) (b := 3) (by decide)
      (cubre (hB 2 (Or.inl rfl))) (cubre (hB 3 (Or.inr rfl))) with ⟨e1, e2⟩ | ⟨e1, e2⟩
    · rw [e1, w2] at h₁; rw [e2, w3] at h₂
      rcases Λ_ge_3_10 h₁ with k1 | k1 <;> rcases Λ_ge_3_10 h₂ with k2 | k2 <;>
        linarith [k1.1, k1.2, k2.1, k2.2]
    · rw [e1, w3] at h₁; rw [e2, w2] at h₂
      rcases Λ_ge_3_10 h₁ with k1 | k1 <;> rcases Λ_ge_3_10 h₂ with k2 | k2 <;>
        linarith [k1.1, k1.2, k2.1, k2.2]

/-- ρ □ ρ (X_A^{100,5}) ≤ 100,5: asignación X₁ = ½ + ½·1_{0}, X₂ = 100 + ½·1_{1}. -/
lemma cota_A_alta : infconv ρ ρ (XA (201 / 2)) ≤ (((1 / 2 : ℝ) + 100 : ℝ) : EReal) := by
  let X₁ : Ω → ℝ := fun ω => if ω = 0 then 1 else 1 / 2
  have t1 : univ.filter (fun ω => (1 / 2 : ℝ) < X₁ ω) = {0} := by
    ext ω; fin_cases ω <;> simp [X₁] <;> norm_num
  have t2 : univ.filter (fun ω => (100 : ℝ) < (XA (201 / 2) - X₁) ω) = {1} := by
    ext ω; fin_cases ω <;> simp [X₁, XA] <;> norm_num
  apply infconv_le (X₁ := X₁)
  · rw [t1, w0]; unfold Λ; norm_num
  · rw [t2, w1]; unfold Λ; norm_num

/-- ρ □ ρ (X_B^{20,5}) ≤ 20,5: asignación X₁ = 10 + ½·1_{2}, X₂ = 10,5 + ½·1_{3}. -/
lemma cota_B_alta : infconv ρ ρ (XB (41 / 2)) ≤ (((10 : ℝ) + 21 / 2 : ℝ) : EReal) := by
  let X₁ : Ω → ℝ := fun ω => if ω = 2 then 21 / 2 else 10
  have t1 : univ.filter (fun ω => (10 : ℝ) < X₁ ω) = {2} := by
    ext ω; fin_cases ω <;> simp [X₁] <;> norm_num
  have t2 : univ.filter (fun ω => (21 / 2 : ℝ) < (XB (41 / 2) - X₁) ω) = {3} := by
    ext ω; fin_cases ω <;> simp [X₁, XB] <;> norm_num
  apply infconv_le (X₁ := X₁)
  · rw [t1, w2]; unfold Λ; norm_num
  · rw [t2, w3]; unfold Λ; norm_num

/-! ### Las colas de los riesgos de prueba -/

lemma colaA_bajo {c x : ℝ} (h : x < c) : univ.filter (fun ω => x < XA c ω) = univ := by
  apply Finset.filter_true_of_mem; intro ω _; unfold XA; split_ifs <;> linarith

lemma colaB_bajo {c x : ℝ} (h : x < c) : univ.filter (fun ω => x < XB c ω) = univ := by
  apply Finset.filter_true_of_mem; intro ω _; unfold XB; split_ifs <;> linarith

lemma colaA_medio {c x : ℝ} (h1 : c ≤ x) (h2 : x < c + 1 / 2) :
    univ.filter (fun ω => x < XA c ω) = {0, 1} := by
  ext ω; fin_cases ω <;> simp [XA] <;> first | linarith | (intro; linarith) | skip

lemma colaB_medio {c x : ℝ} (h1 : c ≤ x) (h2 : x < c + 1 / 2) :
    univ.filter (fun ω => x < XB c ω) = {2, 3} := by
  ext ω; fin_cases ω <;> simp [XB] <;> first | linarith | (intro; linarith) | skip

/-! ### El teorema -/

/-- **Teorema.** La inf-convolución ρ □ ρ (dos agentes idénticos, Λ no monótona) no es
Λ'VaR^{w'} para ninguna Λ' : ℝ → ℝ y ninguna w' monótona en los conjuntos. -/
theorem no_es_lambdaVaR :
    ¬ ∃ (Λ' : ℝ → ℝ) (w' : Finset Ω → ℝ), (∀ s t : Finset Ω, s ⊆ t → w' s ≤ w' t) ∧
      ∀ X : Ω → ℝ, infconv ρ ρ X = lvar w' Λ' X := by
  rintro ⟨Λ', w', hmono, hrep⟩
  -- Paso 1: Ω nunca es aceptable para Λ'VaR^{w'}.
  have paso1 : ∀ x : ℝ, ¬ (w' univ ≤ Λ' x) := by
    intro x hx
    have hle : lvar w' Λ' (XA (x + 1)) ≤ (x : EReal) :=
      lvar_le (le_trans (hmono _ _ (subset_univ _)) hx)
    rw [← hrep] at hle
    have hge := infconv_XA_ge (x + 1)
    have : ((x + 1 : ℝ) : EReal) ≤ (x : EReal) := le_trans hge hle
    have : x + 1 ≤ x := by exact_mod_cast this
    linarith
  -- Paso 2: con A en 20,5: Λ' < w'(A) en [20,5; 21).
  have paso2 : ∀ x : ℝ, 41 / 2 ≤ x → x < 21 → Λ' x < w' {0, 1} := by
    intro x h1 h2
    by_contra hc; push Not at hc
    have hle : lvar w' Λ' (XA (41 / 2)) ≤ (x : EReal) := by
      apply lvar_le; rw [colaA_medio h1 (by linarith)]; exact hc
    rw [← hrep] at hle
    have : ((21 : ℝ) : EReal) ≤ (x : EReal) := le_trans cota_A_baja hle
    have : (21 : ℝ) ≤ x := by exact_mod_cast this
    linarith
  -- Paso 3: con B en 20,5: hay x ∈ [20,5; 21) con w'(B) ≤ Λ'(x).
  have paso3 : ∃ x : ℝ, 41 / 2 ≤ x ∧ x < 21 ∧ w' {2, 3} ≤ Λ' x := by
    by_contra hc; push Not at hc
    have hge : ((21 : ℝ) : EReal) ≤ lvar w' Λ' (XB (41 / 2)) := by
      apply le_lvar; intro x hx
      by_contra hlt; push Not at hlt
      by_cases hlow : x < 41 / 2
      · rw [colaB_bajo hlow] at hx; exact paso1 x hx
      · push Not at hlow
        rw [colaB_medio hlow (by linarith)] at hx
        exact absurd hx (not_le.mpr (hc x hlow hlt))
    rw [← hrep] at hge
    have : ((21 : ℝ) : EReal) ≤ (((10 : ℝ) + 21 / 2 : ℝ) : EReal) := le_trans hge cota_B_alta
    have : (21 : ℝ) ≤ 10 + 21 / 2 := by exact_mod_cast this
    linarith
  -- Paso 4: lo mismo en 100,5 con los papeles cambiados.
  have paso4 : ∀ x : ℝ, 201 / 2 ≤ x → x < 101 → Λ' x < w' {2, 3} := by
    intro x h1 h2
    by_contra hc; push Not at hc
    have hle : lvar w' Λ' (XB (201 / 2)) ≤ (x : EReal) := by
      apply lvar_le; rw [colaB_medio h1 (by linarith)]; exact hc
    rw [← hrep] at hle
    have : ((101 : ℝ) : EReal) ≤ (x : EReal) := le_trans cota_B_baja hle
    have : (101 : ℝ) ≤ x := by exact_mod_cast this
    linarith
  have paso5 : ∃ x : ℝ, 201 / 2 ≤ x ∧ x < 101 ∧ w' {0, 1} ≤ Λ' x := by
    by_contra hc; push Not at hc
    have hge : ((101 : ℝ) : EReal) ≤ lvar w' Λ' (XA (201 / 2)) := by
      apply le_lvar; intro x hx
      by_contra hlt; push Not at hlt
      by_cases hlow : x < 201 / 2
      · rw [colaA_bajo hlow] at hx; exact paso1 x hx
      · push Not at hlow
        rw [colaA_medio hlow (by linarith)] at hx
        exact absurd hx (not_le.mpr (hc x hlow hlt))
    rw [← hrep] at hge
    have : ((101 : ℝ) : EReal) ≤ ((((1 / 2 : ℝ) + 100 : ℝ)) : EReal) := le_trans hge cota_A_alta
    have : (101 : ℝ) ≤ 1 / 2 + 100 := by exact_mod_cast this
    linarith
  obtain ⟨x, hx1, hx2, hx3⟩ := paso3
  obtain ⟨y, hy1, hy2, hy3⟩ := paso5
  have := paso2 x hx1 hx2
  have := paso4 y hy1 hy2
  linarith

end LambdaVaRNoMonotona

#print axioms LambdaVaRNoMonotona.no_es_lambdaVaR
#print axioms LambdaVaRNoMonotona.w_capacidad
#print axioms LambdaVaRNoMonotona.Λ_en_01
#print axioms LambdaVaRNoMonotona.Λ_ge
