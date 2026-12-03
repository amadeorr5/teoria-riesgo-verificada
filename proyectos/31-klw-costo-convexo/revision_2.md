# Revisión independiente, ronda 2 — Proyecto 31, Teorema D (caracterización)

**Fecha:** 2026-12-03.
**Objeto:** commit 10f3724.
- `caracterizacion/CARACTERIZACION.md`, Teorema D (D1, D2).
- `nota/main.tex`, completa.

**Quién:** revisión asistida por IA, hecha por un agente de IA independiente que no participó en la prueba. El trabajo es de Amadeo Rodríguez Ribas (FCE-UBA, ORCID 0009-0006-9363-9605).

**Material propio:** `caracterizacion/revision_2.py` y su salida `caracterizacion/revision_2_salida.txt`. No se modificó ningún archivo existente.

## Veredicto

**Se acepta el Teorema D (D1 y D2).** Rehice la prueba paso por paso y es correcta.

Hay un hueco de redacción en `CARACTERIZACION.md` que `main.tex` ya resuelve: el orden aleatorio de los puntos del segundo cúmulo. Además encontré tres observaciones menores de presentación.

Los números propios (50 dígitos, formas cerradas, sin cuadratura) confirman la brecha de orden h² con la constante exacta que predice la prueba. Con x², la brecha tiene el signo opuesto, como debe.

| # | Punto | Veredicto |
|---|---|---|
| 1 | Acoplamiento esférico: marginal y "JM ⟺ Σu_l = 0" | Correcto |
| 2 | Dos cúmulos: toda JM toma exactamente un punto cerca de p, y el término de segundo orden es igual para toda JM | Correcto para **toda** JM, no sólo las esféricas. Hueco menor en el `.md`, resuelto en `main.tex` |
| 3 | Desarrollo en puntos de Alexandrov, Q(r), Q′(1), signo, validez del acoplamiento, uniformidad del resto | Correcto |
| 4 | (D2): linealidad en f con k = n−1, traslaciones, molificación, paso al límite | Correcto. No hace falta que la clase de las f válidas sea cerrada: el límite es de cuadráticas |
| 5 | F ∈ 𝓕_U es n-CM | Sí, para todo n ≥ 2 y cualesquiera centros |
| 6 | Numérica, n = 3, 4, con e^x, x⁴ y x² | Brecha/h² → predicción exacta. Con x², signo opuesto |
| 7 | `nota/main.tex` | Fiel a lo revisado. Correcciones menores abajo |

## 1. El acoplamiento esférico

**Marginal.** Sea X_i = x_{σ(i)} + h⟨u_{σ(i)}, ξ⟩, con σ uniforme e independiente de ξ, ξ uniforme en S² y u_l ∈ ℝ² ⊂ ℝ³ unitarios. Condicionado a σ(i) = l (probabilidad 1/n), ⟨u_l, ξ⟩ ~ Unif[−1, 1] por Arquímedes, porque σ es independiente de ξ. Entonces X_i ~ (1/n) Σ_l Unif[x_l − h, x_l + h] = F. ✓

**JM ⟺ Σu_l = 0.** S_[n] = Σ_l x_l + h⟨Σ_l u_l, ξ⟩, y la suma de los centros es constante porque σ es una permutación.
- Si w = Σu_l ≠ 0, entonces ⟨w, ξ⟩ ~ Unif[−|w|, |w|] no es constante.
- Por lo tanto es JM si y sólo si w = 0. ✓

La covarianza también es correcta: E⟨u, ξ⟩⟨v, ξ⟩ = uᵀ E[ξξᵀ] v = u·v/3.

## 2. Dos cúmulos: toda JM

