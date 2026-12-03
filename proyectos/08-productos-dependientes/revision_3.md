# Revisión independiente, tercera ronda (Proyecto 08): lema de la franja y Teorema 5.1

**Texto revisado.** `TEOREMA.md` en el commit `68571f2`. Las líneas citadas son de esa versión:
- lema de la franja, l.160–169;
- Teorema 5.1, l.224–253.

Ambos tramos no cambiaron desde `77a129f`.

**Script.** `experimentos/revision_3.py` no importa código del autor, salvo en un punto: ejecuta la parte (a,b) de `exp12` para obtener sus cajas y auditarlas. Termina en `TODO OK` y tarda unos 3,5 minutos.

**Reejecución de los scripts del autor.** `exp11`, `exp09` y `exp12` reproducen sus salidas:
- `exp11`: la cota es ≤ −0,17866;
- `exp12`: 577 cajas, ρ_T ∈ [−0,150101, −0,148101] y g(1,1,1) ≥ 1,04118;
- `exp09`: los mismos números que `exp09_salida_ej2.txt`.

## Resumen de veredictos

| Afirmación | Líneas | Veredicto |
|---|---|---|
| Lema de la franja, parte 1: los signos se siguen de λ > 4(1+\|β\|) | 161–163 | **Correcto [D].** |
| Parte 2: cota E ≤ E₀(λ) + 3\|α\|(λ−1)log λ/(4λ) | 164 | **Correcto [D].** |
| Parte 2: raíz con λ > 5 en [−0,67, −2/3) | 165–168 | **Correcto [D, N].** Conviene una precisión sobre "por continuidad". |
| Parte 3: λ → 8,5774 | 169 | **Correcto.** La raíz de E₀ es 8,577356793. |
| 5.1, estructura | 225–229 | **Correcto.** |
| 5.1, Wang–Wang 2016, Teorema 3.2 y desigualdad de medias | 230 | **Correcto.** Lo cotejé con el preprint del 23/07/2015. |
| 5.1, clasificación de críticos | 231–237 | **Correcto en la conclusión.** El caso ρ = 0 está mal rotulado (ver T.3). |
| 5.1, esquina g(1,1,1) ≥ 1,041 | 251 | **Correcto en el resultado.** El código de `exp12` (d) no es estrictamente una cota inferior: omite la caja que cruza ρ = 0. Corregido da ≥ 1,04118 (ver T.4). |
| 5.1, Krawczyk: ¿cubre [corchete de ρ_T, 1]? | 247–250 | **Sí.** Verifiqué por separado el pegado entre cajas, que el texto no menciona (ver T.5). |
| 5.1, valor "M₃ ≈ 0,18454" | 245, 253 | **Hay que corregirlo:** el valor es **0,1845335**, que redondeado es 0,18453 (ver T.6). |

## S. Lema de la franja

**Parte 1 (l.161–163). Correcta.** Rehice cada desigualdad.

En [x₀, α]:
- b va de b(x₀) = Q(F(0)) = 0 a b(α) = β, así que b ∈ [β, 0];
- como f(x) ≥ ½ para x < 0 y f(b) ≤ (1+|β|)/2 (usa |θ| ≤ 1), se tiene |b′| ≥ 1/(2(1+|β|));
- entonces φ″ ≥ −|β| + |α|/(2(1+|β|)), que es > 0 si λ > 2(1+|β|);
- y ψ_L′ ≤ |x|(2|β| − |α|/(2(1+|β|))), que es < 0 si λ > 4(1+|β|).

En [β, 0]:
- a decrece de α a x₀, así que |a| ≥ |α|;
- |a′| = 2f(x)/f(a) ≤ 2(1+|β|);
- entonces a + 2xa′ ≤ −|α| + 4|β|(1+|β|) < 0, y ψ_R′ = a(a + 2xa′) > 0.

Estas son exactamente las tres verificaciones numéricas de `exp07`. Lo demás del régimen A ya era cualitativo.

**Control numérico (S3).** Con θ = −0,67, −0,668, −0,6668, −0,66667 y −0,6666667, en el s* real:
- λ ∈ [8,555, 8,5774], que es > 5 > 4(1+|β|);
- los signos reales de φ″, ψ_L′ y ψ_R′ son los correctos;
- φ″ queda por encima de la cota del lema.

**Parte 2 (l.164). Correcta.**
- La identidad de inclinación E_c[g] − E_u[g] = c·Cov_u(g, W)/E_u(1+cW) se verificó con sympy.
- Cov_u(log W, W) ≥ 0, porque las dos funciones son crecientes, y es ≤ (λ−1)log λ/4 por Popoviciu (rango × rango / 4).
- Con c = |θ||β| ≤ |α|/λ se obtiene la cota. Numéricamente, E(s) ≤ cota en 39 valores de s para cada uno de los 5 θ.
- **De paso, E ≥ E₀(λ),** porque la covarianza es ≥ 0. Eso da directamente E → +∞ cuando β → 0⁻, ya que E₀(λ) ∼ log λ − 3.

