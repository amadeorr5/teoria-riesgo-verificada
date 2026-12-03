# Revisión 3 — Proyecto 25: paso 10, Teorema 3 (inf con segundo momento), §3.4 (β = 1), §3.6 y la nota

Fecha: 2026-12-03. Revisión del trabajo de Amadeo Rodríguez Ribas (ORCID 0009-0006-9363-9605).

**Qué se revisa.**
- Lo agregado en el commit f9ca0d6: paso 10, §3.3 y §3.4.
- La §3.6 del commit 32cfdb8.
- `nota/main.tex` del commit 7ec2d2f.

Las líneas citadas son las de `PRUEBA.md` y `nota/main.tex` en HEAD (32cfdb8).

**Script.** `experimentos/revision_3.py`, con salida en `experimentos/revision_3_salida.txt` ("RESULTADO: TODO OK", 27 chequeos). Es código propio: no importa `exp05`–`exp08`. Contiene:
- el álgebra en sympy;
- un programa convexo propio (planos de corte con linprog) para el inf y para el sup con β = 1;
- los certificados KKT calculados por cuadratura.

## Resumen

**Todo lo revisado es correcto en lo matemático**, incluida la §3.6, que pasa el Teorema 3(c) a [D] para todo α ≥ 0. Mi programa convexo reproduce las fórmulas del inf en los tres regímenes, en 4 pares con α > 0 y 4 con α = 0. También reproduce el sup de TVaR en 12 casos.

Hay tres precisiones que conviene hacer. La segunda afecta a la nota.

1. **§3.3, l. 255: la frase sobre α = 0 era inexacta.** Decía "Ahí no hay rama mixta y Γ < 0 en parte de (0, y_β)". En realidad, con α = 0 y β > 1 − 1/e hay rama mixta: mi programa lo confirma en (0; 0,9) y (0; 0,99). Γ < 0 sólo en (0, y_β − 1), fuera del rango que usa el certificado. El chequeo `alfa0()` de `exp07` evaluaba Γ en todo (0, y_β), y por eso dio negativo. La §3.6 lo corrige, pero la l. 255 y la nota (l. 166 y l. 177) siguen diciendo que α = 0 está abierto.
2. **§3.4 y nota l. 170: "el Teorema 2 vale tal cual" para β = 1 es demasiado fuerte.** En el régimen 1 (m₂ ≥ 2/(1−α)) fallan dos afirmaciones del Teorema 2:
   - (a): no todo maximizador es g_{c,u} con c < y_α. Cualquier ν sobre [y_α, ∞) con Q ≤ m₂ es maximizador;
   - (c) 1: "con '=' no se alcanza si m₂ > 2e^{κ−1}". Con β = 1, el rayo e^{C}(Y−C)_+ con C = ln(m₂/2) > y_α tiene E X² = m₂ y TVaR = 1/(1−α). El sup se alcanza.

   La propia §3.4 (l. 265 y l. 271) ya lo dice: el sup con "=" coincide con el sup con "≤", y el maximizador sólo-media no es único. Hay que cambiar "tal cual" por "con los regímenes y valores del Teorema 2".
3. **§3.4, l. 267: "el inf de TVaR no se alcanza si m₂ > 2" falla con α = 0.** En ese caso TVaR₀ = E X = 1 para toda ley, así que el inf se alcanza siempre. Es un caso trivial, pero hay que excluirlo (α > 0).

## (1) Paso 10: unicidad de la raíz (l. 199–218) — **correcto**

