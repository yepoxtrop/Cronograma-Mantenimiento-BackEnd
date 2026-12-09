import csv
from ..classes import Marca, Activo, Modelo


def format_modelo(path: str, list_marcas: list[Marca]) -> list[Modelo]:
    _MODELOS: list[Modelo] = []
    modelos_temp: list[tuple[str, str]] = []

    with open(path, 'r', encoding='utf-8') as file:
        reader = csv.reader(file, delimiter=';')
        header = next(reader)

        idx_marca, idx_modelo = _columnas_marca_modelo(header)

        for row in reader:
            if not row or len(row) <= max(idx_marca, idx_modelo):
                continue

            marca_name = row[idx_marca].title().strip()
            model_name = row[idx_modelo].replace(marca_name, '').strip()

            # Si la marca esta en la lista de marcas genericas
            if marca_name in Activo._LISTA_MARCAS_GENERICAS:  # Genericas
                marca_name = 'Genérica'
                marca_name, modelo = val_model(model_name, marca_name, list_marcas)
                modelos_temp.append((marca_name, modelo))

            # Si la marca esta en la lista de marcas sin marca
            elif marca_name in Activo._LISTA_SIN_MARCA:  # Sin marca
                marca_name = 'Sin marca'.title()
                marca_name, modelo = val_model(model_name, marca_name, list_marcas)
                modelos_temp.append((marca_name, modelo))

            elif marca_name in ['Lenvo', 'Lenov', 'Thinkpad']:  # Lenovo
                marca_name = 'Lenovo'.title()
                marca, modelo = val_model(model_name, marca_name, list_marcas)
                modelos_temp.append((marca_name, modelo))

            elif marca_name in ['Dell Inc.', 'Del', 'Delll']:  # Dell
                marca_name = 'Dell'.title()
                marca, modelo = val_model(model_name, marca_name, list_marcas)
                modelos_temp.append((marca_name, modelo))

            elif marca_name == 'Hp':  # Hp sin sufijo (HP, Hp, hp)
                marca_name = 'Hp'.title()
                marca, modelo = val_model(model_name, marca_name, list_marcas)
                modelos_temp.append((marca_name, modelo.strip() or 'Sin modelo'))

            elif marca_name in Activo._LISTA_MODELOS_HP_A_CORREGIR:  # Hp
                hp_name = marca_name  # 'Hp Pro 400', '3Com 48P', etc. (antes de normalizar)
                marca_name = 'Hp'.title()
                marca, modelo = val_model(model_name, marca_name, list_marcas)
                if hp_name in ['3Com 24 Puertos', '3Com 48P']:
                    model_name = '3Com'
                elif hp_name == 'Hp 240 G4':
                    model_name = 'Notebook 240 G4'
                elif hp_name == 'Hp Pro 8500 Wireless':
                    model_name = 'Officejet Pro 8500 Wireless'
                elif hp_name in ['Hp S1933', 'Hp Compaq Le1711']:
                    model_name = model_name.title().replace('Hp', '').strip()  # 'S1933' y 'Compaq Le1711'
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
                modelos_temp.append((marca_name, model_name))

            elif marca_name in Activo._LISTA_MODELOS_RICOH_A_CORREGIR:  # Ricoh
                if model_name in Activo._LISTA_SIN_MODELOS:
                    model_name = 'Sin modelo'
                else:
                    model_name = marca_name.replace('Ricoh', '').strip()
                marca_name = 'Ricoh'.title()
                modelos_temp.append((marca_name, model_name))

            elif marca_name == 'Lf':  # Lg
                marca_name = 'Lg'.title()
                if model_name in Activo._LISTA_SIN_MODELOS:
                    model_name = 'Sin modelo'
                else:
                    model_name = marca_name.replace('Lf', '').strip()
                modelos_temp.append((marca_name, model_name))

            elif marca_name == 'Jawan Tech':
                marca_name = 'Jawan'.title()
                if model_name in Activo._LISTA_SIN_MODELOS:
                    model_name = 'Sin modelo'
                modelos_temp.append((marca_name, model_name))

            elif marca_name == 'Logitec':
                marca_name = 'Logitech'.title()
                if model_name in Activo._LISTA_SIN_MODELOS:
                    model_name = 'Sin modelo'
                modelos_temp.append((marca_name, model_name))

            elif marca_name == 'Grandstreem':
                marca_name = 'Grandstream'.title()
                if model_name in Activo._LISTA_SIN_MODELOS:
                    model_name = 'Sin modelo'
                modelos_temp.append((marca_name, model_name))

            elif marca_name in ['Tplink', 'Tp-Link 16 Puertos', 'Tp-Link 24 Puertos', 'Tp-Link 48 Puertos']:  # TP-Link
                marca_name = 'TP-Link'.title()
                if model_name in Activo._LISTA_SIN_MODELOS:
                    model_name = 'Sin modelo'
                elif marca_name == 'Tp-Link 16 Puertos' or marca_name == 'Tp-Link 24 Puertos' or marca_name == 'Tp-Link 48 Puertos':
                    model_name = 'Sin modelo'
                else:
                    model_name = model_name.replace('Tplink', '').strip()
                    model_name = model_name.replace('Tp-Link', '').strip()
                modelos_temp.append((marca_name, model_name))

            elif marca_name in ['D-Link24 Puertos', 'D-Link 16 Puertos']:  # D-Link
                marca_name = 'D-Link'.title()
                model_name = 'Sin modelo'
                modelos_temp.append((marca_name, model_name))

            elif marca_name == 'Fortigate':
                marca_name = 'Fortinet'.title()
                if model_name in Activo._LISTA_SIN_MODELOS:
                    model_name = 'Sin modelo'
                modelos_temp.append((marca_name, model_name))

            elif marca_name == 'Sat':
                marca_name = 'SAT PCS'.title()
                if model_name in Activo._LISTA_SIN_MODELOS:
                    model_name = 'Sin modelo'
                modelos_temp.append((marca_name, model_name))

            elif marca_name == 'Safety Mark':
                marca_name = 'Delta Electronics'.title()
                if model_name in Activo._LISTA_SIN_MODELOS:
                    model_name = 'Sin modelo'
                modelos_temp.append((marca_name, model_name))

            elif marca_name == 'Qcom24 Puertos':
                marca_name = 'Delta Electronics'.title()
                model_name = 'Sin modelo'
                modelos_temp.append((marca_name, model_name))

            elif marca_name in ('Trednet 48 \u00c2\u00a8Puertos', 'Trednet 48 \u00a8Puertos'):
                marca_name = 'Trednet'.title()
                model_name = 'Sin modelo'
                modelos_temp.append((marca_name, model_name))

            elif marca_name in ('Alcatel Lucent 48P', 'Alcatel Lucent 24P'):
                marca_name = 'Trednet'.title()
                model_name = 'Lucent'
                modelos_temp.append((marca_name, model_name))

            elif marca_name == 'Epson Stylus Office Tx300F':
                marca_name = 'Epson'.title()
                model_name = 'Stylus Office Tx300F'
                modelos_temp.append((marca_name, model_name))

            elif marca_name == 'Tudson 2Tb':
                marca_name = 'Tudson'.title()
                model_name = 'Ssd'
                modelos_temp.append((marca_name, model_name))

            else:
                modelos_temp.append(val_model(model_name, marca_name, list_marcas))

    # Relaciona cada modelo con su marca y evita duplicados: la tabla
    # MODELO_ACTIVO tiene una restriccion UNIQUE (marca_id, modelo_activo).
    marcas_por_nombre = {marca.marca.casefold(): marca for marca in list_marcas}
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
            Modelo(id=len(_MODELOS) + 1, modelo=modelo, id_marca=marca.id)
        )

    return _MODELOS


def _columnas_marca_modelo(header: list[str]) -> tuple[int, int]:
    """Ubica las columnas de marca y modelo en el encabezado del CSV.

    Acepta tanto el export de activos (``...;marca;modelo;...``) como un CSV
    de modelos con solo esas dos columnas.
    """
    columnas = [columna.title().strip() for columna in header]

    if 'Marca' in columnas and 'Modelo' in columnas:
        return columnas.index('Marca'), columnas.index('Modelo')

    # CSV de dos columnas (marca;modelo) sin encabezados reconocibles.
    if len(header) <= 2:
        return 0, 1

    return 3, 4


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
    nombres_marcas = [marca_catalogo.marca for marca_catalogo in list_marcas]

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
