import csv
from datetime import datetime
from pathlib import Path

from ..classes.inventario_schema import (
    Activo,
    MarcaActivo as Marca,
    ModeloActivo as Modelo,
)


def format_modelo(path: str, list_marcas: list[Marca]) -> list[Modelo]:
    _MODELOS: list[Modelo] = []
    modelos_temp: list[tuple[str, str]] = []

    # El export de activos no trae encabezado y usa coma como delimitador:
    # columna 3 = marca, columna 4 = modelo.
    with open(path, 'r', encoding='utf-8-sig', newline='') as file:
        reader = csv.reader(file, delimiter=',')
        for row in reader:
            if not row or len(row) <= 4:
                continue
            if not row[0].strip().isdigit():
                continue

            marca_name, modelo = normalizar_modelo_fila(
                row[3],
                row[4],
                list_marcas,
            )
            modelos_temp.append((marca_name, modelo))

    # Relaciona cada modelo con su marca y evita duplicados: la tabla
    # MODELO_ACTIVO tiene una restriccion UNIQUE (marca_id, modelo_activo).
    marcas_por_nombre = {
        marca.marca_activo.casefold(): marca for marca in list_marcas
    }
    vistos: set[tuple[int, str]] = set()

    for marca_name, modelo in modelos_temp:
        marca = marcas_por_nombre.get(marca_name.casefold())
        if marca is None:
            continue

        clave = (marca.id, modelo.casefold())
        if clave in vistos:
            continue
        vistos.add(clave)

        _MODELOS.append(
            Modelo(
                id=len(_MODELOS) + 1,
                marca_id=marca.id,
                modelo_activo=modelo,
                created_at=datetime.now(),
            )
        )
    path = Path(__file__).resolve()
    path_nuevo = path.parent.parent/'changes'/'Modelo.csv'
    Modelo.write_content(path=path_nuevo, lista_objetos=_MODELOS)
    return _MODELOS


