/* ======================================================================
   Inventario_Core - DDL SQL Server (T-SQL)
   Creación de objetos (SIN datos semilla).
   Archivo de base de datos: src/database/Inventario_Core.sql
   Espejo de referencia: schema_inventario.sql (debe permanecer idéntico)
   Fecha: 2026-12-02

   - RRHH_Core NO se crea aquí: PERSONA/PROYECTO/CARGO/AREA son externas.
   - No hay FK entre bases: EMPLEADO_REF es una proyección de solo lectura.
   - Todas las tablas incluyen auditoría (created_at ... user_agent).
   - TEXT del diagrama se implementa como VARCHAR(MAX) en SQL Server.
   - Ejecutar sobre una base NUEVA (CREATE TABLE sin IF NOT EXISTS).
   - Los INSERT de catálogos están en src/database/Insersts.sql.
   ====================================================================== */

IF DB_ID(N'Inventario_Core') IS NULL
BEGIN
    CREATE DATABASE [Inventario_Core];
END
GO
USE [Inventario_Core];
GO

-- Opciones requeridas por los índices únicos filtrados.
SET ANSI_NULLS ON;
SET ANSI_PADDING ON;
SET ANSI_WARNINGS ON;
SET ARITHABORT ON;
SET CONCAT_NULL_YIELDS_NULL ON;
SET QUOTED_IDENTIFIER ON;
SET NUMERIC_ROUNDABORT OFF;
GO

-- ---------------------------------------------------------------------
-- Tablas
-- ---------------------------------------------------------------------

-- Catálogos | Catálogo: Clasificación del activo (computador, router, switch, etc.).
CREATE TABLE [dbo].[TIPO_ACTIVO] (
    [id] INT IDENTITY(1,1) NOT NULL CONSTRAINT [PK_TIPO_ACTIVO] PRIMARY KEY,
    [tipo_activo] VARCHAR(100) NOT NULL,
    [observacion] VARCHAR(MAX) NULL,
    [created_at] DATETIME2 NOT NULL CONSTRAINT [DF_TIPO_ACTIVO_created_at] DEFAULT (SYSUTCDATETIME()),
    [created_by] INT NULL,
    [updated_at] DATETIME2 NULL,
    [updated_by] INT NULL,
    [deleted_at] DATETIME2 NULL,
    [deleted_by] INT NULL,
    [ip_origen] VARCHAR(45) NULL,
    [user_agent] VARCHAR(500) NULL
);
GO

-- Catálogos | Catálogo: Estado operativo del activo (disponible, asignado, en mantenimiento, etc.).
CREATE TABLE [dbo].[ESTADO_ACTIVO] (
    [id] INT IDENTITY(1,1) NOT NULL CONSTRAINT [PK_ESTADO_ACTIVO] PRIMARY KEY,
    [estado_activo] VARCHAR(100) NOT NULL,
    [observacion] VARCHAR(MAX) NULL,
    [created_at] DATETIME2 NOT NULL CONSTRAINT [DF_ESTADO_ACTIVO_created_at] DEFAULT (SYSUTCDATETIME()),
    [created_by] INT NULL,
    [updated_at] DATETIME2 NULL,
    [updated_by] INT NULL,
    [deleted_at] DATETIME2 NULL,
    [deleted_by] INT NULL,
    [ip_origen] VARCHAR(45) NULL,
    [user_agent] VARCHAR(500) NULL
);
GO

-- Catálogos | Catálogo: Marcas de activos y componentes.
CREATE TABLE [dbo].[MARCA_ACTIVO] (
    [id] INT IDENTITY(1,1) NOT NULL CONSTRAINT [PK_MARCA_ACTIVO] PRIMARY KEY,
    [marca_activo] VARCHAR(100) NOT NULL,
    [observacion] VARCHAR(MAX) NULL,
    [created_at] DATETIME2 NOT NULL CONSTRAINT [DF_MARCA_ACTIVO_created_at] DEFAULT (SYSUTCDATETIME()),
    [created_by] INT NULL,
    [updated_at] DATETIME2 NULL,
    [updated_by] INT NULL,
    [deleted_at] DATETIME2 NULL,
    [deleted_by] INT NULL,
    [ip_origen] VARCHAR(45) NULL,
    [user_agent] VARCHAR(500) NULL
);
GO

-- Catálogos | Catálogo: Modelo de activo, siempre asociado a una marca.
CREATE TABLE [dbo].[MODELO_ACTIVO] (
    [id] INT IDENTITY(1,1) NOT NULL CONSTRAINT [PK_MODELO_ACTIVO] PRIMARY KEY,
    [marca_id] INT NOT NULL,
    [modelo_activo] VARCHAR(150) NOT NULL,
    [observacion] VARCHAR(MAX) NULL,
    [created_at] DATETIME2 NOT NULL CONSTRAINT [DF_MODELO_ACTIVO_created_at] DEFAULT (SYSUTCDATETIME()),
    [created_by] INT NULL,
    [updated_at] DATETIME2 NULL,
    [updated_by] INT NULL,
    [deleted_at] DATETIME2 NULL,
    [deleted_by] INT NULL,
    [ip_origen] VARCHAR(45) NULL,
    [user_agent] VARCHAR(500) NULL
);
GO

-- Catálogos | Catálogo: Estándares discretos de velocidad de buses, puertos, enlaces y memoria.
CREATE TABLE [dbo].[VELOCIDAD] (
    [id] INT IDENTITY(1,1) NOT NULL CONSTRAINT [PK_VELOCIDAD] PRIMARY KEY,
    [nombre] VARCHAR(100) NOT NULL,
    [valor_estandar] DECIMAL(12,2) NULL,
    [unidad] VARCHAR(10) NULL,
    [categoria] VARCHAR(20) NULL,
    [observacion] VARCHAR(MAX) NULL,
    [created_at] DATETIME2 NOT NULL CONSTRAINT [DF_VELOCIDAD_created_at] DEFAULT (SYSUTCDATETIME()),
    [created_by] INT NULL,
    [updated_at] DATETIME2 NULL,
    [updated_by] INT NULL,
    [deleted_at] DATETIME2 NULL,
    [deleted_by] INT NULL,
    [ip_origen] VARCHAR(45) NULL,
    [user_agent] VARCHAR(500) NULL
);
GO

-- Catálogos | Catálogo: Capacidad continua expressada como valor + unidad (RAM, disco, USB).
CREATE TABLE [dbo].[CAPACIDAD] (
    [id] INT IDENTITY(1,1) NOT NULL CONSTRAINT [PK_CAPACIDAD] PRIMARY KEY,
    [valor] DECIMAL(12,2) NOT NULL,
    [unidad] VARCHAR(10) NOT NULL,
    [descripcion] VARCHAR(150) NULL,
    [created_at] DATETIME2 NOT NULL CONSTRAINT [DF_CAPACIDAD_created_at] DEFAULT (SYSUTCDATETIME()),
    [created_by] INT NULL,
    [updated_at] DATETIME2 NULL,
    [updated_by] INT NULL,
    [deleted_at] DATETIME2 NULL,
    [deleted_by] INT NULL,
    [ip_origen] VARCHAR(45) NULL,
    [user_agent] VARCHAR(500) NULL
);
GO

-- Catálogos | Catálogo: Tipos de componentes HW, incluidos los puertos físicos/lógicos.
CREATE TABLE [dbo].[TIPO_COMPONENTE] (
    [id] INT IDENTITY(1,1) NOT NULL CONSTRAINT [PK_TIPO_COMPONENTE] PRIMARY KEY,
    [nombre] VARCHAR(100) NOT NULL,
    [observacion] VARCHAR(MAX) NULL,
    [created_at] DATETIME2 NOT NULL CONSTRAINT [DF_TIPO_COMPONENTE_created_at] DEFAULT (SYSUTCDATETIME()),
    [created_by] INT NULL,
    [updated_at] DATETIME2 NULL,
    [updated_by] INT NULL,
    [deleted_at] DATETIME2 NULL,
    [deleted_by] INT NULL,
    [ip_origen] VARCHAR(45) NULL,
    [user_agent] VARCHAR(500) NULL
);
GO

