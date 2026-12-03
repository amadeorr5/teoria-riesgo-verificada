/-
Proyecto 12 — Núcleo determinístico de la cota comonótona en orden supermodular, dimensión 2,
sin media finita (pregunta abierta de Côté–Wang, IME 128 (2026), arXiv:2502.17803, Sec. 5).

Para ψ : ℝ → ℝ → ℝ supermodular (sin ninguna regularidad ni integrabilidad) se construyen
potenciales a, b : ℝ → ℝ con
    ψ u v ≤ a u + b v   para todo u, v,      ψ u u = a u + b u   para todo u,
y a, b medibles si ψ es medible. La construcción es la de Rockafellar:
    a(u) = sup { Σ K(y_{i+1}, y_i) : cadenas u₀ = y₀, y₁, …, y_k = u },  K(u, v) = ψ(u,v) − ψ(v,v),
que es finita porque todo ciclo tiene suma ≤ 0 (reordenamiento finito, `cyc_nonpos`).

El paso probabilístico (fuera de Lean, ver TEOREMA.md): con (U, V) de marginales uniformes,
ψ(U,V) ≤ a(U) + b(V) y ψ(W,W) = a(W) + b(W); el corolario de Simons (1977) —dos sumas con las
mismas marginales tienen la misma esperanza si ambas están bien definidas— cierra el argumento.
-/
import Mathlib

namespace SupermodD2

/-- ψ es supermodular en ℝ²: incrementos de rectángulo ≥ 0. -/
def Supermod (ψ : ℝ → ℝ → ℝ) : Prop :=
  ∀ ⦃x x' y y' : ℝ⦄, x ≤ x' → y ≤ y' → ψ x' y + ψ x y' ≤ ψ x' y' + ψ x y

variable (ψ : ℝ → ℝ → ℝ)

/-- Costo de ir de v a u: K(u, v) = ψ(u, v) − ψ(v, v). -/
def K (u v : ℝ) : ℝ := ψ u v - ψ v v

/-- Suma a lo largo de un camino y₀, y₁, …, y_k: Σ K(y_{i+1}, y_i). -/
def pathSum : List ℝ → ℝ
  | [] => 0
  | [_] => 0
  | x :: y :: t => K ψ y x + pathSum (y :: t)

/-- Suma cíclica: el camino más la arista de cierre del último al primero. -/
def cyc : List ℝ → ℝ
  | [] => 0
  | x :: t => pathSum ψ (x :: t) + K ψ x ((x :: t).getLast (List.cons_ne_nil x t))

lemma getLast_snoc (x u : ℝ) (l : List ℝ) (h : x :: (l ++ [u]) ≠ []) :
    (x :: (l ++ [u])).getLast h = u := by
  induction l generalizing x with
  | nil => rfl
  | cons y t ih => exact ih y (List.cons_ne_nil _ _)

lemma pathSum_append (u : ℝ) : ∀ (l : List ℝ) (h : l ≠ []),
    pathSum ψ (l ++ [u]) = pathSum ψ l + K ψ u (l.getLast h)
  | [], h => absurd rfl h
  | [x], _ => by simp [pathSum]
  | x :: y :: t, _ => by
      have ih := pathSum_append u (y :: t) (List.cons_ne_nil y t)
      simp only [List.cons_append] at ih ⊢
      rw [pathSum, ih, pathSum]
      simp only [List.getLast_cons_cons]
      ring

lemma cyc_rotate_one (x : ℝ) (l : List ℝ) (hl : l ≠ []) :
    cyc ψ (x :: l) = cyc ψ (l ++ [x]) := by
  obtain ⟨y, t, rfl⟩ := List.exists_cons_of_ne_nil hl
  have e := pathSum_append ψ x (y :: t) (List.cons_ne_nil y t)
  simp only [List.cons_append] at e ⊢
  rw [cyc, cyc, e, pathSum, getLast_snoc]
  simp only [List.getLast_cons_cons]
  ring

lemma cyc_rotate : ∀ (k : ℕ) (p : List ℝ), cyc ψ (p.rotate k) = cyc ψ p
  | 0, p => by simp
  | k + 1, [] => by simp
  | k + 1, x :: l => by
      rw [List.rotate_cons_succ, cyc_rotate k]
      rcases eq_or_ne l [] with h | h
      · subst h; rfl
      · exact (cyc_rotate_one ψ x l h).symm

