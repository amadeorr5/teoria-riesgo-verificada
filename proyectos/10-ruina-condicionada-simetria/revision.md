# Revisión independiente — proyecto 10 (Lorek–Markowski, Conjetura 2.9)

**Fecha:** 2026-12-02. **Revisor:** referee adversarial independiente (IA usada como herramienta de revisión, a pedido de Amadeo).
**Objeto:** `TEOREMA.md` (79 líneas; las referencias `l. N` son a ese archivo), `README.md` y `lean/Simetria.lean`.
**Fuentes que leí:**
- La fuente LaTeX de arXiv:1812.00687v2, `sections/gambler.tex`.
- El PDF de Springer, doi:10.1007/s11009-025-10181-7, de acceso abierto. Confirmé ahí el texto de la Conjetura 2.9.
- W. A. Beyer, M. S. Waterman, *Symmetries for conditioned ruin problems*, Math. Mag. 50(1) (1977) 42–45. Reimpresión en dornsife.usc.edu/msw.
- T. Lengyel, *The conditional gambler's ruin problem with ties allowed*, Appl. Math. Lett. 22 (2009) 351–355. Preprint en sites.oxy.edu/lengyel.

**Numérica:** escribí `experimentos/revision.py` sin abrir `exp01`–`exp05`.

## Veredicto por afirmación

| Afirmación | Veredicto |
|---|---|
| Marco y enunciado (l. 7–13) | **Coinciden** con el paper (arXiv v2 y versión publicada). |
| Teorema 1, r^i w'(n,i) = r^N w(n,i) | **Correcto.** Da la Conjetura 2.9 **tal como está enunciada**. |
| Corolario para B y subjuegos; T sin condicionar no simétrica | **Correcto.** |
| Lean `Simetria.lean` | **Compila**: 43 s, axiomas `propext`, `Classical.choice`, `Quot.sound`. **Es fiel**, con dos salvedades menores (§3). |
| Transformada h y recíproca para las cadenas (N ≥ 3) | **Correctas.** |
| N = 3: un arranque fuerza r constante | **Correcto** (simbólico exacto). |
| N = 4: contraejemplo a la recíproca con un solo arranque | **Correcto, exacto.** Simétrica desde i = 1 y desde i = 2, no desde i = 3. Verifiqué también la caracterización para i = 1. |
| Novedad del método | **Hay que matizarla mucho.** El argumento por transformada h ya está en Beyer–Waterman (1977), con tasas dependientes de la posición, y se extiende sin cambios. La identidad del Teorema 1, en forma de funciones generadoras, está en Lengyel (2009) para p y q constantes. Ver §5. |

**Conclusión.** La Conjetura 2.9 es verdadera y la prueba es correcta (en papel y en Lean). Pero es una consecuencia casi inmediata del argumento de Beyer–Waterman (1977), que Lorek–Markowski citan sin notar que cubre su caso. Lo nuevo es:
- el cierre explícito de la conjetura publicada en 2025;
- la formalización en Lean;
- los resultados sobre la recíproca (N = 3, y el contraejemplo con N = 4 para un solo arranque).

## 1. Enunciado contra el paper
- **Marco** (`gambler.tex`, l. 1–20): N ≥ 2, p(0) = q(0) = p(N) = q(N) = 0, y p(i), q(i) > 0 con p(i) + q(i) ≤ 1 en el interior. Hay lazo con probabilidad 1 − p − q. r(i) = q(i)/p(i). Coincide con l. 9–10.
- **Definiciones:** T_{j:i:k}, W (condicionado a X_T = k) y B; p ↔ q; "simétrica" significa igualdad en distribución. Coinciden con l. 10–11.
- **Teorema del paper:** E W simétrica si r es constante. **Conjetura** (l. 368–374 de `gambler.tex`; *Conjecture 2.9* en el PDF publicado): con r constante, la ley de W_{0:i:N} es simétrica en p y q. Coincide con l. 12–13, con los antecedentes citados igual que en el paper.

