# 06 — Apuesta reactiva: ¿para qué p vale N(z) ≤ 1? (radar R10)

**Estado:** En exploración (02/12/2026). Probado: 1/24 ≤ t* ≤ t_g. **Certificado con aritmética entera exacta y verificador independiente: p* < 0,4993** (el paper tenía 0,49998). Estimación numérica: p* ≈ 0,4992, suponiendo la Conjetura A (sup N = lím N(2^k)). Falta: cota superior rigurosa y prueba de la Conjetura A (o de la Conjetura B, más fuerte).
**Inicio:** 2026-12-02

## Enunciado
Guha Roy, Peres, Qin y Zuo, *Survival probability in reactive gambling: monotonicity, singularity, and Hölder continuity*, arXiv:2512.10754 (v2, 22/09/2026), §5.

Sean p ∈ (0, 1/2), q = 1 − p y t = pq. Sea V la serie con V(0) = 1 y V(x) = 1/(1 − t x V(x²)). Definimos

  1/Q(x) = Π_{j≥0} V(x^{2^j}) = Σ_{z≥0} N(z) xᶻ,

donde Q(x) = Σ_{z fibbinario} (−t)^{b(z)} xᶻ. Equivalentemente, con la fórmula (5.7) del paper,

  N(m) = Σ_{α : Σ_j α_j 2^j = m} t^{Σα_j} Π_{j≥1} C(α_{j−1} + α_j, α_j).

**Pregunta abierta** (final de la Prop. 5.5): ¿para qué p ∈ (0, 1/2) vale N(z) ≤ 1 para todo z? Por su Corolario 5.4, son exactamente los p en los que el exponente de Hölder de borde a(p) = −log₂(1−p) vale globalmente, con constante 1. Además hay una dicotomía: o N ≤ 1 en todo z, o sup N = ∞.

Lo que se sabe: el paper certifica N(2¹³⁰⁰) > 1 para 0,49998 ≤ p < 1/2 y dice explícitamente que no localiza el umbral. arXiv tiene v2 como última versión (verificado el 02/12/2026) y no encontré trabajos posteriores.

## Resultados (ver INTENTOS.md)
- **Probado** (argumentos cortos, en `PRUEBA.md`):
  1. Monotonía en t y existencia del umbral: el conjunto {t : N(z) ≤ 1 ∀z} es un intervalo cerrado [0, t*].
  2. N(2z) ≥ N(z), así que N(2^k) ↑ g(t) := lím N(2^k).
  3. g(t) = Σ c_n tⁿ, con c_n enteros dados por una suma explícita sobre sucesiones de acarreos (1, 1, 3, 7, 23, 63, 231, 729, 2595, …).
  4. t* ≤ t_g := sup{t : g(t) ≤ 1}.
  5. Representación de arriba hacia abajo: N(z) = (T_{b_{K−1}} ⋯ T_{b_0} w)(1). Criterio de supersolución: si φ ≥ w, T₀φ ≤ φ, T₁φ ≤ φ y φ(1) ≤ 1, entonces N ≤ 1 en todo z.
- **Conjetura A** (evidencia numérica): la función h = lím T₀^K w cumple T₁h ≤ h. De ahí saldría que sup_{z≥1} N(z) = g(t), y entonces t* = t_g: el umbral es exactamente la solución de g(t) = 1.
- **Numérico:** g(t) calculada con la cadena de acarreos (exp06–exp09). Ver la tabla en INTENTOS.md. N(2^{10301}) ≥ 1,0016 en p = 0,4993, así que p* < 0,4993. Esto está **certificado con enteros exactos** (`certificado/`, intento 7) y verificado por un script independiente. t_g está en p ≈ 0,4992.

## Fuentes
- arXiv:2512.10754v2 (PDF leído, §5 completo).
- PLAN.md, radar R10.
