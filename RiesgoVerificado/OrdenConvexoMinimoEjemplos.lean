/-
Copyright (c) 2026 Amadeo Rodríguez Ribas. All rights reserved.
Released under Apache 2.0 license.
-/
import RiesgoVerificado.OrdenConvexoMinimo

/-!
# Marginales unimodales sin suma mínima en orden convexo

Dos ejemplos de tres marginales **unimodales** en `{0, …, 6}` para los que ningún acoplamiento da
una suma mínima en orden convexo. El segundo tiene marginales **estrictamente** unimodales.

Los datos (marginales, potenciales de Kantorovich y dos acoplamientos) los generó
`proyectos/02-orden-convexo-minimo/experimentos/exportar_lean.py` a partir del certificado
racional de `certificado.py`. Lean no confía en esos números: cada hipótesis es una cuenta finita
en `ℤ` que el núcleo verifica con `decide +kernel` (sin `native_decide`).
-/

open Finset

namespace OrdenConvexo

/-! ### PicoMeseta

Marginales unimodales de tipo pico con meseta en `{0, …, 6}`: pesos
`(1,1,1,1,1,1,20)/26`, `(1,50,1,1,1,1,1)/56` y `(1,1,1,1,50,1,1)/56`.

Certificado: pesos en `k = 8` y `k = 10`; margen exacto `3/728`. -/
namespace PicoMeseta

/-- Pesos enteros de las marginales: `fᵢ(v) = Fᵢ(v) / 728`. -/
def F1 : Fin 7 → ℤ := ![28, 28, 28, 28, 28, 28, 560]
def F2 : Fin 7 → ℤ := ![13, 650, 13, 13, 13, 13, 13]
def F3 : Fin 7 → ℤ := ![13, 13, 13, 13, 650, 13, 13]

/-- Las tres marginales, como funciones reales. -/
noncomputable def f1 : Fin 7 → ℝ := fun v => (F1 v : ℝ) / 728
noncomputable def f2 : Fin 7 → ℝ := fun v => (F2 v : ℝ) / 728
noncomputable def f3 : Fin 7 → ℝ := fun v => (F3 v : ℝ) / 728

/-- Acoplamiento que alcanza el mínimo de `E(S - 8)₊` (escalado por 728). -/
def P1 : Fin 7 → Fin 7 → Fin 7 → ℤ :=
  ![![![0, 0, 0, 0, 0, 0, 0], ![0, 0, 0, 0, 0, 0, 0], ![0, 0, 0, 0, 0, 0, 0], ![0, 0, 0, 0, 0, 0, 0], ![0, 0, 0, 0, 13, 0, 0], ![0, 0, 0, 0, 13, 0, 0], ![0, 0, 2, 0, 0, 0, 0]],
    ![![0, 0, 0, 0, 0, 0, 0], ![0, 0, 0, 0, 0, 0, 13], ![0, 0, 0, 0, 0, 0, 0], ![0, 0, 0, 0, 13, 0, 0], ![0, 0, 0, 0, 0, 0, 0], ![0, 0, 0, 0, 0, 0, 0], ![0, 2, 0, 0, 0, 0, 0]],
    ![![0, 0, 0, 0, 0, 0, 0], ![0, 0, 0, 0, 0, 13, 0], ![0, 0, 0, 0, 6, 0, 0], ![0, 0, 0, 0, 0, 0, 0], ![0, 0, 0, 0, 0, 0, 0], ![0, 0, 0, 0, 0, 0, 0], ![6, 0, 0, 0, 3, 0, 0]],
    ![![0, 0, 0, 0, 0, 0, 0], ![0, 0, 0, 0, 28, 0, 0], ![0, 0, 0, 0, 0, 0, 0], ![0, 0, 0, 0, 0, 0, 0], ![0, 0, 0, 0, 0, 0, 0], ![0, 0, 0, 0, 0, 0, 0], ![0, 0, 0, 0, 0, 0, 0]],
    ![![0, 0, 0, 0, 0, 0, 0], ![0, 0, 0, 13, 15, 0, 0], ![0, 0, 0, 0, 0, 0, 0], ![0, 0, 0, 0, 0, 0, 0], ![0, 0, 0, 0, 0, 0, 0], ![0, 0, 0, 0, 0, 0, 0], ![0, 0, 0, 0, 0, 0, 0]],
    ![![0, 0, 0, 0, 0, 0, 0], ![0, 0, 0, 0, 28, 0, 0], ![0, 0, 0, 0, 0, 0, 0], ![0, 0, 0, 0, 0, 0, 0], ![0, 0, 0, 0, 0, 0, 0], ![0, 0, 0, 0, 0, 0, 0], ![0, 0, 0, 0, 0, 0, 0]],
    ![![0, 0, 0, 0, 13, 0, 0], ![0, 11, 11, 0, 518, 0, 0], ![7, 0, 0, 0, 0, 0, 0], ![0, 0, 0, 0, 0, 0, 0], ![0, 0, 0, 0, 0, 0, 0], ![0, 0, 0, 0, 0, 0, 0], ![0, 0, 0, 0, 0, 0, 0]]]