## 2. El Teorema 1 da la conjetura tal cual
- **Argumento por trayectorias** (l. 21–26). Al cambiar p ↔ q, cada paso hacia arriba desde x pasa de p(x) a q(x) = r·p(x), cada paso hacia abajo pasa de q(x) a p(x) = q(x)/r, y los lazos no cambian. Una trayectoria ganadora de i a N tiene U − D = N − i, así que su peso se multiplica por r^{N−i}. Correcto.
- **Inducción** (l. 28–35). Comprobé los tres términos y está bien.
- **Corolario** (l. 39–43). Sumando en n, ρ'(i) = r^{N−i}ρ(i). Para 1 ≤ i ≤ N−1 vale ρ(i) > 0, porque p > 0. Entonces P(W' = n) = P(W = n) para todo n. Es **exactamente** la Conjetura 2.9: misma W_{0:i:N}, mismo intercambio p ↔ q, misma hipótesis (r constante) y sin hipótesis extra.
- **Para B** el factor es r^{−i}, y el argumento vale igual para cualquier subjuego con r constante en el interior. T sin condicionar es una mezcla de W y B con pesos ρ y 1 − ρ, que cambian, así que no es simétrica en general. Correcto.
- **Numérica, exacta (Q1).** Tomé 60 cadenas con p(i) **variables** y r constante racional, N ≤ 7 y n ≤ 30. La identidad r^i w' = r^N w no falla ninguna vez. Además, las funciones generadoras condicionadas U_i(x)/U_i(1) de (p, q) y (q, p) coinciden como funciones racionales para todo i, en todos los casos con N ≤ 5. Esto cubre todo n, no sólo n ≤ 30.

## 3. Lean (`lean/Simetria.lean`)
- `lake env lean …` compila en 43 s sin errores ni `sorry`. `#print axioms` de `escala`, `ley_condicional_simetrica`, `nucleo_h_transformada` y `ley_perder_simetrica` da `[propext, Classical.choice, Quot.sound]`.
- **Fidelidad:**
  - `w` es la recursión de primer paso de P_i(T = n, X_T = N): w 0 i = [i = N], y en n+1 los estados absorbentes dan 0. La resta natural i − 1 sólo aparece con i ≥ 1.
  - `escala` es la identidad del Teorema 1, para todo n e i ≤ N, con la hipótesis q = r·p sólo en el interior. No pide p, q ≥ 0, lo que la hace más general sin hacerla falsa.
  - `ley_condicional_simetrica` es la conjetura, con ρ := Σ' w.
- **Salvedad (a).** ρ es un `tsum` sin hipótesis de sumabilidad ni de ρ > 0. Si w no fuera sumable, Lean daría ρ = 0, y la igualdad w'/ρ' = w/ρ se volvería 0 = 0. Para una cadena genuina (p, q ≥ 0 con p + q ≤ 1), w ≥ 0 es sumable con suma ρ(i) ∈ (0, 1] si 1 ≤ i ≤ N. Así que el teorema dice lo que debe, pero la sumabilidad y la positividad quedan fuera de Lean, junto con la identificación de la recursión con la medida de la cadena. Ambas cosas están declaradas en el README, l. 31–34. Sugiero agregar un lema `0 < rho` para cadenas genuinas, o al menos un comentario en el enunciado.
- **Salvedad (b).** `nucleo_h_transformada` usa la fórmula cerrada `rhoF` = (1 − r^i)/(1 − r^N), que no está ligada en Lean a `rho`. Es la fórmula clásica, y vale con p(i) variables y r constante porque ρ sólo depende de los cocientes. Está declarado.
- Los `example` de cordura son correctos (w 2 p q 1 1 = p 1, etc.).

## 4. Recíprocas
- **Para las cadenas (l. 60–65): correcta.** Con g = ρ'/ρ, igualar la probabilidad de subir en i da g(i+1)/g(i) = 1/r(i), e igualar la de bajar en i+1 da g(i+1)/g(i) = 1/r(i+1). Hace falta 1 ≤ i < i+1 ≤ N−1, o sea N ≥ 3, como dice el texto. La otra dirección es §3.
- **N = 3 (l. 68), simbólico exacto (Q3).** El numerador de la diferencia de las funciones generadoras condicionadas es:
  - desde i = 1: x²(x−1)(p₁q₂ − p₂q₁)(1 − x(1 − p₁ − q₁ − p₂ − q₂));
  - desde i = 2: x(p₁+q₁)(x−1)(p₁q₂ − p₂q₁)(1 − x(1−p₁−q₁))(1 − x(1 − Σ)).

  Los factores que no son p₁q₂ − p₂q₁ no se anulan en (0, 1). Es correcto.
