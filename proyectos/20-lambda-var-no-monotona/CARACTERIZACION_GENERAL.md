# 20 — Caracterización con Ω general (infinito)

Autor: Amadeo Rodríguez Ribas (FCE-UBA, ORCID 0009-0006-9363-9605). La IA se usó para explorar ideas y para la formalización.
Fecha: 2026-12-03. Rótulos: **[D]** demostrado en papel, **[N]** numérico, **[L]** Lean, **[C]** conjetura.
Complementa `CARACTERIZACION.md` (Ω finito, en revisión). Ese archivo no se modificó.

## 0. Resumen

- **Respuesta a la opción (a): no.** Con Ω infinito, que los S*_E estén totalmente ordenados **no alcanza**. Hay una familia de downsets sobre Ω = [0,1), con (N1) y (N2), cuyos S*_E forman una cadena, pero cuya ρ no es ΛVaR^w para ninguna w: 𝓕 → ℝ ni ninguna Λ: ℝ → ℝ (Proposición 4 [D]). La obstrucción es que la cadena tiene incontables "saltos" (−∞, a] ⊋ (−∞, a) y no se puede meter en ℝ.
- **El iff correcto [D].** Agregando que la cadena se pueda sumergir en ℝ, sí vale, en cualquier (Ω, 𝓕) (Teorema 5). En Ω finito la cadena es finita y se recupera el Teorema 2.
- **Abierto [C].** Para la inf-convolución misma (hipótesis de la Proposición 8), no sé si la condición de inmersión es automática. Si lo fuera, el anidamiento solo alcanzaría también con Ω no atómico.

## 1. Marco

- (Ω, 𝓕) es un espacio medible cualquiera, y X recorre las variables aleatorias reales.
- {𝒜_x}_{x∈ℝ} son downsets de 𝓕 con (N1) ∅ ∈ 𝒜_x y (N2) Ω ∉ 𝒜_x para todo x.
- ρ_𝒜(X) = inf{x : {X > x} ∈ 𝒜_x}, S_E = {x : E ∈ 𝒜_x}, y S*_E = {x : S_E ∩ [x, x+ε) ≠ ∅ ∀ε > 0}.
- S* es idempotente: (S*)* = S*. A los conjuntos con S = S* los llamamos **regulares por derecha**.

**Lema A' (ρ sólo ve S\*, Ω general) [D].** ρ_𝒜 = ρ_{𝒜*}.

*Prueba.*
- Como S_E ⊆ S*_E, vale ρ_{𝒜*} ≤ ρ_𝒜.
- Sea x ∈ S*_{E_x}, con E_x = {X > x}. Hay y ∈ S_{E_x} ∩ [x, x+ε). Como {X > y} ⊆ E_x ∈ 𝒜_y y 𝒜_y es downset, y es factible para ρ_𝒜. Entonces ρ_𝒜(X) ≤ y < x + ε. □

(No hace falta que X tome finitos valores: la monotonía de los downsets reemplaza el argumento por tramos.)

**Lema B' [D].** El Lema B de `CARACTERIZACION.md` vale igual: x ∈ S*_E ⟺ ρ_𝒜(x + k·1_E) = x para todo k > 0. Sólo usa variables con dos valores.

## 2. Contraejemplo a la suficiencia del anidamiento

Sea Ω = [0,1) con los borelianos, y sea m la medida de Lebesgue. A cada E se le asigna el rango lexicográfico
r(E) = (m(E), 1_{0∈E}) ∈ [0,1] × {0,1}.
- Si E ⊆ F, entonces r(E) ≤ r(F) en orden lexicográfico. Si m(E) = m(F), 1_{0∈E} ≤ 1_{0∈F}.

Sea a: [0,1] → [−∞, +∞] estrictamente decreciente con a(0) = +∞ y a(1) = −∞, por ejemplo a(s) = tan(π(1/2 − s)). Se define
- S_E = (−∞, a(s)] si r(E) = (s, 0);
- S_E = (−∞, a(s)) si r(E) = (s, 1).

Con 𝒜_x = {E : x ∈ S_E}:
- S es decreciente en el rango, así que los 𝒜_x son downsets.
- S_∅ = ℝ, que es (N1). S_Ω = ∅, porque r(Ω) = (1,1), que es (N2).
- Cada S_E es regular por derecha, así que S*_E = S_E, y todos están anidados.