/-- Acoplamiento que alcanza el mínimo de `E(S - 10)₊` (escalado por 728). -/
def P2 : Fin 7 → Fin 7 → Fin 7 → ℤ :=
  ![![![0, 0, 0, 0, 0, 0, 0], ![0, 0, 0, 0, 0, 0, 0], ![0, 0, 0, 0, 0, 0, 0], ![0, 0, 0, 0, 0, 0, 0], ![0, 0, 0, 0, 2, 0, 0], ![0, 0, 0, 0, 13, 0, 0], ![0, 0, 0, 0, 13, 0, 0]],
    ![![0, 0, 0, 0, 0, 0, 0], ![0, 0, 0, 0, 15, 0, 13], ![0, 0, 0, 0, 0, 0, 0], ![0, 0, 0, 0, 0, 0, 0], ![0, 0, 0, 0, 0, 0, 0], ![0, 0, 0, 0, 0, 0, 0], ![0, 0, 0, 0, 0, 0, 0]],
    ![![0, 0, 0, 0, 0, 0, 0], ![0, 0, 0, 0, 28, 0, 0], ![0, 0, 0, 0, 0, 0, 0], ![0, 0, 0, 0, 0, 0, 0], ![0, 0, 0, 0, 0, 0, 0], ![0, 0, 0, 0, 0, 0, 0], ![0, 0, 0, 0, 0, 0, 0]],
    ![![0, 0, 0, 0, 0, 0, 0], ![0, 0, 0, 0, 28, 0, 0], ![0, 0, 0, 0, 0, 0, 0], ![0, 0, 0, 0, 0, 0, 0], ![0, 0, 0, 0, 0, 0, 0], ![0, 0, 0, 0, 0, 0, 0], ![0, 0, 0, 0, 0, 0, 0]],
    ![![0, 0, 0, 0, 0, 0, 0], ![0, 0, 0, 0, 2, 13, 0], ![0, 0, 0, 0, 13, 0, 0], ![0, 0, 0, 0, 0, 0, 0], ![0, 0, 0, 0, 0, 0, 0], ![0, 0, 0, 0, 0, 0, 0], ![0, 0, 0, 0, 0, 0, 0]],
    ![![0, 0, 0, 0, 0, 0, 0], ![0, 0, 0, 0, 28, 0, 0], ![0, 0, 0, 0, 0, 0, 0], ![0, 0, 0, 0, 0, 0, 0], ![0, 0, 0, 0, 0, 0, 0], ![0, 0, 0, 0, 0, 0, 0], ![0, 0, 0, 0, 0, 0, 0]],
    ![![0, 0, 0, 0, 13, 0, 0], ![0, 2, 13, 13, 495, 0, 0], ![0, 0, 0, 0, 0, 0, 0], ![2, 11, 0, 0, 0, 0, 0], ![11, 0, 0, 0, 0, 0, 0], ![0, 0, 0, 0, 0, 0, 0], ![0, 0, 0, 0, 0, 0, 0]]]

def U1 : Fin 7 → ℤ := ![3, 4, 5, 5, 6, 7, 9]
def U2 : Fin 7 → ℤ := ![-6, -4, -4, -3, -2, -1, 0]
def U3 : Fin 7 → ℤ := ![-5, -5, -4, -3, -1, -1, 0]

theorem f_eq : f1 = (fun v => (F1 v : ℝ) / ((728 : ℤ) : ℝ)) ∧
    f2 = (fun v => (F2 v : ℝ) / ((728 : ℤ) : ℝ)) ∧ f3 = (fun v => (F3 v : ℝ) / ((728 : ℤ) : ℝ)) := by
  refine ⟨?_, ?_, ?_⟩ <;> funext v <;> simp [f1, f2, f3]

/-- Las marginales son leyes de probabilidad. -/
theorem f_pmf : (∀ v, 0 ≤ f1 v ∧ 0 ≤ f2 v ∧ 0 ≤ f3 v) ∧
    ∑ v, f1 v = 1 ∧ ∑ v, f2 v = 1 ∧ ∑ v, f3 v = 1 := by
  have h0 : ∀ v, 0 ≤ F1 v ∧ 0 ≤ F2 v ∧ 0 ≤ F3 v := by decide +kernel
  have s1 : ∑ v, F1 v = 728 := by decide +kernel
  have s2 : ∑ v, F2 v = 728 := by decide +kernel
  have s3 : ∑ v, F3 v = 728 := by decide +kernel
  refine ⟨fun v => ⟨div_nonneg (by exact_mod_cast (h0 v).1) (by norm_num),
    div_nonneg (by exact_mod_cast (h0 v).2.1) (by norm_num),
    div_nonneg (by exact_mod_cast (h0 v).2.2) (by norm_num)⟩, ?_, ?_, ?_⟩
  · simp only [f1, ← Finset.sum_div]
    rw [div_eq_one_iff_eq (by norm_num)]
    exact_mod_cast s1
  · simp only [f2, ← Finset.sum_div]
    rw [div_eq_one_iff_eq (by norm_num)]
    exact_mod_cast s2
  · simp only [f3, ← Finset.sum_div]
    rw [div_eq_one_iff_eq (by norm_num)]
    exact_mod_cast s3

