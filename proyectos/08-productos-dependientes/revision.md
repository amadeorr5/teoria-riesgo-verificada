# Revisión independiente: Proyecto 08 (Teoremas 1 y 2), 2026-12-02

**Alcance:** `TEOREMA.md` en c8fdeea.
- Teorema 1, l. 5–27;
- Teorema 2, l. 47–106;
- certificado `experimentos/exp05_certificado_theta_menos1.py`.

**Método:**
- Revisé las pruebas en papel.
- Mi verificación está en `experimentos/revision.py`, sin importar código del autor. Usa:
  - sympy para las identidades;
  - mi propia aritmética de intervalos (mpmath.iv), con bisección adaptativa y enclosures rigurosos de s*, α, β y κ;
  - cuadraturas independientes;
  - un LP propio para los signos;
  - cotas LP inferior y superior para el problema continuo.

  Termina con "TODO OK".
- Además volví a correr `exp05`: la salida es idéntica byte a byte a `exp05_salida.txt`.

**Veredicto global:**
- El Teorema 1 es correcto.
- El Teorema 2 es correcto: M₃ = 0,17902466888046666… con θ = −1.
- La referencia a Wang–Wang es correcta en el fondo, pero hay que precisar la cita (§2.6).
- Mantener la etiqueta [D, N] es honesto: los signos en dos tramos y la ubicación de s* dependen de aritmética de intervalos en Python.

## 1. Teorema 1, marginales de signo (l. 5–27): **correcto**

1. **Reducción (l. 12):** ✓. El producto es Πc_i·(−1)^{|T|}.
2. **Cota inferior (l. 13–15):** ✓.
   - Si |T| es par y |S| impar, |T△S| tiene la paridad de |T| + |S|, que es impar, así que es ≥ 1.
   - E|T△S| = g(S).
3. **A lo sumo un S violado (l. 16):** ✓.
   - |S△S′| es par y ≥ 2.
   - Cada i ∈ S△S′ aporta exactamente 1 a g(S) + g(S′).
4. **Construcción (l. 17–25):** verifiqué cada cuenta.
   - q′ ∈ [0,1]^d.
   - (1−δ)g_{q′}(S′) = g(S′) − δ|S△S′|. Se obtiene desarrollando Σ_{S′}(1−δ−q_i+δ1_S) + Σ_{¬S′}(q_i−δ1_S).
   - g_{q′}(S) = 1.
   - La desigualdad (k−1+δ−δk) − (1−δ) = (k−2)(1−δ) ≥ 0.
   - La mezcla tiene marginales q y P(impar) = δ.
   - El caso δ = 1 da q = 1_S.

   Para m_d el argumento es simétrico, con el politopo impar.
5. **Cita (l. 17; README l. 36):**
   - Jeroslow, R. G. (1975), "On defining sets of vertices of the hypercube by linear inequalities", *Discrete Math.* 11, 119–124, doi:10.1016/0012-365X(75)90003-5. Es la referencia estándar para la descripción del politopo de paridad {x ∈ [0,1]^d : Σ_{i∈S}(1−x_i) + Σ_{i∉S}x_i ≥ 1 para todo |S| impar}. La literatura posterior la atribuye así, por ejemplo arXiv:1803.10561.
   - No pude leer el original, que está tras un muro de pago. La descripción en sí es clásica.
6. **[N]:** mi LP propio sobre los 2^d patrones coincide con la fórmula en 600 casos (d = 2..6, q al azar o en múltiplos de 1/20), tanto para δ_impar como para δ_par. Nunca aparecen dos S impares violados.

## 2. Teorema 2, valor exacto de M₃ con θ = −1 (l. 47–106): **correcto**

