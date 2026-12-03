/* Insertar datos base */

/* Areas */
\COPY public.area(area,description) FROM 'C:/Users/sarmi/Desktop/PROYECTOS/PROYECTOS/CronogramaMantenimiento/src/database/data/areas.csv' WITH (FORMAT csv, HEADER true, DELIMITER ',', ENCODING 'UTF8');
/* SELECT *FROM public.area; */

/* Roles */
\COPY public.rol(rol,description) FROM 'C:/Users/sarmi/Desktop/PROYECTOS/PROYECTOS/CronogramaMantenimiento/src/database/data/cargos.csv' WITH (FORMAT csv, HEADER true, DELIMITER ',', ENCODING 'UTF8');
/* SELECT *FROM public.rol; */

/* Proyectos */
\COPY public.project(id,project,description) FROM 'C:/Users/sarmi/Desktop/PROYECTOS/PROYECTOS/CronogramaMantenimiento/src/database/data/proyectos.csv' WITH (FORMAT csv, HEADER true, DELIMITER ',', ENCODING 'UTF8');
/* SELECT *FROM public.project; */

/* GPU */
\COPY public.gpu(gpu,description) FROM 'C:/Users/sarmi/Desktop/PROYECTOS/PROYECTOS/CronogramaMantenimiento/src/database/data/tipo_gpu.csv' WITH (FORMAT csv, HEADER true, DELIMITER ',', ENCODING 'UTF8');
/* SELECT *FROM public.gpu; */

/* RAM */
\COPY public.ram(ram,description) FROM 'C:/Users/sarmi/Desktop/PROYECTOS/PROYECTOS/CronogramaMantenimiento/src/database/data/tipo_ram.csv' WITH (FORMAT csv, HEADER true, DELIMITER ',', ENCODING 'UTF8');
/* SELECT *FROM public.ram; */

/* Discos */
\COPY public.disk(disk,description) FROM 'C:/Users/sarmi/Desktop/PROYECTOS/PROYECTOS/CronogramaMantenimiento/src/database/data/tipo_discos.csv' WITH (FORMAT csv, HEADER true, DELIMITER ',', ENCODING 'UTF8');
/* SELECT *FROM public.disk; */

/* CPU */
\COPY public.cpu(cpu,description) FROM 'C:/Users/sarmi/Desktop/PROYECTOS/PROYECTOS/CronogramaMantenimiento/src/database/data/tipo_cpu.csv' WITH (FORMAT csv, HEADER true, DELIMITER ',', ENCODING 'UTF8');
/* SELECT *FROM public.cpu; */

/* Marcas */
\COPY public.brand(brand,description) FROM 'C:/Users/sarmi/Desktop/PROYECTOS/PROYECTOS/CronogramaMantenimiento/src/database/data/marcas_pc.csv' WITH (FORMAT csv, HEADER true, DELIMITER ',', ENCODING 'UTF8');
/* SELECT *FROM public.brand; */

/* Modelos PC */
\COPY public.device_model(device_model,description) FROM 'C:/Users/sarmi/Desktop/PROYECTOS/PROYECTOS/CronogramaMantenimiento/src/database/data/modelos_pc.csv' WITH (FORMAT csv, HEADER true, DELIMITER ',', ENCODING 'UTF8');
/* SELECT *FROM public.device_model; */

/* Sedes */
\COPY public.location(location,description) FROM 'C:/Users/sarmi/Desktop/PROYECTOS/PROYECTOS/CronogramaMantenimiento/src/database/data/sedes.csv' WITH (FORMAT csv, HEADER true, DELIMITER ',', ENCODING 'UTF8');
/* SELECT *FROM public.location; */

/* Empleados */
INSERT INTO public."user"(document, first_name, second_name, first_surname, second_surname, id_rol, id_area) VALUES
('0000000000', 'John', 'Alexander', 'Doe', 'Jimenez', 1,1);
/* SELECT * FROM public.user; */

