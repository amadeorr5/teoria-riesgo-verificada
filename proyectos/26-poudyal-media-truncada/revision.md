# Revisión independiente — Proyecto 26 (Conjetura 1 de Poudyal)

Fecha: 2026-12-03. Revisión adversarial de `PRUEBA.md` (commit b7bc64e), `lean/ConjeturaPoudyal.lean` y `README.md`.
Script: `experimentos/revision.py` (un solo proceso, sympy + mpmath; salida en `experimentos/revision_salida.txt`).
No se editó ningún archivo existente.

## Veredicto general

La prueba es **correcta**. La Conjetura 1 vale para la exponencial (y para toda familia MLR) siempre que la ventana corte al menos dos grupos **en longitud positiva**.

Hay una salvedad que PRUEBA.md no dice con claridad. Con los índices que el propio paper admite (t = c_l y r = l), la ventana [c_l, T] ⊂ [c_l, c_{l+1}] cae, salvo un punto, en un solo grupo. Ahí g_{tT} ≡ (c_l + T)/2 es **constante**. Por lo tanto la conjetura, **tal como está enunciada, es falsa en ese caso borde**. Ese caso no es el que excluye el autor: él excluye "t y T en el mismo intervalo", que con sus índices es r = l − 1.

El Teorema 1 de PRUEBA tiene la hipótesis correcta ("corta al menos dos grupos en longitud positiva"). El Corolario 2 y el README, en cambio, usan una paráfrasis que no la equivale (ver §4).

| # | Afirmación | Veredicto |
|---|---|---|
| 1 | Enunciado, θ, grupos, rol en el Teorema 1 del paper (PRUEBA l. 5–18) | Correcto, con dos omisiones menores (§1) |
| 2 | Lema 1, mezcla de uniformes (l. 36–51) | Correcto. Verificado simbólicamente en todos los casos de borde (§2) |
| 3a | Lema 2, TP2 bajo MLR (l. 61–71) | Correcto (§3) |
| 3b | Lema 3, media ponderada TP2, versión estricta (l. 73–82) | Correcto. La identidad se verificó simbólicamente y está en Lean (§3) |
| 4 | Teorema 1 y Corolario 2: condiciones de estrictez (l. 84–93) | Teorema correcto. El Cor. 2 y el README necesitan precisión; caso borde t = c_l, r = l (§4) |
| 5 | Lean | Compila; axiomas estándar; fiel al núcleo. El Lema 1 no está en Lean, como se declara (§5) |
| 6a | L_∞ = (t+T)/2 (l. 103) | Correcto (simbólico) |
| 6b | Errata en t = c_l (l. 105) | Correcta, y además más fuerte de lo dicho (§6) |
| 6c | Contraejemplo lognormal (l. 112–118) | La tabla se reproduce. El conteo 3673/20000 no se re-corrió (§6) |
| 7 | Numérica independiente y novedad | Sin violaciones; novedad confirmada al 03/12/2026 (§7) |

## 1. Fuente

Bajé el e-print de arXiv:2401.14593 (gzip del 22/02/2024, que contiene `gMTuM_ArXiv.tex`; la página abs lista v1–v4).

- **Modelo.** "X ∼ Exp(θ = 1/α) … F_X(x) = 1 − e^{−x/θ}" y "we investigate θ, rather than α". θ es la **media**, no la tasa. Coincide con PRUEBA l. 9.
- **Grupos.** El paper fija c₀ := 0 y c_{m+1} := ∞. La ogiva poblacional F_G (ec. pop_ogive) es lineal en (c_{j−1}, c_j] para j ≤ m, y vale **F(x|θ) para x > c_m**.
- **Ventana.** El supuesto completo del paper es c₀ ≤ c_{l−1} < t ≤ c_l ≤ c_r < T ≤ c_{r+1} ≤ c_m, con 0 ≤ t y T ≤ c_m.
  - PRUEBA l. 10 omite "c_{r+1} ≤ c_m". Es justo lo que excluye el último grupo abierto, así que conviene agregarlo.
  - Detalle menor: con c₀ = 0 la condición c_{l−1} < t obliga a t > 0, aunque el paper dice "0 ≤ t". El caso t = 0 no tiene índices en la fórmula. Con la mezcla se cubre sin problema: el trozo [0, c₁] es el grupo 1 entero.
