import csv
from ..classes import EstadoActivo

def format_estado_activo(path:str):
    _ESTADOS:list[EstadoActivo] = []
    with open(path, 'r', encoding='utf-8') as file:
        reader = csv.reader(file, delimiter=',')
        next(reader)
        for row in reader:
            nuevo_estado = EstadoActivo(
                id=row[0],
                estado_activo=row[1],
                observacion=row[2]
            )
            _ESTADOS.append(nuevo_estado)
    return _ESTADOS