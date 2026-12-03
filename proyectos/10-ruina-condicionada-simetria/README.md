# 10 — Ruina del jugador condicionada: simetría en p y q (Lorek–Markowski, Conj. 2.9)

**Estado:** Conjetura demostrada (en papel y en Lean, sin `sorry`), revisada (`revision.md`). El método es de Beyer–Waterman (1977): ver Novedad.
**Inicio:** 2026-12-02

## Enunciado
P. Lorek, P. Markowski, *Conditional Gambler's Ruin Problem with Arbitrary Winning and Losing Probabilities with Applications*, Methodol. Comput. Appl. Probab. 27:54 (2025), doi:10.1007/s11009-025-10181-7, arXiv:1812.00687, **Conjetura 2.9**:

> Ruina del jugador en {0,…,N} con r = q(i)/p(i) constante: la ley de W_{0:i:N} (duración condicionada a ganar) es simétrica en p y q.

## Resultados (detalle en `TEOREMA.md`)
- **Teorema 1 [D][L].** r^i · w'(n,i) = r^N · w(n,i), donde w(n,i) = P_i(T = n, X_T = N). Al intercambiar p y q, cada trayectoria ganadora se multiplica por r^{N−i}.
- **Corolario [D][L].** Sale la Conjetura 2.9: P(W' = n) = P(W = n) para todo n. Lo mismo vale para B (condicionada a perder) [D][L].
- **Transformada h [D][L].** Las dos cadenas condicionadas son idénticas (identidad de núcleos en Lean), así que coincide la ley de toda la trayectoria condicionada.
- **Recíproca [D].** Con N ≥ 3, las cadenas condicionadas coinciden ⇔ r es constante.
  - Para la ley de W: con N = 3, la simetría desde un arranque fuerza r constante [D].
  - Con N = 4 eso **falla**: p = (1/5, 1/7, 1/5) y r = (2, 1/3, 2) dan una ley simétrica desde i = 1 y desde i = 2, pero no desde i = 3 [D] (`exp03`, `exp04`).
  - Conjetura [C], con respaldo numérico (`exp05`): la simetría para todo i fuerza r constante.

## Novedad / estado del arte
- La versión publicada (acceso abierto) mantiene la Conjetura 2.9 como abierta: se leyó el PDF el 02/12/2026.
- OpenAlex no muestra trabajos posteriores que la resuelvan.
- **El método no es nuevo.** Beyer–Waterman (1977) ya calculan la transformada h con tasas dependientes de la posición, y afirman que las cadenas condicionadas coinciden si μ_j/λ_j es constante. Lengyel (2009, Teo. 6) tiene la identidad del Teorema 1 en funciones generadoras para p y q constantes con lazos.
- **Lo nuestro:** cerrar la Conjetura 2.9 de 2025, la prueba por trayectorias en Lean y la recíproca para la ley de W (N = 3; contraejemplo con N = 4 desde un solo arranque).
- Es un resultado corto. Conviene presentarlo como nota breve u observación.

## Estado de la formalización
- `lean/Simetria.lean`: compila sin `sorry`; `#print axioms` da sólo `propext`, `Classical.choice` y `Quot.sound`.
  - `RuinaCond.escala`: la identidad del Teorema 1, para todo n e i ≤ N.
  - `RuinaCond.ley_condicional_simetrica`: w'(n,i)/ρ'(i) = w(n,i)/ρ(i), con ρ = Σ' w.
  - `RuinaCond.escala_perder` y `RuinaCond.ley_perder_simetrica`: la versión para B.
  - `RuinaCond.nucleo_h_transformada`: igualdad de las probabilidades de subir y de bajar de las cadenas condicionadas, con ρ(i) = (1 − r^i)/(1 − r^N).
- Queda fuera de Lean:
  - la identificación de la recursión de primer paso con la ley de la cadena de Markov;
  - la sumabilidad de w(·, i) y ρ(i) > 0. `rho` es un `tsum` sin esas hipótesis: si w no fuera sumable, Lean daría ρ = 0 y la igualdad se volvería 0 = 0. Para una cadena genuina (p, q ≥ 0, p + q ≤ 1, 1 ≤ i ≤ N) w ≥ 0 es sumable con suma ρ(i) ∈ (0, 1], pero eso no está en Lean;
  - el vínculo entre la fórmula cerrada `rhoF` de `nucleo_h_transformada` y `rho`;
  - la fórmula clásica de ρ.

## Experimentos
- `exp01_simetria.py`:
  - (a) 200 casos al azar con racionales exactos (N ≤ 8, n ≤ 40), en los que la identidad r^i w' = r^N w se cumple exacta;
  - (b) N = 3 simbólico, la recíproca.
- `exp02_reciproca.py`: recíproca con p fijo y un solo arranque, por mínimos cuadrados (N = 4, 5).
- `exp03_N4_simbolico.py`: N = 4, i = 1, coeficientes exactos de la diferencia de funciones generadoras.
- `exp04_N4_no_constante.py`: ejemplo exacto con r no constante y ley simétrica desde i = 1 y i = 2.
- `exp05_todos_los_arranques.py`: búsqueda conjunta en todos los arranques (N = 4, 5).

## Decisiones
- 2026-12-03: nota corta en inglés (`nota/`, DRAFT) y apunte de estudio (`apunte/`).
- 2026-12-02: se formaliza la recursión del primer paso en lugar de construir la medida de la cadena. Es la definición estándar de P_i(T = n, X_T = N) y evita teoría de la medida.
- 2026-12-02: no se redacta mail a los autores; lo decide Amadeo.

## Fuentes
- Lorek–Markowski, MCAP 27:54 (2025), PDF publicado y fuente LaTeX de arXiv:1812.00687.
- W. A. Beyer, M. S. Waterman, *Symmetries for conditioned ruin problems*, Math. Mag. 50(1) (1977) 42–45 (leído por la revisión, pp. 43–44).
- T. Lengyel, *The conditional gambler's ruin problem with ties allowed*, Appl. Math. Lett. 22(3) (2009) 351–355, Teo. 6 (leído por la revisión).
