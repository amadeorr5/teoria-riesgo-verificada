# Tercera revisión independiente: commits 230bcd1 y a4f930b (Proyecto 07), 2026-12-02

Los números de línea se refieren a `TEOREMA.md` en a4f930b. Los commits posteriores (c83cadc y af2a5b7, con el Lema 5′ y §9) **no** están revisados acá.

**Alcance:**
- `TEOREMA.md` §6.2 (Lema 5), §7 (Teorema 6 y su versión discreta) y §8 (Lema 7);
- `lean/FamiliaN4.lean`.

a4f930b sólo corrige un carácter de control (`\a` → `\approx`) en l. 239.

**Método:**
- Revisé las pruebas en papel, paso por paso.
- La verificación exacta está en `experimentos/revision_3.py`, sin usar `exp11`/`exp12` ni el JSON del autor:
  - la construcción continua para d = 3, 5, 7;
  - mi propia reconstrucción de los miembros discretos para n = 4..12, a partir de la receta escrita en §7;
  - un parser propio del archivo Lean.

**Veredicto global:** el Teorema 6 es correcto. **La Conjetura 5.1 es falsa para todo n par ≥ 4.**
- El Lema 5, en el que descansa todo, es correcto. Tiene dos detalles de redacción (§1), que no afectan el caso usado.
- La construcción continua y los miembros discretos para n = 4..12 cumplen exactamente todas las hipótesis.
- `FamiliaN4.lean` compila con los axiomas estándar y es fiel al paper.
- El Lema 7 es correcto, y §8 no afirma más de lo que prueba, salvo una frase (§4).

## 1. Lema 5, lema del toque (TEOREMA l. 187–200): **correcto**

Notación: d = n−1, G_W(t) = E(W−t)₊^d, H = G_Z − G_X.

1. **H no creciente.** H′(t) = −d[E(Z−t)₊^{d−1} − E(X−t)₊^{d−1}] ≤ 0 por el orden (n−1)-cx. G es C¹ porque d ≥ 2. ✓
2. **H(−∞) = Δ.** ✓ con una salvedad de redacción. La prueba dice "para t por debajo de ambos soportes", pero con n impar Z puede no estar acotada por abajo y el Lema se enuncia para cualquier n ≥ 4.
   - Corrección: G_W(t) − E(W−t)^d = ±E(t−W)₊^d → 0 cuando t → −∞, por convergencia dominada, porque W ∈ L^d.
   - Además E(Z−t)^d − E(X−t)^d = EZ^d − EX^d = Δ, por los momentos 1..d−1 iguales.

   H(+∞) = 0, así que 0 ≤ H ≤ Δ. ✓
3. **H ≤ D.** Equivale a G_Z ≤ G_Y, que es el orden n-cx. ✓
4. **D(t₀) = 0 ⇒ H = 0 en [t₀, ∞) ⇒ F̄_Z = F̄_X en (t₀, ∞).** ✓, con otro detalle de redacción: G es sólo C^{d−1}, así que "derivar d veces" debe leerse así:
   - se deriva d−1 veces y queda E(Z−t)₊ = E(X−t)₊ en [t₀, ∞);
   - la derivada lateral de esa función es −P(·>t).

   Eso da que las leyes coinciden en (t₀, ∞).
5. **Propiedades de σ = P_Z − P_X.** Vive en (−∞, t₀] y σ⁻ ≤ P_X. Sus momentos 0..d−1 son nulos (los de orden 1..d−1 por el orden (n−1)-cx; el de orden 0 porque ambas son probabilidades) y m_d(σ) = Δ. ✓
6. **Un solo átomo.** ρ = P_Z|_{(−∞,t₀]} ≥ 0 tiene masa, media y segundo momento iguales a los de p δ_{x₁}. Eso usa d−1 ≥ 2, es decir n ≥ 4. Entonces ∫(z−x₁)² dρ = 0, de donde ρ = p δ_{x₁} y σ = 0, contradicción con Δ > 0. El caso sin masa es análogo. ✓

