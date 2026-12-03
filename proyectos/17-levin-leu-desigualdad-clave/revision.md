# Revisión independiente — Proyecto 17 (desigualdad clave de Levin–Leu)

Fecha: 2026-12-03. Revisión adversarial e independiente, sin usar código del proyecto. Script: `experimentos/revision.py`, todo en racionales exactos (w enteros y exponentes enteros), "TODO OK", unos segundos.

Fuentes leídas:
- Levin–Leu, arXiv:2009.02578v1. Bajé el PDF y leí §1–§4, el apéndice y las referencias.
- Leu–Levin, Statistica Sinica 9 (1999) 879–891. **Texto completo**: es de acceso libre en el sitio de la revista.
- Borcea–Brändén–Liggett, arXiv:0707.2340 (JAMS 2009), Def. 2.7 y Teoremas 4.8–4.9.
- Resúmenes en OpenAlex de Levin–Leu 2013 (Seq. Anal. 32(4)), 2021 (Seq. Anal. 40(4)) y 2022 ("equal odds").
- No pude abrir los informes técnicos B-148 y B-168 de Columbia (el sitio pide un desafío anti-bots, que no intenté pasar) ni los textos de Taylor & Francis.

## (1) La lectura de (2.1): el riesgo principal

**Transcripción (p. 2–3 del PDF).** El paper usa "left cosets of the form σ_K℘_{C∖K}". Las entiende así: "apply an element of ℘_{C∖K} first (which leaves elements in K fixed), followed by σ_K". Define
F(a) = Σ_{K⊂C∖B,|K|=k} [Σ_{π∈σ_K℘_{C∖K}} w_π^a / Σ_{π∈σ_K℘_{C∖K}} w_π^{a*}] − C(c−b,k)·[Σ_{π∈℘_C} w_π^a / Σ_{π∈℘_C} w_π^{a*}], con w_π^a = w_{π(1)}^{a_1}⋯w_{π(c)}^{a_c}.
Coincide con README l.24–25.

**Veredicto: la lectura del proyecto es la que el paper usa.** El literal mezcla dos convenciones incompatibles. Tres pruebas independientes:
1. **El hecho (i) de §4 (p. 11) la fija.** Dice que si K contiene algún elemento del subíndice [j], la coclase "has no permutations that satisfy the constraints π[i] = [j]" en los numeradores, con i ∈ I = {1,…,c−k}. Eso sólo es cierto si los exponentes no nulos nunca caen en K, o sea, si K recibe los ceros.
   - Lo comprobé por fuerza bruta en c ≤ 5. Con la lectura del proyecto vale siempre. Con la literal (π = σ_K∘τ, a_i sobre w_{π(i)}) no vale.
   - Las multiplicidades de (4.1) también lo confirman: M_left,den = b!(c−b−k)!, y los b exponentes r se reparten en (b) ⊂ C∖K. Son exactamente las del Lema 1 del proyecto.
2. **Las afirmaciones verificadas del propio paper sólo valen con esa lectura.** En a⁺, con c ≤ 5 y todo (b, k), conté casos que cumplen y que violan:

   | | lectura del proyecto | lectura literal |
   |---|---|---|
   | Lema 4.2 (signos de F_[j]^[i]) | 292 / 0 | 213 / 79 |
   | Lema 2.1, p = 1 | 224 / 0 | 157 / 67 |
   | Lema 2.1, p = 2 (c ≤ 4) | 188 / 0 | 136 / 52 |

   Los autores dicen haber verificado el Lema 2.1 hasta c = 6, así que no usaban la literal.
3. **F mismo y la aplicación.** En la grilla exhaustiva (c ≤ 5, todo b y k, a ≠ a*), F > 0 en 170 de 170 casos con la lectura del proyecto. Con la literal, F < 0 en 93 de 170; el primero es c = 3, b = k = 1, a = (2,1,0), w = (3,3,2), con F = −2/11. En la aplicación, K son las poblaciones eliminadas y deben llevar exponente 0.

**Cómo se escribe correctamente.** Hay dos formas equivalentes:
- Conservar w_π^a = Π_i w_{π(i)}^{a_i} y usar el conjunto ℘_{C∖K}σ_K (σ_K se aplica primero; es una coclase a derecha en la notación usual). Ésta es la mía.
- Conservar σ_K℘_{C∖K} y escribir w_π^a = Π_j w_j^{a_{π(j)}}. Ésta es la del proyecto.

