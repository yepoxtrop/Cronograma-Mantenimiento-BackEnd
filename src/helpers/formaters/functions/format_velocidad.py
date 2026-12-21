from datetime import datetime
from decimal import Decimal
from pathlib import Path

from ..classes.inventario_schema import Velocidad


def format_velocidad() -> list[Velocidad]:
    velocidades_data = (
        (
            "USB 2.0",
            Decimal("480"),
            "Mbps",
            "bus",
            "Interfaz USB 2.0 de 480 Mbps; presente en periféricos y equipos de generaciones anteriores.",
        ),
        (
            "USB 3.0 Gen1",
            Decimal("5"),
            "Gbps",
            "bus",
            "Interfaz USB 3.0 Gen1 de 5 Gbps; también comercializada como USB 3.1 Gen1.",
        ),
        (
            "USB 3.2 Gen2",
            Decimal("10"),
            "Gbps",
            "bus",
            "Interfaz USB 3.2 Gen2 de 10 Gbps; orientada a almacenamiento externo de alto rendimiento.",
        ),
        (
            "100 Mbps",
            Decimal("100"),
            "Mbps",
            "red",
            "Velocidad de red Fast Ethernet; estándar en equipos y switches de generaciones anteriores.",
        ),
        (
            "1 Gbps",
            Decimal("1"),
            "Gbps",
            "red",
            "Velocidad de red Gigabit Ethernet; estándar corporativo para LAN cableada.",
        ),
        (
            "2.5 Gbps",
            Decimal("2.5"),
            "Gbps",
            "red",
            "Velocidad de red 2.5G Ethernet; utilizada en switches y tarjetas de red de gama alta.",
        ),
        (
            "10 Gbps",
            Decimal("10"),
            "Gbps",
            "red",
            "Velocidad de red 10G Ethernet; destinada a servidores y enlaces troncales.",
        ),
        (
            "DDR4-2133",
            Decimal("2133"),
            "MT/s",
            "memoria",
            "Memoria DDR4 a 2133 MT/s; velocidad de entrada de la generación DDR4.",
        ),
        (
            "DDR4-3200",
            Decimal("3200"),
            "MT/s",
            "memoria",
            "Memoria DDR4 a 3200 MT/s; velocidad estándar en equipos corporativos modernos.",
        ),
        (
            "PCIe 3.0 x16",
            Decimal("16"),
            "Gbps",
            "bus",
            "Interfaz PCI Express 3.0 x16; utilizada por tarjetas gráficas y controladoras de alto rendimiento.",
        ),
        (
            "HDMI 2.0",
            Decimal("18"),
            "Gbps",
            "video",
            "Interfaz HDMI 2.0 con hasta 18 Gbps; soporta video 4K a 60 Hz.",
        ),
        (
            "DisplayPort 1.4",
            Decimal("32.4"),
            "Gbps",
            "video",
            "Interfaz DisplayPort 1.4 con hasta 32.4 Gbps; soporta video 4K y 8K de alta frecuencia.",
        ),
        (
            "1.5Gbps",
            Decimal("1.5"),
            "Gbps",
            "almacenamiento",
            "Velocidad de interfaz SATA 1.0 (SATA 150). Tecnología obsoleta de primera generación, presente en discos duros muy antiguos (anteriores a 2003).",
        ),
        (
            "3Gbps",
            Decimal("3"),
            "Gbps",
            "almacenamiento",
            "Velocidad de interfaz SATA 2.0 (SATA 300). Estándar de discos mecánicos de 2003-2009, aún funcional pero con limitaciones de rendimiento.",
        ),
        (
            "6Gbps",
            Decimal("6"),
            "Gbps",
            "almacenamiento",
            "Velocidad de interfaz SATA 3.0 (SATA 600). Estándar actual para SSD SATA y discos mecánicos modernos. Máximo rendimiento de la interfaz SATA.",
        ),
        (
            "PCIe3",
            Decimal("3"),
            "PCIe",
            "bus",
            "Velocidad de interfaz NVMe sobre PCIe 3.0. Ofrece hasta 4 GB/s de ancho de banda, estándar en SSD M.2 de gama media-alta de 2015-2020.",
        ),
        (
            "6400MHz",
            Decimal("6400"),
            "MHz",
            "memoria",
            "Velocidad máxima común de DDR5. Tecnología de última generación para estaciones especializadas y servidores.",
        ),
        (
            "S/D",
            None,
            None,
            None,
            "Velocidad no identificada o no especificada en el inventario. Pendiente de verificación mediante herramientas de diagnóstico.",
        ),
    )
    velocidades = [
        Velocidad(
            id=cont,
            nombre=nombre,
            valor_estandar=valor_estandar,
            unidad=unidad,
            categoria=categoria,
            observacion=observacion,
            created_at=datetime.now(),
        )
        for cont, (nombre, valor_estandar, unidad, categoria, observacion)
        in enumerate(velocidades_data, start=1)
    ]

    path = Path(__file__).resolve()
    path_nuevo = path.parent.parent / "changes" / "Velocidad.csv"
    Velocidad.write_content(path=path_nuevo, lista_objetos=velocidades)
    return velocidades