| Afirmación | Veredicto |
|---|---|
| N = Ecs − Ec − Es + c + s; Den − N = E(2−s)(E−1−c) | **Correcto** (sympy). |
| N(s=2) = E(c−2)+c+2 > 0 y N(s=1) = c+1−E < 0 | **Correcto.** f = E(c−2)+c+2 cumple f(0) = f′(0) = 0 y f″ = ce^c > 0. Hace falta κ > 2, para que c = κ−2 > 0. |
| Den > N > 0 en (κ−2, c₀), así que ū ∈ (0,1) | **Correcto**, porque s < 2 y E − 1 − c > 0. |
| 2η = r′(c)/(θ₀+θ₁) > 0 y Ψ ≤ 0 en [c, ∞) | **Correcto.** Para x ≥ c, e^x h(x) es afín con pendiente θ₀+θ₁. Entonces Ψ es r menos su tangente en c. r es cóncava en [c, y_α] (c ≥ κ−2), y en [y_α, ∞) es no creciente mientras la recta crece. Además κ−1 ≤ y_α porque κ ≤ TVaR_α(Exp) = 1 + y_α. |
| Ψ(0) = 0 ⟺ u = ū(c), para r general | **Correcto** (sympy). Ψ(0)·(θ₀+θ₁) es lineal en u, así que la raíz es única y vale el "⟺". |
| ψ convexa y después cóncava en [0,c], con ψ″(c) = κ−c−2 < 0 | **Correcto.** φ = −λ − 2ηg* es no creciente en [0, y_α). Ψ″ es continua en c, porque (e^{w}(2−w))″ vale 0 en w = 0. Como ψ(c) = ψ′(c) = 0, Ψ″(c) = e^cψ″(c) = r″(c). Los dos casos (cóncava en todo [0,c], o convexa y después cóncava) están bien tratados. |
| Suficiencia con unicidad | **Correcto.** Con η > 0, la igualdad en la cadena obliga a E g² = m₂ y a igualdad en Cauchy–Schwarz, así que g = a·g* con a ≥ 0, y la media da a = 1. |
| "Dos c con el mismo M dan dos maximizadores": ¿es contradicción? | **Sí.** Si u ∈ (0,1), g_{c,u} tiene su único quiebre en c, con salto de pendiente ue^c > 0. Para c ≠ c′, g_{c,ū(c)} ≠ g_{c′,ū(c′)}, y eso contradice la unicidad. Una función continua e inyectiva en un intervalo es estrictamente monótona, y los límites M(κ−2) = 2e^{κ−2} y M(c₀−) = 2 dan el sentido y el rango. |
| "Prueba de (c) 3 que no depende de los pasos 1 a 6" | **Correcto.** Para cada m₂ ∈ (2, 2e^{κ−2}) existe c con M(c) = m₂ por el teorema de valores intermedios, y el certificado da el sup. |
| **Numérico** | En 8 puntos de la rama mixta, en (0,9; 0,99) y (0,95; 0,975), Ψ ≤ 0 en [0, y_β+6], con h por cuadratura. El error de h es ≤ 10⁻¹⁵. |

## (2) Teorema 3: el inf con media y segundo momento (l. 225–260)

**Mi conjetura de la revisión 2 era falsa.** En la revisión 2 (R3) supuse que el inf seguía siendo 0 para β < 1. El Teorema 3(a) muestra que no: W = 0 ⟺ m₂ ≥ 2/(1−β).

### (a) Cuándo W = 0 — **correcto**

- **(⇐)** Un solo rayo e^{C}(y−C)_+ con C = ln(m₂/2) ≥ y_β basta. Tiene RVaR 0 y E X² = 2e^C = m₂. No hace falta mezclar.
- **(⇒)** Correcto.
  - El paso 1, aplicado a una sucesión minimizante, da una g con E g² ≤ m₂ y RVaR(g) = W_≤. La convergencia es uniforme en [y_α, y_β] porque β < 1.
  - RVaR(g) = 0, g continua, g ≥ 0 y no decreciente implican g ≡ 0 en [0, y_β]. Entonces hay un átomo q = 1 − e^{−c_q} ≥ β, con c_q := sup{g = 0} ≥ y_β.
  - Por la falta de memoria, h(y) := g(c_q + y) ∈ 𝒦 con E h = 1/(1−q). La cota E h² ≥ 2(E h)² es la de m₂ ≥ 2 reescalada. Entonces m₂ ≥ (1−q)E h² ≥ 2/(1−q) ≥ 2/(1−β).
- **Algo más fuerte que vale:** W = W_≤. Mezclar g con εe^C(Y−C)_+ (C ≥ y_β) y reescalar la media multiplica RVaR por 1/(1+ε) y lleva E g² a cualquier valor mayor. Lo mismo dice la nota en la l. 93.

### (b) Certificado espejo — **correcto**

- **φ₋.** φ₋ = 1_{(y_α,y_β)}/(β−α) − λ + 2ηg* es no decreciente en [0, c]: el salto en y_α es hacia arriba, y c < y_β. Así ψ₋ es cóncava y después convexa. Correcto.
- **Multiplicador.** 2η = −r′(c)/(θ₀+θ₁) > 0, con r′ = −(1−β)e^c(y_β−c)/(β−α) < 0. Correcto.
- **El quiebre en [y_β−1, y_β).** En [c, ∞), Ψ₋ = r − (tangente en c). Como r″ = −(1−β)e^c(y_β−c−1)/(β−α), r es convexa exactamente en [y_β−1, y_β]. Por eso hace falta c ≥ y_β − 1. Después de y_β, r = 0 ≥ tangente, porque la tangente es ≤ 0 en y_β y decreciente. Correcto.
- **Contacto en 0.** Ψ₋(0) es la misma expresión simbólica que Ψ(0) del sup (sympy). Entonces ū₋ es la fórmula de ū con D₋ = κ − r y D₋′ = (D₋)′ = −r′. Equivale a usar D = r − κ, porque la fórmula es invariante al cambiar el signo de D y D′ a la vez.
  - Sugerencia de redacción: escribir D₋′ = −r′ en forma explícita. Con D₋′ = +r′ la fórmula da otra cosa (sympy).
