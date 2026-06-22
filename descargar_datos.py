"""Descarga el Sample Superstore a datos/superstore.csv."""
from pathlib import Path
from urllib.request import urlopen

URL = "https://raw.githubusercontent.com/leonism/sample-superstore/master/data/superstore.csv"
DESTINO = Path("datos/superstore.csv")


def descargar():
    DESTINO.parent.mkdir(parents=True, exist_ok=True)
    print("Descargando Sample Superstore...")
    with urlopen(URL, timeout=60) as r:  # noqa: S310
        DESTINO.write_bytes(r.read())
    print(f"Guardado en {DESTINO}")


if __name__ == "__main__":
    descargar()
