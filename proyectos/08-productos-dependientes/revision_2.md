# Revisión independiente, segunda ronda (Proyecto 08): Teorema 3 y Corolario 4

Texto revisado: `TEOREMA.md` en el commit `eec7841` ("umbral certificado theta_c"). Las líneas citadas son de esa versión: Teorema 3 en l.122–175 y Corolario 4 en l.177–206. El archivo no cambió después de ese commit.
Script: `experimentos/revision_2.py`. No importa código del autor; usa su propia Q en forma estable y su propia primitiva, verificada con sympy. Termina en `TODO OK`. La salida está resumida abajo.

## Resumen de veredictos

| Afirmación | Líneas | Veredicto |
|---|---|---|
| (C) θ ≥ −1/3 ⇒ M₃ = 1/4 | 126–128 | **Correcto [D].** |
| (B) −2/3 ≤ θ ≤ −1/3, fórmula del valor | 131–141 | **Correcto [D].** Hay que agregar una frase sobre los mínimos en el borde del cubo (ver B.4). |
| (A) θ ∈ [−1, θ_c], forma del Teorema 2 | 143–158 | **Correcto [D, N].** θ_c = −0,66686 está certificado por mi código. `exp07` por sí solo llega a −0,6668652, no a −0,66686 (ver A.1). |
| La franja (θ_c, −2/3) queda como [N] | 158 | **Correcto,** está rotulada [N]. Con la Q estable la franja se achica a (−2/3−10⁻⁷, −2/3) (ver A.1). |
| Continuidad en −2/3 y en −1/3 | 160–162 | **Correcto.** |
| Valores de la tabla LP | 166–171 | **Correctos** (−0,9 y −0,5 recalculados). |
| Simetría m₃(θ) = −M₃(−θ) | 124, 175 | **Correcto.** |
| Corolario 4 (enunciado y prueba) | 178–188 | **Correcto [D].** Falta decir que el supremo se alcanza (paso 2). Sobre todo: el resultado **ya está, esencialmente, en Blier-Wong y Chen (arXiv:2604.22667), Teorema 1 y Ejemplo 1, ec. (24)**, y el texto no lo dice (ver §3). |
| arXiv:2303.17266, "[a verificar]" | 129 | **Verificado.** Cubre el caso simétrico θ = 0 (Teorema 3.1 y Corolario 3.1) y nada más del Teorema 3 ni del Corolario 4 (ver §3). |

## 1. Teorema 3

### (C) θ ≥ −1/3 (l.126–128). Correcto.
- |X| es uniforme en [0,1], porque f(w)+f(−w) = 1. Entonces E|X|³ = 1/4, y Hölder (3,3,3) da la cota.
- Construcción: W uniforme común y signos con paridad par en cada nivel, con q(w) = f(−w) = (1−θw)/2.
- Con d = 3 y q idénticas, las desigualdades de Jeroslow son dos:
  - g({i}) = 1+q ≥ 1, que vale siempre;
  - g({1,2,3}) = 3(1−q) ≥ 1, es decir, q ≤ 2/3.
- Entonces la condición es q(w) ≤ 2/3 para todo w ∈ [0,1], que equivale a θ ≥ −1/3. Coincide con l.128.
- El script lo confirma en la sección C con una grilla en w y en el caso identidad.

### (B) −2/3 ≤ θ ≤ −1/3 (l.131–141). Correcto; es una prueba analítica completa.

**B.1 Plan y masas.**
- La pata (Q(u),Q(u),Q(1−u/2)) con peso 3/2·du en [0,s], repartido en tres permutaciones, deja:
  - masa exactamente f en [−1,−β], por las dos coordenadas "l";
  - masa s/2 en [Q(1−s/2),1], por la coordenada "r".
- Que el bloque sea [−β,β] exige Q(1−s/2) = β, es decir b(−β) = β, que equivale a 2F(β)+F(−β) = 2.
- Verifiqué con sympy que 4(2F(r)+F(−r)−2) = 3θr²+2r−(2+3θ), con raíces 1 y 2/(3|θ|)−1 (l.133).
- β ∈ [0,1] exactamente cuando θ ∈ [−2/3,−1/3].
- La masa del bloque es 1−3s/2 = F(β)−F(−β), consistente.

