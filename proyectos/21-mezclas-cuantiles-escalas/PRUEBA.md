# Contraejemplo a las versiones (i) y (iii) de la Conjetura de Chen–Liu–Liu–Wang (n = 2)

Autor: Amadeo Rodríguez Ribas (FCE-UBA, ORCID 0009-0006-9363-9605). La IA se usó para explorar ideas, hacer las cuentas y escribir el certificado en Lean.
Fecha: 2026-12-03. Marcas: **[D]** demostrado en papel, **[N]** numérico, **[L]** en Lean.

## 0. Enunciado de la fuente

Chen, Liu, Liu y Wang, *Ordering and inequalities for mixtures on risk aggregation*, Math. Finance 32 (2022), doi:10.1111/mafi.12323. En arXiv:2007.12338 v2 (fuente TeX, `\label{conj4}`) es la Conjecture 1 de la Sección 9. Según He (Zenodo 2026), en la versión publicada es la Conjetura 9.1; no la leí. Texto:

> For Λ ∈ Q_n and F ∈ M_D^n, we have D_n(F) ⊂ D_n(Λ ⊗ F). Weaker versions of this conjecture are:
> (i) For F ∈ M_D, and λ, γ ∈ R_+^n, if γ ≺ λ, then D_n(F^{λ_1},…,F^{λ_n}) ⊂ D_n(F^{γ_1},…,F^{γ_n}).
> (ii) For F_1,…,F_n ∈ M_D, D_n(F_1,…,F_n) ⊂ D_n(F,…,F) where F^{-1} = (1/n) Σ F_i^{-1}.
> (iii) For F ∈ M_D and (λ_1,…,λ_n) ∈ Δ_n, D_n(F^{nλ_1},…,F^{nλ_n}) ⊂ D_n(F,…,F).

Ahí, F^λ es la ley de λX con X ~ F, y M_D es la clase de leyes con densidad decreciente en su soporte. Leemos "decreciente" como **no creciente**: los ejemplos de §3 (escalonado) y §3b (uniforme) lo necesitan; el de §2 (U²) es estrictamente decreciente. Los autores observan que "Both (i) and (ii) imply (iii)".

He (Zenodo, doi:10.5281/zenodo.24669508, 30/11/2026) refuta la principal y (ii) con dos leyes distintas, con la misma técnica de un átomo, y deja (i) y (iii) explícitamente "unresolved".

## 1. Lema (masa atómica máxima) [D]

Sean G_1, G_2 leyes con densidades g_1, g_2 y sea c ∈ ℝ. Entonces
  sup { P(X+Y = c) : X ~ G_1, Y ~ G_2 } = m(G_1, G_2; c) := ∫ min(g_1(x), g_2(c − x)) dx,
y el supremo se alcanza.

*Prueba.* (≤) Sea μ(B) = P(X ∈ B, X + Y = c). Entonces μ ≤ G_1, y la imagen de μ por x ↦ c − x es P(Y ∈ ·, X+Y = c) ≤ G_2. Así μ tiene densidad ≤ g_1(x) y ≤ g_2(c−x), y su masa es ≤ ∫ min.
(≥) Sea μ la medida de densidad min(g_1(x), g_2(c−x)). Los restos G_1 − μ y G_2 − (c − ·)_#μ son medidas positivas de igual masa 1 − |μ|. Ponemos Y = c − X sobre μ y acoplamos los restos de manera independiente. Entonces P(X+Y=c) ≥ |μ|, y por (≤) vale la igualdad. □

Consecuencia: si m(G_1, G_2; c) > m(H_1, H_2; c), la ley T de X+Y construida en (≥) está en D_2(G_1,G_2) y no está en D_2(H_1,H_2).

## 2. Teorema [D; núcleo algebraico en L]

