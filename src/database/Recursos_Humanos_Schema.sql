/* ======================================================================
   Inventario_Core - DDL SQL Server (T-SQL) - Esquema de RH
   ARCHIVO: src/database/Recursos_Humanos_Schema.sql
   FUENTE: src/database/references/script_rh.sql (RRHH_Core)
   DATE: 2026-12-10
   BY: Luis Sarmiento

   - Crea el esquema [gestion_humana] dentro de [Inventario_Core].
   - Recrea las 60 tablas de RRHH_Core conservando tablas, columnas y tipos
     del dump de referencia, con campos de auditoría estandarizados en español:
     CreadoEn, CreadoPor, ActualizadoEn, ActualizadoPor, EliminadoEn,
     EliminadoPor, IpOrigen y AgenteUsuario.
   - Una sola base [Inventario_Core] con dos esquemas: [gestion_humana] e
     [inventario]. No hay tablas de proyección (EMPLEADO_REF / SEDES_REF).
    - Ejecutar este archivo antes que Inventario_Schema.sql: las relaciones
      entre esquemas son:
        [inventario].[ASIGNACION].[empleado_id] -> [gestion_humana].[PERSONA].[Id]
        [inventario].[ASIGNACION].[sede_id] -> [gestion_humana].[SEDE].[Id]
        [inventario].[INSTALACIONES].[sede_id] -> [gestion_humana].[SEDE].[Id]
        [inventario].[AREAS_SEDE].[sede_id] -> [gestion_humana].[SEDE].[Id]
   - Ejecutar sobre una base NUEVA (CREATE TABLE sin IF NOT EXISTS).
   - Los INSERT de catálogos no forman parte de este archivo.
   ====================================================================== */

IF DB_ID(N'Inventario_Core') IS NULL
BEGIN
    CREATE DATABASE [Inventario_Core];
END
GO
USE [Inventario_Core];
GO

IF SCHEMA_ID(N'gestion_humana') IS NULL
BEGIN
    EXEC(N'CREATE SCHEMA [gestion_humana]');
END
GO

-- Configuraciones requeridas por los índices y restricciones.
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

-- Áreas organizacionales de cada empresa.
CREATE TABLE [gestion_humana].[AREA] (
    [Id] INT IDENTITY(1,1) NOT NULL CONSTRAINT [PK_AREA] PRIMARY KEY,
    [IdEmpresa] INT NOT NULL,
    [NombreArea] VARCHAR(100) NOT NULL,
    [Descripcion] VARCHAR(255) NOT NULL,
    [IdEstado] INT NOT NULL,
    [CreadoEn] DATETIME2 NOT NULL CONSTRAINT [DF_AREA_CreadoEn] DEFAULT (SYSUTCDATETIME()),
    [CreadoPor] INT NULL,
    [ActualizadoEn] DATETIME2 NULL,
    [ActualizadoPor] INT NULL,
    [EliminadoEn] DATETIME2 NULL,
    [EliminadoPor] INT NULL,
    [IpOrigen] VARCHAR(45) NULL,
    [AgenteUsuario] VARCHAR(500) NULL
);
GO

-- Supervisores asignados a un área.
CREATE TABLE [gestion_humana].[AREA_SUPERVISOR] (
    [Id] INT IDENTITY(1,1) NOT NULL CONSTRAINT [PK_AREA_SUPERVISOR] PRIMARY KEY,
    [IdArea] INT NOT NULL,
    [IdSupervisor] INT NOT NULL,
    [TipoSupervisor] VARCHAR(50) NULL,
    [FechaInicio] DATE NOT NULL,
    [FechaFin] DATE NULL,
    [IdEstado] INT NOT NULL,
    [CreadoEn] DATETIME2 NOT NULL CONSTRAINT [DF_AREA_SUPERVISOR_CreadoEn] DEFAULT (SYSUTCDATETIME()),
    [CreadoPor] INT NULL,
    [ActualizadoEn] DATETIME2 NULL,
    [ActualizadoPor] INT NULL,
    [EliminadoEn] DATETIME2 NULL,
    [EliminadoPor] INT NULL,
    [IpOrigen] VARCHAR(45) NULL,
    [AgenteUsuario] VARCHAR(500) NULL
);
GO

-- Administradoras de riesgos laborales.
CREATE TABLE [gestion_humana].[ARL] (
    [Id] INT IDENTITY(1,1) NOT NULL CONSTRAINT [PK_ARL] PRIMARY KEY,
    [NombreARL] VARCHAR(50) NOT NULL,
    [NIT] VARCHAR(20) NOT NULL,
    [Telefono1] VARCHAR(20) NULL,
    [Telefono2] VARCHAR(20) NULL,
    [Correo] VARCHAR(100) NULL,
    [Contacto] VARCHAR(100) NULL,
    [PorcentajeRiesgo] DECIMAL(5, 2) NOT NULL,
    [CreadoEn] DATETIME2 NOT NULL CONSTRAINT [DF_ARL_CreadoEn] DEFAULT (SYSUTCDATETIME()),
    [CreadoPor] INT NULL,
    [ActualizadoEn] DATETIME2 NULL,
    [ActualizadoPor] INT NULL,
    [EliminadoEn] DATETIME2 NULL,
    [EliminadoPor] INT NULL,
    [IpOrigen] VARCHAR(45) NULL,
    [AgenteUsuario] VARCHAR(500) NULL
);
GO

-- Detalle campo a campo de un evento de auditoría.
CREATE TABLE [gestion_humana].[AUDITORIA_DETALLE] (
    [Id] BIGINT IDENTITY(1,1) NOT NULL CONSTRAINT [PK_AUDITORIA_DETALLE] PRIMARY KEY,
    [IdEvento] BIGINT NOT NULL,
    [Campo] VARCHAR(100) NOT NULL,
    [ValorAnterior] VARCHAR(MAX) NULL,
    [ValorNuevo] VARCHAR(MAX) NULL,
    [TipoDato] VARCHAR(50) NULL,
    [CreadoEn] DATETIME2 NOT NULL CONSTRAINT [DF_AUDITORIA_DETALLE_CreadoEn] DEFAULT (SYSUTCDATETIME()),
    [CreadoPor] INT NULL,
    [ActualizadoEn] DATETIME2 NULL,
    [ActualizadoPor] INT NULL,
    [EliminadoEn] DATETIME2 NULL,
    [EliminadoPor] INT NULL,
    [IpOrigen] VARCHAR(45) NULL,
    [AgenteUsuario] VARCHAR(500) NULL
);
GO

-- Cabecera de los eventos de auditoría.
CREATE TABLE [gestion_humana].[AUDITORIA_EVENTO] (
    [Id] BIGINT IDENTITY(1,1) NOT NULL CONSTRAINT [PK_AUDITORIA_EVENTO] PRIMARY KEY,
    [Modulo] VARCHAR(100) NOT NULL,
    [Entidad] VARCHAR(100) NOT NULL,
    [RegistroId] VARCHAR(100) NOT NULL,
    [TipoAccion] VARCHAR(20) NOT NULL,
    [IdPersonaResponsable] INT NULL,
    [UsuarioExterno] VARCHAR(150) NULL,
    [FechaEvento] DATETIME NOT NULL,
    [Observacion] VARCHAR(255) NULL,
    [CreadoEn] DATETIME2 NOT NULL CONSTRAINT [DF_AUDITORIA_EVENTO_CreadoEn] DEFAULT (SYSUTCDATETIME()),
    [CreadoPor] INT NULL,
    [ActualizadoEn] DATETIME2 NULL,
    [ActualizadoPor] INT NULL,
    [EliminadoEn] DATETIME2 NULL,
    [EliminadoPor] INT NULL,
    [IpOrigen] VARCHAR(45) NULL,
    [AgenteUsuario] VARCHAR(500) NULL
);
GO

-- Catálogo de bancos.
CREATE TABLE [gestion_humana].[BANCO] (
    [Id] INT IDENTITY(1,1) NOT NULL CONSTRAINT [PK_BANCO] PRIMARY KEY,
    [Nombre] VARCHAR(50) NOT NULL,
    [NIT] VARCHAR(20) NOT NULL,
    [Telefono1] VARCHAR(20) NULL,
    [Telefono2] VARCHAR(20) NULL,
    [Correo] VARCHAR(100) NULL,
    [Contacto] VARCHAR(100) NULL,
    [CreadoEn] DATETIME2 NOT NULL CONSTRAINT [DF_BANCO_CreadoEn] DEFAULT (SYSUTCDATETIME()),
    [CreadoPor] INT NULL,
    [ActualizadoEn] DATETIME2 NULL,
    [ActualizadoPor] INT NULL,
    [EliminadoEn] DATETIME2 NULL,
    [EliminadoPor] INT NULL,
    [IpOrigen] VARCHAR(45) NULL,
    [AgenteUsuario] VARCHAR(500) NULL
);
GO

-- Cargos definidos por área.
CREATE TABLE [gestion_humana].[CARGO] (
    [Id] INT IDENTITY(1,1) NOT NULL CONSTRAINT [PK_CARGO] PRIMARY KEY,
    [IdArea] INT NOT NULL,
    [NombreCargo] VARCHAR(150) NOT NULL,
    [DetalleCargo] VARCHAR(MAX) NULL,
    [TieneHorasExtras] BIT NOT NULL,
    [IdHorario] INT NOT NULL,
    [IdEstado] INT NOT NULL,
    [CreadoEn] DATETIME2 NOT NULL CONSTRAINT [DF_CARGO_CreadoEn] DEFAULT (SYSUTCDATETIME()),
    [CreadoPor] INT NULL,
    [ActualizadoEn] DATETIME2 NULL,
    [ActualizadoPor] INT NULL,
    [EliminadoEn] DATETIME2 NULL,
    [EliminadoPor] INT NULL,
    [IpOrigen] VARCHAR(45) NULL,
    [AgenteUsuario] VARCHAR(500) NULL
);
GO

-- Ciudades por departamento.
CREATE TABLE [gestion_humana].[CIUDAD] (
    [Id] INT IDENTITY(1,1) NOT NULL CONSTRAINT [PK_CIUDAD] PRIMARY KEY,
    [NombreCiudad] VARCHAR(100) NOT NULL,
    [IdDepartamento] INT NOT NULL,
    [CreadoEn] DATETIME2 NOT NULL CONSTRAINT [DF_CIUDAD_CreadoEn] DEFAULT (SYSUTCDATETIME()),
    [CreadoPor] INT NULL,
    [ActualizadoEn] DATETIME2 NULL,
    [ActualizadoPor] INT NULL,
    [EliminadoEn] DATETIME2 NULL,
    [EliminadoPor] INT NULL,
    [IpOrigen] VARCHAR(45) NULL,
    [AgenteUsuario] VARCHAR(500) NULL
);
GO

-- Contratos laborales de las personas.
CREATE TABLE [gestion_humana].[CONTRATO] (
    [Id] INT IDENTITY(1,1) NOT NULL CONSTRAINT [PK_CONTRATO] PRIMARY KEY,
    [IdPersona] INT NOT NULL,
    [IdEmpresa] INT NOT NULL,
    [IdPlantillaVersion] INT NOT NULL,
    [IdCargo] INT NOT NULL,
    [IdHorario] INT NULL,
    [NumeroContrato] VARCHAR(50) NOT NULL,
    [FechaInicio] DATE NOT NULL,
    [FechaFin] DATE NULL,
    [FechaFirma] DATE NULL,
    [Observacion] VARCHAR(255) NULL,
    [IdEstado] INT NOT NULL,
    [CreadoEn] DATETIME2 NOT NULL CONSTRAINT [DF_CONTRATO_CreadoEn] DEFAULT (SYSUTCDATETIME()),
    [CreadoPor] INT NULL,
    [ActualizadoEn] DATETIME2 NULL,
    [ActualizadoPor] INT NULL,
    [EliminadoEn] DATETIME2 NULL,
    [EliminadoPor] INT NULL,
    [IpOrigen] VARCHAR(45) NULL,
    [AgenteUsuario] VARCHAR(500) NULL
);
GO

-- Archivos adjuntos de un contrato.
CREATE TABLE [gestion_humana].[CONTRATO_ARCHIVO] (
    [Id] INT IDENTITY(1,1) NOT NULL CONSTRAINT [PK_CONTRATO_ARCHIVO] PRIMARY KEY,
    [IdContrato] INT NOT NULL,
    [TipoDocumento] VARCHAR(50) NOT NULL,
    [NombreArchivo] VARCHAR(255) NOT NULL,
    [RutaArchivo] VARCHAR(500) NOT NULL,
    [VersionArchivo] INT NOT NULL,
    [FechaCarga] DATETIME NOT NULL,
    [IdPersonaResponsable] INT NULL,
    [IdEstado] INT NOT NULL,
    [CreadoEn] DATETIME2 NOT NULL CONSTRAINT [DF_CONTRATO_ARCHIVO_CreadoEn] DEFAULT (SYSUTCDATETIME()),
    [CreadoPor] INT NULL,
    [ActualizadoEn] DATETIME2 NULL,
    [ActualizadoPor] INT NULL,
    [EliminadoEn] DATETIME2 NULL,
    [EliminadoPor] INT NULL,
    [IpOrigen] VARCHAR(45) NULL,
    [AgenteUsuario] VARCHAR(500) NULL
);
GO

-- Histórico de ARL por contrato.
CREATE TABLE [gestion_humana].[CONTRATO_ARL_HISTORICO] (
    [Id] INT IDENTITY(1,1) NOT NULL CONSTRAINT [PK_CONTRATO_ARL_HISTORICO] PRIMARY KEY,
    [IdContrato] INT NOT NULL,
    [IdArl] INT NOT NULL,
    [FechaInicio] DATE NOT NULL,
    [FechaFin] DATE NULL,
    [EsActual] BIT NOT NULL,
    [IdEstado] INT NOT NULL,
    [CreadoEn] DATETIME2 NOT NULL CONSTRAINT [DF_CONTRATO_ARL_HISTORICO_CreadoEn] DEFAULT (SYSUTCDATETIME()),
    [CreadoPor] INT NULL,
    [ActualizadoEn] DATETIME2 NULL,
    [ActualizadoPor] INT NULL,
    [EliminadoEn] DATETIME2 NULL,
    [EliminadoPor] INT NULL,
    [IpOrigen] VARCHAR(45) NULL,
    [AgenteUsuario] VARCHAR(500) NULL
);
GO

-- Histórico de cuentas bancarias por contrato.
CREATE TABLE [gestion_humana].[CONTRATO_BANCO_HISTORICO] (
    [Id] INT IDENTITY(1,1) NOT NULL CONSTRAINT [PK_CONTRATO_BANCO_HISTORICO] PRIMARY KEY,
    [IdContrato] INT NOT NULL,
    [IdBanco] INT NOT NULL,
    [NumeroCuenta] VARCHAR(50) NOT NULL,
    [TipoCuenta] VARCHAR(30) NULL,
    [CuentaPrincipal] BIT NOT NULL,
    [FechaInicio] DATE NOT NULL,
    [FechaFin] DATE NULL,
    [EsActual] BIT NOT NULL,
    [IdEstado] INT NOT NULL,
    [CreadoEn] DATETIME2 NOT NULL CONSTRAINT [DF_CONTRATO_BANCO_HISTORICO_CreadoEn] DEFAULT (SYSUTCDATETIME()),
    [CreadoPor] INT NULL,
    [ActualizadoEn] DATETIME2 NULL,
    [ActualizadoPor] INT NULL,
    [EliminadoEn] DATETIME2 NULL,
    [EliminadoPor] INT NULL,
    [IpOrigen] VARCHAR(45) NULL,
    [AgenteUsuario] VARCHAR(500) NULL
);
GO