-- Catálogos | Catálogo: Tipos de software instalado en los activos.
CREATE TABLE [dbo].[TIPO_SOFTWARE] (
    [id] INT IDENTITY(1,1) NOT NULL CONSTRAINT [PK_TIPO_SOFTWARE] PRIMARY KEY,
    [nombre] VARCHAR(100) NOT NULL,
    [observacion] VARCHAR(MAX) NULL,
    [created_at] DATETIME2 NOT NULL CONSTRAINT [DF_TIPO_SOFTWARE_created_at] DEFAULT (SYSUTCDATETIME()),
    [created_by] INT NULL,
    [updated_at] DATETIME2 NULL,
    [updated_by] INT NULL,
    [deleted_at] DATETIME2 NULL,
    [deleted_by] INT NULL,
    [ip_origen] VARCHAR(45) NULL,
    [user_agent] VARCHAR(500) NULL
);
GO

-- Catálogos | Catálogo: Tipos de mantenimiento (preventivo, correctivo, predictivo).
CREATE TABLE [dbo].[TIPO_MANTENIMIENTO] (
    [id] INT IDENTITY(1,1) NOT NULL CONSTRAINT [PK_TIPO_MANTENIMIENTO] PRIMARY KEY,
    [tipo_mantenimiento] VARCHAR(100) NOT NULL,
    [observacion] VARCHAR(MAX) NULL,
    [created_at] DATETIME2 NOT NULL CONSTRAINT [DF_TIPO_MANTENIMIENTO_created_at] DEFAULT (SYSUTCDATETIME()),
    [created_by] INT NULL,
    [updated_at] DATETIME2 NULL,
    [updated_by] INT NULL,
    [deleted_at] DATETIME2 NULL,
    [deleted_by] INT NULL,
    [ip_origen] VARCHAR(45) NULL,
    [user_agent] VARCHAR(500) NULL
);
GO

-- Catálogos | Catálogo: Estados de la orden de mantenimiento.
CREATE TABLE [dbo].[ESTADO_MANTENIMIENTO] (
    [id] INT IDENTITY(1,1) NOT NULL CONSTRAINT [PK_ESTADO_MANTENIMIENTO] PRIMARY KEY,
    [estado_mantenimiento] VARCHAR(100) NOT NULL,
    [observacion] VARCHAR(MAX) NULL,
    [created_at] DATETIME2 NOT NULL CONSTRAINT [DF_ESTADO_MANTENIMIENTO_created_at] DEFAULT (SYSUTCDATETIME()),
    [created_by] INT NULL,
    [updated_at] DATETIME2 NULL,
    [updated_by] INT NULL,
    [deleted_at] DATETIME2 NULL,
    [deleted_by] INT NULL,
    [ip_origen] VARCHAR(45) NULL,
    [user_agent] VARCHAR(500) NULL
);
GO

-- Proyección RRHH | Proyección: Proyección local de RRHH_Core.PERSONA. Solo lectura; sin FK entre bases.
CREATE TABLE [dbo].[EMPLEADO_REF] (
    [id] INT IDENTITY(1,1) NOT NULL CONSTRAINT [PK_EMPLEADO_REF] PRIMARY KEY,
    [id_persona_externa] INT NOT NULL,
    [numero_documento] VARCHAR(30) NOT NULL,
    [nombre_completo] VARCHAR(200) NOT NULL,
    [area] VARCHAR(150) NULL,
    [cargo] VARCHAR(150) NULL,
    [sede] VARCHAR(150) NULL,
    [activo] BIT NOT NULL CONSTRAINT [DF_EMPLEADO_REF_activo] DEFAULT (1),
    [sincronizado_en] DATETIME2 NULL,
    [created_at] DATETIME2 NOT NULL CONSTRAINT [DF_EMPLEADO_REF_created_at] DEFAULT (SYSUTCDATETIME()),
    [created_by] INT NULL,
    [updated_at] DATETIME2 NULL,
    [updated_by] INT NULL,
    [deleted_at] DATETIME2 NULL,
    [deleted_by] INT NULL,
    [ip_origen] VARCHAR(45) NULL,
    [user_agent] VARCHAR(500) NULL
);
GO

-- Proyección RRHH | Usuario: Usuario de la aplicación de inventario, vinculado opcionalmente a un empleado proyectado.
CREATE TABLE [dbo].[USUARIO_APP] (
    [id] INT IDENTITY(1,1) NOT NULL CONSTRAINT [PK_USUARIO_APP] PRIMARY KEY,
    [empleado_ref_id] INT NULL,
    [usuario] VARCHAR(100) NOT NULL,
    [email] VARCHAR(150) NULL,
    [rol] VARCHAR(30) NOT NULL,
    [activo] BIT NOT NULL CONSTRAINT [DF_USUARIO_APP_activo] DEFAULT (1),
    [created_at] DATETIME2 NOT NULL CONSTRAINT [DF_USUARIO_APP_created_at] DEFAULT (SYSUTCDATETIME()),
    [created_by] INT NULL,
    [updated_at] DATETIME2 NULL,
    [updated_by] INT NULL,
    [deleted_at] DATETIME2 NULL,
    [deleted_by] INT NULL,
    [ip_origen] VARCHAR(45) NULL,
    [user_agent] VARCHAR(500) NULL
);
GO

-- Asignación | Maestro: Sede de referencia que agrupa áreas de sede.
CREATE TABLE [dbo].[SEDES_REF] (
    [id] INT IDENTITY(1,1) NOT NULL CONSTRAINT [PK_SEDES_REF] PRIMARY KEY,
    [nombre] VARCHAR(150) NOT NULL,
    [observacion] VARCHAR(MAX) NULL,
    [created_at] DATETIME2 NOT NULL CONSTRAINT [DF_SEDES_REF_created_at] DEFAULT (SYSUTCDATETIME()),
    [created_by] INT NULL,
    [updated_at] DATETIME2 NULL,
    [updated_by] INT NULL,
    [deleted_at] DATETIME2 NULL,
    [deleted_by] INT NULL,
    [ip_origen] VARCHAR(45) NULL,
    [user_agent] VARCHAR(500) NULL
);
GO

-- Asignación | Maestro: Área organizacional de una sede; agrupa puestos de trabajo.
CREATE TABLE [dbo].[AREAS_SEDE] (
    [id] INT IDENTITY(1,1) NOT NULL CONSTRAINT [PK_AREAS_SEDE] PRIMARY KEY,
    [area_se] VARCHAR(150) NOT NULL,
    [sede_ref_id] INT NULL,
    [observacion] VARCHAR(MAX) NULL,
    [created_at] DATETIME2 NOT NULL CONSTRAINT [DF_AREAS_SEDE_created_at] DEFAULT (SYSUTCDATETIME()),
    [created_by] INT NULL,
    [updated_at] DATETIME2 NULL,
    [updated_by] INT NULL,
    [deleted_at] DATETIME2 NULL,
    [deleted_by] INT NULL,
    [ip_origen] VARCHAR(45) NULL,
    [user_agent] VARCHAR(500) NULL
);
GO