- **Caso u = 1.** Ψ₋(0) = e^{−c}Γ(c) (sympy), así que el "factor positivo" es e^{−c}. Correcto.
- **Concavo-convexa.** En la parte convexa, ψ₋′ ≤ ψ₋′(c) = 0, así que ψ₋ ≥ 0. En la parte cóncava, ψ₋ ≥ min de los extremos. Correcto, también si t = c.
- **Suficiencia con unicidad.** Correcta, por Cauchy–Schwarz con η > 0.
- **Numérico.** Ψ₋ ≥ −6·10⁻¹⁶ en 6 puntos de cada rama (mixta y u = 1), en los 6 pares, incluidos dos con α = 0.

### (c) Regímenes — **[N] en f9ca0d6, [D] con la §3.6. Numéricamente correctos.**

Mi programa convexo minimiza sobre g = Σν_j(y−c_j)_+ con quiebres cada 0,01, E g = 1 y E g² ≤ m₂. Converge: la cota del LP coincide con el valor factible. En todos los casos la fórmula es ≤ que el valor factible, con brecha de grilla ≤ 7·10⁻⁵. El soporte del óptimo es {0, c} en el régimen mixto, {c} en el régimen u = 1 y un rayo ≥ y_β en el régimen 3, como dice el texto.

| (α, β) | m₂ | régimen | fórmula | programa |
|---|---|---|---|---|
| (0,3; 0,6) | 2,759 | mixto | 0,358956 | 0,358957 |
| (0,3; 0,6) | 4,259 | u = 1 | 0,038601 | 0,038630 |
| (0,3; 0,6) | 7,5 | cero | 0 | 0 |
| (0,5; 0,9) | 6,963 | mixto | 0,610573 | 0,610579 |
| (0,5; 0,9) | 15,963 | u = 1 | 0,054762 | 0,054778 |
| (0,8; 0,95) | 17,042 | mixto | 0,786341 | 0,786341 |
| (0,8; 0,95) | 36,042 | u = 1 | 0,033764 | 0,033799 |
| (0,9; 0,99) | 86,196 | mixto | 1,006092 | 1,006138 |
| (0,9; 0,99) | 185,196 | u = 1 | 0,031218 | 0,031285 |
| (0; 0,5) | 2,2 / 3 | u = 1 (no hay mixto: y_β < 1) | 0,242379 / 0,068477 | 0,242385 / 0,068490 |
| (0; 0,6) | 2,2 / 3 / 3,5 | u = 1 | 0,331281 / 0,155841 / 0,083879 | 0,331283 / 0,155847 / 0,083881 |
| (0; 0,9) | 2,2 / 4,679 | mixto | 0,711292 / 0,464131 | 0,711292 / 0,464131 |
| (0; 0,9) | 13,679 | u = 1 | 0,062491 | 0,062495 |
| (0; 0,99) | 2,2 / 37,788 | mixto | 0,936826 / 0,478511 | 0,936826 / 0,478511 |
| (0; 0,99) | 136,788 | u = 1 | 0,056810 | 0,056815 |

**Fallas de `exp07` con α = 0,02.** Son de resolución de la grilla, como dice la l. 332 de la §3.6. Con brentq, la rama existe en los 5 pares, pero es más angosta que el paso de la grilla de `exp07`:

| β | ancho de la rama | paso de `exp07` |
|---|---|---|
| 0,03 | 7,0·10⁻⁷ | 1,7·10⁻⁶ |
| 0,229 | 3,4·10⁻⁵ | 4,0·10⁻⁵ |

**α = 0** está "abierto" en f9ca0d6, pero las fórmulas con c₁⁻ = (y_β−1)_+ coinciden con el programa (tabla). Ver la precisión 1 del resumen.

## (2′) §3.6: regímenes del inf para todo α ≥ 0 (l. 293–332, commit 32cfdb8) — **correcto**