/-- Sacar del ciclo un punto máximo no aumenta la suma. -/
lemma cyc_quitar_max (hψ : Supermod ψ) (m : ℝ) (l : List ℝ) (hl : l ≠ [])
    (hmax : ∀ y ∈ l, y ≤ m) : cyc ψ (m :: l) ≤ cyc ψ l := by
  obtain ⟨c, t, rfl⟩ := List.exists_cons_of_ne_nil hl
  have hc : c ≤ m := hmax c (by simp)
  have ha : (c :: t).getLast (List.cons_ne_nil c t) ≤ m := hmax _ (List.getLast_mem _)
  have key := hψ hc ha   -- ψ m a + ψ c m ≤ ψ m m + ψ c a
  have e1 : cyc ψ (m :: c :: t) = K ψ c m + pathSum ψ (c :: t)
      + K ψ m ((c :: t).getLast (List.cons_ne_nil c t)) := by
    rw [cyc, pathSum]; simp only [List.getLast_cons_cons]
  have e2 : cyc ψ (c :: t) = pathSum ψ (c :: t)
      + K ψ c ((c :: t).getLast (List.cons_ne_nil c t)) := rfl
  rw [e1, e2]
  unfold K
  linarith

/-- **Reordenamiento cíclico:** todo ciclo tiene suma ≤ 0. -/
theorem cyc_nonpos (hψ : Supermod ψ) : ∀ p : List ℝ, cyc ψ p ≤ 0 := by
  intro p
  induction hn : p.length using Nat.strong_induction_on generalizing p with
  | _ n ih =>
    match p, hn with
    | [], _ => simp [cyc]
    | [x], _ => simp [cyc, pathSum, K]
    | x :: y :: t, hn =>
      have hne : (x :: y :: t).toFinset.Nonempty := ⟨x, by simp⟩
      obtain ⟨m, hm, hmax⟩ := Finset.exists_max_image _ id hne
      rw [List.mem_toFinset] at hm
      obtain ⟨s, r, hsr⟩ := List.append_of_mem hm
      have hrot : (x :: y :: t).rotate s.length = (m :: r) ++ s := by
        rw [hsr, List.rotate_append_length_eq]
      have hlen : ((m :: r) ++ s).length = n := by
        rw [← hrot, List.length_rotate, hn]
      have hne' : r ++ s ≠ [] := by
        intro h
        have h1 : ((m :: r) ++ s).length = 1 := by simp [List.append_eq_nil_iff.mp h]
        rw [hlen] at h1
        subst h1; simp at hn
      have hmax' : ∀ z ∈ r ++ s, z ≤ m := by
        intro z hz
        have : z ∈ (x :: y :: t) := by
          rw [hsr]; simp only [List.mem_append, List.mem_cons] at hz ⊢; tauto
        exact hmax z (List.mem_toFinset.mpr this)
      rw [← cyc_rotate ψ s.length, hrot, List.cons_append]
      calc cyc ψ (m :: (r ++ s)) ≤ cyc ψ (r ++ s) := cyc_quitar_max ψ hψ m _ hne' hmax'
        _ ≤ 0 := ih _ (by rw [← hlen]; simp) _ rfl

/-! ### Potencial de Rockafellar -/

/-- Conjunto de sumas de caminos de u₀ a u. -/
def sumas (u0 u : ℝ) : Set ℝ := {r | ∃ l : List ℝ, pathSum ψ (u0 :: (l ++ [u])) = r}

lemma sumas_acotado (hψ : Supermod ψ) (u0 u : ℝ) : BddAbove (sumas ψ u0 u) := by
  refine ⟨-K ψ u0 u, ?_⟩
  rintro r ⟨l, rfl⟩
  have h := cyc_nonpos ψ hψ (u0 :: (l ++ [u]))
  simp only [cyc] at h
  rw [getLast_snoc] at h
  linarith

lemma sumas_ne (u0 u : ℝ) : (sumas ψ u0 u).Nonempty := ⟨_, [], rfl⟩

/-- El potencial a(u) = sup de las sumas de caminos de u₀ a u. -/
noncomputable def pot (u0 u : ℝ) : ℝ := sSup (sumas ψ u0 u)

