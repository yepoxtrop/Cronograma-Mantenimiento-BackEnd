/* ======================================================================
   Inventario_Core - DDL SQL Server (T-SQL)
   REFERENCE MIRROR: schema_inventario.sql (debe permanecer idéntico)
   DATE: 2026-12-02
   BY: Luis Sarmiento

   - Una sola base [Inventario_Core] con dos esquemas: [inventario] y
     [gestion_humana]. Ejecutar primero Rh_Schema.sql (crea [gestion_humana]).
   - NO existen tablas de proyección: EMPLEADO_REF y SEDES_REF se eliminan.
   - Única relación entre esquemas: [inventario].[ASIGNACION].[empleado_id] ->
     [gestion_humana].[PERSONA].[Id].
   - AREAS_SEDE es catálogo local sin sede; los IDs de sede se guardan como
     INT sin FK (no hay referencia a la tabla SEDES_REF).
   - Todas las tablas incluyen los campos de auditoría CreadoEn, CreadoPor,
     ActualizadoEn, ActualizadoPor, EliminadoEn, EliminadoPor, IpOrigen y
     AgenteUsuario.
   - TEXT del diagrama se implementa como VARCHAR(MAX) en SQL Server.
   - Ejecutar sobre una base NUEVA (CREATE TABLE sin IF NOT EXISTS).
   - Los INSERT de catálogos están en src/database/Insersts.sql.
   ====================================================================== */

/* Crear base de datos */
IF DB_ID(N'Inventario_Core') IS NULL
BEGIN
    CREATE DATABASE [Inventario_Core];
END
GO
USE [Inventario_Core];
GO

IF SCHEMA_ID(N'inventario') IS NULL
BEGIN
    EXEC(N'CREATE SCHEMA [inventario]');
END
GO

-- Configuraciones requeridas por los índices únicos filtrados.
SET ANSI_NULLS ON;
SET ANSI_PADDING ON;
SET ANSI_WARNINGS ON;
SET ARITHABORT ON;
SET CONCAT_NULL_YIELDS_NULL ON;
SET QUOTED_IDENTIFIER ON;
SET NUMERIC_ROUNDABORT OFF;
GO

/* ---------------------------------------------------------------------
    Tablas
   --------------------------------------------------------------------- */

-- Clasificación del activo (computador, router, switch, etc.).
CREATE TABLE [inventario].[TIPO_ACTIVO] (
    [id] INT IDENTITY(1,1) NOT NULL CONSTRAINT [PK_TIPO_ACTIVO] PRIMARY KEY,
    [tipo_activo] VARCHAR(100) NOT NULL,
    [observacion] VARCHAR(MAX) NULL,
    [CreadoEn] DATETIME2 NOT NULL CONSTRAINT [DF_TIPO_ACTIVO_CreadoEn] DEFAULT (SYSUTCDATETIME()),
    [CreadoPor] INT NULL,
    [ActualizadoEn] DATETIME2 NULL,
    [ActualizadoPor] INT NULL,
    [EliminadoEn] DATETIME2 NULL,
    [EliminadoPor] INT NULL,
    [IpOrigen] VARCHAR(45) NULL,
    [AgenteUsuario] VARCHAR(500) NULL
);
GO

-- Estado operativo del activo (disponible, asignado, en mantenimiento, etc.).
CREATE TABLE [inventario].[ESTADO_ACTIVO] (
    [id] INT IDENTITY(1,1) NOT NULL CONSTRAINT [PK_ESTADO_ACTIVO] PRIMARY KEY,
    [estado_activo] VARCHAR(100) NOT NULL,
    [observacion] VARCHAR(MAX) NULL,
    [CreadoEn] DATETIME2 NOT NULL CONSTRAINT [DF_ESTADO_ACTIVO_CreadoEn] DEFAULT (SYSUTCDATETIME()),
    [CreadoPor] INT NULL,
    [ActualizadoEn] DATETIME2 NULL,
    [ActualizadoPor] INT NULL,
    [EliminadoEn] DATETIME2 NULL,
    [EliminadoPor] INT NULL,
    [IpOrigen] VARCHAR(45) NULL,
    [AgenteUsuario] VARCHAR(500) NULL
);
GO

-- Marcas de activos y componentes.
CREATE TABLE [inventario].[MARCA_ACTIVO] (
    [id] INT IDENTITY(1,1) NOT NULL CONSTRAINT [PK_MARCA_ACTIVO] PRIMARY KEY,
    [marca_activo] VARCHAR(100) NOT NULL,
    [observacion] VARCHAR(MAX) NULL,
    [CreadoEn] DATETIME2 NOT NULL CONSTRAINT [DF_MARCA_ACTIVO_CreadoEn] DEFAULT (SYSUTCDATETIME()),
    [CreadoPor] INT NULL,
    [ActualizadoEn] DATETIME2 NULL,
    [ActualizadoPor] INT NULL,
    [EliminadoEn] DATETIME2 NULL,
    [EliminadoPor] INT NULL,
    [IpOrigen] VARCHAR(45) NULL,
    [AgenteUsuario] VARCHAR(500) NULL
);
GO

-- Modelo de activo, siempre asociado a una marca.
CREATE TABLE [inventario].[MODELO_ACTIVO] (
    [id] INT IDENTITY(1,1) NOT NULL CONSTRAINT [PK_MODELO_ACTIVO] PRIMARY KEY,
    [marca_id] INT NOT NULL,
    [modelo_activo] VARCHAR(150) NOT NULL,
    [observacion] VARCHAR(MAX) NULL,
    [CreadoEn] DATETIME2 NOT NULL CONSTRAINT [DF_MODELO_ACTIVO_CreadoEn] DEFAULT (SYSUTCDATETIME()),
    [CreadoPor] INT NULL,
    [ActualizadoEn] DATETIME2 NULL,
    [ActualizadoPor] INT NULL,
    [EliminadoEn] DATETIME2 NULL,
    [EliminadoPor] INT NULL,
    [IpOrigen] VARCHAR(45) NULL,
    [AgenteUsuario] VARCHAR(500) NULL
);
GO

-- Estándares discretos de velocidad de buses, puertos, enlaces y memoria.
CREATE TABLE [inventario].[VELOCIDAD] (
    [id] INT IDENTITY(1,1) NOT NULL CONSTRAINT [PK_VELOCIDAD] PRIMARY KEY,
    [nombre] VARCHAR(100) NOT NULL,
    [valor_estandar] DECIMAL(12,2) NULL,
    [unidad] VARCHAR(10) NULL,
    [categoria] VARCHAR(20) NULL,
    [observacion] VARCHAR(MAX) NULL,
    [CreadoEn] DATETIME2 NOT NULL CONSTRAINT [DF_VELOCIDAD_CreadoEn] DEFAULT (SYSUTCDATETIME()),
    [CreadoPor] INT NULL,
    [ActualizadoEn] DATETIME2 NULL,
    [ActualizadoPor] INT NULL,
    [EliminadoEn] DATETIME2 NULL,
    [EliminadoPor] INT NULL,
    [IpOrigen] VARCHAR(45) NULL,
    [AgenteUsuario] VARCHAR(500) NULL
);
GO