/-- Las tres marginales son unimodales (modas en 6, 1 y 4). -/
theorem f_unimodal : EsUnimodal f1 ∧ EsUnimodal f2 ∧ EsUnimodal f3 := by
  obtain ⟨e1, e2, e3⟩ := f_eq
  rw [e1, e2, e3]
  refine ⟨unimodal_de_enteros F1 728 (by norm_num) 6 (by decide +kernel),
    unimodal_de_enteros F2 728 (by norm_num) 1 (by decide +kernel),
    unimodal_de_enteros F3 728 (by norm_num) 4 (by decide +kernel)⟩

/-- Hay acoplamientos (el enunciado principal no es vacío). -/
theorem existe_acople : ∃ π, EsAcople f1 f2 f3 π := by
  obtain ⟨e1, e2, e3⟩ := f_eq
  rw [e1, e2, e3]
  exact ⟨_, esAcople_de_enteros F1 F2 F3 728 P1 728 (by norm_num) (by norm_num)
    (by decide +kernel) (by decide +kernel) (by decide +kernel) (by decide +kernel)⟩

/-- **No existe la suma mínima en orden convexo** para estas marginales unimodales. -/
theorem no_existe_minimo : ¬ ∃ π, EsMinimoConvexo f1 f2 f3 π := by
  obtain ⟨e1, e2, e3⟩ := f_eq
  rw [e1, e2, e3]
  exact no_existe_minimo_de_enteros F1 F2 F3 728 P1 P2 728 U1 U2 U3 2 8 10 1 1 2
    (by norm_num) (by norm_num) (by norm_num) (by norm_num) (by norm_num) (by norm_num)
    (by decide +kernel) (by decide +kernel) (by decide +kernel) (by decide +kernel)
    (by decide +kernel) (by decide +kernel) (by decide +kernel) (by decide +kernel)
    (by decide +kernel) (by decide +kernel)

end PicoMeseta

/-! ### Estricta

Marginales **estrictamente** unimodales en `{0, …, 6}`: pesos
`(50,51,52,53,54,55,1000)/1315`, `(55,2500,55,54,53,52,51)/2820` y
`(52,53,54,55,2500,55,54)/2823`.

Certificado: pesos en `k = 8` y `k = 10`; margen exacto `1526237/1395804120`. -/
namespace Estricta

/-- Pesos enteros de las marginales: `fᵢ(v) = Fᵢ(v) / 697902060`. -/
def F1 : Fin 7 → ℤ := ![26536200, 27066924, 27597648, 28128372, 28659096, 29189820, 530724000]
def F2 : Fin 7 → ℤ := ![13611565, 618707500, 13611565, 13364082, 13116599, 12869116, 12621633]
def F3 : Fin 7 → ℤ := ![12855440, 13102660, 13349880, 13597100, 618050000, 13597100, 13349880]

/-- Las tres marginales, como funciones reales. -/
noncomputable def f1 : Fin 7 → ℝ := fun v => (F1 v : ℝ) / 697902060
noncomputable def f2 : Fin 7 → ℝ := fun v => (F2 v : ℝ) / 697902060
noncomputable def f3 : Fin 7 → ℝ := fun v => (F3 v : ℝ) / 697902060

