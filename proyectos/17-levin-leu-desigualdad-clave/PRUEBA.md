# Proyecto 17: prueba en papel

Marcas: [D] demostrado, [N] numérico, [C] conjetura. Convención de §Enunciado del README: las poblaciones de K reciben los exponentes nulos.

## 1. Reformulación
Sean m := c − k (con b ≤ m ≤ c − 1), u_j := w_j^r (u_1 ≥ … ≥ u_c ≥ 1) y α_i := a_i/r. Entonces α_1 ≥ … ≥ α_b = 1 ≥ α_{b+1} ≥ … ≥ α_m > 0, y w_j^{a_i} = u_j^{α_i}. Para T ⊂ C con |T| = m:
 P_T := Σ_{ψ: [m] → T biyección} Π_{i ≤ m} u_{ψ(i)}^{α_i}   (permanente de (u_j^{α_i})),   e_b(T) := Σ_{S ⊂ T, |S| = b} u^S.

**Lema 1 [D].** F(a)·b!(m−b)! = L − R, donde
 L := Σ_{T ⊇ B, |T| = m} P_T/e_b(T)  y  R := Σ_{|T| = m} P_T/e_b(C).
*Prueba.*
- Sea π = σ_K τ con τ ∈ ℘_{C∖K}. Para j ∈ K se tiene π(j) = σ_K(j) ∈ Z, así que a_{π(j)} = 0. Además π|_{C∖K} recorre todas las biyecciones C∖K → C∖Z = {1, …, m}.
- Por lo tanto la coclase da P_{C∖K} en el numerador. En el denominador da b!(m−b)!·e_b(C∖K), porque a* asigna r a b de las m posiciones.
- En ℘_C: el numerador es k!·Σ_T P_T y el denominador es b!(c−b)!·e_b(C).
- Por último, C(c−b, k)·k!/(c−b)! = 1/(m−b)!, y K ⊂ C∖B ⟺ T = C∖K ⊇ B. □
`exp01`: coincide con la fuerza bruta sobre (2.1), con error relativo 7·10⁻¹⁵ en 300 casos.

**Observaciones.**
- Σ_T e_b(T) = C(c−b, m−b)·e_b(C). Por lo tanto L es C(c−b, m−b) veces el promedio uniforme de ρ_T := P_T/e_b(T) sobre T ⊇ B, y R es C(c−b, m−b) veces el promedio de ρ_T sobre todos los T, ponderado por e_b(T).
- Si todos los u son iguales, L = R, porque C(c,m)·C(m,b) = C(c,b)·C(c−b, m−b).

## 2. Caso k = c − b
**Teorema A [D].** Si k = c − b (o sea m = b), F(a) > 0 para todo a ≠ a* y todo w no constante.
*Prueba.*
- Con m = b, el único T ⊇ B es B. Sea β = α − 1 ≥ 0; entonces P_T = u^T·Q_T, con Q_T := perm(u_j^{β_i}).
- Por lo tanto L = Q_B y R = Σ_T u^T Q_T / Σ_T u^T, que es un promedio ponderado de los Q_T.
- Q_T es simétrica y creciente en cada u_j (los exponentes son ≥ 0) y B tiene los b mayores u. Entonces Q_T ≤ Q_B, y R ≤ L.
- **Estricta.** a ≠ a* fuerza β_1 > 0, así que Q es estrictamente creciente en cada argumento. Para T = B∖{1} ∪ {c}, con u_1 > u_c, se tiene Q_T < Q_B, y ese T tiene peso positivo. □