-- Asignación | Maestro: Puesto de trabajo definido dentro de un área/sede.
CREATE TABLE [dbo].[PUESTOS_TRABAJO] (
    [id] INT IDENTITY(1,1) NOT NULL CONSTRAINT [PK_PUESTOS_TRABAJO] PRIMARY KEY,
    [puesto] VARCHAR(150) NOT NULL,
    [area_sede_id] INT NOT NULL,
    [observacion] VARCHAR(MAX) NULL,
    [created_at] DATETIME2 NOT NULL CONSTRAINT [DF_PUESTOS_TRABAJO_created_at] DEFAULT (SYSUTCDATETIME()),
    [created_by] INT NULL,
    [updated_at] DATETIME2 NULL,
    [updated_by] INT NULL,
    [deleted_at] DATETIME2 NULL,
    [deleted_by] INT NULL,
    [ip_origen] VARCHAR(45) NULL,
    [user_agent] VARCHAR(500) NULL
);
GO

-- Activo | Supertipo: Núcleo del inventario: datos comunes a todos los tipos de activo TI.
CREATE TABLE [dbo].[ACTIVO] (
    [id] INT IDENTITY(1,1) NOT NULL CONSTRAINT [PK_ACTIVO] PRIMARY KEY,
    [tipo_id] INT NOT NULL,
    [modelo_id] INT NOT NULL,
    [descripcion] NVARCHAR(150) NULL,
    [serial] VARCHAR(100) NULL,
    [placa] VARCHAR(100) NOT NULL,
    [sede_ref_id] INT NULL,
    [estado_id] INT NOT NULL,
    [esVisible] BIT NOT NULL CONSTRAINT [DF_ACTIVO_esVisible] DEFAULT (1),
    [observacion] NVARCHAR(MAX) NULL,
    [direccion_fotos_referencia] VARCHAR(MAX) NULL,
    [tecnico_id] INT NOT NULL,
    [fecha_compra] DATE NULL,
    [valor_compra] DECIMAL(18,2) NULL,
    [vida_util_meses] INT NULL,
    [garantia_fin] DATE NULL,
    [created_at] DATETIME2 NOT NULL CONSTRAINT [DF_ACTIVO_created_at] DEFAULT (SYSUTCDATETIME()),
    [created_by] INT NULL,
    [updated_at] DATETIME2 NULL,
    [updated_by] INT NULL,
    [deleted_at] DATETIME2 NULL,
    [deleted_by] INT NULL,
    [ip_origen] VARCHAR(45) NULL,
    [user_agent] VARCHAR(500) NULL
);
GO

-- Activo | Subtipo 1:1: Datos propios de computadores (desktop, laptop, servidor).
CREATE TABLE [dbo].[COMPUTADOR] (
    [activo_id] INT NOT NULL CONSTRAINT [PK_COMPUTADOR] PRIMARY KEY,
    [direccion_ip] VARCHAR(45) NULL,
    [desktop_name] VARCHAR(150) NULL,
    [es_dominio] BIT NULL,
    [sistema_operativo] VARCHAR(100) NULL,
    [created_at] DATETIME2 NOT NULL CONSTRAINT [DF_COMPUTADOR_created_at] DEFAULT (SYSUTCDATETIME()),
    [created_by] INT NULL,
    [updated_at] DATETIME2 NULL,
    [updated_by] INT NULL,
    [deleted_at] DATETIME2 NULL,
    [deleted_by] INT NULL,
    [ip_origen] VARCHAR(45) NULL,
    [user_agent] VARCHAR(500) NULL
);
GO

-- Activo | Subtipo 1:1: Datos propios de routers.
CREATE TABLE [dbo].[ROUTER] (
    [activo_id] INT NOT NULL CONSTRAINT [PK_ROUTER] PRIMARY KEY,
    [firmware] VARCHAR(100) NULL,
    [tipo_wan] VARCHAR(100) NULL,
    [numero_puertos] INT NULL,
    [created_at] DATETIME2 NOT NULL CONSTRAINT [DF_ROUTER_created_at] DEFAULT (SYSUTCDATETIME()),
    [created_by] INT NULL,
    [updated_at] DATETIME2 NULL,
    [updated_by] INT NULL,
    [deleted_at] DATETIME2 NULL,
    [deleted_by] INT NULL,
    [ip_origen] VARCHAR(45) NULL,
    [user_agent] VARCHAR(500) NULL
);
GO

-- Activo | Subtipo 1:1: Datos propios de switches.
CREATE TABLE [dbo].[SWITCH] (
    [activo_id] INT NOT NULL CONSTRAINT [PK_SWITCH] PRIMARY KEY,
    [firmware] VARCHAR(100) NULL,
    [gestionable] BIT NULL,
    [numero_puertos] INT NULL,
    [created_at] DATETIME2 NOT NULL CONSTRAINT [DF_SWITCH_created_at] DEFAULT (SYSUTCDATETIME()),
    [created_by] INT NULL,
    [updated_at] DATETIME2 NULL,
    [updated_by] INT NULL,
    [deleted_at] DATETIME2 NULL,
    [deleted_by] INT NULL,
    [ip_origen] VARCHAR(45) NULL,
    [user_agent] VARCHAR(500) NULL
);
GO

-- Activo | Subtipo 1:1: Datos propios de firewalls.
CREATE TABLE [dbo].[FIREWALL] (
    [activo_id] INT NOT NULL CONSTRAINT [PK_FIREWALL] PRIMARY KEY,
    [firmware] VARCHAR(100) NULL,
    [tipo_wan] VARCHAR(100) NULL,
    [licencia] VARCHAR(100) NULL,
    [created_at] DATETIME2 NOT NULL CONSTRAINT [DF_FIREWALL_created_at] DEFAULT (SYSUTCDATETIME()),
    [created_by] INT NULL,
    [updated_at] DATETIME2 NULL,
    [updated_by] INT NULL,
    [deleted_at] DATETIME2 NULL,
    [deleted_by] INT NULL,
    [ip_origen] VARCHAR(45) NULL,
    [user_agent] VARCHAR(500) NULL
);
GO

-- Activo | Subtipo 1:1: Datos propios de teclados.
CREATE TABLE [dbo].[TECLADO] (
    [activo_id] INT NOT NULL CONSTRAINT [PK_TECLADO] PRIMARY KEY,
    [entrada_tipo] VARCHAR(50) NULL,
    [tipo_teclado] VARCHAR(50) NULL,
    [created_at] DATETIME2 NOT NULL CONSTRAINT [DF_TECLADO_created_at] DEFAULT (SYSUTCDATETIME()),
    [created_by] INT NULL,
    [updated_at] DATETIME2 NULL,
    [updated_by] INT NULL,
    [deleted_at] DATETIME2 NULL,
    [deleted_by] INT NULL,
    [ip_origen] VARCHAR(45) NULL,
    [user_agent] VARCHAR(500) NULL
);
GO

-- Activo | Subtipo 1:1: Datos propios de mice/ratones.
CREATE TABLE [dbo].[MOUSE] (
    [activo_id] INT NOT NULL CONSTRAINT [PK_MOUSE] PRIMARY KEY,
    [tipo_mouse] VARCHAR(50) NULL,
    [created_at] DATETIME2 NOT NULL CONSTRAINT [DF_MOUSE_created_at] DEFAULT (SYSUTCDATETIME()),
    [created_by] INT NULL,
    [updated_at] DATETIME2 NULL,
    [updated_by] INT NULL,
    [deleted_at] DATETIME2 NULL,
    [deleted_by] INT NULL,
    [ip_origen] VARCHAR(45) NULL,
    [user_agent] VARCHAR(500) NULL
);
GO

-- Activo | Subtipo 1:1: Datos propios de monitores.
CREATE TABLE [dbo].[MONITOR] (
    [activo_id] INT NOT NULL CONSTRAINT [PK_MONITOR] PRIMARY KEY,
    [frecuencia_hz] DECIMAL(6,2) NULL,
    [tamano_pulgadas] DECIMAL(5,2) NULL,
    [resolucion] VARCHAR(50) NULL,
    [created_at] DATETIME2 NOT NULL CONSTRAINT [DF_MONITOR_created_at] DEFAULT (SYSUTCDATETIME()),
    [created_by] INT NULL,
    [updated_at] DATETIME2 NULL,
    [updated_by] INT NULL,
    [deleted_at] DATETIME2 NULL,
    [deleted_by] INT NULL,
    [ip_origen] VARCHAR(45) NULL,
    [user_agent] VARCHAR(500) NULL
);
GO

