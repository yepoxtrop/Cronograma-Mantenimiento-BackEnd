from datetime import datetime
import csv
from pathlib import Path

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
                    created_at=datetime.now()
                )
            )
    path = Path(__file__).resolve()
    path_nuevo = path.parent.parent/'changes'/'TipoActivo.csv'
    TipoActivo.write_content(path=path_nuevo, lista_objetos=tipos)
    return tipos