## 3. Caso b = 1
**Teorema B [D].** Si b = 1, F(a) > 0 para todo c, todo 1 ≤ k ≤ c − 2 (k = c − 1 fuerza a = a*), todo a ≠ a* y todo w no constante.
*Prueba.*
- **Notación.** Con b = 1, α_1 = 1. Sea Π(V) := perm(u_j^{α_i})_{i=2..m, j∈V} para |V| = m − 1. Π es simétrica y estrictamente creciente en cada u_j, j ∈ V, porque los exponentes son > 0. Por lo tanto Π(V − x + y) ≥ Π(V) si y ∉ V y u_y ≥ u_x.
- **Descomposición.** Separando la posición 1, P_T = Σ_{s∈T} u_s Π(T∖s). Sea φ(T) := Σ_{s∈T} (u_s/u(T)) Π(T∖s), con u(T) := Σ_T u_j. Entonces L = Σ_{T∋1} φ(T), y
 U·R = Σ_{T∋1} u(T) φ(T) + Σ_{T∌1} Σ_{s∈T} u_s Π(T∖s),   U := u(C).
- **Comparación.** En el segundo término sea V = T∖s, de modo que 1 ∉ V, y sea T′ = V ∪ {1}. Entonces φ(T′) es un promedio de Π(T′∖x) sobre x ∈ T′. Para x = 1 vale T′∖1 = V; para x ∈ V, T′∖x = V − x + 1 con u_1 ≥ u_x. Por lo tanto **φ(T′) ≥ Π(V)**.
- **Conteo.** El par (s, V) recorre {V ∌ 1} × {s ∉ V ∪ {1}}, así que
 Σ_{T∌1} Σ_{s∈T} u_s Π(T∖s) ≤ Σ_{T′∋1} (U − u(T′)) φ(T′).
- **Conclusión.** U·R ≤ Σ_{T′∋1} [u(T′) + U − u(T′)] φ(T′) = U·L.
- **Estricta.** Como u_1 > u_c, tomamos V ∌ 1 con c ∈ V (posible porque m − 1 ≥ 1) y algún s ∉ V ∪ {1} (posible porque m ≤ c − 1). Ese término es estricto. □
*Versión como transporte:* la masa u_s/U en (s, V) con 1 ∉ V se reparte a V − x + 1 con probabilidad u_x/u(V ∪ 1). `exp05` (1) confirma que esto reproduce exactamente la medida del lado izquierdo (error 4·10⁻¹⁶).

## 4. El caso general: conjetura de dominancia
Para b ≥ 2 se separa la posición b, que tiene α_b = 1 exactamente:
 P_T = Σ_{(S′, s₀, V) partición de T} u^{S′}u_{s₀}·A′(S′)·Π(V),   |S′| = b − 1, |V| = m − b,
con A′(S′) = perm(u^{β_i})_{i<b} (β = α − 1 ≥ 0) y Π(V) = perm(u^{α_i})_{i>b}. Entonces L − R = Σ_{(S′,V)} [ν_L − ν_R](S′,V)·A′(S′)Π(V), donde
 ν_R(S′,V) = u^{S′}(U − u(S′) − u(V))/e_b(C),   ν_L(S′,V) = Σ_{s₀ ∉ S′∪V, S′∪V∪s₀ ⊇ B} u^{S′}u_{s₀}/e_b(S′∪V∪s₀).
Las dos medidas tienen la misma masa total, C(c−b, m−b). A′Π es no negativa y creciente bajo "mejoras", es decir, cambiar un elemento de S′ o de V por uno de afuera con u mayor.

**Conjetura D [C; N para c ≤ 6].** ν_L domina estocásticamente a ν_R en el orden generado por las mejoras.
- Por Strassen, existe un transporte de ν_R a ν_L que sólo sube. D implica F(a) ≥ 0 para todo b, c, k y a, y con un argumento de estrictez como en §3, F > 0.
- Para b = 1, D es exactamente el transporte del Teorema B.
- `exp06`: PL dual, máx Σ(ν_R − ν_L)y sobre y creciente con 0 ≤ y ≤ 1. Da 0 dentro del error numérico (≤ 10⁻⁹ relativo) para todo c ≤ 6, todo (b, k) y 20 vectores u al azar por caso. Lo mismo vale para el modelo más grueso (S, V) y para el modelo V con α_1 = … = α_b = 1.