-- Activo | Subtipo 1:1: Datos propios de dispositivos USB independientes.
CREATE TABLE [dbo].[USB] (
    [activo_id] INT NOT NULL CONSTRAINT [PK_USB] PRIMARY KEY,
    [tipo_usb] VARCHAR(50) NULL,
    [velocidad_id] INT NULL,
    [capacidad_id] INT NULL,
    [created_at] DATETIME2 NOT NULL CONSTRAINT [DF_USB_created_at] DEFAULT (SYSUTCDATETIME()),
    [created_by] INT NULL,
    [updated_at] DATETIME2 NULL,
    [updated_by] INT NULL,
    [deleted_at] DATETIME2 NULL,
    [deleted_by] INT NULL,
    [ip_origen] VARCHAR(45) NULL,
    [user_agent] VARCHAR(500) NULL
);
GO

-- Composición | Maestro: Componente HW genérico; los puertos se modelan aquí como tipo de componente.
CREATE TABLE [dbo].[COMPONENTE] (
    [id] INT IDENTITY(1,1) NOT NULL CONSTRAINT [PK_COMPONENTE] PRIMARY KEY,
    [tipo_componente_id] INT NOT NULL,
    [nombre] VARCHAR(150) NOT NULL,
    [marca_id] INT NULL,
    [modelo] VARCHAR(150) NULL,
    [velocidad_id] INT NULL,
    [capacidad_id] INT NULL,
    [observacion] VARCHAR(MAX) NULL,
    [created_at] DATETIME2 NOT NULL CONSTRAINT [DF_COMPONENTE_created_at] DEFAULT (SYSUTCDATETIME()),
    [created_by] INT NULL,
    [updated_at] DATETIME2 NULL,
    [updated_by] INT NULL,
    [deleted_at] DATETIME2 NULL,
    [deleted_by] INT NULL,
    [ip_origen] VARCHAR(45) NULL,
    [user_agent] VARCHAR(500) NULL
);
GO

-- Composición | Catálogo: Software instalable/catalogado.
CREATE TABLE [dbo].[SOFTWARE] (
    [id] INT IDENTITY(1,1) NOT NULL CONSTRAINT [PK_SOFTWARE] PRIMARY KEY,
    [tipo_software_id] INT NOT NULL,
    [nombre] VARCHAR(150) NOT NULL,
    [version] VARCHAR(50) NULL,
    [editorial] VARCHAR(150) NULL,
    [observacion] VARCHAR(MAX) NULL,
    [created_at] DATETIME2 NOT NULL CONSTRAINT [DF_SOFTWARE_created_at] DEFAULT (SYSUTCDATETIME()),
    [created_by] INT NULL,
    [updated_at] DATETIME2 NULL,
    [updated_by] INT NULL,
    [deleted_at] DATETIME2 NULL,
    [deleted_by] INT NULL,
    [ip_origen] VARCHAR(45) NULL,
    [user_agent] VARCHAR(500) NULL
);
GO

-- Composición | Intermedia N:M: Tabla intermedia Activo ↔ Componente (relación COMPONE_HW).
CREATE TABLE [dbo].[COMPOSICION_HW] (
    [id] INT IDENTITY(1,1) NOT NULL CONSTRAINT [PK_COMPOSICION_HW] PRIMARY KEY,
    [activo_id] INT NOT NULL,
    [componente_id] INT NOT NULL,
    [cantidad] INT NOT NULL CONSTRAINT [DF_COMPOSICION_HW_cantidad] DEFAULT (1),
    [ubicacion] VARCHAR(100) NULL,
    [serial_componente] VARCHAR(100) NULL,
    [fecha_instalacion] DATE NULL,
    [observacion] VARCHAR(MAX) NULL,
    [created_at] DATETIME2 NOT NULL CONSTRAINT [DF_COMPOSICION_HW_created_at] DEFAULT (SYSUTCDATETIME()),
    [created_by] INT NULL,
    [updated_at] DATETIME2 NULL,
    [updated_by] INT NULL,
    [deleted_at] DATETIME2 NULL,
    [deleted_by] INT NULL,
    [ip_origen] VARCHAR(45) NULL,
    [user_agent] VARCHAR(500) NULL
);
GO

-- Composición | Intermedia N:M: Tabla intermedia Activo ↔ Software (relación COMPONE_SW).
CREATE TABLE [dbo].[COMPOSICION_SW] (
    [id] INT IDENTITY(1,1) NOT NULL CONSTRAINT [PK_COMPOSICION_SW] PRIMARY KEY,
    [activo_id] INT NOT NULL,
    [software_id] INT NOT NULL,
    [version_instalada] VARCHAR(50) NULL,
    [licencia] VARCHAR(150) NULL,
    [ruta_instalador] VARCHAR(MAX) NULL,
    [fecha_instalacion] DATE NULL,
    [observacion] VARCHAR(MAX) NULL,
    [created_at] DATETIME2 NOT NULL CONSTRAINT [DF_COMPOSICION_SW_created_at] DEFAULT (SYSUTCDATETIME()),
    [created_by] INT NULL,
    [updated_at] DATETIME2 NULL,
    [updated_by] INT NULL,
    [deleted_at] DATETIME2 NULL,
    [deleted_by] INT NULL,
    [ip_origen] VARCHAR(45) NULL,
    [user_agent] VARCHAR(500) NULL
);
GO

-- Asignación | Maestro: Acta/cabecera de entrega de activos a un empleado, con snapshot de RRHH.
CREATE TABLE [dbo].[ASIGNACION] (
    [id] INT IDENTITY(1,1) NOT NULL CONSTRAINT [PK_ASIGNACION] PRIMARY KEY,
    [codigo] VARCHAR(30) NOT NULL,
    [fecha_asignacion] DATETIME2 NOT NULL CONSTRAINT [DF_ASIGNACION_fecha_asignacion] DEFAULT (SYSUTCDATETIME()),
    [fecha_aceptacion] DATETIME2 NULL,
    [acta] VARCHAR(150) NULL,
    [empleado_id] INT NOT NULL,
    [cedula_empleado] VARCHAR(30) NOT NULL,
    [tipo_asginacion_id] INT NOT NULL DEFAULT 1,
    [tecnico_id] INT NULL,
    [estado] VARCHAR(30) NOT NULL CONSTRAINT [DF_ASIGNACION_estado] DEFAULT ('Pendiente'),
    [observacion] VARCHAR(MAX) NULL,
    [created_at] DATETIME2 NOT NULL CONSTRAINT [DF_ASIGNACION_created_at] DEFAULT (SYSUTCDATETIME()),
    [created_by] INT NULL,
    [updated_at] DATETIME2 NULL,
    [updated_by] INT NULL,
    [deleted_at] DATETIME2 NULL,
    [deleted_by] INT NULL,
    [ip_origen] VARCHAR(45) NULL,
    [user_agent] VARCHAR(500) NULL
);
GO

-- Asignación | Detalle 1:N: Dirección(es) asociadas a una asignación.
CREATE TABLE [dbo].[DIRECCION_ASIGNACION] (
    [id] INT IDENTITY(1,1) NOT NULL CONSTRAINT [PK_DIRECCION_ASIGNACION] PRIMARY KEY,
    [asignacion_id] INT NOT NULL,
    [direccion] VARCHAR(255) NOT NULL,
    [created_at] DATETIME2 NOT NULL CONSTRAINT [DF_DIRECCION_ASIGNACION_created_at] DEFAULT (SYSUTCDATETIME()),
    [created_by] INT NULL,
    [updated_at] DATETIME2 NULL,
    [updated_by] INT NULL,
    [deleted_at] DATETIME2 NULL,
    [deleted_by] INT NULL,
    [ip_origen] VARCHAR(45) NULL,
    [user_agent] VARCHAR(500) NULL
);
GO

