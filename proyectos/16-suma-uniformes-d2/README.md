# 16 — Suma de dos uniformes dependientes: ¿densidad ≤ 2 y orden convexo alcanzan?

**Estado:** En exploración. Sin resultado nuevo: la evidencia numérica apoya el "sí", pero no hay prueba.
**Inicio:** 2026-12-03

## Enunciado
Sea D₂ el conjunto de leyes de U + V con U, V ~ U[0,1] y dependencia arbitraria. **Problema 5.1** de Chaudhary–Khandelwal: si S tiene densidad ≤ 2 y S ≤_cx 2U, ¿está law(S) en D₂?

Reducciones del paper (no son nuestras):
- Por su Thm 4.1 alcanzan las escaleras con umbrales distintos 0 < η₁ < … < η_r < 1. Cada una da la cota Σ_ℓ P(S ≥ ξ_ℓ) ≤ B = 2Σ_q(1 − η_q).
- Por su Prop. 5.5(a), cada escalera vale en 𝓗₂ si y sólo si existe un φ convexo con ½∫φ + 2∫(N − φ)⁺ ≤ B, donde N = u□u.

Forma equivalente que usamos: con f = π_S (la función stop-loss), la cota pide max Σ_ℓ (−f′(ξ_ℓ)) ≤ B. El máximo es sobre las f convexas con (1 − x)⁺ ≤ f ≤ (2 − x)²/4 y f″ ≤ 2.

## Novedad / estado del arte
- Chaudhary & Khandelwal, arXiv:2610.24197 v2 (10/2026), §5 y §7. Resuelven estos casos:
  - densidad ≤ 1;
  - el corte exacto c = 2 para un escalón;
  - dos escalones;
  - saltos no crecientes;
  - escaleras equiespaciadas con c ≤ r + 1.
- También verificaron certificados en las grillas 1/8, 1/12 y 1/16.
- No encontramos trabajos posteriores.

## Qué hicimos (03/12/2026)
- [N] `exp01_escaleras.py` resuelve un LP primal independiente del paper: g constante por celdas de ancho 1/M, con el orden convexo impuesto en los nodos. Es una relajación, así que sobrestima un poco el máximo. Se enumeraron todas las escaleras con umbrales en 1/8, 1/12 y 1/16 (32 767 en m = 16, M = 48).
  - Ninguna viola la cota.
  - El margen es 0 sólo con un escalón (cotas alcanzadas).
  - Con r ≥ 2, el margen mínimo aparece en los r umbrales consecutivos más altos, (m−r)/m, …, (m−1)/m, y crece con r. En m = 16 va de 0,0095 (r = 2) a 0,145 (r = 15).
  - Esto replica, por otra vía, la verificación del paper. No es nuevo.
- [N] `exp02_busqueda.py` hace búsqueda local en las grillas 1/40 y 1/48 con r ≤ 8.
  - El peor caso es siempre η₁ ≈ 1/4 (el escalón alcanzado) más un umbral pegado a 1.
  - Su margen es ≈ 0,005, compatible con la cota min(b−a, 1−b)/21 del Thm de dos escalones.
  - No aparece ninguna violación.
- [N] `exp03_dual.py` saca el certificado dual del LP. φ tiene muy pocas bisagras: en los ejemplos de 1/8 hay una o dos, más una parte afín.
- [N] `exp04_bisagras.py`, con m = 8 y r ≥ 2:
  - un φ de una sola bisagra certifica 112 de las 120 escaleras; fallan las que tienen el último umbral en 7/8;
  - con dos bisagras se certifican las 120.
  - El optimizador es Nelder–Mead, así que esto es una cota inferior de lo que se puede certificar.
- [N] `exp05_bisagras_muestra.py`, con 60 escaleras al azar en 1/20: el optimizador no encontró certificado de dos bisagras para [14,19]/20. Esa escalera tiene saltos no crecientes, y el Thm "gaps" del paper le da un certificado de dos bisagras con margen 0,0057 > 0, así que el fallo es del optimizador. La conjetura "dos bisagras bastan" **no** queda bien testeada.

## Conjeturas
- [C] La respuesta al Problema 5.1 es sí. Sólo hay evidencia numérica, la misma dirección que el paper.
- [C] Para cada escalera hay un certificado convexo con a lo sumo dos bisagras. Lo apoya m = 8 (120/120). Si fuera cierto, reduciría el problema a una familia de 4 parámetros por escalera.

## Decisiones
- 2026-12-03: elegido R5 porque R23 y R26 se trabaron (ver INTENTOS) y R5 era el ítem del PLAN sin proyecto con mejor prioridad. No se escribe nada a los autores; eso lo decide Amadeo.

## Fuentes
- R. Chaudhary, A. Khandelwal, *Sums of two dependent uniform random variables: a characterization by joint tail bounds*, arXiv:2610.24197 v2 (2026).
- Mao, Wang, Wang, J. Appl. Probab. 56 (2019).