-- Histórico de cargos por contrato.
CREATE TABLE [gestion_humana].[CONTRATO_CARGO_HISTORICO] (
    [Id] INT IDENTITY(1,1) NOT NULL CONSTRAINT [PK_CONTRATO_CARGO_HISTORICO] PRIMARY KEY,
    [IdContrato] INT NOT NULL,
    [IdCargo] INT NOT NULL,
    [FechaInicio] DATE NOT NULL,
    [FechaFin] DATE NULL,
    [EsActual] BIT NOT NULL,
    [IdEstado] INT NOT NULL,
    [CreadoEn] DATETIME2 NOT NULL CONSTRAINT [DF_CONTRATO_CARGO_HISTORICO_CreadoEn] DEFAULT (SYSUTCDATETIME()),
    [CreadoPor] INT NULL,
    [ActualizadoEn] DATETIME2 NULL,
    [ActualizadoPor] INT NULL,
    [EliminadoEn] DATETIME2 NULL,
    [EliminadoPor] INT NULL,
    [IpOrigen] VARCHAR(45) NULL,
    [AgenteUsuario] VARCHAR(500) NULL
);
GO

-- Histórico de EPS por contrato.
CREATE TABLE [gestion_humana].[CONTRATO_EPS_HISTORICO] (
    [Id] INT IDENTITY(1,1) NOT NULL CONSTRAINT [PK_CONTRATO_EPS_HISTORICO] PRIMARY KEY,
    [IdContrato] INT NOT NULL,
    [IdEPS] INT NOT NULL,
    [FechaInicio] DATE NOT NULL,
    [FechaFin] DATE NULL,
    [EsActual] BIT NOT NULL,
    [IdEstado] INT NOT NULL,
    [CreadoEn] DATETIME2 NOT NULL CONSTRAINT [DF_CONTRATO_EPS_HISTORICO_CreadoEn] DEFAULT (SYSUTCDATETIME()),
    [CreadoPor] INT NULL,
    [ActualizadoEn] DATETIME2 NULL,
    [ActualizadoPor] INT NULL,
    [EliminadoEn] DATETIME2 NULL,
    [EliminadoPor] INT NULL,
    [IpOrigen] VARCHAR(45) NULL,
    [AgenteUsuario] VARCHAR(500) NULL
);
GO

-- Histórico de estados del contrato.
CREATE TABLE [gestion_humana].[CONTRATO_ESTADO_HISTORICO] (
    [Id] INT IDENTITY(1,1) NOT NULL CONSTRAINT [PK_CONTRATO_ESTADO_HISTORICO] PRIMARY KEY,
    [IdContrato] INT NOT NULL,
    [IdEstado] INT NOT NULL,
    [FechaCambio] DATETIME NOT NULL,
    [IdPersonaResponsable] INT NULL,
    [Observacion] VARCHAR(255) NULL,
    [OrigenCambio] VARCHAR(50) NULL,
    [CreadoEn] DATETIME2 NOT NULL CONSTRAINT [DF_CONTRATO_ESTADO_HISTORICO_CreadoEn] DEFAULT (SYSUTCDATETIME()),
    [CreadoPor] INT NULL,
    [ActualizadoEn] DATETIME2 NULL,
    [ActualizadoPor] INT NULL,
    [EliminadoEn] DATETIME2 NULL,
    [EliminadoPor] INT NULL,
    [IpOrigen] VARCHAR(45) NULL,
    [AgenteUsuario] VARCHAR(500) NULL
);
GO

-- Histórico de fondo de cesantías por contrato.
CREATE TABLE [gestion_humana].[CONTRATO_FONDO_CESANTIA_HISTORICO] (
    [Id] INT IDENTITY(1,1) NOT NULL CONSTRAINT [PK_CONTRATO_FONDO_CESANTIA_HISTORICO] PRIMARY KEY,
    [IdContrato] INT NOT NULL,
    [IdFondoCesantia] INT NOT NULL,
    [FechaInicio] DATE NOT NULL,
    [FechaFin] DATE NULL,
    [EsActual] BIT NOT NULL,
    [IdEstado] INT NOT NULL,
    [CreadoEn] DATETIME2 NOT NULL CONSTRAINT [DF_CONTRATO_FONDO_CESANTIA_HISTORICO_CreadoEn] DEFAULT (SYSUTCDATETIME()),
    [CreadoPor] INT NULL,
    [ActualizadoEn] DATETIME2 NULL,
    [ActualizadoPor] INT NULL,
    [EliminadoEn] DATETIME2 NULL,
    [EliminadoPor] INT NULL,
    [IpOrigen] VARCHAR(45) NULL,
    [AgenteUsuario] VARCHAR(500) NULL
);
GO

-- Histórico de fondo de pensiones por contrato.
CREATE TABLE [gestion_humana].[CONTRATO_FONDO_PENSION_HISTORICO] (
    [Id] INT IDENTITY(1,1) NOT NULL CONSTRAINT [PK_CONTRATO_FONDO_PENSION_HISTORICO] PRIMARY KEY,
    [IdContrato] INT NOT NULL,
    [IdFondoPension] INT NOT NULL,
    [FechaInicio] DATE NOT NULL,
    [FechaFin] DATE NULL,
    [EsActual] BIT NOT NULL,
    [IdEstado] INT NOT NULL,
    [CreadoEn] DATETIME2 NOT NULL CONSTRAINT [DF_CONTRATO_FONDO_PENSION_HISTORICO_CreadoEn] DEFAULT (SYSUTCDATETIME()),
    [CreadoPor] INT NULL,
    [ActualizadoEn] DATETIME2 NULL,
    [ActualizadoPor] INT NULL,
    [EliminadoEn] DATETIME2 NULL,
    [EliminadoPor] INT NULL,
    [IpOrigen] VARCHAR(45) NULL,
    [AgenteUsuario] VARCHAR(500) NULL
);
GO

-- Novedades asociadas a un contrato.
CREATE TABLE [gestion_humana].[CONTRATO_NOVEDAD] (
    [Id] INT IDENTITY(1,1) NOT NULL CONSTRAINT [PK_CONTRATO_NOVEDAD] PRIMARY KEY,
    [IdContrato] INT NOT NULL,
    [IdTipoNovedad] INT NOT NULL,
    [FechaInicio] DATE NOT NULL,
    [FechaFin] DATE NULL,
    [Cantidad] DECIMAL(18, 2) NULL,
    [Valor] DECIMAL(18, 2) NULL,
    [Observacion] VARCHAR(255) NULL,
    [IdEstado] INT NOT NULL,
    [IdPersonaResponsable] INT NULL,
    [CreadoEn] DATETIME2 NOT NULL CONSTRAINT [DF_CONTRATO_NOVEDAD_CreadoEn] DEFAULT (SYSUTCDATETIME()),
    [CreadoPor] INT NULL,
    [ActualizadoEn] DATETIME2 NULL,
    [ActualizadoPor] INT NULL,
    [EliminadoEn] DATETIME2 NULL,
    [EliminadoPor] INT NULL,
    [IpOrigen] VARCHAR(45) NULL,
    [AgenteUsuario] VARCHAR(500) NULL
);
GO

-- Soportes de una novedad de contrato.
CREATE TABLE [gestion_humana].[CONTRATO_NOVEDAD_ARCHIVO] (
    [Id] INT IDENTITY(1,1) NOT NULL CONSTRAINT [PK_CONTRATO_NOVEDAD_ARCHIVO] PRIMARY KEY,
    [IdContratoNovedad] INT NOT NULL,
    [TipoDocumento] VARCHAR(50) NOT NULL,
    [NombreArchivo] VARCHAR(255) NOT NULL,
    [RutaArchivo] VARCHAR(500) NOT NULL,
    [VersionArchivo] INT NOT NULL,
    [FechaCarga] DATETIME NOT NULL,
    [IdPersonaResponsable] INT NULL,
    [IdEstado] INT NOT NULL,
    [CreadoEn] DATETIME2 NOT NULL CONSTRAINT [DF_CONTRATO_NOVEDAD_ARCHIVO_CreadoEn] DEFAULT (SYSUTCDATETIME()),
    [CreadoPor] INT NULL,
    [ActualizadoEn] DATETIME2 NULL,
    [ActualizadoPor] INT NULL,
    [EliminadoEn] DATETIME2 NULL,
    [EliminadoPor] INT NULL,
    [IpOrigen] VARCHAR(45) NULL,
    [AgenteUsuario] VARCHAR(500) NULL
);
GO

-- Otrosíes que modifican un contrato.
CREATE TABLE [gestion_humana].[CONTRATO_OTROSI] (
    [Id] INT IDENTITY(1,1) NOT NULL CONSTRAINT [PK_CONTRATO_OTROSI] PRIMARY KEY,
    [IdContrato] INT NOT NULL,
    [NumeroOtrosi] VARCHAR(50) NOT NULL,
    [TipoOtrosi] VARCHAR(50) NULL,
    [Descripcion] VARCHAR(500) NULL,
    [FechaFirma] DATE NOT NULL,
    [FechaInicioNueva] DATE NULL,
    [FechaFinNueva] DATE NULL,
    [ValorAnterior] DECIMAL(18, 2) NULL,
    [NuevoValor] DECIMAL(18, 2) NULL,
    [IdEstado] INT NOT NULL,
    [CreadoEn] DATETIME2 NOT NULL CONSTRAINT [DF_CONTRATO_OTROSI_CreadoEn] DEFAULT (SYSUTCDATETIME()),
    [CreadoPor] INT NULL,
    [ActualizadoEn] DATETIME2 NULL,
    [ActualizadoPor] INT NULL,
    [EliminadoEn] DATETIME2 NULL,
    [EliminadoPor] INT NULL,
    [IpOrigen] VARCHAR(45) NULL,
    [AgenteUsuario] VARCHAR(500) NULL
);
GO

-- Plantillas de contrato por empresa.
CREATE TABLE [gestion_humana].[CONTRATO_PLANTILLA] (
    [Id] INT IDENTITY(1,1) NOT NULL CONSTRAINT [PK_CONTRATO_PLANTILLA] PRIMARY KEY,
    [IdEmpresa] INT NOT NULL,
    [IdTipoRelacionContractual] INT NOT NULL,
    [IdTipoContrato] INT NOT NULL,
    [CodigoPlantilla] VARCHAR(50) NOT NULL,
    [NombrePlantilla] VARCHAR(100) NOT NULL,
    [DescripcionGeneral] VARCHAR(255) NULL,
    [IdEstado] INT NOT NULL,
    [CreadoEn] DATETIME2 NOT NULL CONSTRAINT [DF_CONTRATO_PLANTILLA_CreadoEn] DEFAULT (SYSUTCDATETIME()),
    [CreadoPor] INT NULL,
    [ActualizadoEn] DATETIME2 NULL,
    [ActualizadoPor] INT NULL,
    [EliminadoEn] DATETIME2 NULL,
    [EliminadoPor] INT NULL,
    [IpOrigen] VARCHAR(45) NULL,
    [AgenteUsuario] VARCHAR(500) NULL
);
GO

-- Versiones de una plantilla de contrato.
CREATE TABLE [gestion_humana].[CONTRATO_PLANTILLA_VERSION] (
    [Id] INT IDENTITY(1,1) NOT NULL CONSTRAINT [PK_CONTRATO_PLANTILLA_VERSION] PRIMARY KEY,
    [IdPlantilla] INT NOT NULL,
    [Version] INT NOT NULL,
    [TextoContrato] VARCHAR(MAX) NULL,
    [DuracionBase] VARCHAR(100) NULL,
    [TienePrestaciones] BIT NOT NULL,
    [RequiereCuentaCobro] BIT NOT NULL,
    [ActivaDesde] DATE NOT NULL,
    [ActivaHasta] DATE NULL,
    [IdEstado] INT NOT NULL,
    [CreadoEn] DATETIME2 NOT NULL CONSTRAINT [DF_CONTRATO_PLANTILLA_VERSION_CreadoEn] DEFAULT (SYSUTCDATETIME()),
    [CreadoPor] INT NULL,
    [ActualizadoEn] DATETIME2 NULL,
    [ActualizadoPor] INT NULL,
    [EliminadoEn] DATETIME2 NULL,
    [EliminadoPor] INT NULL,
    [IpOrigen] VARCHAR(45) NULL,
    [AgenteUsuario] VARCHAR(500) NULL
);
GO

-- Sedes asociadas a un contrato.
CREATE TABLE [gestion_humana].[CONTRATO_SEDE] (
    [Id] INT IDENTITY(1,1) NOT NULL CONSTRAINT [PK_CONTRATO_SEDE] PRIMARY KEY,
    [IdContrato] INT NOT NULL,
    [IdSede] INT NOT NULL,
    [FechaInicio] DATE NOT NULL,
    [FechaFin] DATE NULL,
    [EsActual] BIT NOT NULL,
    [IdEstado] INT NOT NULL,
    [CreadoEn] DATETIME2 NOT NULL CONSTRAINT [DF_CONTRATO_SEDE_CreadoEn] DEFAULT (SYSUTCDATETIME()),
    [CreadoPor] INT NULL,
    [ActualizadoEn] DATETIME2 NULL,
    [ActualizadoPor] INT NULL,
    [EliminadoEn] DATETIME2 NULL,
    [EliminadoPor] INT NULL,
    [IpOrigen] VARCHAR(45) NULL,
    [AgenteUsuario] VARCHAR(500) NULL
);
GO

-- Supervisores asociados a un contrato.
CREATE TABLE [gestion_humana].[CONTRATO_SUPERVISOR] (
    [Id] INT IDENTITY(1,1) NOT NULL CONSTRAINT [PK_CONTRATO_SUPERVISOR] PRIMARY KEY,
    [IdContrato] INT NOT NULL,
    [IdSupervisor] INT NOT NULL,
    [TipoSupervisor] VARCHAR(50) NULL,
    [FechaInicio] DATE NOT NULL,
    [FechaFin] DATE NULL,
    [IdEstado] INT NOT NULL,
    [CreadoEn] DATETIME2 NOT NULL CONSTRAINT [DF_CONTRATO_SUPERVISOR_CreadoEn] DEFAULT (SYSUTCDATETIME()),
    [CreadoPor] INT NULL,
    [ActualizadoEn] DATETIME2 NULL,
    [ActualizadoPor] INT NULL,
    [EliminadoEn] DATETIME2 NULL,
    [EliminadoPor] INT NULL,
    [IpOrigen] VARCHAR(45) NULL,
    [AgenteUsuario] VARCHAR(500) NULL
);
GO

-- Cuentas de cobro por contrato.
CREATE TABLE [gestion_humana].[CUENTA_COBRO] (
    [Id] INT IDENTITY(1,1) NOT NULL CONSTRAINT [PK_CUENTA_COBRO] PRIMARY KEY,
    [IdContrato] INT NOT NULL,
    [NumeroCuentaCobro] VARCHAR(50) NOT NULL,
    [PeriodoInicio] DATE NOT NULL,
    [PeriodoFin] DATE NOT NULL,
    [TipoCuentaCobro] VARCHAR(50) NOT NULL,
    [GeneradaPorEmpresa] BIT NOT NULL,
    [FechaRadicacion] DATETIME NOT NULL,
    [FechaAprobacion] DATETIME NULL,
    [FechaPago] DATETIME NULL,
    [ValorBruto] DECIMAL(18, 2) NOT NULL,
    [Descuentos] DECIMAL(18, 2) NULL,
    [ValorNeto] DECIMAL(18, 2) NOT NULL,
    [Observacion] VARCHAR(255) NULL,
    [IdEstado] INT NOT NULL,
    [CreadoEn] DATETIME2 NOT NULL CONSTRAINT [DF_CUENTA_COBRO_CreadoEn] DEFAULT (SYSUTCDATETIME()),
    [CreadoPor] INT NULL,
    [ActualizadoEn] DATETIME2 NULL,
    [ActualizadoPor] INT NULL,
    [EliminadoEn] DATETIME2 NULL,
    [EliminadoPor] INT NULL,
    [IpOrigen] VARCHAR(45) NULL,
    [AgenteUsuario] VARCHAR(500) NULL
);
GO