-- Asignación | Intermedia N:M: Tabla intermedia Asignación ↔ Activo (relación DETALLA): activos entregados en el acta.
CREATE TABLE [dbo].[DETALLE_ASIGNACION] (
    [id] INT IDENTITY(1,1) NOT NULL CONSTRAINT [PK_DETALLE_ASIGNACION] PRIMARY KEY,
    [activo_id] INT NOT NULL,
    [asignacion_id] INT NOT NULL,
    [observacion] VARCHAR(MAX) NULL,
    [created_at] DATETIME2 NOT NULL CONSTRAINT [DF_DETALLE_ASIGNACION_created_at] DEFAULT (SYSUTCDATETIME()),
    [created_by] INT NULL,
    [updated_at] DATETIME2 NULL,
    [updated_by] INT NULL,
    [deleted_at] DATETIME2 NULL,
    [deleted_by] INT NULL,
    [ip_origen] VARCHAR(45) NULL,
    [user_agent] VARCHAR(500) NULL
);
GO

-- Asignación | Intermedia N:M: Tabla intermedia Puesto de trabajo ↔ Activo (relación ASIGNA_PUESTO).
CREATE TABLE [dbo].[DETALLE_PUESTOS_TRABAJO] (
    [id] INT IDENTITY(1,1) NOT NULL CONSTRAINT [PK_DETALLE_PUESTOS_TRABAJO] PRIMARY KEY,
    [puesto_id] INT NOT NULL,
    [activo_id] INT NOT NULL,
    [observacion] VARCHAR(MAX) NULL,
    [created_at] DATETIME2 NOT NULL CONSTRAINT [DF_DETALLE_PUESTOS_TRABAJO_created_at] DEFAULT (SYSUTCDATETIME()),
    [created_by] INT NULL,
    [updated_at] DATETIME2 NULL,
    [updated_by] INT NULL,
    [deleted_at] DATETIME2 NULL,
    [deleted_by] INT NULL,
    [ip_origen] VARCHAR(45) NULL,
    [user_agent] VARCHAR(500) NULL
);
GO

-- Mantenimiento | Maestro: Orden de mantenimiento sobre un activo.
CREATE TABLE [dbo].[MANTENIMIENTO] (
    [id] INT IDENTITY(1,1) NOT NULL CONSTRAINT [PK_MANTENIMIENTO] PRIMARY KEY,
    [fecha_programacion] DATETIME2 NULL,
    [fecha_realizacion] DATETIME2 NULL,
    [es_programado] BIT NOT NULL CONSTRAINT [DF_MANTENIMIENTO_es_programado] DEFAULT (0),
    [activo_id] INT NOT NULL,
    [tecnico_asignador_id] INT NULL,
    [tecnico_responsable_id] INT NULL,
    [tipo_mantenimiento_id] INT NOT NULL,
    [estado_man_id] INT NOT NULL,
    [tiene_caso] BIT NOT NULL CONSTRAINT [DF_MANTENIMIENTO_tiene_caso] DEFAULT (0),
    [observacion] VARCHAR(MAX) NULL,
    [created_at] DATETIME2 NOT NULL CONSTRAINT [DF_MANTENIMIENTO_created_at] DEFAULT (SYSUTCDATETIME()),
    [created_by] INT NULL,
    [updated_at] DATETIME2 NULL,
    [updated_by] INT NULL,
    [deleted_at] DATETIME2 NULL,
    [deleted_by] INT NULL,
    [ip_origen] VARCHAR(45) NULL,
    [user_agent] VARCHAR(500) NULL
);
GO

-- Mantenimiento | Detalle 1:N: Avances, evidencias y detalles de una orden de mantenimiento.
CREATE TABLE [dbo].[DETALLE_MANTENIMIENTO] (
    [id] INT IDENTITY(1,1) NOT NULL CONSTRAINT [PK_DETALLE_MANTENIMIENTO] PRIMARY KEY,
    [mantenimiento_id] INT NOT NULL,
    [detalle_mantenimiento] VARCHAR(MAX) NOT NULL,
    [fecha] DATETIME2 NULL CONSTRAINT [DF_DETALLE_MANTENIMIENTO_fecha] DEFAULT (SYSUTCDATETIME()),
    [evidencia_foto_ruta] VARCHAR(MAX) NULL,
    [created_at] DATETIME2 NOT NULL CONSTRAINT [DF_DETALLE_MANTENIMIENTO_created_at] DEFAULT (SYSUTCDATETIME()),
    [created_by] INT NULL,
    [updated_at] DATETIME2 NULL,
    [updated_by] INT NULL,
    [deleted_at] DATETIME2 NULL,
    [deleted_by] INT NULL,
    [ip_origen] VARCHAR(45) NULL,
    [user_agent] VARCHAR(500) NULL
);
GO

