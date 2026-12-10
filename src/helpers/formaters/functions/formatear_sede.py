import csv

from ..classes import Sede


def format_sede(path: str) -> list[Sede]:
    sedes: list[Sede] = []
    with open(path, "r", encoding="utf-8", newline="") as file:
        reader = csv.reader(file, delimiter=",")
        next(reader)
        for row in reader:
            sedes.append(
                Sede(
                    id=int(row[0]),
                    sede=row[1].strip(),
                )
            )
    return sedes