## 2. Teorema 6 (TEOREMA l. 208–234): **correcto**

**P (l. 213–215):**
- P(1) = p[½ + 2^{d−1}2^{−d} − 1] = 0. ✓
- P′(t) = p d [(2t−1)^{d−1} − t^{d−1}] = p d t^{d−1}[(2−1/t)^{d−1} − 1], así que P′(1) = 0. ✓
- Para t > 1, 2−1/t > 1, así que P′ > 0 y P > 0 en (1, ∞). ✓
- Para ½ ≤ t ≤ 1, 0 ≤ 2−1/t ≤ 1, así que P′ ≤ 0. ✓

Lo verifiqué en forma exacta (signo de P′ por trozos) para d = 3, 5, 7.

**Corte y ω (l. 216–223):**
- φ = 1 − I(t−2), con I el smoothstep de grado 2d−1, cumple I′ = c u^{d−1}(1−u)^{d−1} ≥ 0. Entonces φ es no creciente, φ ∈ C^{d−1}, y S = Pφ ≥ 0 en [1, ∞).
- La fórmula ω = (−1)^{d+1}dS^{(d)}/d! es la correcta:
  - si f(t) = ∫(z−t)₊^d dω, entonces f^{(d)}(t) = (−1)^d d! ω((t,∞)), y por lo tanto df^{(d)} = (−1)^{d+1} d! dω;
  - como d es impar, ω = dS^{(d)}/d!;
  - ω tiene densidad S^{(d+1)}/d! en (2,3) más átomos en 2 y 3, iguales a los saltos de S^{(d)}/d!.

  f y S coinciden en [1, ∞) porque tienen la misma derivada d-ésima (como medida) y ambas se anulan con todas sus derivadas para t ≥ 3.
- Para d = 3, 5, 7 verifiqué simbólicamente, con p genérico:
  - S ∈ C^{d−1} en los empalmes 2 y 3;
  - S ≥ 0 en [2,3];
  - ∫(z−t)₊^d dω = S(t) en [1,2] y en [2,3];
  - ∫(z−t)^d dω = P(t) como identidad polinomial.

**Leyes válidas:** ω escala con p. Con p ≤ 1/(2(2^{d−1} + |ω|(ℝ)/p)) las masas son válidas: p ≲ 4·10⁻⁴ para d = 3, 7·10⁻⁷ para d = 5, 2,5·10⁻⁹ para d = 7. Son valores chicos, pero eso no importa.

Algo que la prueba usa sin decirlo, y que verifiqué:
- c_X = c_Y, porque c_Y − c_X = p − q − m₀(ω) = 0;
- por eso la masa común en 4 se cancela en todas las diferencias.

**Momentos y Δ (l. 224–226):**
- Comparando coeficientes en ∫(z−t)^d dω = P(t), sale m_k(ω) = p0^k − q2^{−k} para k < d y m_d(ω) = p/2 − q2^{−d}.
- Por lo tanto EY^k = EX^k para 1 ≤ k ≤ d−1 y Δ = p/2.

Lo verifiqué exactamente para d = 3, 5, 7. ✓

**D ≥ 0 y D(1) = 0 (l. 227–233):**
- La identidad (w−t)₊^d = (w−t)^d + (t−w)₊^d, con d impar, es correcta.
- Las tres fórmulas en (−∞, 1] son correctas y no negativas; las verifiqué en forma exacta.
- Para t ≥ 1, D = S ≥ 0.
- D(1) = P(1) = 0. ✓

**No existe Z (l. 234):**
- ω⁻ vive en [2,3], así que P_X|_{(−∞,1]} = p δ₀ es un solo átomo.
- Δ = p/2 > 0, D(1) = 0 y n ≥ 4.
- Se aplica el Lema 5 con t₀ = 1. ✓