-- ---------------------------------------------------------------------
-- CLAVES FORÁNEAS
-- ---------------------------------------------------------------------
ALTER TABLE [dbo].[MODELO_ACTIVO] ADD CONSTRAINT [FK_MODELO_ACTIVO_marca_id] FOREIGN KEY ([marca_id]) REFERENCES [dbo].[MARCA_ACTIVO]([id]);
GO
ALTER TABLE [dbo].[USUARIO_APP] ADD CONSTRAINT [FK_USUARIO_APP_empleado_ref_id] FOREIGN KEY ([empleado_ref_id]) REFERENCES [dbo].[EMPLEADO_REF]([id]);
GO
ALTER TABLE [dbo].[AREAS_SEDE] ADD CONSTRAINT [FK_AREAS_SEDE_sede_ref_id] FOREIGN KEY ([sede_ref_id]) REFERENCES [dbo].[SEDES_REF]([id]);
GO
ALTER TABLE [dbo].[PUESTOS_TRABAJO] ADD CONSTRAINT [FK_PUESTOS_TRABAJO_area_sede_id] FOREIGN KEY ([area_sede_id]) REFERENCES [dbo].[AREAS_SEDE]([id]);
GO
ALTER TABLE [dbo].[ACTIVO] ADD CONSTRAINT [FK_ACTIVO_tipo_id] FOREIGN KEY ([tipo_id]) REFERENCES [dbo].[TIPO_ACTIVO]([id]);
GO
ALTER TABLE [dbo].[ACTIVO] ADD CONSTRAINT [FK_ACTIVO_modelo_id] FOREIGN KEY ([modelo_id]) REFERENCES [dbo].[MODELO_ACTIVO]([id]);
GO
ALTER TABLE [dbo].[ACTIVO] ADD CONSTRAINT [FK_ACTIVO_sede_ref_id] FOREIGN KEY ([sede_ref_id]) REFERENCES [dbo].[SEDES_REF]([id]);
GO
ALTER TABLE [dbo].[ACTIVO] ADD CONSTRAINT [FK_ACTIVO_estado_id] FOREIGN KEY ([estado_id]) REFERENCES [dbo].[ESTADO_ACTIVO]([id]);
GO
ALTER TABLE [dbo].[ACTIVO] ADD CONSTRAINT [FK_ACTIVO_tecnico_id] FOREIGN KEY ([tecnico_id]) REFERENCES [dbo].[USUARIO_APP]([id]);
GO
ALTER TABLE [dbo].[COMPUTADOR] ADD CONSTRAINT [FK_COMPUTADOR_activo_id] FOREIGN KEY ([activo_id]) REFERENCES [dbo].[ACTIVO]([id]) ON DELETE CASCADE ON UPDATE CASCADE;
GO
ALTER TABLE [dbo].[ROUTER] ADD CONSTRAINT [FK_ROUTER_activo_id] FOREIGN KEY ([activo_id]) REFERENCES [dbo].[ACTIVO]([id]) ON DELETE CASCADE ON UPDATE CASCADE;
GO
ALTER TABLE [dbo].[SWITCH] ADD CONSTRAINT [FK_SWITCH_activo_id] FOREIGN KEY ([activo_id]) REFERENCES [dbo].[ACTIVO]([id]) ON DELETE CASCADE ON UPDATE CASCADE;
GO
ALTER TABLE [dbo].[FIREWALL] ADD CONSTRAINT [FK_FIREWALL_activo_id] FOREIGN KEY ([activo_id]) REFERENCES [dbo].[ACTIVO]([id]) ON DELETE CASCADE ON UPDATE CASCADE;
GO
ALTER TABLE [dbo].[TECLADO] ADD CONSTRAINT [FK_TECLADO_activo_id] FOREIGN KEY ([activo_id]) REFERENCES [dbo].[ACTIVO]([id]) ON DELETE CASCADE ON UPDATE CASCADE;
GO
ALTER TABLE [dbo].[MOUSE] ADD CONSTRAINT [FK_MOUSE_activo_id] FOREIGN KEY ([activo_id]) REFERENCES [dbo].[ACTIVO]([id]) ON DELETE CASCADE ON UPDATE CASCADE;
GO
ALTER TABLE [dbo].[MONITOR] ADD CONSTRAINT [FK_MONITOR_activo_id] FOREIGN KEY ([activo_id]) REFERENCES [dbo].[ACTIVO]([id]) ON DELETE CASCADE ON UPDATE CASCADE;
GO
ALTER TABLE [dbo].[USB] ADD CONSTRAINT [FK_USB_activo_id] FOREIGN KEY ([activo_id]) REFERENCES [dbo].[ACTIVO]([id]) ON DELETE CASCADE ON UPDATE CASCADE;
GO
ALTER TABLE [dbo].[USB] ADD CONSTRAINT [FK_USB_velocidad_id] FOREIGN KEY ([velocidad_id]) REFERENCES [dbo].[VELOCIDAD]([id]);
GO
ALTER TABLE [dbo].[USB] ADD CONSTRAINT [FK_USB_capacidad_id] FOREIGN KEY ([capacidad_id]) REFERENCES [dbo].[CAPACIDAD]([id]);
GO
ALTER TABLE [dbo].[COMPONENTE] ADD CONSTRAINT [FK_COMPONENTE_tipo_componente_id] FOREIGN KEY ([tipo_componente_id]) REFERENCES [dbo].[TIPO_COMPONENTE]([id]);
GO
ALTER TABLE [dbo].[COMPONENTE] ADD CONSTRAINT [FK_COMPONENTE_marca_id] FOREIGN KEY ([marca_id]) REFERENCES [dbo].[MARCA_ACTIVO]([id]);
GO
ALTER TABLE [dbo].[COMPONENTE] ADD CONSTRAINT [FK_COMPONENTE_velocidad_id] FOREIGN KEY ([velocidad_id]) REFERENCES [dbo].[VELOCIDAD]([id]);
GO
ALTER TABLE [dbo].[COMPONENTE] ADD CONSTRAINT [FK_COMPONENTE_capacidad_id] FOREIGN KEY ([capacidad_id]) REFERENCES [dbo].[CAPACIDAD]([id]);
GO
ALTER TABLE [dbo].[SOFTWARE] ADD CONSTRAINT [FK_SOFTWARE_tipo_software_id] FOREIGN KEY ([tipo_software_id]) REFERENCES [dbo].[TIPO_SOFTWARE]([id]);
GO
ALTER TABLE [dbo].[COMPOSICION_HW] ADD CONSTRAINT [FK_COMPOSICION_HW_activo_id] FOREIGN KEY ([activo_id]) REFERENCES [dbo].[ACTIVO]([id]) ON DELETE CASCADE ON UPDATE CASCADE;
GO
ALTER TABLE [dbo].[COMPOSICION_HW] ADD CONSTRAINT [FK_COMPOSICION_HW_componente_id] FOREIGN KEY ([componente_id]) REFERENCES [dbo].[COMPONENTE]([id]) ON DELETE CASCADE ON UPDATE CASCADE;
GO
ALTER TABLE [dbo].[COMPOSICION_SW] ADD CONSTRAINT [FK_COMPOSICION_SW_activo_id] FOREIGN KEY ([activo_id]) REFERENCES [dbo].[ACTIVO]([id]) ON DELETE CASCADE ON UPDATE CASCADE;
GO
ALTER TABLE [dbo].[COMPOSICION_SW] ADD CONSTRAINT [FK_COMPOSICION_SW_software_id] FOREIGN KEY ([software_id]) REFERENCES [dbo].[SOFTWARE]([id]) ON DELETE CASCADE ON UPDATE CASCADE;
GO
ALTER TABLE [dbo].[ASIGNACION] ADD CONSTRAINT [FK_ASIGNACION_empleado_id] FOREIGN KEY ([empleado_id]) REFERENCES [dbo].[EMPLEADO_REF]([id]);
GO
ALTER TABLE [dbo].[ASIGNACION] ADD CONSTRAINT [FK_ASIGNACION_tecnico_id] FOREIGN KEY ([tecnico_id]) REFERENCES [dbo].[USUARIO_APP]([id]);
GO
ALTER TABLE [dbo].[DIRECCION_ASIGNACION] ADD CONSTRAINT [FK_DIRECCION_ASIGNACION_asignacion_id] FOREIGN KEY ([asignacion_id]) REFERENCES [dbo].[ASIGNACION]([id]) ON DELETE CASCADE ON UPDATE CASCADE;
GO
ALTER TABLE [dbo].[DETALLE_ASIGNACION] ADD CONSTRAINT [FK_DETALLE_ASIGNACION_activo_id] FOREIGN KEY ([activo_id]) REFERENCES [dbo].[ACTIVO]([id]);
GO
ALTER TABLE [dbo].[DETALLE_ASIGNACION] ADD CONSTRAINT [FK_DETALLE_ASIGNACION_asignacion_id] FOREIGN KEY ([asignacion_id]) REFERENCES [dbo].[ASIGNACION]([id]) ON DELETE CASCADE ON UPDATE CASCADE;
GO
ALTER TABLE [dbo].[DETALLE_PUESTOS_TRABAJO] ADD CONSTRAINT [FK_DETALLE_PUESTOS_TRABAJO_puesto_id] FOREIGN KEY ([puesto_id]) REFERENCES [dbo].[PUESTOS_TRABAJO]([id]) ON DELETE CASCADE ON UPDATE CASCADE;
GO
ALTER TABLE [dbo].[DETALLE_PUESTOS_TRABAJO] ADD CONSTRAINT [FK_DETALLE_PUESTOS_TRABAJO_activo_id] FOREIGN KEY ([activo_id]) REFERENCES [dbo].[ACTIVO]([id]);
GO
ALTER TABLE [dbo].[MANTENIMIENTO] ADD CONSTRAINT [FK_MANTENIMIENTO_activo_id] FOREIGN KEY ([activo_id]) REFERENCES [dbo].[ACTIVO]([id]);
GO
ALTER TABLE [dbo].[MANTENIMIENTO] ADD CONSTRAINT [FK_MANTENIMIENTO_tecnico_asignador_id] FOREIGN KEY ([tecnico_asignador_id]) REFERENCES [dbo].[USUARIO_APP]([id]);
GO
ALTER TABLE [dbo].[MANTENIMIENTO] ADD CONSTRAINT [FK_MANTENIMIENTO_tecnico_responsable_id] FOREIGN KEY ([tecnico_responsable_id]) REFERENCES [dbo].[USUARIO_APP]([id]);
GO
ALTER TABLE [dbo].[MANTENIMIENTO] ADD CONSTRAINT [FK_MANTENIMIENTO_tipo_mantenimiento_id] FOREIGN KEY ([tipo_mantenimiento_id]) REFERENCES [dbo].[TIPO_MANTENIMIENTO]([id]);
GO
ALTER TABLE [dbo].[MANTENIMIENTO] ADD CONSTRAINT [FK_MANTENIMIENTO_estado_man_id] FOREIGN KEY ([estado_man_id]) REFERENCES [dbo].[ESTADO_MANTENIMIENTO]([id]);
GO
ALTER TABLE [dbo].[DETALLE_MANTENIMIENTO] ADD CONSTRAINT [FK_DETALLE_MANTENIMIENTO_mantenimiento_id] FOREIGN KEY ([mantenimiento_id]) REFERENCES [dbo].[MANTENIMIENTO]([id]) ON DELETE CASCADE ON UPDATE CASCADE;
GO

