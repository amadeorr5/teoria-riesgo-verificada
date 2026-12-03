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
