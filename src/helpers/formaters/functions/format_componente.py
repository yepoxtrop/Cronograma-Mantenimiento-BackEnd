from datetime import datetime
from pathlib import Path

from ..classes.inventario_schema import Componente


def format_componente(list_marcas: list, list_tipos_componente: list, list_velocidades: list, list_capacidades: list) -> list:
    """
    Crea los registros de componentes.

    Recibe las listas de marcas, tipos de componente, velocidades y capacidades
    ya generadas por sus respectivos formaters.

    Retorna la lista de objetos Componente y escribe el archivo Cambio.csv.
    """
    # Datos de componentes hardcodeados
    componentes_data = [
        # (nombre, tipo_componente_nombre, marca_nombre, velocidad_nombre, capacidad_nombre, observacion)
        ("Memoria RAM 8GB DDR4", "Memoria", None, None, "8GB", "Memoria RAM DDR4 8GB"),
        ("Memoria RAM 16GB DDR4", "Memoria", None, None, "16GB", "Memoria RAM DDR4 16GB"),
        ("Disco SSD 256GB", "Almacenamiento", None, None, "256GB", "Disco SSD 256GB SATA III"),
        ("Disco SSD 512GB", "Almacenamiento", None, None, "512GB", "Disco SSD 512GB NVMe"),
        ("Disco HDD 1TB", "Almacenamiento", None, None, "1TB", "Disco HDD 1TB SATA III"),
        ("Teclado USB", "Teclado", None, None, None, "Teclado USB estándar"),
        ("Mouse USB", "Mouse", None, None, None, "Mouse USB óptico"),
        ("Monitor 24 pulgadas", "Monitor", None, None, None, "Monitor LED 24 pulgadas Full HD"),
        ("Impresora Multifuncional", "Impresora", None, None, None, "Impresora multifuncional láser"),
        ("UPS 650VA", "UPS", None, None, None, "UPS 650VA con regulador de voltaje"),
        ("Router WiFi", "Router", None, None, None, "Router WiFi doble banda"),
        ("Switch 24 puertos", "Switch", None, None, None, "Switch gestionable 24 puertos Gigabit"),
        ("Pantalla Proyector", "Proyector", None, None, None, "Proyector LED 3000 lúmenes"),
        ("Cámara Web", "Cámara Web", None, None, None, "Cámara web Full HD 1080p"),
        ("Auriculares", "Auriculares", None, None, None, "Auriculares con micrófono"),
    ]

    # Índices de catálogos por nombre para hacer match
    marcas_por_nombre = {m.marca_activo.upper(): m.id for m in list_marcas} if list_marcas else {}
    tipos_por_nombre = {t.nombre.upper(): t.id for t in list_tipos_componente} if list_tipos_componente else {}
    velocidades_por_nombre = {v.nombre.upper(): v.id for v in list_velocidades} if list_velocidades else {}
    capacidades_por_nombre = {str(c.valor).upper(): c.id for c in list_capacidades} if list_capacidades else {}

    objetos: list = []
    contador = 1

    for nombre_componente, tipo_nombre, marca_nombre, velocidad_nombre, capacidad_nombre, observacion in componentes_data:
        marca_id = None
        if marca_nombre and marcas_por_nombre:
            marca_id = marcas_por_nombre.get(marca_nombre.upper())

        velocidad_id = None
        if velocidad_nombre and velocidades_por_nombre:
            velocidad_id = velocidades_por_nombre.get(velocidad_nombre.upper())

        capacidad_id = None
        if capacidad_nombre and capacidades_por_nombre:
            capacidad_id = capacidades_por_nombre.get(capacidad_nombre.upper())

        tipo_componente_id = None
        if tipos_por_nombre:
            tipo_componente_id = tipos_por_nombre.get(tipo_nombre.upper())

        objetos.append(
            Componente(
                id=contador,
                tipo_componente_id=tipo_componente_id,
                nombre=nombre_componente,
                marca_id=marca_id,
                modelo=None,
                velocidad_id=velocidad_id,
                capacidad_id=capacidad_id,
                observacion=observacion,
                CreadoEn=datetime.now(),
                CreadoPor=None,
                ActualizadoEn=None,
                ActualizadoPor=None,
                EliminadoEn=None,
                EliminadoPor=None,
                IpOrigen=None,
                AgenteUsuario=None,
            )
        )
        contador += 1

    path = Path(__file__).resolve()
    path_nuevo = path.parent.parent / "changes" / "Componente.csv"
    Componente.write_content(
        path=str(path_nuevo),
        lista_objetos=objetos
    )

    return objetos