/-- Acoplamiento que alcanza el mínimo de `E(S - 8)₊` (escalado por 697902060). -/
def P1 : Fin 7 → Fin 7 → Fin 7 → ℤ :=
  ![![![0, 0, 0, 0, 0, 0, 0], ![0, 0, 0, 0, 0, 0, 0], ![0, 0, 0, 0, 0, 0, 0], ![0, 0, 0, 0, 0, 0, 0], ![0, 0, 0, 0, 13116599, 0, 0], ![0, 0, 0, 0, 12869116, 0, 0], ![0, 0, 550485, 0, 0, 0, 0]],
    ![![0, 0, 0, 0, 0, 0, 0], ![0, 0, 0, 0, 0, 0, 13349880], ![0, 0, 0, 0, 0, 0, 0], ![0, 0, 0, 0, 13364082, 0, 0], ![0, 0, 0, 0, 0, 0, 0], ![0, 0, 0, 0, 0, 0, 0], ![0, 352962, 0, 0, 0, 0, 0]],
    ![![0, 0, 0, 0, 0, 0, 0], ![0, 0, 0, 0, 0, 13597100, 0], ![0, 0, 0, 0, 2282362, 0, 0], ![0, 0, 0, 0, 0, 0, 0], ![0, 0, 0, 0, 0, 0, 0], ![0, 0, 0, 0, 0, 0, 0], ![1526237, 0, 0, 0, 10191949, 0, 0]],
    ![![0, 0, 0, 0, 0, 0, 0], ![0, 0, 0, 0, 28128372, 0, 0], ![0, 0, 0, 0, 0, 0, 0], ![0, 0, 0, 0, 0, 0, 0], ![0, 0, 0, 0, 0, 0, 0], ![0, 0, 0, 0, 0, 0, 0], ![0, 0, 0, 0, 0, 0, 0]],
    ![![0, 0, 0, 0, 0, 0, 0], ![0, 0, 0, 13597100, 15061996, 0, 0], ![0, 0, 0, 0, 0, 0, 0], ![0, 0, 0, 0, 0, 0, 0], ![0, 0, 0, 0, 0, 0, 0], ![0, 0, 0, 0, 0, 0, 0], ![0, 0, 0, 0, 0, 0, 0]],
    ![![0, 0, 0, 0, 0, 0, 0], ![0, 0, 0, 0, 29189820, 0, 0], ![0, 0, 0, 0, 0, 0, 0], ![0, 0, 0, 0, 0, 0, 0], ![0, 0, 0, 0, 0, 0, 0], ![0, 0, 0, 0, 0, 0, 0], ![0, 0, 0, 0, 0, 0, 0]],
    ![![0, 0, 0, 0, 13611565, 0, 0], ![0, 12749698, 12799395, 0, 480234139, 0, 0], ![11329203, 0, 0, 0, 0, 0, 0], ![0, 0, 0, 0, 0, 0, 0], ![0, 0, 0, 0, 0, 0, 0], ![0, 0, 0, 0, 0, 0, 0], ![0, 0, 0, 0, 0, 0, 0]]]

/-- Acoplamiento que alcanza el mínimo de `E(S - 10)₊` (escalado por 697902060). -/
def P2 : Fin 7 → Fin 7 → Fin 7 → ℤ :=
  ![![![0, 0, 0, 0, 0, 0, 0], ![0, 0, 0, 0, 0, 0, 0], ![0, 0, 0, 0, 0, 0, 0], ![0, 0, 0, 0, 0, 0, 0], ![0, 0, 0, 0, 1045451, 0, 0], ![0, 0, 0, 0, 12869116, 0, 0], ![0, 0, 0, 0, 12621633, 0, 0]],
    ![![0, 0, 0, 0, 0, 0, 0], ![0, 0, 0, 0, 13717044, 0, 13349880], ![0, 0, 0, 0, 0, 0, 0], ![0, 0, 0, 0, 0, 0, 0], ![0, 0, 0, 0, 0, 0, 0], ![0, 0, 0, 0, 0, 0, 0], ![0, 0, 0, 0, 0, 0, 0]],
    ![![0, 0, 0, 0, 0, 0, 0], ![0, 0, 0, 0, 27597648, 0, 0], ![0, 0, 0, 0, 0, 0, 0], ![0, 0, 0, 0, 0, 0, 0], ![0, 0, 0, 0, 0, 0, 0], ![0, 0, 0, 0, 0, 0, 0], ![0, 0, 0, 0, 0, 0, 0]],
    ![![0, 0, 0, 0, 0, 0, 0], ![0, 0, 0, 0, 28128372, 0, 0], ![0, 0, 0, 0, 0, 0, 0], ![0, 0, 0, 0, 0, 0, 0], ![0, 0, 0, 0, 0, 0, 0], ![0, 0, 0, 0, 0, 0, 0], ![0, 0, 0, 0, 0, 0, 0]],
    ![![0, 0, 0, 0, 0, 0, 0], ![0, 0, 0, 0, 1450431, 13597100, 0], ![0, 0, 0, 0, 13611565, 0, 0], ![0, 0, 0, 0, 0, 0, 0], ![0, 0, 0, 0, 0, 0, 0], ![0, 0, 0, 0, 0, 0, 0], ![0, 0, 0, 0, 0, 0, 0]],
    ![![0, 0, 0, 0, 0, 0, 0], ![0, 0, 0, 0, 29189820, 0, 0], ![0, 0, 0, 0, 0, 0, 0], ![0, 0, 0, 0, 0, 0, 0], ![0, 0, 0, 0, 0, 0, 0], ![0, 0, 0, 0, 0, 0, 0], ![0, 0, 0, 0, 0, 0, 0]],
    ![![0, 0, 0, 0, 13611565, 0, 0], ![0, 522870, 13349880, 13597100, 464207355, 0, 0], ![0, 0, 0, 0, 0, 0, 0], ![784292, 12579790, 0, 0, 0, 0, 0], ![12071148, 0, 0, 0, 0, 0, 0], ![0, 0, 0, 0, 0, 0, 0], ![0, 0, 0, 0, 0, 0, 0]]]