### 2.1 Marginales del plan (l. 58–62): **correcto**
- F(x) = (3−x)(1+x)/4 y Q(u) = 1 − 2√(1−u). ✓ (sympy)
- **Patas:** la masa 3s/2 se reparte en 2/3·(3s/2) = s sobre los cuantiles [0, s] (densidad 1) y en 1/3·(3s/2) = s/2 sobre [1−s/2, 1] (densidad 1).
- **Bloque:** cubre los cuantiles [s, 1−s/2], con masa 1 − 3s/2 = F(β) − F(α) (verificado).
- La pareja b(x) = Q(1−F(x)/2) = 1 − √((1+x)(3−x)/2) y su inversa a(y) = 1 − 2√(1−(1−y)²/2) son correctas (sympy).

### 2.2 Potencial φ y empalmes C¹ (l. 64–72): **correcto**
- **Para s genérico:** b(α) = β y a(β) = α, con α = Q(s) y β = Q(1−s/2). De ahí:
  - en α: αb(α) = αβ = −κ/α, porque κ = α²|β| = −α²β;
  - en β: a(β)² = α² = −κ/β.

  Así φ′ es continua y φ es C¹. ✓
- **Extremos:** φ′(−1) = −1 y φ′(1) = 1.
- **Cero de φ′:** b(x₀) = 0 con x₀ = 1−√2, porque h(x₀) = 1. ✓
- **φ′ estrictamente creciente:**
  - en [−1, x₀]: −|x|·b, con |x|b producto de no negativas decrecientes;
  - en el bloque: κ/x² > 0;
  - en [β, 1]: (a²)′ = 2aa′ > 0, porque a < 0 y a′ = −(1−x)/√(1−(1−x)²/2) < 0 para x < 1;
  - en [x₀, α]: por intervalos, ver §2.5.

### 2.3 Todo minimizador es crítico, incluido el borde (l. 76): **correcto**
- g es C¹ en el cubo compacto, así que alcanza su mínimo.
- En x = 1, minimizar exige ∂_x g = φ′(1) − yz = 1 − yz ≤ 0, de donde yz ≥ 1 y por lo tanto yz = 1.
- En x = −1, exige −1 − yz ≥ 0, de donde yz = −1.
- En ambos casos vale φ′(x) = yz. Cada coordenada se trata por separado. ✓

### 2.4 Clasificación de puntos críticos (l. 77–90): **correcta y completa**
- **Una coordenada nula:** φ′(y) = φ′(z) = 0, así que y = z = x₀. Además φ′(0) = a(0)² = x₀². El punto (0, x₀, x₀) está en la pata u = ½ < s*, porque Q(½) = x₀ y b(x₀) = 0. ✓
- **Dos coordenadas nulas:** darían φ′(0) = 0, pero φ′(0) = x₀² ≠ 0. Imposible. El texto no lo dice, pero se sigue de su paso 2.
- **Sin ceros, con ψ = xφ′:**
  - ψ es estrictamente decreciente de 1 a −κ en [−1, α]:
    - en [−1, x₀], x² y b ≥ 0 son decrecientes y b > 0 en [−1, x₀);
    - en [x₀, α], por intervalos.
  - ψ ≡ −κ en el bloque.
  - ψ es estrictamente creciente de −κ a 1 en [β, 1]: por intervalos en [β, 0], e inmediato para x ≥ 0.
  - Por lo tanto ψ^{−1}(−κ) = [α, β], y la superficie S es exactamente el conjunto de soluciones con P = −κ.
- **Con P > −κ:**
  - r = b(l), porque ψ(b(l)) = b(l)·a(b(l))² = b(l)·l² = ψ(l). ✓
  - (l, l, r) son las patas, con l ∈ [−1, α). ✓
  - (l, r, r) exige lr(r−l) = 0. Imposible. ✓
  - (l, l, l) exige b(l) = l, es decir 3l² − 6l − 1 = 0. La raíz l = 1 − 2/√3 ≈ −0,155 queda fuera de [−1, α), lo verifiqué con intervalos. ✓
  - (r, r, r) exige a(r) = ±r. Como a(r) ≤ α < β ≤ r, sólo cabe a(r) = −r, que da 3r² − 2r − 1 = 0, con raíces r ∈ {1, −⅓}. Como −⅓ < β (intervalos), queda sólo (1, 1, 1). ✓
