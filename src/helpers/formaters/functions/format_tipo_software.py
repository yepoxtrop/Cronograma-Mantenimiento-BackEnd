from datetime import datetime
from pathlib import Path

from ..classes.inventario_schema import TipoSoftware


def format_tipo_software() -> list[TipoSoftware]:
    data = (
        (
            "SISTEMA OPERATIVO",
            (
                "Software base que gestiona el hardware y permite la ejecución de "
                "aplicaciones (ej: Windows, Linux, macOS)."
            ),
        ),
        (
            "NAVEGADOR WEB",
            (
                "Aplicación para acceder, navegar e interactuar con sitios y servicios de "
                "Internet (ej: Google Chrome, Firefox, Edge, Brave)."
            ),
        ),
        (
            "SUITE OFIMATICA",
            (
                "Conjunto integrado de herramientas para productividad, documentos, hojas de "
                "cálculo y presentaciones (ej: Microsoft Office, LibreOffice, WPS Office)."
            ),
        ),
        (
            "LECTOR EDITOR PDF",
            (
                "Software para visualizar, editar, firmar o convertir documentos en formato "
                "PDF (ej: Adobe Acrobat, Nitro PDF, Foxit Reader)."
            ),
        ),
        (
            "COMPRESION ARCHIVOS",
            (
                "Herramientas para comprimir, descomprimir y gestionar archivos empaquetados "
                "(ej: WinRAR, 7-Zip, WinZip)."
            ),
        ),
        (
            "SEGURIDAD ANTIVIRUS",
            (
                "Software de protección contra malware, virus, ransomware y amenazas "
                "cibernéticas (ej: Malwarebytes, Kaspersky, ESET, Windows Defender)."
            ),
        ),
        (
            "FIREWALL",
            (
                "Software de control y filtrado de tráfico de red para proteger equipos y "
                "sistemas (ej: ZoneAlarm, Comodo Firewall)."
            ),
        ),
        (
            "ACCESO REMOTO",
            (
                "Aplicaciones para conectarse y controlar equipos o servidores de forma "
                "remota (ej: VNC, TeamViewer, AnyDesk, Remote Desktop)."
            ),
        ),
        (
            "RUNTIME AMBIENTE_EJECUCION",
            (
                "Plataformas y librerías necesarias para ejecutar aplicaciones desarrolladas "
                "en lenguajes específicos (ej: Java, .NET Framework, Visual C++ "
                "Redistributable)."
            ),
        ),
        (
            "PLUGIN EXTENSION",
            (
                "Complementos que agregan funcionalidades a navegadores u otras aplicaciones "
                "(ej: Flash Player, Adobe Reader Plugin)."
            ),
        ),
        (
            "BASE DATOS",
            (
                "Sistemas gestores de bases de datos para almacenar y consultar información "
                "estructurada (ej: SQL Server, MySQL, PostgreSQL, Oracle, MongoDB)."
            ),
        ),
        (
            "IDE DESARROLLO",
            (
                "Entornos integrados de desarrollo para programación y creación de software "
                "(ej: Visual Studio, Eclipse, IntelliJ, NetBeans)."
            ),
        ),
        (
            "DISENO GRAFICO",
            (
                "Software especializado en edición de imágenes, ilustración y diseño visual "
                "(ej: Photoshop, CorelDRAW, Illustrator, GIMP)."
            ),
        ),
        (
            "CAD INGENIERIA",
            (
                "Herramientas de diseño asistido por computadora para ingeniería, "
                "arquitectura y modelado 3D (ej: AutoCAD, Revit, SolidWorks)."
            ),
        ),
        (
            "COMUNICACION VIDEOCONFERENCIA",
            (
                "Aplicaciones para comunicación en tiempo real, llamadas y videoconferencias "
                "(ej: Zoom, Microsoft Teams, Slack, Skype)."
            ),
        ),
        (
            "CORREO ELECTRONICO",
            (
                "Clientes de correo electrónico para gestión de mensajes y agendas (ej: "
                "Outlook, Thunderbird, Mozilla Mail)."
            ),
        ),
        (
            "CONTABILIDAD ERP",
            (
                "Software de gestión empresarial, contable, facturación o planificación de "
                "recursos (ej: SAP, Siigo, World Office, Alegra)."
            ),
        ),
        (
            "BACKUP COPIAS SEGURIDAD",
            (
                "Herramientas para realizar respaldos automáticos y recuperación de "
                "información (ej: Acronis, Veeam, Cobian Backup)."
            ),
        ),
        (
            "VIRTUALIZACION",
            (
                "Software para crear y gestionar máquinas virtuales y entornos aislados (ej: "
                "VMware, VirtualBox, Hyper-V, Parallels)."
            ),
        ),
        (
            "CONTROLADORES DRIVERS",
            (
                "Software que permite al sistema operativo comunicarse con dispositivos de "
                "hardware específicos (ej: drivers de impresoras, tarjetas de video, "
                "periféricos)."
            ),
        ),
        (
            "HERRAMIENTAS SISTEMA",
            (
                "Utilidades para diagnóstico, optimización, limpieza y mantenimiento del "
                "sistema operativo (ej: CCleaner, Defraggler, HWMonitor)."
            ),
        ),
        (
            "REPRODUCTOR MULTIMEDIA",
            (
                "Software para reproducir audio, video y otros formatos multimedia (ej: VLC, "
                "Windows Media Player, KMPlayer)."
            ),
        ),
        (
            "GESTION DOCUMENTAL",
            (
                "Aplicaciones para organizar, clasificar y almacenar documentos digitales "
                "(ej: SharePoint, DocuWare, M-Files)."
            ),
        ),
        (
            "NUBE ALMACENAMIENTO",
            (
                "Software cliente de servicios de almacenamiento y sincronización en la nube "
                "(ej: OneDrive, Google Drive, Dropbox)."
            ),
        ),
        (
            "MENSAJERIA INSTANTANEA",
            (
                "Aplicaciones de mensajería y chat corporativo o personal (ej: WhatsApp "
                "Desktop, Telegram, Slack)."
            ),
        ),
        (
            "ANALISIS DATOS BI",
            (
                "Herramientas para análisis de datos, reportes e inteligencia de negocios "
                "(ej: Power BI, Tableau, Excel avanzado)."
            ),
        ),
        (
            "EDITOR CODIGO",
            (
                "Editores de texto avanzados para programación y edición de archivos de "
                "configuración (ej: VS Code, Notepad++, Sublime Text)."
            ),
        ),
        (
            "CONTROL VERSIONES",
            (
                "Software para gestionar versiones de código fuente y trabajo colaborativo "
                "(ej: Git, SVN, GitHub Desktop)."
            ),
        ),
        (
            "TERMINAL SSH",
            (
                "Clientes para conexión segura a servidores mediante protocolos SSH o Telnet "
                "(ej: PuTTY, MobaXterm, WinSCP)."
            ),
        ),
        (
            "SOFTWARE ESPECIALIZADO",
            (
                "Aplicaciones específicas para un sector o proceso particular no "
                "clasificables en otras categorías (ej: software médico, legal, bancario)."
            ),
        ),
        (
            "SIN DEFINIR",
            (
                "Software cuya categoría aún no ha sido identificada o clasificada dentro del "
                "inventario."
            ),
        ),
    )
    objetos = [
        TipoSoftware(
            id=cont,
            nombre=nombre,
            observacion=observacion,
            created_at=datetime.now(),
        )
        for cont, (nombre, observacion) in enumerate(data, start=1)
    ]

    path = Path(__file__).resolve()
    path_nuevo = path.parent.parent / "changes" / "TipoSoftware.csv"
    TipoSoftware.write_content(path=path_nuevo, lista_objetos=objetos)
    return objetos