-- Archivos adjuntos de una cuenta de cobro.
CREATE TABLE [gestion_humana].[CUENTA_COBRO_ARCHIVO] (
    [Id] INT IDENTITY(1,1) NOT NULL CONSTRAINT [PK_CUENTA_COBRO_ARCHIVO] PRIMARY KEY,
    [IdCuentaCobro] INT NOT NULL,
    [NombreArchivo] VARCHAR(255) NOT NULL,
    [RutaArchivo] VARCHAR(500) NOT NULL,
    [TipoArchivo] VARCHAR(50) NULL,
    [FechaCarga] DATETIME NOT NULL,
    [IdPersonaResponsable] INT NULL,
    [CreadoEn] DATETIME2 NOT NULL CONSTRAINT [DF_CUENTA_COBRO_ARCHIVO_CreadoEn] DEFAULT (SYSUTCDATETIME()),
    [CreadoPor] INT NULL,
    [ActualizadoEn] DATETIME2 NULL,
    [ActualizadoPor] INT NULL,
    [EliminadoEn] DATETIME2 NULL,
    [EliminadoPor] INT NULL,
    [IpOrigen] VARCHAR(45) NULL,
    [AgenteUsuario] VARCHAR(500) NULL
);
GO

-- Conceptos y valores de una cuenta de cobro.
CREATE TABLE [gestion_humana].[CUENTA_COBRO_DETALLE] (
    [Id] INT IDENTITY(1,1) NOT NULL CONSTRAINT [PK_CUENTA_COBRO_DETALLE] PRIMARY KEY,
    [IdCuentaCobro] INT NOT NULL,
    [Concepto] VARCHAR(100) NOT NULL,
    [Cantidad] DECIMAL(18, 2) NOT NULL,
    [ValorUnitario] DECIMAL(18, 2) NOT NULL,
    [ValorTotal] DECIMAL(18, 2) NOT NULL,
    [Observacion] VARCHAR(255) NULL,
    [CreadoEn] DATETIME2 NOT NULL CONSTRAINT [DF_CUENTA_COBRO_DETALLE_CreadoEn] DEFAULT (SYSUTCDATETIME()),
    [CreadoPor] INT NULL,
    [ActualizadoEn] DATETIME2 NULL,
    [ActualizadoPor] INT NULL,
    [EliminadoEn] DATETIME2 NULL,
    [EliminadoPor] INT NULL,
    [IpOrigen] VARCHAR(45) NULL,
    [AgenteUsuario] VARCHAR(500) NULL
);
GO

-- Histórico de estados de la cuenta de cobro.
CREATE TABLE [gestion_humana].[CUENTA_COBRO_ESTADO_HISTORICO] (
    [Id] INT IDENTITY(1,1) NOT NULL CONSTRAINT [PK_CUENTA_COBRO_ESTADO_HISTORICO] PRIMARY KEY,
    [IdCuentaCobro] INT NOT NULL,
    [IdEstado] INT NOT NULL,
    [FechaCambio] DATETIME NOT NULL,
    [IdPersonaResponsable] INT NULL,
    [Observacion] VARCHAR(255) NULL,
    [CreadoEn] DATETIME2 NOT NULL CONSTRAINT [DF_CUENTA_COBRO_ESTADO_HISTORICO_CreadoEn] DEFAULT (SYSUTCDATETIME()),
    [CreadoPor] INT NULL,
    [ActualizadoEn] DATETIME2 NULL,
    [ActualizadoPor] INT NULL,
    [EliminadoEn] DATETIME2 NULL,
    [EliminadoPor] INT NULL,
    [IpOrigen] VARCHAR(45) NULL,
    [AgenteUsuario] VARCHAR(500) NULL
);
GO

-- Departamentos por país.
CREATE TABLE [gestion_humana].[DEPARTAMENTO] (
    [Id] INT IDENTITY(1,1) NOT NULL CONSTRAINT [PK_DEPARTAMENTO] PRIMARY KEY,
    [NombreDepartamento] VARCHAR(100) NOT NULL,
    [IdPais] INT NOT NULL,
    [CreadoEn] DATETIME2 NOT NULL CONSTRAINT [DF_DEPARTAMENTO_CreadoEn] DEFAULT (SYSUTCDATETIME()),
    [CreadoPor] INT NULL,
    [ActualizadoEn] DATETIME2 NULL,
    [ActualizadoPor] INT NULL,
    [EliminadoEn] DATETIME2 NULL,
    [EliminadoPor] INT NULL,
    [IpOrigen] VARCHAR(45) NULL,
    [AgenteUsuario] VARCHAR(500) NULL
);
GO

-- Empresas del grupo.
CREATE TABLE [gestion_humana].[EMPRESA] (
    [Id] INT IDENTITY(1,1) NOT NULL CONSTRAINT [PK_EMPRESA] PRIMARY KEY,
    [RazonSocial] VARCHAR(100) NOT NULL,
    [NIT] VARCHAR(20) NOT NULL,
    [IdCiudad] INT NOT NULL,
    [Direccion] VARCHAR(100) NOT NULL,
    [Telefono] VARCHAR(20) NOT NULL,
    [PeriodoPago] VARCHAR(20) NOT NULL,
    [CreadoEn] DATETIME2 NOT NULL CONSTRAINT [DF_EMPRESA_CreadoEn] DEFAULT (SYSUTCDATETIME()),
    [CreadoPor] INT NULL,
    [ActualizadoEn] DATETIME2 NULL,
    [ActualizadoPor] INT NULL,
    [EliminadoEn] DATETIME2 NULL,
    [EliminadoPor] INT NULL,
    [IpOrigen] VARCHAR(45) NULL,
    [AgenteUsuario] VARCHAR(500) NULL
);
GO

-- Entidades promotoras de salud.
CREATE TABLE [gestion_humana].[EPS] (
    [Id] INT IDENTITY(1,1) NOT NULL CONSTRAINT [PK_EPS] PRIMARY KEY,
    [NombreEPS] VARCHAR(50) NOT NULL,
    [NIT] VARCHAR(20) NOT NULL,
    [Telefono1] VARCHAR(20) NULL,
    [Telefono2] VARCHAR(20) NULL,
    [Correo] VARCHAR(100) NULL,
    [Contacto] VARCHAR(100) NULL,
    [CreadoEn] DATETIME2 NOT NULL CONSTRAINT [DF_EPS_CreadoEn] DEFAULT (SYSUTCDATETIME()),
    [CreadoPor] INT NULL,
    [ActualizadoEn] DATETIME2 NULL,
    [ActualizadoPor] INT NULL,
    [EliminadoEn] DATETIME2 NULL,
    [EliminadoPor] INT NULL,
    [IpOrigen] VARCHAR(45) NULL,
    [AgenteUsuario] VARCHAR(500) NULL
);
GO

-- Catálogo genérico de estados por tipo.
CREATE TABLE [gestion_humana].[ESTADO] (
    [Id] INT IDENTITY(1,1) NOT NULL CONSTRAINT [PK_ESTADO] PRIMARY KEY,
    [TipoEstado] VARCHAR(50) NOT NULL,
    [Descripcion] VARCHAR(50) NOT NULL,
    [CreadoEn] DATETIME2 NOT NULL CONSTRAINT [DF_ESTADO_CreadoEn] DEFAULT (SYSUTCDATETIME()),
    [CreadoPor] INT NULL,
    [ActualizadoEn] DATETIME2 NULL,
    [ActualizadoPor] INT NULL,
    [EliminadoEn] DATETIME2 NULL,
    [EliminadoPor] INT NULL,
    [IpOrigen] VARCHAR(45) NULL,
    [AgenteUsuario] VARCHAR(500) NULL
);
GO

-- Catálogo de estados civiles.
CREATE TABLE [gestion_humana].[ESTADO_CIVIL] (
    [Id] INT IDENTITY(1,1) NOT NULL CONSTRAINT [PK_ESTADO_CIVIL] PRIMARY KEY,
    [Descripcion] VARCHAR(50) NOT NULL,
    [CreadoEn] DATETIME2 NOT NULL CONSTRAINT [DF_ESTADO_CIVIL_CreadoEn] DEFAULT (SYSUTCDATETIME()),
    [CreadoPor] INT NULL,
    [ActualizadoEn] DATETIME2 NULL,
    [ActualizadoPor] INT NULL,
    [EliminadoEn] DATETIME2 NULL,
    [EliminadoPor] INT NULL,
    [IpOrigen] VARCHAR(45) NULL,
    [AgenteUsuario] VARCHAR(500) NULL
);
GO

-- Fondos de pensión y cesantías.
CREATE TABLE [gestion_humana].[FONDO] (
    [Id] INT IDENTITY(1,1) NOT NULL CONSTRAINT [PK_FONDO] PRIMARY KEY,
    [NombreFondo] VARCHAR(50) NOT NULL,
    [NIT] VARCHAR(20) NOT NULL,
    [TipoFondo] VARCHAR(50) NULL,
    [Telefono1] VARCHAR(20) NULL,
    [Telefono2] VARCHAR(20) NULL,
    [Correo] VARCHAR(100) NULL,
    [Contacto] VARCHAR(100) NULL,
    [CreadoEn] DATETIME2 NOT NULL CONSTRAINT [DF_FONDO_CreadoEn] DEFAULT (SYSUTCDATETIME()),
    [CreadoPor] INT NULL,
    [ActualizadoEn] DATETIME2 NULL,
    [ActualizadoPor] INT NULL,
    [EliminadoEn] DATETIME2 NULL,
    [EliminadoPor] INT NULL,
    [IpOrigen] VARCHAR(45) NULL,
    [AgenteUsuario] VARCHAR(500) NULL
);
GO

-- Catálogo de géneros.
CREATE TABLE [gestion_humana].[GENERO] (
    [Id] INT IDENTITY(1,1) NOT NULL CONSTRAINT [PK_GENERO] PRIMARY KEY,
    [Descripcion] VARCHAR(50) NOT NULL,
    [CreadoEn] DATETIME2 NOT NULL CONSTRAINT [DF_GENERO_CreadoEn] DEFAULT (SYSUTCDATETIME()),
    [CreadoPor] INT NULL,
    [ActualizadoEn] DATETIME2 NULL,
    [ActualizadoPor] INT NULL,
    [EliminadoEn] DATETIME2 NULL,
    [EliminadoPor] INT NULL,
    [IpOrigen] VARCHAR(45) NULL,
    [AgenteUsuario] VARCHAR(500) NULL
);
GO

-- Horarios laborales por empresa.
CREATE TABLE [gestion_humana].[HORARIO] (
    [Id] INT IDENTITY(1,1) NOT NULL CONSTRAINT [PK_HORARIO] PRIMARY KEY,
    [IdEmpresa] INT NOT NULL,
    [NombreHorario] VARCHAR(100) NOT NULL,
    [Descripcion] VARCHAR(255) NULL,
    [IdEstado] INT NOT NULL,
    [CreadoEn] DATETIME2 NOT NULL CONSTRAINT [DF_HORARIO_CreadoEn] DEFAULT (SYSUTCDATETIME()),
    [CreadoPor] INT NULL,
    [ActualizadoEn] DATETIME2 NULL,
    [ActualizadoPor] INT NULL,
    [EliminadoEn] DATETIME2 NULL,
    [EliminadoPor] INT NULL,
    [IpOrigen] VARCHAR(45) NULL,
    [AgenteUsuario] VARCHAR(500) NULL
);
GO

-- Pausas dentro de un horario.
CREATE TABLE [gestion_humana].[HORARIO_BREAK] (
    [Id] INT IDENTITY(1,1) NOT NULL CONSTRAINT [PK_HORARIO_BREAK] PRIMARY KEY,
    [IdHorarioDetalle] INT NOT NULL,
    [NombreBreak] VARCHAR(50) NOT NULL,
    [HoraInicio] TIME(7) NOT NULL,
    [HoraFin] TIME(7) NOT NULL,
    [IdEstado] INT NOT NULL,
    [CreadoEn] DATETIME2 NOT NULL CONSTRAINT [DF_HORARIO_BREAK_CreadoEn] DEFAULT (SYSUTCDATETIME()),
    [CreadoPor] INT NULL,
    [ActualizadoEn] DATETIME2 NULL,
    [ActualizadoPor] INT NULL,
    [EliminadoEn] DATETIME2 NULL,
    [EliminadoPor] INT NULL,
    [IpOrigen] VARCHAR(45) NULL,
    [AgenteUsuario] VARCHAR(500) NULL
);
GO

-- Jornadas por día de la semana.
CREATE TABLE [gestion_humana].[HORARIO_DETALLE] (
    [Id] INT IDENTITY(1,1) NOT NULL CONSTRAINT [PK_HORARIO_DETALLE] PRIMARY KEY,
    [IdHorario] INT NOT NULL,
    [DiaSemana] TINYINT NOT NULL,
    [HoraEntrada] TIME(7) NOT NULL,
    [HoraSalida] TIME(7) NOT NULL,
    [BreakMinutos] INT NULL,
    [OrdenJornada] INT NOT NULL,
    [IdEstado] INT NOT NULL,
    [CreadoEn] DATETIME2 NOT NULL CONSTRAINT [DF_HORARIO_DETALLE_CreadoEn] DEFAULT (SYSUTCDATETIME()),
    [CreadoPor] INT NULL,
    [ActualizadoEn] DATETIME2 NULL,
    [ActualizadoPor] INT NULL,
    [EliminadoEn] DATETIME2 NULL,
    [EliminadoPor] INT NULL,
    [IpOrigen] VARCHAR(45) NULL,
    [AgenteUsuario] VARCHAR(500) NULL
);
GO

-- Log de eventos de la aplicación.
CREATE TABLE [gestion_humana].[LOG_APLICACION] (
    [Id] BIGINT IDENTITY(1,1) NOT NULL CONSTRAINT [PK_LOG_APLICACION] PRIMARY KEY,
    [Nivel] VARCHAR(20) NOT NULL,
    [Modulo] VARCHAR(100) NULL,
    [Mensaje] VARCHAR(500) NOT NULL,
    [Detalle] VARCHAR(MAX) NULL,
    [TraceId] VARCHAR(100) NULL,
    [IdPersona] INT NULL,
    [UsuarioExterno] VARCHAR(150) NULL,
    [FechaLog] DATETIME NOT NULL,
    [CreadoEn] DATETIME2 NOT NULL CONSTRAINT [DF_LOG_APLICACION_CreadoEn] DEFAULT (SYSUTCDATETIME()),
    [CreadoPor] INT NULL,
    [ActualizadoEn] DATETIME2 NULL,
    [ActualizadoPor] INT NULL,
    [EliminadoEn] DATETIME2 NULL,
    [EliminadoPor] INT NULL,
    [IpOrigen] VARCHAR(45) NULL,
    [AgenteUsuario] VARCHAR(500) NULL
);
GO

-- Registro de inicios de sesión.
CREATE TABLE [gestion_humana].[LOG_LOGIN] (
    [Id] BIGINT IDENTITY(1,1) NOT NULL CONSTRAINT [PK_LOG_LOGIN] PRIMARY KEY,
    [IdPersona] INT NULL,
    [UsuarioExterno] VARCHAR(150) NULL,
    [Proveedor] VARCHAR(50) NOT NULL,
    [FechaLogin] DATETIME NOT NULL,
    [Exitoso] BIT NOT NULL,
    [Mensaje] VARCHAR(255) NULL,
    [CreadoEn] DATETIME2 NOT NULL CONSTRAINT [DF_LOG_LOGIN_CreadoEn] DEFAULT (SYSUTCDATETIME()),
    [CreadoPor] INT NULL,
    [ActualizadoEn] DATETIME2 NULL,
    [ActualizadoPor] INT NULL,
    [EliminadoEn] DATETIME2 NULL,
    [EliminadoPor] INT NULL,
    [IpOrigen] VARCHAR(45) NULL,
    [AgenteUsuario] VARCHAR(500) NULL
);
GO

