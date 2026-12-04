"""Normaliza los catalogos CSV de estados, marcas y modelos de activos.

Lee Estados.csv, Marcas.csv y Modelos.csv desde el directorio de datos,
aplica reglas de normalizacion y genera Modelos_Modificados.csv. El proceso
se ejecuta al cargar este modulo.

Attributes:
    ESTADOS: Estados normalizados leidos desde Estados.csv.
    MARCAS: Nombres de marcas normalizados leidos desde Marcas.csv.
    TIPOS_ACTIVOS: Tipos de activo leidos desde Tipo_Activos.csv.
    MODELOS: Pares de marca y modelo resultantes del procesamiento.
    ACTIVOS: Lista reservada para registros de activos.
    LISTA_MARCAS_GENERICAS: Alias de marca que se convierten en Generica.
    LISTA_SIN_MARCA: Valores que representan activos sin marca identificada.
    LISTA_SIN_MODELOS: Valores que representan modelos no especificados.
    LISTA_MODELOS_HP_A_CORREGIR: Nombres que requieren reglas especiales de HP.
    LISTA_MODELOS_RICOH_A_CORREGIR: Nombres Ricoh que requieren normalizacion.
"""

import csv;
import sys

#ruta_estados = sys.argv[1]
#ruta_marcas = sys.argv[2]

ESTADOS = []
MARCAS = []
TIPOS_ACTIVOS = []
MODELOS = []
ACTIVOS = []
LISTA_MARCAS_GENERICAS = [
    'Generic',
    'Generico',
    'Practica',
    'Iso',
    'Telefono',
    'Alfa Next',
    'Alfa Afanex',
    'Rohs',
    'Hub',
    'Toma',
    'Wyze',
    'Liteon',
    'Earrcock',
]

LISTA_SIN_MARCA = [
    '-',
    '',
    'Prueba',
    'S/N',
    'N/A',
    'Aa',
    'Pulpo 8',
    'Wrieless- N Adapter'
]

LISTA_SIN_MODELOS = [
    '',
    '-',
    'N/A',
    'NA',
    'S/N',
    'Prueba',
    '0',
    '.',
    'GENERIC',
    'NO APLICA'
]

LISTA_MODELOS_HP_A_CORREGIR = [
    'Hp P2035', 
    '3Com 24 Puertos', 
    '3Com 48P', 
    'Hp Pro 400', 
    'Hp Pro Mfp M127Fn', 
    'Hp S1933', 
    'Hp Compaq Le1711', 
    'Hp Prodesk', 
    'Hp M3035Xs', 
    'Hp M3035Xs', 
    'Hp Pro 8500 Wireless', 
    'Hp Laserjet P2035', 
    'Hp 240 G4'
]

LISTA_MODELOS_RICOH_A_CORREGIR = [
    'Ricoh Aficio Mp 201', 
    'Ricoh 201', 
    'Ricoh 8000', 
    'Ricoh 4000', 
    'Ricoh Mpc401'
]

def val_model(modelo:str,marca:str):
    """Normaliza un modelo junto con su marca.

    Convierte ambos valores a formato titulo, reemplaza los modelos vacios,
    iguales a la marca o identificados como marcas por ``Sin modelo``, y
    elimina del nombre del modelo los nombres de marca reconocidos. Para la
    marca ``Pulpo 8``, asigna el modelo ``PoE``.

    :param modelo: Nombre del modelo extraido del inventario.
    :param marca: Nombre de la marca asociada al modelo.
    :return: Tupla con la marca y el modelo normalizados.
    :rtype: tuple[str, str]
    """
    modelo = modelo.title().strip()
    marca = marca.title().strip()
    # Elimina los puntos del modelo.
    modelo = modelo.replace('.', '').strip()
    # Si modelo es igual a la marca
    if modelo == marca:
        modelo = 'Sin modelo'
    # Si el modelo es una marca
    if modelo in MARCAS:
        modelo = 'Sin modelo'
    # Si el modelo es una marca generica o valor de prueba
    elif modelo in LISTA_SIN_MODELOS:
        modelo = 'Sin modelo'
    # Si la marca es pulpo 8
    elif marca == 'Pulpo 8':
        modelo = 'PoE'
    else:
        # Si el modelo contiene la marca, eliminarla
        modelo_modificado = modelo.replace(marca, '').strip()
        # Si al reemplazar la marca, el modelo queda vacío, asignar "Sin modelo"
        if modelo_modificado == '':
            modelo = 'Sin modelo'
        # Si se elimina la marca y hay caracteres restantes, asignar el modelo modificado
        else:
            modelo = modelo_modificado
        for marca_reference in MARCAS:
            modelo_mod =  modelo.replace(marca_reference, '').strip()
            modelo = modelo_mod
    return (marca, modelo)