**Un solo punto cerca de p.** Sea F = (1/n)Unif[p ± h] + ((n−1)/n)Unif[p′ ± h], con media μ. Toda JM, sea o no esférica, cumple S_[n] = nμ = p + (n−1)p′ casi seguramente.
- Sea m el número aleatorio de coordenadas cerca de p. Entonces (m − 1)(p − p′) = −Σ (desplazamientos), y el lado derecho está acotado por nh en valor absoluto.
- Con h < |p − p′|/(2n) queda m = 1 casi seguramente. ✓ El argumento no usa la forma esférica.

**Hueco de redacción (menor, sólo en `CARACTERIZACION.md`).** El Paso 3 afirma "cada U_l ~ Unif[−1, 1]" sin decir cómo se asignan los n − 1 puntos del segundo cúmulo a los lugares 2, …, n.
- Con un orden determinístico, por ejemplo por índice de coordenada, la ley de cada U_j puede no ser uniforme. La razón es que la coordenada que cae en el cúmulo 1 puede depender de los desplazamientos.
- `main.tex` lo resuelve bien: asigna los puntos en orden uniforme aleatorio. El promedio sobre K es una función simétrica del vector, así que reetiquetar no cambia el objetivo.
- La ley de U_1 y la ley "agrupada" del segundo cúmulo son uniformes porque Σ_i P(X_i cerca de p′) = n − 1 y cada X_i es uniforme dado su cúmulo.
- De hecho alcanza con menos: la prueba sólo usa E U_1 = 0, Σ_{j≥2} E U_j = 0, G_11 = 1 y tr G = n. Esto vale con cualquier orden.
- La parte G del script verifica las identidades R_1 = −G_11 y 2R_2 = −tr G + 2G_11 cuando G1 = 0. Con G_11 = 1 y tr G = n dan R_1 = −1 y R_2 = −(n−2)/2.
- Hay que pasar al `.md` la frase de `main.tex`.

**Agrupamiento.** Lo verifiqué contando, para cada par de lugares, los L que lo contienen:
- Para un par (1, j): hay C(n−2, k−2) subconjuntos L, todos con centro a.
- Para un par (i, j) con i, j ≥ 2: hay C(n−3, k−3) con centro a y C(n−3, k−2) con centro b.

Esto da W_1 y W_2 como en el texto. Los términos diagonales (k por cada L) y A₀ no dependen del acoplamiento. El término de primer orden se anula porque E U_l = 0. Por lo tanto toda JM tiene el mismo término de segundo orden: el de r = 1. ✓

## 3. Desarrollo de segundo orden y el acoplamiento mejor

**Desarrollo y uniformidad del resto.**
- En un punto de Alexandrov y, f(y + z) = f(y) + f′(y)z + ½g(y)z² + ε(z)z², con ε(z) → 0.
- Con |W_L| ≤ k, el resto queda acotado por sup_{|z|≤kh} |ε(z)|·k²h², igual para todo acoplamiento.
- Los centros posibles son sólo a y b, dos puntos fijos. El resto es o(h²) uniforme. ✓
- Que haya a ≠ b de Alexandrov con g(a) ≠ g(b) cuando g no es constante en casi todo punto también está bien: en casi todo punto, la segunda derivada de Alexandrov es la densidad de la parte absolutamente continua de f″, por el teorema de Lebesgue aplicado a f′.

**Validez del acoplamiento.** Se toma u_1 = −w/r y u_2, …, u_n unitarios con suma w, |w| = r.
- Es factible para todo r ∈ [0, n−1] porque n − 1 ≥ 2.
- Por el §1 es un acoplamiento con marginales F, aunque no es JM si r ≠ 1.
- Es intercambiable, así que su máximo sobre K es el promedio.
- R_1 = u_1·w = −r y R_2 = (|w|² − (n−1))/2. ✓
- Los tipos de L (si contienen o no el cúmulo 1) se distribuyen igual que en una JM, así que A₀ coincide.

