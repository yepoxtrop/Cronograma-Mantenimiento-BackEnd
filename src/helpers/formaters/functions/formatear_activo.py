import csv
from ..classes import Activo, Marca, Modelo, EstadoActivo, TipoActivo
from .formatear_modelo import normalizar_modelo_fila

def format_activo(
    path: str,
    lis_marcas: list[Marca],
    list_modelos: list[Modelo],
    list_estados: list[EstadoActivo],
    list_tipos: list[TipoActivo],
) -> list[Activo]:
    _ACTIVOS:list[Activo] = [];
    marcas_por_nombre = {marca.marca.casefold(): marca for marca in lis_marcas}
    modelos_por_marca_y_nombre = {
        (modelo.id_marca, modelo.modelo.casefold()): modelo.id
        for modelo in list_modelos
    }

    with open(path, 'r', encoding='utf-8') as file:
        reader = csv.reader(file, delimiter=',')
        next(reader)
        for row in reader:
            marca_name, modelo_name = normalizar_modelo_fila(
                row[3],
                row[4],
                lis_marcas,
            )
            marca = marcas_por_nombre.get(marca_name.casefold())
            modelo_id = None
            if marca is not None:
                modelo_id = modelos_por_marca_y_nombre.get(
                    (marca.id, modelo_name.casefold())
                )

            _ACTIVOS.append(Activo(
                id=row[0],
                tipo_id=row[1],
                modelo_id=modelo_id,
                descripcion=row[2].strip().capitalize(),
                serial=row[5].strip().upper(),
                placa=row[6],
                estado_id=row[7],
                esVisible=True if row[15] == None or row[15] == '' else False,
                observacion=row[8].strip().capitalize(),
                
            ))
    return _ACTIVOS