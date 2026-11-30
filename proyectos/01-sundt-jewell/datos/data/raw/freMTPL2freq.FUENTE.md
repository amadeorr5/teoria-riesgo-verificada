# freMTPL2freq

- **Fuente y organismo:** paquete de R `CASdatasets` (C. Dutang y A. Charpentier), versión 1.2-1. Los datos los aportó una aseguradora francesa sin nombre. Es una copia mantenida por los autores del paquete; no hay una fuente primaria pública distinta.
- **URL exacta:** https://raw.githubusercontent.com/dutangc/CASdatasets/master/data/freMTPL2freq.rda
- **Commit del repositorio al descargar:** `227fb56b8734bdb7c0327a41180e01d2ddaeaf26` (2026-06-10). Última modificación del archivo: commit `8a37c3c3` (2024-09-17, "bug fix in Region").
- **Fecha de descarga:** 2026-11-30.
- **Versión:** CASdatasets 1.2-1.
- **Licencia y condiciones de uso:** GPL (>= 2), según el `DESCRIPTION` del paquete. Se puede redistribuir con la misma licencia. Igual, en la nota se cita el paquete y no se republican los datos.
- **Cómo citarlo:** Dutang, C. & Charpentier, A. *CASdatasets: Insurance Datasets*, R package version 1.2-1. https://github.com/dutangc/CASdatasets
- **Método de extracción y script:** descarga directa del `.rda` con `scripts/01_extraer_freMTPL2freq.py`. Se lee con `pyreadr` (Python), no hace falta R.
- **Hashes:**
  - SHA-256: `82c8598513d9fa78226b6c7d271a9940eca4b8083e9e32320a75d377bdfe15a3`.
  - Blob git: `d4c7003833347aaf67e68c50b86a565614616a97`, igual al que reporta la API de GitHub para ese archivo.
  - Se guardan también en `freMTPL2freq.meta.json`.
- **Cobertura:**
  - 677.991 pólizas de responsabilidad civil de auto (MTPL) en Francia, "observadas mayormente durante un año" según la documentación del paquete.
  - Unidad de observación: la póliza.
  - El período calendario no está documentado.
- **Variables usadas:**
  - `IDpol`: id de la póliza.
  - `ClaimNb`: cantidad de siniestros en el período de exposición (entero guardado como float).
  - `Exposure`: exposición en años, entre 0,0027 y 2,01.
  - Hay además 9 covariables (vehículo, conductor, bonus-malus, región, densidad) que no se usan acá.
- **Validaciones hechas:**
  - Filas: 677.991, igual a lo que declara `man/freMTPL.Rd` ("677,991 motor third-part liability policies"). OK.
  - `IDpol` único: 677.991 valores distintos. OK.
  - Hash del blob igual al de GitHub. OK.
  - Total de siniestros: 26.444. Distribución de `ClaimNb`:

    | ClaimNb | Pólizas |
    |---|---|
    | 0 | 653.047 |
    | 1 | 23.571 |
    | 2 | 1.298 |
    | 3 | 62 |
    | 4 | 5 |
    | 5 | 2 |
    | 6 | 1 |
    | 8 | 1 |
    | 9 | 1 |
    | 11 | 2 |
    | 16 | 1 |
- **Problemas conocidos:**
  1. **La exposición varía por póliza.** El supuesto de la clase (a,b,0), conteos iid de una misma ley, pide exposición homogénea. Se trata en la limpieza.
  2. **Valores extremos de `ClaimNb`** (8, 9, 11, 16): la literatura los suele considerar sospechosos de error de registro. Se trata en la limpieza; acá no se toca nada.
  3. **Circulan otras versiones** de este dataset con otra cantidad de filas y de siniestros, por ejemplo en OpenML y en versiones viejas del paquete. *[VERIFICAR: no lo chequeé en esta sesión.]* Los resultados valen para esta versión (blob `d4c70038`).
  4. Exposición > 1 año en 1.224 pólizas.