**Intentos que no alcanzan [N].**
- Comparar punto a punto en S, g(S) := Σ_{T⊇S} ρ_T ≤ g(B): **falso**. Falla en 46/3000 casos al azar y en 1/659 aun con α_1 = … = α_b = 1 (`exp01`).
- Generalizar el núcleo de b = 1 completando V con D = B∖(S∪V) y resorteando |D| elementos: no reproduce ν_L (error ≈ 10⁻²).
- La biyección natural (S, V) ↔ (S, T′ = B ∪ φ_S(V)) conserva masas, pero no la monotonía punto a punto.

## 5. Evidencia numérica sobre F
- `exp02`: Nelder–Mead sobre (log w, α) para c ≤ 6 y todo (b, k), con 6–12 arranques cada uno. El mínimo de log(L/R) es 0, salvo redondeo (≥ −7·10⁻¹² con log u del orden de 600). El optimizador se va a bordes degenerados (u muy separados o α → a*), donde L/R → 1. No hay contraejemplo.
- `exp07`: 600 casos al azar con c ∈ {7, 8}. El mínimo es −2·10⁻¹⁵ (redondeo, en un caso b = 1 con α ≈ a*, ya cubierto por el Teorema B).

## 6. b = 2: intentos y una reformulación probabilística (intento 2)
**Rutas que fallan [N].**
- *Teorema B primero:* fijar s1 (posición α_1) y aplicar el Teorema B a la posición α_2 = 1 en C∖{s1} da R ≤ I [D]. Pero **I ≤ L falla** en 10 de 400 casos, con defecto relativo de hasta 7·10⁻³ (`exp09`). El primer paso pierde demasiado.
- *Cadena intermedia* M = promedio de ρ_T sobre T ∋ 1 con peso e_2(T)/E_1(T), E_1(T) = u_1(U − u_1) + e_2(T∖1). Vale R ≤ M ≤ L en 300 casos moderados, pero **falla en escalas extremas**: R > M en 15 de 1000 casos y M > L en 13 de 1000 (`exp08`). La regla análoga para b ≥ 3 ni siquiera conserva la masa.
- *Dominancia del intermedio:* la medida que deja el Teorema B no está dominada por ν_L en el orden (S′, V). La violación dual relativa llega a 6·10⁻² en c = 4…6.

**Reformulación del modelo V [D].** Sea S ~ CB_b(u), es decir P(S) ∝ u^S (muestreo condicional de Bernoulli), con α_1 = … = α_b = 1. Entonces
 ν_R(V) = e_b(C∖V)/e_b(C) = P_C(S ∩ V = ∅),   ν_L(V) = Σ_{T ⊇ B∪V, |T| = m} P_T(S ∩ V = ∅),
donde P_T es CB_b(u) restringido a T. La Conjetura D en el modelo V dice: para todo conjunto superior 𝒰 del orden de Gale de los (m−b)-subconjuntos, Σ_{V∈𝒰} ν_L(V) ≥ Σ_{V∈𝒰} ν_R(V).

**Caso |V| = 1 (m = b + 1) [D salvo un lema N].** Con V = {v}, el orden es la recta y basta comparar sumas parciales.
- **(a) v ∉ B [D].** ν_L(v) = P_{B∪v}(v ∉ S) ≤ P_C(v ∉ S) = ν_R(v). CB_b(u) en B∪v es CB_b(u) en C condicionado a S ⊂ B∪v, y condicionar a que se excluyan elementos sólo aumenta las probabilidades de inclusión de los demás (dependencia negativa de las medidas fuertemente Rayleigh; Borcea–Brändén–Liggett 2009, Teorema 4.9: fuertemente Rayleigh ⇒ CNA+, en particular NA en el sentido de la Def. 2.7; CB_b(u) es fuertemente Rayleigh porque su polinomio generador e_b(u_1z_1,…,u_cz_c) es homogéneo y real estable).
- **(b) v ∈ B [N, `exp10`].** P_C(v ∉ S) ≤ Σ_{j∉B} P_{B∪j}(v ∉ S) = y_v·Σ_{j∉B} 1/(y(B) + y_j), con y = 1/u.
  - Vale en 8225 de 8225 casos cuando B son los b mayores u.
  - **Falla** (633 de 8207) si B es arbitrario: hace falta usar el orden.
