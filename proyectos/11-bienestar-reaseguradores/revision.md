# Revisión independiente — proyecto 11 (Liang–Xia–Zou, bienestar de los reaseguradores)

**Fecha:** 2026-12-02. **Revisor:** referee adversarial independiente (IA usada como herramienta de revisión, a pedido de Amadeo).
**Objeto:** `TEOREMA.md` (74 líneas; las referencias `l. N` son a ese archivo), `README.md` y `lean/Bienestar.lean`.
**Fuente:** bajé la fuente de arXiv:2405.06235 (`LXZ_accepted.tex`, con las figuras vectoriales `Fig/f_lambda_1.pdf` y `Fig/f_lambda_2.pdf`). Leí §2 (modelo), §3 (Teos. 3.1–3.3, Cors. 3.4–3.6) y §4.3 (ec. (4.1)–(4.2) y Figs. 12–13).
**Numérica:** escribí `experimentos/revision.py` sin abrir `exp01`–`exp05` ni `gen_polinomios.py`. Se corre con `python revision.py <carpeta de la fuente de arXiv>`; sin argumento, se omite la comparación con las figuras.

## Veredicto por afirmación

| Afirmación | Veredicto |
|---|---|
| Marco y afirmación del paper (l. 7–16) | **Coinciden** con el paper. |
| Error en (4.1): falta un factor δ₀ (l. 18–26) | **Correcto.** Lo rederivé de (3.2)–(3.3) y (3.7). |
| "Con la (4.1) impresa la monotonía falla en ≈ 30 % de los casos" (l. 26) | **Correcto sólo para la distribución de muestreo del autor** (δ log-uniformes en [0,05; 50]). Con mi muestreo, δ uniformes en (0,05; 20), sale ≈ 2 %. Hay que decir la distribución. |
| Las figuras del paper (δ₀ = 5) son consistentes con la fórmula corregida | **No numéricamente: las Figs. 12–13 se calcularon con la (4.1) impresa.** Cualitativamente sí lo son, porque con la fórmula corregida las curvas también crecen. Ver §2. |
| Forma cerrada de f_i* y de m (l. 28–42) | **Correcta** (sympy, exacta). |
| φ es el único minimizador global: argumento del cuadrado perfecto | **Correcto.** |
| Teorema de monotonía, prueba sin derivadas (l. 44–65) | **Correcto.** |
| Lean `Bienestar.lean` | **Compila**, con axiomas `propext`, `Classical.choice`, `Quot.sound`. **Es fiel** al modelo. Ver §4. |
| Existencia y unicidad re-demostradas vía ψ(t)/t (l. 67) | **Correcto** (en papel; no está en Lean). |

**Conclusión.** La conjetura de la Sec. 3 del paper ("the reinsurers' welfare decreases when competition intensifies") es **verdadera, y la prueba es correcta**. La (4.1) del paper tiene el error que se dice. Además, **las figuras que el paper ofrece como confirmación numérica se calcularon con la fórmula errónea**, aunque por suerte muestran la misma monotonía.

## 1. El error en (4.1)
- **Asegurador.** Rederivé (3.2)–(3.3) desde la condición de primer orden del problema min θ₁p₁² + θ₂p₂² + (δ₀/2)(1 − p₁ − p₂)². Da p_i = δ₀θ_j/D, con D = δ₀θ₁ + δ₀θ₂ + 2θ₁θ₂.
- **Reasegurador.** Metiendo esas p en el integrando de (3.7) (sin σ²), con t = θ_i, x = θ_j y k = λ_j:
  - tasa − δ_iδ₀²(x − kt)/D²·[−tx + ½δ_i(x − kt)] ≡ 0;
  - tasa − (4.1) impresa = δ₀δ_i²(δ₀ − 1)(x − kt)²/(2D²).