| Afirmación | Veredicto |
|---|---|
| r = [1 − (1+t)e^{−t}]/ρ y r′ = −te^{−t}/ρ, con t = y_β − c | **Correcto** (sympy, usando b = e^{−y_β}). |
| ρΓ/e^c = F(t) = ρκ − 1 + (1−t)e^{−t} + b·t(2 + y_β − t) | **Correcto** (sympy). |
| F(0) = ρκ > 0 | **Correcto.** |
| F(1) = e^{−y_α}(1 + y_α − e^{y_α}) < 0 si α > 0 | **Correcto** (sympy). Sólo se usa cuando T = 1. |
| En c = y_α: F = ρ(d−2)(e^{y_α} − 1 − y_α), con d = κ − y_α ∈ [0,1] | **Correcto** (sympy). Es < 0 si α > 0, porque y_α ≤ κ ≤ 1 + y_α. |
| Umbral c₁⁻ = y_β − t₁, con t₁ el primer cero de F en (0,T) | **Correcto.** Γ > 0 en (c₁⁻, y_β), y c₁⁻ > max(y_α, y_β−1) si α > 0. Numérico: c₁⁻ calculado con F coincide con el cambio de signo de Γ en 8 pares, a 10⁻⁶. |
| α = 0: F = (1−t)·b·(e^c − 1 − c), así que c₁⁻ = (y_β − 1)_+ | **Correcto** (sympy, usando ρ = 1 − b). Si y_β ≤ 1 no hay régimen mixto. Lo confirma el programa en (0; 0,5) y (0; 0,6). |
| (iii) Régimen 2: c = ln(m₂/2) ≥ c₁⁻ cumple (b)(ii) | **Correcto.** Si c₁⁻ = 0 (α = 0, y_β ≤ 1), m₂ > 2 da c > 0. |
| (iv) Den − N = E·D − D′(2E − 2 − c) para D general, y con D₋ = κ − r, D₋′ = −r′ es Γ | **Correcto** (sympy). Esto también fija la convención de signo de D₋′. |
| En c₁⁻: N₋ = D₋′(E(c−2) + c + 2)/E > 0 | **Correcto** (sympy, con c₁⁻ > 0). |
| N₋ → −κ cuando c → y_β | **Correcto.** r y r′ tienden a 0. Numérico en 8 pares. |
| M₋ inyectiva por la unicidad de (b), y cubre (2, 2e^{c₁⁻}) | **Correcto.** Es el mismo argumento que el paso 10. Las condiciones c > y_α y c ≥ y_β − 1 valen en toda la rama porque c > c₁⁻. |

## (3) §3.4: β = 1 (TVaR) con segundo momento (l. 262–285)

| Afirmación | Veredicto |
|---|---|
| Valores del sup: e^{y_α} si m₂ ≥ 2/(1−α); (m₂/2)(1 + y_α − ln(m₂/2)) en [max(2, 2e^{y_α−1}), 2/(1−α)]; mixto si α > 1 − 1/e y m₂ < 2e^{y_α−1} | **Correcto.** Lo comprobé con mi programa (rayos hasta y_α + 4) en α ∈ {0,5; 0,8; 0,95} y m₂ ∈ {2,5; 4; 8; 30}, cubriendo los tres regímenes. La diferencia es ≤ 8·10⁻⁵, siempre con la fórmula por encima, por la grilla. |
| Sup con "=" igual al sup con "≤" | **Correcto.** TVaR_α ≤ E X/(1−α) = e^{y_α}, así que agregar un rayo lejano (r = e^{y_α}) no baja TVaR. |
| "El Teorema 2 vale tal cual" | **Demasiado fuerte en el régimen 1** (precisión 2 del resumen): fallan (a) y (c) 1. Los valores sí valen. |
| Existencia por integrabilidad uniforme | **Correcto**, porque TVaR es la integral de g e^{−y} sobre [y_α, ∞) y g_n está acotada en L². |
| Paso 4: η = 0 obliga a m₂ ≥ 2/(1−α) | **Correcto.** Para c, d ≥ y_α, e^{−max(c,d)} ≥ e^{−c−d}e^{y_α}. |
| Paso 5(ii) en (y_α, ∞) | **Correcto.** ψ → 0 en ∞, porque R(c) = e^{−c}/(1−α). Un contacto con ψ cóncava a la derecha daría ψ ≡ 0, pero φ → −∞. |
| Pasos 6, 8 y 10 | **Correctos.** c < κ−1 = y_α, r es cóncava en [c, y_α] y constante después, así que queda bajo la tangente creciente. |
| inf TVaR = 1 + y_α, que no se alcanza si m₂ > 2 | **Correcto para α > 0.** El mínimo sólo-media es único (ν = δ₀): r es creciente en [0, y_α] y vale e^{y_α} > 1 + y_α después. Con α = 0 se alcanza siempre (precisión 3). |
| **Comparación con la §4 de la fuente** | **Correcta.** 𝒢₁ es la exponencial demorada en Δ y truncada en T (ec. 4.3 del TeX). 𝒢₂ es la tasa de dos escalones k₁ en [0,T) y k₂ después (ec. 4.4). El Thm 4.4 trata sólo el **sup** de TVaR y usa 𝒢₁. Los Thms 4.5 y 4.6 reducen sup e inf de RVaR a 𝒢₁ ∪ 𝒢₂. Como en DFR, el Thm 4.6 (inf) excluye α = 0. Sugiero decir "para el **sup** de TVaR" en la l. 284 y en la nota (l. 175). |