Sea F la ley de U², con U ~ U[0,1]: F(x) = √x y densidad f(x) = 1/(2√x) en (0,1], continua y estrictamente decreciente. Sean a ∈ (0,2) con a ≠ 1, b = 2 − a y c ∈ (0, min(a, b)]. (La versión anterior decía min(a,1), que está mal para a > 1: con a = 1,5 y c = 0,8 la forma cerrada da 0,535, pero la masa verdadera es 0,283. Corrección de la revisión a84d308.) Entonces
  m(F^a, F^b; c) = √(2c) · (√(1+s) − 1)/s,  con s = √(ab) ∈ (0,1),
  m(F, F; c) = (2 − √2) √c,
y la primera es estrictamente mayor. Por lo tanto D_2(F^a, F^{2−a}) ⊄ D_2(F, F) para todo a ≠ 1.

Es decir, la versión (iii) falla con n = 2 para **todo** λ = (a/2, 1 − a/2) ≠ (1/2, 1/2). La versión (i) falla con λ = (a, 2 − a) y γ = (1, 1) ≺ λ. La conjetura principal falla con Λ = (1/2) 𝟙𝟙ᵀ, porque la mezcla de cuantiles de (F^a, F^b) es (F, F). Así se obtiene, para la principal, un contraejemplo dentro de una familia de escala.

*Prueba.*
- **Derecha.** Como f es decreciente y c ≤ min(a,b) ≤ 1, para x < c/2 vale c − x > x, así que min(f(x), f(c−x)) = f(c−x). Por simetría, m = 2(F(c) − F(c/2)) = 2√c(1 − 1/√2) = (2 − √2)√c.
- **Izquierda.** F^a tiene densidad (1/2) a^{-1/2} x^{-1/2} en (0,a] y F^b tiene (1/2) b^{-1/2} y^{-1/2} en (0,b]. Como c ≤ a y c ≤ b, todo x ∈ (0,c) cae en los dos soportes. La primera densidad es mayor que la segunda en c − x si y sólo si ax < b(c − x), es decir, x < x* := bc/2, porque a + b = 2. Entonces
  m = [F^b(c) − F^b(c − x*)] + [F^a(c) − F^a(x*)] = √(c/b) − √(ac/(2b)) + √(c/a) − √(bc/(2a)),
  usando c − x* = ac/2.
- **Simplificación.** Con u = √a, v = √b se tiene u² + v² = 2 y m/√c = (√2(u+v) − 2)/(√2 uv). Con s = uv vale (u+v)² = 2 + 2s, y queda m/√c = √2(√(1+s) − 1)/s.
- **Comparación.** Con t = √(1+s) ∈ (1, √2) se tiene (√(1+s) − 1)/s = 1/(t + 1) > 1/(√2 + 1) = √2 − 1 cuando s < 1. Así m/√c > √2(√2 − 1) = 2 − √2. Por AM-GM, s = √(ab) < 1 si a ≠ b. □

Lean (`lean/Contraejemplo.lean`): `izquierda_gt_derecha` prueba la desigualdad entre las dos formas cerradas para todo a ∈ (0,2) con a ≠ 1. La reducción de la medida a las formas cerradas (Lema 1 y las integrales) está en papel.

## 3. Ejemplo escalonado, con densidad acotada [D, exacto]

Sea f = 2 en [0, 1/4) y f = 2/3 en [1/4, 1] (f es decreciente y su masa es 1/2 + 1/2 = 1). Tomamos a = 1/2, b = 3/2, c = 1/2, o sea λ = (1/4, 3/4).
- **Derecha:** 2(F(1/2) − F(1/4)) = 2 · (2/3)(1/4) = 1/3.
- **Izquierda:** X = Z/2 tiene densidad 4 en [0,1/8) y 4/3 en [1/8,1/2); Y = 3Z/2 tiene 4/3 en [0,3/8) y 4/9 en [3/8,3/2).
  - Para x ∈ [0,1/8): min(4, 4/9) = 4/9.
  - Para x ∈ [1/8,1/2): c − x ∈ (0,3/8], y min(4/3, 4/3) = 4/3.
  - Total: (4/9)(1/8) + (4/3)(3/8) = 1/18 + 1/2 = 5/9 > 1/3.
