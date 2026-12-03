# Auditoría de la nota contra la prueba — proyecto 04 (orden de credibilidad con frecuencia de Panjer)

**Fecha:** 2026-12-03. **Autor del trabajo auditado:** Amadeo Rodríguez Ribas (FCE-UBA, ORCID 0009-0006-9363-9605). Auditoría hecha con IA como herramienta, a pedido de Amadeo.

**Archivos comparados**
- Nota: `nota/main.tex` (commit `bbaa3e0`).
- Prueba: `TEOREMA.md` (commit `e5b061a`), `README.md`.
- Revisión: `revision.md` (R9).

**Lo que está bien (chequeado):**
- El modelo, con medibilidad (G2) y n₀ ∈ {0, 1}, y la hipótesis (P) con (P0) y (P0*).
- El Lema `lem:small` (= Lema 3), el Teorema 1 y su prueba, el Lema B (= Lema 2) y los ν del cuadro.
- Los Corolarios 1–4, incluidas las truncadas vía (P0*), que era la corrección G5.
- El cuadro de condiciones exactas, con "β ≥ κ" (corrección de R:37).
- La Prop. 4, el Teorema 5 con la hipótesis de densidad local (G6), el Remark de que no es una dicotomía (G7) y el Lema 4 de densidades (G1).
- El Ejemplo (2/5 → 8/23, 77/138 < 17/30, 47/23 < 11/5, umbral 2 log(3/2)), que coincide con TEOREMA.md:185–190 y revision.md:103.
- El alcance de Lean (`Contraejemplo.lean`, y en `Teorema.lean` sólo piezas algebraicas), que coincide con README.md:45–47 y revision.md:88–98.
- La autoría y la declaración de IA, que cumplen la regla 9.

Todas las correcciones G1–G7 de revision.md:§7 están en la nota. Lo que sigue son salvedades que el abstract pierde.

| # | Línea(s) .tex | Qué dice la nota | Qué dicen la prueba o la revisión | Tipo | Severidad |
|---|---|---|---|---|---|
| 1 | 38 (abstract) | "We characterise exactly when the full credibility order holds for every prior supported in a given set $\mathcal R$. It holds if and only if…" | El Teorema 1 vale **bajo la hipótesis de separación (P)** (TEOREMA.md:46: "Bajo (P), son equivalentes"). (P) hace falta para la necesidad (TEOREMA.md:36). Sin (P), por ejemplo con una frecuencia que no depende de r, la equivalencia es falsa (revision.md:53, G4). El abstract no menciona (P). | falta salvedad | media |
| 2 | 38 (abstract) | "Consequences: the sufficient conditions of Park et al. are also necessary" | La necesidad es para "toda previa con soporte en 𝓡" y se prueba con previas de dos puntos. Dentro de la clase con densidad del Modelo 1 del paper vale sólo para los Thms 1–2, vía la Prop. 4 (TEOREMA.md:141). Para los Thms 3–4 vale sólo si 𝓡 es un intervalo (TEOREMA.md:147). La caja de la p. 1 lo anota como pendiente (ii), pero el abstract lo da sin calificar. | falta salvedad | baja |
| 3 | 38 (abstract), 127 | "in the (a,b,0) and (a,b,1) classes with an unbounded effect, only Poisson-type frequencies work; and the negative binomial fails" | TEOREMA.md:149 pide (P), B cóncava con ν < ∞ y sup 𝓡 = ∞, y la falla es "para alguna previa", que es de dos puntos. Una previa con densidad sólo se obtiene con continuidad en r y 𝓡 con interior (Lema 4). El cuerpo (l. 127) dice "fails for some prior"; el abstract dice sólo "fails". | falta salvedad | baja |
| 4 | 173–178 | Teorema `thm:nb` con "Proof [Sketch]" | La prueba completa (concentración de Laplace con cotas explícitas) está en TEOREMA.md:200–220 y fue revisada (revision.md:74–79). La nota no remite a esa prueba completa y el abstract presenta el resultado sin decir que en la nota sólo hay un esbozo. | falta salvedad | baja |

## Correcciones requeridas

1. En el abstract, agregar "under a separation hypothesis (the frequency genuinely depends on the effect)" o equivalente.
2. En el abstract, calificar "also necessary": "for the class of all priors on $\mathcal R$ (for Theorems 1–2 of Park et al., also within their class of priors with a density)".
3. En el abstract, "the negative binomial fails for some prior".
4. En el Teorema 5, remitir a la prueba completa (archivos del proyecto) o incluirla. Decir en la caja de la p. 1 que esa prueba está esbozada.