-- Capacidad continua expressada como valor + unidad (RAM, disco, USB).
CREATE TABLE [inventario].[CAPACIDAD] (
    [id] INT IDENTITY(1,1) NOT NULL CONSTRAINT [PK_CAPACIDAD] PRIMARY KEY,
    [valor] DECIMAL(12,2) NOT NULL,
    [unidad] VARCHAR(10) NOT NULL,
    [descripcion] VARCHAR(150) NULL,
    [CreadoEn] DATETIME2 NOT NULL CONSTRAINT [DF_CAPACIDAD_CreadoEn] DEFAULT (SYSUTCDATETIME()),
    [CreadoPor] INT NULL,
    [ActualizadoEn] DATETIME2 NULL,
    [ActualizadoPor] INT NULL,
    [EliminadoEn] DATETIME2 NULL,
    [EliminadoPor] INT NULL,
    [IpOrigen] VARCHAR(45) NULL,
    [AgenteUsuario] VARCHAR(500) NULL
);
GO

-- Tipos de componentes HW, incluidos los puertos físicos/lógicos.
CREATE TABLE [inventario].[TIPO_COMPONENTE] (
    [id] INT IDENTITY(1,1) NOT NULL CONSTRAINT [PK_TIPO_COMPONENTE] PRIMARY KEY,
    [nombre] VARCHAR(100) NOT NULL,
    [observacion] VARCHAR(MAX) NULL,
    [CreadoEn] DATETIME2 NOT NULL CONSTRAINT [DF_TIPO_COMPONENTE_CreadoEn] DEFAULT (SYSUTCDATETIME()),
    [CreadoPor] INT NULL,
    [ActualizadoEn] DATETIME2 NULL,
    [ActualizadoPor] INT NULL,
    [EliminadoEn] DATETIME2 NULL,
    [EliminadoPor] INT NULL,
    [IpOrigen] VARCHAR(45) NULL,
    [AgenteUsuario] VARCHAR(500) NULL
);
GO

-- Tipos de software instalado en los activos.
CREATE TABLE [inventario].[TIPO_SOFTWARE] (
    [id] INT IDENTITY(1,1) NOT NULL CONSTRAINT [PK_TIPO_SOFTWARE] PRIMARY KEY,
    [nombre] VARCHAR(100) NOT NULL,
    [observacion] VARCHAR(MAX) NULL,
    [CreadoEn] DATETIME2 NOT NULL CONSTRAINT [DF_TIPO_SOFTWARE_CreadoEn] DEFAULT (SYSUTCDATETIME()),
    [CreadoPor] INT NULL,
    [ActualizadoEn] DATETIME2 NULL,
    [ActualizadoPor] INT NULL,
    [EliminadoEn] DATETIME2 NULL,
    [EliminadoPor] INT NULL,
    [IpOrigen] VARCHAR(45) NULL,
    [AgenteUsuario] VARCHAR(500) NULL
);
GO

-- Tipos de mantenimiento (preventivo, correctivo, predictivo).
CREATE TABLE [inventario].[TIPO_MANTENIMIENTO] (
    [id] INT IDENTITY(1,1) NOT NULL CONSTRAINT [PK_TIPO_MANTENIMIENTO] PRIMARY KEY,
    [tipo_mantenimiento] VARCHAR(100) NOT NULL,
    [observacion] VARCHAR(MAX) NULL,
    [CreadoEn] DATETIME2 NOT NULL CONSTRAINT [DF_TIPO_MANTENIMIENTO_CreadoEn] DEFAULT (SYSUTCDATETIME()),
    [CreadoPor] INT NULL,
    [ActualizadoEn] DATETIME2 NULL,
    [ActualizadoPor] INT NULL,
    [EliminadoEn] DATETIME2 NULL,
    [EliminadoPor] INT NULL,
    [IpOrigen] VARCHAR(45) NULL,
    [AgenteUsuario] VARCHAR(500) NULL
);
GO

-- Estados de la orden de mantenimiento.
CREATE TABLE [inventario].[ESTADO_MANTENIMIENTO] (
    [id] INT IDENTITY(1,1) NOT NULL CONSTRAINT [PK_ESTADO_MANTENIMIENTO] PRIMARY KEY,
    [estado_mantenimiento] VARCHAR(100) NOT NULL,
    [observacion] VARCHAR(MAX) NULL,
    [CreadoEn] DATETIME2 NOT NULL CONSTRAINT [DF_ESTADO_MANTENIMIENTO_CreadoEn] DEFAULT (SYSUTCDATETIME()),
    [CreadoPor] INT NULL,
    [ActualizadoEn] DATETIME2 NULL,
    [ActualizadoPor] INT NULL,
    [EliminadoEn] DATETIME2 NULL,
    [EliminadoPor] INT NULL,
    [IpOrigen] VARCHAR(45) NULL,
    [AgenteUsuario] VARCHAR(500) NULL
);
GO

-- Usuario de la aplicación de inventario.
CREATE TABLE [inventario].[USUARIO_APP] (
    [id] INT IDENTITY(1,1) NOT NULL CONSTRAINT [PK_USUARIO_APP] PRIMARY KEY,
    [usuario] VARCHAR(100) NOT NULL,
    [email] VARCHAR(150) NULL,
    [rol] VARCHAR(30) NOT NULL,
    [activo] BIT NOT NULL CONSTRAINT [DF_USUARIO_APP_activo] DEFAULT (1),
    [CreadoEn] DATETIME2 NOT NULL CONSTRAINT [DF_USUARIO_APP_CreadoEn] DEFAULT (SYSUTCDATETIME()),
    [CreadoPor] INT NULL,
    [ActualizadoEn] DATETIME2 NULL,
    [ActualizadoPor] INT NULL,
    [EliminadoEn] DATETIME2 NULL,
    [EliminadoPor] INT NULL,
    [IpOrigen] VARCHAR(45) NULL,
    [AgenteUsuario] VARCHAR(500) NULL
);
GO

-- Área organizacional; agrupa puestos de trabajo.
CREATE TABLE [inventario].[AREAS_SEDE] (
    [id] INT IDENTITY(1,1) NOT NULL CONSTRAINT [PK_AREAS_SEDE] PRIMARY KEY,
    [area_se] VARCHAR(150) NOT NULL,
    [observacion] VARCHAR(MAX) NULL,
    [CreadoEn] DATETIME2 NOT NULL CONSTRAINT [DF_AREAS_SEDE_CreadoEn] DEFAULT (SYSUTCDATETIME()),
    [CreadoPor] INT NULL,
    [ActualizadoEn] DATETIME2 NULL,
    [ActualizadoPor] INT NULL,
    [EliminadoEn] DATETIME2 NULL,
    [EliminadoPor] INT NULL,
    [IpOrigen] VARCHAR(45) NULL,
    [AgenteUsuario] VARCHAR(500) NULL
);
GO

-- Puesto de trabajo definido dentro de un área/sede.
CREATE TABLE [inventario].[PUESTOS_TRABAJO] (
    [id] INT IDENTITY(1,1) NOT NULL CONSTRAINT [PK_PUESTOS_TRABAJO] PRIMARY KEY,
    [puesto] VARCHAR(150) NOT NULL,
    [area_sede_id] INT NOT NULL,
    [observacion] VARCHAR(MAX) NULL,
    [CreadoEn] DATETIME2 NOT NULL CONSTRAINT [DF_PUESTOS_TRABAJO_CreadoEn] DEFAULT (SYSUTCDATETIME()),
    [CreadoPor] INT NULL,
    [ActualizadoEn] DATETIME2 NULL,
    [ActualizadoPor] INT NULL,
    [EliminadoEn] DATETIME2 NULL,
    [EliminadoPor] INT NULL,
    [IpOrigen] VARCHAR(45) NULL,
    [AgenteUsuario] VARCHAR(500) NULL
);
GO

