# Revisión independiente — proyecto 09 (Niakh, Conjetura 5.3)

**Fecha:** 2026-12-02. **Revisor:** referee adversarial independiente (IA usada como herramienta de revisión, a pedido de Amadeo).
**Objeto:** `TEOREMA.md` (105 líneas; las referencias `l. N` son a ese archivo), `README.md` y `lean/Contraejemplo.lean`.
**Fuente:** bajé la fuente LaTeX de arXiv:2303.05421v2 (09/07/2023) y la leí entera en las partes pertinentes (`main.tex`, §2, §5 y Apéndices A y D). No tuve acceso al texto publicado en EAJ.
**Numérica:** escribí `experimentos/revision.py` sin abrir `exp00`–`exp04`.

## Veredicto por afirmación

| Afirmación | Veredicto |
|---|---|
| Definiciones (AFPO, Borch, h_i) y dirección de la conjetura (l. 7–14) | **Coinciden** con el paper. |
| Teorema 1, el contraejemplo exacto (l. 18–39) | **Correcto.** Lo recalculé desde cero. |
| Lean `AFPO.conjetura_5_3_falsa` | **Compila**: 46 s, sin errores, axiomas `propext`, `Classical.choice`, `Quot.sound`. **Es fiel**, dado Borch y la lectura de E[·] para leyes finitas. |
| §3, versión dentro de los Supuestos 2.1–2.2 | **Correcta.** |
| Teorema 2 (obstrucción por los extremos) | **Correcto.** Faltan dos detalles menores de redacción. |
| Corolario 2' | **Correcto**, pero el texto no dice qué σ se usó en el ejemplo. |
| Teorema 3 (caracterización para n = 2) | **Correcto en su marco** (v en [0, ∞)). Ese marco no es el de los Supuestos 2.1–2.2, y hay que decirlo en el enunciado. |

**Conclusión: la Conjetura 5.3, como está en arXiv v2, es falsa.** El contraejemplo es exacto, cae dentro de la familia de la Prop. 5.4 del paper y tiene una versión que cumple los Supuestos 2.1–2.2 al pie de la letra. Falla para los dos participantes.

## 1. Definiciones y enunciado contra el paper
Las referencias son a `main.tex` de arXiv v2.
- **Supuesto 2.1** (l. 151–160 de `main.tex`): v_i: [0, max X_i) → ℝ es C², creciente y estrictamente convexa, con lím_{s→0} v_i' = 0 y lím_{s→max X_i} v_i' = ∞. **Supuesto 2.2:** Σ max X_i < ∞. Las pérdidas son ≥ 0 y ninguna es constante (l. 135). Coinciden con l. 9.
- **Regla non-olet**, Pareto óptima (Def. 2.2), justa (E h_i(S) = E X_i) y AFPO (l. 181–213). Coinciden con l. 10.
- **Borch** (Teo. 2.3, l. 223–235): Pareto óptima ⇔ existen α_i > 0 y J con α_i v_i'(h_i(s)) = J(s), y h_i = I_i(J/α_i). Coincide con l. 11. El Cor. 2.4 del paper sólo enuncia el "si"; l. 11 dice "la justicia fija α", que es lo que se usa y está bien.
- **Orden convexo** (Def. 5.1, l. 930–939): para toda g convexa en ℝ. Coincide con l. 12.
- **Conjetura 5.3** (l. 957–962): *Si S ⪯_cx S̃ (con E X_i = E X̃_i), entonces h_i(S) ⪯_cx h̃_i(S̃) para todo i.* La dirección y los cuantificadores coinciden con l. 13.
  - El paper no dice explícitamente que los participantes, es decir, las v_i, sean los mismos en los dos pools. En la Prop. 5.4 incluso permite σ̃ ≠ σ.
  - Leerlo con las mismas v_i, como hace TEOREMA, es la lectura más restrictiva. Refutarla con las mismas v_i refuta también la lectura más amplia.
- **Prop. 5.4 y Apéndice A/D** (l. 964–975 y 1250–1260): h₂ = √(aS + (a/2)²) − a/2. Con σ₁ = 1 y σ₂ = 2, Borch da α₁h₁ = α₂h₂², así que a = α₁/α₂ y a·h₁ = h₂². Lo rederivé y coincide con l. 14 y con `h2` en Lean.
- **Observación de l. 16:** es correcto que las potencias y las Gamma no cumplen el Supuesto 2.1, porque v' no explota en un máximo finito.

