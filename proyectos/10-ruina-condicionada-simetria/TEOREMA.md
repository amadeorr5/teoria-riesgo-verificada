# Proyecto 10 — La Conjetura 2.9 de Lorek–Markowski es verdadera

Autor: Amadeo Rodríguez Ribas (FCE-UBA, ORCID 0009-0006-9363-9605). La IA se usó para explorar y probar ideas, buscar literatura y llevar la demostración a Lean.

Etiquetas: **[D]** demostrado en papel · **[L]** verificado en Lean · **[N]** numérico · **[C]** conjetura.

## 1. Marco exacto (versión publicada, MCAP 27:54, 2025, §2)

- N ≥ 2. Cadena de Markov X en E = {0, …, N} con P(i, i+1) = p(i), P(i, i−1) = q(i), P(i, i) = 1 − p(i) − q(i). Para 1 ≤ i ≤ N−1: p(i), q(i) > 0 y p(i) + q(i) ≤ 1. Además p(0) = q(0) = p(N) = q(N) = 0, así que 0 y N son absorbentes.
- r(i) = q(i)/p(i). T_{0:i:N} = tiempo de absorción partiendo de i. W_{0:i:N} = T_{0:i:N} condicionado a X_T = N, y B_{0:i:N} = condicionado a X_T = 0.
- "p ↔ q": la cadena con p' = q, q' = p. R es *simétrica en p y q* si R =d R(p ↔ q).
- **Teorema (de los autores):** si r es constante, E W_{0:i:N} es simétrica.
- **Conjetura 2.9.** Si r(i) = r es constante, la **ley** de W_{0:i:N} es simétrica en p y q. Antecedentes: Beyer–Waterman (1977) con p + q = 1 constantes, y Lengyel (2009) con p + q < 1 constantes.

## 2. Teorema 1 [D] [L]

Sea w(n, i) = P_i(T = n, X_T = N), y w'(n, i) la misma probabilidad para la cadena con p y q intercambiados. Si q(i) = r·p(i) para 1 ≤ i ≤ N−1, entonces

  r^i · w'(n, i) = r^N · w(n, i)  para todo n ≥ 0 y 0 ≤ i ≤ N.

*Prueba (por trayectorias).* Una trayectoria de i a N, que no toca 0 ni N antes del paso n, tiene U pasos hacia arriba, D hacia abajo y algunos en el lugar, con U − D = N − i. Al intercambiar p con q:
- cada paso hacia arriba desde x pasa de p(x) a q(x) = r·p(x);
- cada paso hacia abajo pasa de q(x) a p(x) = q(x)/r;
- los pasos en el lugar no cambian.

El peso de la trayectoria queda multiplicado por r^{U−D} = r^{N−i}. Se suma sobre trayectorias. ∎

*Prueba (por inducción, la de Lean).* w(0, i) = [i = N], y para 1 ≤ i ≤ N−1,

  w(n+1, i) = p(i) w(n, i+1) + q(i) w(n, i−1) + (1 − p(i) − q(i)) w(n, i).

Con la hipótesis inductiva:
- r^i q(i) w'(n, i+1) = p(i) · r^{i+1} w'(n, i+1) = p(i) r^N w(n, i+1);
- r^i p(i) w'(n, i−1) = q(i) · r^{i−1} w'(n, i−1) = q(i) r^N w(n, i−1);
- el término de quedarse es igual. ∎

No hacen falta ni r ≠ 0 ni p + q ≤ 1: es una identidad algebraica.

