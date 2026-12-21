from datetime import datetime
from pathlib import Path

from ..classes.inventario_schema import EstadoMantenimiento


def format_estado_mantenimiento() -> list[EstadoMantenimiento]:
    data = (
        (
            "PROGRAMADO",
            "Mantenimiento planificado y pendiente de ejecución.",
        ),
        (
            "REALIZADO",
            "Mantenimiento ejecutado y completado satisfactoriamente.",
        ),
        (
            "REPROGRAMADO",
            "Mantenimiento aplazado para una nueva fecha u horario.",
        ),
        (
            "No realizado",
            "Mantenimiento que no pudo ejecutarse según lo programado.",
        ),
    )
    objetos = [
        EstadoMantenimiento(
            id=cont,
            estado_mantenimiento=nombre,
            observacion=observacion,
            created_at=datetime.now(),
        )
        for cont, (nombre, observacion) in enumerate(data, start=1)
    ]

    path = Path(__file__).resolve()
    path_nuevo = path.parent.parent / "changes" / "EstadoMantenimiento.csv"
    EstadoMantenimiento.write_content(path=path_nuevo, lista_objetos=objetos)
    return objetos