**Raíz con λ > 5 (l.165–168). Correcta.**
- **Sobre "existe por continuidad":** λ(s) = |α|/|β| es **estrictamente decreciente** en s (α = Q(s) crece y |β| = |Q(1−s/2)| crece). Así que s₅ es único, y λ > 5 en todo (1+θ/2, s₅), que es donde está la raíz. Conviene decirlo, porque si no, "una raíz entre el extremo y s₅" no garantiza λ > 5.
- |α(s₅)| < |x₀| porque s₅ > 1+θ/2.
- **Comprobación independiente (S2).** x₀ en forma estable, (2+3θ)/(1+√(1+θ(2+3θ))), en 4000 cajas de [−0,67, −2/3]. La cota da ≤ −0,1786634 < 0, igual que `exp11`.
- La cancelación de `exp11` en (−1+√d)/θ no le quita rigor; sólo ensancha los intervalos.
- Con `exp07` en [−1, −0,6668652], se cubre todo [−1, −2/3). **"No queda franja [N]" es correcto.**

## T. Teorema 5.1, θ = (−0,99; −0,98; −0,97)

**T.1 Estructura (l.225–229). Correcta.**
- La masa de la coordenada i en su parte baja [−1, lᵢ] la reciben las patas j y k: Fᵢ(lᵢ) = M_j + M_k, con M_j = 1 − F_j(r_j). Eso es exactamente la ecuación del sistema.
- Derivando, la conservación de masa vale punto a punto si lᵢ y rᵢ son monótonas, lo que el certificado da.
- El bloque es [lᵢ, rᵢ](ρ_T), negativo porque ρ_T < 0. Su masa es Fᵢ(rᵢ) − Fᵢ(lᵢ) = 1 − ΣM, igual en las tres coordenadas.
- Valores en dps 30: ρ_T = −0,149100597178493, κ = 0,004947075064, masa del bloque 0,1614462269. La masa total suma 1.

**T.2 Mezclabilidad (l.230). Correcta.** Bajé el preprint (Wang y Wang, *Joint Mixability*, 23/07/2015, math.uwaterloo.ca/~wang/papers/2015Wang-Wang-MOR.pdf):
- el Teorema 3.2 dice: "distributions with decreasing densities on their respective bounded supports … JM if the mean inequality (2.2) is satisfied";
- el párrafo siguiente extiende el resultado a densidades crecientes mediante −X;
- el Teorema 2.1(a) es la necesidad.

Aplicación al bloque:
- la densidad de log|Xᵢ| en el bloque es e^y(1+|θᵢ|e^y)/2, creciente;
- todos los largos valen ℓ = −log|ρ_T|;
- Σbᵢ − ℓ = log(|ρ_T|·|l₁l₂l₃|) = log κ = Σμᵢ por la definición de ρ_T, así que el lado derecho de (2.2), el que importa con densidades crecientes, vale con igualdad;
- el lado izquierdo es trivial, porque Σμ = Σa + 2ℓ ≥ Σa + ℓ;
- la mezcla da Σ log|Xᵢ| = log κ, es decir X₁X₂X₃ = −κ.

**T.3 Clasificación de críticos (l.231–237). Correcta en la conclusión; hay que corregir el rótulo de ρ = 0.**
- En un punto crítico, xᵢφᵢ′(xᵢ) = x₁x₂x₃ = p para todo i. Como P es monótono, ψᵢ⁻¹(p) = {lᵢ(ρ), rᵢ(ρ)} con ρ = ρ(p).
- Las identidades P = −ρl₁l₂l₃ dan:
  - (l,l,l) exige ρ = −1;
  - (l,r,r) exige ρ² = −ρ;
  - (r,r,r) exige ρ³ = ρ;
  - p = −κ da la superficie del bloque, donde g ≡ 0 porque toca la pata en ρ_T.
- **El caso ρ = 0 (p = 0).** El texto dice que "(l,r,r) con ρ = 0 da el punto (0, l_j, l_k)". En realidad (l,r,r) con ρ = 0 es (lᵢ, 0, 0). Ese punto **no es crítico**: φ_j′(0) = lᵢ(0)l_k(0) ≠ 0 = xᵢx_k.
  - Lo correcto: con p = 0, la ecuación ψ = p no basta en las coordenadas nulas. Hay que usar φᵢ′(0) = l_j(0)l_k(0) = x_jx_k, y eso fuerza exactamente un cero y las otras dos en l. Ese es el punto de pata (0, l_j, l_k).
  - Lo mismo vale para (r,r,r) con ρ = 0, que el texto omite al escribir "ρ = ±1".
  - La conclusión no cambia.
- **Borde.** φᵢ′(±1) = ±1, así que KKT deja sólo esquinas: (1,1,1), o patas con g = 0.
- **Control (T2).** En una grilla 81³ con φᵢ tabulados (6000 niveles de ρ), min g = 0.