- **N = 4, i = 1 (l. 69), simbólico exacto (Q4).** El coeficiente de mayor grado es a₁a₂a₃(r₁ − r₃)(r₂ + 1), así que fuerza r₁ = r₃. Con r₃ = r₁, todos los coeficientes son ±a₁a₂²a₃(a₁ − a₃)(r₁ + 1)(r₁ − r₂)(r₁r₂ + 1). La ley es simétrica ⇔ r₁ = r₃ y [r₂ = r₁ o p(1) = p(3)]. Coincide con l. 69.
- **Contraejemplo** p = (1/5, 1/7, 1/5), r = (2, 1/3, 2), q = (2/5, 1/21, 2/5), con p + q ≤ 1 (Q2):
  - Las funciones generadoras condicionadas coinciden **como funciones racionales** desde i = 1 y desde i = 2. Desde i = 1 la función es −15x³/((2x−5)(27x² − 127x + 105)).
  - Desde i = 3 no coinciden: la diferencia es 25x(22x² − 127x + 105)/(22(54x³ − 389x² + 845x − 525)) ≠ 0.

  Esto hace rigurosa la afirmación de l. 70 sin usar el argumento del orden de la recurrencia (que también es válido).
- La conjetura [C] (simetría desde todos los arranques ⇔ r constante) está bien rotulada como abierta.

## 5. Literatura: Beyer–Waterman (1977) y Lengyel (2009)
Los leí. **Esto cambia cómo hay que presentar el resultado.**
- **Beyer–Waterman (1977), p. 43–44.**
  - Trabajan desde el principio con tasas **dependientes de la posición**, λ_z hacia arriba y μ_z = 1 − λ_z hacia abajo, sin lazos.
  - Calculan las probabilidades de transición de la cadena condicionada a absorberse en N, que es la transformada h: P(L | S_z ∩ B_N) = μ_z p_{z−1}/p_z, en sus fórmulas (2) y (3).
  - Al cambiar λ ↔ μ, escriben (p. 44): *"In general, (2) and (3) will not have the same value unless x_j is independent of j. But if the x_j are independent of j, they will agree"*, con x_j = μ_j/λ_j. **Es decir, prueban que, con el cociente constante, las cadenas condicionadas coinciden**, y de ahí concluyen que *cualquier* funcional de la cadena condicionada es simétrico, en particular la ley de la duración.
  - Como en su modelo λ + μ = 1, un cociente constante obliga a tasas constantes. Pero su cálculo sólo usa los x_j y la fórmula de ρ, y vale palabra por palabra con lazos y con p(i), q(i) variables de cociente constante. **TEOREMA §3 (la transformada h) es su argumento**, y la "recíproca para las cadenas" (l. 60) es la frase citada, que ellos afirman sin prueba detallada.
- **Lengyel (2009), Teorema 6.** Prueba la simetría de P(N = n | A) con lazos y p, q **constantes**. La prueba es la identidad U_{s,g}(x,p,q,r)/U_{s,g}(x,q,p,r) = (p/q)^{g−s}·(1 − (q/p)^s)/(1 − (q/p)^g)·…, independiente de x. Es **la forma en funciones generadoras del Teorema 1**: w' = r^{N−i}w. Usa fórmulas cerradas (raíces λ₁, λ₂), no el conteo de trayectorias. El argumento por trayectorias como tal no aparece en ninguno de los dos, aunque es folclore.
- **Consecuencia para l. 75–79 y el README.**
  - La conjetura de Lorek–Markowski 2025 se resuelve aplicando el argumento de Beyer–Waterman 1977 a su marco. Los autores citan ese trabajo, pero sólo para el caso constante.
  - Hay que **decirlo explícitamente** y citar a BW como fuente del método.
  - Lo que se puede reclamar como propio es:
    1. la observación de que el argumento cubre p(i), q(i) variables con lazos, lo que cierra la Conjetura 2.9;
    2. la prueba por trayectorias e inducción, formalizada en Lean;
    3. los resultados nuevos sobre la recíproca de la ley de W (N = 3, y el contraejemplo con N = 4 para un arranque), que no vi en ninguno de los tres trabajos.
  - El formato adecuado es una nota corta o un comentario, como ya sugiere el README (l. 23).

## 6. Pedidos al autor
1. **l. 79 y README:** reemplazar "es probable que usen este mismo conteo" por lo verificado en §5: BW 1977 tiene el argumento de la transformada h con tasas dependientes de la posición, y Lengyel 2009 tiene la identidad en funciones generadoras para p y q constantes.
2. **l. 58–60:** atribuir a BW la idea de §3 y la afirmación de la recíproca para las cadenas.
3. **Lean, opcional:** agregar `0 < rho` y la sumabilidad para cadenas genuinas, o comentarlo junto al enunciado de `ley_condicional_simetrica`.