-- Notificaciones dirigidas a una persona.
CREATE TABLE [gestion_humana].[NOTIFICACION] (
    [Id] BIGINT IDENTITY(1,1) NOT NULL CONSTRAINT [PK_NOTIFICACION] PRIMARY KEY,
    [IdPersona] INT NOT NULL,
    [Titulo] VARCHAR(150) NOT NULL,
    [Mensaje] VARCHAR(500) NOT NULL,
    [TipoNotificacion] VARCHAR(50) NOT NULL,
    [Leida] BIT NOT NULL,
    [FechaEnvio] DATETIME NOT NULL,
    [FechaLectura] DATETIME NULL,
    [IdEstado] INT NOT NULL,
    [CreadoEn] DATETIME2 NOT NULL CONSTRAINT [DF_NOTIFICACION_CreadoEn] DEFAULT (SYSUTCDATETIME()),
    [CreadoPor] INT NULL,
    [ActualizadoEn] DATETIME2 NULL,
    [ActualizadoPor] INT NULL,
    [EliminadoEn] DATETIME2 NULL,
    [EliminadoPor] INT NULL,
    [IpOrigen] VARCHAR(45) NULL,
    [AgenteUsuario] VARCHAR(500) NULL
);
GO

-- Intentos de envío de notificaciones.
CREATE TABLE [gestion_humana].[NOTIFICACION_LOG] (
    [Id] BIGINT IDENTITY(1,1) NOT NULL CONSTRAINT [PK_NOTIFICACION_LOG] PRIMARY KEY,
    [IdNotificacion] BIGINT NOT NULL,
    [Canal] VARCHAR(50) NOT NULL,
    [Resultado] VARCHAR(50) NOT NULL,
    [Detalle] VARCHAR(255) NULL,
    [FechaIntento] DATETIME NOT NULL,
    [CreadoEn] DATETIME2 NOT NULL CONSTRAINT [DF_NOTIFICACION_LOG_CreadoEn] DEFAULT (SYSUTCDATETIME()),
    [CreadoPor] INT NULL,
    [ActualizadoEn] DATETIME2 NULL,
    [ActualizadoPor] INT NULL,
    [EliminadoEn] DATETIME2 NULL,
    [EliminadoPor] INT NULL,
    [IpOrigen] VARCHAR(45) NULL,
    [AgenteUsuario] VARCHAR(500) NULL
);
GO

-- Archivos adjuntos de un otrosí.
CREATE TABLE [gestion_humana].[OTROSI_ARCHIVO] (
    [Id] INT IDENTITY(1,1) NOT NULL CONSTRAINT [PK_OTROSI_ARCHIVO] PRIMARY KEY,
    [IdOtrosi] INT NOT NULL,
    [TipoDocumento] VARCHAR(50) NOT NULL,
    [NombreArchivo] VARCHAR(255) NOT NULL,
    [RutaArchivo] VARCHAR(500) NOT NULL,
    [FechaCarga] DATETIME NOT NULL,
    [IdPersonaResponsable] INT NULL,
    [IdEstado] INT NOT NULL,
    [CreadoEn] DATETIME2 NOT NULL CONSTRAINT [DF_OTROSI_ARCHIVO_CreadoEn] DEFAULT (SYSUTCDATETIME()),
    [CreadoPor] INT NULL,
    [ActualizadoEn] DATETIME2 NULL,
    [ActualizadoPor] INT NULL,
    [EliminadoEn] DATETIME2 NULL,
    [EliminadoPor] INT NULL,
    [IpOrigen] VARCHAR(45) NULL,
    [AgenteUsuario] VARCHAR(500) NULL
);
GO

-- Catálogo de países.
CREATE TABLE [gestion_humana].[PAIS] (
    [Id] INT IDENTITY(1,1) NOT NULL CONSTRAINT [PK_PAIS] PRIMARY KEY,
    [NombrePais] VARCHAR(100) NOT NULL,
    [CreadoEn] DATETIME2 NOT NULL CONSTRAINT [DF_PAIS_CreadoEn] DEFAULT (SYSUTCDATETIME()),
    [CreadoPor] INT NULL,
    [ActualizadoEn] DATETIME2 NULL,
    [ActualizadoPor] INT NULL,
    [EliminadoEn] DATETIME2 NULL,
    [EliminadoPor] INT NULL,
    [IpOrigen] VARCHAR(45) NULL,
    [AgenteUsuario] VARCHAR(500) NULL
);
GO

-- Parámetros configurables del sistema.
CREATE TABLE [gestion_humana].[PARAMETRO_SISTEMA] (
    [Id] INT IDENTITY(1,1) NOT NULL CONSTRAINT [PK_PARAMETRO_SISTEMA] PRIMARY KEY,
    [Codigo] VARCHAR(100) NOT NULL,
    [NombreParametro] VARCHAR(100) NOT NULL,
    [Valor] VARCHAR(500) NOT NULL,
    [TipoDato] VARCHAR(50) NOT NULL,
    [Descripcion] VARCHAR(255) NULL,
    [IdEstado] INT NOT NULL,
    [CreadoEn] DATETIME2 NOT NULL CONSTRAINT [DF_PARAMETRO_SISTEMA_CreadoEn] DEFAULT (SYSUTCDATETIME()),
    [CreadoPor] INT NULL,
    [ActualizadoEn] DATETIME2 NULL,
    [ActualizadoPor] INT NULL,
    [EliminadoEn] DATETIME2 NULL,
    [EliminadoPor] INT NULL,
    [IpOrigen] VARCHAR(45) NULL,
    [AgenteUsuario] VARCHAR(500) NULL
);
GO

-- Maestro de personas (empleados y terceros).
CREATE TABLE [gestion_humana].[PERSONA] (
    [Id] INT IDENTITY(1,1) NOT NULL CONSTRAINT [PK_PERSONA] PRIMARY KEY,
    [IdTipoDocumento] INT NOT NULL,
    [NumeroDocumento] VARCHAR(30) NOT NULL,
    [PrimerNombre] VARCHAR(50) NOT NULL,
    [SegundoNombre] VARCHAR(50) NULL,
    [PrimerApellido] VARCHAR(50) NOT NULL,
    [SegundoApellido] VARCHAR(50) NULL,
    [FechaNacimiento] DATE NULL,
    [IdGenero] INT NOT NULL,
    [IdEstadoCivil] INT NOT NULL,
    [IdEstado] INT NOT NULL,
    [CreadoEn] DATETIME2 NOT NULL CONSTRAINT [DF_PERSONA_CreadoEn] DEFAULT (SYSUTCDATETIME()),
    [CreadoPor] INT NULL,
    [ActualizadoEn] DATETIME2 NULL,
    [ActualizadoPor] INT NULL,
    [EliminadoEn] DATETIME2 NULL,
    [EliminadoPor] INT NULL,
    [IpOrigen] VARCHAR(45) NULL,
    [AgenteUsuario] VARCHAR(500) NULL
);
GO

-- Archivos adjuntos de una persona.
CREATE TABLE [gestion_humana].[PERSONA_ARCHIVOS] (
    [Id] INT IDENTITY(1,1) NOT NULL CONSTRAINT [PK_PERSONA_ARCHIVOS] PRIMARY KEY,
    [IdPersona] INT NOT NULL,
    [TipoArchivo] VARCHAR(50) NOT NULL,
    [NombreArchivo] VARCHAR(255) NOT NULL,
    [RutaArchivo] VARCHAR(500) NOT NULL,
    [FechaCarga] DATETIME NOT NULL,
    [IdEstado] INT NOT NULL,
    [CreadoEn] DATETIME2 NOT NULL CONSTRAINT [DF_PERSONA_ARCHIVOS_CreadoEn] DEFAULT (SYSUTCDATETIME()),
    [CreadoPor] INT NULL,
    [ActualizadoEn] DATETIME2 NULL,
    [ActualizadoPor] INT NULL,
    [EliminadoEn] DATETIME2 NULL,
    [EliminadoPor] INT NULL,
    [IpOrigen] VARCHAR(45) NULL,
    [AgenteUsuario] VARCHAR(500) NULL
);
GO

-- Datos de contacto y dirección de una persona.
CREATE TABLE [gestion_humana].[PERSONA_CONTACTO] (
    [Id] INT IDENTITY(1,1) NOT NULL CONSTRAINT [PK_PERSONA_CONTACTO] PRIMARY KEY,
    [IdPersona] INT NOT NULL,
    [CorreoPersonal] VARCHAR(100) NULL,
    [TelefonoFijo] VARCHAR(20) NULL,
    [Celular] VARCHAR(20) NOT NULL,
    [Direccion] VARCHAR(100) NOT NULL,
    [IdCiudad] INT NOT NULL,
    [CodigoPostal] VARCHAR(10) NULL,
    [CreadoEn] DATETIME2 NOT NULL CONSTRAINT [DF_PERSONA_CONTACTO_CreadoEn] DEFAULT (SYSUTCDATETIME()),
    [CreadoPor] INT NULL,
    [ActualizadoEn] DATETIME2 NULL,
    [ActualizadoPor] INT NULL,
    [EliminadoEn] DATETIME2 NULL,
    [EliminadoPor] INT NULL,
    [IpOrigen] VARCHAR(45) NULL,
    [AgenteUsuario] VARCHAR(500) NULL
);
GO

-- Histórico de contratos por persona.
CREATE TABLE [gestion_humana].[PERSONA_CONTRATO_HISTORICO] (
    [Id] INT IDENTITY(1,1) NOT NULL CONSTRAINT [PK_PERSONA_CONTRATO_HISTORICO] PRIMARY KEY,
    [IdPersona] INT NOT NULL,
    [IdContrato] INT NOT NULL,
    [FechaInicio] DATE NOT NULL,
    [FechaFin] DATE NULL,
    [IdEstado] INT NOT NULL,
    [CreadoEn] DATETIME2 NOT NULL CONSTRAINT [DF_PERSONA_CONTRATO_HISTORICO_CreadoEn] DEFAULT (SYSUTCDATETIME()),
    [CreadoPor] INT NULL,
    [ActualizadoEn] DATETIME2 NULL,
    [ActualizadoPor] INT NULL,
    [EliminadoEn] DATETIME2 NULL,
    [EliminadoPor] INT NULL,
    [IpOrigen] VARCHAR(45) NULL,
    [AgenteUsuario] VARCHAR(500) NULL
);
GO

-- Contactos de emergencia de una persona.
CREATE TABLE [gestion_humana].[PERSONA_EMERGENCIA] (
    [Id] INT IDENTITY(1,1) NOT NULL CONSTRAINT [PK_PERSONA_EMERGENCIA] PRIMARY KEY,
    [IdPersona] INT NOT NULL,
    [NombreContacto] VARCHAR(100) NOT NULL,
    [Parentesco] VARCHAR(50) NOT NULL,
    [Telefono] VARCHAR(20) NOT NULL,
    [Direccion] VARCHAR(100) NULL,
    [IdEstado] INT NOT NULL,
    [CreadoEn] DATETIME2 NOT NULL CONSTRAINT [DF_PERSONA_EMERGENCIA_CreadoEn] DEFAULT (SYSUTCDATETIME()),
    [CreadoPor] INT NULL,
    [ActualizadoEn] DATETIME2 NULL,
    [ActualizadoPor] INT NULL,
    [EliminadoEn] DATETIME2 NULL,
    [EliminadoPor] INT NULL,
    [IpOrigen] VARCHAR(45) NULL,
    [AgenteUsuario] VARCHAR(500) NULL
);
GO

-- Histórico de empresas por persona.
CREATE TABLE [gestion_humana].[PERSONA_EMPRESA_HISTORICO] (
    [Id] INT IDENTITY(1,1) NOT NULL CONSTRAINT [PK_PERSONA_EMPRESA_HISTORICO] PRIMARY KEY,
    [IdPersona] INT NOT NULL,
    [IdEmpresa] INT NOT NULL,
    [FechaInicio] DATE NOT NULL,
    [FechaFin] DATE NULL,
    [IdEstado] INT NOT NULL,
    [CreadoEn] DATETIME2 NOT NULL CONSTRAINT [DF_PERSONA_EMPRESA_HISTORICO_CreadoEn] DEFAULT (SYSUTCDATETIME()),
    [CreadoPor] INT NULL,
    [ActualizadoEn] DATETIME2 NULL,
    [ActualizadoPor] INT NULL,
    [EliminadoEn] DATETIME2 NULL,
    [EliminadoPor] INT NULL,
    [IpOrigen] VARCHAR(45) NULL,
    [AgenteUsuario] VARCHAR(500) NULL
);
GO

-- Identidades externas (SSO/directorio) de una persona.
CREATE TABLE [gestion_humana].[PERSONA_IDENTIDAD] (
    [Id] INT IDENTITY(1,1) NOT NULL CONSTRAINT [PK_PERSONA_IDENTIDAD] PRIMARY KEY,
    [IdPersona] INT NOT NULL,
    [Proveedor] VARCHAR(50) NOT NULL,
    [IdentificadorExterno] VARCHAR(150) NOT NULL,
    [UsuarioDominio] VARCHAR(100) NULL,
    [CorreoCorporativo] VARCHAR(150) NULL,
    [UltimoLogin] DATETIME NULL,
    [IdEstado] INT NOT NULL,
    [CreadoEn] DATETIME2 NOT NULL CONSTRAINT [DF_PERSONA_IDENTIDAD_CreadoEn] DEFAULT (SYSUTCDATETIME()),
    [CreadoPor] INT NULL,
    [ActualizadoEn] DATETIME2 NULL,
    [ActualizadoPor] INT NULL,
    [EliminadoEn] DATETIME2 NULL,
    [EliminadoPor] INT NULL,
    [IpOrigen] VARCHAR(45) NULL,
    [AgenteUsuario] VARCHAR(500) NULL
);
GO

-- Remuneraciones por contrato y concepto.
CREATE TABLE [gestion_humana].[REMUNERACION] (
    [Id] INT IDENTITY(1,1) NOT NULL CONSTRAINT [PK_REMUNERACION] PRIMARY KEY,
    [IdContrato] INT NOT NULL,
    [IdConcepto] INT NOT NULL,
    [Valor] DECIMAL(18, 2) NOT NULL,
    [FechaInicio] DATE NOT NULL,
    [FechaFin] DATE NULL,
    [EsActual] BIT NOT NULL,
    [Observacion] VARCHAR(255) NULL,
    [IdEstado] INT NOT NULL,
    [CreadoEn] DATETIME2 NOT NULL CONSTRAINT [DF_REMUNERACION_CreadoEn] DEFAULT (SYSUTCDATETIME()),
    [CreadoPor] INT NULL,
    [ActualizadoEn] DATETIME2 NULL,
    [ActualizadoPor] INT NULL,
    [EliminadoEn] DATETIME2 NULL,
    [EliminadoPor] INT NULL,
    [IpOrigen] VARCHAR(45) NULL,
    [AgenteUsuario] VARCHAR(500) NULL
);
GO

-- Conceptos de remuneración.
CREATE TABLE [gestion_humana].[REMUNERACION_CONCEPTO] (
    [Id] INT IDENTITY(1,1) NOT NULL CONSTRAINT [PK_REMUNERACION_CONCEPTO] PRIMARY KEY,
    [NombreConcepto] VARCHAR(50) NOT NULL,
    [Descripcion] VARCHAR(255) NULL,
    [IdEstado] INT NOT NULL,
    [CreadoEn] DATETIME2 NOT NULL CONSTRAINT [DF_REMUNERACION_CONCEPTO_CreadoEn] DEFAULT (SYSUTCDATETIME()),
    [CreadoPor] INT NULL,
    [ActualizadoEn] DATETIME2 NULL,
    [ActualizadoPor] INT NULL,
    [EliminadoEn] DATETIME2 NULL,
    [EliminadoPor] INT NULL,
    [IpOrigen] VARCHAR(45) NULL,
    [AgenteUsuario] VARCHAR(500) NULL
);
GO