/* Equipos */
\COPY public.device(id_brand, id_device_model,serial,shield,id_location,useful_life,id_supplier,warranty,date_warranty,id_technician,date_creation,id_manager_system,date_creation_2,desktop_name,is_domain) FROM 'C:/Users/sarmi/Desktop/PROYECTOS/PROYECTOS/CronogramaMantenimiento/src/database/data/computadores.csv' WITH (FORMAT csv, HEADER true, DELIMITER ',', ENCODING 'UTF8');
/* SELECT *FROM public.device */

/* Capacidad almacenamiento */
INSERT INTO public.capacity_storage(storage, description) VALUES
('1GB',     'Capacidad mínima de RAM. Insuficiente para sistemas operativos modernos, solo apta para equipos legacy con tareas muy básicas.'),
('2GB',     'Capacidad baja de RAM. Mínimo para Windows 10 básico, pero con limitaciones severas en multitarea. Tecnología en retiro.'),
('4GB',     'Capacidad estándar mínima actual para ofimática básica. Adecuada para usuarios administrativos con pocas aplicaciones simultáneas.'),
('8GB',     'Capacidad estándar corporativo actual. Suficiente para la mayoría de usuarios administrativos, navegación web y suite ofimática completa.'),
('16GB',    'Capacidad recomendada para usuarios avanzados. Ideal para analistas, supervisores y profesionales con múltiples aplicaciones y pestañas abiertas.'),
('32GB',    'Capacidad alta para estaciones de trabajo. Recomendada para diseñadores, desarrolladores, analistas de datos y usuarios de aplicaciones demandantes.'),
('64GB',    'Capacidad muy alta para trabajo especializado. Destinada a edición de video, modelado 3D, virtualización y análisis de grandes volúmenes de datos.'),
('128GB',   'Capacidad extrema para servidores y estaciones de trabajo especializadas. Usada en entornos de bases de datos, rendering y computación científica. Capacidad común en SSD M.2 y SATA de gama básica. Suficiente para sistema operativo, Office y aplicaciones ligeras.'),
('60GB',    'Capacidad típica de SSD de primera generación o discos mecánicos muy antiguos. Suficiente solo para sistema operativo básico. Hardware obsoleto.'),
('80GB',    'Capacidad común en discos duros mecánicos de la era IDE/SATA temprana. Apto únicamente para sistemas operativos básicos. Considerado obsoleto.'),
('120GB',   'Capacidad estándar de SSD de entrada. Ideal para equipos administrativos con uso básico de ofimática, navegación web y correo electrónico.'),
('160GB',   'Capacidad típica de discos mecánicos antiguos. Limitado para uso moderno, recomendado solo como unidad secundaria o reemplazo temporal.'),
('240GB',   'Capacidad intermedia de SSD SATA. Equilibrio entre costo y espacio, ideal para usuarios de oficina con documentos y aplicaciones.'),
('250GB',   'Capacidad estándar en SSD SATA y M.2 de gama media. Suficiente para sistema operativo, suite ofimática y archivos de trabajo moderados.'),
('256GB',   'Capacidad común en SSD M.2 NVMe de entrada. Buen rendimiento para usuarios administrativos y equipos de productividad estándar.'),
('320GB',   'Capacidad típica de discos mecánicos de gama media. Apto para almacenamiento de documentos, respaldos y archivos multimedia básicos.'),
('480GB',   'Capacidad alta en SSD SATA. Recomendado para usuarios que requieren buen rendimiento y espacio para aplicaciones y documentos.'),
('500GB',   'Capacidad estándar en SSD M.2 NVMe de gama media y discos mecánicos. Versátil para la mayoría de usuarios corporativos.'),
('512GB',   'Capacidad común en SSD M.2 NVMe. Excelente balance entre velocidad y espacio, ideal para profesionales y analistas.'),
('1TB',     'Capacidad alta disponible en SSD SATA, M.2 NVMe y discos mecánicos. Ideal para estaciones de trabajo, servidores y edición.'),
('1.5TB',   'Capacidad intermedia en discos mecánicos de alto rendimiento. Usado comúnmente en servidores de almacenamiento y respaldos corporativos.'),
('2TB',     'Capacidad elevada en SSD M.2 NVMe de gama alta y discos mecánicos. Recomendado para diseñadores, analistas de datos y servidores.'),
('3TB',     'Capacidad típica de discos mecánicos de alto rendimiento. Ideal para almacenamiento masivo, servidores NAS y respaldos empresariales.'),
('4TB',     'Capacidad alta en SSD NVMe de gama alta y discos mecánicos. Usado en estaciones de trabajo especializadas y edición de video.'),
('6TB',     'Capacidad muy alta en discos mecánicos empresariales. Destinado a servidores de almacenamiento, NAS corporativos y centros de datos.'),
('8TB',     'Capacidad extrema en discos mecánicos empresariales. Uso exclusivo en servidores de respaldo, archivos históricos y centros de datos.'),
('10TB',    'Capacidad máxima común en discos empresariales. Destinado a servidores corporativos, centros de datos y almacenamiento masivo empresarial.'),
('S/D',     'Capacidad no identificada o no especificada en el inventario. Pendiente de verificación física del componente.');