**Corolario (Conjetura 2.9) [D] [L].** Si r > 0, sumando en n queda ρ'(i) = r^{N−i} ρ(i), donde ρ(i) = P_i(τ_N < τ_0). Entonces

  P(W'_{0:i:N} = n) = w'(n, i)/ρ'(i) = w(n, i)/ρ(i) = P(W_{0:i:N} = n)  para todo n.

La ley de W_{0:i:N} es simétrica en p y q.

**Lo mismo para B [D] [L].** Las trayectorias perdedoras tienen U − D = −i, así que el factor es r^{−i} y la ley de B_{0:i:N} también es simétrica. Más en general vale para cualquier subjuego G(p, q, j, i, k) con r constante en j < x < k. La ley de T sin condicionar **no** es simétrica en general: es una mezcla de W y B con pesos ρ(i) y 1 − ρ(i), que sí cambian.

## 3. Lectura por la transformada h de Doob [D] [L] — el método es de Beyer–Waterman (1977)

*Atribución (revisión del 02/12/2026).* Este argumento es el de Beyer–Waterman (Math. Mag. 50(1), 1977, pp. 43–44). Ellos trabajan con tasas dependientes de la posición, λ_z y μ_z = 1 − λ_z, sin lazos, calculan la cadena condicionada (sus fórmulas (2) y (3)) y observan que, si x_j = μ_j/λ_j no depende de j, las dos cadenas condicionadas coinciden. Como en su modelo λ + μ = 1, el cociente constante obliga a tasas constantes, pero el cálculo vale palabra por palabra con lazos y con p(i), q(i) variables de cociente constante. Lo que hacemos acá es aplicarlo al marco de Lorek–Markowski.

Sea ρ(i) = (1 − r^i)/(1 − r^N) con r ≠ 1, y sea ρ' la misma fórmula con 1/r. La cadena condicionada a ganar es la transformada h de Doob con h = ρ. Sus probabilidades son
- de subir: p̃(i) = p(i) ρ(i+1)/ρ(i);
- de bajar: q̃(i) = q(i) ρ(i−1)/ρ(i);
- de quedarse: 1 − p(i) − q(i), porque ρ es armónica.

Como ρ'(i) = r^{N−i} ρ(i):
- p̃'(i) = q(i) ρ'(i+1)/ρ'(i) = r p(i) · r^{−1} ρ(i+1)/ρ(i) = p̃(i);
- q̃'(i) = q̃(i).

**Las dos cadenas condicionadas son idénticas** (Beyer–Waterman 1977, extendido). Coincide la ley de toda la trayectoria condicionada, no sólo la de W. Lean: `nucleo_h_transformada`, que usa la fórmula cerrada ρ(i) = (1 − r^i)/(1 − r^N) (`rhoF`); en Lean **no** está ligada a `rho` = Σ' w. Con r = 1 la conjetura es trivial, porque p = q.

**Recíproca para las cadenas [D].** Beyer–Waterman lo afirman ("in general, (2) and (3) will not have the same value unless x_j is independent of j") sin dar la prueba; acá va la prueba. Con N ≥ 3, las cadenas condicionadas de (p, q) y de (q, p) coinciden ⇔ r es constante.

*Prueba.* Sea g = ρ'/ρ.
- Igualar las probabilidades de subir en i da g(i+1)/g(i) = 1/r(i).
- Igualar las de bajar en i+1 da g(i+1)/g(i) = 1/r(i+1).
- Entonces r(i) = r(i+1) para 1 ≤ i ≤ N−2. ∎

**Recíproca para la ley de W: falla si se mira un solo arranque.**
- Con N = 3 [D]: la ley de W_{0:i:3} es simétrica, para i = 1 o para i = 2, ⇔ p(1)q(2) = p(2)q(1) ⇔ r(1) = r(2). Lo da un cálculo simbólico exacto de las funciones generadoras (`exp01`): el numerador de la diferencia es z^k (z−1)(p_1 q_2 − p_2 q_1)·(factores que no se anulan para z ∈ (0, 1)).
- Con N = 4 y arranque i = 1 [D]: la ley es simétrica ⇔ r(1) = r(3) y [r(2) = r(1) o p(1) = p(3)] (`exp03`, coeficientes exactos). **Hay leyes simétricas con r no constante:** p = (1/5, 1/7, 1/5), r = (2, 1/3, 2).
- En ese ejemplo, la ley también es simétrica desde i = 2 [D] y **no** lo es desde i = 3 (`exp04`, exacto; la revisión lo confirmó comparando las funciones generadoras como funciones racionales). La justificación de i = 2: w(·, 2) y w'(·, 2) satisfacen recurrencias lineales de orden ≤ 3 (hay 3 estados transitorios). Si w(n, 2) = c·w'(n, 2) para n ≤ 40 (exacto), la diferencia, que satisface una recurrencia de orden ≤ 6, es idénticamente nula.
- Conjetura [C]: la ley de W_{0:i:N} es simétrica **para todo** arranque i ⇔ r es constante. Respaldo:
  - N = 3 [D];
  - para N = 4 y 5, mínimos cuadrados conjuntos desde 60 arranques al azar terminan siempre en r casi constante [N] (`exp05`).

## 4. Novedad

- La versión publicada (Methodol. Comput. Appl. Probab. 27:54, online 26/06/2025, acceso abierto CC-BY) enuncia la Conjetura 2.9 como abierta (texto verificado en el PDF el 02/12/2026).
- Trabajos que citan el paper (OpenAlex, 02/12/2026): ninguno la resuelve.
- **El método no es nuevo.** Beyer–Waterman (1977) tienen el argumento de la transformada h con tasas dependientes de la posición, y afirman que las cadenas condicionadas coinciden cuando μ_j/λ_j es constante (§3). Lengyel (2009, Teo. 6) tiene la identidad del Teorema 1 en forma de funciones generadoras, U(x; p, q)/U(x; q, p) independiente de x, para p y q constantes con lazos, y la prueba con fórmulas cerradas.
  - Lorek–Markowski citan a los dos sólo para el caso constante, sin notar que el argumento de BW cubre su conjetura.
- **Lo que es nuestro:**
  1. cerrar explícitamente la Conjetura 2.9 (2025), observando que el argumento cubre p(i), q(i) variables con lazos;
  2. la prueba por reponderación de trayectorias e inducción, formalizada en Lean (también para B);
  3. los resultados sobre la recíproca de la ley de W: con N = 3 un arranque fuerza r constante, y con N = 4 hay un contraejemplo de un solo arranque. No aparecen en BW, en Lengyel ni en LM.
- El formato adecuado es una nota corta o un comentario.
