# R26, caso uniforme con h = 1: reducción del score (03/12/2026)

Archivo nuevo. TEOREMA.md queda como está, porque está en revisión. Marco: T(j, n) = min(j + n, K), N ~ Poisson(λ).

## 1. Planteo [D]
- **Recursión.** Por las ecuaciones de corte, π_j ∝ w_j con w_0 = 1 y w_{j+1} = Σ_{d=0}^{j} c_d w_{j−d}, donde c_d = Σ_{k≥d+1} λ^k/k! = e^λ P(N ≥ d+1). Para j ≤ K los w_j no dependen de K, porque T(i,N) > j ⇔ i + N > j cuando j < K.
- **Composiciones.** Sea f(s) = c_{s−1} para s ≥ 1. Entonces w_j = Σ Π_k f(s_k), sumando sobre las composiciones (s_1, …, s_r) de j. Llamamos Q_j a la probabilidad en esas composiciones proporcional a Π_k f(s_k).
- **Derivada de los pesos.** ∂_λ f(s) = f(s − 1), con f(0) = e^λ. Por lo tanto ∂_λ log f(s) = ρ(s) := f(s−1)/f(s).
- **Score.** s_j := ∂_λ log w_j = E_{Q_j}[Σ_k ρ(s_k)].

## 2. Reducción [D, revisada]

Revisada en `revision_2.md` (83836b0): sin errores, con dos observaciones de redacción, incorporadas abajo. La revisión la hizo un agente de IA independiente; el autor revisará todo antes de cualquier envío.

- **ρ crece.** ρ es creciente en s ≥ 1, porque P(N ≥ s), s ≥ 0, es log-cóncava (la pmf de Poisson es log-cóncava). Además ρ(1) = e^λ/(e^λ − 1) > 0.
- **Descomposición.** Sean M_t = #{k : s_k ≥ t}, Δ_1 = ρ(1) y Δ_t = ρ(t) − ρ(t−1) ≥ 0. Entonces Σ_k ρ(s_k) = Σ_{t≥1} Δ_t M_t.
- **Lema.** Si m_t(j) := E_{Q_j}[M_t] = Σ_{s=t}^{j} f(s)(w∗w)_{j−s}/w_j es no decreciente en j para todo t ≥ 1 y todo λ > 0, entonces s_j es no decreciente en j. Eso equivale a decir que w_{j+1}/w_j es creciente en λ: la MLR de π para todo K.
- **Rango de t y de j (observación O1 de la revisión).** Como m_t(j) = 0 si t > j, la desigualdad m_t(j) ≤ m_t(j+1) es trivial para t > j+1, así que alcanza con pedirla para 1 ≤ t ≤ j+1 (para t = j+1 también es trivial, porque el lado izquierdo es 0). Para un K fijo, la MLR sólo usa los cocientes w_{j+1}/w_j con j ≤ K−1, así que alcanza con j ≤ K−1. Esa versión finita es la que se puede verificar en una computadora.
- Identidad útil: m_1(j) = (w∗w)_j/w_j − 1. **Por eso el caso t = 1 es exactamente la pregunta de que (w∗w)_j/w_j sea no decreciente en j** (observación O2), la misma que aparece en §4: t = 1 ya es un problema sobre la convolución de la sucesión de renovación consigo misma.

## 3. Evidencia [N]
- `exp05`: con 60 dígitos, λ ∈ {0,001, …, 20}, j ≤ 45 y todo t, no hay ninguna violación de m_t creciente ni del score.
- `exp06`: con núcleos f log-cóncavos genéricos (racionales exactos) m_t **no** es monótona; falla en los 100 casos. La propiedad depende de la forma de las colas de Poisson. Hay que usar, por ejemplo, f(s) = ∫_0^λ e^{λ−x} x^{s−1}/(s−1)! dx.
- `exp07`: b_{j,n} = n! a_{j,n} es entero y cuenta particiones ordenadas de [n] en bloques B = L ∪ U, con L ≠ ∅ y max L < min U, donde j = Σ|L|. La diagonal b_{n,n} son los números de Fubini. Para n ≤ 26:
  - b es TP2 en (j,n) y log-cóncava en j y en n;
  - g(j,e) = b_{j,j+e} es TP2 en (j,e) y log-cóncava en e, lo que implica TP2 de b;
  - los polinomios b_n(z) **no** tienen raíces reales (n ≥ 3), así que no sirve la vía de entrelazamiento de raíces.
- Inserción del elemento n+1: b_{j,n+1} = Σ_{σ: j(σ)=j} r(σ) + Σ_{σ: j(σ)=j−1} (u_0(σ) + r(σ) + 1). Aquí r es el número de bloques y u_0 el número de bloques con U = ∅. La recursión no cierra sin esas estadísticas, y por eso no se intentó una inyección LGV completa.

## 4. Qué falta
- Probar que m_t(j) es monótona para colas de Poisson. Ni siquiera t = 1 sale directo; por la identidad de §2, t = 1 es lo mismo que (w∗w)_j/w_j creciente: w_j no es log-cóncava ni log-convexa en j (sus cocientes oscilan), así que hay que usar la forma de f.