def U1 : Fin 7 → ℤ := ![3, 4, 5, 5, 6, 7, 9]
def U2 : Fin 7 → ℤ := ![-6, -4, -4, -3, -2, -1, 0]
def U3 : Fin 7 → ℤ := ![-5, -5, -4, -3, -1, -1, 0]

theorem f_eq : f1 = (fun v => (F1 v : ℝ) / ((697902060 : ℤ) : ℝ)) ∧
    f2 = (fun v => (F2 v : ℝ) / ((697902060 : ℤ) : ℝ)) ∧ f3 = (fun v => (F3 v : ℝ) / ((697902060 : ℤ) : ℝ)) := by
  refine ⟨?_, ?_, ?_⟩ <;> funext v <;> simp [f1, f2, f3]

/-- Las marginales son leyes de probabilidad. -/
theorem f_pmf : (∀ v, 0 ≤ f1 v ∧ 0 ≤ f2 v ∧ 0 ≤ f3 v) ∧
    ∑ v, f1 v = 1 ∧ ∑ v, f2 v = 1 ∧ ∑ v, f3 v = 1 := by
  have h0 : ∀ v, 0 ≤ F1 v ∧ 0 ≤ F2 v ∧ 0 ≤ F3 v := by decide +kernel
  have s1 : ∑ v, F1 v = 697902060 := by decide +kernel
  have s2 : ∑ v, F2 v = 697902060 := by decide +kernel
  have s3 : ∑ v, F3 v = 697902060 := by decide +kernel
  refine ⟨fun v => ⟨div_nonneg (by exact_mod_cast (h0 v).1) (by norm_num),
    div_nonneg (by exact_mod_cast (h0 v).2.1) (by norm_num),
    div_nonneg (by exact_mod_cast (h0 v).2.2) (by norm_num)⟩, ?_, ?_, ?_⟩
  · simp only [f1, ← Finset.sum_div]
    rw [div_eq_one_iff_eq (by norm_num)]
    exact_mod_cast s1
  · simp only [f2, ← Finset.sum_div]
    rw [div_eq_one_iff_eq (by norm_num)]
    exact_mod_cast s2
  · simp only [f3, ← Finset.sum_div]
    rw [div_eq_one_iff_eq (by norm_num)]
    exact_mod_cast s3

/-- Las tres marginales son unimodales (modas en 6, 1 y 4). -/
theorem f_unimodal : EsUnimodal f1 ∧ EsUnimodal f2 ∧ EsUnimodal f3 := by
  obtain ⟨e1, e2, e3⟩ := f_eq
  rw [e1, e2, e3]
  refine ⟨unimodal_de_enteros F1 697902060 (by norm_num) 6 (by decide +kernel),
    unimodal_de_enteros F2 697902060 (by norm_num) 1 (by decide +kernel),
    unimodal_de_enteros F3 697902060 (by norm_num) 4 (by decide +kernel)⟩

/-- Hay acoplamientos (el enunciado principal no es vacío). -/
theorem existe_acople : ∃ π, EsAcople f1 f2 f3 π := by
  obtain ⟨e1, e2, e3⟩ := f_eq
  rw [e1, e2, e3]
  exact ⟨_, esAcople_de_enteros F1 F2 F3 697902060 P1 697902060 (by norm_num) (by norm_num)
    (by decide +kernel) (by decide +kernel) (by decide +kernel) (by decide +kernel)⟩

/-- **No existe la suma mínima en orden convexo** para estas marginales unimodales. -/
theorem no_existe_minimo : ¬ ∃ π, EsMinimoConvexo f1 f2 f3 π := by
  obtain ⟨e1, e2, e3⟩ := f_eq
  rw [e1, e2, e3]
  exact no_existe_minimo_de_enteros F1 F2 F3 697902060 P1 P2 697902060 U1 U2 U3 2 8 10 1 1 2
    (by norm_num) (by norm_num) (by norm_num) (by norm_num) (by norm_num) (by norm_num)
    (by decide +kernel) (by decide +kernel) (by decide +kernel) (by decide +kernel)
    (by decide +kernel) (by decide +kernel) (by decide +kernel) (by decide +kernel)
    (by decide +kernel) (by decide +kernel)

/-- Las tres marginales son **estrictamente** unimodales. -/
theorem f_estrictamenteUnimodal :
    EsEstrictamenteUnimodal f1 ∧ EsEstrictamenteUnimodal f2 ∧ EsEstrictamenteUnimodal f3 := by
  obtain ⟨e1, e2, e3⟩ := f_eq
  rw [e1, e2, e3]
  refine ⟨estrictamenteUnimodal_de_enteros F1 _ (by norm_num) 6 (by decide +kernel),
    estrictamenteUnimodal_de_enteros F2 _ (by norm_num) 1 (by decide +kernel),
    estrictamenteUnimodal_de_enteros F3 _ (by norm_num) 4 (by decide +kernel)⟩