def normalizar_modelo_fila(
    marca: str,
    modelo: str,
    list_marcas: list[Marca],
) -> tuple[str, str]:
    marca_name = marca.title().strip()
    model_name = modelo.replace(marca_name, '').strip()

    # "Generica" es la variante sin tilde de la marca genérica del catalogo.
    if marca_name in Activo._LISTA_MARCAS_GENERICAS or marca_name.casefold() == 'generica':
        return val_model(model_name, 'Genérica', list_marcas)

    if marca_name in Activo._LISTA_SIN_MARCA:
        return val_model(model_name, 'Sin Marca', list_marcas)

    if marca_name in ['Lenvo', 'Lenov', 'Thinkpad']:
        return val_model(model_name, 'Lenovo', list_marcas)

    if marca_name in ['Dell Inc.', 'Del', 'Delll']:
        return val_model(model_name, 'Dell', list_marcas)

    if marca_name == 'Hp':
        marca_name, modelo = val_model(model_name, 'Hp', list_marcas)
        return marca_name, modelo.strip() or 'Sin modelo'

    if marca_name in Activo._LISTA_MODELOS_HP_A_CORREGIR:
        hp_name = marca_name
        marca_name, modelo = val_model(model_name, 'Hp', list_marcas)
        if hp_name in ['3Com 24 Puertos', '3Com 48P']:
            model_name = '3Com'
        elif hp_name == 'Hp 240 G4':
            model_name = 'Notebook 240 G4'
        elif hp_name == 'Hp Pro 8500 Wireless':
            model_name = 'Officejet Pro 8500 Wireless'
        elif hp_name in ['Hp S1933', 'Hp Compaq Le1711']:
            model_name = model_name.title().replace('Hp', '').strip()
        elif hp_name == 'Hp Prodesk':
            model_name = 'Prodesk 600 G1'
        elif hp_name in ['Hp P2035', 'Hp Pro 400', 'Hp Pro Mfp M127Fn', 'Hp M3035Xs', 'Hp Laserjet P2035']:
            model_name = model_name.title().replace('Hp', '')
            model_name = model_name.replace('Mfp', '')
            model_name = ' '.join(f'LaserJet {model_name}'.split())
        else:
            model_name = modelo
        if modelo == 'Sin modelo':
            model_name = modelo
        return marca_name, model_name

    if marca_name in Activo._LISTA_MODELOS_RICOH_A_CORREGIR:
        if model_name in Activo._LISTA_SIN_MODELOS:
            model_name = 'Sin modelo'
        else:
            model_name = marca_name.replace('Ricoh', '').strip()
        return 'Ricoh', model_name

    if marca_name == 'Lf':
        if model_name in Activo._LISTA_SIN_MODELOS:
            model_name = 'Sin modelo'
        else:
            model_name = 'Lg'.replace('Lf', '').strip()
        return 'Lg', model_name

    if marca_name == 'Jawan Tech':
        if model_name in Activo._LISTA_SIN_MODELOS:
            model_name = 'Sin modelo'
        return 'Jawan', model_name

    if marca_name == 'Logitec':
        if model_name in Activo._LISTA_SIN_MODELOS:
            model_name = 'Sin modelo'
        return 'Logitech', model_name

    if marca_name == 'Grandstreem':
        if model_name in Activo._LISTA_SIN_MODELOS:
            model_name = 'Sin modelo'
        return 'Grandstream', model_name

    if marca_name in ['Tplink', 'Tp-Link 16 Puertos', 'Tp-Link 24 Puertos', 'Tp-Link 48 Puertos']:
        if model_name in Activo._LISTA_SIN_MODELOS:
            model_name = 'Sin modelo'
        else:
            model_name = model_name.replace('Tplink', '').strip()
            model_name = model_name.replace('Tp-Link', '').strip()
        return 'Tp-Link', model_name

    if marca_name in ['D-Link24 Puertos', 'D-Link 16 Puertos']:
        return 'D-Link', 'Sin modelo'

    if marca_name == 'Fortigate':
        if model_name in Activo._LISTA_SIN_MODELOS:
            model_name = 'Sin modelo'
        return 'Fortinet', model_name

    if marca_name == 'Sat':
        if model_name in Activo._LISTA_SIN_MODELOS:
            model_name = 'Sin modelo'
        return 'Sat Pcs', model_name

    if marca_name == 'Safety Mark':
        if model_name in Activo._LISTA_SIN_MODELOS:
            model_name = 'Sin modelo'
        return 'Delta Electronics', model_name

    if marca_name == 'Qcom24 Puertos':
        return 'Delta Electronics', 'Sin modelo'

    if marca_name in ('Trednet 48 \u00c2\u00a8Puertos', 'Trednet 48 \u00a8Puertos'):
        return 'Trednet', 'Sin modelo'

    if marca_name in ('Alcatel Lucent 48P', 'Alcatel Lucent 24P'):
        return 'Trednet', 'Lucent'

    if marca_name == 'Epson Stylus Office Tx300F':
        return 'Epson', 'Stylus Office Tx300F'

    if marca_name == 'Tudson 2Tb':
        return 'Tudson', 'Ssd'

    return val_model(model_name, marca_name, list_marcas)


def val_model(modelo: str, marca: str, list_marcas: list[Marca]):
    """Normaliza un modelo junto con su marca.

    Convierte ambos valores a formato titulo, reemplaza los modelos vacios,
    iguales a la marca o identificados como marcas por ``Sin modelo``, y
    elimina del nombre del modelo los nombres de marca reconocidos. Para la
    marca ``Pulpo 8``, asigna el modelo ``PoE``.

    :param modelo: Nombre del modelo extraido del inventario.
    :param marca: Nombre de la marca asociada al modelo.
    :param list_marcas: Marcas conocidas del catalogo.
    :return: Tupla con la marca y el modelo normalizados.
    :rtype: tuple[str, str]
    """
    nombres_marcas = [
        marca_catalogo.marca_activo for marca_catalogo in list_marcas
    ]

    modelo = modelo.title().strip()
    marca = marca.title().strip()
    # Elimina los puntos del modelo.
    modelo = modelo.replace('.', '').strip()
    # Si modelo es igual a la marca
    if modelo == marca:
        modelo = 'Sin modelo'
    # Si el modelo es una marca
    elif modelo in nombres_marcas:
        modelo = 'Sin modelo'
    # Si el modelo es una marca generica o valor de prueba
    elif modelo in Activo._LISTA_SIN_MODELOS:
        modelo = 'Sin modelo'
    # Si la marca es pulpo 8
    elif marca == 'Pulpo 8':
        modelo = 'PoE'
    else:
        # Si el modelo contiene la marca, eliminarla
        modelo = modelo.replace(marca, '').strip() or 'Sin modelo'
        # Elimina del modelo cualquier otra marca reconocida
        for marca_reference in nombres_marcas:
            modelo = modelo.replace(marca_reference, '').strip()
            if not modelo:
                modelo = 'Sin modelo'
                break
    return (marca, modelo)