**B.2 Paridad en el bloque.**
- q(w) = (1+|θ|w)/2 ≤ (1+|θ|β)/2 = (5/3−|θ|)/2 ≤ 2/3, que equivale a |θ| ≥ 1/3. Lo verifiqué con sympy (l.132).
- El aporte del bloque es ∫₀^β w³ dw = β⁴/4, también verificado con sympy.

**B.3 Dual y ψ (l.134–139).**
- φ′ es continua en ±β: b(−β) = β y a(β) = −β, ambas con error < 10⁻³⁰ numéricamente.
- ψ = xφ′ vale x²b(x) en [−1,−β], |x|³ en el bloque y x·a(x)² en [β,1].
  - En [−1,−β], x² y b son positivas y decrecientes.
  - En [β,1], |a| es creciente.
- La monotonía de ψ es entonces cualitativa y correcta. Además ψ(±1) = 1, así que para cada P ∈ (0,1] hay un único l y un único r.
- En un punto crítico se cumple ψ(xᵢ) = P para todo i.
  - Los tipos (l,r,r) y (l,l,l) dan P < 0, y se descartan trivialmente.
  - El tipo (l,l,r) cae en una pata (si l ≤ −β, entonces r = b(l), y la tercera ecuación vale porque a = b⁻¹) o en (−w,−w,w) del bloque.
  - El tipo (r,r,r) en el tramo R lleva a a(r) = −r, que es la misma cuadrática, con raíces β y 1.
- **Todo correcto.**

**B.4 Falta un detalle: el borde del cubo.**
- La clasificación cubre los puntos críticos interiores. El mínimo de g en [−1,1]³ también puede estar en el borde. Ni la l.135 ni el Teorema 2 lo mencionan: busqué "borde", "esquina" y "KKT" sin resultados.
- Se cierra en dos líneas con KKT:
  - en una cara xᵢ = 1, un mínimo exige ∂ᵢg = φ′(1) − x_j x_k = 1 − x_j x_k ≤ 0, de donde x_j x_k = 1;
  - en una cara xᵢ = −1, un mínimo exige ∂ᵢg = φ′(−1) − x_j x_k = −1 − x_j x_k ≥ 0, de donde x_j x_k = −1.
- Así solo quedan las esquinas (1,1,1), (1,−1,−1) y sus permutaciones. Las segundas son extremos de patas, con g = 0, y la primera se trata en l.140.
- φ′(±1) = ±1 vale en los tres regímenes (φ′(−1) = −b(−1) = −Q(1) = −1 y φ′(1) = a(1)² = Q(0)² = 1), así que el mismo párrafo sirve para A y para el Teorema 2. **Sugiero agregarlo.**

**B.5 El punto (1,1,1) (l.140).**
- d/dt g(t,t,t) = 3(a(t)²−t²) tiene el signo de −(a(t)+t).
- a(t)+t < 0 equivale a 2F(t)+F(−t) > 2, que equivale a que la cuadrática sea > 0. Con θ < 0, eso vale estrictamente entre β y 1. **Correcto.**

**B.6 Controles numéricos.** Para θ = −0,6, −0,5 y −0,4:
- primal V = 3Eφ hasta 3·10⁻¹¹ (error de la cuadratura anidada);
- min g en una grilla 121³ ≥ −3·10⁻¹⁷;
- V(−0,5) = 0,249061800651, que coincide con la l.169;
- la cota LP inferior de un plan válido con n = 36 es 0,248415 ≤ V.

### (A) −1 ≤ θ ≤ θ_c (l.143–158)

