# Teoría del riesgo verificada

Formalización en **Lean 4 + Mathlib** de resultados del modelo colectivo de riesgo (matemática actuarial), por etapas. *Verified risk theory: a Lean 4 / Mathlib formalization of classical results of collective risk theory.*

La ruta completa está en [`PLAN.md`](PLAN.md).

## Estado

| Etapa | Resultado | Archivo | Estado |
|---|---|---|---|
| 1 | Teorema de Sundt y Jewell: clase (a, b, 0) | [`RiesgoVerificado/SundtJewell.lean`](RiesgoVerificado/SundtJewell.lean) | **Demostrado completo** (sin `sorry`; axiomas: `propext`, `Classical.choice`, `Quot.sound`) |
| 2 | Binomial negativa (para Mathlib) | — | Pendiente |
| 3 | Recursión de Panjer | — | Pendiente |

### Etapa 1: el teorema de Sundt y Jewell

Si $(p_n)_{n\ge0}$ es una distribución de probabilidad en $\mathbb N$ con $p_{n} = (a + b/n)\,p_{n-1}$ para $n \ge 1$, entonces es la degenerada en 0, una Poisson, una binomial negativa o una binomial, con parámetros determinados por $(a,b)$.

**Demostrado completo, sin `sorry`.** `#print axioms sundt_jewell` da solo `propext`, `Classical.choice` y `Quot.sound`. Incluye:

- fórmula cerrada $p_n = p_0 \prod_{k<n}(a + b/(k+1))$ y $p_0 > 0$;
- $a + b < 0$ es imposible; $a + b = 0$ da la degenerada;
- $a = 0$ da Poisson($b$);
- $a \ge 1$ es imposible, incluido el caso límite $a = 1$, donde el criterio del cociente no decide: se compara con la serie armónica;
- $0 < a < 1$ da binomial negativa con $r = (a+b)/a$, vía la serie binomial real de Mathlib;
- $a < 0$ fuerza $b = -a(m+1)$ con $m \ge 1$ y da binomial($m$, $-a/(1-a)$);
- recíproco: las cuatro familias están en la clase, y los casos son excluyentes.

**Ilustración con datos** ([`proyectos/01-sundt-jewell/datos`](proyectos/01-sundt-jewell/datos)):
- datos: 170.179 pólizas de auto de un año de `freMTPL2freq` (CASdatasets);
- el gráfico diagnóstico $k\hat p_k/\hat p_{k-1} = ak + b$ da $\hat a = 0{,}038$ (IC 95 % 0,028–0,046): binomial negativa;
- la Poisson se rechaza.

![Diagnóstico (a,b,0)](proyectos/01-sundt-jewell/datos/figuras/diagnostico_ab0.png)

## Cómo compilar

```bash
# requiere elan (https://github.com/leanprover/elan)
lake exe cache get      # baja Mathlib precompilado
lake build
```

Versiones fijadas: Lean `v4.36.0`, Mathlib `v4.36.0`.

## Datos

Para reproducir la ilustración (Python 3.12):

```bash
python -m venv .venv && .venv/Scripts/pip install pyreadr pandas numpy scipy matplotlib
cd proyectos/01-sundt-jewell/datos
python scripts/01_extraer_freMTPL2freq.py   # descarga el crudo y verifica su hash
python scripts/02_limpiar_freMTPL2freq.py
python scripts/03_diagnostico_ab0.py
```

Los datos crudos no se redistribuyen. Vienen de Dutang, C. & Charpentier, A., *CASdatasets*, versión 1.2-1 (GPL ≥ 2).

## Sobre el uso de IA

Las demostraciones se escriben con ayuda de herramientas de IA (Claude). Por eso el proyecto usa Lean: lo que compila sin `sorry` está verificado por el núcleo de Lean, más allá de quién o qué lo haya escrito. Los enunciados los revisa el autor contra la literatura.

## Autor

Amadeo Rodríguez Ribas (Facultad de Ciencias Económicas, Universidad de Buenos Aires). ORCID: [0009-0006-9363-9605](https://orcid.org/0009-0006-9363-9605). Licencia Apache 2.0 para el código (ver [`LICENSE`](LICENSE)).