## 2. Teorema 1, recalculado
Resolví los pesos de Borch desde cero (Borch numérico más justicia por bisección): λ(S) = 1,000000000000 y λ(S̃) = 2,083333333333 = 25/12. Después verifiqué todo en aritmética exacta:
- Las leyes suman 1 y E S = E S̃ = 25/2.
- Los valores de (s, h₂, h₁) son exactamente los de la tabla de l. 28–31, con a·h₁ = h₂² exacto y 0 < h₂ < s. Además E h₂ = 11/4 y E h₁ = 39/4 en los dos pools.
- S ⪯_cx S̃: las primas stop-loss en t = 2, 12, 72 dan 21/2 ≤ 21/2, 3 ≤ 9 y 0 ≤ 0, con medias iguales. Para leyes finitas alcanza con mirar los átomos.
- **Participante 2:** E(5/4 − h₂(S))₊ = 1/16 > 0 = E(5/4 − h̃₂(S̃))₊.
- **Participante 1:** E(h₁(S) − 243/4)₊ = 13/80 > 0 = E(h̃₁(S̃) − 243/4)₊.
- La unicidad del peso sale de que ∂_a h₂ > 0 si s > 0. Lo verifiqué: equivale a s² > 0.

**Detalle a corregir (l. 24).** Con el ejemplo "X₂ = (11/50)S, X₁ = (39/50)S" se tiene max X₁ = 56,16 < h₁(72) = 64. La regla viola entonces el *no-ripoff* h_i ≤ max X_i, que en el paper está garantizado por el Supuesto 2.1 (la imagen de I_i es [0, max X_i)). No invalida nada, porque con potencias se está fuera del Supuesto 2.1 de todos modos y §3 lo arregla. Pero conviene decirlo en l. 24 o cambiar el ejemplo de leyes conjuntas por el de §3.

## 3. Lean (`lean/Contraejemplo.lean`)
- `lake env lean …` compila en 46 s, sin errores ni `sorry`. `#print axioms` de `conjetura_5_3_falsa`, `borch` y `borch_unica` da `[propext, Classical.choice, Quot.sound]`.
- **Fidelidad:**
  - `h2` es la fórmula del paper.
  - `borch` y `borch_unica` prueban que es la única raíz no negativa de u² = a(s − u), es decir, la condición de Borch con v₁' = x y v₂' = x².
  - `ES` y `ESt` son las leyes del Teorema 1.
  - `CxLe` cuantifica sobre **toda** φ convexa en ℝ, igual que la Def. 5.1.
  - La negación de `CxLe` se prueba con testigos convexos explícitos (`convex_pos_part`).
  - La unicidad de los pesos es dentro de la familia de Borch, que es exactamente lo que da el Teo. 2.3.
- **Queda fuera de Lean, y está declarado (l. 41; README l. 35):**
  - el teorema de Borch (Pareto ⇔ condición de Borch);
  - que E[·] de una ley finita es la suma ponderada;
  - las leyes conjuntas de los X_i. Esto es inocuo, porque la regla AFPO sólo depende de la ley de S y de las E X_i.
- No encontré hipótesis vacías ni trucos de definición.

## 4. Teoremas 2 y 3
**Teorema 2 (l. 57–73): correcto.**
- (i) y (ii) son la monotonía estándar de la raíz de λg₁(s − h) = g₂(h). Hay raíz única en (0, s) porque el lado izquierdo menos el derecho pasa de λg₁(s) > 0 a −g₂(s) < 0.
- X ⪯_cx Y implica ess inf Y ≤ ess inf X y ess sup Y ≥ ess sup X, con testigos (c − x)₊ y (x − c)₊.
- Para h continua y no decreciente, ess inf h(S) = h(ess inf S).
- Detalles a corregir:
  - (i) sólo menciona h₂. La prueba usa también que h₁ = s − h₂ es no decreciente en s (vale por simetría del argumento) y estrictamente decreciente en λ.
  - Hay que suponer explícitamente que existen los pesos AFPO de los dos pools.
- "Cuándo λ̃ ≠ λ" (l. 71) es correcto: si k > 1, s(h) es estrictamente convexa y entonces h(s) es estrictamente cóncava, y la desigualdad de Jensen es estricta para el orden convexo con leyes distintas.
- **Numérica (R3):** en 145 pares al azar con potencias σ₁ ≠ σ₂ ∈ {0,5; 1; 2; 3}, el mismo mínimo y el mismo máximo, y S̃ una dispersión de un átomo interior, la conclusión falla para los dos participantes en los 145.

