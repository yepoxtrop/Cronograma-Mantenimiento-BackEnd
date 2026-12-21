import csv
from pathlib import Path

#from ..classes.inventario_schema import Sede


def format_sede(path: str) -> None:
    # sedes: list[Sede] = []
    # with open(path, "r", encoding="utf-8-sig", newline="") as file:
    #     reader = csv.reader(file, delimiter=",")
    #     for row in reader:
    #         if not row or not row[0].strip().isdigit():
    #             continue
    #         sedes.append(
    #             Sede(
    #                 id=int(row[0]),
    #                 sede=row[1].strip(),
    #                 observacion=(row[2].strip() or None) if len(row) > 2 else None,
    #             )
    #         )
    # path = Path(__file__).resolve()
    # path_nuevo = path.parent.parent/'changes'/'TipoActivo.csv'
    # Sede.write_content(path=path_nuevo, lista_objetos=sedes)
    # return sedes
    ...