- Con (a) y (b), y como las masas totales coinciden (c − b), las sumas parciales desde arriba cumplen ν_L ≥ ν_R. Esto da la dominancia en este caso.
- Una inducción en n = c − b, sacando un z ∉ B, reduce (b) a acotar el aumento P(v ∈ S_b) − P(v ∈ S_{b−1}) de CB(u) en C∖z. No está cerrado.

**Estado para b = 2.** Sin prueba. La Conjetura D sigue verificada numéricamente (§4); las rutas "Teorema B + un paso más" no alcanzan tal como están.

## 7. El lema de inclusión y el Teorema C (intento 3)
Notación: y = 1/u, y_x ≤ y_j para x ∈ B y j ∈ N := C∖B, n = |N| = c − b. W = C∖S ~ CB_n(y), es decir P(W) ∝ y^W; v ∉ S ⟺ v ∈ W.

**Lema 16 (inclusión) [D].** Para v ∈ B: P_C(v ∈ W) ≤ Σ_{j∈N} P_{B∪j}(v ∈ W) = y_v Σ_{j∈N} 1/(y(B) + y_j).
*Prueba.* Como P_C(v ∈ W) = y_v e_{n−1}(y_{C∖v})/e_n(y), hay que ver que e_{n−1}(C∖v) ≤ e_n(C)·Σ_{j∈N} 1/(y(B)+y_j).
- **Elección de j.** Para cada W′ ⊂ C∖v con |W′| = n − 1 sea j(W′) el elemento de N∖W′ de mayor y. Ese conjunto tiene k + 1 elementos, con k = |W′ ∩ B|.
- **Paso 1.** Fuera de j(W′), N∖W′ tiene k elementos, cada uno con y ≥ todo y de B. Entonces y(C∖W′) ≥ y(B∖W′) + y(B∩W′) + y_{j(W′)} = y(B) + y_{j(W′)}. Por lo tanto
 y^{W′} ≤ y^{W′}·y(C∖W′)/(y(B) + y_{j(W′)}) = Σ_{z∉W′} y^{W′∪z}/(y(B) + y_{j(W′)}).
- **Paso 2 (reagrupar por W = W′∪z).** Sumando sobre W′:
 e_{n−1}(C∖v) ≤ Σ_{|W|=n} y^W·Σ_{z∈W, v∉W∖z} 1/(y(B) + y_{j(W∖z)}).
- **Paso 3 (cota para cada W).** Basta ver que la suma interior es ≤ Σ_{j∈N} 1/(y(B)+y_j).
  - Si v ∈ W, el único término es z = v, y un solo término de la suma sobre N la acota.
  - Si v ∉ W, sea M = N∖W, con |M| = |W∩B| =: m₀, y sea μ su elemento de mayor y.
    - Para z ∈ W∩N, j(W∖z) es el de mayor y entre M ∪ {z}. Su término es ≤ 1/(y(B)+y_z): se empareja con j = z ∈ W∩N.
    - Para z ∈ W∩B, j(W∖z) = μ. Son m₀ términos iguales a 1/(y(B)+y_μ), y cada uno es ≤ 1/(y(B)+y_j) para el j ∈ M que le corresponde, porque y_j ≤ y_μ.
    - Así los n términos se emparejan inyectivamente con N. □
*Chequeo* (`exp11` (1)): el paso 1 y la cota del paso 3 valen en 43.120 subconjuntos W′ y en todos los W, sin fallas.
*Necesita el orden:* con B arbitrario el lema es falso (`exp10`).

