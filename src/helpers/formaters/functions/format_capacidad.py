from datetime import datetime
from decimal import Decimal
from pathlib import Path

from ..classes.inventario_schema import Capacidad


def format_capacidad() -> list[Capacidad]:
    capacidades_data = (
        (
            Decimal("1"),
            "GB",
            "Capacidad mínima de RAM. Insuficiente para sistemas operativos modernos, solo apta para equipos legacy con tareas muy básicas.",
        ),
        (
            Decimal("2"),
            "GB",
            "Capacidad baja de RAM. Mínimo para Windows 10 básico, pero con limitaciones severas en multitarea. Tecnología en retiro.",
        ),
        (
            Decimal("4"),
            "GB",
            "Capacidad estándar mínima actual para ofimática básica. Adecuada para usuarios administrativos con pocas aplicaciones simultáneas.",
        ),
        (
            Decimal("8"),
            "GB",
            "Capacidad estándar corporativa actual. Suficiente para la mayoría de usuarios administrativos, navegación web y suite ofimática completa.",
        ),
        (
            Decimal("16"),
            "GB",
            "Capacidad recomendada para usuarios avanzados. Ideal para analistas, supervisores y profesionales con múltiples aplicaciones y pestañas abiertas.",
        ),
        (
            Decimal("32"),
            "GB",
            "Capacidad alta para estaciones de trabajo. Recomendada para diseñadores, desarrolladores, analistas de datos y usuarios de aplicaciones demandantes.",
        ),
        (
            Decimal("64"),
            "GB",
            "Capacidad muy alta para trabajo especializado. Destinada a edición de video, modelado 3D, virtualización y análisis de grandes volúmenes de datos.",
        ),
        (
            Decimal("128"),
            "GB",
            "Capacidad extrema para servidores y estaciones de trabajo especializadas. Usada en entornos de bases de datos, rendering y computación científica.",
        ),
        (
            Decimal("60"),
            "GB",
            "Capacidad típica de SSD de primera generación o discos mecánicos muy antiguos. Suficiente solo para sistema operativo básico. Hardware obsoleto.",
        ),
        (
            Decimal("80"),
            "GB",
            "Capacidad común en discos duros mecánicos de la era IDE/SATA temprana. Apto únicamente para sistemas operativos básicos. Considerado obsoleto.",
        ),
        (
            Decimal("120"),
            "GB",
            "Capacidad estándar de SSD de entrada. Ideal para equipos administrativos con uso básico de ofimática, navegación web y correo electrónico.",
        ),
        (
            Decimal("160"),
            "GB",
            "Capacidad típica de discos mecánicos antiguos. Limitado para uso moderno, recomendado solo como unidad secundaria o reemplazo temporal.",
        ),
        (
            Decimal("240"),
            "GB",
            "Capacidad intermedia de SSD SATA. Equilibrio entre costo y espacio, ideal para usuarios de oficina con documentos y aplicaciones.",
        ),
        (
            Decimal("250"),
            "GB",
            "Capacidad estándar en SSD SATA y M.2 de gama media. Suficiente para sistema operativo, suite ofimática y archivos de trabajo moderados.",
        ),
        (
            Decimal("256"),
            "GB",
            "Capacidad común en SSD M.2 NVMe de entrada. Buen rendimiento para usuarios administrativos y equipos de productividad estándar.",
        ),
        (
            Decimal("320"),
            "GB",
            "Capacidad típica de discos mecánicos de gama media. Apto para almacenamiento de documentos, respaldos y archivos multimedia básicos.",
        ),
        (
            Decimal("480"),
            "GB",
            "Capacidad alta en SSD SATA. Recomendado para usuarios que requieren buen rendimiento y espacio para aplicaciones y documentos.",
        ),
        (
            Decimal("500"),
            "GB",
            "Capacidad estándar en SSD M.2 NVMe de gama media y discos mecánicos. Versátil para la mayoría de usuarios corporativos.",
        ),
        (
            Decimal("512"),
            "GB",
            "Capacidad común en SSD M.2 NVMe. Excelente balance entre velocidad y espacio, ideal para profesionales y analistas.",
        ),
        (
            Decimal("1"),
            "TB",
            "Capacidad alta disponible en SSD SATA, M.2 NVMe y discos mecánicos. Ideal para estaciones de trabajo, servidores y edición.",
        ),
        (
            Decimal("1.5"),
            "TB",
            "Capacidad intermedia en discos mecánicos de alto rendimiento. Usado comúnmente en servidores de almacenamiento y respaldos corporativos.",
        ),
        (
            Decimal("2"),
            "TB",
            "Capacidad elevada en SSD M.2 NVMe de gama alta y discos mecánicos. Recomendado para diseñadores, analistas de datos y servidores.",
        ),
        (
            Decimal("3"),
            "TB",
            "Capacidad típica de discos mecánicos de alto rendimiento. Ideal para almacenamiento masivo, servidores NAS y respaldos empresariales.",
        ),
        (
            Decimal("4"),
            "TB",
            "Capacidad alta en SSD NVMe de gama alta y discos mecánicos. Usado en estaciones de trabajo especializadas y edición de video.",
        ),
        (
            Decimal("6"),
            "TB",
            "Capacidad muy alta en discos mecánicos empresariales. Destinado a servidores de almacenamiento, NAS corporativos y centros de datos.",
        ),
        (
            Decimal("8"),
            "TB",
            "Capacidad extrema en discos mecánicos empresariales. Uso exclusivo en servidores de respaldo, archivos históricos y centros de datos.",
        ),
        (
            Decimal("10"),
            "TB",
            "Capacidad máxima común en discos empresariales. Destinado a servidores corporativos, centros de datos y almacenamiento masivo empresarial.",
        ),
    )
    capacidades = [
        Capacidad(
            id=cont,
            valor=valor,
            unidad=unidad,
            descripcion=descripcion,
            created_at=datetime.now(),
        )
        for cont, (valor, unidad, descripcion)
        in enumerate(capacidades_data, start=1)
    ]

    path = Path(__file__).resolve()
    path_nuevo = path.parent.parent / "changes" / "Capacidad.csv"
    Capacidad.write_content(path=path_nuevo, lista_objetos=capacidades)
    return capacidades