**Proposición 4 [D].** ρ_𝒜 no es ΛVaR^w para ninguna w: 𝓕 → ℝ (ni siquiera hace falta que sea monótona) y ninguna Λ: ℝ → ℝ.

*Prueba.*
- Supongamos ρ_𝒜 = ΛVaR^w, y sea S'_E = {x : w(E) ≤ Λ(x)}.
- Como ρ_𝒜(c) = c, S'_Ω = ∅. Además S'*_∅ = ℝ: ρ(c) = c fuerza puntos de S'_∅ en [c, c+ε) para todo c y todo ε, porque para y < c la cola es Ω. Esto hace falta porque w no se supone monótona. Por el Lema B', aplicado a las dos familias, S'*_E = S*_E para todo E.
- Si w(F) ≤ w(E), entonces S'_E ⊆ S'_F, y por lo tanto S*_E ⊆ S*_F. Contrarrecíproco: **S*_F ⊊ S*_E implica w(E) < w(F)**.
- Para s ∈ (0,1) sean E_s = (0, s] (rango (s,0), S* = (−∞, a(s)]) y F_s = [0, s) (rango (s,1), S* = (−∞, a(s))).
- Para s < s' vale (−∞, a(s)] ⊋ (−∞, a(s)) ⊋ (−∞, a(s')], así que w(E_s) < w(F_s) < w(E_{s'}).
- Los intervalos abiertos (w(E_s), w(F_s)), s ∈ (0,1), son entonces no vacíos y disjuntos dos a dos. Son incontables y cada uno contiene un racional distinto. Absurdo. □

*Observación.* ρ_𝒜 es una "ΛVaR con capacidad lexicográfica": la de w = r, con valores en [0,1] × {0,1}. El único obstáculo es que esos valores no caben en ℝ.

## 3. El iff correcto

Sea 𝒞 = {S*_E : E ∈ 𝓕}. Por (N1) y (N2), ℝ ∈ 𝒞 y ∅ ∈ 𝒞. **(Inm)** significa: 𝒞 está totalmente ordenada por inclusión y existe φ: 𝒞 → ℝ estrictamente decreciente, es decir C ⊊ C' ⟹ φ(C) > φ(C'). Equivalentemente (Debreu 1954; ver Bridges y Mehta, *Representations of Preferences Orderings*, Lecture Notes in Economics and Mathematical Systems 422, Springer, 1995, doi:10.1007/978-3-642-51495-1, para el teorema de representación con desigualdades débiles), 𝒞 tiene un subconjunto numerable 𝒟 tal que entre dos elementos C ⊊ C' siempre hay un D ∈ 𝒟 con C ⊆ D ⊆ C'.

**Teorema 5 [D].** Bajo (N1) y (N2), con (Ω, 𝓕) cualquiera, son equivalentes:
1. ρ_𝒜 = ΛVaR^w con w capacidad y Λ ∈ 𝓗;
2. ρ_𝒜 = ΛVaR^w con w: 𝓕 → ℝ y Λ: ℝ → ℝ cualesquiera;
3. (Inm).

**2 ⇒ 3.**
- Como en la Proposición 4, S*_E = S'*_E, que son conjuntos de nivel superior de Λ, regularizados. Por eso forman una cadena.
- Vale S*_F ⊊ S*_E ⟹ w(E) < w(F). Para cada C ∈ 𝒞 se elige un E_C con S*_{E_C} = C y se pone φ(C) := w(E_C). Si S*_E = S*_F, w(E) y w(F) pueden diferir; por eso se elige un representante. Para clases distintas C ⊊ C' vale φ(C) > φ(C') con cualquier elección.

**3 ⇒ 1.** Notación:
- U_x = {C ∈ 𝒞 : x ∈ C} y V_x = 𝒞 ∖ U_x. Como 𝒞 es cadena, V_x = {C : C ⊆ C₀} si V_x tiene un elemento máximo C₀ por inclusión.
- λ(x) = sup φ(U_x). Vale ℝ ∈ U_x y ∅ ∈ V_x.
- Decimos que x es **problemático** si U_x no tiene elemento mínimo por inclusión, V_x tiene máximo C₀ y φ(C₀) = λ(x).
- Un punto problemático x es **de tipo I** si algún D ∈ U_x deja a x aislado por derecha (D ∩ (x, x+δ) = ∅ para algún δ > 0). Si no, es **de tipo II**.

