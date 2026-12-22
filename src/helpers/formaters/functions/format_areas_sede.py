import csv
from pathlib import Path
from datetime import datetime

from ..classes.inventario_schema import (AreasSede)
from .format_modelo import normalizar_modelo_fila

def format_area_sede(path: str) -> list[AreasSede]:
    _AREAS_SEDE: list[AreasSede] = []
    
    with open(path, 'r', encoding='utf-8-sig', newline='') as file:
        reader = csv.reader(file, delimiter=',')
        for row in reader:
            _AREAS_SEDE.append(AreasSede(
                id=int(row[0]),
                area_sede=row[1],
                sede_id=1,
                CreadoEn=datetime.now()))
    path = Path(__file__).resolve()
    path_nuevo = path.parent.parent/'changes'/'AreaSede.csv'
    AreasSede.write_content(path=path_nuevo, lista_objetos=_AREAS_SEDE)
    return _AREAS_SEDE 