- Lectura directa: con probabilidad 1/2, Z_1 ≥ 1/4 y Z_2 = (1 − Z_1)/3 (que tiene la ley de Z restringida a [0,1/4]), y entonces X + Y = 1/2 exactamente. En D_2(F, F) la masa en 1/2 es a lo sumo 1/3.

## 3b. Con F uniforme: dos átomos [D, exacto]

Sea F = U[0,1], a = 2/3 y b = 4/3, o sea λ = (1/3, 2/3). Los átomos son c₁ = 2/3 y c₂ = 5/4, y S = {X+Y ∈ {2/3, 5/4}}.

**Izquierda (X ~ U[0,2/3] con densidad 3/2; Y ~ U[0,4/3] con densidad 3/4).** Partimos X en dos medidas de densidad 3/4 sobre [0,2/3]. Esto necesita una moneda independiente, que se permite.
- Sobre la primera, Y = 2/3 − X. Así Y cubre [0,2/3] con densidad 3/4 y la masa es 1/2.
- Sobre la parte de la segunda con X ∈ [0,7/12], Y = 5/4 − X ∈ [2/3,5/4], con densidad 3/4 y masa 7/16.
- Los restos son X ∈ [7/12,2/3] e Y ∈ [5/4,4/3], los dos de masa 1/16, y se acoplan como sea.
Entonces P(S) ≥ 1/2 + 7/16 = 15/16.

**Derecha (U, V ~ U[0,1], cualquier acoplamiento).**
- Sobre S ∩ {U > 2/3} no puede ser U + V = 2/3, así que V = 5/4 − U ∈ [1/4, 7/12).
- Sobre S ∩ {U < 1/4} no puede ser U + V = 5/4, así que V = 2/3 − U ∈ (5/12, 2/3].
Los dos eventos son disjuntos y en ambos V ∈ [1/4, 2/3]. Por eso
  P(S ∩ {U>2/3}) + P(S ∩ {U<1/4}) ≤ P(V ∈ [1/4,2/3]) = 5/12,
mientras que P(U>2/3) + P(U<1/4) = 7/12. Así P(Sᶜ) ≥ 1/6 y P(S) ≤ 5/6 < 15/16.

**Consecuencias.**
- D_2(U[0,2/3], U[0,4/3]) ⊄ D_2(U[0,1], U[0,1]).
- Es un contraejemplo a (iii), a (i) y a la principal (con Λ = 𝟙𝟙ᵀ/2), con F **uniforme**.
- Responde de manera negativa, para n = 2 y Λ = 𝟙𝟙ᵀ/2, la primera pregunta de la Sección 9 de la fuente: "whether the same conclusion holds for n = 2" para uniformes. Allí la Prop. 2 cubre n ≥ 3.
- El LP de celdas (`exp02`, grillas 1/36, 1/72, 1/144) da exactamente estos valores: máx P(S) es 15/16 a la izquierda y 5/6 a la derecha. Las dos cotas son ajustadas.

## 4. Verificación numérica [N]

- `exp03_exacto.py`: búsqueda exacta en racionales, con dos escalones y denominador 12. Hay 2578 casos con izquierda > derecha.
- `exp04_salida.txt`: la forma cerrada del §2 coincide con la cuadratura (mpmath, 30 dígitos), por ejemplo a = 1/2, c = 1/2: 0,422651 = √(1/2)·√2(√(1+√3/2) − 1)/(√3/2).
- `exp02`: el LP de vectores de masas atómicas (varios átomos) encuentra la misma clase de ejemplos, también con F uniforme y dos átomos.

## 5. Qué queda abierto

- (iii) y (i) con n ≥ 3: **resuelto después, también falsas**, ver `PRUEBA_n3.md`. Nota original: el argumento de un átomo no se traslada directamente, porque con n ≥ 3 y densidades decrecientes D_n(F,…,F) suele contener mezclas conjuntas (condición media-longitud de Wang–Wang 2016).
- Otros λ con F uniforme y n = 2: el ejemplo de §3b es sólo λ = (1/3, 2/3); falta ver para qué λ vale el argumento de dos átomos.
