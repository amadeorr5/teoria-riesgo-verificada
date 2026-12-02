# Intentos — Proyecto 04 (orden de credibilidad con frecuencia de Panjer, radar R9)

## Intento 1 (2026-12-02): enunciado exacto y chequeo de novedad
- **Idea.** Leer los dos papers, fijar las definiciones y confirmar que el problema sigue abierto.
- **Qué se hizo.** Leí arXiv:2607.25623v1 completo: Model 1, Def. 2 (orden ≤_H), Def. 3 (orden de credibilidad completo), Thms 1–4 y §7. También el Apéndice B.1 y la §7 de arXiv:2602.02398v1. Busqué citas en Semantic Scholar (2607.25623: 0 citas; 2602.02398: sólo la de 2607.25623). Hice búsquedas web. La API de arXiv respondió 429, Google Scholar bloqueó el robot y Zenodo no trajo nada pertinente.
- **Resultado.** Los cuatro teoremas del paper son **sólo suficientes** (orden LR de la posterior). Del lado de la frecuencia cubren Poisson y CMP, y en §7 los autores declaran abierta la extensión a "richer frequency models". Lee et al. prueban la BN sólo para conteos, sin severidad. Ojo con la notación: en el paper, *a* es la forma de la Gamma. Acá la forma es κ y (a, b) son los parámetros de Panjer.
- **Decisión.** Abierto. Atacar con una caracterización exacta "para toda previa".

## Intento 2 (2026-12-02): contraejemplo exacto con BN (geométrica) de media R
- **Idea.** La cuenta del radar dice que, al agregar un siniestro chico, la verosimilitud se multiplica por q(r)·(1/r)e^{−y/r}, que decrece en r si q(r)/r decrece. Con previa de dos puntos, eso se convierte en una violación exacta.
- **Qué se testeó.** `exp01`: previa ½δ₁ + ½δ₂, geométrica de media r y exponencial de media r, con y = 2 log(6/5). Fracciones exactas.
- **Resultado.** P(S₂>0|h') = 77/138 < 17/30 = P(S₂>0|h), y E[S₂|h'] = 47/23 < 11/5. **Contraejemplo confirmado.** La violación en x = 0 vale exactamente para y < 2 log(3/2).
- **Decisión.** Certificarlo en Lean (intento 6) y generalizarlo.

## Intento 3 (2026-12-02): previa Gamma continua (el caso estándar)
- **Idea.** Ver si con una previa Gamma, sin elegir puntos a mano, la BN de media λR también falla, y para qué κ.
- **Qué se testeó.** `exp02` (mpmath, 30 dígitos): h vacía contra un siniestro de monto y, con α, ρ, λ, κ ∈ {0,25; 0,5; 0,9; 1; 2} e y ∈ {10⁻⁶, …, 0,5}.
- **Resultado.** Con κ ≥ 0,9 la violación aparece siempre que y es chico, tanto en x = 0 como en la media. Con κ ∈ {0,25; 0,5} y h vacía no hubo violación en estos casos.
- **Decisión.** Mirar historias base cargadas para κ < 1.

## Intento 4 (2026-12-02): κ < 1 con historia base cargada
- **Idea.** Con κ < 1, φ(r) = a(r)/r^κ es unimodal (crece hasta r* = (1−κ)ρ/(κλ) y después decrece). Una historia con muchos siniestros grandes empuja la posterior a la zona decreciente.
- **Qué se testeó.** `exp03`: n₀ siniestros de total s₀ ∈ {(1,5), (2,20), (3,60), (5,200)}, contra el mismo más un siniestro chico.
- **Resultado.** Hay violación también con κ = 0,25 y κ = 0,5, en x = 0 y en la media, para casi todos los (α, ρ). Con ρ = 5, κ = 0,25 hace falta una historia más cargada que las probadas.
- **Decisión.** Formular la caracterización para toda previa (intento 5) y dejar como conjetura la falla para previas Gamma con todo κ > 0.

## Intento 5 (2026-12-02): caracterización exacta para toda previa — DEMOSTRADA
- **Idea.** Previas de dos puntos más x = 0 dan la necesidad: P(S>0|h) es afín en el peso posterior. El orden ≤_H se genera con dos movimientos elementales (subir un monto, agregar un siniestro). Para la suficiencia: orden LR de la posterior, Chebyshev y acoplamiento.
- **Qué se testeó.** `exp04` (aleatorio, 10 frecuencias × 8 severidades): en los 30 casos donde el criterio dice "vale" hubo **0 violaciones en 4500** pares de historias con previas aleatorias (supervivencia completa con severidad Gamma, x = 0 para las demás). En los 50 casos donde dice "falla", el testigo de la demostración (dos puntos y un siniestro chico) encontró la violación las 50 veces. `exp05` verificó los pasos de la prueba: Γ_g(c) = c^{θ₀} en la grilla, el Paso 2 (0 discrepancias), las identidades de los corolarios (sympy) y la Proposición 4 (previa Gamma: falla para BN con κ = 1 y 2, y para Poisson con κ = 1,5; el control con Poisson y κ = 1 no viola).
- **Resultado.** `TEOREMA.md`. **Teorema 1:** el orden vale para toda previa ⇔ vale para toda previa de dos puntos ⇔ (C1) y (C2): q_n(r₂)/q_n(r₁) ≥ c Γ_g(c). Con log g(e^v) cóncava, (C2) se reduce a que q_n(r)/r^ν sea no decreciente. Para la (a,b,0), eso es a/r^ν y (a+b)/r^ν no decrecientes. **No-go:** con soporte de R no acotado, sólo la Poisson; **la BN falla para cualquier vínculo y cualquier κ > 0**, y lo mismo pasa en la (a,b,1) con a > 0. **Proposición 4:** si φ es estrictamente decreciente, falla para toda previa no degenerada. Así, los Thms 1 y 2 del paper son exactos.
- **Decisión.** Lean: el contraejemplo ya; el teorema con previa finita, más adelante.