**Corolario 2' (l. 73): correcto.**
- La convolución con X₁ independiente preserva ⪯_cx, y los extremos son la suma de los extremos.
- Reproduje los números de l. 73: min h₂ 1,25119 < 1,25665 y max h₁ 3,35255 > 3,33734, que corresponden a σ = (1, 2). Con σ = (1, 3) también falla.
- **Hay que escribir σ = (1, 2) en l. 73**, porque ahora no figura.

**Teorema 3 (l. 75–93): correcto como está enunciado, con un aviso de marco.**
- (c) ⇒ (b) ⇒ (a): bien.
  - En (b) ⇒ (a) hace falta que k(λ) recorra (0, 1), lo que se prueba en (b) ⇒ (c), para que exista λ(S̃) con k = E X₂/E S.
  - **Numérica (R5):** con el mismo σ hay 0 violaciones en 100 pares al azar × 2 participantes.
- (a) ⇒ (b): bien.
  - "No lineal ⇒ no afín en algún [m, M] ⊂ (0, ∞)" usa h₂(0⁺) = 0, que vale porque 0 < h₂ < s.
  - La construcción de S y S̃ con los mismos extremos está bien, y λ(S̃) existe porque h₂(s; λ) recorre (0, s).
  - **Numérica:** con v₁' = x y v₂' = x + x³ (no potencias), la construcción da λ(S̃) = 1,2539 ≠ 1, min h₂ 0,4534 < 0,5007 y max h₁ 7,2375 > 7,0891. Falla para los dos.
- (b) ⇒ (c): bien. La ecuación g₁(ρx) = Λ(ρ)g₁(x) con ρ recorriendo (0, ∞), Λ continua, multiplicativa y creciente da una potencia.
- **Aviso de marco.** El teorema pide v_i definidas en [0, ∞) con v_i'(∞) = ∞. Eso es incompatible con el Supuesto 2.1, que pide v_i: [0, max X_i) con v_i' → ∞ en max X_i. Allí el dominio de v_i depende del pool, así que "las mismas v para todo par de pools" no tiene sentido literal. TEOREMA lo dice entre paréntesis ("como en los ejemplos del paper"). Pido que conste en el enunciado: es la caracterización en el marco de los ejemplos del paper (potencias, Gamma y Poisson compuesta), no en el de los Supuestos 2.1–2.2. La parte (a) ⇒ (b) sí se traslada al marco del paper con la misma modificación por encima de los átomos que usa §3.

## 5. §3, versión dentro de los Supuestos 2.1–2.2: correcta
Verificado en aritmética exacta:
- **Pool S:** probabilidades que suman 1, E X₁ = 39/4, E X₂ = 11/4, max X₁ = max X₂ = 72, pérdidas ≥ 0, y la ley de X₁ + X₂ es la de S.
- **Pool S̃:** lo mismo.
- **ψ** es C¹ en 65, con derivadas laterales 0 y 0⁺, y explota en 72. Por lo tanto v_i es C², estrictamente convexa (v_i' es estrictamente creciente), con v_i'(0) = 0 e Inada en 72.
- Resolviendo Borch **con la v' modificada**, las reglas en los átomos son las mismas (h₂ = 1, 3, 8 y 5/4, 45/4), y los pesos AFPO también: 1 y 25/12. Esto es así porque todas las asignaciones son ≤ 64 < 65 y la raíz de Borch en cada s es única.
- **Dependencia de los X_i:** las leyes conjuntas de §3 hacen dependientes a X₁ y X₂. El paper lo permite: sólo pide una ley conjunta en un espacio común.

## 6. Pendientes que dejo anotados
1. l. 24: avisar que con X_i proporcionales se viola el no-ripoff (h₁(72) = 64 > max X₁ = 56,16), o usar las leyes de §3.
2. l. 59–69: agregar la monotonía de h₁ y la existencia de los pesos AFPO.
3. l. 73: decir σ = (1, 2).
4. l. 77: aclarar que el marco de v en [0, ∞) no es el del Supuesto 2.1.
5. **Sigue pendiente lo que ya marcan l. 103 y el README:** confirmar en el PDF de EAJ que la conjetura sigue siendo la 5.3 con el mismo enunciado. No pude acceder al PDF.
