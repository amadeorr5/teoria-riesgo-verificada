# Problemas abiertos para atacar (radar del 2026-11-30)

Lo hizo un agente de búsqueda. Claude verificó a mano que el catálogo de formal-mathfin existe (`docs/research-problems/problems.json`, 18 problemas) y que contiene MF-OP-013, MF-OP-016, MF-OP-017 y MF-OP-018.

## Correcciones al plan
- **arXiv 2611.00827 (Miao, dividendos):** **no** deja abierta la optimalidad de barreras dependientes del tiempo. Prueba que, dentro de la clase IFR, son globalmente óptimas si y solo si los siniestros son exponenciales. Lo que sí deja abierto (§7):
  - tiempos entre siniestros de cola pesada;
  - la estrategia óptima completa cuando la barrera falla;
  - restricciones de solvencia;
  - cotas de error del esquema numérico.
- **Competencia:** en 2026 hay una ola de resoluciones asistidas por IA (Feige, Samuels y Gaffke cerrados entre julio y agosto). **Antes de elegir, revisar el catálogo de formal-mathfin.**

## Candidatos (orden de prioridad)

| # | Problema | Quién lo declara abierto | Tratabilidad | Resultado parcial posible |
|---|---|---|---|---|
| 1 | **Milojević–Sudakov:** pesos $w_i$ con $\sum w_i = 1$, $v_i$ iid Bernoulli($p$); ¿vale $P(\sum w_i v_i \ge p) \ge p$ para $p \le 1/3$? (Lectura actuarial: cartera de vida, ¿$P(S \ge E S) \ge q$?) | arXiv 2606.30287 (junio de 2026) | Media; competencia alta | $m$ chico, intervalos de $p$ |
| 2 | **Wang OP11 / MF-OP-018:** ¿cuándo tiene $\{X_1+\dots+X_n\}$, con marginales dadas, un mínimo en orden convexo? | Wang, Probability Surveys 2015; formal-mathfin (abierto) | Media con marginales enteras | $n = 3$ con marginales de la familia de Panjer, por programación lineal |
| 3 | Feige para $\delta < 1$ | arXiv 2607.23980 y 2607.24528 | Baja a media; muy competido | $n = 2, 3$ |
| 4 | Seguimientos de Miao 2611.00827 (§7) | el propio paper | (c) media | Cotas de error del esquema |
| 5 | Cramér–Lundberg con inversión proporcional (casos abiertos) | arXiv 2604.08745 v2 | Media a baja | Erlang(2) |
| 6 | Tiempo de ruina con siniestros $E_k$, $k \ge 3$ | arXiv 2611.01886 §9 | Alta (riesgo de que ya esté resuelto) | $k = 3, 4$ |
| 7 | Wang OP10 (mezclabilidad completa unimodal) | Wang 2015 | Media a baja | |
| 8 | Wang OP5 / MF-OP-016 | Wang 2015; formal-mathfin | Baja | $d = 2$ |
| 9 | Dividendos con $n \ge 2$ aseguradoras / MF-OP-013 | Azcue y Muler; formal-mathfin | Baja | |
| 10 | Huecos del orden de Panjer (Beknazaryan y Adamic, Metrika 2022): ¿es necesaria la condición (18)?, clausura bajo composición | implícitos en el paper (no los declaran abiertos) | Alta | Contraejemplos explícitos |
| 11 | Recursión para Panjer mixto con siniestros intercambiables | Tzaninis y Bozikas 2024 (anunciado por ellos como "forthcoming") | Media | Probablemente lo cierran ellos |

**Descartados (ya cerrados):** Diaconis–Perlman, log-concavidad de la Poisson compuesta, Samuels, Gaffke, De Vylder–Goovaerts, Wang OP1, Wang OP7 (en disputa).

## Recomendación
1. **Orden convexo mínimo con marginales de Panjer (#2).** Para sumas enteras con media fija, el orden convexo queda determinado por las primas stop-loss en retenciones enteras. Por lo tanto, existe mínimo si y solo si un mismo acoplamiento minimiza a la vez todas las $E(S-k)_+$, y eso es un problema de factibilidad lineal.
   - Primer paso: programación lineal con $n = 3$ y marginales Poisson, binomial y binomial negativa truncadas, barriendo los parámetros.
   - Lean certifica con aritmética racional exacta.
   - Destinos: IME, Dependence Modeling o EAJ.
2. **Milojević–Sudakov (#1).** Optimización numérica para $m \le 8$, pesos extremales y certificación en Lean para $m \le 4$. Destinos: Statistics & Probability Letters o Electronic Communications in Probability.
3. **Huecos de Beknazaryan y Adamic (#10)** o **Miao (c)**: factibles en semanas.

## Sin verificar
Barritz (Zenodo 23816161); arXiv 2606.18119; la formalización Lean de Feige de Zhang (2026); Loisel y Minier (2023); el estado de Wang OP5 y OP10 en las citas; si la estructura de raíces para $E_k$ ya figura en Gerber y Shiu.
