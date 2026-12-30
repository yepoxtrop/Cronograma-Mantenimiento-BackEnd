from datetime import datetime
from pathlib import Path
import csv


def format_persona_contacto(path_terceros: str) -> list:
    """
    Formatea el archivo de personas contacto con datos del CSV de terceros.
    
    Recibe la ruta del archivo de terceros.
    
    Retorna lista de diccionarios y escribe cambios/PersonaContacto.csv.
    """
    list_personas_contacto: list = []

    with open(path_terceros, 'r', encoding='utf-8') as file:
        reader = csv.reader(file, delimiter=',')
        for cont, row in enumerate(reader, start=1):
            if not row or not row[0].strip():
                continue

            id_persona = int(row[0]) if row[0].strip() else cont
            celular_raw = row[5] if len(row) > 5 else ''
            telefono_raw = row[6] if len(row) > 6 else ''
            correo_personal = row[8].strip() if len(row) > 8 and row[8].strip() else None
            direccion = row[22].strip() if len(row) > 22 and row[22].strip() else ''
            ciudad_nombre = row[11] if len(row) > 11 else ''
            fecha_creacion = val_fecha(row[17]) if len(row) > 17 else datetime.now()

            numeros = combinar_numeros(
                formatear_celular(celular_raw),
                formatear_telefono(telefono_raw)
            )
            celular_valor = numeros[0] if numeros[0] else ''
            telefono_fijo_valor = numeros[1]

            id_ciudad = obtener_id_ciudad(ciudad_nombre)

            list_personas_contacto.append({
                "Id": cont,
                "IdPersona": id_persona,
                "CorreoPersonal": correo_personal,
                "TelefonoFijo": telefono_fijo_valor,
                "Celular": celular_valor,
                "Direccion": direccion,
                "IdCiudad": id_ciudad,
                "CreadoEn": fecha_creacion,
                "ActualizadoEn": None,
            })

    path = Path(__file__).resolve()
    path_nuevo = path.parent.parent / 'changes' / 'PersonaContacto.csv'
    with open(path_nuevo, "w", encoding="utf-8", newline="") as libro:
        if list_personas_contacto:
            escritor = csv.DictWriter(libro, fieldnames=list(list_personas_contacto[0].keys()), lineterminator="\n")
            escritor.writeheader()
            escritor.writerows(list_personas_contacto)

    return list_personas_contacto


def formatear_telefono_emergencia(telefono: str) -> str | None:
    """Formatea el teléfono de emergencia según reglas específicas."""
    if not telefono:
        return None

    telefono = telefono.strip()

    # Lista de valores nulos
    valores_nulos = (
        'NULL', '', 'NO REGISTRA', 'NO', 'NO TIENE', 'NO TENGO', 'no tengo',
        'No', 'NA', 'ninguno', 'NO ', '0', 'SIN DEFINIR', 'NO REGISTRA ',
        'No registra', 'N0', 'Nt', 'NO REGISTRA', '000000', '-', '00000000',
        '00000', '0000000', 'No tiene', 'no', 'NO REPORTA', "N0'"
    )

    if telefono.upper() in valores_nulos:
        return None

    # Detectar notación científica
    if 'E+' in telefono.upper() or 'e+' in telefono.upper():
        return None

    # Quitar espacios
    telefono = telefono.replace(' ', '')

    # Si tiene guiones, dividir por guión
    if '-' in telefono:
        partes = telefono.split('-')
        # Filtrar partes vacías
        partes = [p.strip() for p in partes if p.strip()]
        if not partes:
            return None
        # Tomar la parte más larga (el número principal)
        partes_numericas = [p for p in partes if p.isdigit()]
        if partes_numericas:
            # Tomar el número más largo como principal
            telefono_formateado = max(partes_numericas, key=len)
        else:
            return None
    else:
        # Sin guiones: quitar todo lo que no sea dígito al principio
        digitos = ''
        for c in telefono:
            if c.isdigit():
                digitos += c
            else:
                break
        if not digitos:
            return None
        telefono_formateado = digitos

    # Validar que tenga al menos 7 dígitos (mínimo para un teléfono válido)
    if len(telefono_formateado) < 7:
        return None

    return telefono_formateado