*Paso 1: los cortes de tipo I son numerables.*
- Sea T el conjunto de los C₀ = máx V_x con x candidato de tipo I, es decir: U_x sin mínimo, V_x con máximo, y algún D ∈ U_x que aísla a x por derecha. Esto no depende de φ.
- Para cada C₀ ∈ T se elige un testigo x. Por la densidad de 𝒟, se elige un aislante D ∈ 𝒟 ∩ U_x: entre un D₁ ∈ U_x con C₀ ⊊ D₁ ⊊ D_x y el aislante D_x hay un D ∈ 𝒟, que contiene a x y aísla.
- Se elige también un racional r ∈ (x, x+δ).
- La asignación C₀ ↦ (D, r) es inyectable. Supongamos que C₀' ⊊ C₀ dan el mismo (D, r), con testigos x' y x.
  - x, x' ∈ D (D es el aislante elegido para ambos), y ambos quedan aislados por derecha en D con intervalos que contienen a r.
  - Si x < x', entonces x' ∈ (x, r), contradicción. Si x' < x, lo simétrico. Y x ≠ x', porque C₀ = máx V_x.
- Por lo tanto T es numerable.

*Paso 2: abrir huecos.*
- Se enumera T = {C₀^k} y se toma φ₁(C) = φ(C) + Σ_k 2^{−k}·1[C ⊆ C₀^k] + 1[C ≠ ℝ].
- φ₁ sigue siendo estrictamente decreciente. Además tiene un salto en cada C₀^k:
  - sup{φ₁(D) : D ⊋ C₀^k} ≤ φ₁(C₀^k) − 2^{−k}, porque todo término 2^{−j} que cuenta en D también cuenta en C₀^k;
  - y φ₁(C) ≥ 1 > 0 = φ₁(ℝ) para C ≠ ℝ.
- φ ya es acotada (valores en [0,1]), así que φ₁ también lo es. Se normaliza en forma afín: φ₂ = (φ₁ − φ₁(ℝ))/(φ₁(∅) − φ₁(ℝ)). Así φ₂ tiene valores en [0,1], φ₂(ℝ) = 0 y φ₂(∅) = 1, y conserva los huecos. Sea m₀ = inf_{C≠ℝ} φ₂(C) > 0.
- Con φ₂ **no hay puntos problemáticos de tipo I**: el hueco da φ₂(C₀) > sup φ₂(U_x) = λ(x).

*Paso 3: definir w y Λ.*
- w(E) = φ₂(S*_E). Es una capacidad: es creciente en E porque E ⊆ F ⟹ S*_F ⊆ S*_E, y además w(∅) = φ₂(ℝ) = 0 y w(Ω) = φ₂(∅) = 1.
- Se toma un subconjunto numerable Z_D ⊆ D, denso en D en la topología usual, para cada D ∈ 𝒟. Sea Z = ⋃_D Z_D = {z₁, z₂, …} y h(z_k) = 1/k; fuera de Z, h = 1.
- Λ(x) = λ(x) si x no es problemático, y Λ(x) = max(λ(x) − h(x), m₀/2) si lo es.
- El piso m₀/2 se aplica en todos los puntos: Λ(x) := max(Λ(x), m₀/2). Sólo C = ℝ tiene φ₂(C) ≤ m₀/2, y S'_ℝ = ℝ igual, así que el piso no cambia nada salvo hacer Λ > 0.
- Λ < 1:
  - si U_x tiene mínimo D, Λ(x) = φ₂(D) < φ₂(∅) = 1, porque D ≠ ∅;
  - si V_x no tiene máximo, hay C' ∈ V_x con ∅ ⊊ C', y λ(x) ≤ φ₂(C') < 1;
  - si V_x tiene máximo C₀ y x no es problemático, λ(x) < φ₂(C₀) ≤ 1;
  - si x es problemático, Λ(x) < λ(x) ≤ 1.
- Así Λ ∈ 𝓗, con valores en [m₀/2, 1).

*Paso 4: verificar S'*_C = C para todo C ∈ 𝒞*, donde S'_C = {x : φ₂(C) ≤ Λ(x)}.
- **S'_C ⊆ C.** Sea x ∉ C, o sea C ∈ V_x.
  - Si U_x tiene mínimo D: φ₂(C) > φ₂(D) = λ(x) = Λ(x).
  - Si V_x no tiene máximo: hay C' ∈ V_x con C ⊊ C', y como C' ⊊ D para todo D ∈ U_x, vale φ₂(C) > φ₂(C') ≥ λ(x) ≥ Λ(x).
  - Si V_x tiene máximo C₀ y x no es problemático: φ₂(C) ≥ φ₂(C₀) > λ(x).
  - Si x es problemático: Λ(x) < λ(x) = φ₂(C₀) ≤ φ₂(C).
  - Además el piso m₀/2 < φ₂(C), porque C ≠ ℝ (ℝ ∈ U_x).
