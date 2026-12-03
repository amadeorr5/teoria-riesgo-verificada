# Revisión 4 (independiente): Teorema 6 de `INMERSION_INFCONV.md`

Fecha: 2026-12-03. Texto revisado: `INMERSION_INFCONV.md` en el commit `b1fc0f1`, con `TEOREMA.md` y `CARACTERIZACION_GENERAL.md` para la notación.

Script: `experimentos/revision_4.py`. Trabaja en racionales exactos, no usa código del proyecto y termina en `TODO OK`.

Fuente: Liu–Schied, arXiv:2511.00717v1, versión HTML. Leí la definición (1), 𝓗, 𝓗_I, 𝓗_D, la capacidad continua y la Proposición 8 con la frase que la sigue.

## Resumen de veredictos

| Punto | Veredicto |
|---|---|
| (a) Lema 7 | **Correcto.** |
| (b) Lema 8 | **Correcto**, incluidos los bordes u ≤ δ y v′ ≤ δ y la unicidad del reparto. Verificado además con una calculadora exacta de S_E en 563 eventos. |
| (c) Eventos C_a, O_a y valores de ρ | **Correctos.** Hay construcción explícita, asignaciones explícitas y un control con 4000 asignaciones al azar por caso. |
| (d) Contradicción final | **Correcta**, sin ninguna hipótesis sobre Λ ni sobre w (salvo que w tome valores reales). |
| (e) Hipótesis de la Proposición 8 | **Se cumplen todas salvo la monotonía de Λ₂, que falla en un punto.** La muesca sí cambia ρ₂. |
| (f) Robustez | **En el lado de la representación, robusto**: no es ΛVaR^w con inf estricto, ni ΛVaR^{+,w}, ni con {X ≥ x}. **En el lado de los agentes no**: si ρ₁ y ρ₂ se definen con desigualdad estricta, la muesca es invisible y el ejemplo desaparece. Hay que decirlo. |

## (a) Lema 7

**Aceptación.** "E aceptable en x" equivale a que exista F ⊆ E con x ∈ L¹_{ℙ₁(F)} + L²_{ℙ₂(E∖F)}. Es exactamente el conjunto 𝒜_x de la Proposición 8. Con wᵢ = ℙᵢ continuas y λᵢ⁻ = δ > 0, sus hipótesis se cumplen.

**Cota inferior.** Λᵢ ≤ M < 1 da ρᵢ > −∞. Si x = x₁ + x₂ con xᵢ factibles, entonces {X > x} ⊆ E₁ ∪ E₂. Con F = {X > x} ∩ E₁ vale ℙ₁(F) ≤ Λ₁(x₁) y ℙ₂({X > x} ∖ F) ≤ ℙ₂(E₂) ≤ Λ₂(x₂).
- Para x < c, el evento {X > x} = Ω no es aceptable.
- Para x ∈ [c, c+k), el evento es E.
- Tomando xᵢ < ρᵢ + η se obtiene la cota.

**Cota superior.** Recalculé el álgebra. Con X₁ = x₁ − (x−c) + (k + x − c)·1_F:
- X₂ = x₂ + k·1_E − (k + x − c)·1_F;
- X₂ vale x₂ fuera de E, x₂ − (x−c) ≤ x₂ en F, y x₂ + k en E∖F;
- {X₁ > x₁} = F, porque k + x − c > 0 y −(x−c) ≤ 0.

La asignación (X, 0) da c + k, porque ρ₂(0) = 0 y Λ₁ ≥ δ > 0. Las variables son acotadas, así que la elección de 𝒳 no importa. **Correcto.**

**Ω nunca es aceptable.** Si ℙ₁(F) ≤ M, entonces ℙ₂(F) ≤ (3/2)M = 21/40, y ℙ₂(Ω∖F) ≥ 19/40 > M. El script lo confirma: S_Ω = ∅.

## (b) Lema 8

