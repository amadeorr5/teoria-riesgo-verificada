# 19 — Mezclas conjuntas NA: ¿se puede pasar a una intercambiable?

**Estado:** En exploración (03/12/2026).
- Fuente cotejada en el TeX. Ninguna cita la resuelve. n ≤ 3 ya estaba (en el TeX de los autores, fuera del documento compilado); lo abierto es n ≥ 4.
- [D] Sí para F con dos puntos, para F con masas múltiplos de 1/n, y para las JM NA de tipo "producto condicionado a la suma" (con marginales iguales ya son intercambiables).
- [D] Sin suma constante, la simetrización no preserva NA (Prop. 5, n = 4). Ejemplo exacto: dos pares iid de una ley G en {0,1,2}² con diagonal nula, a = 41/200; la covarianza testigo vale 3110039/3600000000.
- [D] Con test lineales y con funciones crecientes de las sumas de pares, el simetrizado de cualquier JM cumple la desigualdad (PRUEBA §5).
- **[D] Conjetura C falsa (Prop. 6, certificado exacto):** hay una 4-JM NA en {0,…,4} (suma 8, marginales iguales, 36 átomos racionales) cuyo simetrizado no es NA (covarianza 2,31e−4). La técnica de prueba de la fuente (simetrizar) no se extiende a NA.
- [D] Para esa F sí existe una JM intercambiable NA (Prop. 7), así que no es contraejemplo a la pregunta.
- [N] En {0,1,2}, {0,1,2,3} (n = 4) y {0,1,2} (n = 5, tipo (2,3)), el simetrizado de las JM NA halladas sigue siendo NA. La violación necesita al menos 5 valores.
- [D] Prop. 8: con n = 4 y soporte {0,1,3} (o {0,2,3}), F es completamente mixable pero no admite ninguna JM NA si F(0) < 12/25 (covarianza ≥ w(24−25w)/36).
- **Pregunta del paper: sigue abierta.** Ninguna F probada está en N∖E [N]. En todo lo probado, N = E. Ronda cerrada el 03/12; ver INTENTOS, intento 4.
**Inicio:** 2026-12-03 (radar R7)

## Enunciado
Sea F una distribución en ℝ y n ≥ 2.
- Una **n-mezcla conjunta** (*joint mix*, JM) con marginal F es un vector X = (X_1, …, X_n), con X_i ~ F para cada i y X_1 + ⋯ + X_n = c casi seguramente.
- X es **NA** si Cov(f(X_A), g(X_B)) ≤ 0 para todo par de conjuntos disjuntos A, B ⊂ [n] y toda f, g crecientes coordenada a coordenada con segundos momentos finitos (Def. 1(iv) de la fuente).

**Pregunta (Koike–Lin–Wang, §3, tras la Prop. 2, texto literal de arXiv:2204.11438v4):** la Prop. 2 dice "If a univariate distribution function F supports an NSD n-joint mix, then F supports an exchangeable NSD n-joint mix. The statement holds true if NSD is replaced by NOD, NUOD or NLOD." A continuación: "One may wonder whether Proposition 2 holds with NSD replaced by NA. Unfortunately, this question remains open, as our proof for Proposition 2 does not extend to NA."

Es decir: si F admite una n-JM NA, ¿admite una n-JM NA **intercambiable**?

## Novedad / estado del arte
- **Fuente leída:** TeX de arXiv:2204.11438v4 (e-print `JM_final.tex`, 03/01/2024), §2–§3 y §6. Publicado en Math. Oper. Res. 49(4) (2024) 2786–2802.
- **n ≤ 3 es fácil, y los propios autores lo tenían.** En el TeX, después de `\end{document}` (texto que no se compila, así que probablemente no está en la versión publicada), hay una "Proposition (exchangeable_NA)": para n ≤ 3 la respuesta es sí. La prueba simetriza con una permutación uniforme Π independiente: si n ≤ 3, en toda bipartición uno de los bloques tiene un solo elemento, y E[f(X^Π_A) | Π] no depende de Π cuando |A| = 1, porque las marginales son iguales. **Lo abierto es n ≥ 4**, y la única bipartición problemática en n = 4 es la de tipo (2, 2).
- Citas en OpenAlex (03/12/2026): 4. Ninguna resuelve la pregunta.
  - Su–Hu, arXiv:2609.23313: NRD completa no implica NA (contraejemplo en {0,1,2}⁴, hallado con el sistema multiagente Eureka). Es otra pregunta, pero es la misma zona y el mismo método.
  - Las otras tres (2024 copulas, arXiv:2511.21929, arXiv:2611.20365) son de otros temas.
- Búsqueda en arXiv ("joint mix" AND "negatively associated") y en la web: nada posterior que la resuelva.
- **Conclusión:** la pregunta sigue abierta para n ≥ 4, en la medida de lo revisado.

## Plan
1. Biblioteca exacta (racionales) para NA con soporte finito. Criterio: NA ⇔ P(X_A ∈ U, X_B ∈ V) ≤ P(X_A ∈ U)P(X_B ∈ V) para biparticiones (A, B) de [n] y conjuntos superiores U, V. Vale porque toda función creciente en una grilla finita es una constante más una combinación positiva de indicadoras de superiores.
2. n = 4, F en pocos puntos. Partir de JM NA no intercambiables conocidas, por ejemplo pares contramonótonos independientes (Y, c−Y, Y′, c−Y′) con F simétrica, y estudiar la fibra intercambiable con marginal F. Por la Prop. 4 de la fuente y su Teorema 3, esa fibra es un politopo: mezclas de las leyes uniformes en las órbitas de vectores de suma c.
3. Si alguna F tiene fibra intercambiable sin puntos NA, eso es un contraejemplo con certificado finito. Si no, intentar probarlo para F en dos o tres puntos, o para n = 4 en general.

## Decisiones
- 2026-12-03: reclamado por decisión del coordinador (después de cerrar el Proyecto 18).

## Fuentes
- T. Koike, L. Lin, R. Wang, *Joint mixability and notions of negative dependence*, Math. Oper. Res. 49(4) (2024) 2786–2802; arXiv:2204.11438v4.
- K. Joag-Dev, F. Proschan, *Negative association of random variables with applications*, Ann. Statist. 11 (1983) 286–295.
- Radar: PLAN.md, R7.
