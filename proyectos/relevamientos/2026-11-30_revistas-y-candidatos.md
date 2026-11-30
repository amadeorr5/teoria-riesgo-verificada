# Relevamiento: revistas y candidatos a formalizar (2026-11-30)

Lo hizo un agente de búsqueda; las verificaciones adicionales de Claude están marcadas con ✔.
Lo que dice **[VERIFICAR]** no se confirmó en la fuente.

## Bibliotecas que también tienen material actuarial (sumar al chequeo de novedad)
- **facebookresearch/atlas-lean**: `Domains/Economics/Actuarial/` (Thiele determinista, ChainLadder, LatticeStopLoss, AdjustmentCoefficient). **No estaba en el barrido de la Fase 1**: revisarlo antes de cada etapa.
- **LeanPool**: `Copula/Comonotonic.lean`.
- **helenkwok/StochCraft**: álgebra de Pollaczek–Khinchine (espera media M/G/1).
- **formal-mathfin**: ChainLadder (solo la media de Mack), EsscherPremium, Spectral, ConvexOrder y ConvexOrderSums.

## A. Revistas y congresos

| Destino | Encaje | Acceso / costo | Notas |
|---|---|---|---|
| **European Actuarial Journal, formato *Letters*** ✔ | **Hasta 5 páginas**: resultados cortos y aplicaciones nuevas de conceptos existentes | Híbrida | **El mejor destino inmediato para la nota de Sundt–Jewell** (hoy tiene 6 páginas; hay que recortar una). https://link.springer.com/journal/13385/aims-and-scope |
| Annals of Formalized Mathematics ✔ | Formalización con aporte nuevo | Diamante, 0 € | No acepta reformalizaciones sin aporte. Encaja con el candidato 5 (Fackler). |
| ASTIN Bulletin | Cualquier rama actuarial; pide el código como material suplementario | Híbrida | Política de IA de Cambridge: declarar el uso; la IA no puede ser autora. |
| Scandinavian Actuarial Journal | Métodos matemáticos para seguros | Híbrida, sin cargo si no se pide acceso abierto | T&F: declarar herramienta, versión y uso de la IA. |
| Annals of Actuarial Science | Publicó Fackler (2023) sobre la clase de Panjer | Híbrida | |
| North American Actuarial Journal | Bueno para trabajos de docencia | Híbrida | |
| Variance (CAS) | Seguros generales | Abierta, 0 € | |
| Insurance: Mathematics and Economics | Solo si hay resultado nuevo | Híbrida | Elsevier: documentar el uso de IA. |
| Journal of Automated Reasoning | Formalización; formato corto *Proof Pearls* | Híbrida [VERIFICAR] | |
| ITP (LIPIcs) | Hasta 16 páginas, revisión doble ciega | Abierta | La convocatoria 2027 aún no salió. |
| CPP 2028 | | ACM | El plazo de CPP 2027 cerró en septiembre de 2026. |
| CICM | Artículos y trabajos en curso | | La convocatoria 2027 aún no salió. |
| Lean Together | Charla virtual en enero | Gratis | |
| Risks (MDPI) | Rápida | ~1800 CHF [VERIFICAR] | Solo como plan B; prestigio discutido. |
| Dependence Modeling | Cotas de VaR y *mixability* | 1050 € | |
| SOA ARCH | Sin arbitraje | Gratis | No cuenta como publicación revisada. |

## B. Candidatos (orden de prioridad)

| # | Resultado | Fuente | ¿Formalizado? | Dificultad |
|---|---|---|---|---|
| 1 | Recursión de Panjer | Panjer 1981, ASTIN 12 ✔ | No | Baja a media |
| 2 | Clase (a,b,1) | Sundt & Jewell 1981 ✔ | No | Media |
| 3 | Enumeración de Willmot (logarítmica, ETNB) | Willmot 1988, ASTIN 18(1) ✔ | No | Media a alta |
| 4 | Orden k | Hess, Liewald & Schmidt 2002, ASTIN 32(2) | No | Alta |
| 5 | **Una sola fórmula para todas las clases (a,b,n)** | **Fackler 2023, Annals of Actuarial Science 17(1):145–169** ✔ | No | Media a alta |
| 6 | Binomial negativa en Mathlib | — | No | Baja a media (ya está hecha la mitad) |
| 7 | Clase de Sundt (k términos) | Sundt 1992, ASTIN 22(1):61–80 | No | Media |
| 8 | Recursión de De Pril (modelo individual) | De Pril 1986, ASTIN 16(2):109–112 | No | Media |
| 9 | Orden estocástico por factorización de Panjer | Beknazaryan & Adamic 2022, Metrika 85 | No | Media |
| 10 | Panjer mixto | Tzaninis & Bozikas 2024, arXiv:2406.17726 | No | Media a alta |
| 11 | Credibilidad de Jewell (familias exponenciales; con la corrección de 1975) | Jewell 1974, ASTIN 8(1):77–90 | No | Media a alta |
| 12 | Bühlmann–Straub como proyección en L² | [VERIFICAR referencia] | Solo la versión sin pesos (formal-mathfin) | Media |
| 13 | Error de predicción de Mack | Mack 1993, ASTIN 23(2):213–225 | Solo la media | Media a alta |
| 14 | Hattendorff | Gerber, Leung & Shiu, NAAJ [VERIFICAR] | No | Baja a media |
| 15 | Cotas convexas comonotónicas | Kaas–Dhaene–Goovaerts 2000; Dhaene et al. 2002, IME | Parcial | Media |
| 16 | Transformada de Wang | Wang 2000, Journal of Risk and Insurance 67(1) | No [VERIFICAR] | Media |
| 17 | Gerber–Shiu (ecuación de renovación defectuosa) | Gerber & Shiu 1998, NAAJ 2(1) | No | Alta |
| 18 | Conjetura abierta sobre orden ≤skew en distribuciones estables | arXiv:2411.10139 [VERIFICAR autores] | — | Alta |
| 19 | Arrow (deducible óptimo) y Borch | [VERIFICAR] | No | Media |

## C. Los 5 proyectos recomendados
1. **Panjer + (a,b,1) + binomial negativa en Mathlib** (1, 2, 6) → PR a Mathlib + *Letter* en European Actuarial Journal, o nota en ITP.
2. **"Panjer class revisited" verificado** (3, 4, 5): Willmot, Hess et al. y la fórmula única de Fackler → **Annals of Formalized Mathematics** o ASTIN.
3. **De Pril + clase de Sundt** (7, 8): "recursiones de agregación certificadas" → ASTIN o *Proof Pearl* en Journal of Automated Reasoning.
4. **Bühlmann–Straub + Jewell 1974/1975 como proyección en L²** (11, 12) → Scandinavian Actuarial Journal o European Actuarial Journal.
5. **Hattendorff + error de Mack** (14, 13): varianza de sumas de incrementos de martingala → NAAJ (docencia) y ASTIN.
