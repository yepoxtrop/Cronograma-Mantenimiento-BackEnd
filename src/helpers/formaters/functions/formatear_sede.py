import csv

from ..classes.inventario_schema import Sede


def format_sede(path: str) -> list[Sede]:
    sedes: list[Sede] = []
    with open(path, "r", encoding="utf-8-sig", newline="") as file:
        reader = csv.reader(file, delimiter=",")
        for row in reader:
            if not row or not row[0].strip().isdigit():
                continue
            sedes.append(
                Sede(
                    id=int(row[0]),
                    sede=row[1].strip(),
                    observacion=(row[2].strip() or None) if len(row) > 2 else None,
                )
            )
    return sedes
