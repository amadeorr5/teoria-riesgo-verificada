# Especificación — 01 Sundt–Jewell — ilustración con freMTPL2freq

## Pregunta y tipo
**Describir.** ¿Qué miembro de la clase (a,b,0) es compatible con la ley marginal del número anual de siniestros por póliza, y con qué incertidumbre? No es predicción ni causalidad. La ley es marginal, sin covariables.

## Formulación
$N_i$ = siniestros de la póliza $i$ en un año (muestra principal, R1, $n_{\text{obs}} = 170.179$). Los $N_i$ se suponen iid con ley $p$ en $\mathbb N$, y se observan las frecuencias $N_k = \#\{i : N_i = k\}$.
Hipótesis de la clase: $k\,p_k/p_{k-1} = a k + b$ para $k \ge 1$.

## Estimadores
1. **Diagnóstico empírico (Panjer / Klugman–Panjer–Willmot):**
   - Para $k = 1, 2, 3$: $\hat r_k = k N_k / N_{k-1}$.
   - $\operatorname{Var}(\log \hat r_k) \approx 1/N_k + 1/N_{k-1}$, por método delta con conteos aproximadamente Poisson; se ignora la covarianza multinomial, que es despreciable con $N_0$ grande.
   - $(\hat a, \hat b)$ por mínimos cuadrados ponderados de $\hat r_k$ sobre $k$, con pesos $1/\operatorname{Var}(\hat r_k)$. **La pendiente estima $a$ y la ordenada estima $b$.**
2. **Máxima verosimilitud de cada miembro**, con su $(a,b)$ implícito:
   - Poisson($\lambda$): $a = 0$, $b = \lambda$.
   - Binomial negativa($r$, $\beta$) con $p_k = \binom{k+r-1}{k} (1+\beta)^{-r} (\beta/(1+\beta))^k$: $a = \beta/(1+\beta)$ y $b = (r-1)a$.
   - Binomial($m$, $q$): $a = -q/(1-q)$ y $b = (m+1)q/(1-q)$. Se ajusta con $m$ libre, $m \ge \max N_i$.

## Incertidumbre
- Bootstrap paramétrico multinomial (B = 2000, semilla 20261130) sobre la tabla de frecuencias: IC 95 % de $\hat a$, $\hat b$ en los dos métodos.
- Contraste Poisson contra binomial negativa: razón de verosimilitud. El parámetro queda en el borde ($a = 0$), así que la nula es una mezcla 50:50 de $\chi^2_0$ y $\chi^2_1$ (Self & Liang 1987 *[VERIFICAR cita]*).
- Bondad de ajuste: $\chi^2$ de Pearson con la cola agrupada en $\{\ge 3\}$, para que las esperadas sean de al menos 5.

## Criterio, fijado antes de ajustar
- "Compatible con Poisson" si el IC 95 % de $a$ contiene 0 y el LR no rechaza al 5 %.
- "Binomial negativa" si el IC de $a$ queda en $(0,1)$ y el LR rechaza.
- "Binomial" si el IC de $a$ queda en $(-\infty, 0)$.
- Con 12 pólizas en $k \ge 3$, se espera que el diagnóstico solo informe la pendiente a través de $k = 1, 2$.

## Sensibilidad
Las mismas cuentas con: sin la póliza sospechosa (R2), exposición exactamente 1 y todas las pólizas (contraste con exposición heterogénea).

## Riesgos
- La heterogeneidad entre pólizas produce sobredispersión, y eso lleva a una binomial negativa "por mezcla". No dice nada sobre la ley de una póliza individual.
- La cola tiene muy pocos datos: un solo valor (el 5) puede mover $\hat r_5$, que se excluye del ajuste porque $N_4 = 0$.

## Implementación
`scripts/03_diagnostico_ab0.py`, con `numpy`, `scipy.stats` y `scipy.optimize`. Es reproducible: semilla fija, lee `data/clean/conteos_*.csv` y escribe `figuras/` y `resultados/`.