**T.4 Esquina g(1,1,1) (l.251).**
- **Valor preciso:** cada Iᵢ = ∫φᵢ′ = 0,542094744373, iguales en las tres coordenadas, como exige la normalización. Entonces **g(1,1,1) = I₁ + I₂ = 1,084189489**. `exp09` da Iᵢ ≈ 0,5420557 por interpolación.
- El argumento de `exp12` (d) es correcto: sólo el tramo bajo con ρ ∈ [0,1] tiene φᵢ′ < 0. Pero el código suma sólo las cajas con ρ_a ≥ 0.
- **La caja [−0,0005; 0,0015] cruza 0 y queda afuera entera.** Lo que se omite del tramo negativo, en ρ ∈ [0; 0,0015], es ≥ −4,0·10⁻⁷ (calculado con intervalos sobre esa caja).
- La cota rigurosa es entonces ≥ 1,04118 − 4·10⁻⁷ > 1,041. **El enunciado se mantiene,** pero conviene que `exp12` incluya la parte ρ ∈ [0, ρ_b] de esa caja.

**T.5 Krawczyk (l.247–250). Cubre [−0,151101, 1] ⊃ [corchete de ρ_T, 1].**
- **Forma centrada.** G(m,R) ⊂ G(m,ρ_m) + G_ρ(m,R)(R − ρ_m) es el valor medio en ρ, válido, con G_ρ evaluado en toda la caja R.
- **Cerca de ρ = 1:** la primera caja es [1−w, 1]. La solución exacta en ρ = 1 es l = (−1,−1,−1), y lᵢ crece al bajar ρ, así que la extensión polinómica de Fᵢ fuera de [−1,1] no se usa en la solución.
- **Mis comprobaciones (T3):**
  - las 577 cajas son contiguas desde ρ = 1;
  - dl/dρ re-encerrado con **eliminación gaussiana propia** por intervalos (no Cramer) da los signos en 577/577 cajas;
  - el corchete de ρ_T, con Krawczyk propio en ρ puntual y primitiva propia, da E(−0,148101) > 0 > E(−0,150101). `exp12` evalúa en ρ_T^aprox ± 10⁻³ = −0,1481006 y −0,1501006, por eso los decimales difieren.
- **Una laguna que el texto no menciona: el pegado.** Krawczyk da unicidad *dentro de cada caja L*. No garantiza que las soluciones de dos cajas consecutivas coincidan en el ρ compartido. Si no coincidieran, el "camino" sería discontinuo y la construcción de masas se rompería.
  - Lo cerré con Krawczyk propio en cada ρ compartido, sobre la **envolvente** L_k ∪ L_{k+1}: **576/576 uniones** tienen solución única en la envolvente, así que el camino es continuo.
  - Conviene agregar este chequeo a `exp12`, o al menos mencionarlo.

**T.6 Valor (l.245 y l.253).** Calculé el primal y el dual por cuadratura independiente, con dps 20 y Newton en dps 30 sobre el camino:
- primal V = Σᵢ∫P dMᵢ − κ·(masa del bloque) = **0,18453348324721**;
- dual Σ Eφᵢ (normalizado con g = 0 en las patas) = **0,18453348324721**, igual en 14 dígitos.

El "dual ≈ 0,184542" de `exp09` es error de interpolación (≈ 9·10⁻⁶). Por lo tanto, **M₃ = 0,1845335…** y "M₃ ≈ 0,18454" debería decir **0,18453**. El LP extrapolado (0,18456) está en el rango esperable.

## Correcciones sugeridas (no editadas)

1. l.165: decir que λ(s) es estrictamente decreciente, así que s₅ es único y λ > 5 entre el extremo y s₅.
2. l.234–235: rehacer el caso ρ = 0 como en T.3. (l,r,r) con ρ = 0 no es crítico; el punto (0, l_j, l_k) sale de p = 0 con exactamente un cero. Agregar ρ = 0 al caso (r,r,r).
3. `exp12` (d): incluir el tramo ρ ∈ [0, ρ_b] de la caja que cruza 0. Con eso la cota queda ≥ 1,0411.
4. `exp12` (a): agregar el chequeo de pegado entre cajas (Krawczyk en la envolvente en cada ρ compartido) y mencionarlo en l.248.
5. l.245 y l.253: M₃ = 0,1845335 (redondeado, 0,18453); dual 0,1845335 (no 0,184542); Iᵢ = 0,5420947; g(1,1,1) = 1,08419.

## Salida de `revision_3.py` (resumen)
```
OK  S1: identidad de inclinación (sympy); 0 <= Cov <= (λ-1)logλ/4
OK  S2: cota <= -0.1786634 < 0 en [-0.67, -2/3] (4000 cajas, x0 estable)
OK  S3: E <= cota del lema; en s*: λ > 5 > 4(1+|β|); signos reales correctos; raíz de E0 = 8.577356793
OK  T1: monotonías; ρ_T = -0.149100597178493; I_i iguales = 0.542094744373; V = D = 0.18453348324721; g(1,1,1) = 1.084189489
OK  T2: min g en grilla 81³ = 0
OK  T3: 577 cajas contiguas; signos con Gauss propio 577/577; pegado 576/576; corchete de ρ_T con Krawczyk propio
    T3(iii): caja [-0.0005, 0.0015] cruza ρ = 0; lo omitido en (d) es >= -4.0e-7
RESULTADO: TODO OK
```