- **Fórmula (gTt1).** Es como la transcribe PRUEBA l. 13–15.
- **Conjetura.** La cita literal de PRUEBA l. 16 es correcta: "The function g_{tT}(θ) is strictly increasing."
- **Rol en el paper.** El Teorema sin numerar que sigue a la Prop. 1 arranca con "assuming the Conjecture 1 is true then with Proposition 1, we have". Da existencia y unicidad de θ̂_MTuM cuando u_l/A₁ < μ̂ < L_∞. El delta method posterior para θ̂ usa g_θ = g_{tT}^{−1} y su derivada.
- **Caso excluido.** El paper dice, literalmente, que si ambos puntos de truncamiento caen en el mismo intervalo, el parámetro desaparece y no lo considera. Coincide con PRUEBA l. 18.

## 2. Lema 1 (no está en Lean; revisado a fondo)

**Simbólico** (`revision.py`, parte A). Usé una grilla genérica c_j = c₀ + d₁ + … + d_j con d > 0 simbólicos y m = 6, y tomé los p_j como **variables libres**. Ambos lados son lineales en p, así que esto prueba la identidad para cualquier F, no solo para la exponencial.

Comparé numerador y denominador del paper contra la mezcla Σ α_k P_{i_k} m_k / Σ α_k P_{i_k}. Recorrí todos los 1 ≤ l ≤ r ≤ 5, en cuatro posiciones:

- t y T interiores;
- t = c_l;
- T = c_{r+1};
- t = c_l y T = c_{r+1}.

Resultado: **60 casos, 0 diferencias** en numerador y denominador por separado.

**Exacto con Fraction.** Probé 3000 ventanas al azar sobre grillas racionales, con t = c_l o T = c_{r+1} con probabilidad 1/4 cada uno. La mezcla se arma por intersección genérica de [t,T] con cada (c_{j−1}, c_j]. Todas dan igualdad exacta.

**Ventanas que cortan bordes.** Están cubiertas: los trozos interiores tienen α = 1 y el primero y el último tienen α₀ = A₁ y α_K = B₂, como dice l. 45.

**t o T en un borde.**

- **T = c_{r+1}:** B₂ = 1 y el trozo es el grupo entero. Correcto.
- **t = c_l:** u_l = A₁ = 0 y el trozo I₀ desaparece. Correcto, y el lema vale.
- **t = c_l y r = l:** la mezcla tiene **un solo trozo**. Sympy da g = (c_l + T)/2, independiente de p y por lo tanto de θ. Ver §4.

**Último grupo abierto.** El paper lo excluye (T ≤ c_{r+1} ≤ c_m), y ahí la reescritura **no** vale tal cual. Si T > c_m, en (c_m, ∞) la ogiva es la F verdadera, no lineal, y ese trozo aporta E[X; c_m < X ≤ T], que depende de θ.

La conclusión de monotonía igual se extiende:

- La densidad de la ogiva restringida a [t, T] vale α_k P_k(θ)/|I_k| en los trozos uniformes y f(x|θ) en (c_m, T].
- Su cociente de verosimilitud θ′/θ es no decreciente en x. Entre trozos uniformes lo da el Lema 2. Al pasar a x > c_m, P_m(θ′)/P_m(θ) ≤ sup_{y ≤ c_m} f(y|θ′)/f(y|θ) ≤ f(x|θ′)/f(x|θ).
- MLR implica orden estocástico, así que la media crece.

Numéricamente (parte G) no hubo violaciones en 60 ventanas × 17 valores de θ. Es una observación fuera del alcance del paper. Si se menciona, que sea como tal.

**Caso excluido r = l − 1.** La fórmula del paper con esos índices da un valor distinto de (t+T)/2: sympy da 3c₀ + 3d₁ + 3d₂ + 3d₃/2 contra c₀ + d₁ + d₂ + d₃/2. Es decir, la fórmula no aplica ahí, como dice l. 51.

## 3. Lemas 2 y 3

**Lema 2.** La prueba (l. 69–71) es correcta: el doble integral sobre [a,b] × [c,d] tiene x ≤ y, y x = y solo en un punto cuando b = c. El caso estricto pide f > 0 y desigualdad estricta en el rectángulo, que es lo que da la hipótesis.

Numérica (parte C): 1500 cuádruplas al azar por familia, 30 % con b = c, mpmath a 30 dígitos.

| Familia | Violaciones |
|---|---|
| Exp | 0 |
| Normal de posición | 0 |
| Gamma(3) en escala | 0 |
| Weibull(2) en escala | 0 |
| Pareto I en θ = 1/α (escala Y) | 0 |
| Lognormal en σ | **128 / 1500** |

La lognormal no es MLR en σ, y era de esperar que fallara.