-- ---------------------------------------------------------------------
-- UNIQUE, CHECK E ÍNDICES
-- ---------------------------------------------------------------------
ALTER TABLE [dbo].[TIPO_ACTIVO] ADD CONSTRAINT [UQ_TIPO_ACTIVO_tipo_activo] UNIQUE ([tipo_activo]);
GO
ALTER TABLE [dbo].[ESTADO_ACTIVO] ADD CONSTRAINT [UQ_ESTADO_ACTIVO_estado_activo] UNIQUE ([estado_activo]);
GO
ALTER TABLE [dbo].[MARCA_ACTIVO] ADD CONSTRAINT [UQ_MARCA_ACTIVO_marca_activo] UNIQUE ([marca_activo]);
GO
ALTER TABLE [dbo].[MODELO_ACTIVO] ADD CONSTRAINT [UQ_MODELO_ACTIVO_1] UNIQUE ([marca_id], [modelo_activo]);
GO
ALTER TABLE [dbo].[VELOCIDAD] ADD CONSTRAINT [UQ_VELOCIDAD_nombre] UNIQUE ([nombre]);
GO
ALTER TABLE [dbo].[CAPACIDAD] ADD CONSTRAINT [UQ_CAPACIDAD_1] UNIQUE ([valor], [unidad]);
GO
ALTER TABLE [dbo].[TIPO_COMPONENTE] ADD CONSTRAINT [UQ_TIPO_COMPONENTE_nombre] UNIQUE ([nombre]);
GO
ALTER TABLE [dbo].[TIPO_SOFTWARE] ADD CONSTRAINT [UQ_TIPO_SOFTWARE_nombre] UNIQUE ([nombre]);
GO
ALTER TABLE [dbo].[TIPO_MANTENIMIENTO] ADD CONSTRAINT [UQ_TIPO_MANTENIMIENTO_tipo_mantenimiento] UNIQUE ([tipo_mantenimiento]);
GO
ALTER TABLE [dbo].[ESTADO_MANTENIMIENTO] ADD CONSTRAINT [UQ_ESTADO_MANTENIMIENTO_estado_mantenimiento] UNIQUE ([estado_mantenimiento]);
GO
ALTER TABLE [dbo].[EMPLEADO_REF] ADD CONSTRAINT [UQ_EMPLEADO_REF_id_persona_externa] UNIQUE ([id_persona_externa]);
GO
CREATE INDEX [IX_EMPLEADO_REF_numero_documento] ON [dbo].[EMPLEADO_REF] ([numero_documento]);
GO
CREATE INDEX [IX_EMPLEADO_REF_activo] ON [dbo].[EMPLEADO_REF] ([activo]);
GO
ALTER TABLE [dbo].[USUARIO_APP] ADD CONSTRAINT [UQ_USUARIO_APP_usuario] UNIQUE ([usuario]);
GO
ALTER TABLE [dbo].[SEDES_REF] ADD CONSTRAINT [UQ_SEDES_REF_nombre] UNIQUE ([nombre]);
GO
ALTER TABLE [dbo].[AREAS_SEDE] ADD CONSTRAINT [UQ_AREAS_SEDE_area_se] UNIQUE ([area_se]);
GO
ALTER TABLE [dbo].[PUESTOS_TRABAJO] ADD CONSTRAINT [UQ_PUESTOS_TRABAJO_1] UNIQUE ([puesto], [area_sede_id]);
GO
CREATE UNIQUE INDEX [UQ_ACTIVO_serial] ON [dbo].[ACTIVO] ([serial]) WHERE [serial] IS NOT NULL;
GO
CREATE UNIQUE INDEX [UQ_ACTIVO_placa] ON [dbo].[ACTIVO] ([placa]) WHERE [placa] IS NOT NULL;
GO
CREATE INDEX [IX_ACTIVO_tipo_id] ON [dbo].[ACTIVO] ([tipo_id]);
GO
CREATE INDEX [IX_ACTIVO_estado_id] ON [dbo].[ACTIVO] ([estado_id]);
GO
CREATE INDEX [IX_ACTIVO_tecnico_id] ON [dbo].[ACTIVO] ([tecnico_id]);
GO
CREATE INDEX [IX_COMPONENTE_tipo_componente_id] ON [dbo].[COMPONENTE] ([tipo_componente_id]);
GO
CREATE UNIQUE INDEX [UQ_SOFTWARE_1] ON [dbo].[SOFTWARE] ([nombre], [version]) WHERE [version] IS NOT NULL;
GO
CREATE UNIQUE INDEX [UQ_COMPOSICION_HW_1] ON [dbo].[COMPOSICION_HW] ([activo_id], [componente_id], [ubicacion]) WHERE [ubicacion] IS NOT NULL;
GO
CREATE INDEX [IX_COMPOSICION_HW_activo_id] ON [dbo].[COMPOSICION_HW] ([activo_id]);
GO
CREATE INDEX [IX_COMPOSICION_HW_componente_id] ON [dbo].[COMPOSICION_HW] ([componente_id]);
GO
ALTER TABLE [dbo].[COMPOSICION_SW] ADD CONSTRAINT [UQ_COMPOSICION_SW_1] UNIQUE ([activo_id], [software_id]);
GO
CREATE INDEX [IX_COMPOSICION_SW_activo_id] ON [dbo].[COMPOSICION_SW] ([activo_id]);
GO
CREATE INDEX [IX_COMPOSICION_SW_software_id] ON [dbo].[COMPOSICION_SW] ([software_id]);
GO
ALTER TABLE [dbo].[ASIGNACION] ADD CONSTRAINT [UQ_ASIGNACION_codigo] UNIQUE ([codigo]);
GO
CREATE INDEX [IX_ASIGNACION_empleado_id] ON [dbo].[ASIGNACION] ([empleado_id]);
GO
CREATE INDEX [IX_ASIGNACION_fecha_asignacion] ON [dbo].[ASIGNACION] ([fecha_asignacion]);
GO
CREATE INDEX [IX_ASIGNACION_estado] ON [dbo].[ASIGNACION] ([estado]);
GO
CREATE INDEX [IX_DIRECCION_ASIGNACION_asignacion_id] ON [dbo].[DIRECCION_ASIGNACION] ([asignacion_id]);
GO
ALTER TABLE [dbo].[DETALLE_ASIGNACION] ADD CONSTRAINT [UQ_DETALLE_ASIGNACION_1] UNIQUE ([activo_id], [asignacion_id]);
GO
CREATE INDEX [IX_DETALLE_ASIGNACION_asignacion_id] ON [dbo].[DETALLE_ASIGNACION] ([asignacion_id]);
GO
CREATE INDEX [IX_DETALLE_ASIGNACION_activo_id] ON [dbo].[DETALLE_ASIGNACION] ([activo_id]);
GO
ALTER TABLE [dbo].[DETALLE_PUESTOS_TRABAJO] ADD CONSTRAINT [UQ_DETALLE_PUESTOS_TRABAJO_1] UNIQUE ([puesto_id], [activo_id]);
GO
CREATE INDEX [IX_DETALLE_PUESTOS_TRABAJO_puesto_id] ON [dbo].[DETALLE_PUESTOS_TRABAJO] ([puesto_id]);
GO
CREATE INDEX [IX_DETALLE_PUESTOS_TRABAJO_activo_id] ON [dbo].[DETALLE_PUESTOS_TRABAJO] ([activo_id]);
GO
CREATE INDEX [IX_MANTENIMIENTO_activo_id] ON [dbo].[MANTENIMIENTO] ([activo_id]);
GO
CREATE INDEX [IX_MANTENIMIENTO_estado_man_id] ON [dbo].[MANTENIMIENTO] ([estado_man_id]);
GO
CREATE INDEX [IX_MANTENIMIENTO_fecha_programacion] ON [dbo].[MANTENIMIENTO] ([fecha_programacion]);
GO
CREATE INDEX [IX_DETALLE_MANTENIMIENTO_mantenimiento_id] ON [dbo].[DETALLE_MANTENIMIENTO] ([mantenimiento_id]);
GO

