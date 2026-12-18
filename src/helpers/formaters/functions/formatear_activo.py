import csv

from ..classes.inventario_schema import Activo, Marca, Modelo, EstadoActivo, TipoActivo
from .formatear_modelo import normalizar_modelo_fila


def _texto(valor: str | None) -> str | None:
    if valor is None:
        return None
    valor = valor.strip()
    return valor or None


def format_activo(
    path: str,
    lis_marcas: list[Marca],
    list_modelos: list[Modelo],
    list_estados: list[EstadoActivo],
    list_tipos: list[TipoActivo],
) -> list[Activo]:
    _ACTIVOS: list[Activo] = []
    marcas_por_nombre = {marca.marca.casefold(): marca for marca in lis_marcas}
    modelos_por_marca_y_nombre = {
        (modelo.id_marca, modelo.modelo.casefold()): modelo.id
        for modelo in list_modelos
    }

    # El export de activos no trae encabezado y usa coma como delimitador.
    # Orden: 0 id, 1 tipo_id, 2 descripcion, 3 marca, 4 modelo, 5 serial,
    #        6 placa, 7 estado_id, 8 observacion, ..., 15 fecha de baja.
    with open(path, 'r', encoding='utf-8-sig', newline='') as file:
        reader = csv.reader(file, delimiter=',')
        for row in reader:
            if not row or len(row) < 8 or not row[0].strip().isdigit():
                continue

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

            serial = _texto(row[5])
            # En el inventario antiguo "0" significa que no hay serial.
            if serial == '0':
                serial = None

            # La columna 15 guarda la fecha de baja; si tiene valor el activo
            # deja de ser visible.
            es_visible = not (len(row) > 15 and row[15].strip())

            _ACTIVOS.append(Activo(
                id=int(row[0]),
                tipo_id=int(row[1]),
                modelo_id=modelo_id,
                descripcion=_texto(row[2]),
                serial=serial,
                placa=row[6].strip(),
                estado_id=int(row[7]),
                esVisible=es_visible,
                observacion=_texto(row[8]),
            ))
    return _ACTIVOS
