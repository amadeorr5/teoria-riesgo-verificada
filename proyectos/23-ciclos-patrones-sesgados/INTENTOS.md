# 23 — Intentos

## Intento 1 (2026-12-03): calculadora y censo
- `experimentos/carrera.py`: distribución de W por el autómata KMP hasta T0, con cola geométrica (1 − r = a(T0+1)/S(T0)), y Win como producto de matrices. Censo en `exp01_censo.py`.
- **Validación.** Reproduce la ventana del ciclo mínimo (2,5,5) del paper: hay ciclo en p = P(1) = 0,721, 0,7219 y 0,7225, y no en 0,73. Como espejo, (00, 11111, 01111) en la convención P(1) = p. Ventana del paper: (0,72097…, 0,72283…).
- **Censo en grilla** (`exp01_L9.txt`: longitudes ≤ 9, p ∈ [0,5025; 0,8975], paso 0,0025) [N].
  - Sólo 4 puntos de la grilla caen en una ventana con ciclo: 0,6725, 0,7225, 0,73 y 0,76. Las ventanas son tan angostas (∼10⁻³) que la grilla no sirve para medir cobertura; hay que buscar ventanas por pares.
  - Familias vistas: (C corto, 1ⁿ, 1ⁿ con un 0 insertado), con ventanas que se corren hacia 1 al crecer n: 0,722 (n = 5), 0,73 (n = 6), 0,76 (n = 8).
- **Cerca de 1/2** (`exp02_L10_cerca.txt`, `exp02_L11_cerca.txt`) [N]: ningún ciclo con longitudes ≤ 11 en p ∈ {0,501; 0,502; 0,505; 0,51; 0,52}.

## Observación estructural cerca de p = 1/2 [D, esbozo]
- Win(A>B) = 𝔅(f_A, f_B) := Σ_t f_A(t)(S_B(t) + ½ f_B(t)) es bilineal, y 𝔅(x,y) + 𝔅(y,x) = (Σx)(Σy).
- Sea p = 1/2 + ε. Cada distribución es analítica en ε: f_X = f⁰_X + ε f¹_X + ε² f²_X + …, con Σ f^k_X = 0 para k ≥ 1.
- **Orden 0.** En p = 1/2, el paper prueba que la dominancia estocástica da un preorden total. Los pares no empatados tienen un signo fijo cerca de 1/2.
- **Orden 1.** Si A y B están empatados en p = 1/2 (f⁰_A = f⁰_B = f⁰), entonces d/dε Win(A>B) = g(A) − g(B), con g(X) = 𝔅(f¹_X, f⁰). Es un **potencial**, así que no da ciclos.
- **Orden 2.** Si además g(A) = g(B), el coeficiente de ε² es h(A) − h(B) + ω(f¹_A, f¹_B), donde ω(x,y) = 𝔅(x,y) es **antisimétrica** sobre vectores de masa cero. Ese término no es un potencial y puede dar ciclos.
- **Consecuencia [D].** Para toda familia finita de patrones hay η > 0 tal que en (1/2, 1/2+η) el torneo es constante. Un ciclo ahí exige tres patrones empatados a órdenes 0 y 1. Con longitudes acotadas, la existencia de ciclos para todo p cerca de 1/2 obliga a que la longitud mínima crezca (salvo que esos empates existan).
- **Próximo paso.**
  - Buscar clases de patrones empatadas a órdenes 0 y 1 (misma correlación en p = 1/2 y mismo g) y evaluar la forma ω: si hay ciclos ahí, valen para todo p ∈ (1/2, 1/2+η).
  - Si no, construir familias con longitud ∼ log(1/ε) para cada ε.
  - En paralelo, buscar ventanas por pares (cruces de Win = 1/2) en las familias (C, 1ⁿ, 1^a 0 1^b) para ver si cubren un intervalo hacia p → 1.