-- Núcleo del inventario: datos comunes a todos los tipos de activo TI.
CREATE TABLE [inventario].[ACTIVO] (
    [id] INT IDENTITY(1,1) NOT NULL CONSTRAINT [PK_ACTIVO] PRIMARY KEY,
    [tipo_id] INT NOT NULL,
    [modelo_id] INT NOT NULL,
    [descripcion] NVARCHAR(150) NULL,
    [serial] VARCHAR(100) NULL,
    [placa] VARCHAR(100) NOT NULL,
    [sede_id] INT NULL,
    [estado_id] INT NOT NULL,
    [esVisible] BIT NOT NULL CONSTRAINT [DF_ACTIVO_esVisible] DEFAULT (1),
    [observacion] NVARCHAR(MAX) NULL,
    [direccion_fotos_referencia] VARCHAR(MAX) NULL,
    [fecha_compra] DATE NULL,
    [valor_compra] DECIMAL(18,2) NULL,
    [vida_util_meses] INT NULL,
    [garantia_fin] DATE NULL,
    [CreadoEn] DATETIME2 NOT NULL CONSTRAINT [DF_ACTIVO_CreadoEn] DEFAULT (SYSUTCDATETIME()),
    [CreadoPor] INT NULL,
    [ActualizadoEn] DATETIME2 NULL,
    [ActualizadoPor] INT NULL,
    [EliminadoEn] DATETIME2 NULL,
    [EliminadoPor] INT NULL,
    [IpOrigen] VARCHAR(45) NULL,
    [AgenteUsuario] VARCHAR(500) NULL
);
GO

-- Datos propios de computadores (desktop, laptop, servidor).
CREATE TABLE [inventario].[COMPUTADOR] (
    [activo_id] INT NOT NULL CONSTRAINT [PK_COMPUTADOR] PRIMARY KEY,
    [direccion_ip] VARCHAR(45) NULL,
    [desktop_name] VARCHAR(150) NULL,
    [es_dominio] BIT NULL,
    [sistema_operativo] VARCHAR(100) NULL,
    [CreadoEn] DATETIME2 NOT NULL CONSTRAINT [DF_COMPUTADOR_CreadoEn] DEFAULT (SYSUTCDATETIME()),
    [CreadoPor] INT NULL,
    [ActualizadoEn] DATETIME2 NULL,
    [ActualizadoPor] INT NULL,
    [EliminadoEn] DATETIME2 NULL,
    [EliminadoPor] INT NULL,
    [IpOrigen] VARCHAR(45) NULL,
    [AgenteUsuario] VARCHAR(500) NULL
);
GO

-- Datos propios de routers.
CREATE TABLE [inventario].[ROUTER] (
    [activo_id] INT NOT NULL CONSTRAINT [PK_ROUTER] PRIMARY KEY,
    [firmware] VARCHAR(100) NULL,
    [tipo_wan] VARCHAR(100) NULL,
    [numero_puertos] INT NULL,
    [CreadoEn] DATETIME2 NOT NULL CONSTRAINT [DF_ROUTER_CreadoEn] DEFAULT (SYSUTCDATETIME()),
    [CreadoPor] INT NULL,
    [ActualizadoEn] DATETIME2 NULL,
    [ActualizadoPor] INT NULL,
    [EliminadoEn] DATETIME2 NULL,
    [EliminadoPor] INT NULL,
    [IpOrigen] VARCHAR(45) NULL,
    [AgenteUsuario] VARCHAR(500) NULL
);
GO

-- Datos propios de switches.
CREATE TABLE [inventario].[SWITCH] (
    [activo_id] INT NOT NULL CONSTRAINT [PK_SWITCH] PRIMARY KEY,
    [firmware] VARCHAR(100) NULL,
    [gestionable] BIT NULL,
    [numero_puertos] INT NULL,
    [CreadoEn] DATETIME2 NOT NULL CONSTRAINT [DF_SWITCH_CreadoEn] DEFAULT (SYSUTCDATETIME()),
    [CreadoPor] INT NULL,
    [ActualizadoEn] DATETIME2 NULL,
    [ActualizadoPor] INT NULL,
    [EliminadoEn] DATETIME2 NULL,
    [EliminadoPor] INT NULL,
    [IpOrigen] VARCHAR(45) NULL,
    [AgenteUsuario] VARCHAR(500) NULL
);
GO

-- Datos propios de firewalls.
CREATE TABLE [inventario].[FIREWALL] (
    [activo_id] INT NOT NULL CONSTRAINT [PK_FIREWALL] PRIMARY KEY,
    [firmware] VARCHAR(100) NULL,
    [tipo_wan] VARCHAR(100) NULL,
    [licencia] VARCHAR(100) NULL,
    [CreadoEn] DATETIME2 NOT NULL CONSTRAINT [DF_FIREWALL_CreadoEn] DEFAULT (SYSUTCDATETIME()),
    [CreadoPor] INT NULL,
    [ActualizadoEn] DATETIME2 NULL,
    [ActualizadoPor] INT NULL,
    [EliminadoEn] DATETIME2 NULL,
    [EliminadoPor] INT NULL,
    [IpOrigen] VARCHAR(45) NULL,
    [AgenteUsuario] VARCHAR(500) NULL
);
GO

-- Datos propios de teclados.
CREATE TABLE [inventario].[TECLADO] (
    [activo_id] INT NOT NULL CONSTRAINT [PK_TECLADO] PRIMARY KEY,
    [entrada_tipo] VARCHAR(50) NULL,
    [tipo_teclado] VARCHAR(50) NULL,
    [CreadoEn] DATETIME2 NOT NULL CONSTRAINT [DF_TECLADO_CreadoEn] DEFAULT (SYSUTCDATETIME()),
    [CreadoPor] INT NULL,
    [ActualizadoEn] DATETIME2 NULL,
    [ActualizadoPor] INT NULL,
    [EliminadoEn] DATETIME2 NULL,
    [EliminadoPor] INT NULL,
    [IpOrigen] VARCHAR(45) NULL,
    [AgenteUsuario] VARCHAR(500) NULL
);
GO

-- Datos propios de mice/ratones.
CREATE TABLE [inventario].[MOUSE] (
    [activo_id] INT NOT NULL CONSTRAINT [PK_MOUSE] PRIMARY KEY,
    [tipo_mouse] VARCHAR(50) NULL,
    [CreadoEn] DATETIME2 NOT NULL CONSTRAINT [DF_MOUSE_CreadoEn] DEFAULT (SYSUTCDATETIME()),
    [CreadoPor] INT NULL,
    [ActualizadoEn] DATETIME2 NULL,
    [ActualizadoPor] INT NULL,
    [EliminadoEn] DATETIME2 NULL,
    [EliminadoPor] INT NULL,
    [IpOrigen] VARCHAR(45) NULL,
    [AgenteUsuario] VARCHAR(500) NULL
);
GO

