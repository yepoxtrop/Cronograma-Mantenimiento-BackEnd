import csv
from datetime import datetime
from pathlib import Path

from ..classes.rh_schema import PersonaContacto


def format_persona_contacto(path_terceros: str, lista_ciudades: list = None) -> list[PersonaContacto]:
    """
    Formatea el archivo de terceros a lista de PersonaContacto.
    Incluye mapeo de IdCiudad basado en la lista de ciudades generada por
    format_ciudad.py (fuente: divipola.xls del DANE).
    """
    # Construir mapa de ciudades en memoria: nombre_normalizado -> id_ciudad
    ciudades_map = {}

    if lista_ciudades:
        import unicodedata

        def normalizar_nombre(nombre: str) -> str:
            """Normaliza nombre de ciudad para comparación: quita tildes, mayúsculas, sin espacios/comas."""
            nombre = nombre.upper().strip()
            nombre = ''.join(
                c for c in unicodedata.normalize('NFD', nombre)
                if unicodedata.category(c) != 'Mn'
            )
            nombre = nombre.replace(',', '').replace('.', '').replace(' ', '')
            return nombre

        for ciudad in lista_ciudades:
            nombre_ciudad = getattr(ciudad, 'NombreCiudad', '')
            id_ciudad = getattr(ciudad, 'Id', None)
            if nombre_ciudad and id_ciudad:
                ciudades_map[normalizar_nombre(nombre_ciudad)] = id_ciudad

    def normalizar_ciudad(nombre: str) -> str:
        """Normaliza nombre de ciudad para comparación con el mapa."""
        if not nombre:
            return ""
        nombre = nombre.upper().strip()
        nombre = ''.join(
            c for c in unicodedata.normalize('NFD', nombre)
            if unicodedata.category(c) != 'Mn'
        )
        nombre = nombre.replace(',', '').replace('.', '').replace(' ', '')
        return nombre

    def obtener_id_ciudad(nombre_ciudad: str) -> int:
        """Retorna el Id de ciudad basado en el mapa, o 1 (Medellín) como fallback."""
        if not nombre_ciudad:
            return 1
        clave = normalizar_ciudad(nombre_ciudad)
        return ciudades_map.get(clave, 1)  # Fallback: ciudad 1 (Medellín)

    def val_fecha(fecha: str | None) -> datetime | None:
        """Convierte string de fecha a objeto datetime."""
        if not fecha or not fecha.strip():
            return None
        fecha = fecha.strip()
        try:
            if '-' in fecha:
                partes = fecha.split('-')
                return datetime(int(partes[0]), int(partes[1]), int(partes[2]))
            elif '/' in fecha:
                partes = fecha.split('/')
                return datetime(int(partes[2]), int(partes[1]), int(partes[0]))
            else:
                return datetime.strptime(fecha, '%Y-%m-%d %H:%M:%S')
        except (ValueError, IndexError):
            return None

    def format_celular(celular: str) -> list[str] | None:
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

    def format_telefono(telefono: str) -> list[str] | None:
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

    list_personas: list[PersonaContacto] = []

    # Open file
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
                format_celular(celular_raw),
                format_telefono(telefono_raw)
            )
            celular_valor = numeros[0] if numeros[0] else ''
            telefono_fijo_valor = numeros[1]

            id_ciudad = obtener_id_ciudad(ciudad_nombre)

            list_personas.append(PersonaContacto(
                Id=cont,
                IdPersona=id_persona,
                CorreoPersonal=correo_personal,
                TelefonoFijo=telefono_fijo_valor,
                Celular=celular_valor,
                Direccion=direccion,
                IdCiudad=id_ciudad,
                CodigoPostal=None,
                CreadoEn=fecha_creacion,
                ActualizadoEn=None,
            ))

    # Eliminar duplicados por IdPersona (mantenemos el primero)
    personas_vistas = set()
    list_personas_unicas = []
    for p in list_personas:
        if p.IdPersona not in personas_vistas:
            personas_vistas.add(p.IdPersona)
            list_personas_unicas.append(p)

    path = Path(__file__).resolve()
    path_nuevo = path.parent.parent / 'changes' / 'PersonaContacto.csv'
    PersonaContacto.write_content(
        path=str(path_nuevo),
        lista_objetos=list_personas_unicas
    )

    return list_personas_unicas
