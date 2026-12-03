# R11, adenda: la caracterización vale con sup R_v para toda v ∈ 𝒰(ℝ)

Autor: Amadeo Rodríguez Ribas (FCE-UBA, ORCID 0009-0006-9363-9605). La IA se usó para explorar ideas y buscar literatura.
Fecha: 2026-12-03. Marcas: **[D]** demostrado en papel, **[N]** chequeo numérico, **[C]** abierto.

Este archivo resuelve la [C] que quedó en `PRUEBA.md` §3, Corolario 3.5: qué pasa si R_v es discontinua y b*(v) < sup R_v. No modifica `PRUEBA.md`, que está en revisión; todo lo que dice `PRUEBA.md` sigue siendo cierto. Lo que cambia es esto:
- la caracterización correcta es con **sup R_v** (puntual), para **toda** v ∈ 𝒰(ℝ);
- cuando b*(v) < sup R_v **falla la recíproca** "b*(v)-Meyer ⇒ v-Meyer". El Teorema 3.3 de `PRUEBA.md` (v-Meyer ⇒ b*(v)-Meyer) sigue siendo cierto, pero no es óptimo. (Redacción precisada el 2026-12-03, según la revisión.)

Todo el archivo supone, como la fuente (l. 261), que (Ω, 𝓕, ℙ) es **sin átomos**. Es esencial: ver `PRUEBA.md`, Observación 3.3a.

## 1. Lema 3.2' (paso puntual, sin intervalo) [D]

**Enunciado.** Sea (Ω, 𝓕, ℙ) sin átomos. Sean v ∈ 𝒰(ℝ) (sólo dos veces derivable), x₀ ∈ ℝ y γ < R_v(x₀). Sean a < b, p ∈ [0,1], A = (1−p)δ_a + pδ_b y z > CE_γ(A). Entonces, para toda v-Meyer ρ, toda H de soporte compacto y todo q ∈ (0,1]:
ρ((1−q)H + qA) ≥ ρ((1−q)H + qδ_z).

*Prueba.*
0. **Caso trivial.** Si z ≥ b, entonces A ≤_st δ_z y alcanza la antitonía. En lo que sigue, a ≤ CE_γ(A) < z < b. (Agregado el 2026-12-03, según la revisión.)
1. **Paso elemental.** Para s > 0 sea π_s ∈ (0,1) definido por π_s v(x₀+s) + (1−π_s) v(x₀−s) = v(x₀). Sea S_s la ley de dos puntos {−s, +s} con probabilidades 1−π_s y π_s.
   - Entonces CE_v(x₀ + S_s) = x₀. Por el Lema `lem:certainty`(a) de la fuente, x₀ + S_s ≤_v δ_{x₀}.
   - Como en el Lema 3.1 de `PRUEBA.md`, sumar una parte común y trasladar por x₀ − y da ρ((1−q)H + q(y + S_s)) ≥ ρ((1−q)H + qδ_y) para todo y.
   - Esto no usa ningún intervalo donde R_v sea grande. Sólo usa v en x₀ ± s.
