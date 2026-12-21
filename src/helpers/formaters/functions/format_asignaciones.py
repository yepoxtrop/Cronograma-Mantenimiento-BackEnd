import csv
import datetime
import warnings

from ..classes.inventario_schema import Asignacion


def _parse_datetime(
    value: str | None,
    field_name: str,
    row_number: int,
) -> datetime.datetime | None:
    if value is None or not value.strip():
        return None

    value = value.strip()
    try:
        return datetime.datetime.fromisoformat(value)
    except ValueError as error:
        raise ValueError(
            f"Fecha inválida en {field_name}, fila {row_number}: {value!r}"
        ) from error


def _parse_int(value: str, field_name: str, row_number: int) -> int:
    try:
        return int(value)
    except (TypeError, ValueError) as error:
        raise ValueError(
            f"Entero inválido en {field_name}, fila {row_number}: {value!r}"
        ) from error


def format_asignacion(
    path_asignaciones: str,
    path_detalles: str,
) -> list[Asignacion]:
    # El export no trae encabezado y usa coma como delimitador.
    # detalles: 0 id, 1 activo_id, 2 asignacion_id, 9 observacion,
    #           10 estado, 11 fecha_devolucion.
    detalles_por_asignacion: dict[int, list[list]] = {}
    with open(path_detalles, "r", encoding="utf-8-sig", newline="") as file:
        reader = csv.reader(file, delimiter=",")
        for row_number, row in enumerate(reader, start=1):
            if not row or len(row) < 3 or not row[2].strip().isdigit():
                continue

            asignacion_id = int(row[2].strip())
            estado = (row[10].strip() if len(row) > 10 else "").upper()
            detalle = [
                int(row[0]) if row[0].strip().isdigit() else row[0].strip(),
                int(row[1]) if row[1].strip().isdigit() else row[1].strip(),
                asignacion_id,
                (row[9].strip() or None) if len(row) > 9 else None,
                estado == "ASIGNADO",
                (row[11].strip() or None) if len(row) > 11 else None,
            ]
            detalles_por_asignacion.setdefault(asignacion_id, []).append(detalle)

    # asignaciones: 0 id, 1 empleado_id, 2 estado, 10 sede_id,
    #               13 tecnico_id (usuario), 14 acta, 16 fecha_asignacion,
    #               18 observacion.
    asignaciones: list[Asignacion] = []
    with open(path_asignaciones, "r", encoding="utf-8-sig", newline="") as file:
        reader = csv.reader(file, delimiter=",")
        for row_number, row in enumerate(reader, start=1):
            if not row or not row[0].strip().isdigit():
                continue

            fecha_asignacion = _parse_datetime(
                row[16] if len(row) > 16 else None,
                "fecha_asignacion",
                row_number,
            )
            if fecha_asignacion is None:
                warnings.warn(
                    f"Asignación sin fecha en la fila {row_number}; se omite",
                    RuntimeWarning,
                    stacklevel=2,
                )
                continue

            asignacion_id = _parse_int(row[0], "id", row_number)
            asignacion = Asignacion(
                id=asignacion_id,
                fecha_asignacion=fecha_asignacion,
                empleado_id=_parse_int(row[1], "empleado_id", row_number),
                tecnico_id=(
                    _parse_int(row[13], "tecnico_id", row_number)
                    if len(row) > 13 and row[13].strip()
                    else None
                ),
                estado=(row[2].strip() if len(row) > 2 else ""),
                sede_id=(
                    _parse_int(row[10], "sede_id", row_number)
                    if len(row) > 10 and row[10].strip()
                    else None
                ),
                acta=(row[14].strip() or None) if len(row) > 14 else None,
                observacion=(row[18].strip() or None) if len(row) > 18 else None,
            )
            asignacion.detalle_asig.extend(
                detalles_por_asignacion.get(asignacion_id, [])
            )
            asignaciones.append(asignacion)

    return asignaciones
