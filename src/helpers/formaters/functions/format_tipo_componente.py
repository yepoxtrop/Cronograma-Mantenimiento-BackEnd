from datetime import datetime
from pathlib import Path

from ..classes.inventario_schema import TipoComponente


def format_tipo_componente() -> list[TipoComponente]:
    nombres = (
        "Procesador",
        "Memoria RAM",
        "Almacenamiento SSD",
        "Almacenamiento HDD",
        "Tarjeta de video",
        "Fuente de poder",
        "Tarjeta de red",
        "Ventilador",
        "Puerto LAN",
        "Puerto Fast Ethernet",
        "Puerto Gigabit",
        "Puerto 2.5G",
        "Puerto Serial",
        "Puerto Consola",
        "Puerto USB",
        "Puerto VGA",
        "Puerto HDMI",
        "Puerto DisplayPort",
    )
    componentes = [
        TipoComponente(
            id=cont,
            nombre=nombre,
            created_at=datetime.now(),
        )
        for cont, nombre in enumerate(nombres, start=1)
    ]

    path = Path(__file__).resolve()
    path_nuevo = path.parent.parent / "changes" / "TipoComponente.csv"
    TipoComponente.write_content(
        path=str(path_nuevo),
        lista_objetos=componentes,
    )
    return componentes