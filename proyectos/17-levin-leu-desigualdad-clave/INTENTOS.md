# Proyecto 17: intentos

## Intento 1 (2026-12-03): enunciado, reformulación, casos b = 1 y k = c − b
- **Fuente.** arXiv:2009.02578 no tiene fuente TeX (el e-print es el PDF), así que la ec. (2.1) se transcribió del PDF renderizado (p. 3).
- **Convención.** La lectura literal (a_i va a w_{π(i)}, coclase a izquierda) da F < 0 en 122/300 casos; la lectura en la que K recibe los ceros da F > 0. Esto confirma lo que había visto el radar (`ll28.py`).
- **Reformulación por permanentes (Lema 1):** F·b!(m−b)! = Σ_{T⊇B} P_T/e_b(T) − Σ_T P_T/e_b(C).
- **Casos probados.**
  - Teorema A (m = b), por un argumento de máximo.
  - Teorema B (b = 1): se descubrió buscando un transporte explícito, y luego se reescribió como comparación término a término φ(V ∪ 1) ≥ Π(V).
- **Tropiezo numérico.** exp03–exp05 testearon la dominancia con el PL primal (HiGHS), que declaró "infactible" entre 1 y 9 de cada 40 casos. Con el dual (exp06) la violación es 0 a precisión de máquina: eran problemas de tolerancia con masas de 10⁻¹². **Las columnas "infactible" de exp03_salida, exp04_salida y exp05_salida (2) no valen; usar exp06.**
- **Lo que no funcionó:** monotonía punto a punto g(S) ≤ g(B), y el núcleo "completar con B∖(S∪V) y resortear" (ver PRUEBA §4).
- **Siguiente:** buscar un transporte explícito para b = 2 (por ejemplo, leer la estructura del flujo óptimo del PL en casos chicos) o una inducción en b que use el Teorema B.