**Signo.** Se minimiza, así que conviene un Q menor.
- Q′(1) = W_2 − W_1 = C(n−3, k−2)(B − A), por Pascal: C(n−2, k−2) = C(n−3, k−2) + C(n−3, k−3).
- C(n−3, k−2) > 0 exactamente cuando 2 ≤ k ≤ n − 1.
- Si A ≠ B, moverse un poco desde r = 1 en la dirección de −Q′(1) da Q(r) < Q(1).
- r = 1 es interior a (0, n−1]. ✓
- La diferencia de objetivos es (h²/(3C(n,k)))(Q(r) − Q(1)) + o(h²) < 0 para h chico, contra toda JM, porque el máximo de una JM es ≥ su promedio. ✓

**Elección de los centros.** Con p′ = b/k y p = a − (k−1)b/k se obtiene p − p′ = a − b ≠ 0. ✓

**Control con x².** Si A = B, entonces W_1 = W_2 = W y Q(r) − Q(1) = W(r − 1)²/2 ≥ 0. Es consistente con el Teorema 4 de KLW.

## 4. (D2)

**(i) ⇒ (iii).**
- **Linealidad.** Con k = n − 1, S_{[n]∖{j}} = c − X_j, así que toda JM vale E_F f(c − X). La validez en F equivale entonces a las desigualdades prom_K E_π f(S_K) ≥ E_F f(c − X) para π intercambiable (Lema de simetrización). Son lineales en f y se conservan por combinaciones positivas y por integrales. ✓
- **Traslación.** Trasladar F en −t/k convierte f en f(· − t) en todos los términos. En el término de las JM, c′ − X′ = c − X − ((n−1)/k)t = c − X − t, justo porque k = n − 1. Además 𝓕_U es cerrada por traslación y la n-CM se conserva.
- **Molificación.** Por Fubini (F con soporte compacto y f continua), f_ε = f ∗ ρ_ε es válida, convexa y C^∞. Por (D1), f_ε″ es constante, así que f_ε es cuadrática.
- **Límite.** f_ε → f localmente uniforme, y las cuadráticas forman un subespacio de dimensión finita, cerrado. Entonces f es cuadrática, con α ≥ 0 por convexidad. ✓
- **Sobre la pregunta (4).** No se usa que el conjunto de las f válidas sea cerrado por límites. Sólo se usa la cerradura del subespacio de las cuadráticas.

**(iii) ⇒ (ii).** Es el Teorema 4 de KLW, para M_k simétrico y F n-CM con varianza finita. El término βx es constante entre acoplamientos, porque E S_K = kμ.

**(ii) ⇒ (i).** Es inmediato, porque 𝓕_U está dentro de la clase de (ii). ✓

**Comentarios del `.md`.** Con k = 1 el objetivo no depende del acoplamiento, y con k = n vale Jensen: la JM da f(c) ≤ E f(S_[n]). Ambos correctos.

El caso abierto (2 ≤ k ≤ n−2 con parte singular) está bien rotulado [C]: ahí las JM no valen todas lo mismo y la linealidad se pierde.

## 5. ¿F es n-CM?

Sí, para toda elección de centros: basta tomar u_l unitarios en ℝ² con suma 0, por ejemplo los vértices de un n-ágono regular para n ≥ 3. Junto con el §1, eso da una JM. La hipótesis implícita de la pregunta se cumple en toda la clase.

## 6. Numérica propia (`revision_2.py`, parte N)

**Método.** Por Arquímedes, E f(s + h⟨v, ξ⟩) = E f(s + W) con W ~ Unif[−h|v|, h|v|], que tiene forma cerrada:
- e^s · sinh(ρ)/ρ;
- s⁴ + 2s²ρ² + ρ⁴/5;
- s² + ρ²/3.

Los vectores se construyen en mpmath a 50 dígitos; en `car04` eran de doble precisión. Se usa h ∈ {0,1; 0,03; 0,01; 0,003; 0,001}, con h < |a − b|/(2n), y r* = argmin Q.

**Resultados.** La brecha V(r*) − V(1) dividida por h² converge a la predicción exacta h²/(3C(n,k))·(Q(r*) − Q(1)):

