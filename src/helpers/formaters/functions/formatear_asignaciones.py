import csv
import datetime
import warnings

from ..classes import Asignacion


def _parse_datetime(
    value: str | None,
    field_name: str,
    row_number: int,
) -> datetime.datetime | None:
    if value is None or not value.strip():
        return None

    try:
        return datetime.datetime.strptime(value.strip(), "%d/%m/%Y %H:%M")
    except ValueError as error:
        raise ValueError(
            f"Fecha inválida en {field_name}, fila {row_number}: {value!r}"
        ) from error


def format_asignacion(
    path_asignaciones: str,
    path_detalles: str,
) -> list[Asignacion]:
    detalles_por_asignacion: dict[int, list[list]] = {}
    with open(path_detalles, "r", encoding="utf-8", newline="") as file:
        reader = csv.DictReader(file, delimiter=";")
        for row_number, row in enumerate(reader, start=2):
            asignacion_id_raw = (row.get("asignacion_id") or "").strip()
            if not asignacion_id_raw:
                if any(
                    isinstance(value, str) and value.strip()
                    for value in row.values()
                ):
                    warnings.warn(
                        f"Detalle sin asignacion_id en fila {row_number}; se omite",
                        RuntimeWarning,
                        stacklevel=2,
                    )
                continue

            if not asignacion_id_raw.isdigit():
                warnings.warn(
                    f"Detalle con asignacion_id inválido en fila {row_number}; se omite",
                    RuntimeWarning,
                    stacklevel=2,
                )
                continue

            asignacion_id = int(asignacion_id_raw)
            detalle = [
                row.get("id", ""),
                row.get("activo_id", ""),
                asignacion_id_raw,
                (row.get("observacion") or "").strip() or None,
                (row.get("estado") or "").strip().upper() == "ASIGNADO",
                (row.get("fecha_devolucion") or "").strip() or None,
            ]
            detalles_por_asignacion.setdefault(asignacion_id, []).append(detalle)

    asignaciones: list[Asignacion] = []
    with open(path_asignaciones, "r", encoding="utf-8", newline="") as file:
        reader = csv.DictReader(file, delimiter=";")
        for row_number, row in enumerate(reader, start=2):
            fecha_asignacion = _parse_datetime(
                row.get("created_at"),
                "created_at",
                row_number,
            )
            if fecha_asignacion is None:
                raise ValueError(
                    f"Falta created_at para la asignación en la fila {row_number}"
                )

            asignacion_id = int(row["id"])
            asignacion = Asignacion(
                id=asignacion_id,
                fecha_asignacion=fecha_asignacion,
                empleado_id=int(row["empleado_id"]),
                tecnico_id=int(row["system_user_cargo_id"]),
                estado=row["estado"].strip(),
                sede_id=int(row["sede_id"]),
                acta=row["ruta"].strip() or None,
                observacion=row["observacion"].strip() or None,
            )
            asignacion.detalle_asig.extend(
                detalles_por_asignacion.get(asignacion_id, [])
            )
            asignaciones.append(asignacion)

    return asignaciones
