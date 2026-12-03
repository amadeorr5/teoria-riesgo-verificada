# Proyecto 18: intentos

## Intento 1 (2026-12-03): fuente, novedad y el caso ℓ = 1
- Se leyó la fuente TeX de GLMOW (arXiv:2609.19438). Lo abierto es "gains in {−ℓ,…,m} for m > 1"; los autores conjeturan además que en general no hay algoritmo polinomial en el tamaño en bits de n.
- Con ℓ = 1, las razones r_n = p(n)/p(n−1) no sienten el borde y la submartingala θ*^{X_t} cierra el problema (Prop. 1): la acción de menor raíz primaria es óptima en todas partes. Está en sustancia en BKSV 2008 (Lema 10 y la cota a ≤ p ≤ λ^{−l}a con l = 1), así que **no es nuevo**.
- Conclusión: el subproblema que proponía el radar es vacío. Lo abierto requiere ℓ ≥ 2 y m ≥ 2.
- Siguiente (si se sigue): exploración numérica de juegos (2,2) con dos acciones de igual raíz primaria, para ver si la óptima es siempre ultimadamente periódica. Es teoría de la computación más que actuarial, y la prioridad del radar era media.