**Conclusión:** el Teorema 6 queda demostrado en papel [D]. Lean sólo cubre el miembro n = 4, por otra vía (§3). El Lema 5 y la familia general no están formalizados. Si se quiere [L] para la familia, lo natural es formalizar el Lema 5, que es corto.

## 2bis. Versión discreta, n = 4..12 (TEOREMA l. 236–237, `exp11`): **correcta**

Reconstruí cada miembro con la receta del texto:
- nodos k_j = 2 + j, para j = 0..d;
- los c_j resuelven P ≡ Σ c_j (t−k_j)^d;
- ω = Σ(−c_j)δ_{k_j};
- X = pδ₀ + ω⁻ + c δ_{k_d+1} e Y = qδ_{1/2} + ω⁺ + c δ_{k_d+1};
- un p propio: 1/128, 1/4096, 1/65536, 1/1048576 y 1/16777216 para n = 4, 6, 8, 10, 12.

Para cada n verifiqué en forma exacta, calculando D **directamente a partir de las leyes de X e Y** (no a través de S):
- leyes válidas y momentos 1..d−1 iguales;
- Δ = p/2;
- D ≥ 0 en todo ℝ, con conteo exacto de raíces por trozos;
- D(1) = 0;
- X tiene un solo átomo (en 0) en (−∞, 1].

La positividad, que en el caso discreto no es automática, se cumple en los cinco casos. Con p = 1/256, la receta reproduce exactamente el par n = 4 publicado (l. 237).

Corroboración numérica: el LP de Z en una grilla de paso 1/8, con Z ∈ [min Y, max Y] (lo que es legítimo para n par), es infactible. La violación mínima es 1,5·10⁻⁴ para n = 4 y 1,8·10⁻⁶ para n = 6.

## 3. `lean/FamiliaN4.lean`: **correcto**

- `lake env lean` compila en ≈ 67 s. `#print axioms no_existe_Z` da `[propext, Classical.choice, Quot.sound]`.
- No hay `sorry`, `admit`, `native_decide` ni `axiom`.
- `set_option maxHeartbeats 4000000` es inocuo.

**Fidelidad, comprobada con mi parser:**
- `SX` y `SY` (exponente 3) y `AX` (exponente 2) son exactamente el par n = 4 escalado por 2: X en {0, 4, 8, 12} e Y en {1, 6, 10, 12}. El escalado conserva los órdenes, porque E(2W−t)₊^k = 2^k E(W−t/2)₊^k.
- hm1..hm3 son los momentos de la Y escalada. Los momentos 1 y 2 coinciden con los de X, y E X³ < E Y³.
- `no_existe_Z` toma μ con |z|³ integrable, y `hlow` y `hup` valen para todo t. Las hipótesis no son vacías: la ley de Y viola `hlow`.
- Verifiqué el certificado en forma exacta:
  - μ en 19/4, 5, 35/4 y 9, con coeficientes > 0;
  - ν en 3/2, con coeficiente < 0;
  - Ψ ≤ 0 en todo ℝ;
  - val ≈ 5,98·10⁻⁴ > 0, que coincide con l. 239.

Como dice el texto, este certificado es independiente del Lema 5.

## 4. §8, Lema 7, dualidad en un compacto (TEOREMA l. 245–262): **correcto**; §8 es casi siempre prudente

Prueba revisada:
- **Paso 1, compacidad.** 𝒫(K) es compacto débil-\*. La aplicación μ ↦ ∫k(z,·)dμ ∈ C(K) es continua de débil-\* a norma, porque k es uniformemente continuo en K×K y la familia {k(·,t)} es compacta en C(K) (Arzelà–Ascoli). Así 𝒞 es compacto y, al ser imagen lineal de un convexo, también convexo. ✓ Convendría escribir explícitamente este argumento de continuidad débil-\* → norma.
- **Paso 2, restricciones fuera de K.**
  - Para t < −M son igualdades que fijan los momentos.
  - Para t ≥ b se usa X ≤ b, que vale porque G_X ≤ G_Y = 0 en [b, ∞); el texto no lo dice.
  - Con n impar, Z ≤_{n-cx} Y da Z ≤ b. ✓
