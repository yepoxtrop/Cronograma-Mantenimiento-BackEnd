import csv
from pathlib import Path
from datetime import datetime

from ..classes.rh_schema import Area
from .format_modelo import normalizar_modelo_fila

def format_area_sede(path: str) -> list[Area]:
    _AREAS_SEDE: list[Area] = []
    
    with open(path, 'r', encoding='utf-8-sig', newline='') as file:
        reader = csv.reader(file, delimiter=',')
        for row in reader:
            _AREAS_SEDE.append(Area(
                Id=int(row[0]),
                IdEmpresa=1, # Aciel
                NombreArea=row[1].title(),
                Descripcion='...',
                IdEstado=1,
                CreadoEn=datetime.now()))
    path = Path(__file__).resolve()
    path_nuevo = path.parent.parent/'changes'/'Area.csv'
    Area.write_content(path=path_nuevo, lista_objetos=_AREAS_SEDE)
    return _AREAS_SEDE 