**A.1 Certificación por intervalos.** Reejecución de `exp07` en 5 min 45 s:
- certifica [−1, −0,666865234375] y se detiene en una caja de ψ_R′ cerca de x ≈ −4,9·10⁻⁵, igual que `exp07_salida.txt`;
- la caja donde se detiene empieza en −0,6668652, que es *menor* que θ_c = −0,66686;
- por lo tanto `exp07` deja sin cubrir (−0,6668652, −0,66686), de ancho 5,2·10⁻⁶. El redondeo de l.143 y l.158 va hacia el lado no certificado: con `exp07` solo, debería decir θ_c = −0,66687.

**Mi código** (`revision_2.py`, sección A1) es independiente:
- usa Q(u) = −(2−θ−4u)/(1+√(1−θ(2−θ−4u))), sin la cancelación de (−1+√…)/θ;
- para cada caja de θ verifica:
  - el corchete de s* con E > 0 > E en subcajas de θ (Bolzano para cada θ), 1+θ/2 < s_lo y s_hi < 2/3;
  - β < 0;
  - φ″ > 0 y ψ_L′ < 0 en [x₀_lo, α_hi];
  - ψ_R′ > 0 en [β_lo, 0].
- **Resultado: certifica [−1, −0,66686] completo (155 cajas).** Con esto el θ_c del texto queda bien certificado. Sugiero que `exp07` use la Q estable o que el texto diga −0,66687.
- **Con la opción `--extender`** (sección A1b, dps 40, cajas de θ de hasta 10⁻⁵), el mismo código certifica también **[−0,66686, −2/3 − 10⁻⁷]**, en 115 cajas. La franja [N] se reduce así de ~2·10⁻⁴ a **(−2/3 − 10⁻⁷, −2/3)**. Lo que trababa a `exp07` era la cancelación en (−1+√…)/θ, no un problema de fondo.

Revisé la lógica de `exp07` y es sólida:
- α_hi = Q(s_hi) ≥ α, β_lo = Q(1−s_hi/2) ≤ β y x₀_lo ≤ x₀, así que los intervalos chequeados contienen a los verdaderos;
- recortar el discriminante a [0, ·] es legítimo, porque 1−θ(2−θ−4u) es lineal en u y vale (1∓θ)² en u = 0 y en u = 1;
- `exp07` no chequea s_hi < 2/3; no hace falta en la práctica, porque si no se cumple, E explota y la caja falla.

**A.2 La franja (θ_c, −2/3) (l.158).** Rotulada [N], correcto.
- Con alta precisión, ψ_R′ alcanza su mínimo en x = β y min ψ_R′/α² → 0,5337 (estable de −0,7 a −0,666667).
- El cociente α/β → 8,577.
- O sea que la positividad no se degrada en escala relativa; solo se vuelve chica en valor absoluto, del orden de α².
- Un chequeo escalado (dividir ψ_R′ por α², o reparametrizar x = βξ) cerraría la franja.
- Sin reescalar, pero con la Q estable, la certificación llega hasta −2/3 − 10⁻⁷ (A.1). Para cerrar del todo el último 10⁻⁷ sigue haciendo falta un argumento asintótico o escalado; hasta entonces, esa franja sigue siendo [N].

**A.3 Pasos cualitativos (l.147–155).** Todos correctos:
- (l,l,l): b(l) ≥ β > α ≥ l.
- (r,r,r): la otra raíz 2/(3|θ|)−1 es < 0 exactamente cuando θ < −2/3, y a < 0 en [0,1].
- x₀ = Q(1+θ/2) = a(0), porque 2−2F(0) = 1+θ/2.
- La densidad de log|X| en el bloque es e^y·(1+|θ|e^y)/2, creciente.
  - **Un detalle que falta:** la mezclabilidad completa (Wang–Wang, Cor. 2.9) también pide la condición de media, μ ≤ B − (B−A)/3 sobre [A,B] = [log|β|, log|α|]. Esa condición vale con igualdad, porque E(s*) = 0 dice exactamente 3μ = 2log|α| + log|β| = 2B + A. Conviene decirlo en una línea, como en mi primera revisión del Teorema 2.
