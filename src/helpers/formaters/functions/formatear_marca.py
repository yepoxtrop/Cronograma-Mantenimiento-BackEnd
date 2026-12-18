import csv
from ..classes.inventario_schema import Marca, Activo

def format_marca(path: str) -> list[Marca]:
    _MARCAS: list[Marca] = []
    marcas_temp: set[str] = set()
    marcas_temp.add('Genérica')
    marcas_temp.add('Sin Marca')

    with open(path, 'r', encoding='utf-8-sig', newline='') as file:
        reader = csv.reader(file, delimiter=',')
        for row in reader:
            if not row or len(row) <= 3:
                continue
            # El export no trae encabezado; si apareciera uno, se ignora.
            if row[0].strip().lower() == 'id':
                continue

            marca_formateada = row[3].title().strip()
            # "Generica" es la variante sin tilde de "Genérica", que ya esta
            # sembrada al inicio; se ignora para no duplicar la marca.
            if marca_formateada.casefold() == 'generica':
                continue
            if marca_formateada in Activo._LISTA_MARCAS_GENERICAS:
                continue
            elif marca_formateada in Activo._LISTA_SIN_MARCA:
                continue
            elif marca_formateada in Activo._LISTA_MODELOS_HP_A_CORREGIR:
                marcas_temp.add('Hp')
            elif marca_formateada in Activo._LISTA_MODELOS_RICOH_A_CORREGIR:
                marcas_temp.add('Ricoh')
            elif marca_formateada in Activo._LISTA_FALLOS_DELL:
                marcas_temp.add('Dell')
            elif marca_formateada in Activo._LISTA_FALLOS_LENOVO:
                marcas_temp.add('Lenovo')
            elif marca_formateada in Activo._NORMALIZACION_MARCAS:
                marcas_temp.add(Activo._NORMALIZACION_MARCAS[marca_formateada])
            else:
                marcas_temp.add(marca_formateada)

    for cont, marca in enumerate(sorted(marcas_temp), start=1):
        _MARCAS.append(Marca(cont, marca))

    return _MARCAS
