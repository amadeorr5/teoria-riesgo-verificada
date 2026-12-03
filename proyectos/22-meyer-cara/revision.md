# Proyecto 22: revisión independiente

Fecha: 2026-12-03.

Alcance:
- `PRUEBA.md`: §0, §2 y, sobre todo, §3 (Lemas 3.1 y 3.2, Teorema 3.3, Corolarios 3.4 a 3.6).
- `PRUEBA_SUP.md`: Lema 3.2', Teorema 3.3', Proposición de §3 y ejemplo de Pompeiu.

Fuente: el TeX de arXiv:2509.24747v2, bajado del e-print de arXiv.

Script: `experimentos/revision.py`.
- Es independiente del código del proyecto.
- Corre con `.venv`, en unos 2 minutos.
- Su salida está en `experimentos/revision_salida.txt` y termina en "TODO OK".

## Resumen

| Afirmación | Veredicto |
|---|---|
| (1) Definiciones y pregunta abierta citadas | **Correctas.** El espacio es sin átomos, y eso es esencial (ver (7)) |
| (2) Lema 3.1 (paso local) | **Correcto.** Hay un error de signo inocuo en el paso 6 |
| (3) Lema 3.2 (ruina del jugador en finitos pasos) | **Correcto.** Los números de exp01 se reproducen |
| (4) Teorema 3.3 (i): discretización, Strassen, particiones, holgura δ/N | **Correcto** |
| (4') Teorema 3.3 (ii): peor caso si b* = ∞ | **Correcto** |
| (5) b* > −∞ por Baire 1 | **Correcto.** Con `PRUEBA_SUP` ya no hace falta |
| (6) Corolarios 3.4, 3.5, 3.6 y R_v = x²(sin x + 1) | **Correctos** |
| (7) Intento de romperlo | **No se rompe** en el marco de la fuente. En un espacio de **dos puntos** sí falla (ver §7) |
| (8) Novedad | No encontré antecedentes. La búsqueda fue limitada (§8) |
| SUP: Lema 3.2' (un solo punto x₀) | **Correcto.** No hay problema de uniformidad (§9) |
| SUP: Teorema 3.3' (sup R_v, toda v ∈ 𝒰(ℝ)) | **Correcto**, incluido "⇐" con R_v discontinua |
| SUP: la versión con b* "falla"; Pompeiu | **Correcto.** Conviene precisar la redacción (§9) |
| SUP: Shaked–Shanthikumar 4.A.6 y 3.A.4 | **Confirmados por citas textuales.** No pude ver el libro |

## 1. Fuente

**Definiciones** (TeX l. 261, 270–274, 325, 345, 351, 389–395, 359–368).
- (Ω, 𝓕, ℙ) es un espacio fijo **sin átomos** (l. 261).
- 𝒳 son las variables acotadas.
- Una medida de riesgo es antítona y cash-aditiva: ρ(X + c) = ρ(X) − c.
- "Normalised" significa ρ(0) = 0 (l. 295).
- 𝒰(I) son las funciones **dos veces derivables** con derivada positiva; no se pide C² (l. 325).
- 𝒰_v = {u : R_u ≥ R_v} (l. 345).
- X ≤_v Y si E u(X) ≤ E u(Y) para toda u ∈ 𝒰_v con X, Y ∈ 𝓛¹_u (Def. `def:vSSD`).
- v-SD-consistencia: X ≤_v Y ⇒ ρ(X) ≥ ρ(Y) (Def. `def:consistent`).
- λ-SD es v = 𝔢_λ, con 𝔢_λ(x) = −λe^{−λx}, de modo que R ≡ λ (ec. `ex:orders`).

**Signos.**
- Si λ crece, hay menos utilidades de prueba, el orden es más débil y la consistencia es más exigente. Esto concuerda con la cadena (`eq:cons1`).
- Por eso "b*-consistente ⇒ γ-consistente para γ ≤ b*" (PRUEBA l. 99) está bien orientado.

**Pregunta abierta** (l. 1077, al final del párrafo que sigue a `thm:MARA`). Está citada palabra por palabra en PRUEBA l. 10.
- El contexto es v ∈ 𝒰(ℝ).
- La respuesta del proyecto se limita a I = ℝ y lo dice (PRUEBA §3, "Observación sobre dominios I ≠ ℝ" [C]).

**`thm:unbounded`** (l. 1000–1003) y el ejemplo "pathological" x²(sin x + 1) (l. 1005) están bien citados.

**`lem:certainty`(a)** (l. 1260–1263) dice: para v ∈ 𝒰(I) y X ∈ 𝓛¹_v, **X ≤_v K_v(X)**, donde K_v es el equivalente cierto (vía Pratt).
- Es exactamente lo que usa PRUEBA_SUP l. 17.
- Además vale para v sólo dos veces derivable: u∘v⁻¹ tiene segunda derivada (v'(u''/u' − v''/v'))/v'² ∘ v⁻¹ ≤ 0, que no requiere continuidad de R.

## 2. Lema 3.1 (PRUEBA l. 69–78): correcto

- ψ = w∘φ_γ⁻¹ cumple ψ'' = (w'/φ'²)(R_φ − R_w)∘φ⁻¹ ≤ 0. Verificado a mano.
  - Sólo requiere que w y φ sean dos veces derivables; no hace falta C².
  - Una función con ψ'' ≤ 0 en un intervalo es cóncava, por valor medio sobre ψ'.
- Jensen, junto con CE_γ(B) ≤ y y la monotonía de ψ, da E w(B) ≤ w(y).
  - y está en el intervalo porque B tiene soporte en [y−ε, y+ε].
- Traslación. X + s ≤_v Y + s se ve con u arbitraria en 𝒰_v.
  - La parte común (1−q)(H+s) se cancela, y las esperanzas son finitas porque todo es acotado.
  - Luego vale la v-consistencia y después la cash-aditividad, **aplicada a los dos lados con el mismo s**. Correcto.
- **Error de signo (inocuo), l. 78.** Dice "ρ(X) = ρ(X+s) − s", pero lo correcto es ρ(X) = ρ(X+s) + s.
  - La conclusión no cambia, porque los dos lados se desplazan igual.
- Observación útil.
  - Para B de dos puntos y y entre ellos, B ≤_v δ_y ⟺ E v(B) ≤ v(y).
  - La razón: toda u ∈ 𝒰_v es u' = v'h con h no creciente, y h pesa más el tramo izquierdo.
  - Así el chequeo (b) de exp01 con u = v es exhaustivo, no sólo un control.
  - Script §2: 2000 u ∈ 𝒰_v al azar, 0 violaciones.

## 3. Lema 3.2 (PRUEBA l. 80–95): correcto

**Pasos.**
- **Paso 4.** T_j tiene soporte en [g_j − ε, g_j + ε] si el paso de la grilla es ≤ ε, y CE_γ(T_j) = g_j. ✓
- **Paso 6.** El Lema 3.1 se aplica átomo por átomo; lo demás de la mezcla entra como parte común. La dirección es la correcta: abrir δ_y en B **aumenta** ρ. ✓
- **Pasos 7–8.**
  - φ_γ(Z_n) es una martingala acotada.
  - La cadena es finita con dos absorbentes y es accesible desde cada estado, así que la absorción es casi segura.
  - Por eso P(Z_n = b) crece hasta p_∞ = (φ(z) − φ(a))/(φ(b) − φ(a)).
  - Además z > CE_γ(A) ⟺ p_∞ > p.
  - **El n finito existe porque la desigualdad es estricta.** ✓
- **Paso 9.** L_n tiene soporte en [a, b] y masa ≥ p en b, así que A ≤_st L_n. ✓
  - El acoplamiento por cuantiles se puede hacer porque el espacio es sin átomos.
  - La antitonía cubre la masa interior sin absorber.
  - **No se usa ninguna continuidad de ρ.** ✓
- **Paso 1.** El caso z ≥ b es trivial, y z > CE_γ(A) ≥ a da z > a. ✓

**Numérico (script §1, implementación propia en escala logarítmica).** Con R_v = −√(1+x²), γ = −1.05 y A = ±4:
- CE_γ(A) = 3.340074.
- (a) min_s CE_v(A+s) − s = 3.4079, alcanzado en s ≈ −3.11. Supera a z = CE_γ(A) + 0.01 en 0.0578: ningún paso único alcanza.
- (b) Los 28 pasos son ≤_v-válidos, con margen logarítmico ≤ −0.00999.
- (c) n = 135 y P(b) = 0.500095, con 24.2 % de masa interior y p_∞ = 0.505280. **Coincide con exp01.**
- Con otra grilla, de paso exactamente ε: n = 109 y P(b) = 0.500123.

## 4. Teorema 3.3 (PRUEBA l. 97–127)

**(i) es correcto.**

1. **Discretización.**
   - X_n ≤ X ≤_β Y ≤ Yⁿ da X_n ≤_β Yⁿ, por transitividad y porque ≤_st ⊆ ≤_β.
   - La cadena de desigualdades usa sólo antitonía (X ≤ X_n + 1/n, Yⁿ ≤ Y + 1/n) y cash-aditividad. ✓ Sin continuidad.
2. **Strassen.**
   - X ≤_β Y ⟺ φ(X) ≤_icv φ(Y). Es la ec. (`complicated equiv`) de la fuente, que cita a Stoyan, Thm 8.1.3. Para variables acotadas, las utilidades de prueba dos veces derivables bastan, por aproximación.
   - Esto equivale a −φ(Y) ≤_icx −φ(X).
   - **S&S Thm 4.A.6(1)** da Z con −φ(Y) ≤_st Z ≤_cx −φ(X). Con W = −Z queda W ≤_st φ(Y) y W ≤_cx φ(X), porque ≤_cx es invariante por negación.
   - **S&S Thm 3.A.4** (Strassen) da un acoplamiento con E[ξ | W] = W y ξ =_d φ(X). ✓
3. **Discretización de W.**
   - W_h = E[ξ | celda] por la propiedad de torre, y W_h ≤ W + h. ✓
   - V ≤_st φ⁻¹(φ(Y) + h) ≤ Y + ℓ(h), con ℓ(h) → 0 porque Y tiene soporte finito. ✓
   - Detalle: si β > 0, φ toma valores en (−∞, 0), y φ(Y) + h debe quedar en ese rango. Vale para h chico, porque max Y es finito; conviene decirlo.
4. **Particiones.** Cada partición "separar ξ₁ de la media del resto" conserva la media, y son finitas. ✓
5. **Holgura δ/N.** F_0 = V + δ y F_N = X. ✓
   - E_i ≤_st F_i ✓, y CE_β(A + δ − (i+1)η) = y + δ − (i+1)η < z := y + δ − iη ✓.
   - Si β = b*, la continuidad de γ ↦ CE_γ(A) para A de dos puntos (incluido γ = 0) da algún γ < β que sirve.
   - La dirección también es correcta: CE_γ decrece en γ, así que bajar γ **sube** CE. Por eso hace falta la continuidad, y está. ✓
6. **Conclusión.** ρ(X) ≥ ρ(Y) − ℓ(h) − δ. ✓

**(ii) es correcto.**
- X ≤_β δ_{CE_β(X)} es `lem:certainty`(a) con v = 𝔢_β.
- CE_β(X) → ess inf X cuando β → ∞.
- La antitonía da la otra desigualdad.

## 5. b* > −∞ (PRUEBA l. 64): correcto

R_v = −(log v')' es una derivada, por lo tanto de clase Baire 1, y tiene puntos de continuidad (de hecho, un conjunto comagro). Con `PRUEBA_SUP` el argumento sobra, porque sup R_v > −∞ trivialmente.

## 6. Corolarios: correctos

- **3.4** (l. 129–130). ✓
- **3.5** (l. 132–139). ✓ La dirección "⇐" es la de la fuente: R_v ≤ λ ⇒ 𝒰_{𝔢_λ} ⊆ 𝒰_v. La [C] de la l. 139 queda resuelta por PRUEBA_SUP.
- **3.6** y R_v = x²(sin x + 1). ✓
  - v' = exp(−∫R_v) es C^∞, así que v ∈ 𝒰(ℝ).
  - sup R_v = ∞ (en x = π/2 + 2πk vale 2x²).
  - liminf R_v = 0 < ∞ en las dos colas (en x = −π/2 + 2πk), así que `thm:unbounded` no se aplica, como dice la fuente.
  - El Teorema 3.3(ii) deja sólo el peor caso normalizado.

## 7. Intento de romperlo

En el marco de la fuente (espacio sin átomos) no encontré falla.

**En un espacio finito, en cambio, la conclusión falla, incluso con β = sup R_v.**

**Construcción.**
- Ω = {ω₁, ω₂} equiprobables, v con R_v = −√(1+x²) y sup R_v = −1.
- ρ := −Φ, con Φ(x₁, x₂) = x₂ − C((x₂ − x₁)/2) para x₁ ≤ x₂ y C(d) = ∫₀^d 2/(e^{2L(t)} + 1) dt, donde L = log v'.
- Φ es el valor de la contracción infinitesimal óptima hacia un punto.

**Propiedades.**
- **Monetaria.** Φ es equivariante por traslaciones y 0 ≤ C' ≤ 1. ✓
- **v-Meyer.**
  - En este espacio, los únicos pares X ≤_v Y no triviales son anidados: x₁ ≤ y₁ ≤ y₂ < x₂. Los otros casos son dominancia puntual o imposibles, porque 𝒰_v contiene utilidades arbitrariamente cóncavas.
  - Para pares anidados, por el argumento u' = v'h, X ≤_v Y ⟺ v(x₁) + v(x₂) ≤ v(y₁) + v(y₂).
  - Con cash-aditividad hay que admitir todas las traslaciones.
  - Script §5: en 300 pares en el **borde** de la relación (y₂ mínimo, con la mejor traslación), Φ(Y) − Φ(X) ≥ 0. [N]
- **Viola la (−1)-SD-consistencia.**
  - Φ(±4) = 3.3955 > CE_{−1}(±4) = 3.3072, y A ≤_{−1} δ_{CE_{−1}(A)}.
  - Viola también la γ-SD para todo γ > −1.1465.

**Lectura.**
- Ésta no es una falla del teorema: la fuente fija un espacio sin átomos (l. 261), y la prueba lo usa para realizar mezclas con pesos arbitrarios y acoplamientos por cuantiles (PRUEBA l. 67).
- Pero muestra que **la hipótesis sin átomos es esencial**, porque la cadena necesita masas que un espacio finito no tiene.
- PRUEBA debería ponerla en el enunciado del Teorema 3.3. Ahora sólo aparece en la l. 67.
- Es una demostración numérica [N]. Una prueba analítica de que Φ es v-Meyer sería un buen ejemplo para la nota.

## 8. Novedad

- La pregunta está abierta en v2 (l. 1077). El abstract de la fuente no la resuelve.
- La v1 se titulaba "When risk defies order: On the limits of fractional stochastic dominance". No comparé su texto.
- No encontré ningún trabajo que pruebe "cash-aditiva + consistente con ≤_v ⇒ consistente con ≤_{sup R_v}". Fueron dos búsquedas web; además, el proyecto revisó citas en OpenAlex y Semantic Scholar y los trabajos posteriores de los autores.
- Riesgo residual. Habría que mirar la línea de Mu, Pomatto, Strack y Tamuz (monotone additive statistics, "background risk"), y el trabajo de UAB 2006 sobre "global risk aversion" vía inf/sup de R (ddd.uab.cat, wp 50602). Este último compara órdenes de utilidad por cotas de la aversión absoluta y podría tener ideas cercanas, aunque no medidas cash-aditivas.

## 9. PRUEBA_SUP.md

**Lema 3.2' (l. 10–28): correcto.**
- **Paso 1.** π_s existe en (0,1) por el valor intermedio y v estrictamente creciente.
  - `lem:certainty`(a) da x₀ + S_s ≤_v δ_{x₀}, **sin ninguna ventana**, porque Pratt es global.
  - Después: mezcla con parte común, traslación a y y cash-aditividad, como en el Lema 3.1. ✓
- **Paso 2.** Lo rehice con Peano: π_s = ½ + R_v(x₀)s/4 + o(s) y E φ(S_s) − φ(0) = φ'(0)s²(R_v(x₀) − γ)/2 + o(s²). ✓
  - Script §3: el cociente CE_γ(S_s) / [s²(R_v(0) − γ)/2] tiende a 1. Por ejemplo, con γ = −1.01 vale 0.666, 0.916, 0.979, 0.997 y 0.999 para s = 0.2, 0.1, 0.05, 0.02 y 0.01.
  - Con γ = −1.05 y s = 0.05 da 6.2225e−5, contra 6.25e−5 de Taylor.
- **Uniformidad de los o(s).** **No hay problema.**
  - Se fija **un solo** s, en x₀, y cada paso de la cadena es **la misma** lotería S_s trasladada por cash-aditividad.
  - La cadena es un paseo homogéneo en z + sℤ, y φ_γ(y + S_s) − φ_γ(y) = e^{−γy}(E φ_γ(S_s) − φ_γ(0)) > 0 para todo y. La submartingala es exacta, no asintótica.
  - Ningún o(s) se evalúa en los puntos visitados. ✓
- **Paso 3.**
  - a' ≤ z para s < z − a.
  - Absorción casi segura; la parada opcional para submartingalas acotadas da P(b') ≥ p_∞(s), y p_∞(s) → límite > p. ✓
  - Script §3: n = 2269 y P(b') = 0.500016, igual que exp02.
- **Paso 4.** Soporte en [a', b'] ⊂ [a, b + s) y masa ≥ p en b' ≥ b, así que A ≤_st ley(Z_n). ✓
- Falta el caso trivial z ≥ b; conviene copiarlo del Lema 3.2.

**Teorema 3.3' (l. 30–40): correcto.**
- "⇒": la prueba del Teorema 3.3 sólo invoca el lema con γ < β ≤ s̄, y para cada γ < s̄ hay un x₀ con R_v(x₀) > γ. ✓
- "⇐" con R_v discontinua: R_v ≤ s̄ **puntualmente** da 𝒰_{𝔢_s̄} ⊆ 𝒰_v, y eso es una comparación punto por punto que no usa continuidad. ✓
- (ii): con s̄ = ∞ vale para todo β. ✓
- También vale "s̄ ∈ (−∞, ∞]", porque R_v es real.

**Proposición §3 (l. 42–49): correcta.**
- La entrópica ρ_β = −CE_β es β-Meyer, cash-aditiva y antítona.
- x₀ + S_s ≤_v δ_{x₀}, pero CE_β(x₀ + S_s) > x₀.
- Script §4: v suave con R_v(0) = 1 y β = 0 da E[S_s] ≈ s²/2 > 0.

**Pompeiu (l. 51–55): correcto, con dos precisiones.**
- (a) La derivada de Pompeiu clásica vive en un intervalo compacto. Para todo ℝ hace falta extenderla (por ejemplo, F' con ceros densos en cada [k, k+1] y empalme derivable). Es estándar, pero conviene decirlo, o bien citar una construcción en ℝ.
- (b) "La versión con b* falla" significa que **la recíproca** b*-Meyer ⇒ v-Meyer falla. La implicación del Teorema 3.3 (v-Meyer ⇒ b*-Meyer) sigue siendo cierta, sólo que no es óptima.
  - PRUEBA_SUP l. 8 puede leerse como si el Teorema 3.3 fuera falso; conviene reformularlo.
- Con g ≥ 0, ceros densos y g ≢ 0: b*(v) = 0 < sup g, y −E es 0-Meyer pero no v-Meyer. ✓

**Shaked–Shanthikumar.** Bajé las fuentes TeX de los tres trabajos citados.
- arXiv:2610.37025 (Separation_1_.tex, l. 264–270) enuncia "[SS07, Theorem 4.A.6]" con (1) X ≤_icx Y ⟺ ∃Z: X ≤_st Z ≤_cx Y y (2) X ≤_cx Z ≤_st Y.
- arXiv:2402.13355 l. 884 también usa 4.A.6 para descomponer ≥_ssd en ≥_st y ≤_cx, y la l. 467 cita "Theorems 3.A.4 and 4.A.35".
- arXiv:2502.17803 l. 1291 cita "Strassen's theorem (see, e.g., Theorem 3.A.4 of [SS07])". Está en una prueba comentada, como dice PRUEBA_SUP.
- El 4.A.6 coincide además con mi memoria del libro. **Confirmados por citas textuales independientes; no pude ver el libro.**

## 10. Recomendaciones

1. Poner "(Ω, 𝓕, ℙ) sin átomos" en los enunciados de los Lemas 3.1, 3.2 y 3.2' y del Teorema 3.3/3.3'. Agregar el ejemplo de dos puntos (§7) como observación de que la hipótesis es necesaria.
2. Corregir el signo de la l. 78 de PRUEBA.
3. En PRUEBA_SUP: copiar el caso z ≥ b, precisar el alcance de "la versión con b* falla", y justificar Pompeiu en todo ℝ.
4. Paso 3 del Teorema 3.3 con β > 0: decir que h es chico para que φ(Y) + h quede en el rango de φ.
5. Si se redacta una nota, PRUEBA_SUP hace innecesarios b*, Baire y el Lema 3.1. Basta el Lema 3.2' con `lem:certainty`(a), que da una prueba más corta.
