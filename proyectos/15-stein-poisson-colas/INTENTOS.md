# Proyecto 15: intentos

## Intento 1 (2026-12-03): reformulación, contraejemplo exacto y umbral a la mitad
- Lema 1: C1− > C1+ ⟺ G > 0 ⟺ (⋆), una cota inferior del cociente de Mills superior r en términos del inferior s (que es una suma finita).
- Contraejemplo λ = 3/2, k = 2 en forma cerrada: G = 2,75E − 12,5E², que es < 0 ⟺ e³ < (50/11)². Se puede certificar en Lean con las cotas de exp de Mathlib.
- Prop. 2: la versión corregida vale para k ≥ [(λ+1) + √((5λ+1)(λ+1))]/2, la mitad del umbral de Lu–Tan–Xia. La prueba usa dos términos de r.
- Numérico: `exp01` (equivalencia con la forma del radar y mapa de G), `exp02` (margen de (⋆) con aritmética de 30 dígitos; el primer intento sacaba b = 1 − a y perdía precisión en la cola lejana), `exp03` (contraejemplo y Prop. 2), `exp04` (contra la solución directa de Stein).
- **Pendiente:**
  - (i) Extender la Prop. 2 a la zona de desvíos moderados.
  - (ii) La ventana central con cotas de tipo Ramanujan: el margen tiende a π/2 − 4/3.
  - (iii) Lean del contraejemplo.
  - (iv) Cotejar el umbral de LTX en el paper y leer el survey de Probab. Surveys 2026.
  - (v) No redactar mails a los autores sin el OK de Amadeo.

## Intento 2 (2026-12-03): cotejo de fuentes y contraejemplo en Lean
- **Fuentes:**
  - Liu–Xia: Lema 4.1(iii) y Conj. 4.2 leídos en el PDF de arXiv; coinciden con lo que usamos.
  - Lu–Tan–Xia: la Prop. 1 confirma el umbral (λ+1) + √((λ+1)(5λ+1)).
  - Citas en OpenAlex: 5, sin refutación. Novak 2026 no se pudo leer.
  - Ver README, Novedad.
- **Lean:** `lean/Contraejemplo.lean`, sin `sorry` y con axiomas estándar.
  - Hubo un tropiezo: `field_simp` dejó una disyunción `A = 10/9 ∨ (…) = 0` y se resolvió con `left`. Lo demás compiló al primer intento.
  - C1−(3/2, 2) = 4/9, y C1+(3/2, 2) = (10/9)(1 − (4/3)(1 − 29E/8)/(1 − 5E/2)) con E = e^{−3/2} ∈ (11/50, 2/5).

## Intento 3 (2026-12-03): ventana central y desvíos moderados
- **Teorema 5 [D]:** el borde λ = n entero, k = n + 1, sale de Szegő–Watson (θ_n > 1/3) y Stirling.
- **Reducción [D]** (Prop. 7): si H = G/(mb) es decreciente en λ en la región que no cubre la Prop. 2, la conjetura corregida vale completa.
- **Monotonía.** Encontré la normalización con exp05: G/(ab) y G/b no son monótonas, y G/(mb), G/(λb), G/(λ²b) sí. H′ se calcula con el sistema cerrado de ODE en λ.
  - Numéricamente H′/(λs) ≤ −0,26 en todo (0, x], con el peor caso en la diagonal (exp06–exp08).
  - Un primer normalizador, H′/(λH), daba márgenes engañosamente chicos (−5·10⁻⁴); con H′/(λs) el margen es robusto.
- **Herramientas probadas:** cota tipo Birnbaum r ≥ (√(d²+4λ) − d)/2 por subsolución (Lema 8) y s ≥ λ√(π/(2x)) (Lema 9).
- **Criterio explícito S₂ (Cor. 10):**
  - El primer intento (exp09) descartaba −x/(λr) y −c/(λs) y fallaba en la mitad de R.
  - Reagrupado, con los términos en r monótonos (exp10), vale para x ≥ 38 en la grilla y falla para x ≤ 37 cerca de la diagonal.
- **Pendiente:** intervalos para x ≤ 37 y prueba analítica (o intervalos + asintótica) de S₂ < 0 para x ≥ 38.