**Reducción.** Las densidades son constantes en L y en R, así que F ⊆ E sólo importa por (α, β) = (|F∩L′|, |F∩R′|) ∈ [0,l]×[0,r]. Además, como Lebesgue es no atómica, todo (α, β) de la caja se realiza. En esas variables:
- u = α + β;
- v′ = (l−α)/2 + 3(r−β)/2;
- u + v′ = l/2 + 3r/2 + (α − β)/2.

**Bordes.**
- u ≤ δ da v′ ≥ v + (3/2)r − (3/2)δ > M, por la tercera condición de (H).
- v′ ≤ δ da |E∖F| ≤ 2δ, y u ≥ l + r − 2δ > M, por la cuarta.
- Las dos cotas son exactas: la densidad de ℙ₂ vale ≤ 3/2 y ≥ 1/2.
- Sin (H) el lema no vale: por ejemplo, E ⊆ R con r = 3/40 tiene S_E = ℝ, porque u = 0 deja v′ = 9/80 ≤ M. El texto ya restringe el lema a (H).

**Unicidad.** u + v′ ≥ r + v, con igualdad si y sólo si α = 0 y β = r, es decir F = R′ salvo nulos. Los demás F aportan dentro de (−∞, −(u+v′)] ⊆ (−∞, a_E). El aporte de F = R′ es:
- (−∞, −r] + (−∞, −v] = (−∞, a_E] si v ∉ (9/80, 9/40];
- (−∞, −r] + ((−∞, −v] ∖ {y₀}) = (−∞, a_E] si 9/80 < v < 9/40, porque el punto quitado es interior;
- (−∞, −r] + (−∞, −v₀) = (−∞, a_E) si v = v₀.

**Verificación exacta.** La calculadora propia recorta el polígono de (α, β) por las regiones de u y v′, minimiza u + v′ en los vértices y decide si es abierto o cerrado sobre la cara minimizante. En los 563 eventos de la grilla 1/80 que cumplen (H) da exactamente:
- a_E = −(r+v);
- abierto si y sólo si v = v₀;
- cara minimizante = {(0, r)}, es decir un reparto óptimo único.

**Lo que no está escrito.** "Todo S_E es semirrecta" fuera de (H) está escrito sin prueba (§3, última frase). Es cierto y sale en una línea:
- cada aporte L¹_u + L²_{v′} es ℝ, ∅ o una semirrecta izquierda, porque el punto que le falta a L²_{v′} es interior o el otro sumando es ℝ;
- una unión de semirrectas izquierdas es una semirrecta izquierda, ℝ o ∅.

Conviene escribir esa línea.

## (c) Eventos de prueba y valores de ρ

**Construcción explícita.**
- C_a = [0, 2/5) ∪ [1/2, 1/2 + r) con r = −a − 1/5 ∈ [1/4, 3/10]. Entonces v = 1/5 ≠ v₀.
- O_a = [0, 9/20) ∪ [1/2, 1/2 + r) con r = −a − 9/40 ∈ [9/40, 11/40]. Entonces v = 9/40 = v₀.
- En los dos casos l ≤ 1/2 y r ≤ 1/2.
- (H) se cumple para todo a del intervalo. En los extremos, v + 3r/2 vale 0,575 o 0,5625 (> 0,365) y l + r vale 0,65 o 0,675 (> 0,37).

**Valores exactos** (Lema 7 más la calculadora), para 21 valores a ∈ [−1/2, −9/20], con paso 1/400:
- S_{C_a} = (−∞, a] y S_{O_a} = (−∞, a);
- ρ(a + k·1_{C_a}) = a y ρ(a + k·1_{O_a}) = a + k;
- para los 210 pares a′ < a, con c = (a′+a)/2 y c + k = a: ρ(c + k·1_{O_a}) = c y ρ(c + k·1_{C_{a′}}) = c + k.

**Cotas superiores explícitas.** Discreticé Ω en 40 celdas: con a ∈ {−1/2, −9/20}, los eventos son uniones de celdas. Escribí un ΛVaR exacto propio para variables simples, recorriendo los tramos de ℙ(X > x) y los conjuntos de nivel con la muesca. La asignación del Lema 7 con F = R′, x₁ = −r y x₂ = −v da ρ₁(X₁) + ρ₂(X₂) ≤ a para C_a, como se esperaba.

