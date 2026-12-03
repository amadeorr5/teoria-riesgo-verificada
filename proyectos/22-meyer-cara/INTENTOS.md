# 22 — Intentos

## Intento 1 (2026-12-03)
- Leí la fuente TeX (arXiv:2509.24747 v2), con las definiciones de 𝒰_v, ≤_v y medida de riesgo monetaria en 𝒳 = L^∞.
- Lema de ventanas [D]: por la cash-aditividad, la consistencia con ≤_v da la consistencia con ≤_γ para pares de rango ≤ K, siempre que R_v ≥ γ en alguna ventana de largo 2K. Teorema: si Γ(v) > −∞, no hay contraejemplos. Eso cubre toda v con liminf > −∞ en alguna cola.
- Caso abierto: Γ(v) = −∞ (por ejemplo, R_v = −√(1+x²)). La descomposición en contracciones locales no cierra en finitos pasos, y falta continuidad de ρ.

## Intento 2 (2026-12-03): el caso Γ(v) = −∞ se cierra; no hay contraejemplo
- Busqué primero un contraejemplo para R_v = −√(1+x²). El candidato natural es la mínima v-Meyer, ρ*(X) = −inf{c : X R* δ_c}, con R* la clausura transitiva de los órdenes ≤_v trasladados. Es v-Meyer, y toda v-Meyer es ≥ ρ*. Habría contraejemplo si ρ* quedara por encima de −CE_λ para todo λ.
- Pero las ventanas *chicas* alrededor del máximo de R_v (trasladables a cualquier lugar por cash-aditividad) permiten pasos locales que son mejoras para R ≥ γ, con γ < sup R_v. Una cadena de ruina del jugador con esos pasos lleva de δ_z a una ley que, tras *finitos* pasos, domina estocásticamente a A = (1−p)δ_a + pδ_b, si z > CE_γ(A). No hace falta continuidad de ρ, porque la holgura y la antitonía cubren la masa no absorbida. Ése era el bloqueo del Intento 1.
- Con Strassen en la escala 𝔢_β, más particiones en dos puntos y una holgura δ/N por paso, sale el Teorema 3.3 [D]: todo v-Meyer es b*(v)-SD-consistente; si b* = ∞, sólo queda el peor caso.
- Corolario: si R_v es continua, v-Meyer ⇔ (sup R_v)-Meyer. Responde la pregunta ("none do") y extiende el Thm `thm:unbounded`, por ejemplo a R_v = x²(sin x + 1), que la fuente deja afuera.
- exp01 [N] con R_v = −√(1+x²), γ = −1.05, A = ±4, z = CE_γ(A) + 0.01:
  - ningún paso único sirve (margen 0.058 > 0);
  - los 28 pasos locales son válidos;
  - en 135 pasos, P(b) = 0.500095 ≥ ½.
- Corregí dos detalles del Intento 1:
  - 𝒰(I) es "dos veces derivable", no C² (fuente, l. 324);
  - la extensión de la §1 ahora es explícita y no supone R continua.
- Novedad: 0 citas en OpenAlex y Semantic Scholar; arXiv sin trabajos posteriores sobre el tema. Revisé las fuentes TeX de 2608.03466, 2606.26031, 2610.32959 y 2608.07122: ninguna lo trata.