- **Valores:**
  - g tiene gradiente nulo en las patas y en S.
  - S, en coordenadas log, es la intersección de un plano con una caja: conexa.
  - Todas las piezas pasan por las permutaciones de (α, α, β) ∈ S.
  - g(−1, −1, 1) = 0 por la normalización.

  Por lo tanto g = 0 en todas. Además g(1,1,1) = 3φ(1) − 1 = 2(φ(1) − φ(−1)) = 2∫φ′. ✓

Verificado numéricamente:
- g = 0 en 21 puntos de pata y 15 del bloque, con |g| ≤ 6·10⁻³²;
- min g en una grilla 161³ del cubo: 0 (control).

### 2.5 Certificado por intervalos (l. 51, 70, 79–81, 90, 96–104): **correcto**
**Mi verificación (independiente):**
- **s\*:** la primitiva la derivé con sympy (−v²/8 − v/2 + (v²/4 + v/2)log v, con derivada comprobada). En intervalos, E cambia de signo en [0,55243693176628; 0,55243693176629].
- **Enclosures rigurosos:** α ∈ [−0,33800309152665264; −0,33800309152663769], β ∈ [−0,05112980336996439; −0,05112980336995488] y κ ∈ [0,0058413801114306; 0,0058413801114322].
- **Signos, por bisección adaptativa sobre intervalos que contienen los tramos** (usando los enclosures de x₀, α y β). Cotas inferiores certificadas:
  - φ″ > 0 en [x₀, α]: 0,150;
  - −ψ′ > 0 en [x₀, α]: 0,0197;
  - ψ′ > 0 en [β, 0]: 0,0477.

  Como control también certifiqué φ″ > 0 y −ψ′ > 0 en [−0,99, x₀], y φ″ > 0 y ψ′ > 0 en [β, 1) y [0, 1).
- **g(1,1,1) ≥ 1,1309**, con una suma inferior por la izquierda (φ′ es creciente). En cada nodo uso el mínimo de las fórmulas de todos los tramos compatibles con los enclosures.

**Sobre `exp05` (lo volví a correr, salida idéntica):**
- (a) es riguroso: primitiva cerrada en `iv`.
- (b) y (c) usan como extremos los valores puntuales de α y β que da `findroot`, no enclosures. Con márgenes de 0,04–0,16 en las cotas y errores de 10⁻³⁰ eso es inocuo, pero no es estrictamente riguroso. Mi script lo cubre con enclosures.
- (c) multiplica por anchos de subintervalo en punto flotante, con un error del orden de 10⁻⁴⁰. Inocuo.

### 2.6 Wang–Wang (l. 61): **correcto en el fondo; precisar la cita**
Leí la versión de los autores (preprint de mayo de 2011, `math.uwaterloo.ca/~wang/papers/2011Wang-Wang-JMVA.pdf`) de B. Wang y R. Wang, *The complete mixability and convex minimization problems with monotone marginal densities*, JMVA 102(10), 1344–1360.
- **Teorema 2.4 (literal):** "Suppose the probability density function p(x) of a distribution P is decreasing on [0,1], p(x) = 0 elsewhere, and E_P(X) ≥ 1/n. Then P is completely mixable with index n."
- **Corolario 2.9:** con densidad monótona en [a,b] (y 0 fuera):
  - si es creciente y E ≤ b − (b−a)/n,
  - o si es decreciente y E ≥ a + (b−a)/n,

  entonces P es completamente mezclable con todo índice ≥ n.
- **Observación 2.3.1:** junto con la Prop. 2.1(7), la condición es necesaria y suficiente.

