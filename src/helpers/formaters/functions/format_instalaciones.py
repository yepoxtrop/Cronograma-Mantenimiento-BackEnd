from datetime import datetime
from pathlib import Path

from ..classes.inventario_schema import Instalaciones


def format_instalaciones(sede_id: int) -> list[Instalaciones]:
    nombres_instalaciones = (
        'Sistemas',
        'Contabilidad',
        'Recepcion',
        'Gestion Humana',
        'Piloto',
        'Radicacion',
        'Conciliaciones',
        'Casa 4',
        'Gerencia',
    )
    instalaciones = [
        Instalaciones(
            id=id_instalacion,
            instalacion=nombre,
            sede_id=sede_id,
            CreadoEn=datetime.now(),
        )
        for id_instalacion, nombre in enumerate(nombres_instalaciones, start=1)
    ]

    path = Path(__file__).resolve()
    path_nuevo = path.parent.parent / "changes" / "Instalaciones.csv"
    Instalaciones.write_content(path=str(path_nuevo), lista_objetos=instalaciones)
    return instalaciones
