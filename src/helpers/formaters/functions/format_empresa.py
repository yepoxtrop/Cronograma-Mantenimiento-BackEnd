from datetime import datetime
from pathlib import Path
import csv


def format_empresa(lista_ciudades: list = None) -> list:
    """
    Crea los registros de empresa con datos específicos.
    
    Recibe la lista de ciudades (generada por format_ciudad.py) para buscar
    el Id de Bogotá y asignarlo a cada empresa.
    
    Retorna lista de diccionarios y escribe cambios/Empresa.csv.
    """
    import unicodedata

    def normalizar_nombre(nombre: str) -> str:
        """Normaliza nombre de ciudad para comparación."""
        nombre = nombre.upper().strip()
        nombre = ''.join(
            c for c in unicodedata.normalize('NFD', nombre)
            if unicodedata.category(c) != 'Mn'
        )
        nombre = nombre.replace(',', '').replace('.', '').replace(' ', '')
        return nombre

    # Construir mapa de ciudades: nombre_normalizado -> id_ciudad
    ciudades_map = {}
    if lista_ciudades:
        for ciudad in lista_ciudades:
            # Soporta tanto objetos de clase como diccionarios
            if hasattr(ciudad, 'NombreCiudad'):
                nombre_ciudad = ciudad.NombreCiudad
                id_ciudad = ciudad.Id
            elif isinstance(ciudad, dict):
                nombre_ciudad = ciudad.get("NombreCiudad", "")
                id_ciudad = ciudad.get("Id", None)
            else:
                continue
            if nombre_ciudad and id_ciudad:
                ciudades_map[normalizar_nombre(nombre_ciudad)] = id_ciudad

    def obtener_id_ciudad(nombre_ciudad: str) -> int:
        """Retorna el Id de ciudad basado en el mapa, o 1 (Medellin) como fallback."""
        if not nombre_ciudad:
            return 1
        clave = normalizar_nombre(nombre_ciudad)
        if clave in ciudades_map:
            return ciudades_map[clave]
        for nombre_normalizado, id_ciudad in ciudades_map.items():
            if nombre_normalizado.startswith(clave):
                return id_ciudad
        return 1  # Fallback: ciudad 1 (Medellin)

    id_ciudad_bogota = obtener_id_ciudad("Bogota")

    empresas = [
        {
            "Id": 1,
            "RazonSocial": "ACS - ACIEL SOLUCIONES INTEGRALES S.A.S.",
            "NIT": "900.160.063-4",
            "IdCiudad": id_ciudad_bogota,
            "Direccion": "Calle 85 A # 28 C - 11",
            "Telefono": "6012687585",
            "PeriodoPago": "Mensual",
            "CreadoEn": datetime.now(),
            "ActualizadoEn": None,
        },
        {
            "Id": 2,
            "RazonSocial": "Resolutivo S.A.S.",
            "NIT": "900.160.063-4",
            "IdCiudad": id_ciudad_bogota,
            "Direccion": "Calle 85 A # 28 C - 11",
            "Telefono": "6012687587",
            "PeriodoPago": "Mensual",
            "CreadoEn": datetime.now(),
            "ActualizadoEn": None,
        },
        {
            "Id": 3,
            "RazonSocial": "Multitasking S.A.S.",
            "NIT": "901.705.920-7",
            "IdCiudad": id_ciudad_bogota,
            "Direccion": "Calle 85 A 28 C 11",
            "Telefono": "6012687586",
            "PeriodoPago": "Mensual",
            "CreadoEn": datetime.now(),
            "ActualizadoEn": None,
        },
    ]

    path = Path(__file__).resolve()
    path_nuevo = path.parent.parent / 'changes' / 'Empresa.csv'
    with open(path_nuevo, "w", encoding="utf-8", newline="") as libro:
        if empresas:
            escritor = csv.DictWriter(libro, fieldnames=list(empresas[0].keys()), lineterminator="\n")
            escritor.writeheader()
            escritor.writerows(empresas)

    return empresas
