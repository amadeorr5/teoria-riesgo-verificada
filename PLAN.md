# Plan: Teoría del riesgo verificada

Biblioteca en Lean 4 + Mathlib con el modelo colectivo de riesgo, construida por etapas.
Cada etapa termina en algo entregable por separado: un PR a Mathlib o a actlib, o una nota técnica.
Además, cada avance se comparte en LinkedIn y el código se publica en GitHub.

Autor: Amadeo. Plan armado el 30/11/2026. **Es una ruta, no un contrato: puede cambiar en cualquier momento.** Cada cambio se anota en la bitácora con su motivo.

---

## Cómo trabajar con este plan (instrucciones para Claude Code)

1. **Al empezar cada sesión, leé este archivo, la bitácora del día más reciente (`bitacora/`) y la `BITACORA.md` del proyecto en curso (`proyectos/NN-*/BITACORA.md`).** Tomá la primera tarea sin tildar de la etapa en curso.
2. **Usá las habilidades en este orden, según la tarea:**
   - `investigacion-frontera`: antes de arrancar cualquier etapa, para el chequeo de novedad. Si pasó más de un mes desde el último barrido de esa etapa, repetilo.
   - `extraccion-de-datos` y `limpieza-de-datos`: solo en las tareas con datos.
   - `lean-formalizacion`: para todo lo que sea Lean.
   - `redaccion-de-papers`: para notas, descripciones de PR y papers.
3. **Puntos de control obligatorios.** Pará y mostrale a Amadeo:
   - los enunciados en LaTeX al lado de los de Lean, antes de demostrar nada;
   - cualquier cambio de enunciado o hipótesis que aparezca mientras demostrás;
   - el texto de un PR, de una nota, de un post de LinkedIn o de un push público antes de publicar o enviar nada.
4. **Al terminar una tarea:** tildala acá, anotá en la bitácora qué salió, qué falló y por qué, y commiteá.
5. **Definición de "terminado" para cualquier teorema:** compila sin `sorry`, y `#print axioms` muestra solo `propext`, `Classical.choice` y `Quot.sound`.
6. **Al final de cada etapa:**
   - decile a Amadeo en pocas líneas qué le cambiarías a cada habilidad usada para que funcione mejor;
   - dejá un borrador de post en `linkedin/` (ver `linkedin/README.md`).

### Avisos técnicos (verificados el 30/11/2026 contra Mathlib `e5c22707`)

- `poissonPMF` y `poissonPMFReal` **ya no existen como definiciones en Mathlib**: quedan solo en un docstring de `PoissonLimitThm`. Lo vigente es `poissonMeasure` (`Mathlib/Probability/Distributions/Poisson/Basic.lean`).
- **Binomial negativa:** no está en Mathlib. formal-mathfin tiene su PGF como mezcla Poisson–Gamma.
- **Poisson compuesta:** no está en Mathlib. formal-mathfin la tiene (MGF y CVaR).
- Mathlib tiene martingalas, esperanza condicional, tiempos de parada y teoremas de Doob.
- **actlib**, revisado (commit `39a01c53`, 25/11/2026):
  - tiene Cramér–Lundberg (ecuación integral), Tweedie, Laplace, GEV, GPD, interés y Redington;
  - no tiene Panjer ni (a,b,0);
  - acepta PRs.
- **formal-mathfin** (`github.com/formal-applied-math/formal-mathfin`, 872 archivos, Lean v4.35.0, activo) **pisa varias etapas de este plan:**
  - **Etapa 7:** `MathFin/Insurance/Lundberg.lean` ya prueba Lundberg en tiempo discreto, $\psi(u) \le e^{-Ru}$, con martingala exponencial y la desigualdad maximal de Doob.
  - **Etapa 8:** `MathFin/Insurance/CramerLundberg.lean` reduce Cramér–Lundberg a la caminata embebida y prueba la ecuación de ajuste clásica.
  - **Etapa 6:** `MathFin/Insurance/BuhlmannCredibility.lean` prueba Bühlmann, $Z = n/(n+\kappa)$, óptimo entre afines de $\bar X$, sobre alfabeto finito, vía la beta de regresión. No encontré Bühlmann–Straub ni la versión como proyección en $L^2$.
  - **Etapa 5:** `MathFin/Risk/StopLossGap.lean` tiene la recursión stop-loss en retícula a partir de las colas.
  - **Etapa 9, alternativa:** `DependenceUncertainty.lean`, `CompleteMixability.lean` y `WorstCaseRisk.lean` tienen cotas de VaR con dependencia desconocida.
  - **No tiene:** Sundt–Jewell, la recursión de Panjer ni la binomial negativa como ley.
  → Antes de cada etapa, leer el archivo correspondiente de formal-mathfin y buscar el hueco real.

---

## Estructura del repo

Este directorio (`Proyecto Lean/`) es el repo.

```
Proyecto Lean/
├── PLAN.md                  este archivo
├── CLAUDE.md                reglas de trabajo
├── lakefile.toml / lean-toolchain / lake-manifest.json
├── RiesgoVerificado/        la biblioteca Lean: un archivo por etapa
│   ├── SundtJewell.lean
│   ├── Panjer.lean
│   └── ...
├── proyectos/NN-nombre/     todo lo que no es Lean de cada etapa
│   ├── BITACORA.md          bitácora de investigación de la etapa
│   ├── datos/{data/raw, data/clean, scripts, figuras}
│   └── nota/                LaTeX de la nota técnica
├── bitacora/                bitácora diaria general
├── linkedin/                borradores de posts
└── correspondencia/         privada: no se sube a GitHub
```

---

## Etapa 0: Setup

- [x] Inicializar git y `.gitignore` (sin `correspondencia/`, `.claude/`, `.venv/`, `.lake/` ni datos crudos pesados).
- [x] Crear el proyecto Lean 4 con Mathlib (según la documentación actual de la comunidad) y bajar el caché.
- [x] Fijar las versiones de Lean y Mathlib (Lean v4.36.0, Mathlib v4.36.0 `fc4f59e5`). No actualizar en medio de una etapa.
- [x] Anotar en la bitácora la fecha y las versiones fijadas.
- [x] Compilar un archivo de prueba que importe `Mathlib.Probability.Distributions.Poisson.Basic`.
- [x] Crear el repo público en GitHub: `amadeorr5/teoria-riesgo-verificada` (OK de Amadeo el 30/11; la bitácora diaria queda privada).

---

## Etapa 1: Sundt–Jewell → `proyectos/01-sundt-jewell/`

**Enunciado.** Si $(p_n)_{n \ge 0}$ es una distribución de probabilidad en $\mathbb{N}$ con $p_n = (a + b/n)\,p_{n-1}$ para todo $n \ge 1$, entonces es exactamente una de:
- degenerada en 0 ($a+b=0$);
- Poisson con $\lambda=b$ ($a=0$, $b>0$);
- binomial negativa con $r = 1 + b/a$ ($0<a<1$, $a+b>0$);
- binomial con $m$ ensayos ($a<0$, $b=-a(m+1)$, **$m \ge 1$**, porque con $m = 0$ se superpone con la degenerada).

Ninguna otra combinación de $(a,b)$ da una distribución válida.

- [x] Chequeo de novedad (30/11/2026): la matemática está resuelta; la formalización no existe en Lean, Rocq ni Isabelle. Ver `proyectos/01-sundt-jewell/BITACORA.md`.
- [x] Esqueleto en `SundtJewell.lean` con todos los lemas en `sorry`, compilando.
- [x] **PUNTO DE CONTROL:** enunciados en LaTeX y en Lean, con auditoría de trampas (división por cero, `tsum` no sumable, coerciones, hipótesis satisfacibles).
- [x] Lema 1: fórmula cerrada $p_n = p_0 \prod_{k=1}^n (a + b/k)$.
- [x] Lema 2: $a + b < 0$ es imposible.
- [x] Lema 3: $a + b = 0$ da la degenerada.
- [x] Lema 4: $a = 0$ da Poisson, con $p_0 = e^{-b}$.
- [x] Lema 5: $a \ge 1$ no es sumable (**ojo, $a = 1$ no sale por el criterio del cociente**); $0 < a < 1$ da binomial negativa.
- [x] Lema 6: $a < 0$ fuerza $b = -a(m+1)$ y da binomial.
- [x] Teorema final ensamblado y `#print axioms` limpio.
- [x] Ilustración con datos: freMTPL2freq (CASdatasets), ficha de procedencia, limpieza con `DECISIONES.md`, y gráfico diagnóstico $n\,\hat p_n / \hat p_{n-1} = a n + b$ (**la pendiente estima $a$ y la ordenada al origen estima $b$**).
- [x] Nota técnica corta en LaTeX (inglés) en `proyectos/01-sundt-jewell/nota/`: borrador compilado (6 p., MiKTeX 25.12); quedan referencias con [VERIFICAR]. Destinos en `proyectos/01-sundt-jewell/DESTINOS.md`.

**Entregable:** nota técnica y/o PR a actlib o a formal-mathfin.

---

## Etapa 2: Binomial negativa en Mathlib

Según un hilo del Zulip de 2024, se sugirió agregarla siguiendo el archivo de la distribución geométrica y después expresar la geométrica como caso particular. *[Reverificar el hilo.]*

- [x] (02/12/2026: no existe ni hay PR) Verificar que todavía no exista en Mathlib y que nadie tenga un PR abierto (al 30/11/2026 no está en `master`; falta revisar los PRs abiertos). Si existe, saltar esta etapa.
- [ ] Preguntar en el Zulip de Lean (canal de Mathlib) si interesa y con qué parametrización. **Mostrarle a Amadeo el mensaje antes de mandarlo.**
- [ ] Definición siguiendo las convenciones del archivo de la geométrica, con $r > 0$ real. Usar `Ring.choose` y `one_div_one_sub_rpow_hasFPowerSeriesOnBall_zero`.
- [x] Demostrar que suma 1.
- [x] Media y varianza.
- [x] La geométrica como caso $r = 1$.
- [x] Conectar con la Etapa 1: la binomial negativa cumple la recursión $(a,b,0)$.
- [ ] Preparar el PR según la guía de contribución vigente de Mathlib. **PUNTO DE CONTROL antes de abrirlo.**

**Entregable:** primer PR de Amadeo a Mathlib.

---

## Etapa 3: Recursión de Panjer

- [x] Revisar actlib, formal-mathfin y Mathlib: series de potencias formales (`PowerSeries`), composición y derivada formal.
- [x] Demostración en papel vía funciones generadoras:
  1. La condición $(a,b,0)$ equivale a $(1 - az)\,P_N'(z) = (a+b)\,P_N(z)$.
  2. $G(z) = P_N(F(z))$.
  3. $(1 - aF(z))\,G'(z) = (a+b)\,F'(z)\,G(z)$.
  4. Igualar coeficientes y despejar.
- [x] Caso $f_0 = 0$: esqueleto, **PUNTO DE CONTROL**, demostración.
- [ ] Caso general $f_0 \ge 0$, con la hipótesis $a f_0 \ne 1$.
- [x] Definir `panjer` como función computable y demostrar que coincide con la distribución del agregado.
- [ ] Prueba de cordura numérica: comparar con el paquete `actuar` de R en un caso concreto.

---

## Etapa 4: Poisson compuesta en Mathlib

También pedida en el Zulip (2024) como "muy bienvenida". *[Reverificar el hilo.]* **formal-mathfin ya la tiene:** ver si conviene llevarla a Mathlib desde ahí, coordinando con sus autores, en vez de rehacerla.

- [ ] Verificar que no exista y que nadie la esté haciendo.
- [ ] Consultar en el Zulip el diseño: medida, PMF, o combinación de deltas de Dirac.
- [ ] Definición y propiedades básicas.
- [ ] Teorema puente: la generadora de una suma aleatoria de iid es $P_N(F(z))$. Esto conecta la Etapa 3 con variables aleatorias de verdad.
- [ ] PR. **PUNTO DE CONTROL antes de abrirlo.**

---

## Etapa 5: Prima stop-loss

formal-mathfin ya tiene la recursión en retícula a partir de $P(S > jh)$ (`StopLossGap.lean`). El hueco es conectarla con la distribución de Panjer.

- [ ] Definir $E[(S-d)_+]$ para $S$ discreta (o reusar la de formal-mathfin).
- [ ] Demostrar la recursión en $d$ a partir de la distribución de Panjer.
- [ ] Ejemplo numérico verificado.

---

## Etapa 6: Credibilidad de Bühlmann como proyección ortogonal

Idea central: el estimador de credibilidad es la proyección ortogonal de $\mu(\Theta)$ sobre el subespacio afín generado por los datos en $L^2$.
**formal-mathfin ya prueba Bühlmann sobre alfabeto finito, como beta de regresión.** El hueco posible está en la versión en $L^2$ general como proyección y en Bühlmann–Straub.

- [ ] Revisar qué hay en Mathlib de espacios de Hilbert, proyecciones ortogonales y $L^2$, y leer `BuhlmannCredibility.lean`.
- [ ] Enunciado: entre los estimadores $\alpha_0 + \sum_i \alpha_i X_i$, el que minimiza el error cuadrático es $Z\bar X + (1-Z)\mu$ con $Z = n/(n+k)$.
- [ ] **PUNTO DE CONTROL** de enunciados.
- [ ] Demostración vía proyección.
- [ ] Extensión a Bühlmann–Straub (con pesos).
- [ ] Nota técnica. Buena candidata para mostrarle a la profesora.

---

## Etapa 7: Desigualdad de Lundberg en tiempo discreto

**Ya está en formal-mathfin (`MathFin/Insurance/Lundberg.lean`).** Antes de hacer nada, leerlo y decidir si la etapa se reemplaza por otra cosa: la existencia del coeficiente de ajuste, que ellos no construyen, o el puente con Lindley.

- [ ] Chequeo de novedad.
- [ ] Modelo: $U_n = u + \sum_{i=1}^n (c - Y_i)$ con $Y_i$ iid.
- [ ] Martingala exponencial $e^{-R U_n}$ cuando $R$ es el coeficiente de ajuste.
- [ ] Parada opcional de Mathlib para obtener $\psi(u) \le e^{-Ru}$.
- [ ] Explorar el puente con colas (recursión de Lindley) y con grandes desvíos.

---

## Etapa 8: Lundberg en Cramér–Lundberg (tiempo continuo)

formal-mathfin reduce el problema a la caminata embebida; actlib tiene la ecuación integral.

- [ ] Revisar qué hay de procesos de Poisson y procesos de Lévy en Lean.
- [ ] Decidir: formalizar en tiempo continuo, o reducir al caso discreto embebido en los tiempos de siniestro.
- [ ] Planificar en detalle al terminar la Etapa 7.

---

## Etapa 9: Problema abierto (exploración)

**Corrección (30/11):** arXiv 2611.00827 (Miao) **no** deja abierta la optimalidad de barreras dependientes del tiempo, sino que la resuelve: dentro de la clase IFR, son óptimas si y solo si los siniestros son exponenciales. Sus problemas abiertos reales están en su §7. **Desde el 30/11, la prioridad de Amadeo es probar algo nuevo.** El radar completo está en `proyectos/relevamientos/2026-11-30_problemas-abiertos.md`. El candidato principal es Wang OP11 / formal-mathfin MF-OP-018 (orden convexo mínimo con marginales de la familia de Panjer).

- [ ] Leer el preprint y verificar el enunciado exacto de lo que queda abierto.
- [ ] Barrido completo con `investigacion-frontera`, puentes con control estocástico y parada óptima.
- [ ] Experimentos numéricos para formular una conjetura precisa.
- [ ] Decidir con Amadeo si se ataca y con qué alcance.

Alternativa: cotas de VaR con dependencia desconocida (puente con transporte óptimo multimarginal). formal-mathfin ya tiene la cota dual y la mezclabilidad completa.

---

## Registro de entregables

| Etapa | Entregable | Estado | Link |
|---|---|---|---|
| 1 | Nota Sundt–Jewell / PR actlib | teorema demostrado (30/11); nota en curso | https://github.com/amadeorr5/teoria-riesgo-verificada |
| 2 | PR binomial negativa a Mathlib | pendiente | |
| 3 | Panjer verificada | pendiente | |
| 4 | PR Poisson compuesta a Mathlib | pendiente | |
| 5 | Stop-loss | pendiente | |
| 6 | Nota Bühlmann como proyección | pendiente | |
| 7 | Lundberg discreto | a revisar (ya existe) | |

## Registro de cambios del plan

- 2026-11-30: versión inicial de Amadeo. Se agregaron:
  - los avisos verificados (formal-mathfin pisa las etapas 5 a 8; `poissonPMF` ya no existe);
  - $m \ge 1$ en la binomial;
  - la advertencia sobre $a = 1$;
  - la parametrización del gráfico diagnóstico;
  - la estructura adaptada a este directorio;
  - LinkedIn y GitHub.

---

## Radar: problemas sin probar

Problemas concretos sin demostrar (abiertos, conjeturas, huecos declarados) que encontró el radar. Cada uno con fuente verificada en la sesión en que se agregó. Se agregan al final, uno debajo del otro; no se reordenan.

### R1. Computabilidad de la estrategia óptima en juegos de solvencia con saltos hacia arriba mayores que 1 (2026-12-02)
- **Enunciado.** Juego de solvencia: fortuna n ∈ ℕ; en cada ronda se elige una acción de un conjunto finito A; cada acción es una ley racional sobre ganancias enteras en {−ℓ,…,m}; se minimiza la probabilidad de ruina (llegar a ≤ 0). Existen estrategias óptimas deterministas sin memoria σ: ℕ>0 → A. **Pregunta:** si m ≥ 2, ¿existe siempre una σ óptima computable? ¿Es decidible si el óptimo es único? Subpregunta atacable: para ℓ = 1 (saltos hacia abajo de a uno) y m ≥ 2, ¿hay siempre una óptima ultimadamente periódica?
- **Fuente.** Guilmant, Luca, Mayr, Ouaknine & Worrell, *On Periodic and Aperiodic Optimal Strategies in Solvency Games*, arXiv:2609.19438 (16/09/2026). Lo declaran abierto en la introducción ("Computability of optimal strategies remains an open question in the general case with gains in {−ℓ,…,m} for m > 1") y al final de §5.2 (también abierta la decisión de unicidad).
- **Estado.** Refutan la conjetura de Kučera (2012): ya con ganancias en {−3,…,1} la óptima puede ser única y aperiódica. Con {−2,…,1} siempre hay una óptima ultimadamente periódica (cola constante o alternando dos acciones). Con {−ℓ,…,1} siempre hay una óptima computable (tiempo polinomial en n). Si la óptima es única, es computable (Thm 15), sin cotas. Nada para m ≥ 2. Paper de septiembre de 2026: sin citas posteriores encontradas.
- **Por qué nos sirve.** Es teoría de la ruina en tiempo discreto con ganancias enteras: recursiones lineales, raíces de la ecuación característica, aritmética racional exacta. Lo mismo que usamos para Panjer y stop-loss. Un contraejemplo o una construcción de un caso chico es verificable en Lean.
- **Primer ataque.** Caso ℓ = 1, m = 2, dos acciones. Con saltos hacia abajo de a uno, ψ(n) = ∏_{j≤n} q_j con q_j = P(bajar alguna vez de j a j−1), lo que da una recursión hacia arriba explícita. Calcular en racionales exactos la óptima para n ≤ 10⁴ en miles de juegos al azar y buscar patrones: ¿siempre ultimadamente periódica? Si aparece una aperiódica, analizar el sistema dinámico lineal a trozos como en su §3.
- **Prioridad.** Media: está bien enunciado, es reciente y discreto, pero es más de computación teórica que actuarial y el grupo de Oxford/Liverpool puede cerrarlo rápido.

