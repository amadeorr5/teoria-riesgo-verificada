# 04 — Orden de credibilidad del modelo colectivo con frecuencia de la clase de Panjer

**Estado:** Teorema demostrado en papel; contraejemplo certificado en Lean (02/12/2026). Falta la revisión de Amadeo.
**Inicio:** 2026-12-02 (radar R9)

## Enunciado
Modelo colectivo con efecto aleatorio común R > 0 (comonótono, como en el Thm 1 de Park–Kim–Bae–Ahn):
- N_t | R = r tiene ley p_{t,n}(r) de la clase (a,b,0) (o (a,b,1)), con parámetros (a_t(r), b_t(r));
- Y_{t,k} | R = r i.i.d. con densidad de escala (1/(μ_t r)) g(y/(μ_t r)), independientes de los conteos;
- historias completas h_t = (n_{1:t}, y_{1:t}) con el orden ≤_H de su Definición 2.

**Orden de credibilidad completo:** [S_{t+1} | h_t] ≤_st [S_{t+1} | h'_t] siempre que h_t ≤_H h'_t.

**Pregunta (R9).** ¿Para qué (a(r), b(r)) y qué severidades vale este orden?

## Resultado (ver `TEOREMA.md`)
- **Teorema 1 (caracterización exacta, demostrado):** el orden vale para toda previa con soporte en 𝓡
  ⇔ vale para toda previa de dos puntos de 𝓡 ⇔ (C1) la familia de escala es TP2 en 𝓡, y (C2) para todo
  período, todo n y todos r₁ < r₂ en 𝓡: q_n(r₂)/q_n(r₁) ≥ c·Γ_g(c), con c = r₂/r₁, q_n = p_{n+1}/p_n = a + b/(n+1)
  y Γ_g(c) = sup_x g(cx)/g(x).
- **Corolario 2:** si log g(e^v) es cóncava (Gamma, Weibull, Lomax), entonces Γ_g(c) = c^{ν−1}, con
  ν = 1 + lim_{x→0} x g'(x)/g(x) (Gamma(κ): ν = κ), y la condición es: **a(r)/r^ν y (a(r)+b(r))/r^ν
  no decrecientes** (soporte infinito), y **odds(r)/r^ν no decreciente** (binomial). Lognormal y Gamma inversa: ν = ∞, el orden falla para toda frecuencia con P(N=0) estrictamente decreciente.
- **Corolario 3 (no-go):** con log g(e^v) cóncava (B cóncava, ν < ∞) y la hipótesis de separación (P), si el soporte de R no es acotado, la única (a,b,0) de soporte infinito que funciona es la Poisson.
  La **binomial negativa falla para todo vínculo que cumpla (P) y toda forma κ > 0**. (P) vale con P(N=0) estrictamente decreciente o, por el Lema 3 (x ↓ 0), con P(N=0) constante en r y p₁(r)r^{−ν} estrictamente decreciente. Lo mismo vale en la clase (a,b,1) con a > 0: BN cero-modificada, y también las truncadas ETNB, logarítmica y BN truncada, que se corrigieron tras la revisión (G5) y quedaron demostradas con el Lema 3.
- **Proposición 4:** si q_n(r)/r^ν es estrictamente decreciente (BN de media λr con κ ≥ 1; Poisson λr con κ > 1),
  el orden falla para **toda** previa no degenerada: alcanza con agregar un siniestro suficientemente chico.
- **Contraejemplo exacto** (Ejemplo 1): geométrica de media R, exponencial de media R, previa en {1, 2}:
  P(S₂>0|h') = 77/138 < 17/30 = P(S₂>0|h) y E[S₂|h'] = 47/23 < 11/5 = E[S₂|h]. **Certificado en Lean**
  (`lean/Contraejemplo.lean`, sin `sorry`, axiomas estándar).
- **Teorema 5 (demostrado, 02/12):** BN de media λR y Gamma(κ < 1), con r* = (1−κ)ρ/(κλ). El orden vale para toda previa con soporte en (0, r*]. Falla para toda previa que, cerca de algún punto r₀ > r*, sea absolutamente continua con densidad continua y positiva en r₀. **No es una dicotomía:** la previa {0,4; 3} con ρ = 2, λ = 1, κ = 0,5 (r* = 2) pone masa más allá de r* y cumple el orden. Se usa una historia de T períodos idénticos, que concentra la posterior más allá del pico, y un siniestro chico. Junto con la Proposición 4 (κ ≥ 1), **con previa Gamma o lognormal (o cualquier previa con densidad positiva y continua más allá de r*) la BN falla para todo κ > 0**: la conjetura del radar R9 queda demostrada. Verificado en exp06.

## Novedad / estado del arte
- Park, Kim, Bae & Ahn, arXiv:2607.25623 (28/07/2026), §7: "the frequency-side results … are currently limited to the
  Poisson and CMP settings … Extending the framework to richer frequency models … remains a promising direction". Sus
  teoremas son sólo condiciones suficientes. Nuestro Teorema 1 da las recíprocas: su Thm 1 (κ ≤ 1) y su Thm 2 (en nuestra notación, β ≥ κ, con λ(r) = r^β) son exactos. También lo son sus Thms 3–4 cuando el soporte de R es un intervalo.
- Lee, Kim, So & Ahn, arXiv:2602.02398 (feb. 2026): orden de credibilidad sólo para conteos (sin severidad), con hurdle,
  cero-inflados y BN (Apéndice B.1, la BN vale). En el modelo colectivo la BN falla, y es la severidad la que la rompe.
- Chequeo del 02/12/2026: Semantic Scholar, 0 citas de 2607.25623 (la única cita de 2602.02398 es el propio 2607.25623);
  búsqueda web sin trabajos posteriores; API de arXiv con límite de consultas (429); Google Scholar bloqueado por el robot; Zenodo
  sin resultados pertinentes. Contexto: arXiv:2406.17726 (Panjer mixta (a(Θ), b(Θ); 0)) no toca credibilidad.
- Veredicto: **abierto** según los autores al 28/07/2026; no encontré quién lo cerrara.

## Estado de la formalización
- `lean/Contraejemplo.lean`: contraejemplo exacto, compila sin `sorry`; `#print axioms` da propext, Classical.choice y Quot.sound.
- `lean/Teorema.lean`: piezas algebraicas del Teorema 1 y de los corolarios, sin `sorry` y con axiomas estándar. Son `cheb_finito` (suficiencia con previa finita: la razón de verosimilitudes monótona hace crecer la esperanza posterior), `dos_puntos_necesidad` (Paso 5), `panjer_combinacion` (Corolario 2) y `no_go` (Corolario 3: a(r)/r^ν no decreciente, a < 1 y soporte no acotado ⇒ a ≡ 0).
- Falta en Lean: el modelo completo con historias (la factorización de la verosimilitud en movimientos elementales) y el paso de medida (previas generales, Teorema 5).

## Decisiones
- 2026-12-02: se usan (a,b) para Panjer y κ (o ν en general) para la forma de la severidad, porque el paper llama a a la forma Gamma.
- 2026-12-02: la caracterización se enuncia "para toda previa con soporte en 𝓡". Es la recíproca natural de los teoremas del paper, que no restringen la previa.

## Fuentes
- arXiv:2607.25623v1; arXiv:2602.02398v1; Shaked & Shanthikumar (2007), §1.C (orden de razón de verosimilitudes).