Aplicación al bloque:
- L = log|X| tiene densidad ∝ e^l(1+e^l), creciente, en [a, b] = [log|β|, log|α|], y vale 0 fuera.
- La media es exactamente b − (b−a)/3 (verificado con 20 dígitos), que es el borde, incluido por el "≤".
- Por el Corolario 2.9 con n = 3 hay L₁, L₂, L₃ ~ L con L₁ + L₂ + L₃ = 3E[L] = 2 log|α| + log|β| = log κ. Entonces X_i = −e^{L_i} da X₁X₂X₃ = −κ. ✓

**Precisión de la cita:** el Teorema 2.4 en sí es el caso decreciente en [0,1]. El enunciado que da TEOREMA ("iff la media está en [a+(b−a)/3, b−(b−a)/3]") es el Corolario 2.9 más la Observación 2.3, y es equivalente porque una densidad creciente tiene media ≥ (a+b)/2. Sugiero citar "Wang y Wang (2011), Teorema 2.4 y Corolario 2.9". Advertencia: leí el preprint; la numeración de la versión publicada podría diferir. Con esto, la marca "[a verificar]" de l. 61 y l. 104 puede retirarse.

### 2.7 Valores (l. 55, 94, 100–102): **correctos**
- Primal V(s*), por cuadratura propia: 0,17902466888046666168.
- Dual 3Eφ, con mi φ (primitiva exacta en el bloque y normalización 2φ(−1) + φ(1) = 1): idéntico en 20 dígitos.
- Cotas LP para el problema continuo:
  - inferior: plan válido por celdas de cuantil con acoplamiento independiente dentro de cada celda;
  - superior: máximo de xyz en cada caja de celdas, que se alcanza en un vértice porque xyz es multilineal.

| n | cota inferior | cota superior |
|---|---|---|
| 20 | 0,176832 | 0,255433 |
| 30 | 0,178034 | 0,228952 |
| 40 | 0,178463 | 0,215912 |

  El valor del teorema cae siempre entre ambas, y la cota inferior coincide con el LP del autor (0,17683 y 0,17846).

## 3. Observaciones menores
1. **l. 61 y l. 104:** precisar la cita de Wang–Wang (§2.6) y retirar "[a verificar]".
2. **Paso 2 de la prueba:** decir explícitamente que dos coordenadas nulas son imposibles.
3. **`exp05` (b) y (c):** usar enclosures de α y β en lugar de los valores de `findroot`, para que el certificado sea riguroso de punta a punta.
4. **l. 98:** las cotas 0,164, 0,038 y 0,060 dependen de la subdivisión. Las mías, con bisección adaptativa, son 0,150, 0,020 y 0,048. Las dos son positivas.
5. **Comentario de l. 106 ("estructura nueva"):** no lo verifiqué contra la literatura. Es una afirmación de novedad que habría que chequear con `investigacion-frontera` antes de publicarla.

## Veredictos por afirmación

- **Teorema 1:** correcto. La cita de Jeroslow (1975) es la estándar; no leí el original.
- **Marginales del plan del Teorema 2:** correctas.
- **φ es C¹ (empalmes en α y β):** correcto, para s genérico.
- **φ′ creciente, con único cero en x₀:** correcto.
- **Todo minimizador es crítico (borde con φ′(±1) = ±1):** correcto.
- **Clasificación de críticos ((l,l,r), S, (1,1,1)) y exclusión de los demás:** correcta y completa.
- **g = 0 en el soporte del plan, g(1,1,1) > 0, min g = 0:** correcto.
- **Existencia del bloque (Wang–Wang):** correcta. Hay que precisar la cita: Teorema 2.4 más Corolario 2.9.
- **Certificado por intervalos:** reproducido (`exp05`, salida idéntica) y confirmado con código propio y enclosures rigurosos.
- **M₃ = 0,1790246688804666…, y se alcanza:** correcto. La etiqueta [D, N] es adecuada.
