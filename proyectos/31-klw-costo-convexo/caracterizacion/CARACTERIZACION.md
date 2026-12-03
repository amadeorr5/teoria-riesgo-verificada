# Proyecto 31 — Caracterización: ¿para qué f convexas hay siempre una JM óptima? (2026-12-03; revisado en `revision_2.md`, y la parte singular en `revision_3.md`)

Notación (la del README del proyecto):
- n ≥ 3 y F_1 = ⋯ = F_n = F.
- f: ℝ → ℝ convexa.
- M_k = {probabilidades sobre los K ⊆ [n] con |K| = k}.
- Problema: min_X max_{|K|=k} E f(S_K) sobre todos los acoplamientos.
- **f es válida para (n, k) en la clase 𝓕** si, para toda F ∈ 𝓕 que sea n-CM, alguna JM alcanza el mínimo.

Usamos 𝓕_U, la clase de las mezclas F = (1/n) Σ_{l=1}^n Unif[x_l − h, x_l + h] (centros x_l ∈ ℝ, con repeticiones permitidas, y h > 0). Si F tiene media μ, una JM cumple S_[n] ≡ nμ.

## Teorema D [D, revisado: `revision_2.md`]

Sean n ≥ 3 y 2 ≤ k ≤ n − 1, y sea f convexa. Escribimos ν = f'' (medida de Radon ≥ 0) y ν = g·Leb + ν_s (descomposición de Lebesgue).

**(D1)** Si f es válida para (n, k) en 𝓕_U, entonces g es constante en casi todo punto. En particular, si además f ∈ C², f es cuadrática.

**(D2)** Si k = n − 1, son equivalentes:
- (i) f es válida para (n, n−1) en 𝓕_U;
- (ii) f es válida para (n, n−1) en toda F n-CM con varianza finita;
- (iii) f(x) = αx² + βx + γ, con α ≥ 0.

En particular, con n = 3 y k = 2 (el contraejemplo mínimo), las únicas f convexas para las que la pregunta 4 tiene respuesta afirmativa para toda F son las cuadráticas.

Comentarios:
- (iii) ⇒ (ii) es el Teorema 4 de Koike–Lin–Wang (arXiv v4; numeración de MOR no chequeada).
- Con k = 1 o k = n, toda f convexa es válida: con k = 1 el objetivo no depende del acoplamiento, y con k = n vale Jensen.
- **Abierto [C]:** con 2 ≤ k ≤ n − 2, el caso ν = c·Leb + ν_s con ν_s ≠ 0 singular, por ejemplo f = x² + (x)₊. Conjetura: también falla, y entonces (i) ⟺ (iii) para todo 2 ≤ k ≤ n − 1. Los contraejemplos exactos con quiebres (exp03, exp05) van en esa dirección, pero no cubren todo (n, k).

### Prueba

**Paso 0 (reducción a acoplamientos intercambiables).** M_k es simétrico. Simetrizar un acoplamiento con una permutación uniforme independiente no aumenta el máximo y conserva las marginales; si el acoplamiento era una JM, sigue siéndolo (Proposición 5 del arXiv v4, `prop:r1-1`). En un acoplamiento intercambiable el máximo sobre K es el promedio. Entonces f es válida en F si y sólo si
  min_{π intercambiable} prom_K E_π f(S_K) = min_{π JM intercambiable} prom_K E_π f(S_K).
Con k = n − 1 toda JM da E f(c − X), porque S_{[n]∖{j}} = c − X_j. Así, la validez es la familia de desigualdades **lineales en f**: prom_K E_π f(S_K) ≥ E_F f(c − X) para todo π intercambiable.

**Paso 1 (puntos de Alexandrov).** Por el teorema de Alexandrov, en casi todo y se cumple f(y + z) = f(y) + f'(y)z + ½ g(y) z² + o(z²) cuando z → 0. Por lo tanto, para W acotada y centrada, E f(y + hW) = f(y) + (h²/2) g(y) E W² + o(h²), con o(h²) uniforme en |W| ≤ C. Si g no es constante en casi todo punto, hay dos puntos de Alexandrov a ≠ b con g(a) ≠ g(b). Abajo se construye, para esos a y b, una F ∈ 𝓕_U y un acoplamiento que le gana a toda JM. Eso prueba (D1).

**Paso 1′ (D2: de (D1) a toda f).** Con k = n − 1, la validez es lineal en f (Paso 0). Como 𝓕_U es cerrada por traslaciones (trasladar F en t traslada S_K en kt), si f es válida también lo es f_ε = ∫ f(· − b) ρ_ε(b) db, con ρ_ε un molificador, por Fubini (soportes compactos).
- f_ε es C^∞, así que por (D1) es cuadrática.
- f = lim f_ε localmente uniforme, así que f es cuadrática.

**Paso 2 (el acoplamiento esférico).** Sea ξ uniforme en S² ⊂ ℝ³. Por Arquímedes, ⟨u, ξ⟩ ~ Unif[−|u|, |u|] para u ∈ ℝ³, y Cov(⟨u, ξ⟩, ⟨v, ξ⟩) = u·v/3.
- Dados vectores unitarios u_1, …, u_n ∈ ℝ² y una permutación uniforme σ independiente de ξ, se define X_i = x_{σ(i)} + h⟨u_{σ(i)}, ξ⟩. Cada X_i tiene ley F.
- Si Σ_l u_l = 0, entonces S_[n] ≡ Σ_l x_l: es una JM, así que F es n-CM.
- El acoplamiento es intercambiable, así que max_{|K|=k} E f(S_K) es el promedio sobre los k-subconjuntos L de cúmulos de E f(s_L + h⟨Σ_{l∈L} u_l, ξ⟩), con s_L = Σ_{l∈L} x_l.