end Estricta

/-! ### Chico

El contraejemplo unimodal más chico hallado (soporte `{0, …, 5}`; con `{0, …, 4}` no hubo):
pesos `(3,1,1,1,1,1)/8`, `(1,1,20,1,1,1)/25` y `(1,1,1,1,8,1)/13`.

Certificado: pesos en `k = 7` y `k = 8`; margen exacto `27/2600`. -/
namespace Chico

/-- Pesos enteros de las marginales: `fᵢ(v) = Fᵢ(v) / 2600`. -/
def F1 : Fin 6 → ℤ := ![975, 325, 325, 325, 325, 325]
def F2 : Fin 6 → ℤ := ![104, 104, 2080, 104, 104, 104]
def F3 : Fin 6 → ℤ := ![200, 200, 200, 200, 1600, 200]

/-- Las tres marginales, como funciones reales. -/
noncomputable def f1 : Fin 6 → ℝ := fun v => (F1 v : ℝ) / 2600
noncomputable def f2 : Fin 6 → ℝ := fun v => (F2 v : ℝ) / 2600
noncomputable def f3 : Fin 6 → ℝ := fun v => (F3 v : ℝ) / 2600

/-- Acoplamiento que alcanza el mínimo de `E(S - 7)₊` (escalado por 2600). -/
def P1 : Fin 6 → Fin 6 → Fin 6 → ℤ :=
  ![![![0, 0, 0, 0, 0, 0], ![0, 0, 0, 0, 0, 0], ![0, 0, 0, 0, 463, 200], ![0, 0, 0, 0, 104, 0], ![0, 0, 0, 0, 104, 0], ![0, 0, 104, 0, 0, 0]],
    ![![0, 0, 0, 0, 0, 0], ![0, 0, 0, 0, 0, 0], ![0, 0, 0, 0, 325, 0], ![0, 0, 0, 0, 0, 0], ![0, 0, 0, 0, 0, 0], ![0, 0, 0, 0, 0, 0]],
    ![![0, 0, 0, 0, 0, 0], ![0, 0, 0, 0, 0, 0], ![0, 0, 0, 0, 325, 0], ![0, 0, 0, 0, 0, 0], ![0, 0, 0, 0, 0, 0], ![0, 0, 0, 0, 0, 0]],
    ![![0, 0, 0, 0, 104, 0], ![0, 0, 0, 0, 0, 0], ![0, 0, 96, 54, 71, 0], ![0, 0, 0, 0, 0, 0], ![0, 0, 0, 0, 0, 0], ![0, 0, 0, 0, 0, 0]],
    ![![0, 0, 0, 0, 0, 0], ![0, 0, 0, 0, 104, 0], ![0, 200, 0, 21, 0, 0], ![0, 0, 0, 0, 0, 0], ![0, 0, 0, 0, 0, 0], ![0, 0, 0, 0, 0, 0]],
    ![![0, 0, 0, 0, 0, 0], ![0, 0, 0, 0, 0, 0], ![200, 0, 0, 125, 0, 0], ![0, 0, 0, 0, 0, 0], ![0, 0, 0, 0, 0, 0], ![0, 0, 0, 0, 0, 0]]]

/-- Acoplamiento que alcanza el mínimo de `E(S - 8)₊` (escalado por 2600). -/
def P2 : Fin 6 → Fin 6 → Fin 6 → ℤ :=
  ![![![0, 0, 0, 0, 0, 0], ![0, 0, 0, 0, 0, 0], ![0, 0, 0, 0, 538, 200], ![0, 0, 0, 0, 100, 0], ![0, 0, 0, 0, 104, 0], ![0, 0, 0, 33, 0, 0]],
    ![![0, 0, 0, 0, 0, 0], ![0, 0, 0, 0, 0, 0], ![0, 0, 0, 0, 325, 0], ![0, 0, 0, 0, 0, 0], ![0, 0, 0, 0, 0, 0], ![0, 0, 0, 0, 0, 0]],
    ![![0, 0, 0, 0, 0, 0], ![0, 0, 0, 0, 0, 0], ![0, 0, 0, 0, 325, 0], ![0, 0, 0, 0, 0, 0], ![0, 0, 0, 0, 0, 0], ![0, 0, 0, 0, 0, 0]],
    ![![0, 0, 0, 0, 0, 0], ![0, 0, 0, 0, 87, 0], ![0, 0, 0, 167, 0, 0], ![0, 0, 0, 0, 0, 0], ![0, 0, 0, 0, 0, 0], ![71, 0, 0, 0, 0, 0]],
    ![![0, 0, 0, 0, 104, 0], ![0, 0, 0, 0, 17, 0], ![0, 0, 200, 0, 0, 0], ![0, 4, 0, 0, 0, 0], ![0, 0, 0, 0, 0, 0], ![0, 0, 0, 0, 0, 0]],
    ![![0, 0, 0, 0, 0, 0], ![0, 0, 0, 0, 0, 0], ![129, 196, 0, 0, 0, 0], ![0, 0, 0, 0, 0, 0], ![0, 0, 0, 0, 0, 0], ![0, 0, 0, 0, 0, 0]]]

