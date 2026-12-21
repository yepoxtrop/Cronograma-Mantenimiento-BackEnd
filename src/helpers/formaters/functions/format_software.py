from datetime import datetime
from pathlib import Path

from ..classes.inventario_schema import Software, TipoSoftware


def format_software(list_tipo_software: list[TipoSoftware]) -> list[Software]:
    software_data = (
        (
            "SISTEMA OPERATIVO",
            "Linux Mint",
            None,
            None,
            (
                "Distribución de Linux basada en Ubuntu, orientada a escritorio con interfaz "
                "amigable y multimedia."
            ),
        ),
        (
            "SISTEMA OPERATIVO",
            "Debian",
            None,
            None,
            (
                "Distribución de Linux estable, robusta y de código abierto, base de muchas "
                "otras distribuciones como Ubuntu."
            ),
        ),
        (
            "SISTEMA OPERATIVO",
            "Windows 10",
            None,
            None,
            (
                "Sistema operativo de Microsoft con interfaz moderna, soporte prolongado y "
                "amplia compatibilidad de software."
            ),
        ),
        (
            "SISTEMA OPERATIVO",
            "Windows 11",
            None,
            None,
            (
                "Sistema operativo de Microsoft con interfaz rediseñada, mejoras de seguridad "
                "y rendimiento."
            ),
        ),
        (
            "SISTEMA OPERATIVO",
            "CentOS",
            None,
            None,
            (
                "Distribución de Linux empresarial basada en Red Hat Enterprise Linux (RHEL), "
                "orientada a servidores y estabilidad."
            ),
        ),
        (
            "SISTEMA OPERATIVO",
            "Ubuntu",
            None,
            None,
            (
                "Distribución de Linux basada en Debian, popular en escritorio, servidores y "
                "entornos cloud por su facilidad de uso."
            ),
        ),
        (
            "NAVEGADOR WEB",
            "Google Chrome",
            None,
            None,
            (
                "Navegador web desarrollado por Google, basado en Chromium, rápido y con "
                "amplia compatibilidad web."
            ),
        ),
        (
            "NAVEGADOR WEB",
            "Mozilla Firefox",
            None,
            None,
            (
                "Navegador web de código abierto desarrollado por Mozilla Foundation, "
                "enfocado en privacidad y seguridad."
            ),
        ),
        (
            "NAVEGADOR WEB",
            "Microsoft Edge",
            None,
            None,
            (
                "Navegador web oficial de Microsoft, basado en Chromium e integrado con el "
                "ecosistema Windows."
            ),
        ),
        (
            "NAVEGADOR WEB",
            "Brave",
            None,
            None,
            (
                "Navegador web enfocado en privacidad, con bloqueo nativo de anuncios y "
                "rastreadores."
            ),
        ),
        (
            "SUITE OFIMATICA",
            "Microsoft Office",
            None,
            None,
            (
                "Suite ofimática de Microsoft que incluye Word, Excel, PowerPoint, Outlook y "
                "otras herramientas de productividad."
            ),
        ),
        (
            "SUITE OFIMATICA",
            "LibreOffice",
            None,
            None,
            (
                "Suite ofimática de código abierto y gratuita, compatible con formatos de "
                "Microsoft Office."
            ),
        ),
        (
            "SUITE OFIMATICA",
            "WPS Office",
            None,
            None,
            (
                "Suite ofimática alternativa compatible con formatos de Microsoft, ligera y "
                "multiplataforma."
            ),
        ),
        (
            "SUITE OFIMATICA",
            "ArtCraft",
            None,
            None,
            (
                "Suite ofimática alternativa compatible con formatos de Microsoft Office, "
                "basada en Office 365."
            ),
        ),
        (
            "SEGURIDAD ANTIVIRUS",
            "Bitdefender",
            None,
            None,
            (
                "Solución integral de ciberseguridad con protección antivirus, antimalware y "
                "firewall avanzado."
            ),
        ),
        (
            "SEGURIDAD ANTIVIRUS",
            "Windows Defender",
            None,
            None,
            (
                "Antivirus nativo de Microsoft integrado en Windows 10 y 11, con protección "
                "en tiempo real."
            ),
        ),
        (
            "SEGURIDAD ANTIVIRUS",
            "Kaspersky",
            None,
            None,
            (
                "Suite de seguridad con detección avanzada de amenazas, ransomware y "
                "protección de identidad."
            ),
        ),
        (
            "SEGURIDAD ANTIVIRUS",
            "ESET NOD32",
            None,
            None,
            (
                "Antivirus ligero con detección proactiva de amenazas y bajo consumo de "
                "recursos."
            ),
        ),
        (
            "SEGURIDAD ANTIVIRUS",
            "Malwarebytes",
            None,
            None,
            (
                "Herramienta especializada en detección y eliminación de malware, spyware y "
                "ransomware."
            ),
        ),
        (
            "COMPRESION ARCHIVOS",
            "WinRAR",
            None,
            None,
            (
                "Herramienta de compresión y gestión de archivos comprimidos, soporte nativo "
                "para formato RAR."
            ),
        ),
        (
            "COMPRESION ARCHIVOS",
            "7-Zip",
            None,
            None,
            (
                "Compresor de archivos de código abierto con alta ratio de compresión y "
                "soporte para múltiples formatos."
            ),
        ),
        (
            "COMPRESION ARCHIVOS",
            "WinZip",
            None,
            None,
            (
                "Herramienta clásica de compresión y cifrado de archivos con integración en "
                "la nube."
            ),
        ),
        (
            "COMPRESION ARCHIVOS",
            "tar",
            None,
            None,
            (
                "Utilidad de archivado estándar en sistemas Unix/Linux para empaquetar "
                "archivos sin compresión nativa."
            ),
        ),
        (
            "LECTOR EDITOR PDF",
            "Adobe Acrobat Reader",
            None,
            None,
            (
                "Lector oficial de PDF de Adobe, con funciones básicas de visualización, "
                "firma y comentarios."
            ),
        ),
        (
            "LECTOR EDITOR PDF",
            "Adobe Acrobat Pro",
            None,
            None,
            (
                "Versión completa de Adobe para crear, editar, convertir y firmar documentos "
                "PDF profesionalmente."
            ),
        ),
        (
            "LECTOR EDITOR PDF",
            "Nitro PDF",
            None,
            None,
            (
                "Editor de PDF alternativo a Adobe con funciones de edición, conversión y "
                "firma electrónica."
            ),
        ),
        (
            "LECTOR EDITOR PDF",
            "PDF24",
            None,
            None,
            (
                "Herramienta gratuita y completa para crear, editar, comprimir, fusionar y "
                "convertir archivos PDF."
            ),
        ),
        (
            "LECTOR EDITOR PDF",
            "Foxit Reader",
            None,
            None,
            "Lector de PDF ligero y rápido con funciones de anotación y firma digital.",
        ),
        (
            "ACCESO REMOTO",
            "AnyDesk",
            None,
            None,
            (
                "Software de escritorio remoto ligero y rápido, ideal para soporte técnico "
                "remoto."
            ),
        ),
        (
            "ACCESO REMOTO",
            "RustDesk",
            None,
            None,
            "Software de escritorio remoto de código abierto, alternativa libre.",
        ),
        (
            "ACCESO REMOTO",
            "TeamViewer",
            None,
            None,
            "Plataforma líder de acceso remoto, soporte técnico y colaboración en línea.",
        ),
        (
            "ACCESO REMOTO",
            "VNC (RealVNC / TightVNC)",
            None,
            None,
            (
                "Sistema de escritorio remoto basado en el protocolo RFB (Remote "
                "Framebuffer), multiplataforma."
            ),
        ),
        (
            "ACCESO REMOTO",
            "Chrome Remote Desktop",
            None,
            None,
            (
                "Extensión de Google para acceder remotamente a equipos desde cualquier "
                "navegador o dispositivo."
            ),
        ),
        (
            "ACCESO REMOTO",
            "Microsoft Remote Desktop",
            None,
            None,
            (
                "Cliente oficial de Microsoft para conectarse a equipos Windows mediante "
                "protocolo RDP."
            ),
        ),
        (
            "FIREWALL",
            "OpenVPN",
            None,
            None,
            (
                "Solución de red privada virtual (VPN) de código abierto para conexiones "
                "seguras punto a punto."
            ),
        ),
        (
            "FIREWALL",
            "Cisco AnyConnect",
            None,
            None,
            "Cliente VPN corporativo de Cisco para acceso seguro a redes empresariales.",
        ),
        (
            "FIREWALL",
            "FortiClient",
            None,
            None,
            (
                "Cliente VPN y endpoint de seguridad de Fortinet para acceso remoto "
                "corporativo."
            ),
        ),
        (
            "FIREWALL",
            "Zscaler Client",
            None,
            None,
            "Cliente de seguridad y VPN basado en nube para acceso Zero Trust.",
        ),
        (
            "COMUNICACION VIDEOCONFERENCIA",
            "Microsoft Teams",
            None,
            None,
            (
                "Plataforma de colaboración de Microsoft con chat, videoconferencias y "
                "gestión de equipos."
            ),
        ),
        (
            "COMUNICACION VIDEOCONFERENCIA",
            "Zulip",
            None,
            None,
            "Plataforma similar a Teams, integra videoconferencias y gestión de equipos.",
        ),
        (
            "COMUNICACION VIDEOCONFERENCIA",
            "Zoom",
            None,
            None,
            (
                "Plataforma de videoconferencias con salas virtuales, grabación y "
                "colaboración en tiempo real."
            ),
        ),
        (
            "COMUNICACION VIDEOCONFERENCIA",
            "WhatsApp Desktop",
            None,
            None,
            (
                "Cliente de escritorio de WhatsApp para mensajería, llamadas y videollamadas "
                "desde el PC."
            ),
        ),
        (
            "COMUNICACION VIDEOCONFERENCIA",
            "Slack",
            None,
            None,
            (
                "Plataforma de mensajería corporativa con canales, integraciones y "
                "videollamadas."
            ),
        ),
        (
            "COMUNICACION VIDEOCONFERENCIA",
            "Google Meet",
            None,
            None,
            "Servicio de videoconferencias de Google integrado con Workspace.",
        ),
        (
            "RUNTIME AMBIENTE_EJECUCION",
            "Java Runtime Environment (JRE)",
            None,
            None,
            (
                "Entorno de ejecución de Java necesario para correr aplicaciones "
                "desarrolladas en este lenguaje."
            ),
        ),
        (
            "RUNTIME AMBIENTE_EJECUCION",
            "Java Development Kit (JDK)",
            None,
            None,
            (
                "Kit completo de desarrollo Java que incluye compilador, JRE y herramientas "
                "de programación."
            ),
        ),
        (
            "RUNTIME AMBIENTE_EJECUCION",
            ".NET Framework",
            None,
            None,
            (
                "Plataforma de desarrollo de Microsoft para ejecutar aplicaciones Windows y "
                "web."
            ),
        ),
        (
            "RUNTIME AMBIENTE_EJECUCION",
            ".NET Core / .NET 6+",
            None,
            None,
            (
                "Versión moderna, multiplataforma y de código abierto del framework .NET de "
                "Microsoft."
            ),
        ),
        (
            "RUNTIME AMBIENTE_EJECUCION",
            "Visual C++ Redistributable",
            None,
            None,
            (
                "Librerías necesarias para ejecutar aplicaciones desarrolladas con Visual "
                "C++."
            ),
        ),
        (
            "NUBE ALMACENAMIENTO",
            "OneDrive",
            None,
            None,
            (
                "Servicio de almacenamiento en la nube de Microsoft, integrado con Windows y "
                "Office 365."
            ),
        ),
        (
            "NUBE ALMACENAMIENTO",
            "Google Drive",
            None,
            None,
            "Servicio de almacenamiento y sincronización en la nube de Google.",
        ),
        (
            "NUBE ALMACENAMIENTO",
            "Dropbox",
            None,
            None,
            (
                "Plataforma de almacenamiento en la nube con sincronización multidispositivo "
                "y colaboración."
            ),
        ),
        (
            "HERRAMIENTAS SISTEMA",
            "CCleaner",
            None,
            None,
            (
                "Utilidad para limpieza de archivos temporales, registro y optimización del "
                "sistema."
            ),
        ),
        (
            "EDITOR CODIGO",
            "Notepad++",
            None,
            None,
            (
                "Editor de texto avanzado con resaltado de sintaxis para múltiples lenguajes "
                "de programación."
            ),
        ),
        (
            "EDITOR CODIGO",
            "Visual Studio Code",
            None,
            None,
            (
                "Editor de código fuente gratuito de Microsoft con extensiones para múltiples "
                "lenguajes."
            ),
        ),
        (
            "CONTROL VERSIONES",
            "Git",
            None,
            None,
            "Sistema de control de versiones distribuido para gestión de código fuente.",
        ),
        (
            "CORREO ELECTRONICO",
            "Microsoft Outlook",
            None,
            None,
            "Cliente de correo electrónico y gestor de información personal de Microsoft.",
        ),
        (
            "CORREO ELECTRONICO",
            "Mozilla Thunderbird",
            None,
            None,
            (
                "Cliente de correo electrónico gratuito y de código abierto desarrollado por "
                "Mozilla."
            ),
        ),
        (
            "REPRODUCTOR MULTIMEDIA",
            "VLC Media Player",
            None,
            None,
            (
                "Reproductor multimedia multiplataforma de código abierto, compatible con la "
                "mayoría de formatos."
            ),
        ),
        (
            "REPRODUCTOR MULTIMEDIA",
            "Windows Media Player",
            None,
            None,
            "Reproductor multimedia nativo de Windows para audio y video.",
        ),
        (
            "SIN DEFINIR",
            "Software Sin Identificar",
            None,
            None,
            (
                "Software detectado en inventario cuya categoría o función aún no ha sido "
                "clasificada."
            ),
        ),
    )
    ids_tipo_software = {tipo.nombre: tipo.id for tipo in list_tipo_software}
    objetos = []
    for cont, (tipo_nombre, nombre, version, editorial, observacion) in enumerate(
        software_data,
        start=1,
    ):
        tipo_software_id = ids_tipo_software.get(tipo_nombre)
        if tipo_software_id is None:
            raise ValueError(f"Software type was not found: {tipo_nombre}")
        objetos.append(
            Software(
                id=cont,
                tipo_software_id=tipo_software_id,
                nombre=nombre,
                version=version,
                editorial=editorial,
                observacion=observacion,
                created_at=datetime.now(),
            )
        )

    path = Path(__file__).resolve()
    path_nuevo = path.parent.parent / "changes" / "Software.csv"
    Software.write_content(path=path_nuevo, lista_objetos=objetos)
    return objetos