/* Capacidad Velocidad */
INSERT INTO public.capacity_speed(speed, description) VALUES
('1.5Gbps', 'Velocidad de interfaz SATA 1.0 (SATA 150). Tecnología obsoleta de primera generación, presente en discos duros muy antiguos (anteriores a 2003).'),
('3Gbps',   'Velocidad de interfaz SATA 2.0 (SATA 300). Estándar de discos mecánicos de 2003-2009, aún funcional pero con limitaciones de rendimiento.'),
('6Gbps',   'Velocidad de interfaz SATA 3.0 (SATA 600). Estándar actual para SSD SATA y discos mecánicos modernos. Máximo rendimiento de la interfaz SATA.'),
('PCIe3',   'Velocidad de interfaz NVMe sobre PCIe 3.0. Ofrece hasta 4GB/s de ancho de banda, estándar en SSD M.2 de gama media-alta de 2015-2020.'),
('PCIe4',   'Velocidad de interfaz NVMe sobre PCIe 4.0. Ofrece hasta 8GB/s de ancho de banda, estándar actual en SSD de alto rendimiento para estaciones de trabajo.'),
('PCIe5',   'Velocidad de interfaz NVMe sobre PCIe 5.0. Tecnología de última generación con hasta 16GB/s de ancho de banda, para servidores y equipos especializados.'),
('266MHz',  'Velocidad de memoria DDR1 de primera generación. Tecnología obsoleta presente en equipos muy antiguos (anteriores a 2005).'),
('333MHz',  'Velocidad de memoria DDR1 de gama media-baja. Hardware completamente obsoleto, solo presente en equipos legacy fuera de servicio productivo.'),
('400MHz',  'Velocidad máxima de memoria DDR1. Tecnología obsoleta, no apta para sistemas operativos modernos ni aplicaciones actuales.'),
('533MHz',  'Velocidad de memoria DDR2 de entrada. Tecnología obsoleta (2004-2009), insuficiente para sistemas operativos modernos.'),
('667MHz',  'Velocidad de memoria DDR2 estándar. Presente en equipos antiguos, no recomendada para uso productivo actual.'),
('800MHz',  'Velocidad máxima común de DDR2. Tecnología obsoleta pero aún funcional en equipos administrativos muy antiguos.'),
('1066MHz', 'Velocidad de entrada de memoria DDR3. Aceptable para tareas ofimáticas básicas en equipos con Windows 10 optimizado.'),
('1333MHz', 'Velocidad estándar de DDR3. Común en equipos corporativos de 2010-2015, aún apta para productividad básica.'),
('1600MHz', 'Velocidad más común de DDR3. Estándar corporativo durante varios años, adecuada para usuarios administrativos.'),
('1866MHz', 'Velocidad alta de DDR3. Presente en equipos de gama media-alta de generaciones anteriores.'),
('2133MHz', 'Velocidad máxima de DDR3 de alto rendimiento. También velocidad de entrada de DDR4.'),
('2400MHz', 'Velocidad de entrada de DDR4. Estándar en equipos corporativos de 2016-2018.'),
('2666MHz', 'Velocidad común de DDR4. Presente en equipos de gama media, buen equilibrio entre costo y rendimiento.'),
('2933MHz', 'Velocidad intermedia de DDR4. Común en equipos de gama media-alta, recomendado para analistas y supervisores.'),
('3000MHz', 'Velocidad alta de DDR4 para entusiastas. Usada en estaciones de trabajo y equipos de alto rendimiento.'),
('3200MHz', 'Velocidad estándar actual de DDR4. Óptima para la mayoría de usuarios corporativos y multitarea.'),
('3600MHz', 'Velocidad alta de DDR4 para gaming y trabajo pesado. Ideal para diseñadores y desarrolladores.'),
('4800MHz', 'Velocidad de entrada de DDR5. Nueva generación con mayor ancho de banda, presente en equipos de última generación.'),
('5200MHz', 'Velocidad estándar de DDR5. Tecnología de vanguardia para equipos nuevos y multitarea avanzada.'),
('5600MHz', 'Velocidad común de DDR5 en equipos de gama alta. Máximo rendimiento para estaciones de trabajo y análisis de datos.'),
('6000MHz', 'Velocidad alta de DDR5 para profesionales. Destinada a edición, modelado y desarrollo de software.'),
('6400MHz', 'Velocidad máxima común de DDR5. Tecnología de última generación para estaciones especializadas y servidores.'),
('S/D',     'Velocidad no identificada o no especificada en el inventario. Pendiente de verificación mediante herramientas de diagnóstico.');

