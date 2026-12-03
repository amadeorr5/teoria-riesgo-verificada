# Intentos — 12 supermodular comonótono en d = 2

## Intento 1 (2026-12-02): lectura
- Fuente de arXiv: Ej. 1 (falla en d = 3), Def. 3, Props. 3–6, Teos. 3 y 7 y Cor. 1 (Simons; numeración de la fuente de arXiv). La pregunta abierta está explícita en la introducción y en la Sec. 5.

## Intento 2 (2026-12-02): buscar un contraejemplo
- Primera idea: imitar el Ej. 1 en d = 2 con un acoplamiento tipo "Hotel de Hilbert" (n → n+1 y retorno a 1) y una φ = a ⊕ b + interacción.
- No funcionó. La parte separable queda trabada por Simons, y la parte de interacción con signo positivo sólo favorece a la comonótona.
- Esto sugirió buscar una prueba vía dualidad.

## Intento 3 (2026-12-02): prueba
- Potenciales de Rockafellar ψ ≤ a ⊕ b con igualdad en la diagonal. Son finitos por el reordenamiento cíclico y Borel porque a − ψ(·, 0) es monótona a cada lado.
- Simons sobre a(S) + b(T) cierra el argumento, aun cuando a(S) o b(T) no sean integrables. Esa es justamente la situación que excluyen Tchen y Villani 5.10.

## Intento 4 (2026-12-02): numérico
- Primer `exp01`: 6 fallas sobre 400. Se debían a un corte prematuro de Bellman-Ford (`allclose` relativo con valores grandes). Con n+2 rondas completas hay 0 fallas.

## Intento 5 (2026-12-02): Lean
- `Potenciales.lean`. Ajustes: lema propio `getLast_snoc`, `unfold pot`. Compila sin `sorry`, con axiomas estándar.

## Intento 6 (2026-12-02): novedad
- 9 citas en OpenAlex. Ninguna trata el caso d = 2 del orden supermodular.

## Intento 7 (2026-12-02): correcciones de la revisión (`revision.md`, c8b5d93)
- φ Borel explícita; novedad rebajada (Schachermayer–Teichmann 2009, BGMS 2009); Cambanis–Simons–Stout 1976 pendiente para Amadeo; aviso de falsos positivos numéricos.

## Intento 8 (2026-12-03): Cambanis–Simons–Stout por fuentes abiertas, y empaquetado
- La reformulación de Kołodziejek (2018, Teo. 2.2 de arXiv:1711.08912) pide E f(X, y₀) y E f(x₀, Y) finitas. Nuestro teorema saca esa condición en el caso extremo. Ver TEOREMA §7.
- Nota en inglés `nota/main.tex` (DRAFT) y apunte `apunte/apunte_cota_comonotona.tex`. La contribución se reformula como "sacar la condición de integrabilidad de las secciones de CSS (según la reformulación), sólo para los extremos".