def U1 : Fin 6 → ℤ := ![3, 3, 4, 6, 7, 8]
def U2 : Fin 6 → ℤ := ![-6, -5, -3, -3, -2, 0]
def U3 : Fin 6 → ℤ := ![-5, -4, -3, -2, 0, 0]

theorem f_eq : f1 = (fun v => (F1 v : ℝ) / ((2600 : ℤ) : ℝ)) ∧
    f2 = (fun v => (F2 v : ℝ) / ((2600 : ℤ) : ℝ)) ∧ f3 = (fun v => (F3 v : ℝ) / ((2600 : ℤ) : ℝ)) := by
  refine ⟨?_, ?_, ?_⟩ <;> funext v <;> simp [f1, f2, f3]

/-- Las marginales son leyes de probabilidad. -/
theorem f_pmf : (∀ v, 0 ≤ f1 v ∧ 0 ≤ f2 v ∧ 0 ≤ f3 v) ∧
    ∑ v, f1 v = 1 ∧ ∑ v, f2 v = 1 ∧ ∑ v, f3 v = 1 := by
  have h0 : ∀ v, 0 ≤ F1 v ∧ 0 ≤ F2 v ∧ 0 ≤ F3 v := by decide +kernel
  have s1 : ∑ v, F1 v = 2600 := by decide +kernel
  have s2 : ∑ v, F2 v = 2600 := by decide +kernel
  have s3 : ∑ v, F3 v = 2600 := by decide +kernel
  refine ⟨fun v => ⟨div_nonneg (by exact_mod_cast (h0 v).1) (by norm_num),
    div_nonneg (by exact_mod_cast (h0 v).2.1) (by norm_num),
    div_nonneg (by exact_mod_cast (h0 v).2.2) (by norm_num)⟩, ?_, ?_, ?_⟩
  · simp only [f1, ← Finset.sum_div]
    rw [div_eq_one_iff_eq (by norm_num)]
    exact_mod_cast s1
  · simp only [f2, ← Finset.sum_div]
    rw [div_eq_one_iff_eq (by norm_num)]
    exact_mod_cast s2
  · simp only [f3, ← Finset.sum_div]
    rw [div_eq_one_iff_eq (by norm_num)]
    exact_mod_cast s3

/-- Las tres marginales son unimodales (modas en 0, 2 y 4). -/
theorem f_unimodal : EsUnimodal f1 ∧ EsUnimodal f2 ∧ EsUnimodal f3 := by
  obtain ⟨e1, e2, e3⟩ := f_eq
  rw [e1, e2, e3]
  refine ⟨unimodal_de_enteros F1 2600 (by norm_num) 0 (by decide +kernel),
    unimodal_de_enteros F2 2600 (by norm_num) 2 (by decide +kernel),
    unimodal_de_enteros F3 2600 (by norm_num) 4 (by decide +kernel)⟩

/-- Hay acoplamientos (el enunciado principal no es vacío). -/
theorem existe_acople : ∃ π, EsAcople f1 f2 f3 π := by
  obtain ⟨e1, e2, e3⟩ := f_eq
  rw [e1, e2, e3]
  exact ⟨_, esAcople_de_enteros F1 F2 F3 2600 P1 2600 (by norm_num) (by norm_num)
    (by decide +kernel) (by decide +kernel) (by decide +kernel) (by decide +kernel)⟩

/-- **No existe la suma mínima en orden convexo** para estas marginales unimodales. -/
theorem no_existe_minimo : ¬ ∃ π, EsMinimoConvexo f1 f2 f3 π := by
  obtain ⟨e1, e2, e3⟩ := f_eq
  rw [e1, e2, e3]
  exact no_existe_minimo_de_enteros F1 F2 F3 2600 P1 P2 2600 U1 U2 U3 2 7 8 1 1 2
    (by norm_num) (by norm_num) (by norm_num) (by norm_num) (by norm_num) (by norm_num)
    (by decide +kernel) (by decide +kernel) (by decide +kernel) (by decide +kernel)
    (by decide +kernel) (by decide +kernel) (by decide +kernel) (by decide +kernel)
    (by decide +kernel) (by decide +kernel)

end Chico


/-! ## Contraste: un caso donde el mínimo SÍ existe -/

/-! ### Binomiales

Marginales `Bin(2, 3/10)`, `Bin(3, 1/2)` y `Bin(4, 1/5)` (todas log-cóncavas).

La suma mínima tiene ley P(S=2) = 127/1250, P(S=3) = 1121/1250, P(S=4) = 1/625. -/
namespace Binomiales