- Coincide **exactamente** con l. 24. Las dos fórmulas sólo coinciden si δ₀ = 1; lo verifiqué también numéricamente, y con δ₀ = 1 la diferencia es 0.
- **Dónde se rompe (4.1):** en el segundo término del corchete, donde falta δ₀. Equivale a cambiar el prefactor δ₀ por δ₀² y sacar el δ₀ de −δ₀tx.
- Otras erratas del paper que no afectan nada, y que conviene mencionar si se escribe a los autores:
  - en la dinámica del excedente X₀ del asegurador, el término dW no lleva σ;
  - en la fórmula de V₀* (corolario sobre el bienestar del asegurador), el exponente dice δ_i en lugar de δ₀;
  - Y_i se define con λ_i, pero la dinámica dY_i y (3.7) usan λ_j. Ya lo nota l. 12. La afirmación es simétrica, así que da igual.

## 2. Las figuras 12–13 contra las dos fórmulas
Extraje del PDF vectorial las curvas graficadas: 100 puntos por curva, con λ ∈ [0,01; 1], calibradas con las marcas de los ejes. Las comparé con los equilibrios con δ = (5, 4, 6) y λ = (0,3; 0,7).
- **Lo que se grafica es (4.1)/(σ²δ₀(T − t)), no (4.2).** (4.2) además divide por δ_i. Con esa normalización:
  - f₁* y f₂* de la Fig. 12 y f₁* de la Fig. 13 coinciden con la **(4.1) impresa** con error máximo ≈ 3·10⁻⁹, es decir, al redondeo del PDF;
  - contra la fórmula corregida, el error es de 0,06 a 0,1, sobre valores de entre −0,26 y −0,02.
- **f₂* en la Fig. 13** se aparta de la (4.1) impresa en 0,0107–0,0122, de forma casi constante a lo largo de la curva. Probé otras convenciones (λ_i en lugar de λ_j, mezclas en prefactor o corchete, intercambio de θ y una grilla en δ, λ₁) y ninguna la reproduce. No sé qué se graficó; es un detalle del paper, no del proyecto.
- **Consistencia cualitativa.** Con la fórmula corregida, las cuatro curvas también son crecientes en λ (por ejemplo, f₁* de −0,140 a −0,013 en la Fig. 12). Así que la conclusión de las figuras se mantiene, pero los números graficados son los de la fórmula errónea.
- **Pedido.** Que TEOREMA §2 diga esto explícitamente. Hoy l. 24 sólo dice que "los valores por defecto usan δ₀ = 5". Lo verificado es más fuerte: las Figs. 12–13 se calcularon con la (4.1) impresa.

## 3. Forma cerrada, cuadrado perfecto y monotonía
- **Forma cerrada (exacta, sympy).**
  - El numerador de ∂tasa/∂t es δ₀²δ_i·x·(t·De − Nu), y (t·De − Nu) lo divide.
  - tasa − m − δ₀²δ_i(t·De − Nu)²/(2BD²C) ≡ 0, y tasa(φ) = m.
  - Los bordes también están bien: tasa(0⁺) = δ_i²/2 > 0 > m y tasa(∞) es finita y > m.
  - φ coincide con (3.5) del paper.
- **Unicidad.** B, C, D > 0 y δ₀²δ_i > 0, así que tasa = m ⇔ t·De = Nu ⇔ t = φ(x). Es el único minimizador global en t > 0, y confirma que el "lengthy calculus" del paper (Teo. 3.2) está bien.
- **Coincidencia numérica.** En 300 equilibrios al azar, (3.7) evaluada en el equilibrio, el mínimo numérico directo de la tasa (sin usar φ) y la m cerrada coinciden con error relativo de 5·10⁻¹¹.
- **Monotonías (R3).** φ(x+h) − φ(x), φ(k) − φ(k+h), φ(x)/x − φ(x+h)/(x+h), m(k+h) − m(k) y m(x) − m(x+h) tienen, con h > 0, numerador y denominador con **todos los coeficientes positivos** como polinomios en (δ₀, δ_i, k, x, h). Lo recalculé yo, sin `gen_polinomios.py`.
- **Prueba sin derivadas (l. 52–63): correcta.**
  - ψ(t) = φ₁(φ₂(t; λ₁); λ₂), y ψ(t)/t = [φ₁(u)/u]·[φ₂(t)/t] es el producto de dos funciones positivas decrecientes en t, porque u = φ₂(t) es creciente.
  - La cadena 1 = ψ'(θ')/θ' < ψ(θ')/θ' ≤ ψ(θ)/θ = 1 es correcta si se supone θ' ≥ θ.
  - El paso a θ₂ y a f₁*, f₂* también es correcto. f₂* usa m(θ₁*; λ₁) con los dos argumentos moviéndose a favor.
  - La asignación de λ es la del paper: el reasegurador i usa λ_j.