/* Tipo software */
INSERT INTO public.type_software(type_software,description) VALUES
('SISTEMA OPERATIVO', 'Software base que gestiona el hardware y permite la ejecución de aplicaciones (ej: Windows, Linux, macOS).'),
('NAVEGADOR WEB', 'Aplicación para acceder, navegar e interactuar con sitios y servicios de Internet (ej: Google Chrome, Firefox, Edge, Brave).'),
('SUITE OFIMATICA', 'Conjunto integrado de herramientas para productividad, documentos, hojas de cálculo y presentaciones (ej: Microsoft Office, LibreOffice, WPS Office).'),
('LECTOR EDITOR PDF', 'Software para visualizar, editar, firmar o convertir documentos en formato PDF (ej: Adobe Acrobat, Nitro PDF, Foxit Reader).'),
('COMPRESION ARCHIVOS', 'Herramientas para comprimir, descomprimir y gestionar archivos empaquetados (ej: WinRAR, 7-Zip, WinZip).'),
('SEGURIDAD ANTIVIRUS', 'Software de protección contra malware, virus, ransomware y amenazas cibernéticas (ej: Malwarebytes, Kaspersky, ESET, Windows Defender).'),
('FIREWALL', 'Software de control y filtrado de tráfico de red para proteger equipos y sistemas (ej: ZoneAlarm, Comodo Firewall).'),
('ACCESO REMOTO', 'Aplicaciones para conectarse y controlar equipos o servidores de forma remota (ej: VNC, TeamViewer, AnyDesk, Remote Desktop).'),
('RUNTIME AMBIENTE_EJECUCION', 'Plataformas y librerías necesarias para ejecutar aplicaciones desarrolladas en lenguajes específicos (ej: Java, .NET Framework, Visual C++ Redistributable).'),
('PLUGIN EXTENSION', 'Complementos que agregan funcionalidades a navegadores u otras aplicaciones (ej: Flash Player, Adobe Reader Plugin).'),
('BASE DATOS', 'Sistemas gestores de bases de datos para almacenar y consultar información estructurada (ej: SQL Server, MySQL, PostgreSQL, Oracle, MongoDB).'),
('IDE DESARROLLO', 'Entornos integrados de desarrollo para programación y creación de software (ej: Visual Studio, Eclipse, IntelliJ, NetBeans).'),
('DISENO GRAFICO', 'Software especializado en edición de imágenes, ilustración y diseño visual (ej: Photoshop, CorelDRAW, Illustrator, GIMP).'),
('CAD INGENIERIA', 'Herramientas de diseño asistido por computadora para ingeniería, arquitectura y modelado 3D (ej: AutoCAD, Revit, SolidWorks).'),
('COMUNICACION VIDEOCONFERENCIA', 'Aplicaciones para comunicación en tiempo real, llamadas y videoconferencias (ej: Zoom, Microsoft Teams, Slack, Skype).'),
('CORREO ELECTRONICO', 'Clientes de correo electrónico para gestión de mensajes y agendas (ej: Outlook, Thunderbird, Mozilla Mail).'),
('CONTABILIDAD ERP', 'Software de gestión empresarial, contable, facturación o planificación de recursos (ej: SAP, Siigo, World Office, Alegra).'),
('BACKUP COPIAS SEGURIDAD', 'Herramientas para realizar respaldos automáticos y recuperación de información (ej: Acronis, Veeam, Cobian Backup).'),
('VIRTUALIZACION', 'Software para crear y gestionar máquinas virtuales y entornos aislados (ej: VMware, VirtualBox, Hyper-V, Parallels).'),
('CONTROLADORES DRIVERS', 'Software que permite al sistema operativo comunicarse con dispositivos de hardware específicos (ej: drivers de impresoras, tarjetas de video, periféricos).'),
('HERRAMIENTAS SISTEMA', 'Utilidades para diagnóstico, optimización, limpieza y mantenimiento del sistema operativo (ej: CCleaner, Defraggler, HWMonitor).'),
('REPRODUCTOR MULTIMEDIA', 'Software para reproducir audio, video y otros formatos multimedia (ej: VLC, Windows Media Player, KMPlayer).'),
('GESTION DOCUMENTAL', 'Aplicaciones para organizar, clasificar y almacenar documentos digitales (ej: SharePoint, DocuWare, M-Files).'),
('NUBE ALMACENAMIENTO', 'Software cliente de servicios de almacenamiento y sincronización en la nube (ej: OneDrive, Google Drive, Dropbox).'),
('MENSAJERIA INSTANTANEA', 'Aplicaciones de mensajería y chat corporativo o personal (ej: WhatsApp Desktop, Telegram, Slack).'),
('ANALISIS DATOS BI', 'Herramientas para análisis de datos, reportes e inteligencia de negocios (ej: Power BI, Tableau, Excel avanzado).'),
('EDITOR CODIGO', 'Editores de texto avanzados para programación y edición de archivos de configuración (ej: VS Code, Notepad++, Sublime Text).'),
('CONTROL VERSIONES', 'Software para gestionar versiones de código fuente y trabajo colaborativo (ej: Git, SVN, GitHub Desktop).'),
('TERMINAL SSH', 'Clientes para conexión segura a servidores mediante protocolos SSH o Telnet (ej: PuTTY, MobaXterm, WinSCP).'),
('SOFTWARE ESPECIALIZADO', 'Aplicaciones específicas para un sector o proceso particular no clasificables en otras categorías (ej: software médico, legal, bancario).'),
('SIN DEFINIR', 'Software cuya categoría aún no ha sido identificada o clasificada dentro del inventario.');

