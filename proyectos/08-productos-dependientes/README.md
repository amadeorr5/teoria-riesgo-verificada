# 08 — Cotas exactas de E[X₁⋯X_d] cuando falla la paridad, y marginales discretas

**Estado:** En curso (02/12/2026). Teorema 1 (signos) [D, N]. Teorema 2: valor exacto de M₃ con θ = −1 [D, N], revisado. Teorema 3: tres regímenes con θ idénticas: (C) θ ≥ −1/3, M₃ = 1/4; (B) −2/3 ≤ θ ≤ −1/3, [D]; (A) θ < −2/3, [D, N] (con el lema de la franja). Corolario 4 [D]: condición exacta para M₃ = 1/4 con θ distintas. Teorema 5: los dos ejemplos del paper fuera de esa condición, [D, N]: 5.1, (−0,99; −0,98; −0,97), M₃ = 0,1845335…; 5.2, (0,99; −0,99; 0), M₃ ≈ 0,2398548, patas más bloque de paridad con β = 1/99. Teorema 6 [D]: la familia (t, −t, 0) entera, con forma cerrada. Sección 7: mapa de fases por σ = min ε·θ (fase 1 si σ ≥ −1, fase 2 si −2 ≤ σ < −1 con β = 2/|σ| − 1, fase 3 si σ < −2); las fronteras son [D] y las estructuras generales [C, N]. Teorema 7 [D]: fase 2 con θ distintas si todas θ_i ≤ 0 o dos iguales (resto: [D] módulo una condición verificada numéricamente). Proposición 8: tramo P > 0 de la fase 3 [D]; el bloque negativo general [C, N]. Lema C (§9) y Teorema 9 (§10), con certificados por intervalos (exp19, exp20): el Teorema 7 vale en toda la fase 2 y la fase 3 queda completa. Mapa de fases cerrado para |θ_i| < 1 salvo la estructura en σ = −2 fuera de (−1, −1, 0) [C]. Revisión 5: Lema C y Teorema 9 correctos [D]. Borrador de nota en inglés en `nota/` (LaTeX, refs.bib y PDF), pendiente de la lectura de Amadeo. Apunte de estudio en `apunte/`.
**Inicio:** 2026-12-02 (radar R16)

## Enunciado
Blier-Wong & Chen, *Sharp bounds for products of dependent random variables*, arXiv:2604.22667 (v2):
- M_d = sup E[X₁⋯X_d] y m_d = inf E[X₁⋯X_d] sobre los acoplamientos con marginales F_i.
- La cota universal ±E[∏G_i⁻¹(U)] (donde G_i es la ley de |X_i|) se alcanza si y sólo si el vector de sesgo de signo p_u está en el politopo de paridad par (impar) para casi todo u (Teoremas 1–2, para marginales absolutamente continuas).
- **Abierto, según la conclusión del paper:** (a) los valores exactos y los acoplamientos óptimos cuando falla la paridad; (b) las marginales discretas.

## Resultados (ver `TEOREMA.md`)
- **Teorema 1 [D, N]: marginales de signo**, X_i ∈ {−c_i, c_i} con q_i = P(X_i < 0). Con g(S) = Σ_{i∈S}(1−q_i) + Σ_{i∉S} q_i:
  - M_d = ∏c_i · (1 − 2δ_impar(q)), con δ_impar(q) = max(0, max_{|S| impar} (1 − g(S)));
  - m_d = −∏c_i · (1 − 2δ_par(q)), con δ_par(q) = max(0, max_{|S| par} (1 − g(S))).

  Los acoplamientos óptimos son explícitos: un átomo en el patrón S violado y el resto en el politopo de paridad. Verificado contra el LP exacto en 3000 casos con d = 2..6 (`exp01`).
- **[N] Las densidades lineales del Ejemplo 1** del paper, con θ = (−0,99; −0,98; −0,97) y (0,99; −0,99; 0): el LP multimarginal (`exp02`, n = 30) da M₃ ≈ 0,184 y M₃ ≈ 0,239, en línea con sus BRA (0,18 y 0,24).
  - Optimizar los signos nivel a nivel, dejando los módulos comonótonos, da mucho menos (−0,089 y 0,101). Por lo tanto el óptimo **rompe** la comonotonía de los módulos.
  - El plan óptimo tiene "patas": en cada pata dos coordenadas son comonótonas y la tercera es antimonótona.

## Novedad / estado del arte
- El paper es de 2026 (v2 del 06/09/2026) y deja el problema abierto. No encontré trabajos posteriores.
- El Teorema 1 es, en esencia, la distancia de q al politopo de paridad (Jeroslow, 1975). Su novedad es modesta: sirve como pieza para el caso discreto general.

## Plan
1. Marginales discretas generales con d = 3 (LP exacto en racionales y certificado dual), buscando estructura.
2. El caso continuo de las densidades lineales: conjeturar las patas a partir del LP y probarlas por dualidad con potenciales explícitos.

## Decisiones
- 2026-12-02: empezar por el caso de signos, que es el núcleo combinatorio: cuando los módulos son constantes, el problema es sólo de paridad.

## Fuentes
- Blier-Wong, Chen, arXiv:2604.22667 (2026).
- Bernard, Chen, Rüschendorf, Vanduffel, Statist. Probab. Lett. 199 (2023) 109853.
- Jeroslow, R. G. (1975), Discrete Math. 11, 119–124 (descripción del politopo de paridad).
