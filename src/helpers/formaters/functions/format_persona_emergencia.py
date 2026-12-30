from datetime import datetime
from pathlib import Path
import csv


def format_persona_emergencia(path_terceros: str) -> list:
    """
    Crea los registros de contacto de emergencia con datos hardcodeados.
    
    Recibe la ruta del archivo de terceros.
    
    Retorna lista de diccionarios y escribe cambios/PersonaEmergencia.csv.
    """
    list_personas_emergencia: list = []

    with open(path_terceros, 'r', encoding='utf-8') as file:
        reader = csv.reader(file, delimiter=',')
        for cont, row in enumerate(reader, start=1):
            if not row or not row[0].strip():
                continue

            id_persona = int(row[0]) if row[0].strip() else cont
            telefono_raw = row[12] if len(row) > 12 else ''

            telefono_formateado = formatear_telefono_emergencia(telefono_raw)

            list_personas_emergencia.append({
                "Id": cont,
                "IdPersona": id_persona,
                "NombreContacto": "Fulano",
                "Parentesco": "Indefinido",
                "Telefono": telefono_formateado,
                "Direccion": None,
                "IdEstado": 1,
                "CreadoEn": datetime.now(),
                "ActualizadoEn": None,
            })

    path = Path(__file__).resolve()
    path_nuevo = path.parent.parent / 'changes' / 'PersonaEmergencia.csv'
    with open(path_nuevo, "w", encoding="utf-8", newline="") as libro:
        if list_personas_emergencia:
            escritor = csv.DictWriter(libro, fieldnames=list(list_personas_emergencia[0].keys()), lineterminator="\n")
            escritor.writeheader()
            escritor.writerows(list_personas_emergencia)

    return list_personas_emergencia


def formatear_telefono_emergencia(telefono: str) -> str | None:
    """
    Formatea el teléfono de emergencia según reglas específicas.
    """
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