**Cotas inferiores.** Salen del argumento de cubrimiento (Lema 7) más la calculadora. Como control, 4000 asignaciones al azar por caso (de la forma del Lema 7 con F perturbado, y valores al azar) **nunca** bajan del valor exacto:
- O_a da exactamente a + k como mínimo hallado;
- C_a da ≥ a + k. Las asignaciones al azar no encuentran el óptimo a, que sí encuentra la explícita. Es esperable.

## (d) La contradicción final

De los cuatro valores de ρ se obtiene, para a′ < a:
- **w(C_a) < w(O_a).** Hay y ∈ [a, a+k) con w(C_a) ≤ Λ(y), y w(O_a) > Λ en todo [a, a+k).
- **w(O_a) < w(C_{a′}).** Hay y ∈ [c, c+k) con w(O_a) ≤ Λ(y), y w(C_{a′}) > Λ en todo [c, c+k).

Además, w(Ω) > Λ en todo punto, por ρ(c) = c. Los intervalos (w(C_a), w(O_a)) son entonces no vacíos y disjuntos dos a dos. Son incontables y cada uno contiene un racional distinto: absurdo.

**No usa nada de Λ:** ni valores en [0,1], ni monotonía, ni medibilidad. Sólo los cuatro valores de ρ y que w sea real. Tampoco necesita que w sea monótona. **Correcto.** Es exactamente la obstrucción de la Proposición 4, ahora con una inf-convolución concreta.

## (e) Hipótesis de la Proposición 8 y efecto de la muesca

Según el paper (HTML de arXiv v1):
- 𝓗 = {Λ: ℝ → (0,1)};
- 𝓗_I y 𝓗_D son las crecientes y las decrecientes **en sentido débil**;
- la Proposición 8 pide Λᵢ ∈ 𝓗, λᵢ⁻ > 0 y wᵢ continuas, y concluye ΛVaR^w si todas están en 𝓗_I o todas en 𝓗_D;
- no pide nada de Ω ni de 𝒳 más allá de 𝒳 ⊇ las acotadas.

El ejemplo cumple:
- Λᵢ con valores en [δ, M] ⊂ (0,1), λᵢ⁻ = δ > 0;
- ℙᵢ continuas, no atómicas y equivalentes;
- Λ₁ ∈ 𝓗_D.

Λ₂ no está en 𝓗_D: Λ₂(y₀) = 9/80 < Λ₂(y₀ + ε) ≈ 9/40. Tampoco está en 𝓗_I. **Única hipótesis que falla: la monotonía de Λ₂, en el punto y₀.**

**La muesca importa.** Con la definición del paper (≤ puntual), cambia ρ₂ misma. Sea X = y₀ + k·1_E con ℙ₂(E) = 9/40:
- con la muesca, ρ₂(X) = y₀ + k = −1/8 (con k = 1/10);
- sin la muesca, ρ₂(X) = y₀ = −9/40.

Y sin la muesca (Λ₂ = Λ₁), S_{O_a} = (−∞, a] pasa a ser cerrado y el encadenamiento C/O desaparece, como debe ser por la Proposición 8.

## (f) Robustez

**Lado de la representación: robusto.** Con ρ fijo, tampoco es representable en las otras tres formas. Cambian sólo los extremos de las ventanas:
- **inf con desigualdad estricta:** w(O_a) ≥ Λ en [a, a+k) y w(C_a) < Λ(y) para algún y, y lo análogo con a′;
- **{X ≥ x}:** las ventanas pasan a (a, a+k];
- **sup, ΛVaR^{+,w}:**
  - ρ(c) = c da Λ > w(∅) en todo punto;
  - ρ(a + k·1_{C_a}) = a da w(C_a) < Λ en (a, a+k);
  - ρ(a + k·1_{O_a}) = a + k da yₙ ↑ a+k con w(O_a) ≥ Λ(yₙ);
  - entonces w(C_a) < w(O_a), y lo análogo con a′ < a. Es la misma cadena incontable.

