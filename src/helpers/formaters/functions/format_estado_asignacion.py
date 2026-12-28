from datetime import datetime
from pathlib import Path

from ..classes.inventario_schema import EstadoAsignacion


def format_estado_asignacion() -> list[EstadoAsignacion]:
    data = (
        ("ASIGNADO", "Activo asignado a un empleado."),
        ("DESASIGNADO", "Activo retirado de la asignación."),
        (
            "PENDIENTE POR ACEPTACION",
            "Asignación pendiente de aceptación por el empleado.",
        ),
    )
    estados = [
        EstadoAsignacion(
            id=indice,
            nombre=estado,
            observacion=observacion,
            CreadoEn=datetime.now(),
        )
        for indice, (estado, observacion) in enumerate(data, start=1)
    ]

    path = Path(__file__).resolve()
    path_nuevo = path.parent.parent / "changes" / "EstadoAsignacion.csv"
    EstadoAsignacion.write_content(path=path_nuevo, lista_objetos=estados)
    return estados
