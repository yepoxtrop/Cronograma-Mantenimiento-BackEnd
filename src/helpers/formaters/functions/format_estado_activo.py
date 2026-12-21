import csv
from datetime import datetime
from pathlib import Path

from ..classes.inventario_schema import EstadoActivo


def format_estado_activo(path: str) -> list[EstadoActivo]:
    estados: list[EstadoActivo] = []
    with open(path, "r", encoding="utf-8-sig", newline="") as file:
        reader = csv.reader(file, delimiter=",")
        for row in reader:
            if not row or not row[0].strip().isdigit():
                continue
            estados.append(
                EstadoActivo(
                    id=int(row[0]),
                    estado_activo=row[1].strip(),
                    observacion=(row[2].strip() or None) if len(row) > 2 else None,
                    created_at=datetime.now()
                )
            )
    path = Path(__file__).resolve()
    path_nuevo = path.parent.parent/'changes'/'EstadoActivo.csv'
    EstadoActivo.write_content(path=path_nuevo, lista_objetos=estados)
    return estados
