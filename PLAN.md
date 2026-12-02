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