**Lema 3.** La identidad Σ_{i,j}(w′_i w_j − w′_j w_i)(m_i − m_j) = 2[(Σw′m)(Σw) − (Σwm)(Σw′)] se verificó en sympy para n = 4 y está probada en Lean para n general (`media_estricta`).

- El signo es correcto: para i ≤ j los dos factores son ≤ 0.
- La versión estricta usa un solo par estricto y todos los demás términos ≥ 0. Es correcta.
- 20 000 casos racionales exactos al azar: 0 violaciones.

## 4. Estrictez y el caso borde

**Teorema 1 (l. 84–89).** Es correcto tal como está escrito.

- La hipótesis "corta al menos dos grupos en longitud positiva" garantiza K ≥ 1 y m₀ < m_K.
- El par (0, K) es estricto en el Lema 2 porque G₀ y G_K están dentro de [c_{l−1}, c_{r+1}].
- Es correcta la observación de l. 89: hace falta estrictez en los grupos enteros, no solo en [t, T].
- Para la exponencial f > 0 en (0, ∞) y el cociente es estrictamente creciente, así que no hay problema ni siquiera con c₀ = 0.

**Corolario 2 (l. 91), README (l. 9) y PRUEBA l. 51 y 110: precisión necesaria.**

- El Cor. 2 pide que la ventana "no esté contenida en un único grupo". Con grupos semiabiertos (c_{j−1}, c_j], la ventana [c_l, T] con T ≤ c_{l+1} **no** está contenida en un único grupo, porque c_l pertenece al grupo l. Sin embargo corta un solo grupo en longitud positiva, y g es constante.
- Los índices del paper admiten este caso: c_{l−1} < t = c_l ≤ c_r = c_l < T ≤ c_{l+1}.
- Verificación numérica (parte E): para grupos (0,1,2,3,5,8), t = 2 y T = 2,5, se obtiene g(0,02) = g(10⁸) = 2,25.
- Por lo tanto:
  1. **La Conjetura 1 literal es falsa en este caso borde.** No es el caso "mismo intervalo" que excluye el autor, porque con sus índices ese es r = l − 1. El caso cae dentro del Teorema 1 del paper, que además sería vacuo ahí: u_l/A₁ = 0/0.
  2. El Cor. 2 y el README deberían decir "si [t, T] corta al menos dos grupos en longitud positiva (equivalentemente, no es t = c_l con T ≤ c_{l+1}, además del caso excluido por el autor)".
  3. PRUEBA l. 51 y l. 110 deberían mencionar que el caso de un solo grupo incluye t = c_l, r = l, no solo r < l.

Esto no afecta la prueba. Es una precisión de enunciado, pero cambia la frase "la conjetura es verdadera" por "la conjetura es verdadera salvo en el caso degenerado t = c_l, r = l, donde g es constante".

## 5. Lean

- `lake env lean proyectos/26-poudyal-media-truncada/lean/ConjeturaPoudyal.lean` compila con exit 0 y sin mensajes.
- Compilé una copia en el scratchpad con `#print axioms` agregado (≈ 47 s). `conjetura_poudyal`, `tp2_exp` y `media_estricta` dependen solo de `[propext, Classical.choice, Quot.sound]`.
- No hay `sorry`, `admit`, `axiom`, `native_decide` ni `unsafe`.

**Fidelidad.**

- El peso es `α k * (exp(-lo k/s) − exp(-hi k/s))` = α_k P_{[lo,hi]}(s), con s la **media** (F = 1 − e^{−x/s}). Coincide con la parametrización del paper.
- Las hipótesis son:
  - `lo k < hi k` (grupos no degenerados);
  - `hi k ≤ lo k'` para k < k' (grupos ordenados y distintos);
  - `α k > 0`;
  - `m` estrictamente creciente;
  - existen i0 < j0 (al menos dos trozos);
  - 0 < θ < θ′.
- La conclusión es la desigualdad estricta de las medias ponderadas.
- Es una generalización honesta: no exige que m_k sean puntos medios ni que α_k = |I_k|/|G_k|, y para lo < 0 la diferencia de exponenciales ya no es una probabilidad, pero eso solo amplía el enunciado.
- Lo que **no** está en Lean es el Lema 1, es decir el paso de (gTt1) a la mezcla, y que los trozos reales cumplen esas hipótesis. Eso lo dice PRUEBA l. 128 y el README. Lo cubre la verificación simbólica de §2.
- `tp2_exp` vía Cauchy está bien planteada: ξ ∈ (a,b), η ∈ (c,d), ξ < η, y la clave es e^{−lη−kξ} < e^{−lξ−kη} ⟺ (l−k)(η−ξ) > 0.

## 6. Observaciones laterales

