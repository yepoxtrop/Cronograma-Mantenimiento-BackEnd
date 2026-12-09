import csv

from ..classes import TipoActivo


def format_tipo_activo(path: str) -> list[TipoActivo]:
    tipos: list[TipoActivo] = []
    with open(path, "r", encoding="utf-8", newline="") as file:
        reader = csv.reader(file, delimiter=";")
        next(reader)
        for row in reader:
            tipo = TipoActivo(
                id=int(row[0]),
                tipo_activo=row[1],
                observacion=row[2] or None,
            )
            tipos.append(tipo)
    return tipos