- **C ⊆ S'*_C.** Sea x ∈ C.
  - Si x no es problemático, x ∈ S'_C, porque φ₂(C) ≤ λ(x) = Λ(x).
  - Si x es problemático, es de tipo II.
    - Como U_x no tiene mínimo, hay D' ∈ U_x con D' ⊊ C, y η = φ₂(D') − φ₂(C) > 0. Como U_x no tiene mínimo, hay D'' ∈ U_x con D'' ⊊ D'. Por la densidad de 𝒟, hay D ∈ 𝒟 con D'' ⊆ D ⊆ D', y D ∈ U_x.
    - Como x es de tipo II, D acumula a x por derecha. Con Z_D denso se obtienen z_n ∈ Z_D ∩ (x, x + 1/n), distintos, y entonces h(z_n) → 0.
    - Para esos z_n: D' ∈ U_{z_n}, así que λ(z_n) ≥ φ₂(D'), y Λ(z_n) ≥ φ₂(D') − h(z_n) > φ₂(C) para n grande. Luego z_n ∈ S'_C y x ∈ S'*_C.
- **S'*_C ⊆ C.** De S'_C ⊆ C y de que C es regular por derecha.

*Conclusión.*
- Para cada E, S'_E := {x : w(E) ≤ Λ(x)} = S'_{S*_E}, y su regularizado es S*_E.
- Por el Lema A', aplicado a las dos familias, ΛVaR^w = ρ_{𝒜'} = ρ_{𝒜'*} = ρ_{𝒜*} = ρ_𝒜. □

**Por qué hace falta la Λ "tipo Thomae".** Con 𝒜 dada por S_E = (−∞, −t) para r(E) = t (una cadena del tipo de ℝ), todo punto es problemático de tipo II. Ninguna Λ con Λ(x) = λ(x) en todos lados sirve. Sí sirve Λ(x) = −x − h(x) con h > 0 y liminf_{z↓x} h(z) = 0.

## 4. Consecuencias y lo abierto

- **Ω finito.** 𝒞 es finita, (Inm) vale siempre y se recupera el Teorema 2 de `CARACTERIZACION.md`.
- **Inf-convolución (Proposición 8 de Liu–Schied).** [Condicional: supone que la representación ρ_𝒜 de la Proposición 8 vale en ese Ω; aquí sólo se chequeó en Ω finito.] Con Ω general, □ᵢ ΛᵢVaR^{wᵢ} es una ΛVaR^w ⟺ los S*_E de la suma de Minkowski forman una cadena que se sumerge en ℝ.
  - La necesidad del anidamiento es la que usa el Teorema 1.
- **[C] Pregunta abierta.** ¿Toda inf-convolución bajo las hipótesis de la Proposición 8 cumple automáticamente la inmersión cuando sus S*_E están anidados?
  - El ejemplo de la Proposición 4 no es una inf-convolución conocida.
  - Un primer intento con w₂ = (δ₀ + m)/2, Λ₂ constante y w₁ = m no produce el salto lexicográfico, porque el agente con m absorbe gratis el punto 0.
- **Rótulos.** Lema A', Proposición 4 y Teorema 5 son [D], sin revisión independiente todavía.