def F1 : Fin 3 → ℤ := ![2450, 2100, 450]
def F2 : Fin 4 → ℤ := ![625, 1875, 1875, 625]
def F3 : Fin 5 → ℤ := ![2048, 2048, 768, 128, 8]
noncomputable def f1 : Fin 3 → ℝ := fun v => (F1 v : ℝ) / 5000
noncomputable def f2 : Fin 4 → ℝ := fun v => (F2 v : ℝ) / 5000
noncomputable def f3 : Fin 5 → ℝ := fun v => (F3 v : ℝ) / 5000

/-- Acoplamiento minimal (escalado por 5000). -/
def P : Fin 3 → Fin 4 → Fin 5 → ℤ :=
  ![![![0, 0, 0, 128, 8], ![0, 0, 729, 0, 0], ![0, 960, 0, 0, 0], ![625, 0, 0, 0, 0]],
    ![![0, 0, 39, 0, 0], ![508, 638, 0, 0, 0], ![915, 0, 0, 0, 0], ![0, 0, 0, 0, 0]],
    ![![0, 450, 0, 0, 0], ![0, 0, 0, 0, 0], ![0, 0, 0, 0, 0], ![0, 0, 0, 0, 0]]]

/-- Potenciales de Kantorovich, uno por cada `k < 12` (escalados por 1). -/
def U1 : Fin 12 → Fin 3 → ℤ :=
  ![![-2, -1, 0],
    ![-2, -1, 0],
    ![-2, -1, 0],
    ![0, 0, 0],
    ![0, 0, 0],
    ![0, 0, 0],
    ![0, 0, 0],
    ![0, 0, 0],
    ![0, 0, 0],
    ![0, 0, 0],
    ![0, 0, 0],
    ![0, 0, 0]]

def U2 : Fin 12 → Fin 4 → ℤ :=
  ![![-3, -2, -1, 0],
    ![-3, -2, -1, 0],
    ![-3, -2, -1, 0],
    ![0, 0, 0, 0],
    ![0, 0, 0, 0],
    ![0, 0, 0, 0],
    ![0, 0, 0, 0],
    ![0, 0, 0, 0],
    ![0, 0, 0, 0],
    ![0, 0, 0, 0],
    ![0, 0, 0, 0],
    ![0, 0, 0, 0]]

def U3 : Fin 12 → Fin 5 → ℤ :=
  ![![5, 6, 7, 8, 9],
    ![4, 5, 6, 7, 8],
    ![3, 4, 5, 6, 7],
    ![0, 0, 0, 0, 1],
    ![0, 0, 0, 0, 0],
    ![0, 0, 0, 0, 0],
    ![0, 0, 0, 0, 0],
    ![0, 0, 0, 0, 0],
    ![0, 0, 0, 0, 0],
    ![0, 0, 0, 0, 0],
    ![0, 0, 0, 0, 0],
    ![0, 0, 0, 0, 0]]

theorem f_eq : f1 = (fun v => (F1 v : ℝ) / ((5000 : ℤ) : ℝ)) ∧
    f2 = (fun v => (F2 v : ℝ) / ((5000 : ℤ) : ℝ)) ∧ f3 = (fun v => (F3 v : ℝ) / ((5000 : ℤ) : ℝ)) := by
  refine ⟨?_, ?_, ?_⟩ <;> funext v <;> simp [f1, f2, f3]

/-- Las marginales suman uno. -/
theorem f_masa : ∑ v, F1 v = 5000 ∧ ∑ v, F2 v = 5000 ∧ ∑ v, F3 v = 5000 := by
  refine ⟨?_, ?_, ?_⟩ <;> decide +kernel

/-- **Existe la suma mínima en orden convexo**, y la da el acoplamiento `P / 5000`. -/
theorem existe_minimo :
    EsMinimoConvexo f1 f2 f3 (fun a b c => (P a b c : ℝ) / ((5000 : ℤ) : ℝ)) := by
  obtain ⟨e1, e2, e3⟩ := f_eq
  rw [e1, e2, e3]
  exact es_minimo_de_enteros F1 F2 F3 5000 P 5000 U1 U2 U3 1
    (by norm_num) (by norm_num) (by norm_num)
    (by decide +kernel) (by decide +kernel) (by decide +kernel) (by decide +kernel)
    (by decide +kernel) (by decide +kernel)

end Binomiales


/-! ### Chequeo de axiomas -/

#print axioms PicoMeseta.no_existe_minimo
#print axioms PicoMeseta.f_unimodal
#print axioms PicoMeseta.f_pmf
#print axioms Estricta.no_existe_minimo
#print axioms Estricta.f_unimodal
#print axioms Estricta.f_estrictamenteUnimodal
#print axioms Chico.no_existe_minimo
#print axioms Chico.f_unimodal
#print axioms Binomiales.existe_minimo
#print axioms cx_de_stoploss
#print axioms es_minimo_de_certificados

end OrdenConvexo