**L_∞ (l. 103).** Sympy simplifica la expresión de la Prop. 1 del paper, usando la suma telescópica de los v_i, a (T + t)/2. Numéricamente g(10⁸) = (t+T)/2 en los tres casos probados.

**L₀ (l. 104).** u_l/A₁ = (c_l + t)/2. Numéricamente g(0,02) = 1,75 para t = 1,5 y c_l = 2. Correcto.

**Errata en t = c_l (l. 105).** Es correcta: u_l = A₁ = 0, y el límite es el punto medio del primer trozo no vacío. Ejemplo: t = 2 = c₂, T = 4 da g(0,02) = 2,5 = (2+3)/2.

Hay que agregar que si además T ≤ c_{l+1}, entonces L₀ = L_∞ = (c_l + T)/2. El intervalo de unicidad del Teorema 1 del paper queda vacío, que es el caso degenerado de §4.

**Lognormal (l. 112–117).** Recalculé la tabla integrando directamente la ogiva, sin usar la fórmula del paper ni la mezcla. Coincide con PRUEBA en todos los dígitos mostrados: 1,25; 1,3453604; 1,4420917; 1,3430565; 1,1613433; 0,99914059. g sube y después baja, así que el contraejemplo sin MLR es válido.

El conteo "3673 de 20 000" de `exp01` no lo re-corrí. La afirmación cualitativa, que sin MLR puede fallar, queda establecida por la tabla y por las 128 violaciones de TP2 de la parte C.

**Funciones h generales (l. 119).** El argumento es correcto: m_k pasa a ser el promedio de h sobre I_k, que crece con k si h es creciente.

## 7. Numérica independiente y novedad

**Numérica (parte D).** g se calcula integrando con `mp.quad` la densidad de la ogiva poblacional sobre [t, T]. Es un camino distinto de la fórmula del paper y de la mezcla. La precisión es adaptativa, para evitar la cancelación en 1 − e^{−c/θ} con θ chico, que es la que vio `exp01`.

- **Figura del paper:** grupos (0,5,…,25) con (t,T) = (2,12), y grupos (0,0,1,…,0,5) con (t,T) = (0,05; 0,45). Es creciente y coincide con la fórmula del paper a 1e-30.
- **Barrido al azar:** 259 ventanas con al menos 2 trozos (2–7 grupos, 20 % con t = c_l y 20 % con T = c_{r+1}), × 25 valores de θ entre 10⁻³ y 10³ veces la escala.
  - 0 violaciones del crecimiento estricto.
  - max |ojiva integrada − fórmula del paper| = 1,5e-37.
  - El incremento mínimo es ~1e-239, en θ muy chico donde g ya está en L₀. Es positivo, como debe.

**Novedad (03/12/2026).**

- arXiv:2401.14593 tiene v1–v4, y la v4 enuncia la conjetura como abierta.
- OpenAlex da cited_by_count = 1 para doi:10.3390/risks12030045.
- Las búsquedas web ("Poudyal grouped data truncated moments conjecture", "method of truncated moments grouped data … monotone") no devuelven ninguna prueba. Solo aparecen el paper, el MTuM no agrupado (arXiv:2102.10154) y trabajos posteriores del autor que no tratan g_{tT}.
- Coincide con PRUEBA l. 20–26.
- La observación de que la técnica (TP2 / Karlin) es clásica y lo nuevo es aplicarla es honesta y debe quedar así.

## Cambios sugeridos (para el autor del proyecto; no aplicados)

1. **Cor. 2 (l. 91), README (l. 9) y la línea de "Estado".** Reemplazar "no contenida en un único grupo" por "que corta al menos dos grupos en longitud positiva". Decir explícitamente que la Conjetura 1 literal falla, con g constante, en el caso t = c_l, r = l, que los índices del paper admiten y que es distinto del caso excluido por el autor.
2. **l. 51 y l. 110.** El caso de un solo grupo incluye t = c_l con T ≤ c_{l+1}, no solo r < l.
3. **l. 10.** Agregar c_{r+1} ≤ c_m (equivalente a T ≤ c_m) y mencionar que el último grupo abierto queda fuera, salvo que se incluya la extensión de §2.
4. **l. 105.** Agregar que con t = c_l y T ≤ c_{l+1} el intervalo de unicidad del Teorema 1 del paper es vacío.
5. **Opcional.** El caso t = 0 (permitido por el paper como "0 ≤ t") no tiene índices en la fórmula. La mezcla lo cubre sin problema.

Estado sugerido tras esta revisión: **[D] con revisión independiente**, una vez aplicadas las precisiones 1–2.