### R2. Para qué pesos la combinación de loterías de San Petersburgo domina a una sola (2026-12-02)
- **Enunciado.** Sea X la lotería de San Petersburgo, P(X = 2^k) = 2^{−k}, k ≥ 1, y X₁,…,X_n iid. Caracterizar Θ_n = {θ ∈ Δ_n : X ≤_st Σ θ_i X_i}. Pregunta hermana: ¿para qué pares (k, ℓ) vale X̄_k ≤_st X̄_ℓ (promedios de k y ℓ copias)?
- **Fuente.** Vincent, *Diversification and Stochastic Dominance: When All Eggs Are Better Put in One Basket*, arXiv:2507.16265 v3 (marzo de 2026), Remark 6.2: "A complete characterization of the weight vectors for which X ≤_st Σ θ_i X_i holds for iid St. Petersburg lotteries remains an open problem."
- **Estado.** X̄_k ≤_st X̄_ℓ si ℓ/k = 2^a (Chen, Hu, Wang & Zou, *Diversification for infinite-mean Pareto models without risk aversion*, EJOR 323(1), 2025, arXiv:2404.18467, Prop. 3; prueba corta en Vincent Prop. 6.1). X ≤_st X̄_3 es falso (mismo paper, Ex. 1). *Corrección del radar, 2026-12-02:* pesos iguales NO valen para todo n. Cálculo exacto en racionales (n ≤ 12, umbrales 2^m con m ≤ 9–11): X ≤_st X̄_n vale para n = 2, 4, 8 y falla para n = 3, 5, 6, 7, 9, 10, 11, 12. Conjetura nueva y concreta: **X ≤_st X̄_n ⇔ n es potencia de 2.** Pesos (0,1; 0,9) fallan (Chen, Lin & Wang, Ex. 2). Müller (arXiv:2609.26398, sept. 2026) probó que ninguna ley discreta no degenerada cumple la dominancia para *todos* los pesos, así que la pregunta por pesos específicos queda como la única abierta en el caso discreto.
- **Cuenta exacta para pesos generales (02/12/2026).** Basta mirar los umbrales x = 2^{m+1}⁻: X ≤_st S equivale a P(S < 2^{m+1}) ≤ 1 − 2^{−m} para todo m ≥ 1. Resultados con fracciones exactas y m ≤ 13–39: (a) **n = 2:** sobre la grilla t = k/64 sólo t = 1/2 cumple. Además t = 1/2 − ε falla con ε = 2^{−10}, ε = 2^{−12}/3 y ε = 2^{−16}, en m = 9, 12 y 15 respectivamente, o sea m ≈ log₂(1/ε) − 1. Todo indica que **Θ_2 = {(1/2, 1/2)}**. (b) **n = 3, 4:** cumplen (1/2, 1/4, 1/4), (1/4, 1/4, 1/4, 1/4) y (1/2, 1/4, 1/8, 1/8); fallan (1/2, 3/10, 1/5), (9/20, 3/10, 1/4), (3/8, 3/8, 1/4) y (1/2, 31/64, 1/64). **Conjetura limpia: Θ_n = {θ ∈ Δ_n : todo θ_i no nulo es una potencia 2^{−k}}**, es decir, los pesos de un árbol binario completo (igualdad de Kraft). La conjetura de pesos iguales es el caso particular θ = (1/n, …, 1/n). La inclusión ⊇ ya es un teorema: se unen dos hojas hermanas con 2^{−k}(X_a + X_b) = 2^{1−k}·(X_a + X_b)/2 ≥_st 2^{1−k}X' (Chen–Hu–Wang–Zou, caso ℓ/k = 2) y se induce sobre las hojas. Lo abierto es ⊆: dar, para cada θ que no es de Kraft, un umbral 2^{m+1} que lo refute.
- **Por qué nos sirve.** Todo es discreto y diádico: P(Σ θ_i X_i > x) se calcula exacto en racionales, y cada contraejemplo es un certificado finito (un umbral x) verificable en Lean. Conecta con la línea de "trampa de no diversificación" de Embrechts, Wang y Müller (ASTIN, IME).
- **Primer ataque.** (0) Probar la conjetura de pesos iguales: el "si" ya está; para el "sólo si", dar para cada n que no es potencia de 2 un umbral 2^m explícito con P(X̄_n < 2^m) > 1 − 2^{1−m} (el cómputo sugiere m = ⌈log₂ n⌉ + 1). (1) n = 2, θ = (t, 1−t): calcular en racionales exactos el conjunto de t ∈ (0, 1/2] para los que vale la dominancia (la ley de tX₁ + (1−t)X₂ es explícita sobre la grilla 2^i t + 2^j (1−t)). Conjetura natural a testear: Θ_2 es un intervalo [t*, 1/2] o una unión de intervalos con extremos diádicos. Después, (k, ℓ) con ℓ/k no potencia de 2.
- **Prioridad.** Alta: enunciado preciso, abierto desde 2026, computable exacto, cercano a nuestras herramientas y con destino natural (ASTIN, IME, SPL).

### R3. No singularidad del sistema lineal para el máximo de caminatas aleatorias periódicas (modelo de riesgo multiestacional) (2026-12-02)
- **Enunciado.** X₁,…,X_N independientes, enteras, X_j ≥ m_j c.s., D = Σ m_j < 0, sucesión N-periódica en distribución, E S_N < 0 con S_N = X₁+…+X_N. Las probabilidades iniciales de los máximos M_j = max{0, X_j, X_j + X_{j+1}, …} se obtienen de un sistema lineal Aπ = E armado evaluando la identidad de generatrices en las −D−1 raíces de G_{S_N}(s) = 1 en |s| ≤ 1, s ≠ 1. **Conjetura:** la matriz A es no singular siempre que E S_N < 0 (con raíces múltiples, agregando derivadas).
- **Fuente.** Grigutis & Petkelis, *The limit law of the maximum of discrete partial-sums distribution II*, arXiv:2607.11275 (13/07/2026), §2, Conjecture 1 ("a general non-singularity proof … remains elusive"). Antes: Gervė & Grigutis, arXiv:2211.14629 (2022), Conjecture 1, para el modelo multiestacional con prima natural κ.
- **Estado.** Probado cuando la matriz se reduce a Vandermonde (N = 1, o el caso con b_k = 0 de su (1.5)). Experimentos numéricos extensos sin contraejemplos. Las tres citas de 2211.14629 (Semantic Scholar, 02/12/2026) son del mismo grupo y no lo prueban; 2607.11275 lo repite abierto.
- **Por qué nos sirve.** Ruina en tiempo discreto con siniestros enteros (modelo compuesto binomial y sus variantes estacionales), generatrices y álgebra lineal exacta: nuestro terreno. Una prueba se podría formalizar (Vandermonde ya está en Mathlib).
- **Primer ataque.** Argumento de unicidad: si A fuera singular, un vector del núcleo, propagado con la misma recurrencia lineal, daría una segunda solución acotada del sistema de ecuaciones de renovación periódico con las mismas condiciones de borde; probar que la solución acotada es única (por ejemplo, con la factorización de Wiener–Hopf o con un argumento de martingala/teorema de Rouché sobre det(I − Φ(s))). En paralelo, comprobar en racionales/algebraicos exactos con N = 2, 3 y soportes chicos que det A ≠ 0.
- **Prioridad.** Alta: conjetura explícita, sin competencia visible, y con una vía de prueba clara (unicidad ⇒ no singularidad).

### R4. Mezclas de cuantiles con densidades decrecientes agrandan el conjunto de agregación (conjetura de Chen, Liu, Liu y Wang) (2026-12-02)
- **Enunciado.** Para F = (F₁,…,F_n) con densidades decrecientes en [0, ∞) (clase M_D^n) y Λ doblemente estocástica, sea Λ⊗F el vector de mezclas de cuantiles, (Λ⊗F)_i^{−1} = Σ_j Λ_ij F_j^{−1}. **Conjetura 1:** D_n(F) ⊆ D_n(Λ⊗F), donde D_n es el conjunto de leyes de X₁+…+X_n con X_i ~ F_i y dependencia libre. Versiones débiles: (ii) D_n(F₁,…,F_n) ⊆ D_n(F̄,…,F̄) con F̄^{−1} = (1/n)Σ F_i^{−1}; (iii) para F ∈ M_D y escalas λ ∈ Δ_n, D_n(F^{nλ₁},…,F^{nλ_n}) ⊆ D_n(F,…,F) (F^a es la ley de aX).
- **Fuente.** Chen, Liu, Liu & Wang, *Ordering and inequalities for mixtures on risk aggregation*, Mathematical Finance 32 (2022), doi:10.1111/mafi.12323; arXiv:2007.12338 v2, §7 (conclusión), Conjecture 1 y las tres versiones débiles. Allí mismo: "Many questions on quantile mixtures are still open".
- **Estado.** Probado para mezclas de distribuciones (Thm 1) y, para quantile mixtures, sólo para uniformes con n ≥ 3 y Λ múltiplo de la identidad (Prop. 2, vía Mao, Wang & Wang 2019) y para el VaR en cola (Thm 3). Coherente con el criterio de mezclabilidad de Wang & Wang (2016) (Ex. 3). Revisé las 14 citas en OpenAlex al 02/12/2026 (incluida Liu & Liu, arXiv:2609.04496, sobre mayorización): ninguna la prueba ni la refuta. No pude leer la versión publicada; confirmar que la conjetura sigue ahí. **Actualización (chequeo del 02/12/2026):** Zixuan He, *Quantile averaging can remove attainable aggregate laws*, Zenodo doi:10.5281/zenodo.24669508 (30/11/2026, nivel D) refuta la conjetura principal y la versión (ii) con n = 2: F₁ = U[0,2], F₂ con densidad 1/2 en [0,1] y 1/4 en (1,3]; existe un acoplamiento con X+Y = 2 con probabilidad 3/4, pero con las dos marginales promediadas en cuantiles la masa en 2 es ≤ 2/3. Verifiqué a mano las cuentas (marginales, ley de la suma, cuantil promedio 2u / 3u − 1/2 y la cota 2/3): el contraejemplo es correcto. **Quedan abiertas (i) y (iii)** (marginales que son escalas de una misma F decreciente; el contraejemplo no es de ese tipo) y (ii) con n ≥ 3.
- **Por qué nos sirve.** Es la misma estructura del Proyecto 02: leyes decrecientes, D_n y su elemento mínimo en orden convexo. Una versión discreta (pmf decrecientes en {0..L}, escalas enteras) se puede testear con nuestro LP exacto de pertenencia a D_n y con la conjetura H/DJM2.
- **Primer ataque.** (1) Consecuencia necesaria y barata: si D_n(F) ⊆ D_n(Λ⊗F), el mínimo convexo de D_n(Λ⊗F) es ≤_cx el de D_n(F); con densidades decrecientes ambos mínimos tienen forma explícita (Jakobsons, Han & Wang 2016), así que se puede chequear numéricamente en familias (exponencial truncada, Pareto, beta decreciente) y buscar un contraejemplo. (2) Análogo discreto con n = 2, donde D_2 tiene caracterización por bandas: probar (ii) para pmf decrecientes en {0..L}.
- **Prioridad.** Media: la conjetura principal ya cayó (He, nov. 2026); lo que queda, (iii) con escalas de una misma ley decreciente, es más angosto pero sigue pegado a nuestras herramientas. Primer paso nuevo: buscar un contraejemplo a (iii) adaptando el de He (F con densidad escalonada y escalas λ = (1/3, 2/3)).

### R5. Suma de dos uniformes dependientes: ¿densidad ≤ 2 y orden convexo alcanzan? (2026-12-02)
- **Enunciado.** Sea D₂ el conjunto de leyes de U + V con U, V ~ U[0,1] y dependencia libre. **Problema 5.1:** si T tiene densidad ≤ 2 en [0,2] y T ≤_cx 2U (equivalentemente E T = 1 y E(T−t)₊ ≤ E(2U−t)₊ para todo t), ¿es law(T) ∈ D₂? Por su Prop. 5.4 alcanza con densidades que valen sólo 0 o 2 y cuyo "gap" stop-loss es positivo en (0,2).
- **Fuente.** Chaudhary & Khandelwal, *Sums of two dependent uniform random variables: a characterization by joint tail bounds*, arXiv:2610.24197 v2 (16/10/2026), §5 (Problem 5.1) y §7 ("the most important" de las tres preguntas abiertas). Las otras dos de §7: el umbral exacto de tamaño de átomos en su Cor. 3.2 y cuánto hay que refinar la grilla para excluir una ley reticular con umbrales distintos.
- **Estado.** El artículo caracteriza D₂ con una familia infinita de cotas conjuntas de colas (Thm 4.1), cerrando la pregunta de n = 2 que Mao, Wang & Wang (J. Appl. Prob. 56, 2019) dejaron abierta (para n ≥ 3 decide el orden convexo). Densidad ≤ 1: alcanza el orden convexo (Thm 5.1). Densidad 2: el orden convexo implica las cotas de un escalón, de dos escalones y las de saltos no crecientes (Prop. 5.2, Thms 5.2 y 5.4); certificados convexos verificados en las grillas 1/8, 1/12 y 1/16. La constante 2 es óptima para un escalón. Preprint de octubre de 2026 (nivel C/D, sin revisión; los autores declaran asistencia de IA); sin trabajos posteriores encontrados.
- **Por qué nos sirve.** Es Wang OP12 con n = 2 y marginales uniformes, y sus "joint tail bounds" son nuestras desigualdades de conteo de la conjetura H/DJM2. La versión reticular (uniformes discretas en {0..k−1}) es exactamente nuestro LP de factibilidad con certificados de Farkas racionales.
- **Primer ataque.** Discretizar: densidades con valores en {0, 2} sobre la grilla 1/m pasan a leyes reticulares; para m = 20, 24, 32 enumerar (o muestrear) todas las que cumplen ≤_cx 2U y resolver el LP de pertenencia a D₂ en racionales. Si todas son alcanzables, extraer el patrón del certificado convexo de su Lema 5.1 y generalizarlo; si alguna no lo es, el certificado de Farkas es el contraejemplo (verificable en Lean).
- **Prioridad.** Media-alta: problema limpio, totalmente en nuestro terreno y con experimentos baratos; los autores trabajan rápido y con mucho cómputo, así que hay competencia directa.

### R6. Facetas del politopo de rayos X de matrices doblemente estocásticas: conjetura de los escalones y la primera faceta sin soporte total (2026-12-02)
- **Enunciado.** P(k) = imagen del politopo de Birkhoff k×k por el mapa que suma cada antidiagonal (= leyes de X+Y con X, Y uniformes en {0..k−1}). Sus facetas no coordenadas son las cotas conjuntas de colas minimales. **(a) Conjetura 6.2:** un potencial escalonado u(g), con 1 ≤ r ≤ k−2 escalones, define una faceta de P(k) si y sólo si su grafo tight tiene soporte total. **(b) Problema 7(2):** hallar el menor k para el que P(k) tiene un rayo-faceta sin soporte total; se sabe que está entre 13 y 19.
- **Fuente.** Chaudhary & Khandelwal, *Facets of the X-ray polytope of doubly stochastic matrices*, arXiv:2610.30058 (21/10/2026), §6.3 (Conjecture 6.2, Problems 6.3 y 6.4) y §7 (lista de cinco problemas abiertos). Relacionado: Li, Liu & Yao, *Binary X-rays of doubly stochastic matrices*, arXiv:2608.01442, que piden una descripción simple de los rayos del abanico.
- **Estado.** (a) vale para k ≤ 26, para r ≤ 3 y r ≥ k−4; "faceta ⇒ soporte total" probado para r ≤ 7, r ≥ k−8; "soporte total ⇒ faceta" verificado para k ≤ 30. Falta: la afirmación (E) para colas con r ≥ 8 y (S1) para k ≥ 31 con r ≥ 11 (son afirmaciones sobre una sucesión entera E₀ < … < E_r, chequeables en tiempo polinomial). (b) todas las facetas con k ≤ 12 tienen soporte total; su Ejemplo 3.7 da una sin soporte total con k = 19. Preprint de octubre de 2026.
- **Por qué nos sirve.** Es la versión exacta, con n = 2 y uniformes, del poliedro que estudia nuestra conjetura H (Proyecto 02, intentos 4 y 9). Ojo para H: ellos encuentran facetas de altura ≥ 2 (umbrales repetidos, coeficientes mayores que 1) y de altura no acotada (Thm 4.13) para leyes objetivo generales; nuestro exp25 vio sólo coeficientes 0/±1, pero con soportes {0..3} y objetivo en dos puntos. Hay que chequear que H no choque con esto.
- **Primer ataque.** (b) es puro cómputo exacto: para k = 13…18, enumerar rayos del abanico (su algoritmo de "facet walk" o nuestro LP + doble descripción con cdd/pycddlib en racionales) y testear soporte total de cada faceta. Un ejemplo con k < 19 o la prueba de que no hay ninguno hasta 18 es un resultado publicable chico. Para (a), atacar (E) con r = 8 por cómputo y buscar el argumento general.
- **Prioridad.** Media: muy concreto y en nuestras herramientas, pero combinatoria pura (poco actuarial) y con dos grupos activos encima.

