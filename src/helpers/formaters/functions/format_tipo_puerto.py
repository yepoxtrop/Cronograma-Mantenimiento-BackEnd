from datetime import datetime
from pathlib import Path

from ..classes.inventario_schema import TipoPuerto


def format_tipo_puerto() -> list[TipoPuerto]:
    nombres = (
        "USB",
        "Tipo C",
        "Micro USB",
        "Mini USB",
        "DisplayPort",
        "Mini DisplayPort",
        "HDMI",
        "VGA",
        "DVI",
        "Thunderbolt",
        "RJ-45",
        "PS/2",
        "Jack 3.5 mm",
        "Jack RCA",
        "Puerto Serial",
        "Puerto Paralelo",
        "eSATA",
        "Lector SD",
    )
    puertos = [
        TipoPuerto(
            id=indice,
            nombre=nombre,
            CreadoEn=datetime.now(),
        )
        for indice, nombre in enumerate(nombres, start=1)
    ]

    path = Path(__file__).resolve()
    path_nuevo = path.parent.parent / "changes" / "TipoPuerto.csv"
    TipoPuerto.write_content(
        path=str(path_nuevo),
        lista_objetos=puertos,
    )
    return puertos
