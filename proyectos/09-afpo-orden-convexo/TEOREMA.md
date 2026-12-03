# Proyecto 09 — La Conjetura 5.3 de Niakh es falsa (y cuándo vale)

Autor: Amadeo Rodríguez Ribas (FCE-UBA, ORCID 0009-0006-9363-9605). La IA se usó para explorar y probar ideas, buscar literatura y llevar las demostraciones a Lean.

Etiquetas: **[D]** demostrado en papel · **[L]** verificado en Lean · **[N]** numérico · **[C]** conjetura.

## 1. Enunciado exacto (arXiv:2303.05421v2, §2 y §5)

- Pool: pérdidas X_1,…,X_n ≥ 0, ninguna constante, S = ΣX_i. Desutilidades v_i: [0, max X_i) → ℝ, C², crecientes, estrictamente convexas, con v_i'(0) = 0 y v_i'(x) → ∞ cuando x → max X_i (Supuesto 2.1); Σ max X_i < ∞ (Supuesto 2.2). I_i = (v_i')^{-1}.
- Regla "non-olet": h_i(S) con Σ h_i(s) = s. **Pareto óptima** (Def. 2.2): nadie mejora E v_i(h_i(S)) sin que otro empeore. **Actuarialmente justa**: E h_i(S) = E X_i. **AFPO** = las dos cosas.
- Borch (Teo. 2.3): Pareto óptima ⇔ existen α_i > 0 y J con α_i v_i'(h_i(s)) = J(s). Entonces h_i(s) = I_i(J(s)/α_i) y la justicia fija α (Cor. 2.4).
- Orden convexo (Def. 5.1): X ≤_cx Y si E g(X) ≤ E g(Y) para toda g convexa.
- **Conjetura 5.3.** Si S = ΣX_i, S̃ = ΣX̃_i, E X_i = E X̃_i para todo i y S ≤_cx S̃, entonces h_i(S) ≤_cx h̃_i(S̃) para todo i (h y h̃ son las reglas AFPO de cada pool).
- **Proposición 5.4.** Caso n = 2, v_i(s) = s^{1+σ_i}/(1+σ_i) con σ_2 = 2σ_1, X_i Gamma independientes con la misma escala: vale la conclusión. Con a = (α_1/α_2)^{1/σ_1}, la regla es h_2(s) = √(as + (a/2)²) − a/2, h_1 = s − h_2 (Apéndice A).

Observación: los ejemplos del paper (potencias, Gamma, Poisson compuesta) no cumplen los Supuestos 2.1–2.2 (la potencia no explota en un máximo finito y la Gamma no es acotada). Por eso damos el contraejemplo en la familia de la Prop. 5.4 y, aparte, una versión que cumple los supuestos al pie de la letra (§3).

## 2. Teorema 1 (contraejemplo exacto) [D] [L]

Sea n = 2, v_1(x) = x²/2, v_2(x) = x³/3 (σ_1 = 1, σ_2 = 2 = 2σ_1, la familia de la Prop. 5.4). Sean

- S ∈ {2, 12, 72} con probabilidades (1/4, 7/10, 1/20);
- S̃ ∈ {2, 72} con probabilidades (17/20, 3/20);
- E X_1 = E X̃_1 = 39/4, E X_2 = E X̃_2 = 11/4 (por ejemplo X_2 = (11/50)S, X_1 = (39/50)S, y lo mismo con S̃).

  *Aviso (revisión 02/12/2026).* Con X_i proporcionales a S, max X_1 = 56,16 < h_1(72) = 64, lo que viola el no-ripoff h_i ≤ max X_i. El no-ripoff está garantizado por el Supuesto 2.1, que las potencias no cumplen. Las leyes conjuntas de §3 lo arreglan (max X_i = 72), y con ellas el contraejemplo cumple los supuestos del paper al pie de la letra.

Entonces E S = E S̃ = 25/2, S ≤_cx S̃, y:

| | s | h_2 | h_1 |
|---|---|---|---|
| pool S (a = 1) | 2, 12, 72 | 1, 3, 8 | 1, 9, 64 |
| pool S̃ (ã = 25/12) | 2, 72 | 5/4, 45/4 | 3/4, 243/4 |

1. Las dos reglas son las AFPO: cumplen Borch (a·h_1 = h_2²), reparten todo y son justas (E h_2 = 11/4, E h_1 = 39/4); a = 1 y ã = 25/12 son los únicos pesos que las hacen justas.
2. **Participante 2:** con g(x) = (5/4 − x)₊, convexa, E g(h_2(S)) = 1/16 > 0 = E g(h̃_2(S̃)). Así que h_2(S) ≤_cx h̃_2(S̃) es falso.
3. **Participante 1:** con g(x) = (x − 243/4)₊, E g(h_1(S)) = 13/80 > 0 = E g(h̃_1(S̃)). Así que h_1(S) ≤_cx h̃_1(S̃) es falso.

La conjetura falla para **los dos** participantes.

*Prueba.* S ≤_cx S̃: 12 = (6/7)·2 + (1/7)·72, así que φ(12) ≤ (6/7)φ(2) + (1/7)φ(72) para φ convexa, y sumando con los pesos 1/4, 7/10, 1/20 sale E φ(S) ≤ E φ(S̃). Lo demás es aritmética de racionales; la unicidad del peso sale de que h_2(s; a) es estrictamente creciente en a para s > 0. ∎

Lean: `lean/Contraejemplo.lean`, teorema `AFPO.conjetura_5_3_falsa`, sin `sorry`, axiomas estándar (`propext`, `Classical.choice`, `Quot.sound`). Usa la fórmula cerrada h_2 = √(as + (a/2)²) − a/2 del paper y prueba que es la raíz de Borch (`borch`, `borch_unica`). Queda fuera de Lean el teorema de Borch (Pareto ⇔ condición de Borch), que es el Teo. 2.3 del paper. Control exacto también en `experimentos/exp02_contraejemplo_exacto.py`.

## 3. Versión dentro de los Supuestos 2.1–2.2 [D]

Tomamos max X_i = max X̃_i = 72 para i = 1, 2 y

  v_i'(x) = x^{σ_i} + ψ(x),  ψ(x) = (x − 65)₊² / (72 − x),  x ∈ [0, 72).

ψ es C¹, creciente, nula en [0, 65] y explota en 72. Entonces v_i es C², creciente, estrictamente convexa, con v_i'(0) = 0 y v_i' → ∞ en 72.

Leyes conjuntas con esos máximos:
- Pool S: en {S = 72}, (X_1, X_2) = (72, 0) y (0, 72) con probabilidad 1/40 cada uno; en {S = 2} y {S = 12}, X_2 = (19/178)S.
- Pool S̃: en {S̃ = 72}, (72, 0) con probabilidad 1/8 y (0, 72) con 1/40; en {S̃ = 2}, X̃_2 = (19/34)·2.

Las medias son E X_2 = E X̃_2 = 11/4. Todas las asignaciones del Teorema 1 son ≤ 64 < 65, donde v_i' no cambió. Como la solución de Borch en cada s es única, las reglas en los átomos y los pesos son los mismos, y el contraejemplo vale tal cual.

## 4. Teorema 2 (obstrucción por los extremos del soporte) [D]

n = 2, desutilidades generales (v_i' continua, estrictamente creciente, v_i'(0) = 0). Para λ = α_1/α_2 sea h_2(s; λ) la solución de λ v_1'(s − h) = v_2'(h). Entonces:
- (i) h_2(s; λ) y h_1(s; λ) = s − h_2(s; λ) son continuas y no decrecientes en s (por el mismo argumento, intercambiando los papeles de 1 y 2);
- (ii) si s > 0, h_2(s; λ) es estrictamente creciente en λ y h_1(s; λ) es estrictamente decreciente en λ;
- (iii) el peso AFPO λ(S) es el único que da E h_2(S; λ) = E X_2.

**Teorema 2.** Sean dos pools con E X_i = E X̃_i y S ≤_cx S̃, y supongamos que **existen** los pesos AFPO de los dos pools, λ = λ(S) y λ̃ = λ(S̃), con λ̃ ≠ λ. Con v_i' → ∞ la existencia está garantizada, porque E h_2(S; λ) recorre (0, E S).
- (a) Si ess inf S = ess inf S̃ = m > 0, la conjetura falla para el participante 2 cuando λ̃ > λ, y para el 1 cuando λ̃ < λ.
- (b) Si ess sup S = ess sup S̃ = M < ∞, falla para el participante 1 cuando λ̃ > λ, y para el 2 cuando λ̃ < λ.
- En particular, si S y S̃ tienen el mismo mínimo m > 0 y el mismo máximo M < ∞, **falla para los dos**.

*Prueba.* Si X ≤_cx Y, entonces ess inf Y ≤ ess inf X: con c = ess inf Y y g(x) = (c − x)₊ convexa, E g(Y) = 0, y E g(X) > 0 si ess inf X < c. Lo mismo vale arriba con (x − c)₊. Por (i), ess inf h_2(S; λ) = h_2(m; λ) y ess sup h_1(S; λ) = h_1(M; λ) = M − h_2(M; λ). Si λ̃ > λ, por (ii) h_2(m; λ̃) > h_2(m; λ), así que ess inf h̃_2(S̃) > ess inf h_2(S), y h_1(M; λ̃) < h_1(M; λ). El caso λ̃ < λ es simétrico. ∎

**Cuándo λ̃ ≠ λ.** Como E h_2(S̃; ·) es estrictamente creciente, λ̃ = λ ⇔ E h_2(S̃; λ) = E h_2(S; λ). Si h_2(·; λ) es estrictamente cóncava o convexa y S ≠ S̃ en ley, la desigualdad de Jensen estricta para el orden convexo da λ̃ ≠ λ. Con potencias σ_1 ≠ σ_2: h_1 = c·h_2^{σ_2/σ_1}, así que s(h_2) = h_2 + c·h_2^{k} con k ≠ 1, y h_2 es estrictamente cóncava (k > 1) o convexa (k < 1).

**Corolario 2' (el esquema del propio paper) [D].** Con potencias σ_1 ≠ σ_2 (los números de abajo usan σ = (1, 2); con σ = (1, 3) también falla): si X_1 es independiente de X_2 y de X̃_2, X_1 no cambia y X̃_2 es una dispersión de X_2 que preserva la media y conserva el mínimo y el máximo, con min X_1 + min X_2 > 0, entonces S ≤_cx S̃, y S y S̃ tienen los mismos extremos. La conjetura falla para los dos participantes. Ejemplo numérico: X_1 ∈ {1, 3}, X_2 ∈ {1, 2, 3} con (1/4, 1/2, 1/4), X̃_2 ∈ {1, 3}: min h_2 1,25119 < 1,25665 y max h_1 3,35255 > 3,33734 [N] (`exp04`).

## 5. Teorema 3 (caracterización, n = 2) [D]

**Marco.** Este teorema vale en el marco de los ejemplos del paper (potencias, Gamma, Poisson compuesta): v_i definidas en [0, ∞), las mismas para todos los pools. **No** es el marco del Supuesto 2.1, donde v_i vive en [0, max X_i) y su dominio depende del pool, así que "las mismas v para todo par de pools" no tiene sentido literal. La parte (a) ⇒ (b), que es la que construye contraejemplos, sí se traslada al marco del paper con la misma modificación por encima de los átomos que en §3.

Sean v_1, v_2 definidas en [0, ∞), con v_i' continua, estrictamente creciente, v_i'(0) = 0 y v_i'(∞) = ∞. Son equivalentes:
- (a) la conclusión de la Conjetura 5.3 vale para todo par de pools (pérdidas acotadas, no negativas, no constantes);
- (b) todas las reglas de Borch son proporcionales: h_i(s; λ) = k_i(λ)·s;
- (c) v_i'(x) = c_i x^σ con el **mismo** σ > 0 (CRRA "equicautious").

*Prueba.*
- (c) ⇒ (b): con el mismo σ, Borch da h_2/h_1 constante.
- (b) ⇒ (a): la justicia da k_i = E X_i / E S, que es igual en los dos pools; entonces h_i(S) = k_i S ≤_cx k_i S̃.
- (a) ⇒ (b): supongamos que h_2(·; λ_0) no es lineal. Como h_2(s) ∈ (0, s), tiende a 0 en 0, así que no es afín en algún [m, M] ⊂ (0, ∞). Entonces hay x < y < z en [m, M] con h_2(y) ≠ θh_2(x) + (1−θ)h_2(z), donde y = θx + (1−θ)z.
  - Construcción: S en {x, y, z} y S̃ en {x, z}, que se obtiene mandando la masa de y a x y z sin mover la media. Así S ≤_cx S̃, con los mismos extremos x > 0 y z.
  - E X_2 := E h_2(S; λ_0), con X_2 = (E X_2 / E S)·S. Entonces λ(S) = λ_0 y E h_2(S̃; λ_0) − E h_2(S; λ_0) = P(S = y)·[θh_2(x) + (1−θ)h_2(z) − h_2(y)] ≠ 0, así que λ(S̃) ≠ λ_0.
  - Por el Teorema 2 la conclusión falla, lo que contradice (a).
- (b) ⇒ (c): con g_i = v_i' y λ = 1, g_2(y) = g_1(c y) con c = (1 − k(1))/k(1). Para λ general, λ g_1((1−k)s) = g_1(c k s), o sea g_1(ρx) = λ g_1(x) con ρ = ck/(1−k).
  - k(λ) = h_2(1; λ) es continua y recorre (0, 1): cuando λ → 0, g_2(k) ≤ λ g_1(1) → 0, y cuando λ → ∞, g_1(1−k) ≤ g_2(1)/λ → 0. Por lo tanto ρ recorre (0, ∞).
  - Así Λ(ρ) = g_1(ρ)/g_1(1) es multiplicativa, continua y creciente, de modo que Λ(ρ) = ρ^σ con σ > 0. Queda g_1(x) = g_1(1)x^σ y g_2(y) = g_1(cy) ∝ y^σ. ∎

Para n ≥ 3 vale (c) ⇒ (a) igual (la regla es la media-proporcional, Ej. 2.7 del paper). La recíproca para n ≥ 3 no está probada [C], aunque cualquier par con σ_i ≠ σ_j y los demás participantes "chicos" sugiere que también falla.

## 6. Lo que queda del lado positivo

- Prop. 5.4 (Gamma, soportes [0, ∞)): el Teorema 2 no se aplica, porque ess inf = 0 y ess sup = ∞. Control numérico de las primas stop-loss para los dos participantes en 5 juegos de parámetros: la diferencia π̃ − π es ≥ 0 hasta el error de cuadratura (≥ −7·10⁻¹⁷) [N] (`exp03`). El paper sólo prueba el participante 2; para el participante 1 queda [C] respaldado por números.
- Ejemplo del radar (σ = (1, 3), S ∈ {3, 19}, S̃ ∈ {3, 10, 28}): reconstruido con 50 dígitos, min h_2(S) = 2,94844 < min h̃_2(S̃) = 2,96166 [N] (`exp01`). Es un caso del Teorema 2(a), con el mismo mínimo 3 y λ̃ > λ.
- Pregunta abierta [C]: para pools con ess inf S = ess inf S̃ = 0 y ess sup = ∞ (Gamma, Poisson compuesta), ¿vale la conjetura con potencias cualesquiera? El obstáculo del Teorema 2 desaparece.

## 7. Estado de la literatura (02/12/2026)

- Versión publicada: Eur. Actuar. J. 15(1):297–334 (online 11/11/2024), doi:10.1007/s13385-024-00405-4. No pude leer el texto publicado (Springer pide login). El texto de arXiv v2 (09/07/2023) es el que se usa acá. **Pendiente: confirmar en el PDF de EAJ que la conjetura sigue siendo la 5.3 y con el mismo enunciado.**
- Trabajos que citan el paper (OpenAlex, 02/12/2026): Fogarty–Loke–Marshall–Thomann (EAJ 2026, arXiv:2602.05155), que sólo cita la correspondencia con puntos fijos; un paper de Mathematics (2025) sobre medidas de riesgo; y la presentación del número de EAJ. Ninguno trata la Conjetura 5.3. Tampoco aparece en arXiv:2606.00972 ni en arXiv:2606.22956.
- Conclusión: hasta donde pudimos ver, la conjetura figura como abierta y la refutación es nueva.