| f | a, b | n, k | predicción | h = 0,1 | h = 0,001 |
|---|---|---|---|---|---|
| e^x | 0, 1 | 3, 2 | −0,0603423 | −0,0603240 | −0,0603423 |
| e^x | 0, 1 | 4, 2 | −0,0301711 | −0,0302446 | −0,0301712 |
| e^x | 0, 1 | 4, 3 | −0,0330853 | −0,0330628 | −0,0330853 |
| x⁴ | 1, 2 | 3, 2 | −1,5 | −1,49791 | −1,4999998 |
| x⁴ | 1, 2 | 4, 2 | −0,75 | −0,74914 | −0,7499999 |
| x⁴ | 1, 2 | 4, 3 | −0,9 | −0,89771 | −0,8999998 |
| x² | 0, 1 | 3, 2 / 4, 2 / 4, 3 | +0,01 / +0,005 / +0,015 | igual, exacto | igual, exacto |

**Comparación contra toda JM.**
- Con k = n − 1 (n = 3, k = 2 y n = 4, k = 3), toda JM vale exactamente E_F f(c − X). Verifiqué que V(1) − E_F f(c − X) = 0 a 50 dígitos, así que la brecha es contra **todas** las JM, a todo h, no sólo a segundo orden.
- Con n = 4, k = 2, las JM no valen todas lo mismo. La comparación numérica es sólo contra la JM esférica (r = 1); la comparación contra toda JM viene de la teoría, a segundo orden (§2).

**Control x².** La brecha es positiva y exactamente igual a h²W(r − 1)²/(6C(n,k)), sin resto, como debe ser.

## 7. `nota/main.tex`

Fiel a lo revisado en `revision.md` (secciones 2–3) y aquí (sección 4).
- Lema de simetrización: correcto.
- Prueba de la primera fila, con dual φ = (−2/9, 0, 4/9): correcta.
- Tabla: idéntica a la reproducida en la ronda 1.
- Proposición 5 de KLW: bien citada.
- La prueba de la Proposición `prop:n3` dice "22 vértices", lo cual coincide con `exp01_salida.txt` (22 vértices, 18 leyes de S_k), y enumera vectores g_v consistentes con `exp02_salida.txt`. Su único vector con un componente negativo es (1/9, −1/9, 1/9) = w* − JM, lo que coincide con mi cálculo (d₁ + d₃ − d₂)/9.
- La prueba del Teorema `thm:char` sigue la del `.md`, con el orden aleatorio ya agregado.

**Correcciones pedidas.**
1. **Rótulos** (al aplicar esta revisión):
   - El recuadro dice "Section 4 has not been reviewed", y el abstract termina con "The characterisation is not yet independently checked". Hay que pasarlos a "reviewed (revision_2.md)".
   - La frase "All results in this section are [proved on paper; not yet reviewed]" tiene que decir "reviewed".
   - La Conjetura sigue como conjetura.
2. **Remark `(a)` de §4** (menor). Dice que los valores numéricos son "negative and of order h²". Hay que precisar contra qué: con k = n − 1 es contra todas las JM, a todo h; con k ≤ n − 2, contra la JM esférica, y la comparación con toda JM es a segundo orden. También conviene mencionar que `car04` usa vectores en doble precisión: las "25–30 cifras" se refieren a la cuadratura.
3. **`CARACTERIZACION.md`, Paso 3** (menor). Agregar el orden uniforme aleatorio de los lugares 2..n (§2 arriba), como en `main.tex`.
4. **`README.md`** (menor). Dice "De los 18 vértices"; son 22 vértices (18 leyes distintas de S_k y 20 desigualdades distintas). `main.tex` ya dice 22.
5. **Opcional.** En (D2), decir explícitamente que la invariancia por traslación usa k = n − 1, porque c′ − X′ = c − X − t. `main.tex` sólo dice "translating F by t translates S_K by kt", y falta el término de las JM.
