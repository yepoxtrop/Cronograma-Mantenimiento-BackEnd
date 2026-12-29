from datetime import datetime
from pathlib import Path

from ..classes.rh_schema import Empresa


def format_empresa(lista_ciudades: list = None) -> list[Empresa]:
    """
    Crea los registros de empresa con datos específicos.

    Recibe la lista de ciudades (generada por format_ciudad.py) para buscar
    el Id de Bogota y asignarlo a cada empresa.

    
    """
    import unicodedata

    def normalizar_nombre(nombre: str) -> str:
        """Normaliza nombre de ciudad para comparacion."""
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
            nombre_ciudad = getattr(ciudad, 'NombreCiudad', '')
            id_ciudad = getattr(ciudad, 'Id', None)
            if nombre_ciudad and id_ciudad:
                ciudades_map[normalizar_nombre(nombre_ciudad)] = id_ciudad

    def obtener_id_ciudad(nombre_ciudad: str) -> int:
        """Retorna el Id de ciudad basado en el mapa, o 1 (Medellin) como fallback.
        Hace busqueda por inicio de cadena para manejar nombres como 'BOGOTA, D.C.'."""
        if not nombre_ciudad:
            return 1
        clave = normalizar_nombre(nombre_ciudad)
        # Busqueda exacta primero
        if clave in ciudades_map:
            return ciudades_map[clave]
        # Busqueda por inicio de cadena (ej. 'BOGOTA' encuentra 'BOGOTADC')
        for nombre_normalizado, id_ciudad in ciudades_map.items():
            if nombre_normalizado.startswith(clave):
                return id_ciudad
        return 1  # Fallback: ciudad 1 (Medellin)

    id_ciudad_bogota = obtener_id_ciudad("Bogota")

    empresas = [
        Empresa(
            Id=1,
            RazonSocial="ACS - ACIEL SOLUCIONES INTEGRALES S.A.S.".title(),
            NIT="900.160.063-4",
            IdCiudad=id_ciudad_bogota,
            Direccion="Calle 85 A # 28 C - 11",
            Telefono="6012687585",
            PeriodoPago="Mensual",
            CreadoEn=datetime.now(),
            ActualizadoEn=None,
        ),
        Empresa(
            Id=2,
            RazonSocial="Resolutivo S.A.S.",
            NIT="900.160.063-4",
            IdCiudad=id_ciudad_bogota,
            Direccion="Calle 85 A # 28 C - 11",
            Telefono="6012687587",
            PeriodoPago="Mensual",
            CreadoEn=datetime.now(),
            ActualizadoEn=None,
        ),
        Empresa(
            Id=3,
            RazonSocial="Multitasking S.A.S.",
            NIT="901.705.920-7",
            IdCiudad=id_ciudad_bogota,
            Direccion="Calle 85 A 28 C 11",
            Telefono="6012687586",
            PeriodoPago="Mensual",
            CreadoEn=datetime.now(),
            ActualizadoEn=None,
        ),
    ]

    path = Path(__file__).resolve()
    path_nuevo = path.parent.parent / 'changes' / 'Empresa.csv'
    Empresa.write_content(
        path=str(path_nuevo),
        lista_objetos=empresas
    )

    return empresas