### R7. ¿Toda ley que admite una mezcla conjunta NA admite una intercambiable NA? (2026-12-02)
- **Enunciado.** Una n-mezcla conjunta (joint mix) con marginal F es un vector (X₁,…,X_n), X_i ~ F, con X₁+…+X_n constante c.s. Es NA (negativamente asociada) si Cov(f(X_I), g(X_J)) ≤ 0 para toda f, g crecientes y bloques I, J disjuntos. **Pregunta:** si F admite una n-mezcla conjunta NA, ¿admite una n-mezcla conjunta NA *intercambiable*? Vale reemplazando NA por NSD, NOD, NUOD o NLOD (su Prop. 2).
- **Fuente.** Koike, Lin & Wang, *Joint mixability and notions of negative dependence*, Mathematics of Operations Research (2024); arXiv:2204.11438, §3 tras la Prop. 2 ("this question remains open, as our proof for Proposition 2 does not extend to NA") y §6, preguntas abiertas 1–4 (cuándo una mezcla conjunta es NA; qué marginales no gaussianas admiten una NA, abierto incluso en la clase elíptica con n ≥ 3; extender su Thm 3 a soporte infinito; optimalidad de la mezcla intercambiable para costos convexos generales).
- **Estado.** Las 4 citas en OpenAlex (02/12/2026) no la resuelven. La más cercana, Su & Hu, arXiv:2609.23313 (sept. 2026), cierra otras preguntas viejas de dependencia negativa (NRD completa no implica NA) con contraejemplos en {0,1,2}⁴ verificados con 17.532 desigualdades enteras exactas. Muestra que este tipo de pregunta cae con búsqueda exacta, y también que hay grupos (con sistemas de IA) barriendo justo esta zona.
- **Por qué nos sirve.** Es dependencia extrema negativa (el corazón del Proyecto 02) en versión finita. Para soporte finito, NA se reduce a covarianzas de indicadoras de conjuntos crecientes, o sea a finitas desigualdades polinomiales; la intercambiabilidad y la mezcla conjunta son lineales. Todo se verifica en racionales exactos y un contraejemplo es un certificado finito para Lean.
- **Primer ataque.** Contraejemplo por búsqueda: n = 3, F uniforme o casi uniforme en 3–4 puntos enteros (ahí las mezclas conjuntas son mezclas de permutaciones, Thm 3: combinaciones de vectores multinomiales binarios). Enumerar los vértices del politopo de mezclas conjuntas, filtrar las NA y ver si la cara intercambiable contiene alguna NA; NA es no convexa, así que el simetrizado de una NA puede dejar de serlo, y ahí está la posible grieta. Si no aparece, intentar la prueba con el criterio por indicadoras de conjuntos crecientes.
- **Prioridad.** Media: precisa, finita y con método claro, pero el valor actuarial directo es moderado y la zona tiene competencia con búsqueda automática.

### R8. Orden convexo multivariado entre una gaussiana y una mezcla de tres o más gaussianas centradas (2026-12-02)
- **Enunciado.** X ~ N(0, Σ) en ℝ^d e Y ~ Σ_{k=1}^n p_k N(0, Σ_k), n ≥ 3. La condición necesaria por proyecciones es √(θᵀΣθ) ≤ Σ_k p_k √(θᵀΣ_kθ) para todo θ ∈ ℝ^d. **Pregunta:** ¿esa condición implica X ≤_cx Y (orden convexo multivariado)? Equivalentemente, ¿es también necesaria la condición suficiente de Jourdain y Pagès (existe un acoplamiento gaussiano conjunto (Z₁,…,Z_n) con Z_k ~ N(0, Σ_k) y Σ ≤ Cov(Σ p_k Z_k) en el orden de Loewner)?
- **Fuente.** Jourdain & Pagès, *Convex comparison of Gaussian mixtures*, J. Multivariate Analysis 209 (2025) 105448, arXiv:2410.07958 (dejan abierta la equivalencia). Guéant, *Convex Order Beyond Dimension One: Projection Tests, Counterexamples and Gaussian Mixtures*, arXiv:2610.07404 (05/10/2026), §4: "The case of mixtures with n ≥ 3 centred Gaussian components remains open".
- **Estado.** n = 2: Guéant prueba la equivalencia en toda dimensión (Thms 3 y 4, inducción sugerida por Jourdain). En la otra dirección (mezcla ≤_cx gaussiana) ya era equivalente. Para n ≥ 3 su argumento necesita un autovector común a varias matrices, que en general no existe. **Ojo (chequeo del 02/12/2026):** un registro anónimo de Zenodo, *Projection tests fail for three centred Gaussian components* (doi:10.5281/zenodo.23284190, 10/10/2026, nivel D, sin revisión ni verificación formal) afirma un contraejemplo en el plano: covarianzas racionales exactas y un testigo convexo de seis funciones afines con brecha estricta. Si es correcto, la respuesta es NO y lo que queda es verificarlo.
- **Por qué nos sirve.** Es orden convexo, nuestro tema, y aparece en actuarial (mezclas de escalas para riesgos agregados). La parte "¿existe un acoplamiento gaussiano que cumpla la desigualdad matricial?" es un problema de factibilidad semidefinida: computable y con certificados duales, como nuestros LP.
- **Primer ataque.** Barrido numérico con d = 2, n = 3: para matrices Σ_k al azar, hallar el Σ más grande que cumple la condición de proyecciones y resolver el SDP de Jourdain–Pagès. Si en algún caso la condición de proyecciones vale y el SDP es infactible, buscar una función convexa testigo (por ejemplo, una norma o calibre poligonal) que separe X de Y: eso sería un contraejemplo. Si nunca pasa, intentar construir el acoplamiento con n = 3 en d = 2 a mano.
- **Prioridad.** Baja: probablemente ya refutado (Zenodo, nivel D). El único aporte posible es verificar el contraejemplo con aritmética exacta y, si cierra, formalizar el testigo (máximo de seis afines) en Lean.

