# R11: las medidas v-Meyer son γ-SD-consistentes para casi toda v (lema de ventanas)

Autor: Amadeo Rodríguez Ribas (FCE-UBA, ORCID 0009-0006-9363-9605). La IA se usó para explorar ideas y buscar literatura.
Fecha: 2026-12-03. Marcas: **[D]** demostrado en papel, **[C]** conjetura o abierto.

## 0. Fuente y enunciado

Laudage & Liebrich, *Meyer risk measures*, arXiv:2509.24747 v2. Leí la fuente TeX. En la §5.2, después del Theorem `thm:MARA`, dicen: "Whether there exist v-Meyer risk measures that are not also λ-SD-consistent for some λ ∈ ℝ remains open, although our results tentatively suggest that none do."

Marco de la fuente:
- 𝒳 = L^∞.
- Una medida de riesgo es monetaria: antítona y cash-aditiva, ρ(X + c) = ρ(X) − c.
- v ∈ 𝒰(ℝ) es C² con v' > 0, y R_v = −v''/v'.
- 𝒰_v = {u ∈ 𝒰(ℝ) : R_u ≥ R_v en todo ℝ}.
- X ≤_v Y si E u(X) ≤ E u(Y) para toda u ∈ 𝒰_v.
- λ-SD es el caso v = 𝔢_λ, con R ≡ λ.
- ρ es v-Meyer si X ≤_v Y ⇒ ρ(X) ≥ ρ(Y).

Lo que la fuente ya da:
- Si R_v ≥ γ en todo ℝ, todo v-Meyer es γ-Meyer (l. 1036, comparación directa de 𝒰_v ⊆ 𝒰_γ).
- Si liminf R_v = ∞ en alguna cola, sólo queda la medida del peor caso (Thm `thm:unbounded`). La prueba de ese teorema usa traslaciones (l. 1504–1511).

## 1. Lema de ventanas [D]

**Lema.** Sean ρ una medida de riesgo v-Meyer, γ ∈ ℝ y K > 0. Supongamos que existe m ∈ ℝ con R_v ≥ γ en [m − K, m + K]. Entonces, para todo X, Y ∈ 𝒳 con valores en [−K, K], X ≤_γ Y implica ρ(X) ≥ ρ(Y).

*Prueba.* Mostramos primero que X + m ≤_v Y + m. Sea u ∈ 𝒰_v y sea w(x) = u(x + m). En [−K, K] vale R_w(x) = R_u(x+m) ≥ R_v(x+m) ≥ γ.

Extendemos w restringida a [−K,K] a una w̃ ∈ 𝒰(ℝ) con R_w̃ ≥ γ en todo ℝ:
- R̃ = R_w en [−K,K], R̃ = R_w(K) para x > K, R̃ = R_w(−K) para x < −K. Es continua y ≥ γ.
- w̃(x) = w(0) + w'(0) ∫_0^x exp(−∫_0^t R̃) dt. Es C², tiene w̃' > 0 y R_w̃ = R̃.
- Coincide con w en [−K,K], porque las dos resuelven la misma EDO con los mismos datos en 0.

Entonces E u(X+m) = E w̃(X) ≤ E w̃(Y) = E u(Y+m), porque X ≤_γ Y y w̃ ∈ 𝒰_{𝔢_γ}. Las esperanzas son finitas porque X, Y son acotadas. Así X+m ≤_v Y+m, y como ρ es v-Meyer, ρ(X+m) ≥ ρ(Y+m). Por cash-aditividad, ρ(X) ≥ ρ(Y). □

## 2. Teorema [D]

Definimos Γ(v) := sup{γ ∈ ℝ : para todo K existe m con R_v ≥ γ en [m−K, m+K]}, con sup ∅ = −∞. Es el mayor nivel γ tal que {R_v ≥ γ} contiene intervalos arbitrariamente largos.

**Teorema.** Si Γ(v) > −∞, todo v-Meyer ρ es γ-SD-consistente para todo γ < Γ(v). Si el supremo se alcanza, también para γ = Γ(v). En particular, para estas v **no existen** v-Meyer que no sean γ-SD-consistentes para algún γ: la conjetura "none do" de los autores es cierta.

*Prueba.* Dados γ < Γ(v) y X, Y acotados con ‖X‖, ‖Y‖ ≤ K, existe m con R_v ≥ γ en [m−K, m+K], y aplicamos el Lema. □

**Corolarios.**
1. Si liminf_{x→+∞} R_v(x) > −∞ o liminf_{x→−∞} R_v(x) > −∞, entonces Γ(v) ≥ ese liminf > −∞. Esto cubre:
   - CRRA para x grande (R_v = (1−a)/x → 0);
   - SAHARA (R_v → 0 en las dos colas);
   - las S de Kahneman–Tversky de la Ex. `ex:utility`;
   - toda v con IARA en una cola (Assumption `ass:MARA` con R_v creciente en (a, ∞), o decreciente en (−∞, a));
   - toda v con R_v acotada inferiormente (el comentario de la l. 1036).
2. Si Γ(v) = +∞, por ejemplo si liminf R_v = ∞ en una cola, entonces ρ es λ-consistente para todo λ. Esa es la situación del Thm `thm:unbounded`, donde sólo queda el peor caso. El lema da su primera mitad con una hipótesis más débil: basta que {R_v ≥ λ} contenga intervalos arbitrariamente largos para todo λ, aunque R_v oscile.

## 3. Lo que queda abierto [C]

Queda el caso Γ(v) = −∞: para todo γ, las componentes de {R_v ≥ γ} tienen longitud acotada. Por ejemplo, R_v(x) = −√(1+x²). En particular hace falta liminf R_v = −∞ en las dos colas.

**Idea para "none" en el caso abierto (no terminada).** Un par X ≤_λ Y se descompone (Strassen y Rothschild–Stiglitz en la escala 𝔢_λ) en mejoras de primer orden y en contracciones elementales. Cada contracción elemental se puede partir en contracciones locales de tamaño h, y cada una de ésas está en algún ≤_{v_m} (se centra la ventana donde R_v ≥ λ).
- El problema es que una contracción entre dos puntos lejanos no se logra en finitos pasos locales: la martingala necesita infinitos pasos, como en la ruina del jugador.
- Para cerrar el límite haría falta continuidad de ρ frente a masas chicas, y una medida de riesgo en L^∞ no la tiene en general (la del peor caso es discontinua).
- Por eso el caso abierto podría tener un contraejemplo que explote esa discontinuidad. Tendría que ser una ρ "infinitamente amante del riesgo" a gran escala, pero acotada en cada ventana.

## 4. Novedad
- La fuente sólo enuncia la versión global (R_v ≥ γ en todo ℝ) y el caso liminf = ∞. La reducción por ventanas, aunque usa la misma idea de traslación que la prueba de `thm:unbounded`, no aparece enunciada para niveles finitos γ.
- La búsqueda de trabajos posteriores sigue pendiente (radar del 02/12: "no encontré trabajos posteriores").
