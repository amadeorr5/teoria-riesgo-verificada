# Proyecto 28 — Intentos

## Intento 0 (2026-12-03): triage de R8
- Bajamos el registro de Zenodo (PDF y paquete). Leímos `paper.tex` como datos y no ejecutamos su código. También leímos el TeX de Jourdain–Pagès (arXiv:2410.07958v1, Teorema 1.1).
- El contraejemplo refuta (1.7) ⇒ orden centrado, y con eso (1.6) y (1.5) como consecuencias de (1.7). Verificado a mano [D]; numérica en `exp01`.
- (1.5) falla también por un argumento directo de traza.
- Abierto: ¿orden centrado ⇒ (1.5)? Es la pregunta de JP, que el propio registro deja sin decidir. Ver README (Q1–Q3).

## Intento 1 (2026-12-03): Q1, ¿el orden convexo centrado implica (1.5)?
- Familia simétrica: Σ = I y tres rectas a 0°, 60° y 120° con pesos 1/3 y escala λ. A mano: (1.7) ⇔ λ ≥ √3; (1.5) ⇔ λ ≥ 2 (marco ajustado; certificado de Farkas Λ = I, y = λ²/6).
- `exp02`: LP sobre acoplamientos de martingala angulares (perspectiva ⇒ lineal), resuelto con HiGHS. Es factible hasta λ ≈ √3. La solución tiene medias condicionales ≈ ±2/π.
- De ahí la construcción exacta: hexágono más g = S R |cos V|. Da orden convexo para λ ≥ π/√3 < 2. **Respuesta negativa a Q1** [D].
- `exp03`: Monte Carlo del acoplamiento. `exp04`: certificado exacto en coordenadas racionales con λ = 19/10.
- No se instaló nada: todo con scipy y sympy del `.venv`.