/-- Desigualdad de Rockafellar: a(v) + K(u, v) ≤ a(u). -/
theorem pot_paso (hψ : Supermod ψ) (u0 u v : ℝ) : pot ψ u0 v + K ψ u v ≤ pot ψ u0 u := by
  have : pot ψ u0 v ≤ pot ψ u0 u - K ψ u v := by
    apply csSup_le (sumas_ne ψ u0 v)
    rintro r ⟨l, rfl⟩
    have hmem : pathSum ψ (u0 :: (l ++ [v])) + K ψ u v ∈ sumas ψ u0 u := by
      refine ⟨l ++ [v], ?_⟩
      have e := pathSum_append ψ u (u0 :: (l ++ [v])) (List.cons_ne_nil _ _)
      rw [getLast_snoc] at e
      rw [← e]; rfl
    have := le_csSup (sumas_acotado ψ hψ u0 u) hmem
    unfold pot
    linarith
  linarith

/-- **Potenciales:** ψ(u,v) ≤ a(u) + b(v) con b(v) = ψ(v,v) − a(v); igualdad en la diagonal. -/
theorem potencial (hψ : Supermod ψ) (u0 u v : ℝ) :
    ψ u v ≤ pot ψ u0 u + (ψ v v - pot ψ u0 v) := by
  have := pot_paso ψ hψ u0 u v
  unfold K at this
  linarith

theorem potencial_diag (u0 u : ℝ) : ψ u u = pot ψ u0 u + (ψ u u - pot ψ u0 u) := by ring

/-! ### Medibilidad: a − ψ(·, u₀) es monótona a cada lado de u₀ -/

lemma g_mono (hψ : Supermod ψ) (u0 : ℝ) {u u' : ℝ} (h0 : u0 ≤ u) (h : u ≤ u') :
    pot ψ u0 u - ψ u u0 ≤ pot ψ u0 u' - ψ u' u0 := by
  have p := pot_paso ψ hψ u0 u' u
  have s := hψ h h0     -- ψ u' u0 + ψ u u ≤ ψ u' u + ψ u u0
  unfold K at p
  linarith

lemma g_anti (hψ : Supermod ψ) (u0 : ℝ) {u u' : ℝ} (h : u ≤ u') (h0 : u' ≤ u0) :
    pot ψ u0 u' - ψ u' u0 ≤ pot ψ u0 u - ψ u u0 := by
  have p := pot_paso ψ hψ u0 u u'
  have s := hψ h h0     -- ψ u' u' + ψ u u0 ≤ ψ u' u0 + ψ u u'
  unfold K at p
  linarith

theorem pot_medible (hψ : Supermod ψ) (hm : Measurable (Function.uncurry ψ)) (u0 : ℝ) :
    Measurable (pot ψ u0) := by
  set g : ℝ → ℝ := fun u => pot ψ u0 u - ψ u u0 with hg
  have g1 : Monotone (fun u => g (max u u0)) := by
    intro u u' h
    exact g_mono ψ hψ u0 (le_max_right u u0) (max_le_max h le_rfl)
  have g2 : Antitone (fun u => g (min u u0)) := by
    intro u u' h
    exact g_anti ψ hψ u0 (min_le_min h le_rfl) (min_le_right u' u0)
  have hgm : Measurable g := by
    have e : g = fun u => if u0 ≤ u then g (max u u0) else g (min u u0) := by
      funext u
      split_ifs with h
      · rw [max_eq_left h]
      · rw [min_eq_left (le_of_lt (not_le.mp h))]
    rw [e]
    exact Measurable.ite measurableSet_Ici g1.measurable g2.measurable
  have hs : Measurable (fun u => ψ u u0) :=
    hm.comp (measurable_id.prodMk measurable_const)
  have : pot ψ u0 = fun u => g u + ψ u u0 := by funext u; simp [hg]
  rw [this]
  exact hgm.add hs

theorem b_medible (hψ : Supermod ψ) (hm : Measurable (Function.uncurry ψ)) (u0 : ℝ) :
    Measurable (fun v => ψ v v - pot ψ u0 v) :=
  (hm.comp (measurable_id.prodMk measurable_id)).sub (pot_medible ψ hψ hm u0)

/-- Resumen: potenciales medibles para toda ψ supermodular medible en ℝ². -/
theorem existen_potenciales (hψ : Supermod ψ) (hm : Measurable (Function.uncurry ψ)) :
    ∃ a b : ℝ → ℝ, Measurable a ∧ Measurable b ∧
      (∀ u v, ψ u v ≤ a u + b v) ∧ (∀ u, ψ u u = a u + b u) :=
  ⟨pot ψ 0, fun v => ψ v v - pot ψ 0 v, pot_medible ψ hψ hm 0, b_medible ψ hψ hm 0,
    potencial ψ hψ 0, potencial_diag ψ 0⟩

end SupermodD2

#print axioms SupermodD2.existen_potenciales
#print axioms SupermodD2.cyc_nonpos