- **Pasos 3 y 4, separación.** Separación estricta de un compacto convexo y un cerrado convexo en un espacio localmente convexo: ✓.
  - El funcional es (λ, α, β), con α y β medidas firmadas (Riesz).
  - El ínfimo sobre el objetivo es finito sólo si α ≥ 0 y β = −ν ≤ 0.
  - El supremo sobre 𝒫(K) de ∫Ψ dμ es sup_K Ψ, que se alcanza en Diracs.
  - Corriendo λ₀ queda Ψ ≤ 0 en K y val > 0.
  - La recíproca es la desigualdad de siempre.

  No hace falta una condición de Slater. ✓

Lo que §8 afirma y lo que no:
- El Lema 7 se enuncia sólo para Z con valores en K. "Qué falta" dice correctamente que hace falta una cota uniforme en M, y la sección está marcada [parcial].
- Verifiqué la cota val ≤ O(Σ|λ_k|/M) con la medida de prueba (1−ε)P_X + εδ_{−M}, con εM^d = Δ y d par:
  - E_μΨ ≤ 0;
  - (1−ε)EΨ(X) ≥ EΨ(X);
  - Ψ(−M) = Σλ_k(−M)^k;
  - los términos con k < d aportan λ_kΔM^{k−d}.

  Es correcta si M^d ≥ Δ.
- Hace falta notar que la normalización α(K) + ν(K) = 1 no acota a λ por sí sola. El texto lo reconoce: dice "haría falta".
- **Única frase que afirma más de lo probado:** el "Obstáculo concreto" (l. 262), "Si D(t₀) = 0 y P_X|_{(−∞,t₀]} tiene índice menor que d/2 … entonces no existe Z", está escrito como hecho, pero no tiene prueba. Además es impreciso:
  - con n impar, d−1 es impar;
  - σ vive en la semirrecta (−∞, t₀];
  - la noción correcta es la de frontera del cono de momentos de orden d−1 **en la semirrecta**, no en ℝ.

  Debería marcarse [C], o probarse generalizando el paso 6 del Lema 5: en la frontera, la medida está determinada por sus momentos. La consecuencia que se saca ("cualquier prueba para n impar tiene que mostrar que esas configuraciones no pueden darse") vale sólo si se prueba ese lema generalizado.

## 5. Observaciones menores

1. Lema 5, pasos 2 y 4: los detalles de redacción de §1 (límite para Z no acotada; derivar d−1 veces más la derivada lateral).
2. Teorema 6: decir explícitamente que c_X = c_Y. Hoy sólo se dice que "la masa común en 4 se cancela".
3. Lema 7: escribir el argumento de continuidad débil-\* → norma y el hecho de que X ≤ b.
4. l. 262: marcar como [C].
5. Del resto de §7 no revisé la cifra [N] "120 de 140" de `exp10`/`toque2`; está en el scratchpad del autor.

## Veredictos por afirmación

- **Lema 5 (§6.2): correcto**, con dos detalles de redacción.
- **Construcción de P, P(1) = P′(1) = 0 y signos de P′: correctos.**
- **Corte C^{d−1}, S ≥ 0, ω = (−1)^{d+1}dS^{(d)}/d! y leyes válidas para p chico: correctos.**
- **Momentos iguales hasta d−1 y Δ = p/2: correctos.**
- **D ≥ 0 en todo ℝ y D(1) = 0: correctos.**
- **Teorema 6 (Conj. 5.1 falsa para todo n par ≥ 4): demostrado [D].** No está formalizado en general.
- **Miembros discretos n = 4..12 (`exp11`): correctos.** Los reconstruí y verifiqué por mi cuenta, incluida la positividad.
- **`FamiliaN4.lean`: compila, sólo con los axiomas estándar, y es fiel.**
- **Lema 7 (§8): correcto.** §8 no lo sobrevende, salvo l. 262, que debería ser [C].
