# R11: toda medida v-Meyer es λ-SD-consistente, con λ = sup R_v

Autor: Amadeo Rodríguez Ribas (FCE-UBA, ORCID 0009-0006-9363-9605). La IA se usó para explorar ideas y buscar literatura.
Fecha: 2026-12-03. Marcas: **[D]** demostrado en papel, **[N]** chequeo numérico, **[C]** conjetura o abierto.

**Resumen.** La respuesta a la pregunta abierta es "none do", para toda v ∈ 𝒰(ℝ) (§3, Teorema 3.3). Las §1–2 son el resultado parcial del Intento 1 (lema de ventanas), que queda superado por la §3 pero sigue siendo correcto.

## 0. Fuente y enunciado

Laudage & Liebrich, *Meyer risk measures*, arXiv:2509.24747 v2. Leí la fuente TeX. En la §5.2, después del Theorem `thm:MARA`, dicen: "Whether there exist v-Meyer risk measures that are not also λ-SD-consistent for some λ ∈ ℝ remains open, although our results tentatively suggest that none do."

Marco de la fuente:
- 𝒳 = L^∞.
- Una medida de riesgo es monetaria: antítona y cash-aditiva, ρ(X + c) = ρ(X) − c.
- 𝒰(I) es el conjunto de funciones dos veces derivables en I con derivada positiva (l. 324; **no** se pide C², así que R_v = −v''/v' puede ser discontinua). Corregido el 2026-12-03: en el Intento 1 había escrito "C²".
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
- w̃ = w en [−K,K];
- para x > K, w̃(x) = w(K) + w'(K)(1 − e^{−c(x−K)})/c con c = R_w(K) (lineal si c = 0); para x < −K, lo mismo con c' = R_w(−K), anclado en −K.
- Coinciden valor, primera y segunda derivada en ±K, así que w̃ es dos veces derivable, w̃' > 0, y R_w̃ vale R_w en [−K,K] y es constante (≥ γ) afuera.

(Versión corregida el 2026-12-03. La primera versión integraba R̃, lo que suponía R_w continua.)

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

## 3. Respuesta completa: el caso Γ(v) = −∞ se cierra [D]

El bloqueo del Intento 1 era éste: una contracción entre dos puntos lejanos necesita infinitos pasos locales, como en la ruina del jugador, y ρ no es continua frente a masas chicas. Se esquiva sin ninguna continuidad. Después de *finitos* pasos, la ley alcanzada ya domina estocásticamente (en primer orden) al objetivo, siempre que se arranque con una holgura estricta. La antitonía hace el resto.

### Notación
- Para γ ∈ ℝ, φ_γ := 𝔢_γ (creciente, R ≡ γ) y CE_γ(A) := φ_γ^{-1}(E φ_γ(A)) para leyes A de soporte compacto. CE_γ es equivariante por traslaciones, CE_γ(A + c) = CE_γ(A) + c, y continua en γ para A fija.
- b*(v) := sup{γ ∈ ℝ : R_v ≥ γ en algún intervalo no degenerado} ∈ (−∞, +∞].
  - b*(v) > −∞: R_v = −(log v')' es una derivada, luego de clase Baire 1, y tiene un punto de continuidad x₀. Cerca de x₀ vale R_v ≥ R_v(x₀) − 1.
  - Si R_v es continua (por ejemplo, si v es C², como en todos los ejemplos de la fuente), entonces b*(v) = sup_ℝ R_v.
  - Siempre Γ(v) ≤ b*(v).
- Si ρ es v-Meyer, es invariante en ley: X =_d Y implica X ≤_v Y y Y ≤_v X. Escribimos ρ(F) para una ley F con soporte compacto. Como el espacio es sin átomos, toda ley así se realiza, y F ≤_st G implica ρ(F) ≥ ρ(G) (acoplamiento por cuantiles y antitonía).

### Lema 3.1 (paso local) [D]
Sea (Ω, 𝓕, ℙ) **sin átomos** (como en la fuente, l. 261). Sean γ ∈ ℝ y J = [c−ε, c+ε], con ε > 0 y R_v ≥ γ en J. Sean H una ley de soporte compacto, q ∈ (0,1], y y ∈ ℝ. Sea B una ley con soporte en [y−ε, y+ε] y CE_γ(B) ≤ y. Entonces ρ((1−q)H + qB) ≥ ρ((1−q)H + qδ_y).

*Prueba.*
1. Sean X ~ (1−q)H + qB, Y ~ (1−q)H + qδ_y, y s := c − y.
2. Sea u ∈ 𝒰_v, y sea w(x) := u(x+s) en [y−ε, y+ε]. Allí vale R_w(x) = R_u(x+s) ≥ R_v(x+s) ≥ γ.
3. Sea ψ := w ∘ φ_γ^{-1} en φ_γ([y−ε, y+ε]). Es dos veces derivable, con ψ'' = (w'/φ_γ'²)·(R_{φ_γ} − R_w) ∘ φ_γ^{-1} ≤ 0, así que ψ es cóncava.
4. Por Jensen, E w(B) = E ψ(φ_γ(B)) ≤ ψ(E φ_γ(B)) = ψ(φ_γ(CE_γ(B))) ≤ ψ(φ_γ(y)) = w(y).
5. Entonces E u(X+s) − E u(Y+s) = q(E w(B) − w(y)) ≤ 0. Como u ∈ 𝒰_v es arbitraria, X+s ≤_v Y+s (las dos son acotadas, así que están en 𝓛¹_v).
6. Por ser ρ v-Meyer y cash-aditiva, ρ(X) = ρ(X+s) + s ≥ ρ(Y+s) + s = ρ(Y). □ (Signo corregido el 2026-12-03, según la revisión; antes decía "− s", lo que no cambiaba la conclusión.)

### Lema 3.2 (dos puntos, por ruina del jugador en finitos pasos) [D]
Sea el espacio **sin átomos**. Sean γ < b*(v), a < b, p ∈ [0,1], A := (1−p)δ_a + pδ_b y z > CE_γ(A). Entonces, para toda H de soporte compacto y todo q ∈ (0,1]:
ρ((1−q)H + qA) ≥ ρ((1−q)H + qδ_z).

*Prueba.*
1. Si z ≥ b, entonces A ≤_st δ_z y alcanza la antitonía. Supongamos entonces a ≤ CE_γ(A) < z < b.
2. Por definición de b*, existe J = [c−ε, c+ε] con R_v ≥ γ en J.
3. Tomamos una grilla a = g_0 < g_1 < … < g_M = b con z = g_{j₀} y paso ≤ ε. Escribimos φ = φ_γ.
4. Para 0 < j < M sea π_j := (φ(g_j) − φ(g_{j−1}))/(φ(g_{j+1}) − φ(g_{j−1})) ∈ (0,1), y T_j := (1−π_j)δ_{g_{j−1}} + π_j δ_{g_{j+1}}. Entonces E φ(T_j) = φ(g_j), es decir CE_γ(T_j) = g_j, y T_j tiene soporte en [g_j − ε, g_j + ε].
5. Sea (Z_n) la cadena de Markov en la grilla que parte de z, salta de g_j según T_j y queda absorbida en a y en b. Sea L_n la ley de Z_n.
6. L_{n+1} se obtiene de L_n reemplazando, para cada j interior, la masa L_n(g_j)δ_{g_j} por L_n(g_j)T_j. Son a lo sumo M−1 aplicaciones del Lema 3.1, cada una con todo lo demás como parte común. Por lo tanto ρ((1−q)H + qL_{n+1}) ≥ ρ((1−q)H + qL_n) y, por inducción, ≥ ρ((1−q)H + qδ_z).
7. φ(Z_n) es una martingala acotada, y la cadena queda absorbida casi seguramente. Por parada opcional, P(Z_n = b) ↑ p_∞ := (φ(z) − φ(a))/(φ(b) − φ(a)).
8. Como z > CE_γ(A), vale φ(z) > (1−p)φ(a) + pφ(b), es decir p_∞ > p. Hay entonces un n *finito* con P(Z_n = b) ≥ p.
9. Para ese n, L_n tiene soporte en [a,b] y masa ≥ p en b, así que A ≤_st L_n. Por antitonía y el paso 6, ρ((1−q)H + qA) ≥ ρ((1−q)H + qL_n) ≥ ρ((1−q)H + qδ_z). □

No hace falta ninguna continuidad de ρ. La masa que en el paso n todavía no se absorbió (en el ejemplo numérico, el 24 %) queda tapada por la dominancia estocástica, gracias a la holgura z > CE_γ(A).

### Teorema 3.3 [D]
Sean (Ω, 𝓕, ℙ) **sin átomos**, v ∈ 𝒰(ℝ) y ρ una medida de riesgo v-Meyer.
- (i) Si b*(v) < ∞, ρ es b*(v)-SD-consistente y, por lo tanto, γ-SD-consistente para todo γ ≤ b*(v).
- (ii) Si b*(v) = ∞, entonces ρ(X) = ρ(0) − ess inf X: es la medida del peor caso, salvo una constante.

*Prueba de (i).* Sea β ≤ b*(v) finito (sirve β = b*). Sean X ≤_β Y acotadas; hay que ver ρ(X) ≥ ρ(Y). Sea φ := φ_β.

1. **Discretización.** Sean X_n := ⌊nX⌋/n y Yⁿ := ⌈nY⌉/n. Entonces X_n ≤ X ≤_β Y ≤ Yⁿ, de modo que X_n ≤_β Yⁿ, y las dos tienen soporte finito.
   Si ρ(X_n) ≥ ρ(Yⁿ), entonces ρ(X) ≥ ρ(X_n + 1/n) = ρ(X_n) − 1/n ≥ ρ(Yⁿ) − 1/n ≥ ρ(Y + 1/n) − 1/n = ρ(Y) − 2/n.
   Basta, entonces, el caso de soporte finito.
2. **Strassen.** X ≤_β Y equivale a φ(X) ≤_SSD φ(Y), es decir al orden cóncavo creciente (ec. `complicated equiv` de la fuente con v = 𝔢_β).
   La caracterización del orden convexo creciente por ≤_st y ≤_cx (Shaked y Shanthikumar 2007, Thm 4.A.6(1), aplicada a −φ(Y) ≤_icx −φ(X)), junto con el acoplamiento martingala de Strassen para ≤_cx (Thm 3.A.4), da lo siguiente. Los números de teorema se confirmaron por citas textuales en arXiv:2610.37025, arXiv:2402.13355 y arXiv:2502.17803, no en el libro: hay W con W ≤_st φ(Y), y un par (W, ξ) con ξ =_d φ(X) y E[ξ | W] = W.
3. **Discretización de W.** Sea [α', β'] := φ([min X, max X]), que contiene a ξ y a W.
   - Partimos [α', β'] en celdas C de largo ≤ h y definimos W_h := E[W | celda] = E[ξ | celda] (propiedad de torre). Entonces W_h ≤ W + h y W_h toma finitos valores w_C.
   - Sea κ_C la ley condicional de ξ en la celda C. Tiene soporte finito y media w_C.
   - Sea V := φ^{-1}(W_h). Entonces V ≤_st Y + ℓ(h), con ℓ(h) := max_{y ∈ sop Y}(φ^{-1}(φ(y)+h) − y) → 0.
   - Si β > 0, φ toma valores en (−∞, 0), y hay que tomar h < −φ(max Y) para que φ(Y) + h quede en el rango de φ. Si β ≤ 0, el rango de φ no está acotado arriba y no hay restricción. (Agregado el 2026-12-03, según la revisión.)
   - Además, ley(X) = Σ_C P(C)·φ^{-1}_#κ_C.
4. **Particiones en dos puntos.** Cada κ_C (soporte ξ_1 < … < ξ_r, media w_C) se obtiene de δ_{w_C} con a lo sumo r−1 particiones en dos puntos que preservan la media: se separa ξ_1 de la media del resto, y se sigue.
   En la escala x, eso da una sucesión finita de N pasos que lleva de ley(V) a ley(X). Cada paso reemplaza una submasa en un punto y por una ley A de dos puntos con CE_β(A) = y.
5. **Holgura.** Sean δ > 0 y η := δ/N. Sea G_i la ley tras i pasos (G_0 = ley V, G_N = ley X) y F_i := G_i + (δ − iη) (trasladada).
   - El paso i+1 parte una submasa en y en A.
   - Sea E_i la ley que deja esa submasa en y + δ − iη y baja todo lo demás a G_i + δ − (i+1)η. Como E_i ≤_st F_i, vale ρ(E_i) ≥ ρ(F_i).
   - F_{i+1} se obtiene de E_i reemplazando esa submasa por A + δ − (i+1)η, y CE_β(A + δ − (i+1)η) = y + δ − (i+1)η < y + δ − iη.
   - Por la continuidad de CE_γ(A) en γ, hay γ < β ≤ b* con CE_γ(A) + δ − (i+1)η < y + δ − iη. El Lema 3.2 (con ese γ) da ρ(F_{i+1}) ≥ ρ(E_i) ≥ ρ(F_i).
6. **Conclusión.** ρ(X) = ρ(F_N) ≥ ρ(F_0) = ρ(V) − δ ≥ ρ(Y + ℓ(h)) − δ = ρ(Y) − ℓ(h) − δ. Con h, δ → 0 queda ρ(X) ≥ ρ(Y). □

*Prueba de (ii).*
1. Por (i) aplicado con cualquier β finito (la prueba sólo usa que todo γ < β sea < b*), ρ es β-SD-consistente para todo β ∈ ℝ.
2. Para X acotada vale X ≤_β δ_{CE_β(X)}: por el paso 4 del Lema 3.1, E u(X) ≤ u(CE_β(X)) para toda u ∈ 𝒰_{𝔢_β}.
3. Entonces ρ(X) ≥ ρ(0) − CE_β(X), y CE_β(X) = −(1/β) log E e^{−βX} → ess inf X cuando β → ∞.
4. La otra desigualdad sale de la antitonía. □

### Observación 3.3a: la hipótesis sin átomos es esencial [D sobre dónde se usa; N sobre el ejemplo]
**Dónde se usa.** Sólo en dos lugares:
- (a) Para **realizar leyes**. La invariancia en ley de ρ deja trabajar con leyes, pero las mezclas (1−q)H + qB con q arbitrario y las leyes L_n de la cadena tienen que ser leyes de variables en 𝒳. Esto se usa en los Lemas 3.1, 3.2 y 3.2' y en los pasos 1 y 3–5 del Teorema 3.3.
- (b) En el **acoplamiento por cuantiles**: F ≤_st G implica que hay X ~ F e Y ~ G con X ≤ Y casi seguramente, de donde ρ(F) ≥ ρ(G). Esto se usa en el paso 9 del Lema 3.2, en el paso 4 del Lema 3.2' y en los pasos 1, 3 y 5 del Teorema 3.3.

**En un espacio de dos puntos la caracterización con λ = sup R_v falla [N]** (ejemplo de la revisión del 2026-12-03, `revision.md` §7):
- Ω = {ω₁, ω₂} equiprobables y R_v = −√(1+x²), con sup R_v = −1.
- ρ := −Φ, con Φ(x₁, x₂) = x₂ − C((x₂ − x₁)/2) para x₁ ≤ x₂, C(d) = ∫₀^d 2/(e^{2L(t)} + 1) dt y L = log v'.
- ρ es monetaria, porque 0 ≤ C' ≤ 1.
- ρ es v-Meyer **[N]**: se chequearon 300 pares en el borde de la relación, con la mejor traslación (`experimentos/revision.py` §5). No hay prueba analítica todavía [C].
- ρ no es (−1)-SD-consistente: Φ(±4) = 3.3955 > CE_{−1}(±4) = 3.3072, y ±4 ≤_{−1} δ_{CE_{−1}(±4)}. De hecho viola la γ-SD-consistencia para todo γ > −1.1465.
- Lectura: en un espacio finito no hay masas chicas para la cadena del Lema 3.2. Precisión (auditoría del 2026-12-03): aceptando el [N], el ejemplo muestra que en este espacio falla la caracterización con λ = sup R_v = −1 (Teorema 3.3(i)). No muestra que falle la respuesta "none do": no se sabe si ρ es γ-SD-consistente para algún γ ≤ −1.1465 [C].

### Corolario 3.4 (la pregunta abierta) [D]
Para toda v ∈ 𝒰(ℝ), toda medida de riesgo v-Meyer es λ-SD-consistente para algún λ ∈ ℝ: sirve λ = b*(v) si es finito, y todo λ si b*(v) = ∞. **No existen v-Meyer que no sean λ-SD-consistentes para ningún λ.** La sugerencia de los autores ("none do") es cierta, sin hipótesis sobre v.

### Corolario 3.5 (caracterización) [D]
Si R_v es continua (por ejemplo, v ∈ C²), b*(v) = sup R_v y:
- si sup R_v < ∞: ρ es v-Meyer ⇔ ρ es (sup R_v)-Meyer;
- si sup R_v = ∞: las únicas v-Meyer normalizadas son la del peor caso.

La implicación "⇐" es la de la fuente (l. 1006): 𝒰_{𝔢_λ} ⊆ 𝒰_v si λ ≥ R_v. Así, la representación del Thm `thm:repEXPSD` describe **todas** las v-Meyer, no sólo una subclase.

Para v dos veces derivable con R_v discontinua puede haber b*(v) < sup R_v (derivadas tipo Pompeiu). En ese caso la caracterización exacta queda abierta [C]: sólo se sabe que (sup R_v)-Meyer ⇒ v-Meyer ⇒ b*(v)-Meyer.

### Corolario 3.6 (extiende el Thm `thm:unbounded`) [D]
Si sup R_v = ∞ en sentido de intervalos (b* = ∞), sólo queda el peor caso, aunque liminf R_v < ∞ en las dos colas.

Ejemplo: R_v(x) = x²(sin x + 1), que la fuente menciona (l. 1005) como "pathological" y fuera del alcance del teorema. Es continua, con sup = ∞, así que su única v-Meyer normalizada es la del peor caso.

### Ejemplo numérico [N] (`experimentos/exp01_cadena_local.py`, salida en `exp01_salida.txt`)
Datos: R_v = −√(1+x²) (sup = −1, Γ(v) = −∞), γ = −1.05, ventana ε = √(γ²−1) ≈ 0.320, A = ±4 con prob. ½, z = CE_γ(A) + 0.01 ≈ 3.350.
- (a) Ningún paso único sirve: min_s [CE_{v(·+s)}(A) − z] ≈ 0.058 > 0 en s ∈ [−30, 30]. Hace falta la cadena.
- (b) Cada uno de los 28 pasos locales es válido para u = v trasladada y para controles en 𝒰_v.
- (c) Con 135 pasos, P(L_n = 4) = 0.500095 ≥ ½, aunque queda un 24 % de masa interior. Por lo tanto ρ(A) ≥ −z para toda v-Meyer ρ.

### Observación sobre dominios I ≠ ℝ [C]
La fuente admite v ∈ 𝒰(I) con I intervalo abierto. Si I = (a, ∞), el mismo argumento necesita que X + s quede en I, así que las ventanas deben estar arbitrariamente a la derecha. Da consistencia para γ < b*_+(v) := lim_{t→∞} sup{γ : R_v ≥ γ en un intervalo ⊂ (t,∞)}. Para CRRA eso es 0 y no agrega nada a lo conocido. No lo escribí en detalle.

## 4. Novedad
- La fuente sólo tiene la versión global (R_v ≥ γ en todo ℝ ⇒ γ-Meyer), el caso liminf = ∞ y la pregunta abierta. No hay versión anterior ni publicada en revista: Crossref, 2026-12-03.
- Búsqueda de trabajos posteriores (2026-12-03):
  - OpenAlex: la obra W4415337171 no tiene citas. Semantic Scholar: lista de citas vacía.
  - arXiv: "Meyer risk measures" sólo devuelve 2509.24747. Tampoco aparecen trabajos con "threshold utility" y "risk measure".
  - Trabajos posteriores de los autores: Liebrich, arXiv:2608.03466 y Bellini–Liebrich 2608.07122; Laudagé, 2606.26031 y 2610.32959. Bajé las fuentes TeX: ninguna cita ni trata 2509.24747 ni las medidas v-Meyer.
- Pistas de la revisión, chequeadas el 2026-12-03:
  - **Mu, Pomatto, Strack y Tamuz**, *Monotone additive statistics*, Econometrica 92 (2024) 995–1031, doi:10.3982/ECTA19967. Caracterizan los funcionales monótonos y aditivos sobre sumas independientes como mezclas de equivalentes ciertos CARA. Ahí la estructura CARA sale de la aditividad frente a riesgo de fondo independiente, no de la consistencia con ≤_v. No contiene la implicación "consistente con ≤_v ⇒ consistente con ≤_{sup R_v}".
  - **"Global risk aversion" (UAB).** No pude abrir ddd.uab.cat/record/50602: el sitio bloquea clientes automáticos (Anubis). La única coincidencia es Caballé y Esteban, *Stochastic dominance and absolute risk aversion*, Soc. Choice Welf. 28 (2006) 89–110, doi:10.1007/s00355-006-0151-x, con versión de trabajo en Barcelona.
    - Proponen inf R_u como medida de aversión global y prueban que, para cada par de distribuciones, hay un umbral de esa aversión a partir del cual todas las utilidades cóncavas crecientes las ordenan igual.
    - Es un resultado sobre pares y utilidades, sin medidas cash-aditivas ni traslaciones. No cubre lo nuestro.
    - Que wp 50602 sea este trabajo es una suposición que falta confirmar abriendo el registro a mano.
- Hasta donde encontré, el Teorema 3.3 y los Corolarios 3.4–3.6 son nuevos. Sin revisión independiente todavía.

## Referencias
- C. Laudagé, F.-B. Liebrich, *Meyer risk measures*, arXiv:2509.24747 v2 (2025).
- M. Shaked, J. G. Shanthikumar, *Stochastic Orders*, Springer (2007), doi:10.1007/978-0-387-34675-5.
- V. Strassen, The existence of probability measures with given marginals, *Ann. Math. Statist.* 36 (1965) 423–439, doi:10.1214/aoms/1177700153.