**Lema 17 [D].** Para j ∈ N: P_C(j ∈ W) ≥ P_{B∪j}(j ∈ W). Equivalentemente, la probabilidad de inclusión de j en S ~ CB_b(u) baja al agregar elementos.
*Prueba.* Basta agregar un elemento z por vez.
- P_{D+z}(j∈S) = P(z∉S)·P_D^{(b)}(j∈S) + P(z∈S)·P_D^{(b−1)}(j∈S), donde el superíndice es el tamaño de la muestra.
- Además P^{(b−1)}(j) ≤ P^{(b)}(j). Con D′ = D∖j, eso equivale a e_{b−2}(D′)e_b(D′) ≤ e_{b−1}(D′)², que es la desigualdad de Newton. □

**Teorema C [D].** Si k = c − b − 1 (m = b + 1) y a = (r, …, r, a_{b+1}, 0, …, 0), con b componentes r y 0 < a_{b+1} ≤ r, entonces F(a) ≥ 0, para todo b y todo w.
*Prueba.*
- Con α_1 = … = α_b = 1, L − R = b!·Σ_v [ν_L(v) − ν_R(v)]·u_v^γ, con γ = a_{b+1}/r ∈ (0, 1]. Aquí ν_R(v) = P_C(v ∈ W) y ν_L(v) = Σ_{j∈N, v∈B∪j} P_{B∪j}(v ∈ W) (§6).
- Las masas totales coinciden (son c − b).
- Por el Lema 16, ν_L ≥ ν_R en cada v ∈ B. Por el Lema 17, ν_L ≤ ν_R en cada j ∈ N.
- Entonces las sumas parciales desde el mayor u cumplen Σ_{v≤t}(ν_L − ν_R) ≥ 0 para todo t. Como u_v^γ es decreciente en el índice, la suma de Abel da L − R ≥ 0. □
- **Estricta:** si u_b > u_{b+1}.
  - En t = b, la suma parcial es Σ_{v∈B}(ν_L − ν_R) = Σ_{j∈N}[P_C(j ∈ W) − P_{B∪j}(j ∈ W)].
  - Es > 0 porque n ≥ 2: al agregar un z la caída es estricta, ya que e_{b−1}(D′)² > e_{b−2}(D′)e_b(D′) para reales positivos con |D′| ≥ b. Para b = 1 es directo.
  - Con u_b = u_{b+1} y w no constante: **[N] sólo numérico** (F > 0 en 16 de 16 casos de la revisión); no está demostrado.
- `exp11` (2): F > 0 en 1500 casos al azar.
- **Novedad:** k = c − b − 1 con a_1 = … = a_b = r es, según lo que sabemos, un caso nuevo para odds arbitrarias. No puedo descartar que el paper "equal odds" de 2022 lo cubra; no se pudo leer.

## 8. Hacia |V| ≥ 2 (modelo V)
- **V ⊂ N [D, por dependencia negativa].** CB_p(y) en B∪V es CB_n(y) en C condicionado a W ⊇ N∖V. Entonces ν_L(V) = P_C(V ⊂ W | N∖V ⊂ W) ≤ P_C(V ⊂ W) = ν_R(V), por asociación negativa de las medidas fuertemente Rayleigh (Borcea–Brändén–Liggett, J. Amer. Math. Soc. 22 (2009) 521–567, Teorema 4.9 y Def. 2.7).
- **Patrón de signos [N]** (p = 2, 300 casos): ν_L ≥ ν_R siempre que V ⊂ B; ν_L ≤ ν_R siempre que V ⊂ N; con |V∩B| = 1 los signos se mezclan.
- **Conjetura D′ [C; N].** La dominancia del modelo V ya vale usando sólo los movimientos cruzados V → V − x + y, con x ∈ V∩N e y ∈ B∖V. El PL dual da violación ≤ 3·10⁻¹⁶ en 120 casos con c ≤ 7 y p ≥ 2.
  - Es más fuerte que D en el modelo V, pero el orden es más simple: un producto de retículos booleanos (la parte en B sube y la parte en N baja, con |V| fijo).
  - Siguiente paso natural: un emparejamiento como el del Lema 16, sobre pares (W, V).
- Además, ν_L(V) = Σ_{X⊂N∖V, |X| = |V∩B|} P_C(W = (V∩B) ∪ (N∖X)) / P_C(W ⊇ N∖V∖X), que puede servir para eso.

