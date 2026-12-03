# Auditoría de la nota contra la prueba — Proyecto 15

Fecha: 2026-12-03.

Archivos comparados:
- `nota/main.tex` (commit 4af1982), con `nota/refs.bib`.
- `PRUEBA.md` (commit 21071f1), `README.md`.
- `revision.md`, `revision_2.md`, `revision_3.md`.
- `experimentos/exp11_log.txt`, `exp14_log.txt` y el encabezado de `exp11`, `exp12` y `exp14` (dps).
- `lean-toolchain` y `lake-manifest.json` de la raíz.

## Qué se revisó y está bien

- Lema G (con $c>0$, como pidió la revisión 1).
- Contraejemplo: $G=2{,}75E-12{,}5E^2$, $e^3<(50/11)^2$, $C_1^-=4/9$ y $C_1^+=0{,}470663$.
- Convención $f(0)=f(1)$ y la observación de que el contraejemplo no depende del Lema 4.1(iii).
- Crédito a Lu–Tan–Xia: su prueba ya da la mitad del umbral (revisión 1, §4).
- Teorema corregido: los tres regímenes, $\lambda_0(96)=59{,}22$, $\varepsilon\le0{,}12994$, 7241 y 2427 cajas, cota $-3{,}3\cdot10^{-4}$ y la cola $w\ge8$ en la forma cerrada de la revisión 2.
- Proposición de la frontera: 199 valores de k y $10^{-25}$. Los $c_k$ están **redondeados** y dicen "rounded", lo que resuelve el O1 de la revisión 3.
- $c_\infty$, $A=0{,}228367$ y los valores de $\sqrt k(c_\infty-c_k)$.
- Cita de FGKP para $\theta_n\to1/3$, que era la corrección C1 de la revisión 3. Szegő–Watson queda sólo para el borde.
- Lean: v4.36.0 y Mathlib fc4f59e coinciden con `lean-toolchain` y `lake-manifest.json`. El carácter condicional de `borde_condicional` y `SzegoWatson` está bien declarado, y lo no formalizado está bien listado.
- Dígitos de los intervalos: exp11 usa 30 y exp12 y exp14 usan 60, como dice la nota.
- Autoría, afiliación y ORCID correctos.

## Hallazgos

| # | Líneas .tex | Qué dice la nota | Qué dicen la prueba o la revisión | Tipo | Severidad |
|---|---|---|---|---|---|
| 1 | 38 (y 172–175) | "The statement of Flajolet et al. was checked against the authors' TeX source"; se cita "[Theorem~2]{FGKP1995}" | Ningún archivo del proyecto ni la bitácora del 2026-12-03 registran ese cotejo. revision_3.md:249 toma el enunciado de una fuente secundaria (Hirschhorn 2015) y en revision_3.md:254 dice "conviene leer FGKP para confirmar el enunciado exacto". El número "Theorem 2" no aparece en ningún archivo de prueba ni de revisión. | crédito-novedad (cita) | media |
| 2 | 31, 68, 169, 183–185 | Resumen: "As $k\to\infty$, $c_k\to(3\pi-4)/(6\pi-12)$, with first-order correction $-0.22837/\sqrt k$". Teorema del límite: "In particular $c_k\to c_\infty$" | $c_k$ se define (l. 161) como $k-\lambda_k^*$ con cero **único**, probado sólo para $k\le200$. PRUEBA.md:125 dice "En particular, **si c_k está definido (cero único)**, c_k → c_∞", y la unicidad para $k>200$ es [C] (PRUEBA.md:142). El límite vale para cualquier cero, pero la nota no lo dice, y la expansión con $A/\sqrt k$ también presupone $c_k$ definido. | falta salvedad | baja |
| 3 | 190 | "Uniqueness of the zero and $c_k<c_\infty$ for $k>200$ … If they hold, Conjecture holds whenever $k-\lambda\ge c_\infty$ and fails whenever $k-\lambda\le c_2$" | Para "fails whenever $k-\lambda\le c_2$" hace falta además $c_k\ge c_2$ para $k>200$ (monotonía o cota inferior), que no figura entre las hipótesis listadas. El punto abierto 2 (l. 221) sí habla de monotonía. PRUEBA.md:142 tiene la misma omisión. | falta salvedad | baja |
| 4 | 226 vs 38 | "All results, proofs and references were reviewed by the author" | El recuadro de la l. 38 dice "DRAFT pending the author's reading". | autoría | baja |

Fuera de la nota (no es un hallazgo sobre la nota):
- PRUEBA.md:108 dice que exp11 usa 60 dígitos, pero el código usa `iv.dps = 30`. La nota tiene el dato correcto.
- PRUEBA.md:107 sigue marcando las referencias de Szegő y Watson como "a verificar", aunque `refs.bib` las tomó de Crossref y coinciden.

## Correcciones requeridas

1. Recuadro de la l. 38 y cita de la l. 172: confirmar el enunciado de FGKP y el número de teorema en el original (o en su fuente TeX) y dejarlo registrado en el proyecto. Si no, quitar "was checked against the authors' TeX source".
2. Resumen, l. 68, l. 169 y l. 183: aclarar que para $k>200$, $c_k$ denota cualquier cero de $G(\cdot,k)$ en $(k-1,k)$ (que existe por el teorema del límite), o que la expansión supone la unicidad, que es conjetural.
3. l. 190: agregar $c_k\ge c_2$ para $k>200$ a las hipótesis de la observación.
4. Declaración de IA: dejar "reviewed by the author" para después de la lectura de Amadeo.
