# Registro de intentos: DJM → C3 → C1

Cada intento de demostración, con qué se probó, qué pasó y por qué se descarta o se sigue.
Formato: número, fecha, idea en una línea, resultado, archivo.

## Objetivo
- **DJM** (ver BITACORA, 02/12): pmf decrecientes en {0..L_i}; S ∈ {c, c+1} alcanzable ⇔ (i)–(iv).
- **C3**: pmf decrecientes heterogéneas ⇒ existe la suma mínima en orden convexo.
- **C1**: pmf log-cóncavas ⇒ existe la suma mínima.

## Intentos

1. **(02/12) Arcos apilados para μ > 2 en {0,1,2}** (exp18): F_i como arcos consecutivos y G_i por flujo. Falla (52/300 con n = 3). Descartado.
2. **(02/12) Reducción a uniformes** (exp24): toda pmf decreciente es mezcla de uniformes U{0..m}; acoplar los índices de mezcla para que cada combinación sea mezclable con el mismo c. Falla en 48/135 casos donde DJM vale. La descomposición es demasiado rígida. Descartado.
3. **(02/12) Paso de inducción con dos riesgos** (en papel): con dos riesgos, X_1 + X_2 ∈ {c, c+1} es alcanzable ⇔ c − X_2 ≤_st X_1 ≤_st c + 1 − X_2 (acoplamiento por cuantiles). Correcto, pero inducir sobre n deja un subproblema de la misma dificultad. En pausa.
4. **(02/12) Facetas para soportes {0..3}** (exp25): todas las facetas no triviales tienen coeficientes 0/±1, o sea son desigualdades de conteo sobre conjuntos de niveles. Apoya la conjetura H en general.
5. **(02/12) Construcción nivel por nivel** (exp26): exigir que cada B_t = #{i: X_i ≥ t} tome dos valores falla en la mitad de los casos. Descartado.
6. **(02/12) Fusión de decrecientes** (exp27): dos pmf decrecientes se pueden acoplar con suma decreciente (300/300), y U{0..a} + U{0..b} puede ser exactamente U{0..a+b} (a, b < 10). Verificado numéricamente, sin demostración (el greedy por antidiagonales y la construcción con pisos no sirven). Útil para una inducción por fusiones.
7. **(02/12) DJM es FALSA tal como estaba enunciada.** Contraejemplo con n = 2: X_1 ∝ (0.3214, 0.2857, 0.2381, 0.1548) en {0..3}, X_2 ∝ (0.359, 0.3333, 0.3077) en {0..2}, c = 2, μ = 2.175. Cumple (i)–(iv) pero no es alcanzable: falla P(X_1 ≥ 1) + P(X_2 ≥ 2) ≥ 1, una desigualdad de conteo que mezcla niveles de dos riesgos. Las condiciones de "una sola cola" del Lema no alcanzan. Los barridos de exp22–23 no lo encontraron porque es raro al azar. **Hay que corregir el enunciado** (intento 8).
8. **(02/12) Corrección de DJM con desigualdades de conteo** (exp28, exp29).
   - Familia de intervalos de niveles (para cada i, I_i = {s+1..s+k}; funcional E min((X_i − s)_+, k)): caracteriza la factibilidad con pmf decrecientes en 250/250 casos; con pmf arbitrarias falla en 2/250 (ahí hacen falta conjuntos no intervalos, consistente con H).
   - **Familia prefijo/sufijo** (para cada i, o bien E min(X_i, k_i) o bien E (X_i − k_i)_+): caracteriza en **400/400** casos decrecientes, n = 2, 3, 4.
   - **Conjetura DJM2 (reemplaza a DJM):** con pmf decrecientes, S ∈ {c, c+1} es alcanzable ⇔ para toda partición {1..n} = P ∪ Q y todos los k_i, 
     m ≤ Σ_{i∈P} E min(X_i, k_i) + Σ_{j∈Q} E (X_j − k_j)_+ ≤ M,
     con m, M el mínimo y máximo de esa misma suma evaluada en los patrones x con Σx ∈ {c, c+1}. El "sólo si" es inmediato (cada desigualdad es necesaria). Contiene a (i)–(iv) (P o Q vacíos con k iguales) y al contraejemplo del intento 7.
   - Plan de prueba en dos partes: (H) las desigualdades de conteo describen el poliedro para cualquier marginal; (R) con τ_{i,t} = P(X_i ≥ t) convexa y decreciente en t, las de prefijo/sufijo implican todas las demás.
9. **(02/12) Conjetura H con marginales arbitrarias** (exp30): para soportes {0..L_i} con L_i ≤ 3, n = 2, 3: factibilidad ⇔ todas las desigualdades de conteo (subconjuntos arbitrarios de niveles) en **300/300** casos. H es la pieza general: daría un criterio exacto para cualquier marginal, y serviría también para C1.
   - Con n = 2, H se reduce al criterio de banda c − X_2 ≤_st X_1 ≤_st c + 1 − X_2 (desigualdades con un nivel por riesgo), que ya está demostrado. **H vale para n = 2.**
   - Observación para (R) con n = 2: con τ_i convexas, h(t) = τ_1(t) + τ_2(c+2−t) es convexa, así que "h ≤ 1" se chequea en los extremos; pero "g(t) = τ_1(t) + τ_2(c+1−t) ≥ 1" es una cota inferior de una convexa y NO se reduce a extremos ni a promedios de ventanas. Ahí está la dificultad.
