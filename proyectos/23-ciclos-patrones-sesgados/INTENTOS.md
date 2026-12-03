# 23 — Intentos

## Intento 1 (2026-12-03): calculadora y censo
- `experimentos/carrera.py`: distribución de W por el autómata KMP hasta T0, con cola geométrica (1 − r = a(T0+1)/S(T0)), y Win como producto de matrices. Censo en `exp01_censo.py`.
- **Validación.** Reproduce la ventana del ciclo mínimo (2,5,5) del paper: hay ciclo en p = P(1) = 0,721, 0,7219 y 0,7225, y no en 0,73. Como espejo, (00, 11111, 01111) en la convención P(1) = p. Ventana del paper: (0,72097…, 0,72283…).