## Intento 6 (2026-12-02): certificado Lean del contraejemplo
- **Idea.** Elegir y = 2 log(6/5) hace que todas las exponenciales sean racionales: exp(−y/2) = 5/6 y exp(−y) = 25/36.
- **Qué se testeó.** `lean/Contraejemplo.lean`: los pesos posteriores (2/5 y 8/23), `viola_orden_estocastico` (77/138 < 17/30), `baja_la_prima` (47/23 < 11/5) e `yy_pos`.
- **Resultado.** Compila sin `sorry` con `lake env lean`. `#print axioms` da propext, Classical.choice y Quot.sound.
- **Decisión.** Siguiente paso: formalizar el Teorema 1 para previas de soporte finito, que es álgebra sobre sumas finitas.

## Intento 7 (2026-12-02): κ < 1 con previa con densidad — DEMOSTRADO (Teorema 5)
- **Idea.** Para κ < 1, φ = a/r^κ crece hasta r* y después decrece. Con T períodos idénticos, cada uno con un siniestro de monto s(r₀) elegido para que la log-verosimilitud ℓ tenga su máximo único en r₀ > r*, la posterior se concentra en r₀ a escala 1/√T. Ahí φ y p₀ son estrictamente decrecientes, y entonces Cov(φ, p₀) ≳ 1/T > 0, mientras que la masa fuera de un entorno es exponencialmente chica. Después se aplica el límite y → 0 de la Proposición 4.
- **Qué se testeó.** `exp06` (mpmath, 40 dígitos, previa Gamma): ℓ'(r₀) = 0 numéricamente; T·Cov converge al valor de Laplace φ'(r₀)p₀'(r₀)/(−ℓ''(r₀)) > 0; y la violación aparece desde T = 20 con (ρ, κ) = (5; 0,25), el caso que exp03 no rompía, y desde T = 50 con κ = 0,1.
- **Resultado.** Teorema 5 en `TEOREMA.md` §8, con prueba elemental (Taylor, sin invocar Laplace). Cuadro completo para la BN de media λR: con κ ≥ 1 falla con toda previa no degenerada; con κ < 1 vale si el soporte está en (0, r*] y falla si hay densidad positiva más allá de r*. **La conjetura del radar R9 queda demostrada.**
- **Decisión.** Siguiente: Lean del Teorema 1 con previa finita.

## Intento 8 (2026-12-02): Lean de las piezas algebraicas
- **Idea.** Formalizar lo que es álgebra pura: la desigualdad de Chebyshev con razón de verosimilitudes monótona sobre una previa finita (es la suficiencia con previa finita), la necesidad con dos puntos, la combinación de Panjer y el no-go.
- **Qué se testeó.** `lean/Teorema.lean` con `lake env lean`; `#print axioms` de los cuatro teoremas.
- **Resultado.** Compila sin `sorry`, con axiomas estándar. `cheb_finito` usa productos cruzados (sin dividir) y una doble suma con términos ≥ 0, sin hipótesis de positividad de L ni de L'. `no_go` usa `Real.rpow`, con ν > 0 real.
- **Decisión.** El modelo completo con historias queda para después: hace falta definir historias, el orden ≤_H y la factorización en movimientos elementales.

## Intento 9 (2026-12-02): correcciones de la revisión independiente (revision.md, G1–G7)
- **Idea.** Atender cada observación. La de fondo es G5: las leyes truncadas tienen P(N=0) ≡ 0, y la prueba de necesidad en x = 0 no dice nada sobre ellas.
- **Qué se hizo.**
  - G2: medibilidad de r ↦ p_{t,n}(r) en §1.
  - Necesidad (G4, G5): (P0) se reemplazó por la hipótesis de separación (P), "existe x con F_{r₂}(x) < F_{r₁}(x)". Tiene dos condiciones suficientes: (P0) (x = 0) y (P0\*) (p₀ igual en r₁ y r₂, con p₁ r^{−ν} estrictamente decreciente). Para la segunda se agregó el **Lema 3** (versión con x ↓ 0 del Paso 5, usando p₁(r)r^{−ν} en lugar de p₀) y se reescribió el Paso 5. Así quedan **demostrados** el Corolario 3 para vínculos con p₀ constante y el Corolario 4 para ETNB, logarítmica y BN truncada.
  - G3: interior no vacío en la observación sobre la concavidad de B.
  - G1: se cita la Proposición 4 para previas con densidad, y se agregó el **Lema 4**, que aproxima una previa de dos puntos por densidades usando la continuidad de p_n.
  - Además: los Thms 3–4 del paper son exactos cuando el soporte es un intervalo.
  - G6: en el Teorema 5, la hipótesis de densidad ahora es local (Π restringida a J₀).
  - G7: el "cuadro completo" ya no se presenta como dicotomía, con el ejemplo {0,4; 3}.
  - README: "β ≥ κ", "B cóncava" y la hipótesis (P) en el Corolario 3.
- **Qué se testeó.** `exp07`: logarítmica, BN cero-truncada y BN con p₀ ≡ 1/2 constante (el ejemplo de la revisión), con κ ∈ {0,5; 1}. (F₁ − F₂)/x^ν converge al valor del Lema 3, y el testigo de dos puntos con un siniestro chico viola el orden en x = 10⁻³ en los 6 casos.
- **Resultado.** Las siete observaciones están resueltas. G5 se resolvió con una prueba (Lema 3), no bajando el resultado a conjetura.
- **Decisión.** Volver a R2.