El script verifica que ambas asignan exactamente los mismos exponentes para toda K (c ≤ 5).

Sugerencia de redacción para README l.29–32: la frase "Habría que confirmarla con Levin–Leu (2013)" puede cambiarse por "la confirman el hecho (i) de §4, (4.1) y los Lemas 4.2 y 2.1 del propio paper". No es un problema de interpretación abierta, sino un desliz de notación en el orden de composición.

## Veredictos por afirmación

| # | Afirmación | Veredicto |
|---|---|---|
| 2 | **Lema 1** (PRUEBA l.9–15) | **Correcto.** En la coclase, π restringida a [m] recorre todas las biyecciones [m] → C∖K, y los ceros van a K. El numerador es P_{C∖K}, y el denominador es b!(m−b)!·e_b(C∖K). En ℘_C se obtiene k!·Σ_T P_T sobre b!(c−b)!·e_b(C). Además C(c−b,k)·k!/(c−b)! = 1/(m−b)!. Igualdad exacta F·b!(m−b)! = L − R en 140 casos. |
| 3 | **Teorema A**, k = c − b (l.23–28) | **Correcto.** Con m = b, el único T ⊇ B es B. P_T = u^T·Q_T con Q_T = perm(u^{β}), β ≥ 0, y R es un promedio ponderado de los Q_T. Q es simétrica y no decreciente, y B tiene los b mayores u, así que Q_T ≤ Q_B. Para la estrictez: a ≠ a* con m = b fuerza a_1 > r, o sea β_1 > 0, y T = B∖{1}∪{c} tiene peso positivo. Verificado: F > 0 y Q_T ≤ Q_B en 110 casos (c ≤ 6). |
| 4 | **Teorema B**, b = 1 (l.31–41) | **Correcto.** La descomposición P_T = Σ_s u_s Π(T∖s) da L = Σ_{T∋1} φ(T) y U·R = Σ_{T∋1} u(T)φ(T) + Σ_{T∌1}…. φ(V∪1) es un promedio de Π(V) y de Π(V−x+1) ≥ Π(V), porque u_1 ≥ u_x. El conteo Σ_{s∉V∪1} u_s = U − u(V∪1) es exacto. Para la estrictez, Π es estrictamente creciente porque todos los α_i > 0 en i ≤ m; además existe V ∋ c con |V| = m − 1 ≥ 1 y existe s ∉ V∪1 porque m ≤ c − 1. No hace falta suponer a ≠ a*: con k ≤ c − 2 es automático. Verificado: F > 0 en 46 casos (c ≤ 6, todo k) y φ(V∪1) ≥ Π(V) en todos. |
| 5a | **Lema 16** (l.87–101) | **Correcto.** Revisé cada paso. |N∖W′| = 1 + |W′∩B|. Los otros k elementos de N∖W′ tienen y ≥ todo y de B, de donde y(C∖W′) ≥ y(B) + y_{j(W′)}. El reagrupamiento por W = W′∪z exige v ∉ W∖z. En el paso 3: si v ∈ W hay un solo término; si v ∉ W, los z ∈ W∩N se emparejan con sí mismos y los m₀ = |W∩B| términos iguales a 1/(y(B)+y_μ) se emparejan con los m₀ elementos de M = N∖W. Como W∩N y M particionan N, el emparejamiento es inyectivo. Verificado en 400 casos exactos (c ≤ 7). Con B arbitrario falla en 173 de 806 casos: la hipótesis de orden es necesaria, como dice l.101. |
| 5b | **Lema 17** (l.103–106) | **Correcto.** La mezcla P_{D+z}(j) = P(z∉S)·P_D^{(b)}(j) + P(z∈S)·P_D^{(b−1)}(j) es exacta. P^{(b−1)}(j) ≤ P^{(b)}(j) equivale, tras despejar, a e_{b−1}′² ≥ e_{b−2}′e_b′ (Newton sin normalizar, válida para reales positivos). Para b = 1, P^{(0)} = 0. Verificado. |
| 5c | **Teorema C** (l.108–118) | **Correcto.** Verifiqué la identidad L − R = b!·Σ_v(ν_L − ν_R)u_v^γ exactamente. Ambas masas totales valen c − b. Para t ≤ b, las sumas parciales son ≥ 0 por el Lema 16. Para t > b se usa S_t = Σ_{v>t}(ν_R − ν_L) ≥ 0 por el Lema 17. El paso de Abel es correcto porque u^γ es no creciente. Para la estrictez con u_b > u_{b+1}, el término t = b es S_b·(u_b^γ − u_{b+1}^γ), y S_b > 0 con n ≥ 2. F ≥ 0 en toda la grilla (c ≤ 6, a_{b+1} ∈ {r/2, r}). El caso que l.117 deja abierto (u_b = u_{b+1} con w no constante) aparece 16 veces en la grilla, siempre con F > 0 estricto; es evidencia de que la estrictez vale en general [N]. |
| 6 | **§8, V ⊂ N** (l.122), y §6 (a) (l.75) | **Correcto, y la cita es la adecuada.** BBL, Teorema 4.9: "If μ is strongly Rayleigh then it is CNA+". En particular μ es NA (Def. 2.7: ∫F∫G ≥ ∫FG para F, G crecientes que dependen de coordenadas disjuntas). CB_n(y) tiene polinomio generador e_n(y₁z₁,…,y_cz_c), homogéneo y real estable, así que es fuertemente Rayleigh. Los eventos {V ⊂ W} y {N∖V ⊂ W} son crecientes y dependen de V y de N∖V, que son disjuntos; entonces P(V⊂W, N∖V⊂W) ≤ P(V⊂W)·P(N∖V⊂W), y basta dividir. La identidad ν_L(V) = P_C(V⊂W ∣ N∖V⊂W) y la desigualdad se verificaron en 300 casos exactos. Sugerencia: citar "Teorema 4.9 + Def. 2.7" en lugar del paper entero. |