- g(1,1,1) > 0 por la diagonal:
  - c′ = −κ^{1/3} ∈ [α,β], porque κ = α²|β| y |β| < |α|;
  - g = 0 en toda la superficie xyz = −κ del bloque, porque φ = −κ log|x| + C;
  - los tres tramos de derivada son correctos: −3(κ+t³)/t > 0 en (c′,β]; en [β,0], |a| ≥ |α| > |t| porque a decrece de α a x₀; en (0,1), la cuadrática.
  - Es un buen reemplazo de la suma inferior (c) de `exp05`.
- "Bloque sii θ < −2/3" (l.158): 1+θ/2 < 2/3 equivale a θ < −2/3. Correcto.

### Continuidad (l.160–162). Correcta.
- En θ = −1/3, (B) da β = 1, s = F(−1) = 0 y V = 1/4, igual que (C).
- En θ = −2/3, (B) da β = 0 y s = F(0) = 2/3: tres patas puras, V = 0,2401425797. (A) con θ = −0,6666667 da 0,2401425766; la diferencia de 3·10⁻⁹ es O(Δθ).
- Tabla l.168: (A) en −0,9 da 0,20413455, y la cota LP inferior es 0,203413 ≤ ese valor.

## 2. Corolario 4 (l.177–188)

- **Paso 1.** Correcto.
- **Paso 2, igualdad en Hölder.** Correcto.
  - Con tres factores, Hölder sale de la desigualdad AM-GM ∏aᵢ^{1/3} ≤ Σaᵢ/3 aplicada a aᵢ = Wᵢ³/E Wᵢ³. Hay igualdad si y solo si los Wᵢ³/EWᵢ³ coinciden casi seguro.
  - Con la misma ley, eso da W₁ = W₂ = W₃.
  - Además E[X₁X₂X₃] = E|X₁X₂X₃| exige X₁X₂X₃ ≥ 0 casi seguro.
  - **Falta decir que el supremo se alcanza,** para el "solo si". Es inmediato: los acoplamientos con marginales fijas forman un conjunto débilmente compacto y xyz es continua y acotada.
- **Paso 3.** Correcto. La ley condicional del signo de Xᵢ dado |Xᵢ| = w la fija la marginal: q_i = f_i(−w)/(f_i(w)+f_i(−w)) = f_i(−w).
  - La condición es para casi todo w. Como el politopo es cerrado y q es continua, equivale a la condición para todo w. Conviene decirlo.
- **Paso 4.** Correcto.
  - g_{q(w)}(S) = Σ_{i∈S}(1−qᵢ) + Σ_{i∉S}qᵢ es afín en w y vale 3/2 en w = 0. Por convexidad, alcanza con w = 1.
  - Las cuentas para S = {1,2,3} y S = {i} dan exactamente las cuatro desigualdades.
  - Verificado en el script (sección C) con 4000 vectores θ al azar contra una grilla de 101 valores de w, sin discrepancias.
  - La versión para m₃ (l.180) sale de θ ↦ −θ. Correcta.
- **Casos particulares** (l.191–194). Correctos.
  - θ idénticas da θ ≥ −1/3.
  - Los dos ejemplos violan la condición, como también dice Blier-Wong–Chen en su §7.2.
  - Nota: (0,99; 0,98; 0,97) sí cumple la condición, y Blier-Wong–Chen informan que ahí la cota superior es exacta. Es consistente.

## 3. Literatura

**arXiv:2303.17266** (Bernard, Chen, Rüschendorf, Vanduffel, *Coskewness under dependence uncertainty*, 2023):
- El Teorema 3.1 da, para Fᵢ simétricas con media cero, M = E∏Gᵢ⁻¹(U) con módulos comonótonos y paridad par, con construcción explícita (3.3) para d impar.
- El Corolario 3.1 lo aplica a uniformes en [−√3,√3]. Reescalado a [−1,1] con d = 3, da 1/4.
- **Cubre entonces exactamente el caso θ = 0 de (C),** y el "[a verificar]" de l.129 se puede cerrar citando el Teorema 3.1 y el Corolario 3.1.
- **No contiene** (C) con θ ≠ 0, ni (B), ni (A), ni el Corolario 4.
  - Su Proposición 3.3 trata uniformes no centradas, otra familia.
  - Su Proposición 3.2 da para dominios no positivos la cota −exp(E Σ ln|Yᵢ|), sharp bajo mezclabilidad. Es el mismo mecanismo que el bloque negativo log-mezclable de (A) y del Teorema 2, y convendría citarla allí como antecedente de la idea.

