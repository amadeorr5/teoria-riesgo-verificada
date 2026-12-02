# Canales de difusión y publicación

Lista viva de todos los lugares donde se publica, comparte o envía lo que hace el proyecto.
**Al cerrar cada hito, recorrer esta lista y decidir canal por canal:** qué se manda, qué queda pendiente y qué no aplica. Lo decidido se anota en la bitácora del proyecto.

Regla general: **nada sale sin el OK de Amadeo.** Claude prepara borradores; Amadeo aprueba y, en el caso de los mails y LinkedIn, envía o publica él.

## 1. Código

| Canal | Qué va | Estado / próximo paso |
|---|---|---|
| **GitHub propio**: https://github.com/amadeorr5/teoria-riesgo-verificada | Todo el código, los datos derivados y las notas. Push al cerrar cada tarea. | Activo |
| **formal-mathfin**: https://github.com/formal-applied-math/formal-mathfin | Resultados terminados, portados a su versión de Lean y con el puente a sus objetos (ver su `CONTRIBUTING.md`) | Issue [#665](https://github.com/formal-applied-math/formal-mathfin/issues/665) abierto el 30/11/2026 (Sundt–Jewell). Esperar respuesta y después hacer el PR. |
| **actlib**: https://github.com/bjoernkjoshanssen/actlib | Alternativa más chica (Lean v4.33, depende de `leancert`) | Sin usar. Su autor (Kjos-Hanssen) podría avalar una subida a arXiv. |
| **Mathlib**: https://github.com/leanprover-community/mathlib4 | Piezas generales: binomial negativa (Etapa 2), Poisson compuesta (Etapa 4) | Antes de cada PR, consultar en el Zulip |

## 2. Comunidad

| Canal | Qué va | Estado |
|---|---|---|
| **Zulip de Lean**: https://leanprover.zulipchat.com | Consultas de diseño antes de los PRs a Mathlib; anuncio de resultados terminados | Sin usar. **Mostrarle cada mensaje a Amadeo antes de mandarlo.** |
| **LinkedIn** (cuenta de Amadeo) | Un post por hito, con borradores en `linkedin/` | Post de la Etapa 1 publicado el 30/11/2026 (une los dos borradores). Borrador del Proyecto 02 (unimodal sin mínimo convexo) en `linkedin/2026-12-02_orden-convexo-unimodal.md`, **En pausa por decisión de Amadeo (02/12/2026).** |

## 3. Personas (privado: los textos van en `correspondencia/`, fuera de git)

| Persona | Para qué | Estado |
|---|---|---|
| Profesora de Estadística Actuarial (FCE-UBA) | Primera lectora del área; contacto con investigadores | Mail del 30/11 enviado. Nota de Sundt–Jewell enviada el 30/11 (por error de Claude; Amadeo pensaba mandarla más adelante). Esperar respuesta. |

## 4. Revistas

Lista completa en `proyectos/relevamientos/2026-11-30_revistas-y-candidatos.md`. Las principales:

| Revista | Para qué | Nota |
|---|---|---|
| **European Actuarial Journal, *Letters*** (https://link.springer.com/journal/13385/aims-and-scope) | Notas de hasta **5 páginas** con resultados cortos o aplicaciones nuevas | **ENVIADA el 30/11/2026** como *Letter*. Manuscrito EUAJ-D-26-00211, por Editorial Manager (https://www.editorialmanager.com/euaj/, usuario `arodriguezribas`). Solo se subió el PDF; las fuentes se entregan en la revisión. **01/12/2026: devuelta por la oficina editorial (faltaba el mail del autor de correspondencia).** El 02/12 quedó corregida; PDF en `correspondencia/2026-12-02_euaj_reenvio/`. **02/12/2026: PDF reemplazado en Editorial Manager.** El PDF que armó el sistema se revisó: tiene 5 páginas más la portada de EM, incluye el mail y no tiene referencias rotas. **Amadeo lo aprobó el 02/12; en EM figura en "Submissions Being Processed".** Esperar la decisión del editor. |
| *Annals of Formalized Mathematics* (https://afm.episciences.org) | Formalización con aporte nuevo; gratis | Para "Panjer class revisited" (Fackler 2023 + Willmot + Hess et al.) |
| ASTIN Bulletin | Actuarial en general; pide el código como material suplementario | Para síntesis más grandes (recursiones certificadas, Mack) |
| Scandinavian Actuarial Journal / Annals of Actuarial Science | Actuarial matemática | Credibilidad (Bühlmann–Straub, Jewell) |
| North American Actuarial Journal | Docencia | Hattendorff |
| Journal of Automated Reasoning (*Proof Pearls*), ITP, CICM, CPP 2028 | Mundo de la formalización | ITP y CICM 2027 todavía sin convocatoria |
| Lean Together (enero, virtual) | Charla | Gratis |

**Política de IA:** Cambridge, Taylor & Francis, Springer y Elsevier exigen declarar el uso de IA (herramienta, versión, propósito) y no permiten que figure como autora.

## 5. Congresos y eventos

| Evento | Fecha límite | Estado |
|---|---|---|
| Actuarial Research Conference 2027 | Sin publicar (en 2026 fue el 1/5) | Revisar en marzo de 2027 |
| ITP 2027 | Sin publicar (probablemente febrero de 2027) | Revisar en enero de 2027 |
| CPP 2027 | Revisar | — |
| JoCo 2027 / All Actuaries Summit 2027 | Cerrados | — |

## 6. Preprints

| Canal | Requisito | Estado |
|---|---|---|
| arXiv (math.PR, q-fin.RM, cs.LO) | Desde enero de 2026, los autores nuevos necesitan el aval de alguien que ya publique en la categoría. Tope de 2 envíos por mes. | Buscar avalador (Kjos-Hanssen, mantenedores de formal-mathfin, alguien de la facultad) |
| Zenodo | Sin aval; da DOI | Alternativa si no se consigue aval. **Ojo:** algunas revistas no aceptan manuscritos ya depositados; verificarlo antes. |

## Recorrida 02/12/2026: Proyecto 02 (orden convexo mínimo)
Hito: contraejemplos unimodales certificados en Lean, certificados de existencia y borrador de nota (`proyectos/02-orden-convexo-minimo/nota/`). **Todo queda en pausa hasta que Amadeo confirme los enunciados (punto de control) y dé el OK para subir.**
- **GitHub propio:** pendiente del OK para el push. Ojo: la nota 01 ya tiene el mail del autor.
- **formal-mathfin:** el issue #554 (MF-OP-018, mínimo convexo) es el canal natural. Propuesta: un comentario que cuente el contraejemplo unimodal y el certificado en Lean, y ofrezca un PR. Borrador a escribir; lo manda Amadeo.
- **actlib / Mathlib:** el lema `cx_de_stoploss` (stop-loss ⇒ orden convexo para sumas enteras) podría ir a Mathlib, pero hace falta una versión general y preguntar antes en Zulip. Pendiente.
- **Zulip:** después de formal-mathfin.
- **Revistas:** la nota tiene 5 páginas. Candidatas: *Dependence Modeling*, *Insurance: Mathematics and Economics* (versión larga, con la teoría C1–C3) o EAJ *Letters* (ya hay un manuscrito en curso ahí: no mandar dos juntos). Decide Amadeo.
- **Preprints:** arXiv (math.PR / q-fin.RM) cuando haya avalador.
- **Cátedra / congresos:** sin cambios.

## Actualización 02/12/2026 (tarde)
- **Punto de control cumplido:** Amadeo leyó y aprobó los enunciados Lean (PicoMeseta, Estricta, Chico, Binomiales), la nota y los apuntes.
- **EAJ:** Amadeo confirma que el reenvío de EUAJ-D-26-00211 está subido. Esperar la decisión del editor.
- **formal-mathfin #665:** sin respuesta al 02/12 (0 comentarios desde el 30/11).
- **Profesora (FCE-UBA):** no se encontró respuesta (la casilla conectada es la de Tap4r; revisar la personal).
- **LinkedIn:** en pausa por decisión de Amadeo.
- **GitHub propio:** push pedido por Amadeo; se le mostró qué se sube.
- **formal-mathfin #86** ("Add Panjer's recursion…", abierto, help wanted, difficulty:hard, sin comentarios): la Etapa 3 (`RiesgoVerificado/Panjer.lean`) lo resuelve para f₀ = 0 y, con una hipótesis sobre Q, para f₀ general. Candidato a PR cuando responda #665; antes, mostrarle a Amadeo el comentario.