-- Datos propios de monitores.
CREATE TABLE [inventario].[MONITOR] (
    [activo_id] INT NOT NULL CONSTRAINT [PK_MONITOR] PRIMARY KEY,
    [frecuencia_hz] DECIMAL(6,2) NULL,
    [tamano_pulgadas] DECIMAL(5,2) NULL,
    [resolucion] VARCHAR(50) NULL,
    [CreadoEn] DATETIME2 NOT NULL CONSTRAINT [DF_MONITOR_CreadoEn] DEFAULT (SYSUTCDATETIME()),
    [CreadoPor] INT NULL,
    [ActualizadoEn] DATETIME2 NULL,
    [ActualizadoPor] INT NULL,
    [EliminadoEn] DATETIME2 NULL,
    [EliminadoPor] INT NULL,
    [IpOrigen] VARCHAR(45) NULL,
    [AgenteUsuario] VARCHAR(500) NULL
);
GO

-- Datos propios de dispositivos USB independientes.
CREATE TABLE [inventario].[USB] (
    [activo_id] INT NOT NULL CONSTRAINT [PK_USB] PRIMARY KEY,
    [tipo_usb] VARCHAR(50) NULL,
    [velocidad_id] INT NULL,
    [capacidad_id] INT NULL,
    [CreadoEn] DATETIME2 NOT NULL CONSTRAINT [DF_USB_CreadoEn] DEFAULT (SYSUTCDATETIME()),
    [CreadoPor] INT NULL,
    [ActualizadoEn] DATETIME2 NULL,
    [ActualizadoPor] INT NULL,
    [EliminadoEn] DATETIME2 NULL,
    [EliminadoPor] INT NULL,
    [IpOrigen] VARCHAR(45) NULL,
    [AgenteUsuario] VARCHAR(500) NULL
);
GO

-- Componente HW genérico; los puertos se modelan aquí como tipo de componente.
CREATE TABLE [inventario].[COMPONENTE] (
    [id] INT IDENTITY(1,1) NOT NULL CONSTRAINT [PK_COMPONENTE] PRIMARY KEY,
    [tipo_componente_id] INT NOT NULL,
    [nombre] VARCHAR(150) NOT NULL,
    [marca_id] INT NULL,
    [modelo] VARCHAR(150) NULL,
    [velocidad_id] INT NULL,
    [capacidad_id] INT NULL,
    [observacion] VARCHAR(MAX) NULL,
    [CreadoEn] DATETIME2 NOT NULL CONSTRAINT [DF_COMPONENTE_CreadoEn] DEFAULT (SYSUTCDATETIME()),
    [CreadoPor] INT NULL,
    [ActualizadoEn] DATETIME2 NULL,
    [ActualizadoPor] INT NULL,
    [EliminadoEn] DATETIME2 NULL,
    [EliminadoPor] INT NULL,
    [IpOrigen] VARCHAR(45) NULL,
    [AgenteUsuario] VARCHAR(500) NULL
);
GO

-- Software instalable/catalogado.
CREATE TABLE [inventario].[SOFTWARE] (
    [id] INT IDENTITY(1,1) NOT NULL CONSTRAINT [PK_SOFTWARE] PRIMARY KEY,
    [tipo_software_id] INT NOT NULL,
    [nombre] VARCHAR(150) NOT NULL,
    [version] VARCHAR(50) NULL,
    [editorial] VARCHAR(150) NULL,
    [observacion] VARCHAR(MAX) NULL,
    [CreadoEn] DATETIME2 NOT NULL CONSTRAINT [DF_SOFTWARE_CreadoEn] DEFAULT (SYSUTCDATETIME()),
    [CreadoPor] INT NULL,
    [ActualizadoEn] DATETIME2 NULL,
    [ActualizadoPor] INT NULL,
    [EliminadoEn] DATETIME2 NULL,
    [EliminadoPor] INT NULL,
    [IpOrigen] VARCHAR(45) NULL,
    [AgenteUsuario] VARCHAR(500) NULL
);
GO

-- Componentes de harware con los que se componen los activos
CREATE TABLE [inventario].[COMPOSICION_HW] (
    [id] INT IDENTITY(1,1) NOT NULL CONSTRAINT [PK_COMPOSICION_HW] PRIMARY KEY,
    [activo_id] INT NOT NULL,
    [componente_id] INT NOT NULL,
    [cantidad] INT NOT NULL CONSTRAINT [DF_COMPOSICION_HW_cantidad] DEFAULT (1),
    [ubicacion] VARCHAR(100) NULL,
    [serial_componente] VARCHAR(100) NULL,
    [fecha_instalacion] DATE NULL,
    [observacion] VARCHAR(MAX) NULL,
    [CreadoEn] DATETIME2 NOT NULL CONSTRAINT [DF_COMPOSICION_HW_CreadoEn] DEFAULT (SYSUTCDATETIME()),
    [CreadoPor] INT NULL,
    [ActualizadoEn] DATETIME2 NULL,
    [ActualizadoPor] INT NULL,
    [EliminadoEn] DATETIME2 NULL,
    [EliminadoPor] INT NULL,
    [IpOrigen] VARCHAR(45) NULL,
    [AgenteUsuario] VARCHAR(500) NULL
);
GO

-- Componentes de software con los que se componen los activos
CREATE TABLE [inventario].[COMPOSICION_SW] (
    [id] INT IDENTITY(1,1) NOT NULL CONSTRAINT [PK_COMPOSICION_SW] PRIMARY KEY,
    [activo_id] INT NOT NULL,
    [software_id] INT NOT NULL,
    [version_instalada] VARCHAR(50) NULL,
    [licencia] VARCHAR(150) NULL,
    [ruta_instalador] VARCHAR(MAX) NULL,
    [fecha_instalacion] DATE NULL,
    [observacion] VARCHAR(MAX) NULL,
    [CreadoEn] DATETIME2 NOT NULL CONSTRAINT [DF_COMPOSICION_SW_CreadoEn] DEFAULT (SYSUTCDATETIME()),
    [CreadoPor] INT NULL,
    [ActualizadoEn] DATETIME2 NULL,
    [ActualizadoPor] INT NULL,
    [EliminadoEn] DATETIME2 NULL,
    [EliminadoPor] INT NULL,
    [IpOrigen] VARCHAR(45) NULL,
    [AgenteUsuario] VARCHAR(500) NULL
);
GO

-- Entrega de activos a una persona de gestion_humana.
CREATE TABLE [inventario].[ASIGNACION] (
    [id] INT IDENTITY(1,1) NOT NULL CONSTRAINT [PK_ASIGNACION] PRIMARY KEY,
    [codigo] VARCHAR(30) NOT NULL, -- eliminar
    [fecha_asignacion] DATETIME2 NOT NULL CONSTRAINT [DF_ASIGNACION_fecha_asignacion] DEFAULT (SYSUTCDATETIME()),
    [fecha_aceptacion] DATETIME2 NULL,
    [acta] VARCHAR(150) NULL,
    [empleado_id] INT NOT NULL,
    [sede_id] INT NULL,
    [cedula_empleado] VARCHAR(30) NOT NULL, -- eliminar
    [tipo_asginacion_id] INT NOT NULL DEFAULT 1, -- nuevo campo, crear tabla 1,'Asignacion';2,'Prestamo';3,'Venta'
    [tecnico_id] INT NULL,
    [estado] VARCHAR(30) NOT NULL CONSTRAINT [DF_ASIGNACION_estado] DEFAULT ('Pendiente'),
    [observacion] VARCHAR(MAX) NULL,
    [CreadoEn] DATETIME2 NOT NULL CONSTRAINT [DF_ASIGNACION_CreadoEn] DEFAULT (SYSUTCDATETIME()),
    [CreadoPor] INT NULL,
    [ActualizadoEn] DATETIME2 NULL,
    [ActualizadoPor] INT NULL,
    [EliminadoEn] DATETIME2 NULL,
    [EliminadoPor] INT NULL,
    [IpOrigen] VARCHAR(45) NULL,
    [AgenteUsuario] VARCHAR(500) NULL
);
GO

