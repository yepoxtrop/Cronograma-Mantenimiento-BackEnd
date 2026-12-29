import csv
from datetime import datetime
from pathlib import Path

from ..classes.rh_schema import PersonaEmergencia


def format_persona_emergencia(path_terceros: str) -> list[PersonaEmergencia]:
    """
    Formatea contactos de emergencia por cada persona.
    
    Para cada persona en terceros.csv crea un registro con:
      - IdPersona: del campo row[0]
      - NombreContacto: "Fulano"
      - Parentesco: "Indefinido"
      - Telefono: del campo row[12], formateado según reglas específicas
      - Direccion: None
      - IdEstado: 1
    
    Recibe la ruta del CSV de terceros (no usa archivos generados).
    """
    list_personas_emergencia: list[PersonaEmergencia] = []

    with open(path_terceros, 'r', encoding='utf-8') as file:
        reader = csv.reader(file, delimiter=',')
        for cont, row in enumerate(reader, start=1):
            if not row or not row[0].strip():
                continue

            id_persona = int(row[0]) if row[0].strip() else cont
            telefono_raw = row[12] if len(row) > 12 else ''

            telefono_formateado = format_telefono_emergencia(telefono_raw)

            list_personas_emergencia.append(
                PersonaEmergencia(
                    Id=cont,
                    IdPersona=id_persona,
                    NombreContacto="Fulano",
                    Parentesco="Indefinido",
                    Telefono=telefono_formateado,
                    Direccion=None,
                    IdEstado=1,
                    CreadoEn=datetime.now(),
                    ActualizadoEn=None,
                )
            )

    path = Path(__file__).resolve()
    path_nuevo = path.parent.parent / 'changes' / 'PersonaEmergencia.csv'
    PersonaEmergencia.write_content(
        path=str(path_nuevo),
        lista_objetos=list_personas_emergencia
    )

    return list_personas_emergencia


def format_telefono_emergencia(telefono: str) -> str | None:
    """
    Formatea el teléfono de emergencia según reglas específicas:
    
    Reglas de exclusión (retorna None):
      - NULL, "", "No registra", "NO", "No tiene", "no", "0", "000000",
        "5,73207E+11", "SIN DEFINIR", "NO REGISTRA", "NO REPORTA",
        "N0'", "No tiene"
    
    Reglas de formateo (retorna solo el número principal):
      - Quitar espacios, guiones
      - Si tiene texto después del número (ej. "Hermano Vladimir Caro"), tomar solo el número
      - Si tiene formato "numero - texto", tomar el número
      - Si tiene formato "numero - numero", tomar el último número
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

    # Detectar notación científica (ej. 5,73207E+11)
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
        # Si hay una parte que es claramente texto (no numérica), descartarla
        partes_numericas = [p for p in partes if p.isdigit()]
        if partes_numericas:
            # Tomar el número más largo como principal
            telefono_formateado = max(partes_numericas, key=len)
        else:
            return None
    else:
        # Sin guiones: quitar todo lo que no sea dígito al principio
        # Tomar solo los dígitos iniciales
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
