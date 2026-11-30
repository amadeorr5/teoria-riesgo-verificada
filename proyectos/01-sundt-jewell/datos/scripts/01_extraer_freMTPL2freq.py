"""Descarga freMTPL2freq (CASdatasets) a data/raw/ y registra su hash.

Uso (desde proyectos/01-sundt-jewell/datos):
    ../../../.venv/Scripts/python scripts/01_extraer_freMTPL2freq.py
No modifica nada si el archivo ya existe y su hash coincide.
"""
import hashlib, json, pathlib, urllib.request, datetime

COMMIT = "master"  # se registra el SHA del blob en la ficha
URL = f"https://raw.githubusercontent.com/dutangc/CASdatasets/{COMMIT}/data/freMTPL2freq.rda"
RAW = pathlib.Path("data/raw")
RAW.mkdir(parents=True, exist_ok=True)
dest = RAW / "freMTPL2freq.rda"

if not dest.exists():
    urllib.request.urlretrieve(URL, dest)

sha = hashlib.sha256(dest.read_bytes()).hexdigest()
meta = {"url": URL, "archivo": str(dest), "sha256": sha, "bytes": dest.stat().st_size,
        "descargado": datetime.date.today().isoformat()}
(RAW / "freMTPL2freq.meta.json").write_text(json.dumps(meta, indent=2), encoding="utf-8")
print(json.dumps(meta, indent=2))