## 9. Ronda enfocada en D′ (intento 4): una familia de conjuntos superiores, y el estado exacto
Notación de §7–§8: S ~ CB_b(u) en C (fuertemente Rayleigh), W = C∖S, N = C∖B, y para K ⊂ N sea Z = N∖K. En el modelo V (α_1 = … = α_b = 1, |V| = p), T ⊇ B con |T| = b + p equivale a T = B ∪ Y con Y ⊂ N y |Y| = p. Además W_T = (Y∖S_T) ∪ (B∖S_T), que se obtiene de Y por movimientos cruzados.

**Proposición E [D].** Para todo K ⊂ N: Σ_{V ⊂ B∪K} ν_L(V) ≥ Σ_{V ⊂ B∪K} ν_R(V).
*Prueba.*
- **Lado derecho.** |W ∩ (B∪K)| = |K| + |S∩Z|, porque |W∩B| = |S∩N|. Entonces R_K := Σ_{V⊂B∪K} P(V ⊂ W) = E[C(|K| + |S∩Z|, p)].
- **Lado izquierdo.** W_T ⊂ B∪K ⟺ S_T ⊇ Y∩Z. Además CB_b en T es S condicionado a S ⊂ T. Entonces
 L_K = Σ_{Y} P(Y∩Z ⊂ S | S ⊂ B∪Y) = Σ_q Σ_{Q⊂Z, |Q|=q} Σ_{R⊂K, |R|=p−q} P(Q ⊂ S | S ∩ E_{Q,R} = ∅),  con E_{Q,R} = C∖(B∪Q∪R).
- **Asociación negativa.** {Q ⊂ S} es creciente, {S ∩ E = ∅} es decreciente y E es disjunto de Q. Por asociación negativa de las medidas fuertemente Rayleigh (Borcea–Brändén–Liggett 2009, Teorema 4.9: fuertemente Rayleigh ⇒ CNA+, en particular NA en el sentido de la Def. 2.7), P(Q ⊂ S | S∩E = ∅) ≥ P(Q ⊂ S).
- **Conclusión.** L_K ≥ Σ_q C(|K|, p−q)·E[C(|S∩Z|, q)] = E[C(|K| + |S∩Z|, p)] = R_K, por Vandermonde. □
*Chequeo:* `exp12`, 2164 pares (u, K) sin fallas; la identidad de Vandermonde con error 5·10⁻¹⁵.
- Para p = 1, E es exactamente el Lema 17 sumado.
- Con b = 2 y p = 2, si todos los nodos con |V∩B| = 1 tuvieran ν_L ≥ ν_R, los conjuntos superiores relevantes del orden cruzado serían justo los de E y D′ saldría. **No es así:** hay nodos mixtos con ν_L < ν_R (§8).

**Por qué no cierra todavía [estado exacto].**
- D′ (y D) piden la desigualdad para *todos* los conjuntos superiores. E sólo cubre los de la forma {V ⊂ B∪K}, es decir, funciones que dependen únicamente de V∩N y decrecen con la inclusión.
- La pieza que falta es la distribución de la parte en B. Si V = V_N ∪ V_B, el lado izquierdo produce W_T = V_N ∪ (B∖S_T), con B∖S_T bajo la ley condicionada, mientras que el derecho usa V_B ⊂ B∖S bajo la ley global. Para p = 1 eso es exactamente el Lema 16.
- Una reducción "por V_N fijo" **falla**: con q = 0 da ν_L ≤ ν_R (§8), así que la masa tiene que viajar entre distintos V_N. La prueba buscada combina el acople por asociación negativa de E con una versión para conjuntos del Lema 16.
- **Parte β (a_1 > r):** no se atacó en esta ronda.

**Resumen de lo probado para la desigualdad clave:** Teoremas A (k = c − b), B (b = 1) y C (k = c − b − 1, a_1 = … = a_b = r). En el modelo V: dominancia completa para |V| = 1 y la familia E para todo |V|.