# Estados
with open('D:\\PROYECTOS\\EN_PROCESO\\Cronograma-Mantenimiento-BackEnd\\src\\database\\data\\Estados.csv', 'r', encoding='utf-8') as file:
    reader = csv.reader(file, delimiter=';')
    next(reader)  # Skip the header row
    for row in reader:
        ESTADOS.append(row[1].title().strip())
    
# Marcas
with open('D:\\PROYECTOS\\EN_PROCESO\\Cronograma-Mantenimiento-BackEnd\\src\\database\\data\\Marcas.csv', 'r', encoding='utf-8') as file:
    reader = csv.reader(file, delimiter=';')
    next(reader)  # Skip the header row
    for row in reader:
        MARCAS.append(row[1].title().strip())

# Tipos de activos
with open('D:\\PROYECTOS\\EN_PROCESO\\Cronograma-Mantenimiento-BackEnd\\src\\database\\data\\Tipo_Activos.csv', 'r', encoding='utf-8') as file:
    reader = csv.reader(file, delimiter=',')
    next(reader)  # Skip the header row
    for row in reader:
        TIPOS_ACTIVOS.append(row[1].title().strip())
    
# Modelos
with open('D:\\PROYECTOS\\EN_PROCESO\\Cronograma-Mantenimiento-BackEnd\\src\\database\\data\\Modelos.csv', 'r', encoding='utf-8') as file:
    reader = csv.reader(file, delimiter=';')
    next(reader)  # Skip the header row
    cont = 1
    for row in reader:
        marca_name = row[0].title().strip()
        model_name = row[1].replace(marca_name, '').strip()
        
        # Si la marca esta en la lista de marcas genericas
        if marca_name in LISTA_MARCAS_GENERICAS: # Genericas
            marca_name = 'Generica'.title()
            marca, modelo = val_model(model_name, marca_name)
            MODELOS.append((marca_name, modelo))
        
        # Si la marca esta en la lista de marcas sin marca
        elif marca_name in LISTA_SIN_MARCA: # Sin marca
            marca_name = 'Sin marca'.title()
            marca, modelo = val_model(model_name, marca_name)
            MODELOS.append((marca_name, modelo))
            
        elif marca_name in ['Lenvo', 'Lenov', 'Thinkpad']: # Lenovo
            marca_name = 'Lenovo'.title()
            marca, modelo = val_model(model_name, marca_name)
            MODELOS.append((marca_name, modelo))
            
        elif marca_name in ['Dell Inc.', 'Del' , 'Delll']: # Dell
            marca_name = 'Dell'.title()
            marca, modelo = val_model(model_name, marca_name)
            MODELOS.append((marca_name, modelo))
            
        elif marca_name == 'Hp': # Hp sin sufijo (HP, Hp, hp)
            marca_name = 'Hp'.title()
            marca, modelo = val_model(model_name, marca_name)
            MODELOS.append((marca_name, modelo.strip() or 'Sin modelo'))
            
        elif marca_name in LISTA_MODELOS_HP_A_CORREGIR: # Hp
            hp_name = marca_name                # 'Hp Pro 400', '3Com 48P', etc. (antes de normalizar)
            marca_name = 'Hp'.title()
            marca, modelo = val_model(model_name, marca_name)
            if hp_name in ['3Com 24 Puertos', '3Com 48P']:
                model_name = '3Com'
            elif hp_name == 'Hp 240 G4':
                model_name = 'Notebook 240 G4'
            elif hp_name == 'Hp Pro 8500 Wireless':
                model_name = 'Officejet Pro 8500 Wireless'
            elif hp_name in ['Hp S1933', 'Hp Compaq Le1711']:
                model_name = model_name.title().replace('Hp', '').strip() # 'S1933' y 'Compaq Le1711'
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
            MODELOS.append((marca_name, model_name))
            
        elif marca_name in LISTA_MODELOS_RICOH_A_CORREGIR: # Ricoh
            if model_name in LISTA_SIN_MODELOS:
                model_name = 'Sin modelo'
            else:
                model_name = marca_name.replace('Ricoh', '').strip();
            marca_name = 'Ricoh'.title()
            MODELOS.append((marca_name, model_name))
                
        elif marca_name == 'Lf': # Lg
            marca_name = 'Lg'.title()
            if model_name in LISTA_SIN_MODELOS:
                model_name = 'Sin modelo';
            else:
                model_name = marca_name.replace('Lf', '').strip();
            MODELOS.append((marca_name, model_name))
            
        elif marca_name == 'Jawan Tech':
            marca_name = 'Jawan'.title()
            if model_name in LISTA_SIN_MODELOS:
                model_name = 'Sin modelo'
            MODELOS.append((marca_name, model_name))
            
        elif marca_name == 'Logitec':
            marca_name = 'Logitech'.title()
            if model_name in LISTA_SIN_MODELOS:
                model_name = 'Sin modelo'
            MODELOS.append((marca_name, model_name))
            
        elif marca_name == 'Grandstreem':
            marca_name = 'Grandstream'.title()
            if model_name in LISTA_SIN_MODELOS:
                model_name = 'Sin modelo'
            MODELOS.append((marca_name, model_name))
            
        elif marca_name in ['Tplink', 'Tp-Link 16 Puertos' , 'Tp-Link 24 Puertos', 'Tp-Link 48 Puertos']: # TP-Link
            marca_name = 'TP-Link'.title()
            if model_name in LISTA_SIN_MODELOS:
                model_name = 'Sin modelo'
            elif marca_name == 'Tp-Link 16 Puertos' or marca_name == 'Tp-Link 24 Puertos' or marca_name == 'Tp-Link 48 Puertos':
                model_name = 'Sin modelo'
            else:
                model_name = model_name.replace('Tplink', '').strip();
                model_name = model_name.replace('Tp-Link', '').strip();
            MODELOS.append((marca_name, model_name))
            
        elif marca_name in ['D-Link24 Puertos', 'D-Link 16 Puertos']: # D-Link
            marca_name = 'D-Link'.title()
            model_name = 'Sin modelo'
            MODELOS.append((marca_name, model_name))
            
        elif marca_name == 'Fortigate':
            marca_name = 'Fortinet'.title()
            if model_name in LISTA_SIN_MODELOS:
                model_name = 'Sin modelo'
            MODELOS.append((marca_name, model_name))
            
        elif marca_name == 'Sat':
            marca_name = 'SAT PCS'.title()
            if model_name in LISTA_SIN_MODELOS:
                model_name = 'Sin modelo'
            MODELOS.append((marca_name, model_name))
            
        elif marca_name == 'Safety Mark':
            marca_name = 'Delta Electronics'.title()
            if model_name in LISTA_SIN_MODELOS:
                model_name = 'Sin modelo'
            MODELOS.append((marca_name, model_name))
            
        elif marca_name == 'Qcom24 Puertos':
            marca_name = 'Delta Electronics'.title()
            model_name = 'Sin modelo'
            MODELOS.append((marca_name, model_name))
            
        elif marca_name in ('Trednet 48 \u00c2\u00a8Puertos', 'Trednet 48 \u00a8Puertos'):
            marca_name = 'Trednet'.title()
            model_name = 'Sin modelo'
            MODELOS.append((marca_name, model_name))
            
        elif marca_name in ('Alcatel Lucent 48P', 'Alcatel Lucent 24P'):
            marca_name = 'Trednet'.title()
            model_name = 'Lucent'
            MODELOS.append((marca_name, model_name))
            
        elif marca_name == 'Epson Stylus Office Tx300F':
            marca_name = 'Epson'.title()
            model_name = 'Stylus Office Tx300F'
            MODELOS.append((marca_name, model_name))
            
        elif marca_name == 'Tudson 2Tb':
            marca_name = 'Tudson'.title()
            model_name = 'Ssd'
            MODELOS.append((marca_name, model_name))
            
        else:
            vali = val_model(model_name, marca_name)
            MODELOS.append(vali)
        cont += 1
        

