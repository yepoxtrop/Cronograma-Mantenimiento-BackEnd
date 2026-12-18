import csv

from ..classes.inventario_schema import TipoActivo


def format_tipo_activo(path: str) -> list[TipoActivo]:
    tipos: list[TipoActivo] = []
    with open(path, "r", encoding="utf-8-sig", newline="") as file:
        reader = csv.reader(file, delimiter=",")
        for row in reader:
            if not row or not row[0].strip().isdigit():
                continue
            tipos.append(
                TipoActivo(
                    id=int(row[0]),
                    tipo_activo=row[1].strip(),
                    observacion=(row[2].strip() or None) if len(row) > 2 else None,
                )
            )
    return tipos


def write_tipo_activo(
    path: str,
    list_tipo_activo: list[TipoActivo],
) -> None:
    with open(path, "w", encoding="utf-8", newline="") as file:
        writer = csv.writer(file, delimiter=",")
        writer.writerow(("id", "tipo_activo", "observacion"))
        writer.writerows(
            (tipo.id, tipo.tipo_activo, tipo.observacion)
            for tipo in list_tipo_activo
        )