-- Sedes por empresa.
CREATE TABLE [gestion_humana].[SEDE] (
    [Id] INT IDENTITY(1,1) NOT NULL CONSTRAINT [PK_SEDE] PRIMARY KEY,
    [IdEmpresa] INT NOT NULL,
    [NombreSede] VARCHAR(100) NOT NULL,
    [Direccion] VARCHAR(150) NOT NULL,
    [IdCiudad] INT NOT NULL,
    [Telefono] VARCHAR(20) NULL,
    [IdEstado] INT NOT NULL,
    [CreadoEn] DATETIME2 NOT NULL CONSTRAINT [DF_SEDE_CreadoEn] DEFAULT (SYSUTCDATETIME()),
    [CreadoPor] INT NULL,
    [ActualizadoEn] DATETIME2 NULL,
    [ActualizadoPor] INT NULL,
    [EliminadoEn] DATETIME2 NULL,
    [EliminadoPor] INT NULL,
    [IpOrigen] VARCHAR(45) NULL,
    [AgenteUsuario] VARCHAR(500) NULL
);
GO

-- Supervisores por empresa.
CREATE TABLE [gestion_humana].[SUPERVISOR_EMPRESA] (
    [Id] INT IDENTITY(1,1) NOT NULL CONSTRAINT [PK_SUPERVISOR_EMPRESA] PRIMARY KEY,
    [IdSupervisor] INT NOT NULL,
    [IdEmpresa] INT NOT NULL,
    [FechaInicio] DATE NOT NULL,
    [FechaFin] DATE NULL,
    [IdEstado] INT NOT NULL,
    [CreadoEn] DATETIME2 NOT NULL CONSTRAINT [DF_SUPERVISOR_EMPRESA_CreadoEn] DEFAULT (SYSUTCDATETIME()),
    [CreadoPor] INT NULL,
    [ActualizadoEn] DATETIME2 NULL,
    [ActualizadoPor] INT NULL,
    [EliminadoEn] DATETIME2 NULL,
    [EliminadoPor] INT NULL,
    [IpOrigen] VARCHAR(45) NULL,
    [AgenteUsuario] VARCHAR(500) NULL
);
GO

-- Tipos de contrato.
CREATE TABLE [gestion_humana].[TIPO_CONTRATO] (
    [Id] INT IDENTITY(1,1) NOT NULL CONSTRAINT [PK_TIPO_CONTRATO] PRIMARY KEY,
    [Nombre] VARCHAR(100) NOT NULL,
    [CreadoEn] DATETIME2 NOT NULL CONSTRAINT [DF_TIPO_CONTRATO_CreadoEn] DEFAULT (SYSUTCDATETIME()),
    [CreadoPor] INT NULL,
    [ActualizadoEn] DATETIME2 NULL,
    [ActualizadoPor] INT NULL,
    [EliminadoEn] DATETIME2 NULL,
    [EliminadoPor] INT NULL,
    [IpOrigen] VARCHAR(45) NULL,
    [AgenteUsuario] VARCHAR(500) NULL
);
GO

-- Tipos de documento de identificación.
CREATE TABLE [gestion_humana].[TIPO_IDENTIFICACION] (
    [Id] INT IDENTITY(1,1) NOT NULL CONSTRAINT [PK_TIPO_IDENTIFICACION] PRIMARY KEY,
    [Descripcion] VARCHAR(50) NOT NULL,
    [CreadoEn] DATETIME2 NOT NULL CONSTRAINT [DF_TIPO_IDENTIFICACION_CreadoEn] DEFAULT (SYSUTCDATETIME()),
    [CreadoPor] INT NULL,
    [ActualizadoEn] DATETIME2 NULL,
    [ActualizadoPor] INT NULL,
    [EliminadoEn] DATETIME2 NULL,
    [EliminadoPor] INT NULL,
    [IpOrigen] VARCHAR(45) NULL,
    [AgenteUsuario] VARCHAR(500) NULL
);
GO

-- Tipos de novedad de contrato.
CREATE TABLE [gestion_humana].[TIPO_NOVEDAD] (
    [Id] INT IDENTITY(1,1) NOT NULL CONSTRAINT [PK_TIPO_NOVEDAD] PRIMARY KEY,
    [NombreTipoNovedad] VARCHAR(100) NOT NULL,
    [Descripcion] VARCHAR(255) NULL,
    [AfectaPago] BIT NOT NULL,
    [RequiereSoporte] BIT NOT NULL,
    [IdEstado] INT NOT NULL,
    [CreadoEn] DATETIME2 NOT NULL CONSTRAINT [DF_TIPO_NOVEDAD_CreadoEn] DEFAULT (SYSUTCDATETIME()),
    [CreadoPor] INT NULL,
    [ActualizadoEn] DATETIME2 NULL,
    [ActualizadoPor] INT NULL,
    [EliminadoEn] DATETIME2 NULL,
    [EliminadoPor] INT NULL,
    [IpOrigen] VARCHAR(45) NULL,
    [AgenteUsuario] VARCHAR(500) NULL
);
GO