with open('D:\\PROYECTOS\\EN_PROCESO\\Cronograma-Mantenimiento-BackEnd\\src\\database\\data\\Modelos_Modificados.csv', 'w', encoding='utf-8', newline='') as file:
    escritor = csv.writer(file, delimiter=';', quotechar='"', quoting=csv.QUOTE_MINIMAL)
    escritor.writerows(MODELOS)

with open('D:\\PROYECTOS\\EN_PROCESO\\Cronograma-Mantenimiento-BackEnd\\src\\database\\data\\Activos.csv', 'r', encoding='utf-8') as file:
    reader = csv.reader(file, delimiter=',')
    next(reader)  # Skip the header row
    cont = 0
    for row in reader:
        
        # Id del tipo de activos
        if row[2].title().strip() in TIPOS_ACTIVOS:
            row[2] = TIPOS_ACTIVOS.index(row[2].title().strip())+1
        
        # Id del estado de activo
        if row[8].title().strip() in ESTADOS:
            row[8] = ESTADOS.index(row[8].title().strip())+1
            
        # Marca y modelo
        row[3] = MODELOS[cont][0]
        row[4] = MODELOS[cont][1]
        cont +=1
        
        ACTIVOS.append((
            row[1].title().title(), # descripcion
            row[2], # tipo activo
            row[3], # marca
            row[4], # modelo
            row[5], # serial
            row[6], #placa
            row[7], #observacion
            row[8], #estado 
            row[-1].strip().upper() in ('', 'NULL') #es visible
        ))
        
    with open('D:\\PROYECTOS\\EN_PROCESO\\Cronograma-Mantenimiento-BackEnd\\src\\database\\data\\Activos_Modificados.csv', 'w', encoding='utf-8', newline='') as file:
        escritor = csv.writer(file, delimiter=';', quotechar='"', quoting=csv.QUOTE_MINIMAL)
        escritor.writerows(ACTIVOS)
