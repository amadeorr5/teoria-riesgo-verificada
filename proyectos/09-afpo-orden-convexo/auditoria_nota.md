# Auditoría de la nota contra la prueba — proyecto 09 (Niakh, Conjetura 5.3)

**Fecha:** 2026-12-03. **Autor del trabajo auditado:** Amadeo Rodríguez Ribas (FCE-UBA, ORCID 0009-0006-9363-9605). Auditoría hecha con IA como herramienta, a pedido de Amadeo.

**Archivos comparados**
- Nota: `nota/main.tex` (commit `f384f7c`).
- Prueba: `TEOREMA.md` (commit `df8675c`), `README.md`, `lean/Contraejemplo.lean` (sin cambios desde `14dff69`).
- Revisión: `revision.md`.

**Lo que está bien (chequeado):**
- Teorema 1: leyes, pesos 1 y 25/12, tabla, testigos 1/16 y 13/80. Los recalculé a mano; coinciden con TEOREMA.md:20–41 y revision.md:§2.
- La versión dentro de los Supuestos 2.1–2.2. Recalculé E X₂ = 11/4 en los dos pools con las leyes conjuntas de la nota (19/178 y 19/34·2).
- El aviso de no-ripoff, que se resolvió remitiendo a las leyes conjuntas del Remark (revision.md:96).
- El Lema de monotonía, que incluye h₁ (revision.md:97).
- La existencia de los pesos, explícita en el Teorema 2.
- σ = (1, 2) en el Ejemplo (revision.md:98).
- El marco del Teorema 3 declarado (revision.md:99).
- La Prop. 5.4 como evidencia numérica, para el participante 1 [N].
- Lean: toolchain v4.36.0, Mathlib `fc4f59e` (coincide con `lake-manifest.json`), commit `14dff69` existente, alcance (Borch fuera de Lean).
- La autoría y la declaración de IA, que cumplen la regla 9.

| # | Línea(s) .tex | Qué dice la nota | Qué dicen la prueba o la revisión | Tipo | Severidad |
|---|---|---|---|---|---|
| 1 | 37 (abstract) | "The failure is explained by a general obstruction: when the two aggregate losses share their essential infimum (if positive) or supremum (if finite) and the fair Pareto weights differ, the conclusion fails for at least one participant…" | El Teorema 2 vale sólo para **n = 2** (TEOREMA.md:61, "n = 2, desutilidades generales") y pide que **existan** los pesos AFPO de los dos pools (TEOREMA.md:66; revision.md:97). El cuerpo de la nota lo dice (l. 60, 139), pero el abstract lo enuncia como obstrucción general, sin la restricción a dos participantes. | más fuerte | media |
| 2 | 73 (también 197) | "Fairness then pins down the weights \cite[Corollary~2.4]{Niakh2023arxiv}" | revision.md:26: "El Cor. 2.4 del paper sólo enuncia el 'si'". La unicidad del peso justo no está en el paper: la prueba el Lema mono (iii) de la nota. La cita le atribuye al paper algo que no dice. | crédito-novedad | baja |

## Correcciones requeridas

1. En el abstract, escribir "for two participants" en la frase de la obstrucción y, si cabe, "when both pools have fair weights".
2. En l. 73, citar el Cor. 2.4 sólo para la existencia ("if") y remitir la unicidad al Lema mono (iii).
3. (Ya está en la caja, sigue pendiente.) Confirmar en el PDF de EAJ que la numeración y el enunciado de la Conjetura 5.3 son los mismos (revision.md:100).
