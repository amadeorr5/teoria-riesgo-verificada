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
- **Prioridad.** Media-baja: preciso y muy computable, pero de alcance chico y con un paper de 2026 de los mismos autores que hay que descartar primero.