-- Dirección(es) asociadas a una asignación cuando es fuera de una sede.
CREATE TABLE [inventario].[DIRECCION_ASIGNACION] (
    [id] INT IDENTITY(1,1) NOT NULL CONSTRAINT [PK_DIRECCION_ASIGNACION] PRIMARY KEY,
    [asignacion_id] INT NOT NULL,
    [direccion] VARCHAR(255) NOT NULL,
    [CreadoEn] DATETIME2 NOT NULL CONSTRAINT [DF_DIRECCION_ASIGNACION_CreadoEn] DEFAULT (SYSUTCDATETIME()),
    [CreadoPor] INT NULL,
    [ActualizadoEn] DATETIME2 NULL,
    [ActualizadoPor] INT NULL,
    [EliminadoEn] DATETIME2 NULL,
    [EliminadoPor] INT NULL,
    [IpOrigen] VARCHAR(45) NULL,
    [AgenteUsuario] VARCHAR(500) NULL
);
GO

-- Activos entregados en el acta.
CREATE TABLE [inventario].[DETALLE_ASIGNACION] (
    [id] INT IDENTITY(1,1) NOT NULL CONSTRAINT [PK_DETALLE_ASIGNACION] PRIMARY KEY,
    [activo_id] INT NOT NULL,
    [asignacion_id] INT NOT NULL,
    [observacion] VARCHAR(MAX) NULL,
    [CreadoEn] DATETIME2 NOT NULL CONSTRAINT [DF_DETALLE_ASIGNACION_CreadoEn] DEFAULT (SYSUTCDATETIME()),
    [CreadoPor] INT NULL,
    [ActualizadoEn] DATETIME2 NULL,
    [ActualizadoPor] INT NULL,
    [EliminadoEn] DATETIME2 NULL,
    [EliminadoPor] INT NULL,
    [IpOrigen] VARCHAR(45) NULL,
    [AgenteUsuario] VARCHAR(500) NULL
);
GO

-- Activos asignados por puesto de trabajo
CREATE TABLE [inventario].[DETALLE_PUESTOS_TRABAJO] (
    [id] INT IDENTITY(1,1) NOT NULL CONSTRAINT [PK_DETALLE_PUESTOS_TRABAJO] PRIMARY KEY,
    [puesto_id] INT NOT NULL,
    [activo_id] INT NOT NULL,
    [observacion] VARCHAR(MAX) NULL,
    [CreadoEn] DATETIME2 NOT NULL CONSTRAINT [DF_DETALLE_PUESTOS_TRABAJO_CreadoEn] DEFAULT (SYSUTCDATETIME()),
    [CreadoPor] INT NULL,
    [ActualizadoEn] DATETIME2 NULL,
    [ActualizadoPor] INT NULL,
    [EliminadoEn] DATETIME2 NULL,
    [EliminadoPor] INT NULL,
    [IpOrigen] VARCHAR(45) NULL,
    [AgenteUsuario] VARCHAR(500) NULL
);
GO

-- Orden de mantenimiento sobre un activo.
CREATE TABLE [inventario].[MANTENIMIENTO] (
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
    [CreadoEn] DATETIME2 NOT NULL CONSTRAINT [DF_MANTENIMIENTO_CreadoEn] DEFAULT (SYSUTCDATETIME()),
    [CreadoPor] INT NULL,
    [ActualizadoEn] DATETIME2 NULL,
    [ActualizadoPor] INT NULL,
    [EliminadoEn] DATETIME2 NULL,
    [EliminadoPor] INT NULL,
    [IpOrigen] VARCHAR(45) NULL,
    [AgenteUsuario] VARCHAR(500) NULL
);
GO

-- Avances, evidencias y detalles de una orden de mantenimiento.
CREATE TABLE [inventario].[DETALLE_MANTENIMIENTO] (
    [id] INT IDENTITY(1,1) NOT NULL CONSTRAINT [PK_DETALLE_MANTENIMIENTO] PRIMARY KEY,
    [mantenimiento_id] INT NOT NULL,
    [detalle_mantenimiento] VARCHAR(MAX) NOT NULL,
    [fecha] DATETIME2 NULL CONSTRAINT [DF_DETALLE_MANTENIMIENTO_fecha] DEFAULT (SYSUTCDATETIME()),
    [evidencia_foto_ruta] VARCHAR(MAX) NULL,
    [CreadoEn] DATETIME2 NOT NULL CONSTRAINT [DF_DETALLE_MANTENIMIENTO_CreadoEn] DEFAULT (SYSUTCDATETIME()),
    [CreadoPor] INT NULL,
    [ActualizadoEn] DATETIME2 NULL,
    [ActualizadoPor] INT NULL,
    [EliminadoEn] DATETIME2 NULL,
    [EliminadoPor] INT NULL,
    [IpOrigen] VARCHAR(45) NULL,
    [AgenteUsuario] VARCHAR(500) NULL
);
GO

/* ---------------------------------------------------------------------
    CLAVES FORÁNEAS
   --------------------------------------------------------------------- */