- **Numérica (R4).**
  - En 4000 perturbaciones al azar de λ₁ o λ₂, con δ ∈ (0,05; 20) y λ₁λ₂ < 1, hay **0 fallas** con la fórmula corregida y 84 con la impresa.
  - Cerca del borde λ₁λ₂ → 1 hay 0 fallas en 120 casos.
  - El autor dice ≈ 30 % de fallas con la impresa, para δ log-uniformes en [0,05; 50] según `exp02_salida.txt`, que leí después de mi corrida. La cifra depende del muestreo: hay que decir cuál se usó.
- **Re-prueba de existencia y unicidad (l. 67): correcta.** ψ(t)/t es estrictamente decreciente, ψ(t)/t → 1/(λ₁λ₂) cuando t → 0 (porque φ'_i(0) = 1/λ_j) y ψ es acotada. Entonces hay un único punto fijo ⇔ λ₁λ₂ < 1. Coincide con el Teo. 3.3.

## 4. Lean (`lean/Bienestar.lean`)
- `lake env lean …` compila sin errores ni `sorry`. `#print axioms` de `bienestar_decrece`, `tasa_phi` y `minimizador_unico` da `[propext, Classical.choice, Quot.sound]`.
- **Fidelidad:**
  - `tasa a d k t x` es exactamente el integrando de (3.7)/σ², con p_i = a·x/D y p_j = a·t/D.
  - `phi` es (3.5).
  - `EsEq` pide θ_A = φ(θ_B; k_A) y θ_B = φ(θ_A; k_B), es decir, puntos fijos de las mejores respuestas con la convención del paper.
  - `bienestar_decrece` concluye m_A(θ_B; k_A) < m_A(θ_B'; k_A) y m_B(θ_A; k_B) < m_B(θ_A'; k_B'). Como f_i* = σ²(T − t)·m, esto es "f_i* crece estrictamente" para los dos reaseguradores.
  - Renombrando A ↔ B se cubren λ₁ y λ₂.
  - No pide λ₁λ₂ < 1 porque compara equilibrios dados: es más general, no menos.
- **Queda fuera de Lean (declarado):** el modelo estocástico, las HJB y la verificación, que dan f_i = σ²∫(tasa) con θ_i óptimo puntual. También que el supremo de la HJB sobre θ_i ∈ 𝒰_i sea el mínimo puntual de la tasa; con `tasa_ge_m` eso es inmediato.
- **Observación conceptual, no es un error.** "Bienestar" se mide con V_i*(t, y) para la misma y. Pero y = X_i − λ_i X_j cambia de significado al cambiar λ, así que comparar V_i* entre valores distintos de λ compara objetivos distintos. Es la convención del paper, y la afirmación se prueba tal como el paper la formula. Si se escribe una nota, conviene decirlo en una línea.

## 5. Pedidos al autor
1. l. 24–26: decir que las Figs. 12–13 se calcularon con la (4.1) impresa (lo muestra mi extracción de las curvas), y dar la distribución de muestreo junto con el "≈ 30 %".
2. Mencionar la anomalía de f₂* en la Fig. 13 si se escribe a los autores.
3. Agregar la observación sobre el significado de "bienestar" al variar λ.