2. **El paso es una submartingala en la escala γ.**
   - Taylor con resto de Peano en x₀ (v es dos veces derivable en x₀) da π_s = ½ + R_v(x₀)s/4 + o(s).
   - Con φ = φ_γ (φ''/φ' = −γ): E φ(S_s) − φ(0) = φ'(0)·s²(R_v(x₀) − γ)/2 + o(s²) > 0 para s chico.
   - Es decir, CE_γ(S_s) > 0. Fijamos un s así.
3. **Cadena.** Usamos la grilla uniforme z + sℤ. Sea a' el primer punto de la grilla ≥ a y b' el primer punto ≥ b (así a ≤ a' < a+s y b ≤ b' < b+s). Sea Z_n la cadena que parte de z, da pasos S_s y queda absorbida en a' y en b'.
   - Por el paso 1, aplicado a cada átomo interior, ρ((1−q)H + q·ley(Z_{n+1})) ≥ ρ((1−q)H + q·ley(Z_n)) ≥ … ≥ ρ((1−q)H + qδ_z).
   - φ(Z_n) es una submartingala acotada y la cadena se absorbe casi seguramente. Por parada opcional, P(absorción en b') ≥ p_∞(s) := (φ(z) − φ(a'))/(φ(b') − φ(a')).
   - p_∞(s) → (φ(z) − φ(a))/(φ(b) − φ(a)) cuando s → 0, y ese límite es > p porque z > CE_γ(A). Así que, para s chico y n finito, P(Z_n = b') ≥ p.
4. **Conclusión.** Ley(Z_n) tiene soporte en [a', b'] ⊂ [a, ∞) y masa ≥ p en b' ≥ b, así que A ≤_st ley(Z_n). Por antitonía, ρ((1−q)H + qA) ≥ ρ((1−q)H + q·ley(Z_n)) ≥ ρ((1−q)H + qδ_z). □

## 2. Teorema 3.3' [D]

**Enunciado.** Sean (Ω, 𝓕, ℙ) sin átomos, v ∈ 𝒰(ℝ) y s̄ := sup_ℝ R_v ∈ (−∞, ∞].
- (i) Si s̄ < ∞: ρ es v-Meyer ⇔ ρ es s̄-SD-consistente.
- (ii) Si s̄ = ∞: las únicas v-Meyer son ρ(0) − ess inf X.

*Prueba.*
- ⇒: es la prueba del Teorema 3.3 de `PRUEBA.md` (pasos 1–6 y la parte (ii)), con el Lema 3.2' en lugar del Lema 3.2. Esa prueba sólo usa el Lema 3.2 con niveles γ < β ≤ s̄, y para cada γ < s̄ hay un x₀ con R_v(x₀) > γ.
- ⇐ en (i): si R_v ≤ s̄, entonces 𝒰_{𝔢_s̄} ⊆ 𝒰_v, así que ≤_v ⊆ ≤_s̄ (fuente, l. 1006). □

Con esto ya no hacen falta b*(v) ni el argumento de Baire de `PRUEBA.md`.

## 3. Si b*(v) < sup R_v, falla la recíproca b*(v)-Meyer ⇒ v-Meyer [D]

El Teorema 3.3 de `PRUEBA.md` (v-Meyer ⇒ b*(v)-Meyer) sigue siendo cierto. Lo que muestra esta sección es que no es óptimo.

**Proposición.** Si R_v(x₀) > β para algún x₀, la medida entrópica ρ_β(X) = (1/β) log E e^{−βX} (−E X si β = 0) es β-Meyer pero **no** es v-Meyer.

*Prueba.*
1. ρ_β es β-Meyer porque 𝔢_β ∈ 𝒰_{𝔢_β}.
2. Con S_s como arriba y c_s := CE_v(x₀ + S_s) = x₀, vale x₀ + S_s ≤_v δ_{x₀}.
3. Pero CE_β(x₀ + S_s) − x₀ = s²(R_v(x₀) − β)/2 + o(s²) > 0 para s chico. Entonces ρ_β(x₀ + S_s) < ρ_β(δ_{x₀}), y se viola la v-consistencia. □

**Existencia de v con b*(v) < sup R_v.** Sea g una derivada de Pompeiu: g = F' para una F derivable, g ≥ 0, g = 0 en un conjunto denso y g ≢ 0 (Pompeiu 1907). Ponemos v' := e^{−F} y v(x) := ∫_0^x v'.
- **Extensión a ℝ.** La construcción clásica vive en un intervalo compacto. Sea f(x) = Σ_n a_n (x − q_n)^{1/3}, con (q_n) una enumeración de ℚ ∩ [0,1] y a_n > 0 sumables. Sea P := f^{-1} : [f(0), f(1)] → [0,1]. P es derivable, con P' = 1/f'(P) ≥ 0, y P' = 0 en los puntos f(q_n), que son densos. Como 0 y 1 son racionales, P' = 0 en los dos extremos.
- Trasladamos y reescalamos a [0, 1] y pegamos periódicamente: F(x) := k·P̃(1) + P̃(x − k) en [k, k+1]. En los enteros, las dos derivadas laterales valen 0, así que F es derivable en ℝ, con g := F' ≥ 0, ceros densos y g ≢ 0. (Agregado el 2026-12-03, según la revisión.)
- v' es derivable, con v'' = −g v', así que v ∈ 𝒰(ℝ) y R_v = g.
- {g ≥ c} no contiene intervalos para ningún c > 0, porque el cero de g es denso. Como g ≥ 0, b*(v) = 0 < sup g.
- Por la Proposición con β = 0, −E es 0-Meyer (SSD-consistente) pero no v-Meyer.
- Para esta v: v-Meyer = (sup g)-Meyer ⊊ 0-Meyer = b*(v)-Meyer.

## 4. Chequeo numérico [N] (`experimentos/exp02_paso_puntual.py`, salida en `exp02_salida.txt`)

Datos: R_v = −√(1+x²) y x₀ = 0, donde R_v(x₀) = −1.
- CE_γ(S_s) coincide con s²(R_v(x₀) − γ)/2 para γ ∈ {−1.2, −1.05, −1.01} y s ∈ {0.2, …, 0.02}. Por ejemplo, γ = −1.05 y s = 0.05 dan 6.223e−5 contra 6.25e−5.
- Cadena uniforme con s = 0.05, A = ±4 y z = CE_{−1.05}(A) + 0.01: queda a' = −3.9999 ≥ −4 y b' = 4.0001 ≥ 4. Con n = 2269 pasos, P(b') = 0.500016 ≥ ½.

## 5. Números de teorema de Shaked y Shanthikumar (2007), de fuentes abiertas

No tengo el libro. Los números salen de trabajos que lo citan con el enunciado; la fuente TeX de cada uno se bajó de arXiv el 2026-12-03:
- **Theorem 4.A.6.** arXiv:2610.37025 lo cita textualmente como "[SS07, Theorem 4.A.6]": (1) X ≤_icx Y ⇔ existe Z con X ≤_st Z ≤_cx Y; (2) X ≤_icx Y ⇔ existe Z con X ≤_cx Z ≤_st Y.
  - En `PRUEBA.md` §3, paso 2, se usa (1) con −φ(Y) ≤_icx −φ(X).
- **Theorem 3.A.4** (teorema de Strassen: X ≤_cx Y ⇔ existe un acoplamiento con X = E[Y | X]):
  - arXiv:2502.17803 lo cita como "Strassen's theorem (see, e.g., Theorem 3.A.4 of [SS07])", seguido de la forma E[X''|X'] = X'. Esa línea está en una prueba comentada de la fuente TeX, no en el texto compilado.
  - arXiv:2402.13355 lo cita como "Theorems 3.A.4 and 4.A.35" para la equivalencia entre ≤_cx y la representación Y =_d W + Z con E[Z|W] = 0.
- También aparecen 4.A.5 (representación supermartingala de ≤_icx, en 2402.13355) y 4.A.3. No los uso.
- Confianza: alta para 4.A.6, porque hay una cita textual con enunciado. Alta para 3.A.4, por dos citas independientes que coinciden. Sin verificar contra el libro.

## Referencias
- C. Laudagé, F.-B. Liebrich, *Meyer risk measures*, arXiv:2509.24747 v2 (2025).
- D. Pompeiu, Sur les fonctions dérivées, *Math. Ann.* 63 (1907) 326–332, doi:10.1007/BF01449201.
- M. Shaked, J. G. Shanthikumar, *Stochastic Orders*, Springer (2007), doi:10.1007/978-0-387-34675-5.
- Citas secundarias de los números de teorema: arXiv:2610.37025, arXiv:2502.17803, arXiv:2402.13355.