-- ---------------------------------------------------------------------
-- ÍNDICES DE APOYO A CLAVES FORÁNEAS
-- ---------------------------------------------------------------------
CREATE INDEX [IX_USUARIO_APP_empleado_ref_id] ON [dbo].[USUARIO_APP] ([empleado_ref_id]);
GO
CREATE INDEX [IX_AREAS_SEDE_sede_ref_id] ON [dbo].[AREAS_SEDE] ([sede_ref_id]);
GO
CREATE INDEX [IX_PUESTOS_TRABAJO_area_sede_id] ON [dbo].[PUESTOS_TRABAJO] ([area_sede_id]);
GO
CREATE INDEX [IX_ACTIVO_modelo_id] ON [dbo].[ACTIVO] ([modelo_id]);
GO
CREATE INDEX [IX_ACTIVO_sede_ref_id] ON [dbo].[ACTIVO] ([sede_ref_id]);
GO
CREATE INDEX [IX_USB_velocidad_id] ON [dbo].[USB] ([velocidad_id]);
GO
CREATE INDEX [IX_USB_capacidad_id] ON [dbo].[USB] ([capacidad_id]);
GO
CREATE INDEX [IX_COMPONENTE_marca_id] ON [dbo].[COMPONENTE] ([marca_id]);
GO
CREATE INDEX [IX_COMPONENTE_velocidad_id] ON [dbo].[COMPONENTE] ([velocidad_id]);
GO
CREATE INDEX [IX_COMPONENTE_capacidad_id] ON [dbo].[COMPONENTE] ([capacidad_id]);
GO
CREATE INDEX [IX_SOFTWARE_tipo_software_id] ON [dbo].[SOFTWARE] ([tipo_software_id]);
GO
CREATE INDEX [IX_ASIGNACION_tecnico_id] ON [dbo].[ASIGNACION] ([tecnico_id]);
GO
CREATE INDEX [IX_MANTENIMIENTO_tecnico_asignador_id] ON [dbo].[MANTENIMIENTO] ([tecnico_asignador_id]);
GO
CREATE INDEX [IX_MANTENIMIENTO_tecnico_responsable_id] ON [dbo].[MANTENIMIENTO] ([tecnico_responsable_id]);
GO
CREATE INDEX [IX_MANTENIMIENTO_tipo_mantenimiento_id] ON [dbo].[MANTENIMIENTO] ([tipo_mantenimiento_id]);
GO

-- ---------------------------------------------------------------------
-- REGLAS DE NEGOCIO (CHECK)
-- ---------------------------------------------------------------------
ALTER TABLE [dbo].[ASIGNACION] ADD CONSTRAINT [CK_ASIGNACION_FECHA_ACEPTACION]
    CHECK ([fecha_aceptacion] IS NULL OR [fecha_aceptacion] >= [fecha_asignacion]);
GO
ALTER TABLE [dbo].[ACTIVO] ADD CONSTRAINT [CK_ACTIVO_VALOR_COMPRA]
    CHECK ([valor_compra] IS NULL OR [valor_compra] >= 0);
GO
ALTER TABLE [dbo].[ACTIVO] ADD CONSTRAINT [CK_ACTIVO_VIDA_UTIL]
    CHECK ([vida_util_meses] IS NULL OR [vida_util_meses] > 0);
GO
ALTER TABLE [dbo].[CAPACIDAD] ADD CONSTRAINT [CK_CAPACIDAD_VALOR]
    CHECK ([valor] >= 0);
GO
ALTER TABLE [dbo].[VELOCIDAD] ADD CONSTRAINT [CK_VELOCIDAD_VALOR_ESTANDAR]
    CHECK ([valor_estandar] IS NULL OR [valor_estandar] >= 0);
GO
ALTER TABLE [dbo].[COMPOSICION_HW] ADD CONSTRAINT [CK_COMPOSICION_HW_CANTIDAD]
    CHECK ([cantidad] > 0);
GO
ALTER TABLE [dbo].[ROUTER] ADD CONSTRAINT [CK_ROUTER_NUMERO_PUERTOS]
    CHECK ([numero_puertos] IS NULL OR [numero_puertos] > 0);
GO
ALTER TABLE [dbo].[SWITCH] ADD CONSTRAINT [CK_SWITCH_NUMERO_PUERTOS]
    CHECK ([numero_puertos] IS NULL OR [numero_puertos] > 0);
GO
ALTER TABLE [dbo].[MONITOR] ADD CONSTRAINT [CK_MONITOR_FRECUENCIA]
    CHECK ([frecuencia_hz] IS NULL OR [frecuencia_hz] > 0);
GO
ALTER TABLE [dbo].[MONITOR] ADD CONSTRAINT [CK_MONITOR_TAMANO]
    CHECK ([tamano_pulgadas] IS NULL OR [tamano_pulgadas] > 0);
GO
ALTER TABLE [dbo].[MANTENIMIENTO] ADD CONSTRAINT [CK_MANTENIMIENTO_FECHAS]
    CHECK ([fecha_realizacion] IS NULL OR [fecha_programacion] IS NULL
           OR [fecha_realizacion] >= [fecha_programacion]);
GO

-- ---------------------------------------------------------------------
-- REGLA DE COMPONENTES
-- ---------------------------------------------------------------------
CREATE OR ALTER TRIGGER [dbo].[TRG_COMPONENTE_REGLA]
ON [dbo].[COMPONENTE]
AFTER INSERT, UPDATE
AS
BEGIN
    SET NOCOUNT ON;

    IF EXISTS (
        SELECT 1
        FROM INSERTED i
        JOIN [dbo].[TIPO_COMPONENTE] tc ON tc.id = i.tipo_componente_id
        WHERE tc.nombre LIKE 'Puerto%' AND i.capacidad_id IS NOT NULL
    )
        THROW 50001, 'Un Puerto no debe tener capacidad_id; use velocidad_id.', 1;

    IF EXISTS (
        SELECT 1
        FROM INSERTED i
        JOIN [dbo].[TIPO_COMPONENTE] tc ON tc.id = i.tipo_componente_id
        WHERE (tc.nombre LIKE 'Almacenamiento%' OR tc.nombre LIKE 'Memoria%')
          AND i.capacidad_id IS NULL
    )
        THROW 50002, 'Almacenamiento y memoria requieren capacidad_id.', 1;
END
GO

-- Fin del script.