-- Tipos de relación contractual.
CREATE TABLE [gestion_humana].[TIPO_RELACION_CONTRACTUAL] (
    [Id] INT IDENTITY(1,1) NOT NULL CONSTRAINT [PK_TIPO_RELACION_CONTRACTUAL] PRIMARY KEY,
    [Nombre] VARCHAR(50) NOT NULL,
    [CreadoEn] DATETIME2 NOT NULL CONSTRAINT [DF_TIPO_RELACION_CONTRACTUAL_CreadoEn] DEFAULT (SYSUTCDATETIME()),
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
ALTER TABLE [gestion_humana].[AREA] ADD CONSTRAINT [FK_AREA_IdEmpresa_EMPRESA] FOREIGN KEY ([IdEmpresa]) REFERENCES [gestion_humana].[EMPRESA]([Id]);
GO
ALTER TABLE [gestion_humana].[AREA] ADD CONSTRAINT [FK_AREA_IdEstado_ESTADO] FOREIGN KEY ([IdEstado]) REFERENCES [gestion_humana].[ESTADO]([Id]);
GO
ALTER TABLE [gestion_humana].[AREA_SUPERVISOR] ADD CONSTRAINT [FK_AREA_SUPERVISOR_IdArea_AREA] FOREIGN KEY ([IdArea]) REFERENCES [gestion_humana].[AREA]([Id]);
GO
ALTER TABLE [gestion_humana].[AREA_SUPERVISOR] ADD CONSTRAINT [FK_AREA_SUPERVISOR_IdEstado_ESTADO] FOREIGN KEY ([IdEstado]) REFERENCES [gestion_humana].[ESTADO]([Id]);
GO
ALTER TABLE [gestion_humana].[AREA_SUPERVISOR] ADD CONSTRAINT [FK_AREA_SUPERVISOR_IdSupervisor_PERSONA] FOREIGN KEY ([IdSupervisor]) REFERENCES [gestion_humana].[PERSONA]([Id]);
GO
ALTER TABLE [gestion_humana].[AUDITORIA_DETALLE] ADD CONSTRAINT [FK_AUDITORIA_DETALLE_IdEvento_AUDITORIA_EVENTO] FOREIGN KEY ([IdEvento]) REFERENCES [gestion_humana].[AUDITORIA_EVENTO]([Id]);
GO
ALTER TABLE [gestion_humana].[AUDITORIA_EVENTO] ADD CONSTRAINT [FK_AUDITORIA_EVENTO_IdPersonaResponsable_PERSONA] FOREIGN KEY ([IdPersonaResponsable]) REFERENCES [gestion_humana].[PERSONA]([Id]);
GO
ALTER TABLE [gestion_humana].[CARGO] ADD CONSTRAINT [FK_CARGO_IdArea_AREA] FOREIGN KEY ([IdArea]) REFERENCES [gestion_humana].[AREA]([Id]);
GO
ALTER TABLE [gestion_humana].[CARGO] ADD CONSTRAINT [FK_CARGO_IdEstado_ESTADO] FOREIGN KEY ([IdEstado]) REFERENCES [gestion_humana].[ESTADO]([Id]);
GO
ALTER TABLE [gestion_humana].[CARGO] ADD CONSTRAINT [FK_CARGO_IdHorario_HORARIO] FOREIGN KEY ([IdHorario]) REFERENCES [gestion_humana].[HORARIO]([Id]);
GO
ALTER TABLE [gestion_humana].[CIUDAD] ADD CONSTRAINT [FK_CIUDAD_IdDepartamento_DEPARTAMENTO] FOREIGN KEY ([IdDepartamento]) REFERENCES [gestion_humana].[DEPARTAMENTO]([Id]);
GO
ALTER TABLE [gestion_humana].[CONTRATO] ADD CONSTRAINT [FK_CONTRATO_IdCargo_CARGO] FOREIGN KEY ([IdCargo]) REFERENCES [gestion_humana].[CARGO]([Id]);
GO
ALTER TABLE [gestion_humana].[CONTRATO] ADD CONSTRAINT [FK_CONTRATO_IdEmpresa_EMPRESA] FOREIGN KEY ([IdEmpresa]) REFERENCES [gestion_humana].[EMPRESA]([Id]);
GO
ALTER TABLE [gestion_humana].[CONTRATO] ADD CONSTRAINT [FK_CONTRATO_IdEstado_ESTADO] FOREIGN KEY ([IdEstado]) REFERENCES [gestion_humana].[ESTADO]([Id]);
GO
ALTER TABLE [gestion_humana].[CONTRATO] ADD CONSTRAINT [FK_CONTRATO_IdHorario_HORARIO] FOREIGN KEY ([IdHorario]) REFERENCES [gestion_humana].[HORARIO]([Id]);
GO
ALTER TABLE [gestion_humana].[CONTRATO] ADD CONSTRAINT [FK_CONTRATO_IdPersona_PERSONA] FOREIGN KEY ([IdPersona]) REFERENCES [gestion_humana].[PERSONA]([Id]);
GO
ALTER TABLE [gestion_humana].[CONTRATO] ADD CONSTRAINT [FK_CONTRATO_IdPlantillaVersion_CONTRATO_PLANTILLA_VERSION] FOREIGN KEY ([IdPlantillaVersion]) REFERENCES [gestion_humana].[CONTRATO_PLANTILLA_VERSION]([Id]);
GO
ALTER TABLE [gestion_humana].[CONTRATO_ARCHIVO] ADD CONSTRAINT [FK_CONTRATO_ARCHIVO_IdContrato_CONTRATO] FOREIGN KEY ([IdContrato]) REFERENCES [gestion_humana].[CONTRATO]([Id]);
GO
ALTER TABLE [gestion_humana].[CONTRATO_ARCHIVO] ADD CONSTRAINT [FK_CONTRATO_ARCHIVO_IdEstado_ESTADO] FOREIGN KEY ([IdEstado]) REFERENCES [gestion_humana].[ESTADO]([Id]);
GO
ALTER TABLE [gestion_humana].[CONTRATO_ARCHIVO] ADD CONSTRAINT [FK_CONTRATO_ARCHIVO_IdPersonaResponsable_PERSONA] FOREIGN KEY ([IdPersonaResponsable]) REFERENCES [gestion_humana].[PERSONA]([Id]);
GO
ALTER TABLE [gestion_humana].[CONTRATO_ARL_HISTORICO] ADD CONSTRAINT [FK_CONTRATO_ARL_HISTORICO_IdArl_ARL] FOREIGN KEY ([IdArl]) REFERENCES [gestion_humana].[ARL]([Id]);
GO
ALTER TABLE [gestion_humana].[CONTRATO_ARL_HISTORICO] ADD CONSTRAINT [FK_CONTRATO_ARL_HISTORICO_IdContrato_CONTRATO] FOREIGN KEY ([IdContrato]) REFERENCES [gestion_humana].[CONTRATO]([Id]);
GO
ALTER TABLE [gestion_humana].[CONTRATO_ARL_HISTORICO] ADD CONSTRAINT [FK_CONTRATO_ARL_HISTORICO_IdEstado_ESTADO] FOREIGN KEY ([IdEstado]) REFERENCES [gestion_humana].[ESTADO]([Id]);
GO
ALTER TABLE [gestion_humana].[CONTRATO_BANCO_HISTORICO] ADD CONSTRAINT [FK_CONTRATO_BANCO_HISTORICO_IdBanco_BANCO] FOREIGN KEY ([IdBanco]) REFERENCES [gestion_humana].[BANCO]([Id]);
GO
ALTER TABLE [gestion_humana].[CONTRATO_BANCO_HISTORICO] ADD CONSTRAINT [FK_CONTRATO_BANCO_HISTORICO_IdContrato_CONTRATO] FOREIGN KEY ([IdContrato]) REFERENCES [gestion_humana].[CONTRATO]([Id]);
GO
ALTER TABLE [gestion_humana].[CONTRATO_BANCO_HISTORICO] ADD CONSTRAINT [FK_CONTRATO_BANCO_HISTORICO_IdEstado_ESTADO] FOREIGN KEY ([IdEstado]) REFERENCES [gestion_humana].[ESTADO]([Id]);
GO
ALTER TABLE [gestion_humana].[CONTRATO_CARGO_HISTORICO] ADD CONSTRAINT [FK_CONTRATO_CARGO_HISTORICO_IdCargo_CARGO] FOREIGN KEY ([IdCargo]) REFERENCES [gestion_humana].[CARGO]([Id]);
GO
ALTER TABLE [gestion_humana].[CONTRATO_CARGO_HISTORICO] ADD CONSTRAINT [FK_CONTRATO_CARGO_HISTORICO_IdContrato_CONTRATO] FOREIGN KEY ([IdContrato]) REFERENCES [gestion_humana].[CONTRATO]([Id]);
GO
ALTER TABLE [gestion_humana].[CONTRATO_CARGO_HISTORICO] ADD CONSTRAINT [FK_CONTRATO_CARGO_HISTORICO_IdEstado_ESTADO] FOREIGN KEY ([IdEstado]) REFERENCES [gestion_humana].[ESTADO]([Id]);
GO
ALTER TABLE [gestion_humana].[CONTRATO_EPS_HISTORICO] ADD CONSTRAINT [FK_CONTRATO_EPS_HISTORICO_IdContrato_CONTRATO] FOREIGN KEY ([IdContrato]) REFERENCES [gestion_humana].[CONTRATO]([Id]);
GO
ALTER TABLE [gestion_humana].[CONTRATO_EPS_HISTORICO] ADD CONSTRAINT [FK_CONTRATO_EPS_HISTORICO_IdEPS_EPS] FOREIGN KEY ([IdEPS]) REFERENCES [gestion_humana].[EPS]([Id]);
GO
ALTER TABLE [gestion_humana].[CONTRATO_EPS_HISTORICO] ADD CONSTRAINT [FK_CONTRATO_EPS_HISTORICO_IdEstado_ESTADO] FOREIGN KEY ([IdEstado]) REFERENCES [gestion_humana].[ESTADO]([Id]);
GO
ALTER TABLE [gestion_humana].[CONTRATO_ESTADO_HISTORICO] ADD CONSTRAINT [FK_CONTRATO_ESTADO_HISTORICO_IdContrato_CONTRATO] FOREIGN KEY ([IdContrato]) REFERENCES [gestion_humana].[CONTRATO]([Id]);
GO
ALTER TABLE [gestion_humana].[CONTRATO_ESTADO_HISTORICO] ADD CONSTRAINT [FK_CONTRATO_ESTADO_HISTORICO_IdEstado_ESTADO] FOREIGN KEY ([IdEstado]) REFERENCES [gestion_humana].[ESTADO]([Id]);
GO
ALTER TABLE [gestion_humana].[CONTRATO_ESTADO_HISTORICO] ADD CONSTRAINT [FK_CONTRATO_ESTADO_HISTORICO_IdPersonaResponsable_PERSONA] FOREIGN KEY ([IdPersonaResponsable]) REFERENCES [gestion_humana].[PERSONA]([Id]);
GO
ALTER TABLE [gestion_humana].[CONTRATO_FONDO_CESANTIA_HISTORICO] ADD CONSTRAINT [FK_CONTRATO_FONDO_CESANTIA_HISTORICO_IdContrato_CONTRATO] FOREIGN KEY ([IdContrato]) REFERENCES [gestion_humana].[CONTRATO]([Id]);
GO
ALTER TABLE [gestion_humana].[CONTRATO_FONDO_CESANTIA_HISTORICO] ADD CONSTRAINT [FK_CONTRATO_FONDO_CESANTIA_HISTORICO_IdEstado_ESTADO] FOREIGN KEY ([IdEstado]) REFERENCES [gestion_humana].[ESTADO]([Id]);
GO
ALTER TABLE [gestion_humana].[CONTRATO_FONDO_CESANTIA_HISTORICO] ADD CONSTRAINT [FK_CONTRATO_FONDO_CESANTIA_HISTORICO_IdFondoCesantia_FONDO] FOREIGN KEY ([IdFondoCesantia]) REFERENCES [gestion_humana].[FONDO]([Id]);
GO
ALTER TABLE [gestion_humana].[CONTRATO_FONDO_PENSION_HISTORICO] ADD CONSTRAINT [FK_CONTRATO_FONDO_PENSION_HISTORICO_IdContrato_CONTRATO] FOREIGN KEY ([IdContrato]) REFERENCES [gestion_humana].[CONTRATO]([Id]);
GO
ALTER TABLE [gestion_humana].[CONTRATO_FONDO_PENSION_HISTORICO] ADD CONSTRAINT [FK_CONTRATO_FONDO_PENSION_HISTORICO_IdEstado_ESTADO] FOREIGN KEY ([IdEstado]) REFERENCES [gestion_humana].[ESTADO]([Id]);
GO
ALTER TABLE [gestion_humana].[CONTRATO_FONDO_PENSION_HISTORICO] ADD CONSTRAINT [FK_CONTRATO_FONDO_PENSION_HISTORICO_IdFondoPension_FONDO] FOREIGN KEY ([IdFondoPension]) REFERENCES [gestion_humana].[FONDO]([Id]);
GO
ALTER TABLE [gestion_humana].[CONTRATO_NOVEDAD] ADD CONSTRAINT [FK_CONTRATO_NOVEDAD_IdContrato_CONTRATO] FOREIGN KEY ([IdContrato]) REFERENCES [gestion_humana].[CONTRATO]([Id]);
GO
ALTER TABLE [gestion_humana].[CONTRATO_NOVEDAD] ADD CONSTRAINT [FK_CONTRATO_NOVEDAD_IdEstado_ESTADO] FOREIGN KEY ([IdEstado]) REFERENCES [gestion_humana].[ESTADO]([Id]);
GO
ALTER TABLE [gestion_humana].[CONTRATO_NOVEDAD] ADD CONSTRAINT [FK_CONTRATO_NOVEDAD_IdPersonaResponsable_PERSONA] FOREIGN KEY ([IdPersonaResponsable]) REFERENCES [gestion_humana].[PERSONA]([Id]);
GO
ALTER TABLE [gestion_humana].[CONTRATO_NOVEDAD] ADD CONSTRAINT [FK_CONTRATO_NOVEDAD_IdTipoNovedad_TIPO_NOVEDAD] FOREIGN KEY ([IdTipoNovedad]) REFERENCES [gestion_humana].[TIPO_NOVEDAD]([Id]);
GO
ALTER TABLE [gestion_humana].[CONTRATO_NOVEDAD_ARCHIVO] ADD CONSTRAINT [FK_CONTRATO_NOVEDAD_ARCHIVO_IdContratoNovedad_CONTRATO_NOVEDAD] FOREIGN KEY ([IdContratoNovedad]) REFERENCES [gestion_humana].[CONTRATO_NOVEDAD]([Id]);
GO
ALTER TABLE [gestion_humana].[CONTRATO_NOVEDAD_ARCHIVO] ADD CONSTRAINT [FK_CONTRATO_NOVEDAD_ARCHIVO_IdEstado_ESTADO] FOREIGN KEY ([IdEstado]) REFERENCES [gestion_humana].[ESTADO]([Id]);
GO
ALTER TABLE [gestion_humana].[CONTRATO_NOVEDAD_ARCHIVO] ADD CONSTRAINT [FK_CONTRATO_NOVEDAD_ARCHIVO_IdPersonaResponsable_PERSONA] FOREIGN KEY ([IdPersonaResponsable]) REFERENCES [gestion_humana].[PERSONA]([Id]);
GO
ALTER TABLE [gestion_humana].[CONTRATO_OTROSI] ADD CONSTRAINT [FK_CONTRATO_OTROSI_IdContrato_CONTRATO] FOREIGN KEY ([IdContrato]) REFERENCES [gestion_humana].[CONTRATO]([Id]);
GO
ALTER TABLE [gestion_humana].[CONTRATO_OTROSI] ADD CONSTRAINT [FK_CONTRATO_OTROSI_IdEstado_ESTADO] FOREIGN KEY ([IdEstado]) REFERENCES [gestion_humana].[ESTADO]([Id]);
GO
ALTER TABLE [gestion_humana].[CONTRATO_PLANTILLA] ADD CONSTRAINT [FK_CONTRATO_PLANTILLA_IdEmpresa_EMPRESA] FOREIGN KEY ([IdEmpresa]) REFERENCES [gestion_humana].[EMPRESA]([Id]);
GO
ALTER TABLE [gestion_humana].[CONTRATO_PLANTILLA] ADD CONSTRAINT [FK_CONTRATO_PLANTILLA_IdEstado_ESTADO] FOREIGN KEY ([IdEstado]) REFERENCES [gestion_humana].[ESTADO]([Id]);
GO
ALTER TABLE [gestion_humana].[CONTRATO_PLANTILLA] ADD CONSTRAINT [FK_CONTRATO_PLANTILLA_IdTipoContrato_TIPO_CONTRATO] FOREIGN KEY ([IdTipoContrato]) REFERENCES [gestion_humana].[TIPO_CONTRATO]([Id]);
GO
ALTER TABLE [gestion_humana].[CONTRATO_PLANTILLA] ADD CONSTRAINT [FK_CONTRATO_PLANTILLA_IdTipoRelacionContractual_TIPO_RELACION_CONTRACTUAL] FOREIGN KEY ([IdTipoRelacionContractual]) REFERENCES [gestion_humana].[TIPO_RELACION_CONTRACTUAL]([Id]);
GO
ALTER TABLE [gestion_humana].[CONTRATO_PLANTILLA_VERSION] ADD CONSTRAINT [FK_CONTRATO_PLANTILLA_VERSION_IdEstado_ESTADO] FOREIGN KEY ([IdEstado]) REFERENCES [gestion_humana].[ESTADO]([Id]);
GO
ALTER TABLE [gestion_humana].[CONTRATO_PLANTILLA_VERSION] ADD CONSTRAINT [FK_CONTRATO_PLANTILLA_VERSION_IdPlantilla_CONTRATO_PLANTILLA] FOREIGN KEY ([IdPlantilla]) REFERENCES [gestion_humana].[CONTRATO_PLANTILLA]([Id]);
GO
ALTER TABLE [gestion_humana].[CONTRATO_SEDE] ADD CONSTRAINT [FK_CONTRATO_SEDE_IdContrato_CONTRATO] FOREIGN KEY ([IdContrato]) REFERENCES [gestion_humana].[CONTRATO]([Id]);
GO
ALTER TABLE [gestion_humana].[CONTRATO_SEDE] ADD CONSTRAINT [FK_CONTRATO_SEDE_IdEstado_ESTADO] FOREIGN KEY ([IdEstado]) REFERENCES [gestion_humana].[ESTADO]([Id]);
GO
ALTER TABLE [gestion_humana].[CONTRATO_SEDE] ADD CONSTRAINT [FK_CONTRATO_SEDE_IdSede_SEDE] FOREIGN KEY ([IdSede]) REFERENCES [gestion_humana].[SEDE]([Id]);
GO
ALTER TABLE [gestion_humana].[CONTRATO_SUPERVISOR] ADD CONSTRAINT [FK_CONTRATO_SUPERVISOR_IdContrato_CONTRATO] FOREIGN KEY ([IdContrato]) REFERENCES [gestion_humana].[CONTRATO]([Id]);
GO
ALTER TABLE [gestion_humana].[CONTRATO_SUPERVISOR] ADD CONSTRAINT [FK_CONTRATO_SUPERVISOR_IdEstado_ESTADO] FOREIGN KEY ([IdEstado]) REFERENCES [gestion_humana].[ESTADO]([Id]);
GO
ALTER TABLE [gestion_humana].[CONTRATO_SUPERVISOR] ADD CONSTRAINT [FK_CONTRATO_SUPERVISOR_IdSupervisor_PERSONA] FOREIGN KEY ([IdSupervisor]) REFERENCES [gestion_humana].[PERSONA]([Id]);
GO
ALTER TABLE [gestion_humana].[CUENTA_COBRO] ADD CONSTRAINT [FK_CUENTA_COBRO_IdContrato_CONTRATO] FOREIGN KEY ([IdContrato]) REFERENCES [gestion_humana].[CONTRATO]([Id]);
GO
ALTER TABLE [gestion_humana].[CUENTA_COBRO] ADD CONSTRAINT [FK_CUENTA_COBRO_IdEstado_ESTADO] FOREIGN KEY ([IdEstado]) REFERENCES [gestion_humana].[ESTADO]([Id]);
GO
ALTER TABLE [gestion_humana].[CUENTA_COBRO_ARCHIVO] ADD CONSTRAINT [FK_CUENTA_COBRO_ARCHIVO_IdCuentaCobro_CUENTA_COBRO] FOREIGN KEY ([IdCuentaCobro]) REFERENCES [gestion_humana].[CUENTA_COBRO]([Id]);
GO
ALTER TABLE [gestion_humana].[CUENTA_COBRO_ARCHIVO] ADD CONSTRAINT [FK_CUENTA_COBRO_ARCHIVO_IdPersonaResponsable_PERSONA] FOREIGN KEY ([IdPersonaResponsable]) REFERENCES [gestion_humana].[PERSONA]([Id]);
GO
ALTER TABLE [gestion_humana].[CUENTA_COBRO_DETALLE] ADD CONSTRAINT [FK_CUENTA_COBRO_DETALLE_IdCuentaCobro_CUENTA_COBRO] FOREIGN KEY ([IdCuentaCobro]) REFERENCES [gestion_humana].[CUENTA_COBRO]([Id]);
GO
ALTER TABLE [gestion_humana].[CUENTA_COBRO_ESTADO_HISTORICO] ADD CONSTRAINT [FK_CUENTA_COBRO_ESTADO_HISTORICO_IdCuentaCobro_CUENTA_COBRO] FOREIGN KEY ([IdCuentaCobro]) REFERENCES [gestion_humana].[CUENTA_COBRO]([Id]);
GO
ALTER TABLE [gestion_humana].[CUENTA_COBRO_ESTADO_HISTORICO] ADD CONSTRAINT [FK_CUENTA_COBRO_ESTADO_HISTORICO_IdEstado_ESTADO] FOREIGN KEY ([IdEstado]) REFERENCES [gestion_humana].[ESTADO]([Id]);
GO
ALTER TABLE [gestion_humana].[CUENTA_COBRO_ESTADO_HISTORICO] ADD CONSTRAINT [FK_CUENTA_COBRO_ESTADO_HISTORICO_IdPersonaResponsable_PERSONA] FOREIGN KEY ([IdPersonaResponsable]) REFERENCES [gestion_humana].[PERSONA]([Id]);
GO
ALTER TABLE [gestion_humana].[DEPARTAMENTO] ADD CONSTRAINT [FK_DEPARTAMENTO_IdPais_PAIS] FOREIGN KEY ([IdPais]) REFERENCES [gestion_humana].[PAIS]([Id]);
GO
ALTER TABLE [gestion_humana].[EMPRESA] ADD CONSTRAINT [FK_EMPRESA_IdCiudad_CIUDAD] FOREIGN KEY ([IdCiudad]) REFERENCES [gestion_humana].[CIUDAD]([Id]);
GO
ALTER TABLE [gestion_humana].[HORARIO] ADD CONSTRAINT [FK_HORARIO_IdEmpresa_EMPRESA] FOREIGN KEY ([IdEmpresa]) REFERENCES [gestion_humana].[EMPRESA]([Id]);
GO
ALTER TABLE [gestion_humana].[HORARIO] ADD CONSTRAINT [FK_HORARIO_IdEstado_ESTADO] FOREIGN KEY ([IdEstado]) REFERENCES [gestion_humana].[ESTADO]([Id]);
GO
ALTER TABLE [gestion_humana].[HORARIO_BREAK] ADD CONSTRAINT [FK_HORARIO_BREAK_IdEstado_ESTADO] FOREIGN KEY ([IdEstado]) REFERENCES [gestion_humana].[ESTADO]([Id]);
GO
ALTER TABLE [gestion_humana].[HORARIO_BREAK] ADD CONSTRAINT [FK_HORARIO_BREAK_IdHorarioDetalle_HORARIO_DETALLE] FOREIGN KEY ([IdHorarioDetalle]) REFERENCES [gestion_humana].[HORARIO_DETALLE]([Id]);
GO
ALTER TABLE [gestion_humana].[HORARIO_DETALLE] ADD CONSTRAINT [FK_HORARIO_DETALLE_IdEstado_ESTADO] FOREIGN KEY ([IdEstado]) REFERENCES [gestion_humana].[ESTADO]([Id]);
GO
ALTER TABLE [gestion_humana].[HORARIO_DETALLE] ADD CONSTRAINT [FK_HORARIO_DETALLE_IdHorario_HORARIO] FOREIGN KEY ([IdHorario]) REFERENCES [gestion_humana].[HORARIO]([Id]);
GO
ALTER TABLE [gestion_humana].[LOG_APLICACION] ADD CONSTRAINT [FK_LOG_APLICACION_IdPersona_PERSONA] FOREIGN KEY ([IdPersona]) REFERENCES [gestion_humana].[PERSONA]([Id]);
GO
ALTER TABLE [gestion_humana].[LOG_LOGIN] ADD CONSTRAINT [FK_LOG_LOGIN_IdPersona_PERSONA] FOREIGN KEY ([IdPersona]) REFERENCES [gestion_humana].[PERSONA]([Id]);
GO
ALTER TABLE [gestion_humana].[NOTIFICACION] ADD CONSTRAINT [FK_NOTIFICACION_IdEstado_ESTADO] FOREIGN KEY ([IdEstado]) REFERENCES [gestion_humana].[ESTADO]([Id]);
GO
ALTER TABLE [gestion_humana].[NOTIFICACION] ADD CONSTRAINT [FK_NOTIFICACION_IdPersona_PERSONA] FOREIGN KEY ([IdPersona]) REFERENCES [gestion_humana].[PERSONA]([Id]);
GO
ALTER TABLE [gestion_humana].[NOTIFICACION_LOG] ADD CONSTRAINT [FK_NOTIFICACION_LOG_IdNotificacion_NOTIFICACION] FOREIGN KEY ([IdNotificacion]) REFERENCES [gestion_humana].[NOTIFICACION]([Id]);
GO
ALTER TABLE [gestion_humana].[OTROSI_ARCHIVO] ADD CONSTRAINT [FK_OTROSI_ARCHIVO_IdEstado_ESTADO] FOREIGN KEY ([IdEstado]) REFERENCES [gestion_humana].[ESTADO]([Id]);
GO
ALTER TABLE [gestion_humana].[OTROSI_ARCHIVO] ADD CONSTRAINT [FK_OTROSI_ARCHIVO_IdOtrosi_CONTRATO_OTROSI] FOREIGN KEY ([IdOtrosi]) REFERENCES [gestion_humana].[CONTRATO_OTROSI]([Id]);
GO
ALTER TABLE [gestion_humana].[OTROSI_ARCHIVO] ADD CONSTRAINT [FK_OTROSI_ARCHIVO_IdPersonaResponsable_PERSONA] FOREIGN KEY ([IdPersonaResponsable]) REFERENCES [gestion_humana].[PERSONA]([Id]);
GO
ALTER TABLE [gestion_humana].[PARAMETRO_SISTEMA] ADD CONSTRAINT [FK_PARAMETRO_SISTEMA_IdEstado_ESTADO] FOREIGN KEY ([IdEstado]) REFERENCES [gestion_humana].[ESTADO]([Id]);
GO
ALTER TABLE [gestion_humana].[PERSONA] ADD CONSTRAINT [FK_PERSONA_IdEstado_ESTADO] FOREIGN KEY ([IdEstado]) REFERENCES [gestion_humana].[ESTADO]([Id]);
GO
ALTER TABLE [gestion_humana].[PERSONA] ADD CONSTRAINT [FK_PERSONA_IdEstadoCivil_ESTADO_CIVIL] FOREIGN KEY ([IdEstadoCivil]) REFERENCES [gestion_humana].[ESTADO_CIVIL]([Id]);
GO
ALTER TABLE [gestion_humana].[PERSONA] ADD CONSTRAINT [FK_PERSONA_IdGenero_GENERO] FOREIGN KEY ([IdGenero]) REFERENCES [gestion_humana].[GENERO]([Id]);
GO
ALTER TABLE [gestion_humana].[PERSONA] ADD CONSTRAINT [FK_PERSONA_IdTipoDocumento_TIPO_IDENTIFICACION] FOREIGN KEY ([IdTipoDocumento]) REFERENCES [gestion_humana].[TIPO_IDENTIFICACION]([Id]);
GO
ALTER TABLE [gestion_humana].[PERSONA_ARCHIVOS] ADD CONSTRAINT [FK_PERSONA_ARCHIVOS_IdEstado_ESTADO] FOREIGN KEY ([IdEstado]) REFERENCES [gestion_humana].[ESTADO]([Id]);
GO
ALTER TABLE [gestion_humana].[PERSONA_ARCHIVOS] ADD CONSTRAINT [FK_PERSONA_ARCHIVOS_IdPersona_PERSONA] FOREIGN KEY ([IdPersona]) REFERENCES [gestion_humana].[PERSONA]([Id]);
GO
ALTER TABLE [gestion_humana].[PERSONA_CONTACTO] ADD CONSTRAINT [FK_PERSONA_CONTACTO_IdCiudad_CIUDAD] FOREIGN KEY ([IdCiudad]) REFERENCES [gestion_humana].[CIUDAD]([Id]);
GO
ALTER TABLE [gestion_humana].[PERSONA_CONTACTO] ADD CONSTRAINT [FK_PERSONA_CONTACTO_IdPersona_PERSONA] FOREIGN KEY ([IdPersona]) REFERENCES [gestion_humana].[PERSONA]([Id]);
GO
ALTER TABLE [gestion_humana].[PERSONA_CONTRATO_HISTORICO] ADD CONSTRAINT [FK_PERSONA_CONTRATO_HISTORICO_IdContrato_CONTRATO] FOREIGN KEY ([IdContrato]) REFERENCES [gestion_humana].[CONTRATO]([Id]);
GO
ALTER TABLE [gestion_humana].[PERSONA_CONTRATO_HISTORICO] ADD CONSTRAINT [FK_PERSONA_CONTRATO_HISTORICO_IdEstado_ESTADO] FOREIGN KEY ([IdEstado]) REFERENCES [gestion_humana].[ESTADO]([Id]);
GO
ALTER TABLE [gestion_humana].[PERSONA_CONTRATO_HISTORICO] ADD CONSTRAINT [FK_PERSONA_CONTRATO_HISTORICO_IdPersona_PERSONA] FOREIGN KEY ([IdPersona]) REFERENCES [gestion_humana].[PERSONA]([Id]);
GO
ALTER TABLE [gestion_humana].[PERSONA_EMERGENCIA] ADD CONSTRAINT [FK_PERSONA_EMERGENCIA_IdEstado_ESTADO] FOREIGN KEY ([IdEstado]) REFERENCES [gestion_humana].[ESTADO]([Id]);
GO
ALTER TABLE [gestion_humana].[PERSONA_EMERGENCIA] ADD CONSTRAINT [FK_PERSONA_EMERGENCIA_IdPersona_PERSONA] FOREIGN KEY ([IdPersona]) REFERENCES [gestion_humana].[PERSONA]([Id]);
GO
ALTER TABLE [gestion_humana].[PERSONA_EMPRESA_HISTORICO] ADD CONSTRAINT [FK_PERSONA_EMPRESA_HISTORICO_IdEmpresa_EMPRESA] FOREIGN KEY ([IdEmpresa]) REFERENCES [gestion_humana].[EMPRESA]([Id]);
GO
ALTER TABLE [gestion_humana].[PERSONA_EMPRESA_HISTORICO] ADD CONSTRAINT [FK_PERSONA_EMPRESA_HISTORICO_IdEstado_ESTADO] FOREIGN KEY ([IdEstado]) REFERENCES [gestion_humana].[ESTADO]([Id]);
GO
ALTER TABLE [gestion_humana].[PERSONA_EMPRESA_HISTORICO] ADD CONSTRAINT [FK_PERSONA_EMPRESA_HISTORICO_IdPersona_PERSONA] FOREIGN KEY ([IdPersona]) REFERENCES [gestion_humana].[PERSONA]([Id]);
GO
ALTER TABLE [gestion_humana].[PERSONA_IDENTIDAD] ADD CONSTRAINT [FK_PERSONA_IDENTIDAD_IdEstado_ESTADO] FOREIGN KEY ([IdEstado]) REFERENCES [gestion_humana].[ESTADO]([Id]);
GO
ALTER TABLE [gestion_humana].[PERSONA_IDENTIDAD] ADD CONSTRAINT [FK_PERSONA_IDENTIDAD_IdPersona_PERSONA] FOREIGN KEY ([IdPersona]) REFERENCES [gestion_humana].[PERSONA]([Id]);
GO
ALTER TABLE [gestion_humana].[REMUNERACION] ADD CONSTRAINT [FK_REMUNERACION_IdConcepto_REMUNERACION_CONCEPTO] FOREIGN KEY ([IdConcepto]) REFERENCES [gestion_humana].[REMUNERACION_CONCEPTO]([Id]);
GO
ALTER TABLE [gestion_humana].[REMUNERACION] ADD CONSTRAINT [FK_REMUNERACION_IdContrato_CONTRATO] FOREIGN KEY ([IdContrato]) REFERENCES [gestion_humana].[CONTRATO]([Id]);
GO
ALTER TABLE [gestion_humana].[REMUNERACION] ADD CONSTRAINT [FK_REMUNERACION_IdEstado_ESTADO] FOREIGN KEY ([IdEstado]) REFERENCES [gestion_humana].[ESTADO]([Id]);
GO
ALTER TABLE [gestion_humana].[REMUNERACION_CONCEPTO] ADD CONSTRAINT [FK_REMUNERACION_CONCEPTO_IdEstado_ESTADO] FOREIGN KEY ([IdEstado]) REFERENCES [gestion_humana].[ESTADO]([Id]);
GO
ALTER TABLE [gestion_humana].[SEDE] ADD CONSTRAINT [FK_SEDE_IdCiudad_CIUDAD] FOREIGN KEY ([IdCiudad]) REFERENCES [gestion_humana].[CIUDAD]([Id]);
GO
ALTER TABLE [gestion_humana].[SEDE] ADD CONSTRAINT [FK_SEDE_IdEmpresa_EMPRESA] FOREIGN KEY ([IdEmpresa]) REFERENCES [gestion_humana].[EMPRESA]([Id]);
GO
ALTER TABLE [gestion_humana].[SEDE] ADD CONSTRAINT [FK_SEDE_IdEstado_ESTADO] FOREIGN KEY ([IdEstado]) REFERENCES [gestion_humana].[ESTADO]([Id]);
GO
ALTER TABLE [gestion_humana].[SUPERVISOR_EMPRESA] ADD CONSTRAINT [FK_SUPERVISOR_EMPRESA_IdEmpresa_EMPRESA] FOREIGN KEY ([IdEmpresa]) REFERENCES [gestion_humana].[EMPRESA]([Id]);
GO
ALTER TABLE [gestion_humana].[SUPERVISOR_EMPRESA] ADD CONSTRAINT [FK_SUPERVISOR_EMPRESA_IdEstado_ESTADO] FOREIGN KEY ([IdEstado]) REFERENCES [gestion_humana].[ESTADO]([Id]);
GO
ALTER TABLE [gestion_humana].[SUPERVISOR_EMPRESA] ADD CONSTRAINT [FK_SUPERVISOR_EMPRESA_IdSupervisor_PERSONA] FOREIGN KEY ([IdSupervisor]) REFERENCES [gestion_humana].[PERSONA]([Id]);
GO
ALTER TABLE [gestion_humana].[TIPO_NOVEDAD] ADD CONSTRAINT [FK_TIPO_NOVEDAD_IdEstado_ESTADO] FOREIGN KEY ([IdEstado]) REFERENCES [gestion_humana].[ESTADO]([Id]);
GO

/* ---------------------------------------------------------------------
    UNIQUE
   --------------------------------------------------------------------- */
ALTER TABLE [gestion_humana].[CONTRATO] ADD CONSTRAINT [UQ_CONTRATO_IdEmpresa_NumeroContrato] UNIQUE ([IdEmpresa], [NumeroContrato]);
GO
ALTER TABLE [gestion_humana].[CONTRATO_PLANTILLA] ADD CONSTRAINT [UQ_CONTRATO_PLANTILLA_IdEmpresa_CodigoPlantilla] UNIQUE ([IdEmpresa], [CodigoPlantilla]);
GO
ALTER TABLE [gestion_humana].[CUENTA_COBRO] ADD CONSTRAINT [UQ_CUENTA_COBRO_NumeroCuentaCobro] UNIQUE ([NumeroCuentaCobro]);
GO
ALTER TABLE [gestion_humana].[PARAMETRO_SISTEMA] ADD CONSTRAINT [UQ_PARAMETRO_SISTEMA_Codigo] UNIQUE ([Codigo]);
GO
ALTER TABLE [gestion_humana].[PERSONA] ADD CONSTRAINT [UQ_PERSONA_NumeroDocumento] UNIQUE ([NumeroDocumento]);
GO
ALTER TABLE [gestion_humana].[PERSONA_IDENTIDAD] ADD CONSTRAINT [UQ_PERSONA_IDENTIDAD_Proveedor_IdentificadorExterno] UNIQUE ([Proveedor], [IdentificadorExterno]);
GO
ALTER TABLE [gestion_humana].[REMUNERACION_CONCEPTO] ADD CONSTRAINT [UQ_REMUNERACION_CONCEPTO_NombreConcepto] UNIQUE ([NombreConcepto]);
GO
ALTER TABLE [gestion_humana].[TIPO_NOVEDAD] ADD CONSTRAINT [UQ_TIPO_NOVEDAD_NombreTipoNovedad] UNIQUE ([NombreTipoNovedad]);
GO

/* ---------------------------------------------------------------------
    ÍNDICES DE APOYO A CLAVES FORÁNEAS
   --------------------------------------------------------------------- */
CREATE INDEX [IX_AREA_IdEmpresa] ON [gestion_humana].[AREA] ([IdEmpresa]);
GO
CREATE INDEX [IX_AREA_IdEstado] ON [gestion_humana].[AREA] ([IdEstado]);
GO
CREATE INDEX [IX_AREA_SUPERVISOR_IdArea] ON [gestion_humana].[AREA_SUPERVISOR] ([IdArea]);
GO
CREATE INDEX [IX_AREA_SUPERVISOR_IdEstado] ON [gestion_humana].[AREA_SUPERVISOR] ([IdEstado]);
GO
CREATE INDEX [IX_AREA_SUPERVISOR_IdSupervisor] ON [gestion_humana].[AREA_SUPERVISOR] ([IdSupervisor]);
GO
CREATE INDEX [IX_AUDITORIA_DETALLE_IdEvento] ON [gestion_humana].[AUDITORIA_DETALLE] ([IdEvento]);
GO
CREATE INDEX [IX_AUDITORIA_EVENTO_IdPersonaResponsable] ON [gestion_humana].[AUDITORIA_EVENTO] ([IdPersonaResponsable]);
GO
CREATE INDEX [IX_CARGO_IdArea] ON [gestion_humana].[CARGO] ([IdArea]);
GO
CREATE INDEX [IX_CARGO_IdEstado] ON [gestion_humana].[CARGO] ([IdEstado]);
GO
CREATE INDEX [IX_CARGO_IdHorario] ON [gestion_humana].[CARGO] ([IdHorario]);
GO
CREATE INDEX [IX_CIUDAD_IdDepartamento] ON [gestion_humana].[CIUDAD] ([IdDepartamento]);
GO
CREATE INDEX [IX_CONTRATO_IdCargo] ON [gestion_humana].[CONTRATO] ([IdCargo]);
GO
CREATE INDEX [IX_CONTRATO_IdEstado] ON [gestion_humana].[CONTRATO] ([IdEstado]);
GO
CREATE INDEX [IX_CONTRATO_IdHorario] ON [gestion_humana].[CONTRATO] ([IdHorario]);
GO
CREATE INDEX [IX_CONTRATO_IdPersona] ON [gestion_humana].[CONTRATO] ([IdPersona]);
GO
CREATE INDEX [IX_CONTRATO_IdPlantillaVersion] ON [gestion_humana].[CONTRATO] ([IdPlantillaVersion]);
GO
CREATE INDEX [IX_CONTRATO_ARCHIVO_IdContrato] ON [gestion_humana].[CONTRATO_ARCHIVO] ([IdContrato]);
GO
CREATE INDEX [IX_CONTRATO_ARCHIVO_IdEstado] ON [gestion_humana].[CONTRATO_ARCHIVO] ([IdEstado]);
GO
CREATE INDEX [IX_CONTRATO_ARCHIVO_IdPersonaResponsable] ON [gestion_humana].[CONTRATO_ARCHIVO] ([IdPersonaResponsable]);
GO
CREATE INDEX [IX_CONTRATO_ARL_HISTORICO_IdArl] ON [gestion_humana].[CONTRATO_ARL_HISTORICO] ([IdArl]);
GO
CREATE INDEX [IX_CONTRATO_ARL_HISTORICO_IdContrato] ON [gestion_humana].[CONTRATO_ARL_HISTORICO] ([IdContrato]);
GO
CREATE INDEX [IX_CONTRATO_ARL_HISTORICO_IdEstado] ON [gestion_humana].[CONTRATO_ARL_HISTORICO] ([IdEstado]);
GO
CREATE INDEX [IX_CONTRATO_BANCO_HISTORICO_IdBanco] ON [gestion_humana].[CONTRATO_BANCO_HISTORICO] ([IdBanco]);
GO
CREATE INDEX [IX_CONTRATO_BANCO_HISTORICO_IdContrato] ON [gestion_humana].[CONTRATO_BANCO_HISTORICO] ([IdContrato]);
GO
CREATE INDEX [IX_CONTRATO_BANCO_HISTORICO_IdEstado] ON [gestion_humana].[CONTRATO_BANCO_HISTORICO] ([IdEstado]);
GO
CREATE INDEX [IX_CONTRATO_CARGO_HISTORICO_IdCargo] ON [gestion_humana].[CONTRATO_CARGO_HISTORICO] ([IdCargo]);
GO
CREATE INDEX [IX_CONTRATO_CARGO_HISTORICO_IdContrato] ON [gestion_humana].[CONTRATO_CARGO_HISTORICO] ([IdContrato]);
GO
CREATE INDEX [IX_CONTRATO_CARGO_HISTORICO_IdEstado] ON [gestion_humana].[CONTRATO_CARGO_HISTORICO] ([IdEstado]);
GO
CREATE INDEX [IX_CONTRATO_EPS_HISTORICO_IdContrato] ON [gestion_humana].[CONTRATO_EPS_HISTORICO] ([IdContrato]);
GO
CREATE INDEX [IX_CONTRATO_EPS_HISTORICO_IdEPS] ON [gestion_humana].[CONTRATO_EPS_HISTORICO] ([IdEPS]);
GO
CREATE INDEX [IX_CONTRATO_EPS_HISTORICO_IdEstado] ON [gestion_humana].[CONTRATO_EPS_HISTORICO] ([IdEstado]);
GO
CREATE INDEX [IX_CONTRATO_ESTADO_HISTORICO_IdContrato] ON [gestion_humana].[CONTRATO_ESTADO_HISTORICO] ([IdContrato]);
GO
CREATE INDEX [IX_CONTRATO_ESTADO_HISTORICO_IdEstado] ON [gestion_humana].[CONTRATO_ESTADO_HISTORICO] ([IdEstado]);
GO
CREATE INDEX [IX_CONTRATO_ESTADO_HISTORICO_IdPersonaResponsable] ON [gestion_humana].[CONTRATO_ESTADO_HISTORICO] ([IdPersonaResponsable]);
GO
CREATE INDEX [IX_CONTRATO_FONDO_CESANTIA_HISTORICO_IdContrato] ON [gestion_humana].[CONTRATO_FONDO_CESANTIA_HISTORICO] ([IdContrato]);
GO
CREATE INDEX [IX_CONTRATO_FONDO_CESANTIA_HISTORICO_IdEstado] ON [gestion_humana].[CONTRATO_FONDO_CESANTIA_HISTORICO] ([IdEstado]);
GO
CREATE INDEX [IX_CONTRATO_FONDO_CESANTIA_HISTORICO_IdFondoCesantia] ON [gestion_humana].[CONTRATO_FONDO_CESANTIA_HISTORICO] ([IdFondoCesantia]);
GO
CREATE INDEX [IX_CONTRATO_FONDO_PENSION_HISTORICO_IdContrato] ON [gestion_humana].[CONTRATO_FONDO_PENSION_HISTORICO] ([IdContrato]);
GO
CREATE INDEX [IX_CONTRATO_FONDO_PENSION_HISTORICO_IdEstado] ON [gestion_humana].[CONTRATO_FONDO_PENSION_HISTORICO] ([IdEstado]);
GO
CREATE INDEX [IX_CONTRATO_FONDO_PENSION_HISTORICO_IdFondoPension] ON [gestion_humana].[CONTRATO_FONDO_PENSION_HISTORICO] ([IdFondoPension]);
GO
CREATE INDEX [IX_CONTRATO_NOVEDAD_IdContrato] ON [gestion_humana].[CONTRATO_NOVEDAD] ([IdContrato]);
GO
CREATE INDEX [IX_CONTRATO_NOVEDAD_IdEstado] ON [gestion_humana].[CONTRATO_NOVEDAD] ([IdEstado]);
GO
CREATE INDEX [IX_CONTRATO_NOVEDAD_IdPersonaResponsable] ON [gestion_humana].[CONTRATO_NOVEDAD] ([IdPersonaResponsable]);
GO
CREATE INDEX [IX_CONTRATO_NOVEDAD_IdTipoNovedad] ON [gestion_humana].[CONTRATO_NOVEDAD] ([IdTipoNovedad]);
GO
CREATE INDEX [IX_CONTRATO_NOVEDAD_ARCHIVO_IdContratoNovedad] ON [gestion_humana].[CONTRATO_NOVEDAD_ARCHIVO] ([IdContratoNovedad]);
GO
CREATE INDEX [IX_CONTRATO_NOVEDAD_ARCHIVO_IdEstado] ON [gestion_humana].[CONTRATO_NOVEDAD_ARCHIVO] ([IdEstado]);
GO
CREATE INDEX [IX_CONTRATO_NOVEDAD_ARCHIVO_IdPersonaResponsable] ON [gestion_humana].[CONTRATO_NOVEDAD_ARCHIVO] ([IdPersonaResponsable]);
GO
CREATE INDEX [IX_CONTRATO_OTROSI_IdContrato] ON [gestion_humana].[CONTRATO_OTROSI] ([IdContrato]);
GO
CREATE INDEX [IX_CONTRATO_OTROSI_IdEstado] ON [gestion_humana].[CONTRATO_OTROSI] ([IdEstado]);
GO
CREATE INDEX [IX_CONTRATO_PLANTILLA_IdEstado] ON [gestion_humana].[CONTRATO_PLANTILLA] ([IdEstado]);
GO
CREATE INDEX [IX_CONTRATO_PLANTILLA_IdTipoContrato] ON [gestion_humana].[CONTRATO_PLANTILLA] ([IdTipoContrato]);
GO
CREATE INDEX [IX_CONTRATO_PLANTILLA_IdTipoRelacionContractual] ON [gestion_humana].[CONTRATO_PLANTILLA] ([IdTipoRelacionContractual]);
GO
CREATE INDEX [IX_CONTRATO_PLANTILLA_VERSION_IdEstado] ON [gestion_humana].[CONTRATO_PLANTILLA_VERSION] ([IdEstado]);
GO
CREATE INDEX [IX_CONTRATO_PLANTILLA_VERSION_IdPlantilla] ON [gestion_humana].[CONTRATO_PLANTILLA_VERSION] ([IdPlantilla]);
GO
CREATE INDEX [IX_CONTRATO_SEDE_IdContrato] ON [gestion_humana].[CONTRATO_SEDE] ([IdContrato]);
GO
CREATE INDEX [IX_CONTRATO_SEDE_IdEstado] ON [gestion_humana].[CONTRATO_SEDE] ([IdEstado]);
GO
CREATE INDEX [IX_CONTRATO_SEDE_IdSede] ON [gestion_humana].[CONTRATO_SEDE] ([IdSede]);
GO
CREATE INDEX [IX_CONTRATO_SUPERVISOR_IdContrato] ON [gestion_humana].[CONTRATO_SUPERVISOR] ([IdContrato]);
GO
CREATE INDEX [IX_CONTRATO_SUPERVISOR_IdEstado] ON [gestion_humana].[CONTRATO_SUPERVISOR] ([IdEstado]);
GO
CREATE INDEX [IX_CONTRATO_SUPERVISOR_IdSupervisor] ON [gestion_humana].[CONTRATO_SUPERVISOR] ([IdSupervisor]);
GO
CREATE INDEX [IX_CUENTA_COBRO_IdContrato] ON [gestion_humana].[CUENTA_COBRO] ([IdContrato]);
GO
CREATE INDEX [IX_CUENTA_COBRO_IdEstado] ON [gestion_humana].[CUENTA_COBRO] ([IdEstado]);
GO
CREATE INDEX [IX_CUENTA_COBRO_ARCHIVO_IdCuentaCobro] ON [gestion_humana].[CUENTA_COBRO_ARCHIVO] ([IdCuentaCobro]);
GO
CREATE INDEX [IX_CUENTA_COBRO_ARCHIVO_IdPersonaResponsable] ON [gestion_humana].[CUENTA_COBRO_ARCHIVO] ([IdPersonaResponsable]);
GO
CREATE INDEX [IX_CUENTA_COBRO_DETALLE_IdCuentaCobro] ON [gestion_humana].[CUENTA_COBRO_DETALLE] ([IdCuentaCobro]);
GO
CREATE INDEX [IX_CUENTA_COBRO_ESTADO_HISTORICO_IdCuentaCobro] ON [gestion_humana].[CUENTA_COBRO_ESTADO_HISTORICO] ([IdCuentaCobro]);
GO
CREATE INDEX [IX_CUENTA_COBRO_ESTADO_HISTORICO_IdEstado] ON [gestion_humana].[CUENTA_COBRO_ESTADO_HISTORICO] ([IdEstado]);
GO
CREATE INDEX [IX_CUENTA_COBRO_ESTADO_HISTORICO_IdPersonaResponsable] ON [gestion_humana].[CUENTA_COBRO_ESTADO_HISTORICO] ([IdPersonaResponsable]);
GO
CREATE INDEX [IX_DEPARTAMENTO_IdPais] ON [gestion_humana].[DEPARTAMENTO] ([IdPais]);
GO
CREATE INDEX [IX_EMPRESA_IdCiudad] ON [gestion_humana].[EMPRESA] ([IdCiudad]);
GO
CREATE INDEX [IX_HORARIO_IdEmpresa] ON [gestion_humana].[HORARIO] ([IdEmpresa]);
GO
CREATE INDEX [IX_HORARIO_IdEstado] ON [gestion_humana].[HORARIO] ([IdEstado]);
GO
CREATE INDEX [IX_HORARIO_BREAK_IdEstado] ON [gestion_humana].[HORARIO_BREAK] ([IdEstado]);
GO
CREATE INDEX [IX_HORARIO_BREAK_IdHorarioDetalle] ON [gestion_humana].[HORARIO_BREAK] ([IdHorarioDetalle]);
GO
CREATE INDEX [IX_HORARIO_DETALLE_IdEstado] ON [gestion_humana].[HORARIO_DETALLE] ([IdEstado]);
GO
CREATE INDEX [IX_HORARIO_DETALLE_IdHorario] ON [gestion_humana].[HORARIO_DETALLE] ([IdHorario]);
GO
CREATE INDEX [IX_LOG_APLICACION_IdPersona] ON [gestion_humana].[LOG_APLICACION] ([IdPersona]);
GO
CREATE INDEX [IX_LOG_LOGIN_IdPersona] ON [gestion_humana].[LOG_LOGIN] ([IdPersona]);
GO
CREATE INDEX [IX_NOTIFICACION_IdEstado] ON [gestion_humana].[NOTIFICACION] ([IdEstado]);
GO
CREATE INDEX [IX_NOTIFICACION_IdPersona] ON [gestion_humana].[NOTIFICACION] ([IdPersona]);
GO
CREATE INDEX [IX_NOTIFICACION_LOG_IdNotificacion] ON [gestion_humana].[NOTIFICACION_LOG] ([IdNotificacion]);
GO
CREATE INDEX [IX_OTROSI_ARCHIVO_IdEstado] ON [gestion_humana].[OTROSI_ARCHIVO] ([IdEstado]);
GO
CREATE INDEX [IX_OTROSI_ARCHIVO_IdOtrosi] ON [gestion_humana].[OTROSI_ARCHIVO] ([IdOtrosi]);
GO
CREATE INDEX [IX_OTROSI_ARCHIVO_IdPersonaResponsable] ON [gestion_humana].[OTROSI_ARCHIVO] ([IdPersonaResponsable]);
GO
CREATE INDEX [IX_PARAMETRO_SISTEMA_IdEstado] ON [gestion_humana].[PARAMETRO_SISTEMA] ([IdEstado]);
GO
CREATE INDEX [IX_PERSONA_IdEstado] ON [gestion_humana].[PERSONA] ([IdEstado]);
GO
CREATE INDEX [IX_PERSONA_IdEstadoCivil] ON [gestion_humana].[PERSONA] ([IdEstadoCivil]);
GO
CREATE INDEX [IX_PERSONA_IdGenero] ON [gestion_humana].[PERSONA] ([IdGenero]);
GO
CREATE INDEX [IX_PERSONA_IdTipoDocumento] ON [gestion_humana].[PERSONA] ([IdTipoDocumento]);
GO
CREATE INDEX [IX_PERSONA_ARCHIVOS_IdEstado] ON [gestion_humana].[PERSONA_ARCHIVOS] ([IdEstado]);
GO
CREATE INDEX [IX_PERSONA_ARCHIVOS_IdPersona] ON [gestion_humana].[PERSONA_ARCHIVOS] ([IdPersona]);
GO
CREATE INDEX [IX_PERSONA_CONTACTO_IdCiudad] ON [gestion_humana].[PERSONA_CONTACTO] ([IdCiudad]);
GO
CREATE INDEX [IX_PERSONA_CONTACTO_IdPersona] ON [gestion_humana].[PERSONA_CONTACTO] ([IdPersona]);
GO
CREATE INDEX [IX_PERSONA_CONTRATO_HISTORICO_IdContrato] ON [gestion_humana].[PERSONA_CONTRATO_HISTORICO] ([IdContrato]);
GO
CREATE INDEX [IX_PERSONA_CONTRATO_HISTORICO_IdEstado] ON [gestion_humana].[PERSONA_CONTRATO_HISTORICO] ([IdEstado]);
GO
CREATE INDEX [IX_PERSONA_CONTRATO_HISTORICO_IdPersona] ON [gestion_humana].[PERSONA_CONTRATO_HISTORICO] ([IdPersona]);
GO
CREATE INDEX [IX_PERSONA_EMERGENCIA_IdEstado] ON [gestion_humana].[PERSONA_EMERGENCIA] ([IdEstado]);
GO
CREATE INDEX [IX_PERSONA_EMERGENCIA_IdPersona] ON [gestion_humana].[PERSONA_EMERGENCIA] ([IdPersona]);
GO
CREATE INDEX [IX_PERSONA_EMPRESA_HISTORICO_IdEmpresa] ON [gestion_humana].[PERSONA_EMPRESA_HISTORICO] ([IdEmpresa]);
GO
CREATE INDEX [IX_PERSONA_EMPRESA_HISTORICO_IdEstado] ON [gestion_humana].[PERSONA_EMPRESA_HISTORICO] ([IdEstado]);
GO
CREATE INDEX [IX_PERSONA_EMPRESA_HISTORICO_IdPersona] ON [gestion_humana].[PERSONA_EMPRESA_HISTORICO] ([IdPersona]);
GO
CREATE INDEX [IX_PERSONA_IDENTIDAD_IdEstado] ON [gestion_humana].[PERSONA_IDENTIDAD] ([IdEstado]);
GO
CREATE INDEX [IX_PERSONA_IDENTIDAD_IdPersona] ON [gestion_humana].[PERSONA_IDENTIDAD] ([IdPersona]);
GO
CREATE INDEX [IX_REMUNERACION_IdConcepto] ON [gestion_humana].[REMUNERACION] ([IdConcepto]);
GO
CREATE INDEX [IX_REMUNERACION_IdContrato] ON [gestion_humana].[REMUNERACION] ([IdContrato]);
GO
CREATE INDEX [IX_REMUNERACION_IdEstado] ON [gestion_humana].[REMUNERACION] ([IdEstado]);
GO
CREATE INDEX [IX_REMUNERACION_CONCEPTO_IdEstado] ON [gestion_humana].[REMUNERACION_CONCEPTO] ([IdEstado]);
GO
CREATE INDEX [IX_SEDE_IdCiudad] ON [gestion_humana].[SEDE] ([IdCiudad]);
GO
CREATE INDEX [IX_SEDE_IdEmpresa] ON [gestion_humana].[SEDE] ([IdEmpresa]);
GO
CREATE INDEX [IX_SEDE_IdEstado] ON [gestion_humana].[SEDE] ([IdEstado]);
GO
CREATE INDEX [IX_SUPERVISOR_EMPRESA_IdEmpresa] ON [gestion_humana].[SUPERVISOR_EMPRESA] ([IdEmpresa]);
GO
CREATE INDEX [IX_SUPERVISOR_EMPRESA_IdEstado] ON [gestion_humana].[SUPERVISOR_EMPRESA] ([IdEstado]);
GO
CREATE INDEX [IX_SUPERVISOR_EMPRESA_IdSupervisor] ON [gestion_humana].[SUPERVISOR_EMPRESA] ([IdSupervisor]);
GO
CREATE INDEX [IX_TIPO_NOVEDAD_IdEstado] ON [gestion_humana].[TIPO_NOVEDAD] ([IdEstado]);
GO

-- Fin del script.