**Paso 3 (toda JM, a segundo orden).** Tomamos dos centros: x_1 = p y x_2 = ⋯ = x_n = p′, con p ≠ p′, y h < |p − p′|/(2n).
- Si una JM toma m puntos del cúmulo en p y n − m del cúmulo en p′, la suma es mp + (n−m)p′ + O(nh), y tiene que ser p + (n−1)p′. Entonces m = 1: toda JM toma exactamente un punto del primer cúmulo y n − 1 del segundo.
- Sean U_1, …, U_n los desplazamientos (en unidades de h) de esos puntos. El punto cerca de p va al lugar 1, y los n − 1 puntos cerca de p′ se asignan a los lugares 2, …, n **en un orden uniforme al azar**, independiente de todo lo demás. Reetiquetar no cambia el objetivo, porque el promedio sobre K es simétrico. (Con un orden fijo la ley de cada U_j podría no ser uniforme; revisión 2, §2.) Así cada U_l ~ Unif[−1, 1] y Σ U_l = 0. En rigor sólo se usa E U_1 = 0, Σ_{j≥2} E U_j = 0, G_11 = 1 y tr G = n.
- La matriz G = 3·Cov(U) tiene diagonal 1, es semidefinida positiva y G1 = 0.
- Para toda JM, max_K ≥ promedio_K, y por el Paso 1 (desarrollo en a y b, todo acotado):
  promedio_K E f(S_K) = A₀ + (h²/6)·(1/C(n,k)) Σ_L g(s_L)(k + 2Σ_{i<j∈L} G_ij) + o(h²),
  con o(h²) uniforme en el acoplamiento. Acá A₀ es el promedio de f(s_L) y el término de primer orden se anula porque E U = 0.
- Con dos centros hay dos tipos de L:
  - si 1 ∈ L, s_L = a := p + (k−1)p′;
  - si 1 ∉ L, s_L = b := kp′.
- Sean A = g(a) y B = g(b). Agrupando, Σ_L g(s_L) Σ_{i<j∈L} G_ij = W_1 R_1 + W_2 R_2, con:
  - W_1 = C(n−2, k−2) A y R_1 = Σ_{j≥2} G_1j;
  - W_2 = C(n−3, k−3) A + C(n−3, k−2) B y R_2 = Σ_{2≤i<j} G_ij.
- En la cara G1 = 0 se cumple R_1 = −1 (fila 1) y R_2 = −(n−2)/2 (porque 1ᵀG1 = 0). Así que **toda JM tiene el mismo término de segundo orden**, el de r = 1 en la función de abajo.

**Paso 4 (un acoplamiento mejor).**
- Sea r ∈ (0, n−1]. Se eligen u_2, …, u_n unitarios en ℝ² con Σ_{j≥2} u_j = w y |w| = r; se puede porque n − 1 ≥ 2. Se toma u_1 = −w/r.
- Entonces R_1 = ⟨u_1, w⟩ = −r y R_2 = (r² − (n−1))/2.
- El término de segundo orden es proporcional a Q(r) = −W_1 r + W_2 (r² − (n−1))/2, y las JM corresponden a r = 1.
- Q es convexa en r (W_2 ≥ 0), con Q′(1) = W_2 − W_1. Por Pascal, W_2 − W_1 = C(n−3, k−2)(B − A). El coeficiente C(n−3, k−2) es > 0 porque 2 ≤ k ≤ n−1.
- Si A ≠ B, entonces Q′(1) ≠ 0 y hay r ∈ (0, n−1] cerca de 1 con Q(r) < Q(1). Para h chico, ese acoplamiento le gana a **toda** JM, por una diferencia del orden de h². (Paso 3: el término de segundo orden de toda JM es Q(1), y el resto o(h²) es uniforme.)
- Las sumas a = p + (k−1)p′ y b = kp′ son arbitrarias con a ≠ b: p′ = b/k y p = a − (k−1)b/k, y p ≠ p′ porque a ≠ b.
- Con a y b puntos de Alexandrov, en todo lo anterior f''(a) y f''(b) se leen como g(a) y g(b). Si g(a) ≠ g(b), f no es válida. □

### Alcance exacto
- (D1) vale para toda f convexa y todo 2 ≤ k ≤ n − 1: la densidad de la parte absolutamente continua de f'' tiene que ser constante.
- (D2), la equivalencia completa con las cuadráticas, vale para k = n − 1 y toda f convexa.
- Con 2 ≤ k ≤ n − 2 falta el caso con parte singular. Ahí la validez no es lineal en f (las JM dan valores distintos), y el promedio por traslaciones no se puede usar.

### Controles numéricos [N]
- `car03_construccion.py` (k = n − 1, polígono regular rotado) y `car04_dos_centros.py` (dos centros, r ∈ {0,6, …, 1,8}).
- Ambos dan valores exactos, por cuadratura a 25–30 dígitos.
- Para n = 3..6, k = 2..n−1, f ∈ {e^x, cosh x, x⁴, x₊³} y h = 0,05 y 0,01, la diferencia (mejor acoplamiento − JM) es negativa y escala como h².
- Con x² es positiva (control).

## Lo que queda abierto
- Con 2 ≤ k ≤ n−2, el caso ν = c·Leb + ν_s con ν_s ≠ 0 [C].
- M = todo 2^[n] y otros M simétricos.