## Intento 4 (2026-12-03): correcciones de la revisión (revision.md, 0123f5c)
- Prop. 3: el contraejemplo sólo usa la convención f(0) = f(1) del paper, no el Lema 4.1(iii). Se cita la convención y se quita la salvedad.
- Prop. 2: se reescribe la presentación. La prueba de LTX ya da k*; lo nuevo es (⋆) y el contraejemplo. La hipótesis de (⋆) se debilita a c > 0.
- Novedad: se mencionan los borradores comentados de la fuente LaTeX de LTX v2, que no son una refutación. Novak 2026 queda como riesgo residual para que Amadeo lo confirme.

## Intento 5 (2026-12-03): cierre de la ventana central
- El criterio S₂ en variables (w, ε) se convierte en una función elemental Φ de dos variables, con límite S₂^∞(z) cuando ε → 0.
- sup_w Φ(w, ε) < 0 sólo para ε ≲ 0,164 (λ ≳ 37). Con ε = 0,21 o 0,165 los intervalos no cierran (Φ ≈ 0), así que el umbral se fijó en ε ≤ 0,13, que corresponde a x ≥ 96. Φ < 0 queda verificado con intervalos en [0, 8] × [0, 0,13] (`exp11`), y la cola w ≥ 8 es analítica.
- **x ≤ 95:** el primer intento de intervalos ingenuos (dependencia) explotaba (51.000 cajas en x = 52). Usando las monotonías de s, r y c en λ alcanzan 103 cajas por x (`exp12`, 7241 cajas en total).
- **Resultado:** Teorema 11 (PRUEBA §8). La Conjetura 4.2 corregida (k ≥ λ + 1) vale para todo λ > 0. La prueba combina papel y verificación con intervalos, y usa Szegő–Watson.

## Intento 6 (2026-12-03): la frontera c_k en k = ⌈λ⌉ y el borde en Lean
- **El límite no es 3/4.** El radar extrapolaba desde k ≤ 40 (c_40 ≈ 0,755). La expansión uniforme G/λ = (2t+1)/4 − (t + 2/3)/π + O(λ^{−1/2}), con t = x − λ, da c_k → c_∞ = (3π − 4)/(6π − 12) ≈ 0,79199 (Teorema 13). El ingrediente es a = 1/2 + m(τ_x + t + O(1/x)), que sale de integrar ∂_λ a = −m desde el borde entero, donde vale Ramanujan.
- El término siguiente predice c_k = c_∞ − A/√k + O(1/k) con A = π(3π − 8)/(6√(2π)(π − 2)²) ≈ 0,22837. Coincide con exp13 hasta k = 10⁶ (√k(c_∞ − c_k) = 0,22840).
- **exp14:** cero único de G en (k−1, k) para 2 ≤ k ≤ 200, con intervalos y el mismo truco de monotonías que exp12; la derivada se encierra en un entorno de 10⁻²⁵ del cero. Tardó ≈ 45 min. Los c_k salen crecientes en k.
  - Tropiezo: exp14 importaba exp13 sin guarda `__main__`, así que las primeras líneas de `exp14_log.txt` son la salida de exp13 (repetida). Se agregó la guarda a exp13 después de la corrida; no se volvió a correr exp14.
- **Lean del Teorema 5** (`lean/Borde.lean`): Stirling viene de Mathlib (`Stirling.le_factorial_stirling`). Szegő–Watson entra como hipótesis, y n = 1 es incondicional. Dos arreglos: `field_simp` no simplificaba l/(l+1−1) (se reescribió antes) y `nlinarith` necesitó pasos intermedios para m < 1/2.
- **Abierto:** unicidad del cero y c_k < c_∞ para k > 200 [N]; brecha exponencial (opcional, no se atacó).

## Intento 7 (2026-12-03): correcciones de las revisiones 2 y 3
- La cita para θ_n → 1/3 y θ_n = 1/3 + O(1/n) (Teorema 13 y el término A) pasa a ser FGKP 1995. Szegő–Watson (referencias completas en §8) queda sólo para el Teorema 5. Con esa cita, el término A queda [D].
- Se adoptó la forma cerrada de Φ, y la cola w ≥ 8 queda en una línea.
- l. 120: los c_k se dan truncados (c_10 = 0,71523…, c_20 = 0,73882…).
- Borde.lean: hipótesis con nombre `SzegoWatson : Prop` y teorema `borde` como implicación (compila sin `sorry`).
- Un proceso huérfano de exp12 (iniciado a las 00:41 del 03/12; el `timeout` no lo mató) seguía escribiendo en exp12_log.txt. Se detuvo por PID y se restauró el log desde git.