/* Software */
INSERT INTO public.software(software, id_type_software, description) VALUES
('Linux Mint', 1, 'Distribución de Linux basada en Ubuntu, orientada a escritorio con interfaz amigable y multimedia.'),
('Debian', 1, 'Distribución de Linux estable, robusta y de código abierto, base de muchas otras distribuciones como Ubuntu.'),
('Windows 10', 1, 'Sistema operativo de Microsoft con interfaz moderna, soporte prolongado y amplia compatibilidad de software.'),
('Windows 11', 1, 'Sistema operativo más reciente de Microsoft con interfaz rediseñada, mejoras de seguridad y rendimiento.'),
('CentOS', 1, 'Distribución de Linux empresarial basada en Red Hat Enterprise Linux (RHEL), orientada a servidores y estabilidad.'),
('Ubuntu', 1, 'Distribución de Linux basada en Debian, popular en escritorio, servidores y entornos cloud por su facilidad de uso.'),
('Google Chrome', 2, 'Navegador web desarrollado por Google, basado en Chromium, rápido y con amplia compatibilidad web.'),
('Mozilla Firefox', 2, 'Navegador web de código abierto desarrollado por Mozilla Foundation, enfocado en privacidad y seguridad.'),
('Microsoft Edge', 2, 'Navegador web oficial de Microsoft, basado en Chromium e integrado con el ecosistema Windows.'),
('Brave', 2, 'Navegador web enfocado en privacidad, con bloqueo nativo de anuncios y rastreadores.'),
('Microsoft Office', 3, 'Suite ofimática de Microsoft que incluye Word, Excel, PowerPoint, Outlook y otras herramientas de productividad.'),
('LibreOffice', 3, 'Suite ofimática de código abierto y gratuita, compatible con formatos de Microsoft Office.'),
('WPS Office', 3, 'Suite ofimática alternativa compatible con formatos de Microsoft, ligera y multiplataforma.'),
('ArtCraft', 3, 'Nueva Suite ofimática alternativa compatible con formatos de Microsoft, ligera y multiplataforma, basada en el propio office 365.'),
('Bitdefender', 6, 'Solución integral de ciberseguridad con protección antivirus, antimalware y firewall avanzado.'),
('Windows Defender', 6, 'Antivirus nativo de Microsoft integrado en Windows 10 y 11, con protección en tiempo real.'),
('Kaspersky', 6, 'Suite de seguridad con detección avanzada de amenazas, ransomware y protección de identidad.'),
('ESET NOD32', 6, 'Antivirus ligero con detección proactiva de amenazas y bajo consumo de recursos.'),
('Malwarebytes', 6, 'Herramienta especializada en detección y eliminación de malware, spyware y ransomware.'),
('WinRAR', 5, 'Herramienta de compresión y gestión de archivos comprimidos, soporte nativo para formato RAR.'),
('7-Zip', 5, 'Compresor de archivos de código abierto con alta ratio de compresión y soporte para múltiples formatos.'),
('WinZip', 5, 'Herramienta clásica de compresión y cifrado de archivos con integración en la nube.'),
('tar', 5, 'Utilidad de archivado estándar en sistemas Unix/Linux para empaquetar archivos sin compresión nativa.'),
('Adobe Acrobat Reader', 4, 'Lector oficial de PDF de Adobe, con funciones básicas de visualización, firma y comentarios.'),
('Adobe Acrobat Pro', 4, 'Versión completa de Adobe para crear, editar, convertir y firmar documentos PDF profesionalmente.'),
('Nitro PDF', 4, 'Editor de PDF alternativo a Adobe con funciones de edición, conversión y firma electrónica.'),
('PDF24', 4, 'Herramienta gratuita y completa para crear, editar, comprimir, fusionar y convertir archivos PDF.'),
('Foxit Reader', 4, 'Lector de PDF ligero y rápido con funciones de anotación y firma digital.'),
('AnyDesk', 8, 'Software de escritorio remoto ligero y rápido, ideal para soporte técnico remoto.'),
('RustDesk', 8, 'Software de escritorio remoto open source, alternativa libre.'),
('TeamViewer', 8, 'Plataforma líder de acceso remoto, soporte técnico y colaboración en línea.'),
('VNC (RealVNC / TightVNC)', 8, 'Sistema de escritorio remoto basado en el protocolo RFB (Remote Framebuffer), multiplataforma.'),
('Chrome Remote Desktop', 8, 'Extensión de Google para acceder remotamente a equipos desde cualquier navegador o dispositivo.'),
('Microsoft Remote Desktop', 8, 'Cliente oficial de Microsoft para conectarse a equipos Windows mediante protocolo RDP.'),
('OpenVPN', 7, 'Solución de red privada virtual (VPN) de código abierto para conexiones seguras punto a punto.'),
('Cisco AnyConnect', 7, 'Cliente VPN corporativo de Cisco para acceso seguro a redes empresariales.'),
('FortiClient', 7, 'Cliente VPN y endpoint de seguridad de Fortinet para acceso remoto corporativo.'),
('Zscaler Client', 7, 'Cliente de seguridad y VPN basado en nube para acceso Zero Trust.'),
('Microsoft Teams', 15, 'Plataforma de colaboración de Microsoft con chat, videoconferencias y gestión de equipos.'),
('Zulip', 15, 'Plataforma similar a Teams, integra videoconferencias y gestión de equipos.'),
('Zoom', 15, 'Plataforma de videoconferencias con salas virtuales, grabación y colaboración en tiempo real.'),
('WhatsApp Desktop', 15, 'Cliente de escritorio de WhatsApp para mensajería, llamadas y videollamadas desde el PC.'),
('Slack', 15, 'Plataforma de mensajería corporativa con canales, integraciones y videollamadas.'),
('Google Meet', 15, 'Servicio de videoconferencias de Google integrado con Workspace.'),
('Java Runtime Environment (JRE)', 9, 'Entorno de ejecución de Java necesario para correr aplicaciones desarrolladas en este lenguaje.'),
('Java Development Kit (JDK)', 9, 'Kit completo de desarrollo Java que incluye compilador, JRE y herramientas de programación.'),
('.NET Framework', 9, 'Plataforma de desarrollo de Microsoft para ejecutar aplicaciones Windows y web.'),
('.NET Core / .NET 6+', 9, 'Versión moderna, multiplataforma y de código abierto del framework .NET de Microsoft.'),
('Visual C++ Redistributable', 9, 'Librerías necesarias para ejecutar aplicaciones desarrolladas con Visual C++.'),
('OneDrive', 24, 'Servicio de almacenamiento en la nube de Microsoft, integrado con Windows y Office 365.'),
('Google Drive', 24, 'Servicio de almacenamiento y sincronización en la nube de Google.'),
('Dropbox', 24, 'Plataforma de almacenamiento en la nube con sincronización multi-dispositivo y colaboración.'),
('CCleaner', 21, 'Utilidad para limpieza de archivos temporales, registro y optimización del sistema.'),
('Notepad++', 27, 'Editor de texto avanzado con resaltado de sintaxis para múltiples lenguajes de programación.'),
('Visual Studio Code', 27, 'Editor de código fuente gratuito de Microsoft con extensiones para múltiples lenguajes.'),
('Git', 28, 'Sistema de control de versiones distribuido para gestión de código fuente.'),
('Microsoft Outlook', 16, 'Cliente de correo electrónico y gestor de información personal de Microsoft.'),
('Mozilla Thunderbird', 16, 'Cliente de correo electrónico gratuito y de código abierto desarrollado por Mozilla.'),
('VLC Media Player', 22, 'Reproductor multimedia multiplataforma de código abierto, compatible con la mayoría de formatos.'),
('Windows Media Player', 22, 'Reproductor multimedia nativo de Windows para audio y video.'),
('Software Sin Identificar', 31, 'Software detectado en inventario cuya categoría o función aún no ha sido clasificada.');

/* Mantenimiento */
INSERT INTO public.type_maintenance(type_maintenance, description) VALUES
('PREVENTIVO', 'Mantenimiento planificado y periódico realizado para evitar fallas futuras, prolongar la vida útil del equipo y mantener su rendimiento óptimo (ej: limpieza interna, cambio de pasta térmica, actualización de drivers).'),
('PREDICTIVO', 'Mantenimiento basado en el monitoreo continuo del estado del equipo mediante indicadores y herramientas de diagnóstico para anticipar fallas antes de que ocurran (ej: análisis S.M.A.R.T. de discos, monitoreo de temperaturas, revisión de logs del sistema).'),
('CORRECTIVO', 'Mantenimiento realizado después de que se presenta una falla o avería, con el objetivo de restaurar el funcionamiento normal del equipo (ej: reemplazo de fuente dañada, reparación de tarjeta madre, recuperación de sistema operativo).');