def formatear_celular(celular: str) -> list[str] | None:
    """Procesa número de celular y retorna lista de partes."""
    if not celular:
        return None
    celular_nulos = ('0', '3', 'NULL', '000000', 'SIN DEFINIR')
    if celular.strip() in celular_nulos:
        return None
    celular = celular.lower().strip()
    for item in ('Llamadas', 'Whatsapp', '|'):
        celular = celular.replace(item, '')
    celular = celular.strip()
    if '-' in celular:
        return celular.split('-')
    elif '/' in celular:
        return celular.split('/')
    else:
        return [celular]


def formatear_telefono(telefono: str) -> list[str] | None:
    """Procesa número de teléfono fijo y retorna lista de partes."""
    if not telefono:
        return None
    telefonos_nulos = (
        'Bogotá', 'NULL', 'NOL', 'n0', 'CRA  4 -1 -46 SUR', 'NO TIENE',
        'NO TENGO', 'no tengo', 'No', 'NA', 'ninguno', 'NO ', '0',
        'SIN DEFINIR', 'NO REGISTRA ', 'No registra', 'N0', 'Nt',
        'NO REGISTRA', '000000', '-', '00000000', '00000', '0000000'
    )
    if telefono.strip() in telefonos_nulos:
        return None
    telefono = telefono.strip()
    partes = telefono.split('-')
    if len(partes) == 3:
        return [partes[1], partes[2]]
    elif len(partes) == 2:
        return [partes[0], partes[1]]
    else:
        return [partes[0]]


def combinar_numeros(
    celular_parts: list[str] | None,
    telefono_parts: list[str] | None
) -> tuple[str | None, str | None]:
    """Combina partes de celular y teléfono en (celular, telefono_fijo)."""
    if celular_parts is None and telefono_parts is None:
        return (None, None)
    elif celular_parts is None and telefono_parts is not None:
        if len(telefono_parts) == 2:
            return (None, telefono_parts[1])
        elif len(telefono_parts) == 1:
            return (None, telefono_parts[0])
    elif telefono_parts is None and celular_parts is not None:
        if len(celular_parts) == 2:
            return (celular_parts[1], None)
        elif len(celular_parts) == 1:
            return (celular_parts[0], None)
    return (None, None)


def val_fecha(fecha: str | None) -> datetime | None:
    """Convierte string de fecha a objeto datetime."""
    if not fecha or not fecha.strip():
        return None
    fecha = fecha.strip()
    try:
        if ' ' in fecha:
            # Formato: YYYY-MM-DD HH:MM:SS
            fecha_solo = fecha.split(' ')[0]
            partes = fecha_solo.split('-')
            return datetime(int(partes[0]), int(partes[1]), int(partes[2]))
        elif '-' in fecha:
            partes = fecha.split('-')
            return datetime(int(partes[0]), int(partes[1]), int(partes[2]))
        elif '/' in fecha:
            partes = fecha.split('/')
            return datetime(int(partes[2]), int(partes[1]), int(partes[0]))
        else:
            return datetime.strptime(fecha, '%Y-%m-%d %H:%M:%S')
    except (ValueError, IndexError):
        return None


def obtener_id_ciudad(nombre_ciudad: str) -> int:
    """Retorna el Id de ciudad basado en el mapa, o 1 (Medellín) como fallback."""
    if not nombre_ciudad:
        return 1
    # Mapeo básico de ciudades conocidas
    ciudades_map = {
        'BOGOTA': 1,
        'MEDELLIN': 2,
        'CALI': 3,
        'BARRANQUILLA': 4,
        'CARTAGENA': 5,
        'BUCARAMANGA': 6,
        'PEREIRA': 7,
        'MANIZALES': 8,
        'Pasto': 9,
        'Ibague': 10,
    }
    return ciudades_map.get(nombre_ciudad.upper().replace(' ', '').replace(',', '').replace('.', ''), 1)