**Lado de los agentes: no robusto.** Si ρᵢ = inf{x : ℙᵢ(X > x) < Λᵢ(x)}, la muesca es invisible.
- Si y₀ es factible para Λ₁, entonces ℙ₂(X > y₀) < 9/40.
- Para y ↓ y₀ vale ℙ₂(X > y) ≤ ℙ₂(X > y₀) < −y, así que hay puntos factibles a la derecha y el ínfimo no cambia.
- Los conjuntos de nivel estrictos {Λ₂ > v} sólo pierden y₀ cuando y₀ < −v, es decir cuando es interior. La calculadora lo confirma, y en 3000 variables al azar ρ₂ con y sin muesca coinciden.
- Con esa convención el ejemplo se reduce al caso monótono Λ₂ ≡ Λ₁.

Con la forma sup para los agentes, la muesca sí cambia valores, pero no analicé si la inf-convolución sigue siendo un contraejemplo.

El paper usa la convención débil (≤), así que el Teorema 6 vale tal como está enunciado. Pero el "casi en todas partes" del §5 depende de esa convención. Hay que decirlo para no sobrevender.

## Correcciones sugeridas

1. §3: agregar la línea que prueba que **todo** S_E, también fuera de (H), es ℝ, ∅ o una semirrecta izquierda, y por lo tanto que están anidados. Hoy está afirmado sin prueba.
2. §0 y §5: aclarar que la muesca de un punto importa por la convención débil ≤ de la definición (1) del paper. Con desigualdad estricta en los agentes es invisible y el ejemplo desaparece. Con la forma sup en los agentes no está analizado.
3. §4: agregar que la imposibilidad vale también para ΛVaR^w con inf estricto, con {X ≥ x} y para ΛVaR^{+,w}. Es la misma cadena, con ventanas semiabiertas distintas.
4. Lema 7: explicitar que ρ₂(0) = 0 y que ρ₁(X) ≤ c + k porque Λ₁ ≥ δ > 0. Son las dos piezas de la asignación (X, 0).
5. §4, menor: la línea "para c ∈ (a, a+k) cualquiera…" no se usa en la prueba y se puede sacar.

**Conclusión:** el Teorema 6 es correcto tal como está enunciado, bajo la definición del paper.

## Salida de `revision_4.py`
```
OK  nivel: conjuntos de nivel (≥ y >) de Λ1, Λ2 coinciden con la definición puntual
OK  S: Lema 8 en 563 eventos (H) de la grilla 1/80: S_E = (-∞, -(r+v)] salvo v = v0, abierto; reparto óptimo único F = R'
OK  S: S_Ω = ∅ (Ω nunca aceptable) y S_∅ = ℝ
OK  S: sin (H) (p. ej. E ⊆ R chico) S_E = ℝ: la forma exacta del Lema 8 necesita (H)
OK  T: para 21 valores a ∈ [-1/2, -9/20]: C_a y O_a cumplen (H), S_C = (-∞,a], S_O = (-∞,a), ρ(a+k1_C) = a, ρ(a+k1_O) = a+k
OK  T: para 210 pares a' < a, c ∈ (a',a), c+k = a: ρ(c+k1_O_a) = c y ρ(c+k1_C_a') = c+k
OK  A: asignación explícita del Lema 7 alcanza ρ(a+k1_C_a) <= a; C-0.5: valor -0.5, mínimo al azar -0.4; O-0.5: valor -0.4, mínimo al azar -0.4; C-0.45: valor -0.45, mínimo al azar -0.35; O-0.45: valor -0.35, mínimo al azar -0.35
OK  U: sin la muesca (Λ2 = Λ1) S_{O_a} = (-∞, a] es cerrado: el encadenamiento C/O desaparece
OK  V: con ≤ la muesca cambia ρ2(y0 + k1_E), ℙ2(E) = 9/40: -1/8 (con muesca) vs -9/40 (sin)
OK  V: con desigualdad estricta la muesca es invisible: ρ2 con y sin muesca coinciden en 3000 variables
RESULTADO: TODO OK
```
