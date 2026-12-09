import csv
from ..classes import Activo

def format_activo(path:str):
    _ACTIVOS:list[Activo] = [];
    with open(path, 'r', encoding='utf-8') as file:
        ...
    return _ACTIVOS