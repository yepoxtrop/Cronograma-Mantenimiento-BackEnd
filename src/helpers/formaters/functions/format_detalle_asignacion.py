import csv
import datetime
from pathlib import Path

from ..classes.inventario_schema import DetalleAsignacion


def format_fecha(value: str | None,) -> datetime.datetime | None:
    if value is None or not value.strip():
        return None

    value = value.strip()
    try:
        return datetime.datetime.fromisoformat(value)
    except ValueError as error:
        return None


def format_detalle_asignacion(path: str) -> list[DetalleAsignacion]:
    
    detalle_asignaciones: list[DetalleAsignacion] = []
    with open(path, "r", encoding="utf-8-sig", newline="") as file:
        reader = csv.reader(file, delimiter=",")
        
        for row in reader:
            if len(row) < 14:
                continue

            try:
                detalle_id = int(row[0].strip())
                activo_id = int(row[1].strip())
                asignacion_id = int(row[2].strip())
            except ValueError:
                continue

            detalle_asignacion = DetalleAsignacion(
                id=detalle_id,
                activo_id=activo_id,
                asignacion_id=asignacion_id,
                estado=True if row[10] == 'ASIGNADO' else False,
                fecha_devolucion=format_fecha(row[11]),
                observacion_devolucion=row[9],
                CreadoEn=format_fecha(row[13]),
                ActualizadoEn=format_fecha(row[14]) if len(row) > 14 else None,
            )
            detalle_asignaciones.append(detalle_asignacion)
    
    path = Path(__file__).resolve()
    path_nuevo = path.parent.parent/'changes'/'DetalleAsignacion.csv'
    DetalleAsignacion.write_content(path=path_nuevo, lista_objetos=detalle_asignaciones)
    
    return detalle_asignaciones