## (4) `nota/main.tex` — afirmaciones más fuertes que lo demostrado o revisado

| Línea | Problema | Sugerencia |
|---|---|---|
| l. 35 (abstract) | "the supremum has three regimes: it equals e^{κ−1} for m₂ ≥ 2e^{κ−1}" es **falso si κ < 1**: ahí el sup es κ > e^{κ−1}. Además omite el max(2, ·) del régimen 2. | Decir "for κ > 1 …" o "max(κ, e^{κ−1})", y escribir max(2, 2e^{κ−2}) ≤ m₂. |
| l. 35 | "Su, Hu and Zou solved …": la fuente **reduce** a familias de un parámetro, como dice la propia nota en la l. 47. | "reduced … to one-parameter families". |
| l. 42 (recuadro) | "passed two rounds of internal independent review": cada teorema tuvo una revisión (el Teorema 1 la 1 y el Teorema 2 la 2). La Proposición, el Teorema 3, la §3.6 y el Corolario quedan revisados con esta revisión 3. | Actualizar el recuadro. |
| l. 101 | Teorema 2(a) "every maximiser is g_{c,u} … 0 < c < y_α": omite "o g = y" (κ ≤ 1), que PRUEBA sí tiene. Con α = 0, "0 < c < y_α = 0" es vacío. | Agregar "(or g = y when κ ≤ 1)". |
| l. 153, 166, 177 | Teorema 3(c) "numerical, α > 0" y "α = 0 left open": desactualizado. La §3.6 lo demuestra para todo α ≥ 0, y aquí queda revisada. La l. 166 atribuye las fallas a α = 0, pero eso era un artefacto del chequeo de `exp07` (precisión 1). | Pasar (c) a teorema para α ≥ 0 con la prueba de la §3.6, y sacar "α = 0" de los puntos abiertos. |
| l. 152 | "D replaced by D₋ = κ − r": correcto si D′ se lee como (D₋)′ = −r′. | Escribirlo explícitamente. |
| l. 170 | Corolario "Theorem 2 holds verbatim": **falso en el régimen 1** (precisión 2). "The infimum is 1 + y_α, not attained for m₂ > 2": falla con α = 0. | "with the same values and regimes"; "for α > 0". |
| l. 175 | "For TVaR, IFR needs only the delayed family [Thm 4.4]": el Thm 4.4 es sólo para el sup. | "For the TVaR supremum". |
| l. 55 | "the convention of Barlow and Proschan … is the one implicit in [BM1964a]": **no lo verifiqué**, porque no tengo el texto de Barlow–Marshall. | Verificarlo o suavizarlo. |
| l. 180 | La mención a mi programa de la revisión 2 es exacta. | Se puede sumar el de esta revisión (inf y TVaR). |

No encontré afirmaciones de autoría incorrectas. La declaración de uso de IA (l. 182–183) se ajusta a la regla del proyecto.

## Veredicto global

| Parte | Veredicto |
|---|---|
| Paso 10 | Correcto [D]. M es estrictamente decreciente y la raíz del régimen 3 es única. |
| Teorema 3(a) | Correcto [D]. |
| Teorema 3(b) | Correcto [D]. Conviene precisar D₋′ = −r′. |
| Teorema 3(c) | Correcto [D] para todo α ≥ 0 con la §3.6, y confirmado por un programa convexo independiente. Hay que corregir el texto de la l. 255 sobre α = 0. |
| §3.4, valores | Correctos. |
| §3.4, "tal cual" y "no se alcanza" | Deben restringirse: fuera del régimen 1 para "tal cual", y con α > 0 para "no se alcanza". |
| Comparación con la fuente | Correcta. Precisar "sup" de TVaR. |
| Nota | Requiere los ajustes de la tabla (4). El más importante es el abstract con κ < 1. |
