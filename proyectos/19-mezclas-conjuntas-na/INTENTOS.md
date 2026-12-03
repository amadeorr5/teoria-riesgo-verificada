# Proyecto 19: intentos

## Intento 1 (2026-12-03): fuente, novedad y búsqueda con n = 4
- **Fuente.** Se bajó el TeX de arXiv:2204.11438v4. El enunciado exacto y la cita están en el README.
  - Hallazgo: el caso n ≤ 3 está probado en el propio TeX, pero después de `\end{document}`, así que probablemente no figura en la versión publicada. Lo abierto es n ≥ 4.
- **Novedad.** Ninguna de las 4 citas de OpenAlex lo resuelve; tampoco aparece nada en arXiv ni en la web (03/12/2026).
- **Herramientas** (`experimentos/na.py`):
  - criterio NA exacto por conjuntos superiores (racionales);
  - versión vectorizada en coma flotante;
  - oráculo exacto para las biparticiones (1,3): umbral en X_i y clausura de peso máximo en la grilla de X_B, con un PL totalmente unimodular.
- **Casos fáciles [D]** (PRUEBA §2):
  - F con dos puntos;
  - F con masas múltiplos de 1/n;
  - leyes producto condicionadas a la suma (la construcción de Joag-Dev–Proschan): con marginales iguales ya son intercambiables, por un argumento de familia exponencial. O sea que esa fuente de JM NA no da contraejemplos.
- **Búsqueda (n = 4), candidato natural X^Π** (por la reducción, sólo pueden fallar las (2,2)):
  - `exp01`: F simétrica en {0,1,2} y pares contramonótonos independientes. X^Π es NA para todo q de la grilla; la fibra intercambiable siempre tiene un subintervalo NA.
  - `exp02` (SLSQP con todas las restricciones, {0,1,2}: c = 2 en `exp02_salida`; c = 4 en una corrida previa de un inicio, máximo −2,1e−3, sin registro; c = 3 se cortó por lento, lo cubre `exp04b`) y `exp04` (planos de corte; {0,1,2}, c = 3, 4; {0,1,2,3}, c = 3, 4, 5, 6; 6 a 10 inicios cada uno): el máximo de la peor covarianza (2,2) de X^Π, sujeto a que X sea JM NA con marginales iguales, da ≤ 1e−14 siempre [N]. Nunca aparece una violación.
  - **Control sin JM** (`exp04` con c < 0: sólo marginales iguales, sin suma constante): el mismo optimizador encuentra X NA con X^Π no NA (covarianza 6,1e−3, en {0,1,2}⁴) [N, a certificar]. O sea: el método sí detecta violaciones, y **la restricción de JM es la que las impide**.
- **Conjetura C [C, N]:** con n = 4, si X es una JM NA con marginales idénticas, X^Π es NA. Eso respondería que sí en n = 4. Una prueba tiene que usar la suma constante, porque sin ella es falso (control de arriba, pendiente de certificar).
- **Siguiente:**
  - certificar en racionales el ejemplo sin JM (`exp04_mejor_0-1-2_c-1.npy`). La corrida con margen δ = 1e−6 (`exp05_margen_salida`) no convergió: quedó una violación (1,3) de 6e−4, así que no sirve. Hay que depurar el ciclo de cortes con margen;
  - buscar por qué la JM lo impide (identidad para Cov_{U,V}(X^Π) usando S_A = c − S_B);
  - probar suerte con n = 5 y con grillas más grandes.