**arXiv:2604.22667** (Blier-Wong y Chen, el paper del proyecto) contiene esencialmente el Corolario 4:
- Su Teorema 1 dice que la cota universal se alcanza si y solo si p_u está en el politopo par para casi todo u, con marginales absolutamente continuas.
- Su Ejemplo 1 usa exactamente las densidades (1+θᵢx)/2 y observa que |Xᵢ| es uniforme y que pᵢ(y) = (1+θᵢy)/2. Además dice que "all parity constraints are tightest at y = 1".
- Su ec. (24) da la condición para que *ambas* cotas se alcancen: |Σθ| ≤ 1 y |θᵢ+θⱼ−θₖ| ≤ 1, lo que equivale a Σ|θᵢ| ≤ 1.
- La condición del Corolario 4 es la mitad "superior" de (24), obtenida con el mismo argumento.
- Lo único que el corolario agrega es enunciar por separado la condición para M₃ y la condición para m₃. El paper la usa implícitamente en su §7.2, al decir cuál de las dos cotas es exacta en cada contraejemplo.
- **Recomendación:**
  - presentar el Corolario 4 como "especialización del Teorema 1 y el Ejemplo 1 de Blier-Wong–Chen", no como resultado nuevo;
  - lo mismo para (C) del Teorema 3;
  - en el README, la l.9 ya cita los Teoremas 1–2, pero TEOREMA.md l.177–206 no menciona el Ejemplo 1.
- Lo nuevo del Teorema 3 son (A), cuando θ ≠ −1 y fuera del Teorema 2, y (B): el régimen intermedio con bloque simétrico y valor cerrado. No los encontré en ninguno de los dos papers.

## 4. Correcciones sugeridas (no editadas)

1. l.143 y l.158: o bien θ_c = −0,66687 con `exp07` tal cual, o bien pasar `exp07` a la Q estable. Con la Q estable se certifica hasta θ = −2/3 − 10⁻⁷ (`revision_2.py --extender`), y la franja [N] queda de ancho 10⁻⁷.
2. l.135: agregar el argumento KKT del borde (B.4). Vale para A, B y el Teorema 2.
3. l.151: agregar que la condición de media de Wang–Wang vale con igualdad por E(s*) = 0.
4. l.184: agregar que el supremo se alcanza (compacidad). En l.185, pasar de "casi todo w" a "todo w" por continuidad.
5. l.129: reemplazar "[a verificar]" por la cita del Teorema 3.1 y el Corolario 3.1 de arXiv:2303.17266.
6. l.177 y siguientes: atribuir el Corolario 4 y (C) al Teorema 1 y el Ejemplo 1, ec. (24), de arXiv:2604.22667.

## Salida de `revision_2.py` (resumen)
```
OK  primitiva, F_θ, Q estable (sympy)
OK  régimen A certificado con código propio en [-1, -0.66686] (155 cajas)
OK  (--extender, corrida aparte) [-0.66686, -0.666666766667] (115 cajas)
    A2: min ψ_R'/α² ≈ 0.5337 y α/β ≈ 8.577 hasta θ = -0.666667
OK  cuadrática de β, q(β) <= 2/3, aporte β⁴/4 (sympy)
OK  θ = -0.6/-0.5/-0.4: V = 3Eφ (≤ 4e-11), min g grilla ≥ -3e-17, continuidad de φ'
OK  continuidad en -1/3 y -2/3; valores -0.9 y -0.5; cotas LP inferiores
OK  Corolario 4: condición en w=1 = factibilidad par en toda la grilla (4000 θ)
RESULTADO: TODO OK
```