ALTER TABLE [inventario].[MODELO_ACTIVO] ADD CONSTRAINT [FK_MODELO_ACTIVO_marca_id] FOREIGN KEY ([marca_id]) REFERENCES [inventario].[MARCA_ACTIVO]([id]);
GO
ALTER TABLE [inventario].[PUESTOS_TRABAJO] ADD CONSTRAINT [FK_PUESTOS_TRABAJO_area_sede_id] FOREIGN KEY ([area_sede_id]) REFERENCES [inventario].[AREAS_SEDE]([id]);
GO
ALTER TABLE [inventario].[ACTIVO] ADD CONSTRAINT [FK_ACTIVO_tipo_id] FOREIGN KEY ([tipo_id]) REFERENCES [inventario].[TIPO_ACTIVO]([id]);
GO
ALTER TABLE [inventario].[ACTIVO] ADD CONSTRAINT [FK_ACTIVO_modelo_id] FOREIGN KEY ([modelo_id]) REFERENCES [inventario].[MODELO_ACTIVO]([id]);
GO
ALTER TABLE [inventario].[ACTIVO] ADD CONSTRAINT [FK_ACTIVO_estado_id] FOREIGN KEY ([estado_id]) REFERENCES [inventario].[ESTADO_ACTIVO]([id]);
GO
ALTER TABLE [inventario].[COMPUTADOR] ADD CONSTRAINT [FK_COMPUTADOR_activo_id] FOREIGN KEY ([activo_id]) REFERENCES [inventario].[ACTIVO]([id]) ON DELETE CASCADE ON UPDATE CASCADE;
GO
ALTER TABLE [inventario].[ROUTER] ADD CONSTRAINT [FK_ROUTER_activo_id] FOREIGN KEY ([activo_id]) REFERENCES [inventario].[ACTIVO]([id]) ON DELETE CASCADE ON UPDATE CASCADE;
GO
ALTER TABLE [inventario].[SWITCH] ADD CONSTRAINT [FK_SWITCH_activo_id] FOREIGN KEY ([activo_id]) REFERENCES [inventario].[ACTIVO]([id]) ON DELETE CASCADE ON UPDATE CASCADE;
GO
ALTER TABLE [inventario].[FIREWALL] ADD CONSTRAINT [FK_FIREWALL_activo_id] FOREIGN KEY ([activo_id]) REFERENCES [inventario].[ACTIVO]([id]) ON DELETE CASCADE ON UPDATE CASCADE;
GO
ALTER TABLE [inventario].[TECLADO] ADD CONSTRAINT [FK_TECLADO_activo_id] FOREIGN KEY ([activo_id]) REFERENCES [inventario].[ACTIVO]([id]) ON DELETE CASCADE ON UPDATE CASCADE;
GO
ALTER TABLE [inventario].[MOUSE] ADD CONSTRAINT [FK_MOUSE_activo_id] FOREIGN KEY ([activo_id]) REFERENCES [inventario].[ACTIVO]([id]) ON DELETE CASCADE ON UPDATE CASCADE;
GO
ALTER TABLE [inventario].[MONITOR] ADD CONSTRAINT [FK_MONITOR_activo_id] FOREIGN KEY ([activo_id]) REFERENCES [inventario].[ACTIVO]([id]) ON DELETE CASCADE ON UPDATE CASCADE;
GO
ALTER TABLE [inventario].[USB] ADD CONSTRAINT [FK_USB_activo_id] FOREIGN KEY ([activo_id]) REFERENCES [inventario].[ACTIVO]([id]) ON DELETE CASCADE ON UPDATE CASCADE;
GO
ALTER TABLE [inventario].[USB] ADD CONSTRAINT [FK_USB_velocidad_id] FOREIGN KEY ([velocidad_id]) REFERENCES [inventario].[VELOCIDAD]([id]);
GO
ALTER TABLE [inventario].[USB] ADD CONSTRAINT [FK_USB_capacidad_id] FOREIGN KEY ([capacidad_id]) REFERENCES [inventario].[CAPACIDAD]([id]);
GO
ALTER TABLE [inventario].[COMPONENTE] ADD CONSTRAINT [FK_COMPONENTE_tipo_componente_id] FOREIGN KEY ([tipo_componente_id]) REFERENCES [inventario].[TIPO_COMPONENTE]([id]);
GO
ALTER TABLE [inventario].[COMPONENTE] ADD CONSTRAINT [FK_COMPONENTE_marca_id] FOREIGN KEY ([marca_id]) REFERENCES [inventario].[MARCA_ACTIVO]([id]);
GO
ALTER TABLE [inventario].[COMPONENTE] ADD CONSTRAINT [FK_COMPONENTE_velocidad_id] FOREIGN KEY ([velocidad_id]) REFERENCES [inventario].[VELOCIDAD]([id]);
GO
ALTER TABLE [inventario].[COMPONENTE] ADD CONSTRAINT [FK_COMPONENTE_capacidad_id] FOREIGN KEY ([capacidad_id]) REFERENCES [inventario].[CAPACIDAD]([id]);
GO
ALTER TABLE [inventario].[SOFTWARE] ADD CONSTRAINT [FK_SOFTWARE_tipo_software_id] FOREIGN KEY ([tipo_software_id]) REFERENCES [inventario].[TIPO_SOFTWARE]([id]);
GO
ALTER TABLE [inventario].[COMPOSICION_HW] ADD CONSTRAINT [FK_COMPOSICION_HW_activo_id] FOREIGN KEY ([activo_id]) REFERENCES [inventario].[ACTIVO]([id]) ON DELETE CASCADE ON UPDATE CASCADE;
GO
ALTER TABLE [inventario].[COMPOSICION_HW] ADD CONSTRAINT [FK_COMPOSICION_HW_componente_id] FOREIGN KEY ([componente_id]) REFERENCES [inventario].[COMPONENTE]([id]) ON DELETE CASCADE ON UPDATE CASCADE;
GO
ALTER TABLE [inventario].[COMPOSICION_SW] ADD CONSTRAINT [FK_COMPOSICION_SW_activo_id] FOREIGN KEY ([activo_id]) REFERENCES [inventario].[ACTIVO]([id]) ON DELETE CASCADE ON UPDATE CASCADE;
GO
ALTER TABLE [inventario].[COMPOSICION_SW] ADD CONSTRAINT [FK_COMPOSICION_SW_software_id] FOREIGN KEY ([software_id]) REFERENCES [inventario].[SOFTWARE]([id]) ON DELETE CASCADE ON UPDATE CASCADE;
GO
ALTER TABLE [inventario].[ASIGNACION] ADD CONSTRAINT [FK_ASIGNACION_empleado_id] FOREIGN KEY ([empleado_id]) REFERENCES [gestion_humana].[PERSONA]([Id]);
GO
ALTER TABLE [inventario].[ASIGNACION] ADD CONSTRAINT [FK_ASIGNACION_tecnico_id] FOREIGN KEY ([tecnico_id]) REFERENCES [inventario].[USUARIO_APP]([id]);
GO
ALTER TABLE [inventario].[DIRECCION_ASIGNACION] ADD CONSTRAINT [FK_DIRECCION_ASIGNACION_asignacion_id] FOREIGN KEY ([asignacion_id]) REFERENCES [inventario].[ASIGNACION]([id]) ON DELETE CASCADE ON UPDATE CASCADE;
GO
ALTER TABLE [inventario].[DETALLE_ASIGNACION] ADD CONSTRAINT [FK_DETALLE_ASIGNACION_activo_id] FOREIGN KEY ([activo_id]) REFERENCES [inventario].[ACTIVO]([id]);
GO
ALTER TABLE [inventario].[DETALLE_ASIGNACION] ADD CONSTRAINT [FK_DETALLE_ASIGNACION_asignacion_id] FOREIGN KEY ([asignacion_id]) REFERENCES [inventario].[ASIGNACION]([id]) ON DELETE CASCADE ON UPDATE CASCADE;
GO
ALTER TABLE [inventario].[DETALLE_PUESTOS_TRABAJO] ADD CONSTRAINT [FK_DETALLE_PUESTOS_TRABAJO_puesto_id] FOREIGN KEY ([puesto_id]) REFERENCES [inventario].[PUESTOS_TRABAJO]([id]) ON DELETE CASCADE ON UPDATE CASCADE;
GO
ALTER TABLE [inventario].[DETALLE_PUESTOS_TRABAJO] ADD CONSTRAINT [FK_DETALLE_PUESTOS_TRABAJO_activo_id] FOREIGN KEY ([activo_id]) REFERENCES [inventario].[ACTIVO]([id]);
GO
ALTER TABLE [inventario].[MANTENIMIENTO] ADD CONSTRAINT [FK_MANTENIMIENTO_activo_id] FOREIGN KEY ([activo_id]) REFERENCES [inventario].[ACTIVO]([id]);
GO
ALTER TABLE [inventario].[MANTENIMIENTO] ADD CONSTRAINT [FK_MANTENIMIENTO_tecnico_asignador_id] FOREIGN KEY ([tecnico_asignador_id]) REFERENCES [inventario].[USUARIO_APP]([id]);
GO
ALTER TABLE [inventario].[MANTENIMIENTO] ADD CONSTRAINT [FK_MANTENIMIENTO_tecnico_responsable_id] FOREIGN KEY ([tecnico_responsable_id]) REFERENCES [inventario].[USUARIO_APP]([id]);
GO
ALTER TABLE [inventario].[MANTENIMIENTO] ADD CONSTRAINT [FK_MANTENIMIENTO_tipo_mantenimiento_id] FOREIGN KEY ([tipo_mantenimiento_id]) REFERENCES [inventario].[TIPO_MANTENIMIENTO]([id]);
GO
ALTER TABLE [inventario].[MANTENIMIENTO] ADD CONSTRAINT [FK_MANTENIMIENTO_estado_man_id] FOREIGN KEY ([estado_man_id]) REFERENCES [inventario].[ESTADO_MANTENIMIENTO]([id]);
GO
ALTER TABLE [inventario].[DETALLE_MANTENIMIENTO] ADD CONSTRAINT [FK_DETALLE_MANTENIMIENTO_mantenimiento_id] FOREIGN KEY ([mantenimiento_id]) REFERENCES [inventario].[MANTENIMIENTO]([id]) ON DELETE CASCADE ON UPDATE CASCADE;
GO