## (7) Novedad

- **arXiv:2009.02578** (publicado en Seq. Anal., 2020, doi:10.1080/07474946.2020.1826792; README l.58 dice "2021"):
  - El teorema principal (Teorema 3.1) es condicional al Lema 2.1, verificado sólo hasta c = 6.
  - §4 prueba casos especiales de los *cusums*, no de F: el Lema 4.1 (odds iguales) y el Lema 4.2 (p = 1, completado en el informe B-168).
  - **No enuncia ni prueba F > 0 para b = 1, ni para k = c − b, ni para el caso del Teorema C.**
- **Leu–Levin 1999** (leído completo): prueba la cota inferior de Levin–Robbins para el *procedimiento de eliminación* con b = 1. Es una inducción en c con cambio de medida de Wald y una desigualdad final elemental, no la desigualdad algebraica (2.1). No contiene F, ni razones de Muirhead, ni coclases.
  - Conclusión: la consecuencia probabilística de b = 1 (para ese procedimiento) se conoce desde 1999, pero el Teorema B como desigualdad F > 0 no está ahí.
  - Conviene presentarlo como "prueba directa y corta de la desigualdad clave para b = 1", mencionando que la cota de probabilidad para b = 1 ya la había probado Leu–Levin 1999 por otra vía.
- **Lo que no pude descartar:**
  - Levin–Leu 2013 (Seq. Anal. 32(4)): su resumen dice "a mostly-complete general proof… entirely complete… for as many as seven competing populations". Su prueba usa el Lema 4.2, que el paper de 2020 dice tener prueba completa sólo en los casos "matched" (p. 17). Si en b = 1 o en k = c − b todos los casos fueran "matched", 2013 podría cubrirlos. No pude leerlo.
  - Levin–Leu 2022: su resumen anuncia "a complete proof… for a simple yet non-trivial prototype example" con odds arbitrarias. Puede ser b = 1 o un c chico.
  - **Hay que cotejar ambos antes de afirmar novedad para los Teoremas A, B y C.** Lo más probable que sea nuevo es el Teorema C (todo b, k = c − b − 1), pero también depende de esos dos textos.

## Observaciones menores
- README l.58: el año de publicación del arXiv es 2020, no 2021.
- README l.32 e INTENTOS (intento 2, "Convención sin confirmar"): la convención no está sin confirmar: la confirma el propio paper (ver (1)).
- PRUEBA l.117: la estrictez con u_b = u_{b+1} es plausible por la evidencia numérica (16 de 16 casos con F > 0).

## Conclusión
No encontré errores matemáticos. La lectura de (2.1) que adoptó el proyecto es la correcta: el propio paper la usa en §4. Lema 1, Teoremas A, B y C, Lemas 16–17 y el paso de asociación negativa están correctos y verificados exactamente en casos chicos. El riesgo que queda es de novedad, no de corrección: hay que leer Levin–Leu 2013 y 2022.