### R9. Orden de credibilidad del modelo colectivo con frecuencia de la clase de Panjer (2026-12-02)
- **Enunciado.** Modelo colectivo con efecto aleatorio común R > 0: N_t | R independientes con ley de conteo de parámetro creciente en R; severidades Y_{t,k} | R ~ Gamma(a, escala ∝ R). Historias h_t = (n_{1:t}, y_{1:t}) ordenadas por h ≤_H h' si n_j ≤ n'_j para todo j y, en cada período, los primeros min(n_j, n'_j) montos de h' son ≥ que los de h. **Orden de credibilidad completo:** [S_{t+1} | h_t] ≤_st [S_{t+1} | h'_t] siempre que h_t ≤_H h'_t. **Pregunta:** si N_t | R es binomial negativa (o, en general, de la clase (a,b,0)), ¿para qué parametrizaciones de la dependencia en R y qué rango de a vale este orden? Conjetura a probar o refutar: con BN de media proporcional a R y r fijo, falla para todo a > 0 (agregar un siniestro chico puede bajar la prima), y vale si R entra como el parámetro p de la BN (o como el n de la binomial) bajo una condición explícita del tipo a ≤ a*(r).
- **Fuente.** Park, Kim, Bae & Ahn, *Can a small additional claim lower the premium? Credibility orders for collective risk models*, arXiv:2607.25623 (28/07/2026), §7: "the frequency-side results are more restrictive and are currently limited to the Poisson and CMP settings … Extending the framework to richer frequency models … remains a promising direction for future research". En la introducción también dicen que el orden de credibilidad en el modelo colectivo quedaba abierto en la línea de Goulet et al. (2006) y Oh et al. (2021).
- **Estado.** Prueban el orden con R común (comonotónico), Poisson y Gamma con a ∈ (0,1] (Thm 1), con funciones de enlace especiales (Thm 2), con severidad de familia de escala (Thm 3) y con frecuencia Conway–Maxwell–Poisson (Thm 4). Con dos efectos aleatorios distintos dan un contraejemplo. Nada con binomial, binomial negativa ni Panjer en el modelo colectivo. Para conteos solos (sin severidad), el mismo grupo ya trató hurdle y cero-inflados Poisson y BN con efecto comonotónico (Lee, Kim, So & Ahn, *Counting models with excessive zeros ensuring stochastic monotonicity*, arXiv:2602.02398, feb. 2026), y en su §7 dejan como trabajo futuro "broader distributional families": la clase (a,b,1) de Sundt–Jewell es la generalización natural. Preprint de julio de 2026, sin citas posteriores encontradas.
- **Por qué nos sirve.** Es exactamente la clase (a,b,0) de la Etapa 1, la binomial negativa de la Etapa 2 y la credibilidad de la Etapa 6. La cuenta clave es de razón de verosimilitudes TP2: al agregar un siniestro de monto y, la verosimilitud se multiplica por (a(R) + b(R)/(n+1))·R^{−a}e^{−y/R}, y la recursión de Panjer da justo ese cociente. Un teorema limpio del tipo "orden de credibilidad ⇔ condición sobre a(R), b(R)" cabe en una nota corta (EAJ Letters) y se puede formalizar sobre nuestro `RiesgoVerificado`.
- **Primer ataque.** Cálculo a mano: con BN de media λR, la derivada en R del log del cociente es (1−a)/R − λ/(r+λR) + y/R², negativa para y chico y R grande si a > 0, lo que sugiere un contraejemplo explícito (verificarlo numéricamente con una Gamma para R y dos historias concretas). Después probar la versión positiva para la parametrización por p y para la binomial, y escribir la condición general para (a(R), b(R)).
- **Prioridad.** Alta: hueco declarado, en el centro de nuestras etapas (Panjer + credibilidad), con una primera cuenta que ya da un resultado y destino rápido.

### R10. Apuesta reactiva (doblar al ganar, dividir al perder): ¿para qué p vale N(z) ≤ 1? (2026-12-02)

- **Enunciado.** Un jugador con fortuna x apuesta 1, dobla la apuesta tras cada ganancia y la divide por dos tras cada pérdida, con la apuesta topeada por su fortuna; gana cada ronda con probabilidad p. Con t = p(1−p), sea Q(x) = Σ_{z fibbinario} (−t)^{b(z)} x^z (z sin dos unos binarios adyacentes, b(z) = cantidad de unos) y N(z) los coeficientes de 1/Q, una función de particiones binarias ponderada. Pregunta abierta: **¿para qué p ∈ (0, 1/2) vale N(z) ≤ 1 para todo z?** Por su Corolario 5.4, son exactamente los p en los que el exponente de Hölder de borde a(p) = −log₂(1−p) vale globalmente, con constante uno, para la probabilidad de supervivencia f(·, p).
- **Fuente.** Guha Roy, Peres, Qin & Zuo, *Survival probability in reactive gambling: monotonicity, singularity, and Hölder continuity*, arXiv:2512.10754 (v2), §5, final de la Prop. 5.5: "The remaining question is: for which p ∈ (0, 1/2) does N(z) ≤ 1 hold for every z?"
- **Estado.** Abierta. Ellos prueban, con un certificado entero exacto, que N(2¹³⁰⁰) > 1 para 0,49998 ≤ p < 1/2, y que no saben dónde aparece la brecha por primera vez. OpenAlex: 0 citas, sin trabajos posteriores.
- **Por qué nos sirve.** Es puramente discreto y exacto: N(z) es un polinomio en t con coeficientes enteros, sale de una recursión de dígitos binarios, y una desigualdad N(z) > 1 se certifica con aritmética racional, exactamente nuestro estilo. Además es un problema de ruina (supervivencia de un jugador), de la familia de la Etapa 4. Mi exploración rápida, en punto flotante y con z < 2¹²: el máximo de N está siempre en z = 2¹¹ y crece con t (0,19 en t = 0,15; 0,46 en t = 0,24; 0,55 en t = 1/4). Eso sugiere que el supremo se alcanza sobre potencias de 2, que la respuesta es un umbral p* ∈ (0; 0,49998), y que el problema se reduce a una sola sucesión, g(t) = lim N(2^k).
- **Cuenta exacta-numérica (02/12/2026, inversión de series por FFT hasta z < 2²²).** Para t = 0,2; 0,24; 0,245; 0,249; 0,2499; 0,25 el máximo de N(z) sobre 1 ≤ z < 2²² está **siempre en z = 2^k**, y N(2^k) crece con k y con t. Valores en k = 21: 0,296 (t = 0,2, ya estable); 0,473 (t = 0,24, se estabiliza en ≈ 0,475); 0,527 (t = 0,245); 0,600 (t = 0,249); 0,625 (t = 0,2499, p = 0,49); 0,628 (t = 1/4, todavía creciendo despacio, consistente con N(2¹³⁰⁰) > 1 de los autores). **Conjetura:** (a) sup_z N(z) = g(t) := lim_k N(2^k) para todo t < 1/4; (b) g es continua y creciente, con g(t) → ∞ cuando t → 1/4; (c) por lo tanto N ≤ 1 vale exactamente para p ≤ p*, con p* la única solución de g(p(1−p)) = 1, y los números de arriba ubican p* ∈ (0,49; 0,49998). Ojo: son cálculos en punto flotante y la convergencia cerca de 1/4 es lenta; cualquier afirmación sobre g necesita cotas rigurosas.
- **Primer ataque.** (1) Probar que N(2^k) es creciente en k y que sup_z N(z) = lim_k N(2^k), con una inyección entre particiones binarias. (2) Encontrar la función generatriz de N(2^k) y calcular g(t) con intervalos racionales. (3) Hallar t* = g⁻¹(1) con un certificado exacto a ambos lados del umbral, que se pueda chequear en Lean con `decide`/`norm_num` sobre racionales.
- **Prioridad.** Alta: pregunta explícita de un grupo fuerte (Peres), sin competencia, discreta, con certificados exactos y con un primer paso computable en un día.

### R11. Medidas de riesgo de Meyer que no sean γ-SD-consistentes (2026-12-02)

- **Enunciado.** Fijada una utilidad umbral v, una medida de riesgo monetaria ρ es v-Meyer si es consistente con el orden v-SD, la dominancia por consenso de todos los decisores de utilidad esperada al menos tan aversos al riesgo como v. Pregunta abierta: **¿existe, para alguna v, una medida v-Meyer que no sea γ-SD-consistente para ningún γ ∈ ℝ**, es decir, para ninguna utilidad umbral de aversión absoluta constante (CARA)?
- **Fuente.** Laudage & Liebrich, *Meyer risk measures*, arXiv:2509.24747 (v2, 09/09/2026), §5.1, tras el Teorema 5.8: "Whether there exist v-Meyer risk measures that are not also γ-SD-consistent for some γ ∈ ℝ remains open, although our results tentatively suggest that none do." En las conclusiones dejan abierto también el problema inverso: dada ρ, hallar todas las v para las que es v-Meyer.
- **Estado.** Abierta según los autores, que conjeturan implícitamente que no existen. Preprint reciente; no encontré trabajos posteriores.
- **Por qué nos sirve.** En un espacio de probabilidad finito con loterías de soporte finito, la consistencia con v-SD se reduce a desigualdades lineales sobre la ley, y la existencia de una medida separadora es un problema de factibilidad: un certificado tipo Farkas, como en el proyecto 02. Un contraejemplo en un espacio chico, o la prueba de que no existe (la conjetura "none do"), sería un resultado nuevo y corto.
- **Primer ataque.** Empezar con v CRRA (aversión relativa constante) en un espacio de 3 o 4 estados, discretizando las loterías en una grilla racional. Plantear el LP "ρ monótona, cash-aditiva, consistente con v-SD y que viole la γ-SD-consistencia para cada γ de una grilla" y mirar si es factible. Si es infactible para todo γ, extraer el dual: es la pista para la prueba general.
- **Prioridad.** Media: el enunciado es preciso y conecta con LP/Farkas, pero está lejos de los modelos actuariales concretos, y el caso infinito-dimensional puede no reducirse a lo finito.

### R12. Ruina del jugador con dos patrones arbitrarios: duración esperada (2026-12-02)

- **Enunciado.** Se tira una moneda (posiblemente sesgada). El jugador gana $1 en cada aparición, con solapamientos, del patrón A y pierde $1 en cada aparición del patrón B. Pregunta: **hallar en forma cerrada la duración esperada del juego hasta llegar a +a o −b**, y la ley del tiempo de ruina, para dos patrones arbitrarios. Pozdnyakov resuelve la probabilidad de ruina en ese caso, pero no la duración.
- **Fuente.** Pozdnyakov, *Martingale approach to gambler's ruin problem for correlated random walks*, J. Appl. Probab. (2025), doi:10.1017/jpr.2025.25, arXiv:2501.10302, §6: "The expected time until the gambler's ruin in a game with two arbitrary patterns remains an open question." También deja abiertos la distribución del tiempo de ruina para el paseo correlacionado con demoras y la ruina para el paseo del elefante.
- **Estado.** Abierta en el paper. **Hay que chequear** Chi & Pozdnyakov, *On a variation of gambler's ruin problem*, Statist. Probab. Lett. (2026), doi:10.1016/j.spl.2026.110783: no pude leer el resumen y podría tocar este punto. El caso del elefante tiene trabajo posterior (arXiv:2602.18953, tiempos de escape), no la ruina exacta.
- **Por qué nos sirve.** Es discreto y racional: para a, b y patrones fijos, la duración es la solución de un sistema lineal sobre la cadena "estado del autómata de patrones × fortuna", así que podemos generar tablas exactas y adivinar la forma cerrada antes de probarla. Además los martingalas de patrones (Li, Gerber–Li) son tema clásico de matemática actuarial.
- **Primer ataque.** Calcular con fracciones exactas E[τ] para todos los pares de patrones de longitud ≤ 3 y a, b ≤ 6. Ajustar la estructura de la fórmula de Pozdnyakov (cocientes de "correlaciones" de Conway) y probarla con una martingala de Gerber–Li ampliada con un término lineal en n.
- **Prioridad.** ~~Media-baja~~ **Descartado (chequeo del 02/12/2026): ya está resuelto.** Chi & Pozdnyakov, *On a variation of gambler's ruin problem*, arXiv:2506.00990 (junio de 2025; publicado en Statist. Probab. Lett. 2026, doi:10.1016/j.spl.2026.110783), resuelven, para dos palabras arbitrarias U, D con letras de una cadena de Markov, la probabilidad de llegar a +A antes que a −B *y el tiempo esperado* hasta ese evento, embebiendo el juego en un paseo correlacionado de Mohan (1955). Lo que queda de la §6 de Pozdnyakov (la ley completa del tiempo de ruina con demoras y la ruina del paseo del elefante) es más lejano para nosotros. No atacar.

### R13. Teorema de separación para el orden n-convexo débil, n ≥ 4 (2026-12-02)

- **Enunciado.** Sea X ≤_{n-wcx} Y (orden n-convexo débil): E[X^k] = E[Y^k] para k ≤ n−2 y E[(X−x)₊^{n−1}] ≤ E[(Y−x)₊^{n−1}] para todo x. **Conjetura 5.1:** para n > 2, X ≤_{n-wcx} Y si y sólo si existe Z con X ≤_{(n−1)-cx} Z ≤_{n-cx} Y. Con n = 2 es la separación clásica del orden stop-loss (≤_icx = ≤_st seguido de ≤_cx), y con n = 3 la prueban los autores. La Conjetura 5.2 la extiende a los órdenes "(n,m)-CX", que preservan m momentos.
- **Fuente.** Su, Guan, Zou & Hu, *Separation theorems for increasing convex and weak 3-convex orders on real-valued random variables*, arXiv:2610.37025 (27/10/2026), §5, Conjeturas 5.1 y 5.2. El antecedente es Denuit, Liu & Meyer, *A separation theorem for the weak s-convex orders*, Insurance Math. Econom. 59 (2014) 279–284, doi:10.1016/j.insmatheco.2014.10.008. Su et al. señalan que la prueba de 2014 para n ≥ 4 (Prop. 4.1, con operadores de exceso estacionario y representaciones de Khinchine) "contains notable gaps".
- **Estado.** Abierta para todo n ≥ 4. Los autores dan además un contraejemplo (Ej. 4.2) al orden inverso de la cadena (≤_{2-cx} seguido de ≤_{3-cx}) con n = 3. OpenAlex: 0 citas al 02/12/2026; sin nada en Zenodo.
- **Por qué nos sirve.** Es teoría de órdenes estocásticos de uso actuarial (órdenes s-convexos de Denuit–Lefèvre–Shaked), y sobre un soporte finito la existencia de Z es un problema de factibilidad lineal: la pmf de Z es la incógnita, los momentos dan igualdades y las colas integradas desigualdades. Un contraejemplo se certifica con un dual de Farkas en racionales, que es la técnica del proyecto 02. Si la conjetura es cierta en lo discreto, la prueba probablemente imite la construcción por colas integradas de orden superior que usan para n = 3.
- **Primer ataque.** (1) Para n = 4, generar pares (X, Y) con soporte en {0,…,N}, N ≤ 8, que cumplan X ≤_{4-wcx} Y, y resolver el LP de existencia de Z con soporte en una grilla fina que contenga a los dos soportes (cuidado: el Z verdadero puede necesitar átomos fuera de la grilla, así que un LP infactible es sólo un candidato). (2) Ante un candidato a contraejemplo, probar la infactibilidad para todo Z real con un certificado dual por polinomios (funciones de utilidad con u'' creciente y convexa, etc.). (3) Si nada falla, intentar la construcción de Z "cortando" la (n−1)-ésima cola integrada, como en el caso n = 3.
- **Prioridad.** Media-alta: conjetura explícita y fresca, con un hueco declarado sobre un resultado publicado en IME, pegada a lo que sabemos hacer (LP + certificados); el riesgo es que el caso real (no reticular) necesite análisis fino.

### R14. Monotonía de los determinantes D_n en el modelo de riesgo discreto con prima 2 (conjetura de Grigutis–Jankauskas) (2026-12-02)

- **Enunciado.** W(n) = u + 2n − Σ_{i≤n} Z_i, con Z_i i.i.d. enteros no negativos y h_k = P(Z = k), h₀ > 0. La supervivencia cumple φ(n) = x_n φ(0) + y_n φ(1), con x₀ = 1, x₁ = 0, y₀ = 0, y₁ = 1 y x_n = (x_{n−2} − Σ_{i=1}^{n−1} h_{n−i} x_i)/h₀ (lo mismo para y_n). Sea D_n = x_n y_{n+1} − x_{n+1} y_n. **Conjetura:** para todo n ≥ 0, 1 ≤ D_{2n} ≤ D_{2n+2} y D_{2n+3} ≤ D_{2n+1} ≤ −1. En particular D_n ≠ 0 siempre, que es lo que justifica recuperar φ(0), φ(1) de (7)–(9) sin calcular raíces de la generatriz.
- **Fuente.** Grigutis & Jankauskas, *On 2×2 determinants originating from survival probabilities in homogeneous discrete time risk model*, Results Math. 77 (2022), art. 204, doi:10.1007/s00025-022-01736-y, arXiv:2102.06987, Conjecture 1 (tomada de su ref. [15], que la formuló a partir de cálculos numéricos). Versiones bi-estacionales en Alencenovič & Grigutis, Comm. Statist. Theory Methods (2022), arXiv:2104.14771, Conjeturas 1 y 2.
- **Estado.** Probada sólo si Z no toma valores impares ("almost trivial", Prop. 7), si Z es Bernoulli o geométrica (Thm 2), y en versión asintótica con momentos finitos (Thm 3). Los autores dicen que la monotonía, o incluso la no anulación, de D_n para todo n "seems to be a non-trivial problem". Las 8 citas en OpenAlex (02/12/2026) son del mismo grupo y siguen otros caminos (Vandermonde, raíces de la generatriz); ninguna la prueba. Nada en arXiv ni en Zenodo.
- **Cuenta exacta (02/12/2026).** Con aritmética racional (`fractions`), n ≤ 23, probé 300 leyes al azar con soporte en {0,…,4} y 361 leyes "adversas" con soporte hasta 7, h₀ chico y mucha masa en impares, con E Z a ambos lados de 2. No apareció ningún contraejemplo: las dos cadenas de desigualdades se cumplen en todos los casos. La conjetura parece valer para toda ley con h₀ > 0, no sólo con E Z < 2.
- **Por qué nos sirve.** Es ruina en tiempo discreto con siniestros enteros, recurrencias lineales y álgebra exacta. Es la pieza más concreta de la línea de R3, que pide la no singularidad del sistema general; esta conjetura da la versión fuerte (signo y monotonía) para la matriz 2×2 con prima 2. Una prueba sería una nota corta, y la recurrencia de x_n, y_n se formaliza fácil en Lean.
- **Primer ataque.** (1) Escribir D_{n+2} − D_n en función de los h_k y de x_i, y_i (identidad tipo Casorati o Wronskiano discreto para la recurrencia de orden 2 perturbada), y buscar una suma de términos con signo controlado. (2) Usar la generatriz: Σ x_n sⁿ y Σ y_n sⁿ son racionales en s y G_Z(s), y D_n es un coeficiente de una forma bilineal; probar positividad de coeficientes por un argumento combinatorio (caminos con pesos h_k/h₀). (3) Generalizar la prueba de Bernoulli/geométrica a soportes {0,1,2} con parámetros simbólicos, con Sturm o un CAS.
- **Prioridad.** Alta: enunciado elemental y explícito, abierto desde 2021, sin competencia, con evidencia exacta nuestra a favor y del todo dentro de nuestro terreno (siniestros enteros, recurrencias, racionales).

### R15. Teoremas de Mack del chain-ladder en Lean: insesgadez y no correlación de f̂_j, y el error de estimación (2026-12-02)

- **Enunciado.** Es un resultado clásico sin prueba en Lean (no es investigación abierta). Modelo de Mack: (i) E[C_{i,j+1} | C_{i,1..j}] = f_j C_{ij}; (ii) años de origen independientes; (iii) Var(C_{i,j+1} | C_{i,1..j}) = σ_j² C_{ij}. Hay que formalizar tres cosas:
  - (a) f̂_j = Σ_i C_{i,j+1} / Σ_i C_{ij} cumple E[f̂_j | 𝓑_j] = f_j;
  - (b) los f̂_j son no correlacionados y E[f̂_{j}⋯f̂_{J−1}] = f_j⋯f_{J−1};
  - (c) el MSEP condicional del reserve se descompone en varianza de proceso más error de estimación, con el estimador insesgado de σ_j².

  Aclaración: la fórmula final de Mack para el error estándar es un *estimador* (aproxima el error de estimación), así que se formaliza la descomposición exacta y se declara la aproximación como definición.
- **Fuente.** Mack, *Distribution-free calculation of the standard error of chain ladder reserve estimates*, ASTIN Bulletin 23 (1993). El hueco en Lean está en formal-mathfin issue #594 ("mack's chain ladder: the other two assumptions…", abierto el 25/11/2026, `difficulty:hard`, 0 comentarios): `Insurance/ChainLadder.lean` sólo usa el supuesto (i) (martingala de predicciones, Merz–Wüthrich) y "nothing there uses the other two assumptions".
- **Estado.** Sin PR abierto (búsqueda en el repo, 02/12/2026). Lo ya fusionado (#516, #517, #524, #556) es la completación, la monotonía y el evaluador racional exacto, no los supuestos (ii)–(iii). No encontré otra formalización de Mack en Lean en GitHub.
- **Por qué nos sirve.** Cubre el área de reservas, que el radar no tocaba, y es un canal concreto: un issue abierto en formal-mathfin, donde ya tenemos #665 (Sundt–Jewell) y #86 (Panjer). La parte (a) es un ejercicio de esperanza condicional con denominador 𝓑_j-medible, (b) es inducción sobre j y (c) es álgebra de varianzas condicionales. Todo sale con lo que ya existe en Mathlib (`condExp`, `iIndepFun`).
- **Primer ataque.** (1) Leer `Insurance/ChainLadder.lean` (`IsMackRow`, `chainPrediction`) y armar la estructura del triángulo con filas independientes, como pide el issue. (2) Probar (a) en el caso de soporte finito (`Measure.ofWeights`) y después en general. (3) (b) por inducción hacia atrás en j con la propiedad de torre. (4) Comentar en #594 antes de empezar (lo manda Amadeo, como en #665).
- **Prioridad.** Media-baja para la investigación (es reformalización, y la regla 10 prioriza lo nuevo), pero media como canal: completa un issue `hard` de formal-mathfin dentro de nuestra área y nos da un PR más ahí.

## Agregado por el prover
- 2026-12-03: **R27 (Proyecto 15), actualización.** Corrección de la línea anterior: el umbral de la Prop. 2 es el que ya da la prueba de LTX (su enunciado pierde un factor 2), no una mejora propia. **La versión corregida de la Conj. 4.2 (C1− > C1+ para todo entero k ≥ λ+1) queda probada completa** (Teorema 11): papel, intervalos (exp11, exp12) y Szegő–Watson. Revisión 1 del contraejemplo: correcto, y el Lean es fiel.
- 2026-12-03: **R5 → Proyecto 16** (`16-suma-uniformes-d2`), en exploración. LP primal independiente: ninguna escalera de 1/8, 1/12 o 1/16 viola la cota, y la búsqueda local en 1/40 y 1/48 tampoco encuentra violaciones [N]. Conjetura [C]: alcanzan certificados convexos de dos bisagras. Sin prueba.
- 2026-12-03: **R27 → Proyecto 15** (`15-stein-poisson-colas`). La Conj. 4.2 de Liu–Xia es falsa (λ = 3/2, k = 2: G = 2,75e^{−3/2} − 12,5e^{−3} < 0 ⟺ e³ < (50/11)²) [D]. La versión corregida C1− > C1+ para k ≥ λ+1 queda probada para k ≥ [(λ+1) + √((5λ+1)(λ+1))]/2, la mitad del umbral de Lu–Tan–Xia [D]. Falta la ventana central, donde el margen tiende a π/2 − 4/3 [N]. R10: p* < 0,4993 certificado con enteros exactos; Conjetura A reducida a H_j ≥ 0 [N].
- 2026-12-02: **R23, avance parcial** (Proyecto 13). La cota inferior ‖p∗q − u‖₁ ≥ (4√3−6)/(2n−1) ≈ 0,928/(2n−1) vale para todo n ≥ 2 (extremos, centro y AM-GM), en Lean sin `sorry`. La conjetura (constante 1) sigue abierta; no hay contraejemplos para n ≤ 10.
- 2026-12-02: **R26 respondido en parte** (Proyecto 14). Con un siniestro efectivo y regla monótona arbitraria, la MLR vale (argumento de ventanas). Con varios siniestros falla, incluso con Poisson: K = 4, +1 con un siniestro y al tope con ≥ 2, π(4)/π(3) = 1 − 2λ + O(λ²). Ambos en Lean sin `sorry`. El caso uniforme +h por siniestro queda como conjetura [N]. El Ej. 7 del paper ya tenía una falla, pero con una ley de siniestros no MLR.
- 2026-12-02: **R22 respondido afirmativamente** (Proyecto 12, `proyectos/12-supermodular-comonotono-d2/TEOREMA.md`). En d = 2, (X^ct,Y^ct) ≤_sm (X,Y) ≤_sm (X^co,Y^co) sin media finita, vía potenciales de Rockafellar Borel y el corolario de Simons. Núcleo en Lean sin `sorry`. Corolario: X^ct ≤_sm X en toda dimensión. Sigue abierto si ≤_sm = ≤_sm^◇ en (L⁰)² para pares no extremos.
- 2026-12-02: **R25 resuelto afirmativamente** (Proyecto 11, `proyectos/11-bienestar-reaseguradores/TEOREMA.md`). En Liang–Xia–Zou el bienestar de los dos reaseguradores decrece estrictamente en λ₁ y en λ₂. Forma cerrada f_i* = −σ²δ₀²δ_iθ_j²(T−t)/(2BC); prueba sin derivadas y Lean sin `sorry`. Además, la fórmula (4.1) del paper tiene un error: le falta un δ₀, y con ella la monotonía falla en ≈ 30 % de casos. (R24, nota de la revisión: el método es de Beyer–Waterman 1977; lo nuevo es el cierre, el Lean y la recíproca.)
- 2026-12-02: **R21 resuelto negativamente** (Proyecto 09, `proyectos/09-afpo-orden-convexo/TEOREMA.md`). La Conj. 5.3 de Niakh es falsa: contraejemplo exacto con σ = (1, 2), S ∈ {2, 12, 72} y S̃ ∈ {2, 72}, que falla para los dos participantes, en Lean sin `sorry`. Además, obstrucción general por los extremos compartidos del soporte, y para n = 2 la conjetura vale para todos los pools ⇔ CRRA con el mismo σ [D]. Falta: PDF de EAJ, revisión y la pregunta con soportes [0, ∞).
- 2026-12-02: **R24 resuelto afirmativamente** (Proyecto 10, `proyectos/10-ruina-condicionada-simetria/TEOREMA.md`). La Conj. 2.9 de Lorek–Markowski es verdadera: r^i w'(n,i) = r^N w(n,i), y las cadenas condicionadas son idénticas; en Lean sin `sorry`. Recíproca: las cadenas coinciden ⇔ r constante; la ley de W desde un solo arranque no la fuerza (N = 4). Falta: Beyer–Waterman y Lengyel, y revisión.
- 2026-12-02: **Teorema A demostrado en papel** (Proyecto 02, `teorema_L2.md`): pmf decrecientes en {0,1,2} ⇒ existe la suma mínima convexa (excluyente o de dos puntos), para todo n. Falta: revisión de Amadeo; eventual Lean (Hoffman es pesado; alternativa: certificados por instancia).
- 2026-12-02: **Conjetura H refutada** para marginales arbitrarias (L = (5,4,3), c = 5; exp35). Próximo: chequear DJM2 (sólo decrecientes) con L ≥ 5 y extender la construcción por capas (de arriba hacia abajo) a L = 3.
- 2026-12-02: **R9 resuelto como caracterización** (Proyecto 04, `proyectos/04-credibilidad-panjer/TEOREMA.md`): con efecto común y severidad de escala log-cóncava en escala log (índice ν; Gamma(κ): ν = κ), el orden de credibilidad completo vale para toda previa ⇔ q_n(r)/r^ν no decreciente; en la (a,b,0), a/r^ν y (a+b)/r^ν. Con R no acotado sólo la Poisson; la BN falla siempre (contraejemplo exacto certificado en Lean). Falta: revisión de Amadeo; conjetura de falla con previa Gamma y κ < 1.
- 2026-12-02: **R2 resuelto** (Proyecto 05, `proyectos/05-pesos-san-petersburgo/TEOREMA.md`): X ≤_st Σθ_iX_i (San Petersburgo i.i.d.) ⇔ todo θ_i > 0 es potencia 2^{-k} (Kraft); la ⊆ sale por déficit diádico en la cola, con umbral testigo explícito. Además X̄_k ≤_st X̄_ℓ ⇔ ℓ/k potencia de 2, y fórmula exacta para n = 2. Casos en Lean. Falta: revisión; Lean general.

- 2026-12-02: **R14 demostrada y formalizada** (Proyecto 03, `proyectos/03-determinantes-ruina-discreta/`). Conjetura de Grigutis–Jankauskas: D_{j+1} = −D_j (1−σ_j)/h₀ con (1−σ_j)/h₀ ≥ 1, para toda ley con h₀ > 0. Está en Lean sin `sorry` (`lean/DeterminantesRuina.lean`). Por el mismo camino (Teorema G, cadenas matadas que suben ≤ κ por paso): queda probada la conjetura κ×κ de Coffman (VU); queda probada la Conjetura 2 bi-estacional de Alencenovič–Grigutis; y su Conjetura 1, tal como está impresa en arXiv v1, tiene un error de signo (D₀ = −(1+a+b+s₀)/s₀ < −1), mientras que la versión corregida queda probada. Borrador de nota: `nota/determinantes_ruina.tex`. R3 sigue abierta: hay que probar que el sistema por raíces equivale al de primera entrada.
### R16. Cotas exactas de E[X₁⋯X_d] con marginales dadas cuando fallan las condiciones de paridad, y el caso discreto (2026-12-02)

- **Enunciado.** Dadas las marginales F₁,…,F_d, que toman valores positivos y negativos, hallar M_d = sup E[X₁⋯X_d] y m_d = inf E[X₁⋯X_d] sobre todos los acoplamientos. La cota universal M_d ≤ E[∏ G_i(U)] (G_i el cuantil de |X_i|, acoplamiento comonótono de los módulos) se alcanza si y sólo si el vector de "sesgo de signo" p_u cae en el politopo de paridad par para casi todo u (para m_d, el impar). **Abierto:** (a) calcular M_d, m_d y los acoplamientos óptimos cuando esa condición falla; (b) extender la teoría a marginales discretas.
- **Fuente.** Blier-Wong & Chen, *Sharp bounds for products of dependent random variables*, arXiv:2604.22667 (v2, 06/09/2026), conclusión: "Determining the exact extremal expected products in such cases, together with the dependence structures of the associated optimal couplings, remains an open problem. … Extending these results to discrete marginals is another interesting open direction."
- **Estado.** Abierto. Ellos resuelven el caso alcanzable y dan cópulas explícitas para d = 3, 4. Antecedente: Bernard, Chen, Rüschendorf & Vanduffel, *Coskewness under dependence uncertainty*, Statist. Probab. Lett. 199 (2023) 109853. No encontré trabajos posteriores en arXiv ni con búsqueda web (OpenAlex no respondió por límite de consultas el 02/12/2026; volver a chequear Zenodo).
- **Por qué nos sirve.** Con marginales discretas de soporte finito el problema es un transporte multimarginal: un LP con la ley conjunta como incógnita, d restricciones de marginal y el producto como costo. Se resuelve exacto en racionales y el valor óptimo se certifica con el dual, que es nuestra técnica (proyecto 02, Farkas). Además es una medida de dependencia actuarial: los productos son la base de los co-momentos (coasimetría, cocurtosis) y del riesgo de modelo bajo incertidumbre de dependencia.
- **Primer ataque.** (1) d = 3 con marginales en {−2,−1,1,2} o similares, elegidas para que falle la condición de paridad: resolver el LP exacto, mirar la estructura del óptimo (¿comonótono por bloques de signo?) y conjeturar una fórmula. (2) Caso de Bernoulli simétricas ±1, donde el problema se reduce a correlaciones de orden d en el politopo de correlaciones (la "parity polytope" de LP-decoding). (3) Probar la fórmula por dualidad, exhibiendo los potenciales duales.
- **Prioridad.** Media-alta: hueco declarado y fresco, de incertidumbre de dependencia, y su versión discreta es exactamente un LP certificable, la clase de problema que mejor resolvemos.

### R17. Ciclos no transitivos de patrones con moneda sesgada en carreras independientes (Riis–Paterson, Pregunta 44) (2026-12-02)

- **Enunciado.** Cada jugador observa su propia sucesión i.i.d. de una moneda con P(cara) = p ≠ 1/2, y gana quien ve primero su patrón (los empates se sortean). **Pregunta:** ¿existen siempre, para todo p ≠ 1/2, tres patrones finitos A, B, C que formen un ciclo no transitivo (A le gana a B, B a C y C a A)? Si es así, ¿cómo depende de p la longitud mínima max{|A|, |B|, |C|}?
- **Fuente.** Riis & Paterson, *Coin flipping and waiting times paradoxes: why fair coins are exceptional*, arXiv:2601.16580 (v2), §VII, Open Question 44. Su teorema principal: la concordancia universal entre media del tiempo de espera y probabilidad de ganar vale si y sólo si p = 1/2.
- **Estado.** Abierta. Ellos certifican ciclos con algebraicos exactos sólo en ciertos intervalos de p, con patrones de longitud ≤ 8. No encontré trabajos posteriores.
- **Por qué nos sirve.** Los tiempos de espera de patrones tienen generatrices racionales (Li, Gerber–Li: martingalas de patrones, un tema actuarial clásico), y las probabilidades de victoria son funciones racionales de p. Un ciclo para un intervalo de p se certifica con aritmética exacta y aislamiento de raíces, verificable en Lean. Comparte maquinaria con R12 (ruina con dos patrones).
- **Primer ataque.** (1) Reproducir su censo para longitudes ≤ 8 y dibujar el conjunto de p ∈ (0, 1/2) cubierto por algún ciclo. (2) Mirar si los huecos se cierran al subir la longitud, y buscar una familia paramétrica de ciclos (por ejemplo A = H^k T, B = T H^{k−1}, …) que cubra p → 1/2 y p → 0. (3) Si alguna región resiste, buscar una obstrucción, una desigualdad de transitividad para p chico.
- **Prioridad.** Baja-media: preciso, exacto y certificable, pero lejos del núcleo actuarial. Sirve más como problema satélite de R12.

### R18. Inf-convolución contramonótona de medidas de distorsión heterogéneas con agentes aversos al riesgo (2026-12-02)

- **Enunciado.** Agentes con medidas de distorsión ρ_{h_i}, h_i cóncavas (aversos al riesgo) y distintas. La inf-convolución contramonótona □⁻ ρ_{h_i}(X) es el ínfimo de Σ ρ_{h_i}(X_i) sobre las asignaciones X = Σ X_i con (X_i) contramonótonas. **Problema:** hallar una fórmula cerrada (o una caracterización) de □⁻ ρ_{h_i}, y saber cuándo coincide con la inf-convolución sin restricciones, que en este caso es la comonótona, ρ_{min h_i}.
- **Fuente.** Ghossoub, Ren & Wang, *Counter-monotonic risk sharing with heterogeneous distortion risk measures*, arXiv:2412.00655 (v2, 10/03/2026), Conclusión: con h_i cóncavas, "finding a closed-form characterization of the counter-monotonic inf-convolution becomes challenging, and it is not our focus in this paper". Sólo dan una condición suficiente para la igualdad. El caso homogéneo está en Lauzier, Lin & Wang, arXiv:2407.16099.
- **Estado.** Abierto según los autores. No encontré trabajos posteriores en arXiv; Blier-Wong & Lauzier (arXiv:2604.24546, 2026) tratan la mejora comonótona con restricciones, no esto. OpenAlex y Zenodo no se pudieron chequear (error 429 el 02/12/2026).
- **Por qué nos sirve.** Con X discreta de soporte finito, una asignación contramonótona se describe por cuál agente carga cada "escalón" del cuantil, que es una estructura combinatoria finita, y ρ_h de una ley discreta es una suma ponderada por diferencias de h. El problema se vuelve una optimización finita que podemos resolver exacto y mirar en racionales para conjeturar la fórmula. Además, la contramonotonía es la estructura extrema del proyecto 02, y el problema toca reparto de riesgo y seguros P2P.
- **Primer ataque.** (1) Dos agentes, X con 3 o 4 átomos y h₁, h₂ cóncavas lineales por tramos con coeficientes racionales: enumerar las asignaciones contramonótonas (las de Lauzier–Lin–Wang son "uno se lleva la cola de arriba, el otro la de abajo, más constantes") y calcular el ínfimo exacto. (2) Conjeturar una fórmula de tipo "distorsión de rango" para □⁻ y probarla con el argumento de reordenamiento de su Teorema 1.
- **Prioridad.** Media: hueco declarado por un grupo central (Wang), discreto en su versión finita, pero cercano a un área muy trabajada en este momento.

### R19. Estabilidad bajo inf-convolución de ΛVaR con capacidades y Λ no monótona (2026-12-02)

- **Enunciado.** Para una capacidad w y Λ: ℝ → [0,1], ΛVaR_w(X) = inf{x : w(X ≤ x) ≥ Λ(x)} (la versión robusta de ΛVaR). Liu y Schied prueban que, con Λ monótona, la inf-convolución de varias ΛVaR_{w_i} vuelve a ser una ΛVaR bajo una capacidad (vía familias de "downsets"). **Pregunta:** ¿vale lo mismo para Λ no monótonas?
- **Fuente.** Liu & Schied, *Lambda Value-at-Risk under ambiguity and risk sharing*, arXiv:2511.00717 (01/11/2025), §7: "whether this property holds for non-monotone Λ remains an open question and warrants further investigation".
- **Estado.** Abierta. Con w una probabilidad, Liu (Math. Oper. Res. 50(1), 2025, 313–333) ya da la inf-convolución para Λ generales. Bellini & Liebrich (arXiv:2608.07122, 2026) estudian Λ-cuantiles no monótonas, con cerradura bajo ínfimos *puntuales* de Λ (Prop. 4.1), pero no la inf-convolución de reparto de riesgo bajo capacidades. Sin otros trabajos posteriores en arXiv.
- **Por qué nos sirve.** En un espacio finito Ω, las capacidades son funciones de conjunto finitas, y tanto ΛVaR_w como la inf-convolución se calculan por enumeración. Un contraejemplo (una inf-convolución que no sea de la forma ΛVaR_w para ningún par (Λ, w)) se busca y se certifica en racionales. Es un resultado de "sí o no" con destino natural (IME, SPL).
- **Primer ataque.** |Ω| = 3 o 4, dos agentes, Λ con un solo "pico" (no monótona) y w = probabilidades no aditivas sencillas, como las distorsionadas g∘P. Calcular la inf-convolución en una grilla de X y testear si existe (Λ, w) que la represente, lo que es un problema de factibilidad. Si siempre existe, intentar la prueba adaptando la representación por downsets.
- **Prioridad.** Baja-media: pregunta explícita y de respuesta binaria, pero técnica, de nicho y más lejos del núcleo actuarial.

### R20. Peor caso de RVaR con media y varianza dadas bajo DFR u otras nociones de envejecimiento (2026-12-02)

- **Enunciado.** Dadas la media μ (y la varianza σ²) de una pérdida X ≥ 0 cuya ley es DFR (tasa de falla decreciente), o NBU/NWU, IFRA, etc., hallar sup e inf de RVaR_{α,β}(X) y las leyes extremas. Su, Hu y Zou lo resuelven bajo IFR.
- **Fuente.** Su, Hu & Zou, *Extreme-case Range Value-at-Risk under increasing failure rate*, arXiv:2506.23073 (29/06/2025), conclusión: "How to find the extreme-case RVaR under the mean/variance ambiguity sets of distributions with DFR property or other ageing notions?", con la sugerencia de partir de las cotas de Barlow–Marshall (1964).
- **Estado.** Abierta, pero los autores la declaran "focus of our ongoing research": **riesgo real de que salga pronto**. En arXiv no hay nada posterior (búsqueda "decreasing failure rate" con riesgo/peor caso, 02/12/2026).
- **Por qué nos sirve.** Tiene una versión discreta natural que ellos no plantean: pérdidas enteras con supervivencia log-convexa (DFR discreta) o log-cóncava (IFR discreta, como en Ai, Karagiannis, Kuželka & Pelekis, arXiv:2610.24726). Para soportes chicos se puede explorar exacto; la restricción de forma no es lineal, pero las leyes extremas suelen ser geométricas truncadas por tramos, que es una familia finita para enumerar.
- **Primer ataque.** Caso DFR continuo con sólo media: conjeturar que el extremo es una mezcla de una masa en 0 y una exponencial (como en las cotas de Barlow–Marshall) y verificarlo para el VaR; después pasar a RVaR integrando cuantiles.
- **Prioridad.** Baja-media: enunciado claro y actuarial (envejecimiento, stop-loss), pero con competencia anunciada por los mismos autores.
- **R3 (02/12/2026, prover del proyecto 03).** Hay una prueba en papel de la Conjetura 1 de Grigutis–Petkelis (arXiv:2607.11275): la matriz (2.7) es no singular bajo E S_N < 0 y m_j ≤ 0. La prueba combina división en el álgebra de Wiener, primera entrada (Teorema G) y la cuenta de raíces por Rouché. Además, el Lema 1 impreso tiene una errata de índices. Está en `proyectos/03-determinantes-ruina-discreta/R3_PRUEBA.md` y falta revisión independiente.

### R21. Estática comparativa en orden convexo de las reglas AFPO de reparto de riesgo: la conjetura de Niakh es falsa (2026-12-02)

- **Enunciado.** Reglas "non-olet" h_i(S), con Σ h_i = S, que son Pareto óptimas para desutilidades v_i y actuarialmente justas: E[h_i(S)] = E[X_i] (AFPO). **Conjetura 5.3:** si S = ΣX_i, S̃ = ΣX̃_i con E X_i = E X̃_i para todo i y S ≤_cx S̃, entonces h_i(S) ≤_cx h̃_i(S̃) para todo i.
- **Fuente.** Niakh, *A fixed point approach for computing actuarially fair Pareto optimal risk-sharing rules*, Eur. Actuar. J. 15(1) (2025; online 2024), doi:10.1007/s13385-024-00405-4, arXiv:2303.05421, §5.2, Conjetura 5.3. Allí la prueba sólo se da en un ejemplo Gamma con dos participantes (Prop. 5.4). No pude leer la versión publicada (está detrás de un muro de pago); hay que confirmar que la conjetura sigue ahí.
- **Estado.** Abierta en la literatura: en arXiv no hay trabajos posteriores sobre AFPO. **Nuestra cuenta (02/12/2026) la refuta.**
  - **Cálculo.** Con v_i(s) = s^{1+γ_i}/(1+γ_i), la regla Pareto óptima cumple λ₁h₁^{γ₁} = λ₂h₂^{γ₂} punto a punto, y λ₁/λ₂ se fija por la justicia actuarial. S̃ se arma con una dispersión que preserva la media de S.
  - **Prueba al azar.** Con leyes discretas al azar, la conclusión falla para algún participante en la mayoría de los casos: en 1500 pruebas falla 680 veces para el participante 1 y 615 para el 2.
  - **Ejemplo concreto.** γ₁ = 1, γ₂ = 3, E X₁ = 3,476, S ∈ {3, 19} con probabilidades (0,34; 0,66), S̃ ∈ {3, 10, 28} con (0,34; 0,33; 0,33). Así S ≤_cx S̃, con la misma media 13,56.
  - **Por qué falla.** El mínimo de h₂(S) es 2,9484, menor que el mínimo de h̃₂(S̃), 2,9617. Entonces h₂(S) ≤_cx h̃₂(S̃) es imposible: el mayor en orden convexo tiene que tener ínfimo esencial menor o igual. El mecanismo es que, al dispersar S, cambian los pesos λ que exige la justicia actuarial, y eso mueve la regla también en los estados que no se tocaron.
- **Por qué nos sirve.** Refutar una conjetura publicada en EAJ con un contraejemplo de dos átomos es exactamente nuestro estilo. Con γ₂ = 2γ₁ las ecuaciones son algebraicas (h₂² = r·h₁ y h₁ + h₂ = s), así que el contraejemplo se puede certificar en aritmética exacta (algebraicos de grado bajo, o racionales eligiendo bien los parámetros) y verificar en Lean. Después queda la pregunta positiva: ¿bajo qué condiciones vale? Por ejemplo, desutilidades homogéneas (γ₁ = γ₂, que da la regla proporcional y sí cumple) o S̃ obtenido dispersando cada X_i.
- **Primer ataque.** (1) Fijar un contraejemplo "limpio" con γ₁ = 1, γ₂ = 2 y átomos enteros, y certificarlo con cotas racionales del peso λ (intervalo que garantiza el signo del ínfimo). (2) Escribir una nota corta: contraejemplo y condición suficiente (homogeneidad, o la versión "por participante" X_i ≤_cx X̃_i). (3) Mandar el borrador a Amadeo para que decida si se lo escribe a Niakh y a Denuit.
- **Prioridad.** Alta: es un resultado nuevo ya casi listo, discreto y exacto, que refuta una conjetura publicada y da una nota rápida. Antes, confirmar en la versión de EAJ que la conjetura no fue retirada.

### R22. ¿Vale la cota comonótona en orden supermodular sin media finita en dimensión 2? (2026-12-02)

- **Enunciado.** Sea (X, Y) arbitrario, con medias posiblemente infinitas, y (X^co, Y^co) su versión comonótona. **Pregunta:** ¿vale E[φ(X, Y)] ≤ E[φ(X^co, Y^co)] para toda φ supermodular tal que las dos esperanzas sean finitas? (Es la relación (2) del paper.) Más en general: ¿coinciden en (L^∞)², (L¹)² y (L⁰)² los distintos órdenes supermodulares, definidos con esperanzas "finitas" o "bien definidas" y con o sin acotación de φ? Los autores sospechan que sí.
- **Fuente.** Côté & Wang, *On convex order and supermodular order without finite mean*, Insurance Math. Econom. 128 (2026), doi:10.1016/j.insmatheco.2026.103234, arXiv:2502.17803, §1 ("many questions remain open, including whether (2) holds when d = 2") y §5 ("we do not know if [los órdenes supermodulares] all render the same partial ordering… We suspect this could be the case").
- **Estado.** Abierta. Con d ≥ 3 la relación (2) es falsa (su Ejemplo 1: tres uniformes con 1/X + 1/Y y φ separable). En d = 2 prueban la cota para la versión acotada (Tchen) y que no hay contraejemplo con φ separable (Corolario 1). Sin trabajos posteriores en arXiv.
- **Por qué nos sirve.** Es orden convexo y comonotonía, el corazón del proyecto 02, con medias infinitas, el terreno de R2 (San Petersburgo). Un contraejemplo debería usar marginales de cola pesada y una φ supermodular no acotada, no separable. Con marginales discretas (por ejemplo, de tipo San Petersburgo) todo se reduce a sumas sobre una grilla, donde las series se pueden controlar exacto.
- **Primer ataque.** (1) Buscar un contraejemplo con X, Y discretas de media infinita y φ(x, y) = g(x)·h(y) con g, h crecientes (supermodular) que haga finitas ambas esperanzas por cancelación de signos: probar con φ = (x − a)(y − b) "recortada". (2) En la otra dirección, intentar la prueba aproximando φ por funciones supermodulares acotadas y controlando las colas con la finitud de ambas esperanzas (el punto delicado es la convergencia monótona sin integrabilidad).
- **Prioridad.** Media: pregunta precisa de Wang en IME, en nuestro tema central, pero de análisis fino (integrabilidad) más que de cálculo exacto.

### R23. Dados cargados: distancia L¹ mínima de una convolución p∗q a la uniforme (2026-12-02)

- **Enunciado.** Sean p, q leyes en {0,…,n−1} (dos "dados cargados" de n caras) y u la uniforme en {0,…,2n−2}. **Conjetura 4.7:** para n ≥ 3, min_{p,q} ‖p∗q − u‖₁ = 1/(2n−1). La cota superior se alcanza con p = ½(1,0,…,0,1) y q(t) = (t, 2,…, 2, 3−t)/(2n−1), con t ∈ [1,2].
- **Fuente.** Metya & Mukherjee, *Approximate uniformity in finite convolution models*, arXiv:2609.38243 (20/09/2026), §4, Conjetura 4.7: "a lower bound still needs to be proven. We conjecture that this is the lower bound too". El problema clásico de fondo (la suma de dos dados cargados nunca es uniforme) y Asgarli, Hartglass, Ostrov & Walden, *A fair shake* (Amer. Math. Monthly, 2024) tratan otras distancias o variantes.
- **Estado.** Abierta. En el mismo paper resuelven los casos L², Wasserstein-1 y KL con un factor Bernoulli, pero no este. Sin trabajos posteriores en arXiv.
- **Cuenta (02/12/2026).** Probé con LP alternados: para p fijo, minimizar en q es un LP, y viceversa. Usé 300 arranques por n, con n = 3,…,8. El mínimo hallado queda siempre levemente por encima de 1/(2n−1), con cocientes entre 1,0003 y 1,016; nunca por debajo. Es consistente con la conjetura, aunque el método sólo da óptimos locales.
- **Por qué nos sirve.** Es una desigualdad discreta con sabor a LP: para p fijo es un LP, así que una cota inferior global se puede buscar como certificado dual parametrizado en p, o con una relajación de momentos o SOS de grado 2 del problema bilineal. Para n chico, el certificado exacto en racionales se verifica en Lean. Es lejana a lo actuarial (es convolución de leyes discretas, como en Panjer), pero buena para la línea de certificados.
- **Primer ataque.** (1) n = 3: resolver el problema bilineal exacto por ramificación sobre los signos de (p∗q − u)_k y en cada rama un problema polinomial chico. (2) Conjeturar el certificado dual (pesos y_k ∈ [−1,1] con Σ y_k(p∗q − u)_k ≥ 1/(2n−1)) a partir de los óptimos numéricos y probarlo en general.
- **Prioridad.** Baja-media: preciso, discreto, certificable y sin competencia visible, pero lejos del núcleo actuarial.
- **(Prover R13, 02/12/2026) Proyecto 07: Conjetura 5.1 de Su–Guan–Zou–Hu refutada para n = 4.**
  - Contraejemplo: X = (3/50, 0, 11/20, 1/100, 19/50, 0) e Y = (0, 111/400, 0, 119/200, 1/20, 31/400) en {0,…,5}. Vale X ≤_{4-wcx} Y, pero no existe Z con X ≤_{3-cx} Z ≤_{4-cx} Y.
  - Certificado de Farkas con racionales chicos, válido en todo ℝ. Lean `proyectos/07-separacion-n-convexo/lean/Contraejemplo.lean`: sin `sorry` y con axiomas estándar, para toda medida de probabilidad en ℝ.
  - Pendiente: n ≥ 5, la Conj. 5.2, cotejar el enunciado de Denuit–Liu–Meyer 2014 y una revisión independiente.
- **(Prover R13, cont., 02/12/2026) Proyecto 07:**
  - la Conj. 5.1 también es falsa para n = 6 y n = 8 (Lean `ContraejemploN6.lean`, `ContraejemploN8.lean`);
  - la Conj. 5.2 cae en (4,2), (4,1), (4,3,2) y (4,3,1);
  - la corrección "supp X ⊂ [min Y, max Y]" es falsa (Lean `Casco.lean`);
  - con n = 5 y n = 7 no aparece ningún contraejemplo. Conjetura: vale si n es impar y falla si n es par; probar n = 5 es el paso siguiente.
- **(Prover R13, cont. 3, 02/12/2026) Proyecto 07:**
  - la Conj. 5.1 es falsa para **todo n par ≥ 4** (Teorema 6: familia explícita vía el lema del toque; el miembro n = 4 en Lean);
  - para n impar sólo se afirma que no se encontraron contraejemplos con n = 5 y 7; el Teorema 4 (no hay certificado) y la dualidad en compactos están listos, y falta una cota uniforme.
- **R10 (02/12/2026, prover; proyecto 06).** Probado: el umbral existe y t* ≥ 1/24; N(2z) ≥ N(z); g = lím N(2^k) = Σc_n tⁿ con c_n explícitos; criterio de supersolución. Numérico, en punto flotante con factores de seguridad: N(2^{10301}) > 1 en p = 0,4993, así que p* < 0,4993 (el paper tenía 0,49998). Conjetura A: sup N = g, con lo que p* ≈ 0,4992. Falta un certificado con enteros, una cota superior rigurosa y la prueba de la Conjetura A.
- **(Prover, 02/12/2026) R16 → proyecto 08 (`08-productos-dependientes`).**
  - Teorema 1 [D]: con marginales de signo ±c_i, M_d y m_d tienen fórmula cerrada (distancia al politopo de paridad).
  - Caso continuo con falla de paridad: el LP reproduce los BRA del paper, y el óptimo rompe la comonotonía de los módulos (estructura de "tres patas") [N].
  - Siguiente: conjeturar las patas y certificarlas por dualidad.

### R24. Ruina del jugador condicionada: simetría en p y q de la duración condicional (2026-12-02)
- **Enunciado.** Lorek y Markowski estudian una cadena de nacimiento y muerte en {0,…,N}, absorbente en 0 y en N, con probabilidades p(i) de subir y q(i) de bajar, donde p(i)+q(i) ≤ 1 y el cociente r = q(i)/p(i) es constante.
  - Llaman W_{0:i:N} al tiempo que se tarda en llegar a N partiendo de i, condicionado a que se llegue a N antes que a 0.
  - Su Conjetura 2.9 dice que la **distribución** de W_{0:i:N} no cambia al intercambiar p con q.
  - Ellos prueban sólo que la esperanza no cambia. Beyer–Waterman (1977) lo probaron para p y q constantes con p+q = 1, y Lengyel (2009) para p+q < 1.
- **Fuente.** P. Lorek, P. Markowski, "Conditional Gambler's Ruin Problem with Arbitrary Winning and Losing Probabilities with Applications", *Methodology and Computing in Applied Probability* 27(3) (2025), doi:10.1007/s11009-025-10181-7 (acceso abierto), arXiv:1812.00687.
  - El 02/12/2026 se verificó en la página de Springer que la versión publicada sigue enunciando la Conjetura 2.9 como abierta.
  - En arXiv no aparece ningún trabajo posterior que la resuelva.
- **Estado.** **La resolvimos nosotros (afirmativamente) con una transformada h de Doob.** El argumento:
  - Sea ρ = q/p. Condicionar a llegar a N antes que a 0 da otra cadena, con p̃(i) = p(i)h(i+1)/h(i) y q̃(i) = q(i)h(i−1)/h(i). Acá h(i) ∝ 1−ρ^i es la probabilidad de llegar a N antes que a 0; vale porque ρ no depende de i.
  - Intercambiar p con q cambia ρ por 1/ρ, y entonces h'(i) ∝ 1−ρ^{−i} ∝ ρ^{−i}h(i).
  - Con eso, p̃'(i) = q(i)ρ^{−1}h(i+1)/h(i) = p̃(i), y de la misma forma q̃'(i) = q̃(i). La probabilidad de quedarse quieto es 1−p(i)−q(i) en los dos casos, así que tampoco cambia.
  - Las dos cadenas condicionadas son **idénticas**. Por lo tanto coincide la ley de toda la trayectoria condicionada, no sólo la de W_{0:i:N}.
  - Control numérico: 200 casos al azar, con N ≤ 8 y p(i), q(i) que varían con i, dan una diferencia máxima de 2·10⁻¹⁶ entre las dos distribuciones (`gr.py` en el scratch).
- **Por qué nos sirve.** Es una conjetura publicada en 2025 que cae en pocas líneas, y es ruina discreta, que es nuestro terreno.
  - La prueba es corta de formalizar en Lean: alcanza con álgebra de cadenas finitas y la identidad de la transformada h.
  - Sirve como "victoria rápida" para un comentario o una nota breve. También alcanza con un mail a los autores (borrador en `correspondencia/`, lo manda Amadeo).
- **Primer ataque.** Escribir la prueba con cuidado, en particular los bordes i = 1 e i = N−1 y el caso ρ = 1, donde h(i) ∝ i.
  - Mirar si el argumento dice algo cuando r(i) varía con i: la condición es que h'/h sea geométrica.
  - Buscar en Beyer–Waterman y Lengyel si ya usan la transformada h, que es posible para p constante.
  - Decidir entre una nota de dos páginas, con la generalización si sale, o sólo el aviso a los autores.
- **Prioridad.** Media: es un resultado nuevo con poco esfuerzo, pero es casi trivial y conviene presentarlo como observación corta.

### R25. Bienestar de los reaseguradores en el juego de reaseguro de dos capas: monotonía en el grado de competencia (2026-12-02)
- **Enunciado.** Liang–Xia–Zou plantean un mercado con una aseguradora y dos reaseguradores. Hay un juego de Stackelberg entre la aseguradora y cada reasegurador, y un juego de Nash entre los dos reaseguradores, que tienen preferencias por desempeño relativo con grados de competencia λ1, λ2.
  - El equilibrio es único y constante, en forma semicerrada.
  - Los autores **conjeturan** que la función de valor de equilibrio de cada reasegurador es decreciente en λ1 y en λ2, es decir que la competencia baja el bienestar de ambos.
  - Prueban la afirmación análoga para la aseguradora (Corolario 3.7). La de los reaseguradores **sólo la confirman numéricamente** (Sección 4, ecs. (4.1)–(4.3), Figs. 12–13).
- **Fuente.** Z. Liang, Y. Xia, B. Zou, "A two-layer stochastic game approach to reinsurance contracting and competition", *Insurance: Mathematics and Economics* 119 (2024), doi:10.1016/j.insmatheco.2024.09.002, arXiv:2405.06235. La frase está en la Sección 3: "we conjecture that … the reinsurers' welfare decreases when competition intensifies. We analytically prove the former conjecture below and numerically confirm the latter".
- **Estado.** Abierta según el paper. En arXiv no aparece un trabajo posterior de los autores que la pruebe; no se revisaron las citas en Crossref.
- **Por qué nos sirve.** Es una desigualdad entre funciones explícitas: los exponentes f_i(t) son lineales en (T−t), con coeficientes algebraicos en los parámetros.
  - Probarla es álgebra y análisis de signos. Puede salir con reducción a polinomios y certificados SOS, o directamente.
  - Es formalizable y tiene audiencia en IME.
- **Primer ataque.**
  - Bajar la versión publicada y transcribir los coeficientes de f_1 y f_2: la extracción del PDF de arXiv quedó ilegible en las fórmulas.
  - Derivar respecto de λ_j y reducir el signo a una desigualdad polinomial en el dominio de existencia (condición del Teorema 3.4).
  - Explorar numéricamente en todo el dominio antes de intentar la prueba, por si hay contraejemplos fuera de los parámetros de las figuras.
- **Prioridad.** Baja-media: es concreta y probablemente accesible, pero el interés es acotado a un modelo puntual.

### R26. Bonus-malus: razón de verosimilitud monótona de las probabilidades estacionarias con reglas no uniformes y varios siniestros (2026-12-02)
- **Enunciado.** Se toma un bonus-malus con clases 0,…,K, donde la clase más alta tiene la prima más alta. El número de siniestros por año es N ~ Poisson(λ) y la regla de transición T(j, n) es no decreciente en la clase j y en n.
  - π_λ es la distribución estacionaria. La propiedad MLR pide que π_{λ'}(j)/π_λ(j) sea creciente en j cuando λ' > λ.
  - Ágoston–Papp la prueban para reglas uniformes con a lo sumo un siniestro por período: el año sin siniestros mueve un paso y el siniestro mueve d pasos.
  - En sus conclusiones dejan abiertas explícitamente dos extensiones: (a) reglas no uniformes, donde el salto por siniestro depende de la clase; (b) más de un siniestro por período.
- **Fuente.** K. C. Ágoston, D. Papp, "Stationary probabilities and the monotone likelihood ratio in bonus-malus systems", *ASTIN Bulletin* (publicado en línea el 04/09/2025), doi:10.1017/asb.2025.10059. La sección "Conclusions" dice: "The transition rules need not be uniform … and certainly more than one claim can occur in each period". Antecedente: Ágoston–Gyetvai, *PU.M.A.* 30 (2022) 43–53.
  - OpenAlex registra una sola cita, arXiv:2607.25623, que trata de órdenes de credibilidad y no de esto. En arXiv no aparece nada sobre MLR en bonus-malus.
- **Estado.** Abierto según los autores. Cálculo nuestro del 02/12/2026, con bajada de un paso por año sin siniestros y K ≤ 8 (scripts `bm.py`, `bm2.py`, `bmA.py` en `proyectos/relevamientos/radar/`):
  - **(b) Varios siniestros con salto uniforme** (+h por siniestro, N Poisson): no aparece ninguna violación en 4000 casos al azar. Conjetura: la MLR vale.
  - **(a) Regla no uniforme con un solo siniestro efectivo** (T(j,n) = T(j,1) para todo n ≥ 1): ninguna violación en 7000 casos. Conjetura: la MLR vale para toda regla monótona.
  - **(a) y (b) juntas: la MLR es falsa.** Contraejemplo con K = 7, bajada de un paso sin siniestros, y destinos T(j,1), T(j,2) y T(j,≥3) por clase j = 0,…,7 iguales a (1,3,7), (2,3,7), (2,5,7), (3,5,7), (5,5,7), (5,7,7), (6,7,7), (7,7,7). Con λ = 0,18 y λ' = 0,33, el cociente π_{λ'}/π_λ vale 9,108 en la clase 5 y 7,210 en la clase 6, así que decrece. Se verificó con 50 dígitos (mpmath). Las violaciones son frecuentes (mínimo relativo −0,20).
- **Por qué nos sirve.** Es discreto y finito: cadenas de Markov y recurrencias lineales, en la línea de los proyectos 03 y 04. Tiene una parte refutada, que ya sale como nota corta, y dos conjeturas positivas con chance real de prueba.
  - El contraejemplo es un certificado de números racionales para Lean, si se toma λ racional y se trunca exactamente la Poisson, o se usa la forma cerrada.
  - Responde a una pregunta explícita de un paper de ASTIN de 2025.
- **Primer ataque.**
  - Achicar el contraejemplo (K mínimo y regla más simple) y hacerlo exacto en racionales, por ejemplo con siniestros binomiales en vez de Poisson.
  - Probar (b) adaptando las recurrencias lineales de Ágoston–Papp con salto +h y probabilidades Poisson. La MLR de la familia Poisson en λ y la total positividad TP2 del núcleo deberían alcanzar.
  - Para (a), buscar una condición sobre T(j,·), por ejemplo que el salto j ↦ T(j,1) − j sea monótono, que caracterice cuándo vale la MLR.
- **Prioridad.** Alta: es discreto, tiene un contraejemplo ya calculado, la pregunta es explícita, no hay competencia visible y encaja con nuestras herramientas.

### R27. Constantes de Stein para colas de la Poisson: la Conjetura 4.2 de Liu–Xia es falsa en k = ⌈λ⌉ (2026-12-02)
- **Enunciado.** Sea Y ~ Poisson(λ) y h = 1[k,∞). Se toma f, la solución de la ecuación de Stein λf(j+1) − j f(j) = h(j) − P(Y ≥ k), y se escribe Δf(i) = f(i+1) − f(i).
  - Liu–Xia definen C1−(λ,k) = sup_{i≤k−1}|Δf(i)| / P(Y≥k) y C1+(λ,k) = sup_{i≥k}|Δf(i)| / P(Y≥k), con forma cerrada en su Lema 4.1(iii).
  - Su **Conjetura 4.2** dice: "C1−(λ,k) > C1+(λ,k) for all k > λ, and the gap increases exponentially as a function of k − λ".
  - Lu–Tan–Xia (MCAP 2026, Proposición 1) la prueban sólo para k ≥ (λ+1) + √((λ+1)(5λ+1)).
- **Fuente.**
  - Q. Liu, A. Xia, "On moderate deviations in Poisson approximation", *J. Appl. Probab.* 57(3) (2020) 1005–1027, doi:10.1017/jpr.2020.47, arXiv:1906.10016. La conjetura está en la Sección 4.
  - Y. Lu, Y. Tan, C. H. Xia, "Relative Error of Scaled Poisson Approximation for Tail Distributions via Stein's Method", *Methodology and Computing in Applied Probability* (2026), doi:10.1007/s11009-026-10265-y, arXiv:1810.04300. La Sección 2.4 la trata como abierta salvo para k grande.
  - Según OpenAlex citan a Liu–Xia: Lu–Tan–Xia, el survey de Probability Surveys 2022 sobre Poisson compuesta, uno de MCAP 2023 y el survey "Methods of Poisson approximation" (*Probab. Surveys* 2026, doi:10.1214/26-PS38). Este último no se pudo leer porque Project Euclid bloquea la descarga, así que falta confirmar que no la refute.
- **Estado.** **Es falsa; lo calculamos nosotros el 02/12/2026.** Se verificó con dos cálculos independientes a 40–60 dígitos: la forma cerrada del Lema 4.1 (`lx.py`, `lx3.py`) y la resolución directa de la ecuación de Stein con colas exactas (`lx2.py`). Los scripts están en `proyectos/relevamientos/radar/`.
  - Ejemplos: λ = 9,99 y k = 10 dan C1− = 0,07074 < C1+ = 0,08462. λ = 1,41 y k = 2 dan 0,50299 < 0,50656. λ = 100,8 y k = 101 dan 0,009012 < 0,009468.
  - Patrón, en una grilla λ ∈ (0, 40) con paso 0,01 y k ≤ λ + 60: la conjetura falla **sólo en k = ⌈λ⌉**, y ahí falla exactamente cuando k − λ < c_k. Los valores son c_2 ≈ 0,60, c_10 ≈ 0,71 y c_40 ≈ 0,75; parece que c_k → 3/4.
  - Para todo k ≥ ⌈λ⌉ + 1 no hubo ninguna violación.
  - **Conjetura corregida:** C1−(λ,k) > C1+(λ,k) para todo entero k ≥ λ + 1. En k = ⌈λ⌉ la desigualdad vale si y sólo si k − λ ≥ c_k, con c_k creciente y de límite 3/4.
- **Por qué nos sirve.** Es una desigualdad explícita entre cocientes de colas de la Poisson, discreta y sin teoría pesada. El contraejemplo es un certificado finito: alcanza con una suma truncada con cota de cola, o con λ racional y aritmética de intervalos.
  - Liu–Xia y Lu–Tan–Xia son de JAP y MCAP, revistas que ya estamos barriendo, y la Poisson es la distribución de frecuencia actuarial por excelencia.
  - Da para una nota corta con tres partes: contraejemplo, conjetura corregida y prueba para k ≥ λ + 1. La prueba puede salir con cotas de Mills para la Poisson.
- **Primer ataque.**
  - Reescribir el Lema 4.1(iii) como la desigualdad λ F(k−2) / ((k−1) F(k−1)) < k F̄(k+1) / (λ F̄(k)), con F(n) = P(Y ≤ n) y F̄(n) = P(Y ≥ n).
  - Probarla para k ≥ λ + 1 con las cotas de razón de colas de la Poisson, del tipo de Glynn o de las desigualdades de Turán para la función gamma incompleta.
  - Calcular el límite de c_k con aproximación normal y el desarrollo de Edgeworth, y certificar en Lean el contraejemplo con λ = 3/2 y k = 2: es un solo par, con el lado izquierdo en forma cerrada y una cola infinita que se acota.
  - Avisar a los autores (borrador en `correspondencia/`).
- **Prioridad.** Media-alta: refutación limpia de una conjetura publicada, con una versión corregida accesible y en terreno discreto.

### R28. Desigualdad clave de Levin–Leu: cociente de Muirhead estandarizado para la selección secuencial de Levin–Robbins–Leu (2026-12-03)
- **Enunciado.** Sean enteros 1 ≤ b < c, 1 ≤ k ≤ c−b, un r > 0 y un vector de "odds" w₁ ≥ … ≥ w_c ≥ 1. El vector a = (a₁,…,a_c) es ordenado, con c−k componentes positivas y k nulas, y a_b ≥ r. Así a submayoriza débilmente a a* = (r,…,r,0,…,0), que tiene b componentes iguales a r.
  - Para una permutación σ se escribe w^{σa} = ∏ w_{σ(i)}^{a_i}. Un "cociente de Muirhead estandarizado" es Σ_σ w^{σa} / Σ_σ w^{σa*}, con la suma sobre un conjunto de permutaciones.
  - La **desigualdad clave** dice que F(a) > 0 para todo a ≠ a*, donde F es la ec. (2.1) de Levin–Leu. En palabras: una combinación, sobre los K ⊂ C∖B con |K| = k, de cocientes tomados sobre las coclases π_K S_{C∖K} supera al cociente sobre el grupo simétrico completo. Transcripción exacta de la ec. (2.1) del PDF de arXiv:2009.02578, del 03/12/2026; arXiv no tiene la fuente TeX, sólo el PDF: F(a) = Σ_{K⊆C∖B, |K|=k} [ Σ_{π∈σ_K S_{C∖K}} w_π^a / Σ_{π∈σ_K S_{C∖K}} w_π^{a*} ] − C(c−b, k) · Σ_{π∈S_C} w_π^a / Σ_{π∈S_C} w_π^{a*}. Es decir, el promedio de los C(c−b,k) cocientes sobre las coclases supera al cociente sobre el grupo completo. Además a_b = r exactamente, y r ≥ a_{b+1} ≥ … ≥ a_{c−k} > 0 = a_{c−k+1} = … = a_c. σ_K es la permutación que lleva K a Z = {c−k+1,…,c} transponiendo ordenadamente los elementos de K∖Z con los de Z∖K, y la coclase aplica primero un elemento de S_{C∖K} y después σ_K. **Ojo con la convención:** el PDF escribe w_π^a = w_{π(1)}^{a_1}⋯w_{π(c)}^{a_c}. Leída literalmente con esa coclase, F(a) sale muy negativa en casos al azar. Con la lectura en que las poblaciones de K reciben exponente 0, w_π^a = ∏_j w_j^{a_{π(j)}}, F(a) > 0 en 4000 casos al azar con c ≤ 5, y el mínimo se acerca a 0 cuando a → a* (`ll28.py`). La que corresponde es la segunda, y hay que confirmarlo con Levin–Leu (2013).
  - De ahí sale la fórmula de cota inferior para la probabilidad de selección correcta de toda la familia Levin–Robbins–Leu, con eliminación o reclutamiento adaptativo de poblaciones binomiales.
- **Fuente.**
  - B. Levin, C.-S. Leu, "Positivity of cumulative sums for multi-index function components explains the lower bound formula in the Levin–Robbins–Leu family…", *Sequential Analysis* (2021), arXiv:2009.02578. Lema 2.1: "we conjecture that the algorithm would continue to suffice for any larger c"; está verificado hasta c = 6.
  - B. Levin, C.-S. Leu, "A key inequality for lower bound formulas for lattice event probabilities", *Seq. Anal.* 40(4) (2021) 554–574, doi:10.1080/07474946.2021.2010417.
  - "Proof of a key inequality for lattice event probabilities with equal odds", *Seq. Anal.* (2022), doi:10.1080/07474946.2022.2129689. Su resumen dice que da una prueba rigurosa sólo para odds iguales, y para odds arbitrarios sólo en "a simple yet non-trivial prototype example".
  - S. M. Ross, *MCAP* 28:74 (2026), doi:10.1007/s11009-026-10312-8, lo recuerda como conjetura verificada sólo en casos especiales (Leu–Levin 2008, *Stat. Sinica* 18).
- **Estado.** Abierta para odds arbitrarios y c general. Según OpenAlex, los papers de 2021 y 2022 tienen sólo 2 citas y 1 cita, y ninguna la resuelve. En arXiv no aparece nada posterior.
  - Los dos papers de Taylor & Francis no se pudieron leer; el enunciado preciso de arriba sale del preprint arXiv:2009.02578.
- **Por qué nos sirve.** Es una desigualdad de mayorización entre sumas de monomios sobre grupos de permutaciones, del tipo Muirhead. Es pura combinatoria algebraica, con casos chicos verificables y certificables.
  - Para c fijo, F(a) es un polinomio generalizado en w y la positividad de los "cusums" se reduce a desigualdades polinomiales. Se pueden atacar con SOS o con certificados de Pólya, que son exportables a Lean.
  - Hay poca competencia: el tema lo trabajan sólo los autores.
- **Primer ataque.**
  - Conseguir los PDF de 2021 y 2022, a través de Amadeo o pidiéndoselos a los autores, para fijar el enunciado exacto de lo abierto.
  - Reproducir la verificación hasta c = 6 y empujar a c = 7 u 8 con un algoritmo propio.
  - Buscar una prueba general vía el lema de positividad de cusums (Lema 2.1), tratándolo como una desigualdad de Schur o Muirhead por bloques.
- **Prioridad.** Media: el problema es concreto y discreto, pero queda fuera del núcleo actuarial y el enunciado es técnico.

### R29. Media truncada linealizada con datos agrupados: la Conjetura 1 de Poudyal es cierta para toda familia MLR (2026-12-03)
- **Enunciado.** Se tienen datos agrupados con bordes c₀ < c₁ < … < c_m, una distribución paramétrica F(·|θ) y una ventana [t,T] con c_{l−1} ≤ t < c_l ≤ c_r < T ≤ c_{r+1}.
  - g_{tT}(θ) es la media en [t,T] de la densidad "linealizada", uniforme dentro de cada grupo (ec. (7) del paper): g_{tT}(θ) = [u_l P_l + Σ_{i=l+1}^{r} v_i P_i + z_r P_{r+1}] / [F_n(T) − F_n(t)], con P_i = F(c_i|θ) − F(c_{i−1}|θ).
  - La **Conjetura 1** dice que g_{tT}(θ) es estrictamente creciente. El autor la deja sin prueba: "Due to the intense nature of the function g_{tT}(θ), it is complicated to come up with an analytic justification". La usa para garantizar que el estimador MTuM existe y es único (su Teorema 1 asume la conjetura).
- **Fuente.** H. Poudyal (y coautores), "Robust Estimation of the Tail Index of a Single Parameter Pareto Distribution from Grouped Data", *Risks* 12(3) (2024) 45, doi:10.3390/risks12030045, en acceso abierto.
  - OpenAlex registra una sola cita (*Econometrics* 14(4) 55, 2026), que por el título no la trata. En arXiv no aparece nada.
- **Estado.** **La resolvimos nosotros (afirmativamente) con un argumento de dos líneas.**
  - g es la media de una mezcla de uniformes sobre los trozos [t,c_l], [c_l,c_{l+1}], …, [c_r,T].
  - El peso de cada trozo es una constante fija (la fracción del grupo que cae en la ventana) por P_i(θ), y la media de cada trozo crece con el índice del trozo.
  - Si la familia {F(·|θ)} es creciente en razón de verosimilitud (MLR) en θ, las probabilidades de los grupos P_i(θ) son TP2 en (i, θ), por la fórmula de composición básica de Karlin. Entonces los pesos normalizados crecen en orden de razón de verosimilitud, y en particular en orden estocástico, cuando crece θ.
  - Una media ponderada de valores crecientes con pesos que crecen en orden estocástico es creciente. Si la MLR es estricta y hay al menos dos trozos con masa, es estrictamente creciente.
  - Vale para la exponencial con media θ y para la Pareto de un parámetro, con g creciente en θ = 1/α, es decir decreciente en el índice de cola α. La orientación del enunciado depende de la parametrización que se use.
  - Si [t,T] cae dentro de un único grupo, g = (t+T)/2 es constante, así que la hipótesis de al menos dos trozos es necesaria para la estrictez.
  - Control numérico (`poudyal.py`): 5965 casos al azar con la exponencial y la Pareto, sin ninguna violación.
- **Por qué nos sirve.** Es una conjetura publicada en una revista actuarial de acceso abierto que cae con orden de razón de verosimilitud, nuestra herramienta habitual.
  - Es formalizable en Lean: una desigualdad entre medias ponderadas finitas más la TP2 de P_i(θ) para la exponencial.
  - Sirve como victoria rápida: un comentario breve en *Risks* o un mail al autor (borrador en `correspondencia/`).
- **Primer ataque.**
  - Escribir la prueba con las hipótesis justas: familia MLR, al menos dos trozos con masa, y el caso borde t = c_{l−1}.
  - Formalizar en Lean el lema "media ponderada de valores crecientes con pesos TP2".
  - Verificar en el paper la parametrización de la Pareto (θ o α) para enunciar la dirección correcta.
- **Prioridad.** Media-baja como investigación (el resultado es corto), media como canal.
- 2026-12-03: **R27 (Proyecto 15), frontera.** La conjetura original falla en k = ⌈λ⌉ exactamente cuando k − λ < c_k: probado con intervalos para k ≤ 200 (cero único). c_k → c_∞ = (3π−4)/(6π−12) ≈ 0,792 [D, Stirling + θ_n → 1/3], no 3/4 como decía el radar; c_k ≈ c_∞ − 0,2284/√k. Teorema 5 (borde entero) en Lean: n = 1 incondicional, n ≥ 2 condicional a Szegő–Watson.
- 2026-12-03: **R28 → Proyecto 17** (`17-levin-leu-desigualdad-clave`). Ec. (2.1) transcripta del PDF (no hay TeX); la lectura literal da F < 0, y la correcta da a K los exponentes nulos. Reformulación F·b!(m−b)! = Σ_{T⊇B} P_T/e_b(T) − Σ_T P_T/e_b(C) con permanentes. Probados [D] b = 1 (todo c, k, odds; quizá implícito en Leu–Levin 1999) y k = c − b. Sin contraejemplos con c ≤ 8 [N]. Conjetura de dominancia estocástica que implicaría el caso general, verificada con PL dual para c ≤ 6 [N].
- 2026-12-03: **R28 (Proyecto 17), avance.** Teorema C [D]: la desigualdad clave vale para k = c − b − 1 con a_1 = … = a_b = r, para todo b y odds arbitrarias, vía un lema de inclusión para muestreo condicional de Bernoulli (emparejamiento) y Newton. Para |V| ≥ 2: V ⊂ N sale por asociación negativa; conjetura D′ (alcanzan los movimientos cruzados N → B) verificada con PL para c ≤ 7.
- 2026-12-03: **R28 (Proyecto 17), ronda D′.** Proposición E [D]: la desigualdad vale en el modelo V para todos los conjuntos superiores {V ⊂ B∪K}, por asociación negativa y Vandermonde. D′ completa sigue abierta: falta una versión para conjuntos del lema de inclusión, y la parte β no se atacó. Pivote a R1.
- 2026-12-03: **R1 → Proyecto 18** (`18-juegos-solvencia`). La subpregunta ℓ = 1, m ≥ 2 es trivial y está en sustancia en BKSV 2008: con pérdidas de a lo sumo 1, la acción de menor raíz primaria es óptima en toda fortuna (submartingala θ*^X). Lo abierto es ℓ ≥ 2 con m ≥ 2.
- 2026-12-03: **R1 (Proyecto 18) cerrado:** subproblema trivial / ya en BKSV 2008; el caso general (ℓ, m ≥ 2) queda fuera del alcance actuarial. No se explora (2,2).
- 2026-12-03: **R7 → Proyecto 19** (`19-mezclas-conjuntas-na`), reclamado.
- 2026-12-03: **R7 (Proyecto 19), intento 1.** La pregunta sigue abierta para n ≥ 4: el caso n ≤ 3 está probado en el TeX de Koike–Lin–Wang, después de `\end{document}`. Sí [D] para F con dos puntos, con masas múltiplos de 1/n y para productos condicionados a la suma (familia exponencial: con marginales iguales ya son intercambiables). Con n = 4, toda JM NA hallada en {0,1,2} y {0,1,2,3} tiene simetrizado NA [N]; sin la suma constante, el simetrizado puede dejar de ser NA [N]. Conjetura C: con n = 4 el simetrizado de una JM NA es NA.
- 2026-12-03: **R7 (Proyecto 19), intento 2.** Prop. 5 [D, exacta]: con marginales iguales, pero sin suma constante, la simetrización no preserva NA en n = 4 (dos pares iid de G en {0,1,2}² con diagonal nula, a = 41/200). Test lineales y de sumas [D]. Conjetura C [N] reforzada en n = 4 y n = 5 (tipo (2,3)): ninguna violación con JM en ~400 inicios. Sin prueba.
- 2026-12-03: **R7 (Proyecto 19), intento 3.** Prop. 6 [D, exacta]: hay una 4-JM NA en {0,…,4} (suma 8, marginales iguales) cuyo simetrizado no es NA. La Conjetura C es falsa y la técnica de la fuente (simetrizar) no se extiende a NA. Prop. 7 [D]: para esa F sí hay una JM intercambiable NA. La pregunta del paper sigue abierta; buscar F ∈ N∖E.
- 2026-12-03: **R7 (Proyecto 19), intento 4, ronda cerrada.** Prop. 8 [D]: con n = 4 y F con soporte en {0,1,3}, F es completamente mixable pero no admite ninguna JM NA (cota w(24−25w)/36). En todo lo probado, N = E: toda F con alguna JM NA tiene también una intercambiable NA [N]. Sin argumento general; la pregunta sigue abierta.
- 2026-12-03: **R18 → Proyecto 24** (`24-contramonotona-distorsiones`), reclamado.
- 2026-12-03: **R18 (Proyecto 24), intento 0.** Fuente leída en el TeX. Lo abierto es el caso de h_i cóncavas sin agente mínimo. Riesgo de novedad: la tesis de Q. Ren (Waterloo, 2026, hdl:10012/23679) dice dar fórmulas explícitas; hay que leerla antes de probar nada. Idea [C]: con n ≥ 3 se reduce a asignar capas de cuantil a agentes.
- 2026-12-03: **R18 (Proyecto 24), intento 1.** La tesis de Q. Ren (2026) no resuelve el caso cóncavo heterogéneo: repite "not our focus", así que sigue abierto. Conjetura L [N, 30/30 casos con n = 2 y n = 3 contra fuerza bruta]: □⁻ρ_{h_i}(X) = x_1 + min_σ Σ_k Δx_k Σ_i h_i(P(X ≥ x_k, σ(X) = i)), con cada átomo entero a un agente. Ideas de prueba en INTENTOS.
- 2026-12-03: **R18 (Proyecto 24), intento 2.** Fórmula exacta para X discreta [D]: jackpot/scapegoat por vértices (cualquier n; también para X general); n ≥ 3, □⁻ = min{J, S, pares} (vía Lauzier–Lin–Wang); n = 2, □⁻ = mínimo sobre las K! permutaciones de los átomos. La conjetura de capas y min(J, S) son falsas: contraejemplo exacto con K = 4 (21.46 < 21.478), también con n = 3. Pendiente: pares con X general y la complejidad del mínimo.
- 2026-12-03: **R18 (Proyecto 24), intento 3** (`PRUEBA_2.md`). Un solo cruce de h_1, h_2 no alcanza para □⁻ = min(J, S) (contraejemplo exacto con K = 4 y h_i de dos tramos); programación dinámica exacta O(2^K K²); los órdenes óptimos tienen ≤ 2 extremos interiores [N, conjetura]; X general: cota inferior [D], igualdad con aleatorización [D], caso general condicionado a la conjetura [C].
- 2026-12-03: **R18 (Proyecto 24), intento 4.** Conjetura 3.2 (≤ 2 extremos interiores en el orden óptimo): búsqueda adversarial hasta K = 14 sin contraejemplo [N]; ningún tipo de movida de intercambio alcanza solo (con K = 7 la unión de tres sí) [N]; sin prueba [C]. Revisiones aplicadas. Paquete: nota DRAFT en inglés y apunte en castellano.
- 2026-12-03: **R29 → Proyecto 26** (`26-poudyal-media-truncada`), reclamado.
- 2026-12-03: **R29 (Proyecto 26) resuelta [D].** Conjetura 1 de Poudyal (Risks 2024) cierta: g_{tT} es media de una mezcla de uniformes por trozos con pesos TP2 (MLR ⇒ TP2 de grupos ordenados), estricta si la ventana corta ≥ 2 grupos; vale para toda familia MLR, falla para lognormal en σ [N]. Teorema 1 del paper queda incondicional; L_∞ = (t+T)/2. Núcleo en Lean sin `sorry`. Pendiente revisión.

### R30. Coleccionista de cupones con n jugadores: ¿la sucesión π²/6 + n w_n − n² c_n² es decreciente? (conjetura de Doumas) (2026-12-03)
- **Enunciado.** Sean c_n = −(1/n) Σ_{j=1}^{n} (−1)^j C(n,j) ln j y w_n = −(1/n) Σ_{j=1}^{n} (−1)^j C(n,j) (ln j)².
  - Doumas (SPL 2022) conjeturó que s_n := π²/6 + n w_n − n² c_n² es **decreciente en n**.
  - s_n es el coeficiente principal de la varianza del mínimo de n procesos de coleccionista independientes: V[M_N(n)] ~ s_n N² cuando N → ∞.
  - Según Doumas (2026), s_n = Var(ln M_n), donde M_n es el máximo de n exponenciales iid. Lo comprobamos sólo para n = 1, donde s_1 = π²/6 = Var(ln E).
- **Fuente.**
  - A. V. Doumas, "On the minimum of independent collecting processes via the Stirling numbers of the second kind", *Statist. Probab. Lett.* 185 (2022) 109426, doi:10.1016/j.spl.2022.109426.
  - A. V. Doumas, "An inequality involving alternating binomial sums", *Statist. Probab. Lett.* (2026), doi:10.1016/j.spl.2026.110735, arXiv:2603.11129. Este paper prueba s_n > 0, que era la otra pregunta abierta de 2022, y cierra diciendo: "it was conjectured that the sequence π²/6 + n w_n − n² c_n² is decreasing in n. This question remains open."
- **Estado.** Abierta según el paper de 2026; en arXiv no aparece nada posterior. Cálculo nuestro del 03/12/2026 (`doumas2.py` y `doumas3.py` en `proyectos/relevamientos/radar/`):
  - Con sumas alternadas exactas a 120 dígitos, s_n decrece para n = 1,…,150. Los primeros valores son 1,6449; 0,6840; 0,4485; 0,3440; 0,2849, y s_150 = 0,0469.
  - **Camino de prueba:** se puede probar que ln M_{n+1} ≤_disp ln M_n (orden dispersivo, que implica el orden de varianzas). Con F(y) = 1 − exp(−e^y), la función de distribución de ln E, se escribe ln M_{n+1} = ψ(ln M_n) con ψ(y) = F^{−1}(F(y)^{n/(n+1)}).
  - La condición ψ' ≤ 1 equivale a r(v)/r(u) ≥ n/(n+1) para todo u > 0, donde r(x) = x/(eˣ − 1) y v está definido por 1 − e^{−v} = (1 − e^{−u})^{n/(n+1)}.
  - Numéricamente, a 300 dígitos, para n ∈ {1, 2, 3, 5, 10, 30, 100, 1000} y u ∈ (e^{−12}, e^{6}), la condición vale. El mínimo del margen es 2,6·10⁻⁶ y tiende a 0 cuando u → ∞, como predice el desarrollo asintótico v = u + ln((n+1)/n) + o(1).
  - Un cálculo a 30 dígitos daba violaciones falsas por cancelación numérica, así que conviene trabajar con alta precisión.
- **Por qué nos sirve.** Es una pregunta sí/no explícita con estructura calculable, del perfil que mejor rindió (R27, R29). Se reduce a una desigualdad de una variable por cada n, demostrable a mano y formalizable.
  - El coleccionista de cupones es tema clásico de probabilidad aplicada, y la herramienta, el orden dispersivo, es la de nuestros proyectos de órdenes estocásticos.
- **Primer ataque.**
  - Confirmar la identidad s_n = Var(ln M_n) para n general, con Doumas (2026), Sección 2.
  - Probar r(v)/r(u) ≥ n/(n+1). Sale con t = n/(n+1) ∈ [1/2, 1) y la convexidad de x ↦ ln(x/(eˣ−1)), o mostrando que h(u) = ln r(v(u)) − ln r(u) es decreciente con límite ln t.
  - Concluir el orden dispersivo y de ahí la monotonía de la varianza. Formalizar en Lean la desigualdad escalar.
- **Prioridad.** Alta: conjetura explícita, sin competencia visible, con un camino de prueba identificado y verificado numéricamente.
- 2026-12-03: **R29 (Proyecto 26), Lema 1 en Lean.** `lean/ConjeturaCompleta.lean`: la fórmula (gTt1) del paper, tal cual, es estrictamente creciente en θ para la exponencial (ventana en ≥ 2 grupos); 0 `sorry`. La Conjetura 1 queda verificada por máquina de punta a punta.
- 2026-12-03: **R30 → Proyecto 27** (`27-doumas-coleccionista`), reclamado.
- 2026-12-03: **R29 (Proyecto 26), revisión aplicada.** Prueba correcta; corrección del enunciado: la Conjetura 1 vale si la ventana corta ≥ 2 grupos en longitud positiva y falla trivialmente si no, incluido el borde t = c_l, r = l que el autor no excluye.
- 2026-12-03: **R29 (Proyecto 26), paquete.** Nota DRAFT en inglés (3 págs.) y apunte en castellano. Pendiente: canal (comentario en Risks o mail al autor), a decidir por Amadeo.
- 2026-12-03: **R30 (Proyecto 27): probablemente ya resuelta.** Prueba propia [D] (ln M_{n+1} = ψ(ln M_n) con ψ contracción estricta; se reduce a −ln x < (1−x)/x), pero OpenAlex lista Giam, "Decreasing nature of a sequence related to the Coupon Collector's problem", SPL 236 (2026) 110790, que no pudimos leer. Pausado hasta compararlo.
- 2026-12-03: **R8 → Proyecto 28** (`28-mezclas-gaussianas-cx`), reclamado.
- 2026-12-03: **R8 (Proyecto 28), triage.** El contraejemplo de Zenodo (d = 2, n = 3, testigo de seis afines, brecha > 37/18432) es correcto [D, verificado a mano]: refuta (1.7) ⇒ cx centrado y con eso (1.6) y (1.5). Sigue abierta la pregunta de Jourdain–Pagès: ¿cx centrado ⇒ acoplamiento gaussiano (1.5)? Idea: acoplamientos no gaussianos + SDP (falta cvxpy).
- 2026-12-03: **R8 (Proyecto 28), Q1 resuelta [D, sin revisión].** La condición suficiente (1.5) de Jourdain–Pagès no es necesaria: con tres rectas a 60°, pesos 1/3 y escala λ ∈ [π/√3, 2), vale N(0,I) ≤_cx Y por un acoplamiento de martingala explícito (elección de recta según la dirección de X; g = S R |cos V|), y (1.5) falla (certificado de Farkas exacto). LP: el orden convexo parece valer hasta λ = √3 [C].

### R31. Concentración unilateral cerca de la media para densidades log-cóncavas: la Conjetura 1.3 de Pinelis es falsa (2026-12-03)
- **Enunciado.** Sea L el conjunto de variables X con densidad log-cóncava, EX = 0 y EX² = 1.
  - Pinelis conjetura que, para todo δ > 0, min_{X∈L} P(0 < X < δ) = e^{−1}(1 − e^{−δ}), con mínimo en Y − 1 e Y exponencial estándar.
  - De ahí sale min_{X∈L} f_X(0) = e^{−1}.
  - Preguntas que quedan después del contraejemplo: (a) ¿min_{X∈L} f_X(0) = 1/(2√3), con mínimo en la uniforme? (b) ¿Cuál es m(δ) = min_{X∈L} P(0 < X < δ)? ¿Se alcanza en la familia de exponenciales truncadas estandarizadas, que va de la uniforme a la exponencial?
- **Fuente.** I. Pinelis, "One-sided concentration near the mean of log-concave distributions", *Math. Inequal. Appl.* 29 (2026), doi:10.7153/mia-2026-29-09; arXiv:2602.06804. Conjetura 1.3, cotejada en el PDF publicado de ele-math. El paper prueba P(0 < X < δ) ≥ p(δ) con constantes explícitas y f_X(0) ≥ 1/72; el revisor señala que Bobkov–Ledoux (Mem. AMS 2019, Prop. B.2) da una cota mejor para f_X(0).
- **Estado.** **Falsa, con un contraejemplo elemental (03/12/2026).**
  - La uniforme en [−√3, √3] está en L y tiene f(0) = 1/(2√3) ≈ 0,2887 < e^{−1} ≈ 0,3679.
  - Además P(0 < X < δ) = δ/(2√3) < e^{−1}(1 − e^{−δ}) para 0 < δ < δ* ≈ 0,5062.
  - Exploración (`pinelis.py`, `pinelis2.py`, búsqueda aleatoria sobre log f afín a trozos con hasta 4 trozos):
    - El mínimo de σ·f(EX) que aparece es 1/√12 (la uniforme).
    - Para δ = 0,5 aparece P(0 < X < δ) ≈ 0,1344, menor que la uniforme (0,1443) y que la exponencial (0,1447). El minimizador es una exponencial truncada (pendiente ≈ −2,1 en [0, 1], ya estandarizada), así que ninguno de los dos extremos es óptimo cerca de δ*.
  - Novedad: 0 citas en OpenAlex y una sola versión en arXiv. Falta confirmar en la literatura de log-concavidad si la cota (a) ya es conocida.
  - **Actualización (03/12/2026, proyecto 29): ya hay antecedentes.** Z. He (Zenodo, 01/12/2026, doi:10.5281/zenodo.24701515) refuta la Conjetura 1.3 para todo δ > 0 y responde (a): f_X(0) ≥ 1/√12 es de Fradelizi (1999, Thm. 8), con igualdad en la uniforme. Lo que queda abierto es (b), el valor exacto de I(δ).
  - Pinelis (arXiv:2610.10289) reduce (b) a densidades de dos trozos exponenciales. Numéricamente el mínimo está en las exponenciales truncadas decrecientes. Detalle en `proyectos/29-pinelis-ventana-logconcava/README.md`.
- **Por qué nos sirve.**
  - Es una conjetura sí/no publicada en 2026, refutada con un certificado de dos líneas que se formaliza fácil en Lean (densidad uniforme, integrales elementales).
  - La versión corregida es un problema de optimización con estructura calculable.
  - La log-concavidad es la puerta de IFR y de los órdenes de envejecimiento que usamos en R20 y R29.
- **Primer ataque.**
  1. Escribir el contraejemplo y el valor exacto de δ*, la raíz de δ/(2√3) = e^{−1}(1 − e^{−δ}).
  2. Para (a) y (b), reducir con localización (Fradelizi–Guédon, Adv. Math. 2006): los puntos extremos de las medidas log-cóncavas con pocas restricciones lineales tienen log-densidad afín a trozos con pocos trozos. Con las dos restricciones de momentos debería alcanzar la familia de exponenciales truncadas, más quizás dos trozos.
  3. Hacer el cálculo unidimensional en esa familia y comparar con la búsqueda numérica.
  4. Lean: el contraejemplo (a) y (b) para δ chico.
- **Prioridad.** Alta: refutación inmediata con un certificado elemental, y una versión corregida concreta y calculable. Sin competencia visible (paper de 2026, sin citas).
- 2026-12-03: **R8 (Proyecto 28), segunda tanda y paquete.** Revisión aplicada: Q1 atribuida a Guéant y Zenodo, Corolario 2′ con covarianzas definidas positivas (δ < 4693/651100), cota π/√3 justa para el primer acoplamiento. Umbral exacto [D, sin revisión]: en la familia, orden convexo ⇔ λ ≥ √3 ⇔ (1.7), por proyección radial al hexágono y un lema de orden convexo en una dimensión. Certificado de Farkas λ = 19/10 en Lean (0 sorry). Q2 ((1.6) en el ejemplo) abierta; con índice independiente de X hace falta λ ≥ 2. Nota en inglés (DRAFT) y apunte.

### R32. Estables positivas y "super Cauchy" (Müller, ASTIN 2025): la conjetura falla para α cerca de 1 (2026-12-03)
- **Enunciado.** F ≤_skew G (orden de transformación convexa de van Zwet) si G^{−1}∘F es convexa. X es *super Cauchy* si Cauchy ≤_skew X; en ese caso X ∈ D⁻, es decir, X₁ ≤_st Σ θ_i X_i para toda combinación convexa de copias iid: diversificar empeora.
  - Müller pregunta si toda estable de D⁻ es super Cauchy. Las estables de D⁻ son S(α, 1) con α < 1 y S(1, β) con β ≥ 0.
  - Pregunta afín, también suya: con α = 1, ¿S(1, β) crece en ≤_skew con β?
  - Criterio (6) del paper: Cauchy ≤_skew G si y sólo si r(x) = sin²(π G(x)) / (π g(x)) es no decreciente en el soporte.
- **Fuente.** A. Müller, "Some remarks on the effect of risk sharing and diversification for infinite mean risks", *ASTIN Bulletin* (2025), doi:10.1017/asb.2025.10054; arXiv:2411.10139, Sección 4. Ahí dice que hay experimentos numéricos que apoyan la conjetura para α < 1, β = 1.
  - Su otro problema abierto de esa sección (si hay una discreta con valores finitos en D⁻) lo resolvió él mismo por la negativa en arXiv:2609.26398.
  - Los 12 citantes en OpenAlex no tratan la pregunta de las estables; el tema vecino (dominancia estocástica con media infinita) está muy poblado.
  - **Chequeo Zenodo (03/12/2026, API pública).** Búsquedas por título, autor, "super Cauchy", "nondiversification" y "skew order", y por las subidas de Z. He con cada palabra clave (Cauchy, stable, skew, Müller, diversification). Nada sobre las estables.
    - Sólo apareció X. Wang y Y. Guo, "An atom obstruction to stochastic non-diversification" (Zenodo, 21/09/2026, doi:10.5281/zenodo.22866335, con Lean), que resuelve la *otra* pregunta de Müller: las únicas discretas en D⁻ son las Dirac. Coincide con Müller, arXiv:2609.26398.
- **Estado.** **Falsa para α cercano a 1 [C: numérico de alta precisión con dos métodos independientes, sin certificado riguroso todavía] (03/12/2026).** Se usa la estable positiva con E e^{−tS} = e^{−t^α}; es S(α, 1) salvo escala, y ≤_skew es invariante por afines crecientes.
  - G y g se calcularon con la representación integral de Zolotarev–Kanter, P(S ≤ x) = (1/π)∫₀^π exp(−x^{−α/(1−α)} A(u)) du, con mpmath a 40 dígitos.
    - Con α = 1/2 coincide con la Lévy cerrada, erfc(1/(2√x)), en 40 dígitos, y g coincide con dF/dx.
    - scipy `levy_stable` (S1, reescalada) da los mismos r con 14 dígitos en el cuerpo de la distribución; en la cola da violaciones falsas, no usarla ahí.
  - Con α = 0,96: r(1,25) = 0,138799 > r(1,4) = 0,138586 > r(1,55) = 0,138434 (u ≈ 0,88 → 0,93). r baja en un tramo, así que G^{−1}∘F_Cauchy no es convexa.
  - Con α = 0,97: r(1,2) = 0,102872 > r(1,5) = 0,101723 > r(2,0) = 0,101588.
  - Barrido en α (u ∈ [0,02; 0,995]):
    - Sin violaciones para α ≤ 0,954, ni con mpmath en x ∈ [10^{−2}, 10^{6}] para α ∈ {0,1; 0,3; 0,5; 0,7; 0,9}.
    - Hay violaciones desde α ≈ 0,955 (entre 0,954 y 0,956). El tramo decreciente se ensancha con α: u ∈ [0,85; 0,96] con α = 0,97 y [0,82; 0,99] con α = 0,99.
  - Con α = 1, β = 1, scipy también muestra un tramo decreciente; con β < 1 sus números no son confiables. No verificado.
- **Por qué nos sirve.**
  - Es una conjetura explícita en ASTIN sobre la trampa de no diversificación (órdenes estocásticos, media infinita), y el contraejemplo es calculable.
  - Queda una versión corregida natural: ¿vale para α ≤ α*, con α* ≈ 0,955? ¿Vale para α ≤ 1/2, donde la Lévy tiene forma cerrada?
  - Conecta con R2 (San Petersburgo) y con la línea Chen–Embrechts–Wang.
- **Primer ataque.**
  1. Certificado riguroso del contraejemplo con α = 0,97 (o 24/25), cambiando r por la no convexidad de φ = G^{−1}∘F_C en tres puntos: φ(c₂) > interpolación lineal de φ(c₁) y φ(c₃). Basta acotar G en pocos puntos con aritmética de intervalos (python-flint/arb) sobre la integral de Zolotarev.
  2. Ubicar α* con precisión.
  3. Probar la versión α = 1/2 a mano (Lévy = 1/(2Z²)) y ver si el argumento se extiende a α ≤ 1/2.
  4. Revisar el caso α = 1 con una fórmula integral propia, sin scipy.
- **Prioridad.** Alta: refuta una conjetura publicada en 2025 en ASTIN, con un cálculo reproducible; falta sólo el certificado riguroso. Scripts: `muller_q2.py`, `muller_q2c.py`, `muller_chk.py`, `muller_chk2.py`, `muller_scan.py` y `muller_scan1.py` en `proyectos/relevamientos/radar/`.
- 2026-12-03: **Chequeo Zenodo de R30 (Doumas).** API pública: título, autor, "coupon collector", "alternating binomial sums", "collecting processes", y subidas de Z. He con coupon, collector, Doumas o Stirling. No hay nada sobre la conjetura de Doumas: los 9 registros de He con esas palabras son de combinatoria de permutaciones y particiones. El único antecedente sigue siendo Giam, SPL 236 (2026) 110790, que no pudimos leer.
- 2026-12-03: **R32 → Proyecto 30** (`30-estables-super-cauchy`). Fuente verificada. Las dos conjeturas de la Sección 4 de Müller (ASTIN 2025) quedan **refutadas** [D, asistido por computadora, sin revisión]:
  - Z_{24/25} (y Z_{97/100}) no es super Cauchy: K = −cot(πG) no es cóncava en tres puntos, con intervalos sobre la serie convergente.
  - S(1,1) no es super Cauchy: Riemann monótono con intervalos. Entonces S(1,β) no crece en ≤_skew con β.
  - Umbral α* ≈ 0,9553441 [N]. Lévy (α = 1/2) super Cauchy [D]. Para α ≤ 1/2, reducción a (M) "moda ≤ mediana de log Z" (Simon 2011, MSU) [D], con (M) verificada numéricamente.
- 2026-12-03: **R32 (Proyecto 30), segunda tanda** (`PRUEBA_2.md`, sin revisión).
  - Super Cauchy para todo α ≤ 0,4867 sin la hipótesis (M) [D]: la cota del hazard en la cola derecha y f̃ ≤ k/e por Kanter más Gumbel. Esa cota reemplaza la cita de Bobkov–Chistyakov, que no se pudo verificar. α = 1/2 ya estaba (Lévy). El hueco (0,489; 1/2) y el rango (1/2, α*) siguen abiertos.
  - S(1,β) no es super Cauchy para β = 1/5 y 1/2 (certificados) [D]. Numéricamente falla para todo β ∈ [0,02; 0,9]: β* = 0 [C].
- 2026-12-03: notas 26 y 28, auditoría 3 aplicada (f2cb0df).
- 2026-12-03: Proyecto 30, PRUEBA_3: ninguna S(1,β) con 0 < β ≤ 1 es super Cauchy (β* = 0) [D, sin revisión].

### R33. Mezclas conjuntas intercambiables y costo convexo con incertidumbre: la pregunta 4 de Koike–Lin–Wang tiene respuesta negativa (2026-12-03)
- **Enunciado.** Marginales iguales F, n-completamente mezclable (n-CM), costo convexo f y conjunto de incertidumbre M de probabilidades sobre subconjuntos K ⊆ [n]. El problema (8) es minimizar sup_{μ∈M} Σ_K μ(K) E f(Σ_{i∈K} X_i) sujeto a X_i ~ F.
  - Pregunta 4: ¿alguna mezcla conjunta (joint mix: suma constante) intercambiable resuelve (8) para todo f convexo?
  - Ellos lo prueban para f cuadrática (Teorema 4, M simétrico) y saben que vale sin incertidumbre.
- **Fuente.** T. Koike, L. Lin y R. Wang, "Joint mixability and notions of negative dependence", *Math. Oper. Res.* 49 (2024), doi:10.1287/moor.2022.0121; arXiv:2204.11438. Sección 6, pregunta 4.
- **Estado.** **Respuesta negativa [C: LP exacto, certificados racionales] (03/12/2026).** Se toma M = todas las medidas sobre los K con |K| = k, así que el objetivo es max_{|K|=k} E f(S_K). Scripts `klw_q4*.py`.
  - (i) **n = 3, F uniforme en {0, 1, 2}, k = 2, f(x) = (x − 2)₊.**
    - En toda mezcla conjunta X_i + X_j = 3 − X_l, así que el valor es E(1 − X)₊ = 1/3.
    - El acoplamiento intercambiable P(1,1,1) = 1/3, más 1/9 en cada permutación de (0,0,2) y de (0,2,2), da 2/9 en cada par. Además es óptimo en el LP.
  - (ii) **Caso no degenerado, k ∉ {1, n−1, n} (donde su Teorema 5 da unicidad para el costo cuadrático): n = 4, F uniforme en {0, …, 3}, k = 2, f(x) = (x − 2)₊.**
    - La mejor mezcla conjunta intercambiable da 10/9 y el LP sobre todos los acoplamientos da 13/12. El acoplamiento óptimo tiene 13 átomos con pesos en {1/24, 1/12, 1/8, 1/4}.
    - También hay brecha con |x − 2| y |x − 4|.
  - Con f(x) = x² la brecha es 0, como dice su teorema.
  - **Chequeo Zenodo (03/12/2026):** "joint mix", "joint mixability", Koike, y las subidas de Z. He y de Y. Shmalo con esas palabras. Nada sobre esta pregunta.
    - Shmalo sí viene resolviendo los problemas abiertos de R. Wang, "Current open questions in complete mixability" (Probab. Surveys 2015). Por ejemplo, Zenodo 24147256 responde el Open Problem 7, y 24432310 y 24237598 tratan las proyecciones y la condición de normas.
    - OpenAlex: 4 citantes, ninguno sobre la pregunta 4.
- **Por qué nos sirve.** Es agregación de riesgos con incertidumbre de dependencia, el núcleo de la línea de mezclabilidad de R. Wang, con estructura finita: un LP con certificado racional, verificable en Lean (marginales y valores en fracciones).
  - Queda una versión corregida natural: ¿para qué clases de f (por ejemplo f con f′′′ ≥ 0, o costos de tipo varianza) o de M vale la optimalidad?
- **Primer ataque.**
  1. Escribir (i) y (ii) en racionales exactos. En (ii), probar que toda mezcla conjunta intercambiable da al menos 10/9 (cota dual).
  2. Buscar la caracterización: ¿vale para f cuadrática más afín a trozos? ¿Para M con |K| = n/2?
  3. Lean: verificar el acoplamiento de (i) (7 átomos) y su valor.
- **Prioridad.** Media-alta: pregunta explícita de MOR, respuesta negativa con un certificado chico. El caso (i) es casi trivial; el interés está en (ii) y en la versión corregida.