/* ---------------------------------------------------------------------
    UNIQUE, CHECK E ÍNDICES
   --------------------------------------------------------------------- */
ALTER TABLE [inventario].[TIPO_ACTIVO] ADD CONSTRAINT [UQ_TIPO_ACTIVO_tipo_activo] UNIQUE ([tipo_activo]);
GO
ALTER TABLE [inventario].[ESTADO_ACTIVO] ADD CONSTRAINT [UQ_ESTADO_ACTIVO_estado_activo] UNIQUE ([estado_activo]);
GO
ALTER TABLE [inventario].[MARCA_ACTIVO] ADD CONSTRAINT [UQ_MARCA_ACTIVO_marca_activo] UNIQUE ([marca_activo]);
GO
ALTER TABLE [inventario].[MODELO_ACTIVO] ADD CONSTRAINT [UQ_MODELO_ACTIVO_1] UNIQUE ([marca_id], [modelo_activo]);
GO
ALTER TABLE [inventario].[VELOCIDAD] ADD CONSTRAINT [UQ_VELOCIDAD_nombre] UNIQUE ([nombre]);
GO
ALTER TABLE [inventario].[CAPACIDAD] ADD CONSTRAINT [UQ_CAPACIDAD_1] UNIQUE ([valor], [unidad]);
GO
ALTER TABLE [inventario].[TIPO_COMPONENTE] ADD CONSTRAINT [UQ_TIPO_COMPONENTE_nombre] UNIQUE ([nombre]);
GO
ALTER TABLE [inventario].[TIPO_SOFTWARE] ADD CONSTRAINT [UQ_TIPO_SOFTWARE_nombre] UNIQUE ([nombre]);
GO
ALTER TABLE [inventario].[TIPO_MANTENIMIENTO] ADD CONSTRAINT [UQ_TIPO_MANTENIMIENTO_tipo_mantenimiento] UNIQUE ([tipo_mantenimiento]);
GO
ALTER TABLE [inventario].[ESTADO_MANTENIMIENTO] ADD CONSTRAINT [UQ_ESTADO_MANTENIMIENTO_estado_mantenimiento] UNIQUE ([estado_mantenimiento]);
GO
ALTER TABLE [inventario].[USUARIO_APP] ADD CONSTRAINT [UQ_USUARIO_APP_usuario] UNIQUE ([usuario]);
GO
ALTER TABLE [inventario].[AREAS_SEDE] ADD CONSTRAINT [UQ_AREAS_SEDE_area_se] UNIQUE ([area_se]);
GO
ALTER TABLE [inventario].[PUESTOS_TRABAJO] ADD CONSTRAINT [UQ_PUESTOS_TRABAJO_1] UNIQUE ([puesto], [area_sede_id]);
GO
CREATE UNIQUE INDEX [UQ_ACTIVO_serial] ON [inventario].[ACTIVO] ([serial]) WHERE [serial] IS NOT NULL;
GO
CREATE UNIQUE INDEX [UQ_ACTIVO_placa] ON [inventario].[ACTIVO] ([placa]) WHERE [placa] IS NOT NULL;
GO
CREATE INDEX [IX_ACTIVO_tipo_id] ON [inventario].[ACTIVO] ([tipo_id]);
GO
CREATE INDEX [IX_ACTIVO_estado_id] ON [inventario].[ACTIVO] ([estado_id]);
GO
CREATE INDEX [IX_COMPONENTE_tipo_componente_id] ON [inventario].[COMPONENTE] ([tipo_componente_id]);
GO
CREATE UNIQUE INDEX [UQ_SOFTWARE_1] ON [inventario].[SOFTWARE] ([nombre], [version]) WHERE [version] IS NOT NULL;
GO
CREATE UNIQUE INDEX [UQ_COMPOSICION_HW_1] ON [inventario].[COMPOSICION_HW] ([activo_id], [componente_id], [ubicacion]) WHERE [ubicacion] IS NOT NULL;
GO
CREATE INDEX [IX_COMPOSICION_HW_activo_id] ON [inventario].[COMPOSICION_HW] ([activo_id]);
GO
CREATE INDEX [IX_COMPOSICION_HW_componente_id] ON [inventario].[COMPOSICION_HW] ([componente_id]);
GO
ALTER TABLE [inventario].[COMPOSICION_SW] ADD CONSTRAINT [UQ_COMPOSICION_SW_1] UNIQUE ([activo_id], [software_id]);
GO
CREATE INDEX [IX_COMPOSICION_SW_activo_id] ON [inventario].[COMPOSICION_SW] ([activo_id]);
GO
CREATE INDEX [IX_COMPOSICION_SW_software_id] ON [inventario].[COMPOSICION_SW] ([software_id]);
GO
ALTER TABLE [inventario].[ASIGNACION] ADD CONSTRAINT [UQ_ASIGNACION_codigo] UNIQUE ([codigo]);
GO
CREATE INDEX [IX_ASIGNACION_empleado_id] ON [inventario].[ASIGNACION] ([empleado_id]);
GO
CREATE INDEX [IX_ASIGNACION_fecha_asignacion] ON [inventario].[ASIGNACION] ([fecha_asignacion]);
GO
CREATE INDEX [IX_ASIGNACION_estado] ON [inventario].[ASIGNACION] ([estado]);
GO
CREATE INDEX [IX_DIRECCION_ASIGNACION_asignacion_id] ON [inventario].[DIRECCION_ASIGNACION] ([asignacion_id]);
GO
ALTER TABLE [inventario].[DETALLE_ASIGNACION] ADD CONSTRAINT [UQ_DETALLE_ASIGNACION_1] UNIQUE ([activo_id], [asignacion_id]);
GO
CREATE INDEX [IX_DETALLE_ASIGNACION_asignacion_id] ON [inventario].[DETALLE_ASIGNACION] ([asignacion_id]);
GO
CREATE INDEX [IX_DETALLE_ASIGNACION_activo_id] ON [inventario].[DETALLE_ASIGNACION] ([activo_id]);
GO
ALTER TABLE [inventario].[DETALLE_PUESTOS_TRABAJO] ADD CONSTRAINT [UQ_DETALLE_PUESTOS_TRABAJO_1] UNIQUE ([puesto_id], [activo_id]);
GO
CREATE INDEX [IX_DETALLE_PUESTOS_TRABAJO_puesto_id] ON [inventario].[DETALLE_PUESTOS_TRABAJO] ([puesto_id]);
GO
CREATE INDEX [IX_DETALLE_PUESTOS_TRABAJO_activo_id] ON [inventario].[DETALLE_PUESTOS_TRABAJO] ([activo_id]);
GO
CREATE INDEX [IX_MANTENIMIENTO_activo_id] ON [inventario].[MANTENIMIENTO] ([activo_id]);
GO
CREATE INDEX [IX_MANTENIMIENTO_estado_man_id] ON [inventario].[MANTENIMIENTO] ([estado_man_id]);
GO
CREATE INDEX [IX_MANTENIMIENTO_fecha_programacion] ON [inventario].[MANTENIMIENTO] ([fecha_programacion]);
GO
CREATE INDEX [IX_DETALLE_MANTENIMIENTO_mantenimiento_id] ON [inventario].[DETALLE_MANTENIMIENTO] ([mantenimiento_id]);
GO

/* ---------------------------------------------------------------------
    ÍNDICES DE APOYO A CLAVES FORÁNEAS
   --------------------------------------------------------------------- */
CREATE INDEX [IX_PUESTOS_TRABAJO_area_sede_id] ON [inventario].[PUESTOS_TRABAJO] ([area_sede_id]);
GO
CREATE INDEX [IX_ACTIVO_modelo_id] ON [inventario].[ACTIVO] ([modelo_id]);
GO
CREATE INDEX [IX_USB_velocidad_id] ON [inventario].[USB] ([velocidad_id]);
GO
CREATE INDEX [IX_USB_capacidad_id] ON [inventario].[USB] ([capacidad_id]);
GO
CREATE INDEX [IX_COMPONENTE_marca_id] ON [inventario].[COMPONENTE] ([marca_id]);
GO
CREATE INDEX [IX_COMPONENTE_velocidad_id] ON [inventario].[COMPONENTE] ([velocidad_id]);
GO
CREATE INDEX [IX_COMPONENTE_capacidad_id] ON [inventario].[COMPONENTE] ([capacidad_id]);
GO
CREATE INDEX [IX_SOFTWARE_tipo_software_id] ON [inventario].[SOFTWARE] ([tipo_software_id]);
GO
CREATE INDEX [IX_ASIGNACION_tecnico_id] ON [inventario].[ASIGNACION] ([tecnico_id]);
GO
CREATE INDEX [IX_MANTENIMIENTO_tecnico_asignador_id] ON [inventario].[MANTENIMIENTO] ([tecnico_asignador_id]);
GO
CREATE INDEX [IX_MANTENIMIENTO_tecnico_responsable_id] ON [inventario].[MANTENIMIENTO] ([tecnico_responsable_id]);
GO
CREATE INDEX [IX_MANTENIMIENTO_tipo_mantenimiento_id] ON [inventario].[MANTENIMIENTO] ([tipo_mantenimiento_id]);
GO

/* ---------------------------------------------------------------------
    REGLAS DE NEGOCIO (CHECK)
   --------------------------------------------------------------------- */
ALTER TABLE [inventario].[ASIGNACION] ADD CONSTRAINT [CK_ASIGNACION_FECHA_ACEPTACION]
    CHECK ([fecha_aceptacion] IS NULL OR [fecha_aceptacion] >= [fecha_asignacion]);
GO
ALTER TABLE [inventario].[ACTIVO] ADD CONSTRAINT [CK_ACTIVO_VALOR_COMPRA]
    CHECK ([valor_compra] IS NULL OR [valor_compra] >= 0);
GO
ALTER TABLE [inventario].[ACTIVO] ADD CONSTRAINT [CK_ACTIVO_VIDA_UTIL]
    CHECK ([vida_util_meses] IS NULL OR [vida_util_meses] > 0);
GO
ALTER TABLE [inventario].[CAPACIDAD] ADD CONSTRAINT [CK_CAPACIDAD_VALOR]
    CHECK ([valor] >= 0);
GO
ALTER TABLE [inventario].[VELOCIDAD] ADD CONSTRAINT [CK_VELOCIDAD_VALOR_ESTANDAR]
    CHECK ([valor_estandar] IS NULL OR [valor_estandar] >= 0);
GO
ALTER TABLE [inventario].[COMPOSICION_HW] ADD CONSTRAINT [CK_COMPOSICION_HW_CANTIDAD]
    CHECK ([cantidad] > 0);
GO
ALTER TABLE [inventario].[ROUTER] ADD CONSTRAINT [CK_ROUTER_NUMERO_PUERTOS]
    CHECK ([numero_puertos] IS NULL OR [numero_puertos] > 0);
GO
ALTER TABLE [inventario].[SWITCH] ADD CONSTRAINT [CK_SWITCH_NUMERO_PUERTOS]
    CHECK ([numero_puertos] IS NULL OR [numero_puertos] > 0);
GO
ALTER TABLE [inventario].[MONITOR] ADD CONSTRAINT [CK_MONITOR_FRECUENCIA]
    CHECK ([frecuencia_hz] IS NULL OR [frecuencia_hz] > 0);
GO
ALTER TABLE [inventario].[MONITOR] ADD CONSTRAINT [CK_MONITOR_TAMANO]
    CHECK ([tamano_pulgadas] IS NULL OR [tamano_pulgadas] > 0);
GO
ALTER TABLE [inventario].[MANTENIMIENTO] ADD CONSTRAINT [CK_MANTENIMIENTO_FECHAS]
    CHECK ([fecha_realizacion] IS NULL OR [fecha_programacion] IS NULL
           OR [fecha_realizacion] >= [fecha_programacion]);
GO

/* ---------------------------------------------------------------------
    REGLA DE COMPONENTES
   --------------------------------------------------------------------- */
CREATE OR ALTER TRIGGER [inventario].[TRG_COMPONENTE_REGLA]
ON [inventario].[COMPONENTE]
AFTER INSERT, UPDATE
AS
BEGIN
    SET NOCOUNT ON;

    IF EXISTS (
        SELECT 1
        FROM INSERTED i
        JOIN [inventario].[TIPO_COMPONENTE] tc ON tc.id = i.tipo_componente_id
        WHERE tc.nombre LIKE 'Puerto%' AND i.capacidad_id IS NOT NULL
    )
        THROW 50001, 'Un Puerto no debe tener capacidad_id; use velocidad_id.', 1;

    IF EXISTS (
        SELECT 1
        FROM INSERTED i
        JOIN [inventario].[TIPO_COMPONENTE] tc ON tc.id = i.tipo_componente_id
        WHERE (tc.nombre LIKE 'Almacenamiento%' OR tc.nombre LIKE 'Memoria%')
          AND i.capacidad_id IS NULL
    )
        THROW 50002, 'Almacenamiento y memoria requieren capacidad_id.', 1;
END
GO

-- Fin del script.
