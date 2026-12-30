/* ======================================================================
   Inserciones de Datos Semilla (DML) - SQL Server T-SQL
   Base de datos: Inventario_Core
   Esquemas: [inventario] y [gestion_humana]
   Fecha: 2026-12-29
   BY: Luis Sarmiento

   NOTA: Las rutas de los archivos CSV son relativas a la ubicación de
   este script SQL (src/database/). Los archivos CSV se encuentran en:
   src/helpers/formaters/changes/

   Para ejecutar en otro entorno, ajuste las rutas según corresponda.

   ORDEN DE EJECUCIÓN IMPORTANTE:
   1. Primero ejecutar Rh_Schema.sql (crea [gestion_humana])
   2. Luego ejecutar Inventario_Schema.sql (crea [inventario])
   3. Finalmente ejecutar este archivo Inserciones.sql
   ====================================================================== */

/* ======================================================================
   1. TABLAS DE GESTIÓN HUMANA (gestion_humana)
   ====================================================================== */

/* ======================================================================
   1. GESTIÓN HUMANA (gestion_humana)
   ====================================================================== */

/* ---------------------------------------------------------------------
   ESTADO
   --------------------------------------------------------------------- */
BULK INSERT [gestion_humana].[ESTADO]
FROM 'D:\PROYECTOS\EN_PROCESO\Cronograma-Mantenimiento-BackEnd\src\helpers\formaters\changes\Estado.csv'
WITH (
    FORMAT = 'CSV',
    FIRSTROW = 2,
    FIELDTERMINATOR = ',',
    ROWTERMINATOR = '\n',
    KEEPIDENTITY,
    TABLOCK
);
GO

/* ---------------------------------------------------------------------
   ESTADO_CIVIL
   --------------------------------------------------------------------- */
BULK INSERT [gestion_humana].[ESTADO_CIVIL]
FROM 'D:\PROYECTOS\EN_PROCESO\Cronograma-Mantenimiento-BackEnd\src\helpers\formaters\changes\EstadoCivil.csv'
WITH (
    FORMAT = 'CSV',
    FIRSTROW = 2,
    FIELDTERMINATOR = ',',
    ROWTERMINATOR = '\n',
    KEEPIDENTITY,
    TABLOCK
);
GO

/* ---------------------------------------------------------------------
   GENERO
   --------------------------------------------------------------------- */
BULK INSERT [gestion_humana].[GENERO]
FROM 'D:\PROYECTOS\EN_PROCESO\Cronograma-Mantenimiento-BackEnd\src\helpers\formaters\changes\TipoGenero.csv'
WITH (
    FORMAT = 'CSV',
    FIRSTROW = 2,
    FIELDTERMINATOR = ',',
    ROWTERMINATOR = '\n',
    KEEPIDENTITY,
    TABLOCK
);
GO

/* ---------------------------------------------------------------------
   PAIS
   --------------------------------------------------------------------- */
BULK INSERT [gestion_humana].[PAIS]
FROM 'D:\PROYECTOS\EN_PROCESO\Cronograma-Mantenimiento-BackEnd\src\helpers\formaters\changes\Pais.csv'
WITH (
    FORMAT = 'CSV',
    FIRSTROW = 2,
    FIELDTERMINATOR = ',',
    ROWTERMINATOR = '\n',
    KEEPIDENTITY,
    TABLOCK
);
GO

/* ---------------------------------------------------------------------
   TIPO_IDENTIFICACION
   --------------------------------------------------------------------- */
BULK INSERT [gestion_humana].[TIPO_IDENTIFICACION]
FROM 'D:\PROYECTOS\EN_PROCESO\Cronograma-Mantenimiento-BackEnd\src\helpers\formaters\changes\TipoIdentificacion.csv'
WITH (
    FORMAT = 'CSV',
    FIRSTROW = 2,
    FIELDTERMINATOR = ',',
    ROWTERMINATOR = '\n',
    KEEPIDENTITY,
    TABLOCK
);
GO

/* ---------------------------------------------------------------------
   TIPO_CONTRATO
   --------------------------------------------------------------------- */
BULK INSERT [gestion_humana].[TIPO_CONTRATO]
FROM 'D:\PROYECTOS\EN_PROCESO\Cronograma-Mantenimiento-BackEnd\src\helpers\formaters\changes\TipoContrato.csv'
WITH (
    FORMAT = 'CSV',
    FIRSTROW = 2,
    FIELDTERMINATOR = ',',
    ROWTERMINATOR = '\n',
    KEEPIDENTITY,
    TABLOCK
);
GO

/* ---------------------------------------------------------------------
   TIPO_RELACION_CONTRACTUAL
   --------------------------------------------------------------------- */
BULK INSERT [gestion_humana].[TIPO_RELACION_CONTRACTUAL]
FROM 'D:\PROYECTOS\EN_PROCESO\Cronograma-Mantenimiento-BackEnd\src\helpers\formaters\changes\TipoRelacionContractual.csv'
WITH (
    FORMAT = 'CSV',
    FIRSTROW = 2,
    FIELDTERMINATOR = ',',
    ROWTERMINATOR = '\n',
    KEEPIDENTITY,
    TABLOCK
);
GO

/* ---------------------------------------------------------------------
   TIPO_NOVEDAD
   --------------------------------------------------------------------- */
BULK INSERT [gestion_humana].[TIPO_NOVEDAD]
FROM 'D:\PROYECTOS\EN_PROCESO\Cronograma-Mantenimiento-BackEnd\src\helpers\formaters\changes\TipoNovedad.csv'
WITH (
    FORMAT = 'CSV',
    FIRSTROW = 2,
    FIELDTERMINATOR = ',',
    ROWTERMINATOR = '\n',
    KEEPIDENTITY,
    TABLOCK
);
GO

/* ---------------------------------------------------------------------
   ARL
   --------------------------------------------------------------------- */
BULK INSERT [gestion_humana].[ARL]
FROM 'D:\PROYECTOS\EN_PROCESO\Cronograma-Mantenimiento-BackEnd\src\helpers\formaters\changes\ARL.csv'
WITH (
    FORMAT = 'CSV',
    FIRSTROW = 2,
    FIELDTERMINATOR = ',',
    ROWTERMINATOR = '\n',
    KEEPIDENTITY,
    TABLOCK
);
GO

/* ---------------------------------------------------------------------
   EPS
   --------------------------------------------------------------------- */
BULK INSERT [gestion_humana].[EPS]
FROM 'D:\PROYECTOS\EN_PROCESO\Cronograma-Mantenimiento-BackEnd\src\helpers\formaters\changes\Eps.csv'
WITH (
    FORMAT = 'CSV',
    FIRSTROW = 2,
    FIELDTERMINATOR = ',',
    ROWTERMINATOR = '\n',
    KEEPIDENTITY,
    TABLOCK
);
GO

/* ---------------------------------------------------------------------
   FONDO
   --------------------------------------------------------------------- */
BULK INSERT [gestion_humana].[FONDO]
FROM 'D:\PROYECTOS\EN_PROCESO\Cronograma-Mantenimiento-BackEnd\src\helpers\formaters\changes\Fondo.csv'
WITH (
    FORMAT = 'CSV',
    FIRSTROW = 2,
    FIELDTERMINATOR = ',',
    ROWTERMINATOR = '\n',
    KEEPIDENTITY,
    TABLOCK
);
GO

/* ---------------------------------------------------------------------
   DEPARTAMENTO
   --------------------------------------------------------------------- */
BULK INSERT [gestion_humana].[DEPARTAMENTO]
FROM 'D:\PROYECTOS\EN_PROCESO\Cronograma-Mantenimiento-BackEnd\src\helpers\formaters\changes\Departamento.csv'
WITH (
    FORMAT = 'CSV',
    FIRSTROW = 2,
    FIELDTERMINATOR = ',',
    ROWTERMINATOR = '\n',
    KEEPIDENTITY,
    TABLOCK
);
GO

/* ---------------------------------------------------------------------
   CIUDAD
   --------------------------------------------------------------------- */
BULK INSERT [gestion_humana].[CIUDAD]
FROM 'D:\PROYECTOS\EN_PROCESO\Cronograma-Mantenimiento-BackEnd\src\helpers\formaters\changes\Ciudad.csv'
WITH (
    FORMAT = 'CSV',
    FIRSTROW = 2,
    FIELDTERMINATOR = ',',
    ROWTERMINATOR = '\n',
    KEEPIDENTITY,
    TABLOCK
);
GO

/* ---------------------------------------------------------------------
   EMPRESA
   --------------------------------------------------------------------- */
BULK INSERT [gestion_humana].[EMPRESA]
FROM 'D:\PROYECTOS\EN_PROCESO\Cronograma-Mantenimiento-BackEnd\src\helpers\formaters\changes\Empresa.csv'
WITH (
    FORMAT = 'CSV',
    FIRSTROW = 2,
    FIELDTERMINATOR = ',',
    ROWTERMINATOR = '\n',
    KEEPIDENTITY,
    TABLOCK
);
GO

/* ---------------------------------------------------------------------
   HORARIO
   --------------------------------------------------------------------- */
BULK INSERT [gestion_humana].[HORARIO]
FROM 'D:\PROYECTOS\EN_PROCESO\Cronograma-Mantenimiento-BackEnd\src\helpers\formaters\changes\Horario.csv'
WITH (
    FORMAT = 'CSV',
    FIRSTROW = 2,
    FIELDTERMINATOR = ',',
    ROWTERMINATOR = '\n',
    KEEPIDENTITY,
    TABLOCK
);
GO

/* ---------------------------------------------------------------------
   HORARIO_DETALLE
   --------------------------------------------------------------------- */
BULK INSERT [gestion_humana].[HORARIO_DETALLE]
FROM 'D:\PROYECTOS\EN_PROCESO\Cronograma-Mantenimiento-BackEnd\src\helpers\formaters\changes\HorarioDetalle.csv'
WITH (
    FORMAT = 'CSV',
    FIRSTROW = 2,
    FIELDTERMINATOR = ',',
    ROWTERMINATOR = '\n',
    KEEPIDENTITY,
    TABLOCK
);
GO

/* ---------------------------------------------------------------------
   AREA
   --------------------------------------------------------------------- */
BULK INSERT [gestion_humana].[AREA]
FROM 'D:\PROYECTOS\EN_PROCESO\Cronograma-Mantenimiento-BackEnd\src\helpers\formaters\changes\Area.csv'
WITH (
    FORMAT = 'CSV',
    FIRSTROW = 2,
    FIELDTERMINATOR = ',',
    ROWTERMINATOR = '\n',
    KEEPIDENTITY,
    TABLOCK
);
GO

/* ---------------------------------------------------------------------
   CARGO
   --------------------------------------------------------------------- */
BULK INSERT [gestion_humana].[CARGO]
FROM 'D:\PROYECTOS\EN_PROCESO\Cronograma-Mantenimiento-BackEnd\src\helpers\formaters\changes\Cargo.csv'
WITH (
    FORMAT = 'CSV',
    FIRSTROW = 2,
    FIELDTERMINATOR = ',',
    ROWTERMINATOR = '\n',
    KEEPIDENTITY,
    TABLOCK
);
GO

/* ---------------------------------------------------------------------
   PERSONA
   --------------------------------------------------------------------- */
BULK INSERT [gestion_humana].[PERSONA]
FROM 'D:\PROYECTOS\EN_PROCESO\Cronograma-Mantenimiento-BackEnd\src\helpers\formaters\changes\Persona.csv'
WITH (
    FORMAT = 'CSV',
    FIRSTROW = 2,
    FIELDTERMINATOR = ',',
    ROWTERMINATOR = '\n',
    KEEPIDENTITY,
    TABLOCK
);
GO

/* ---------------------------------------------------------------------
   PERSONA_CONTACTO
   --------------------------------------------------------------------- */
BULK INSERT [gestion_humana].[PERSONA_CONTACTO]
FROM 'D:\PROYECTOS\EN_PROCESO\Cronograma-Mantenimiento-BackEnd\src\helpers\formaters\changes\PersonaContacto.csv'
WITH (
    FORMAT = 'CSV',
    FIRSTROW = 2,
    FIELDTERMINATOR = ',',
    ROWTERMINATOR = '\n',
    KEEPIDENTITY,
    TABLOCK
);
GO

/* ---------------------------------------------------------------------
   PERSONA_ARCHIVOS
   --------------------------------------------------------------------- */
BULK INSERT [gestion_humana].[PERSONA_ARCHIVOS]
FROM 'D:\PROYECTOS\EN_PROCESO\Cronograma-Mantenimiento-BackEnd\src\helpers\formaters\changes\PersonaArchivo.csv'
WITH (
    FORMAT = 'CSV',
    FIRSTROW = 2,
    FIELDTERMINATOR = ',',
    ROWTERMINATOR = '\n',
    KEEPIDENTITY,
    TABLOCK
);
GO

/* ---------------------------------------------------------------------
   PERSONA_EMERGENCIA
   --------------------------------------------------------------------- */
BULK INSERT [gestion_humana].[PERSONA_EMERGENCIA]
FROM 'D:\PROYECTOS\EN_PROCESO\Cronograma-Mantenimiento-BackEnd\src\helpers\formaters\changes\PersonaEmergencia.csv'
WITH (
    FORMAT = 'CSV',
    FIRSTROW = 2,
    FIELDTERMINATOR = ',',
    ROWTERMINATOR = '\n',
    KEEPIDENTITY,
    TABLOCK
);
GO

/* ---------------------------------------------------------------------
   PERSONA_EMPRESA_HISTORICO
   --------------------------------------------------------------------- */
BULK INSERT [gestion_humana].[PERSONA_EMPRESA_HISTORICO]
FROM 'D:\PROYECTOS\EN_PROCESO\Cronograma-Mantenimiento-BackEnd\src\helpers\formaters\changes\PersonaEmpresaHistorico.csv'
WITH (
    FORMAT = 'CSV',
    FIRSTROW = 2,
    FIELDTERMINATOR = ',',
    ROWTERMINATOR = '\n',
    KEEPIDENTITY,
    TABLOCK
);
GO

/* ---------------------------------------------------------------------
   PERSONA_IDENTIDAD
   --------------------------------------------------------------------- */
BULK INSERT [gestion_humana].[PERSONA_IDENTIDAD]
FROM 'D:\PROYECTOS\EN_PROCESO\Cronograma-Mantenimiento-BackEnd\src\helpers\formaters\changes\PersonaIdentidad.csv'
WITH (
    FORMAT = 'CSV',
    FIRSTROW = 2,
    FIELDTERMINATOR = ',',
    ROWTERMINATOR = '\n',
    KEEPIDENTITY,
    TABLOCK
);
GO

/* ---------------------------------------------------------------------
   PERSONA_CONTRATO_HISTORICO
   --------------------------------------------------------------------- */
BULK INSERT [gestion_humana].[PERSONA_CONTRATO_HISTORICO]
FROM 'D:\PROYECTOS\EN_PROCESO\Cronograma-Mantenimiento-BackEnd\src\helpers\formaters\changes\PersonaContratoHistorico.csv'
WITH (
    FORMAT = 'CSV',
    FIRSTROW = 2,
    FIELDTERMINATOR = ',',
    ROWTERMINATOR = '\n',
    KEEPIDENTITY,
    TABLOCK
);
GO

/* ---------------------------------------------------------------------
   SUPERVISOR_EMPRESA
   --------------------------------------------------------------------- */
BULK INSERT [gestion_humana].[SUPERVISOR_EMPRESA]
FROM 'D:\PROYECTOS\EN_PROCESO\Cronograma-Mantenimiento-BackEnd\src\helpers\formaters\changes\SupervisorEmpresa.csv'
WITH (
    FORMAT = 'CSV',
    FIRSTROW = 2,
    FIELDTERMINATOR = ',',
    ROWTERMINATOR = '\n',
    KEEPIDENTITY,
    TABLOCK
);
GO

/* ---------------------------------------------------------------------
   REMUNERACION_CONCEPTO
   --------------------------------------------------------------------- */
BULK INSERT [gestion_humana].[REMUNERACION_CONCEPTO]
FROM 'D:\PROYECTOS\EN_PROCESO\Cronograma-Mantenimiento-BackEnd\src\helpers\formaters\changes\RemuneracionConcepo.csv'
WITH (
    FORMAT = 'CSV',
    FIRSTROW = 2,
    FIELDTERMINATOR = ',',
    ROWTERMINATOR = '\n',
    KEEPIDENTITY,
    TABLOCK
);
GO

/* ---------------------------------------------------------------------
   REMUNERACION
   --------------------------------------------------------------------- */
BULK INSERT [gestion_humana].[REMUNERACION]
FROM 'D:\PROYECTOS\EN_PROCESO\Cronograma-Mantenimiento-BackEnd\src\helpers\formaters\changes\Remuneracion.csv'
WITH (
    FORMAT = 'CSV',
    FIRSTROW = 2,
    FIELDTERMINATOR = ',',
    ROWTERMINATOR = '\n',
    KEEPIDENTITY,
    TABLOCK
);
GO

/* ---------------------------------------------------------------------
   CUENTA_COBRO
   --------------------------------------------------------------------- */
BULK INSERT [gestion_humana].[CUENTA_COBRO]
FROM 'D:\PROYECTOS\EN_PROCESO\Cronograma-Mantenimiento-BackEnd\src\helpers\formaters\changes\CuentaCobro.csv'
WITH (
    FORMAT = 'CSV',
    FIRSTROW = 2,
    FIELDTERMINATOR = ',',
    ROWTERMINATOR = '\n',
    KEEPIDENTITY,
    TABLOCK
);
GO

/* ---------------------------------------------------------------------
   CUENTA_COBRO_ARCHIVO
   --------------------------------------------------------------------- */
BULK INSERT [gestion_humana].[CUENTA_COBRO_ARCHIVO]
FROM 'D:\PROYECTOS\EN_PROCESO\Cronograma-Mantenimiento-BackEnd\src\helpers\formaters\changes\CuentaCobroArchivo.csv'
WITH (
    FORMAT = 'CSV',
    FIRSTROW = 2,
    FIELDTERMINATOR = ',',
    ROWTERMINATOR = '\n',
    KEEPIDENTITY,
    TABLOCK
);
GO

/* ---------------------------------------------------------------------
   CUENTA_COBRO_DETALLE
   --------------------------------------------------------------------- */
BULK INSERT [gestion_humana].[CUENTA_COBRO_DETALLE]
FROM 'D:\PROYECTOS\EN_PROCESO\Cronograma-Mantenimiento-BackEnd\src\helpers\formaters\changes\CuentaCobroDetalle.csv'
WITH (
    FORMAT = 'CSV',
    FIRSTROW = 2,
    FIELDTERMINATOR = ',',
    ROWTERMINATOR = '\n',
    KEEPIDENTITY,
    TABLOCK
);
GO

/* ---------------------------------------------------------------------
   CUENTA_COBRO_ESTADO_HISTORICO
   --------------------------------------------------------------------- */
BULK INSERT [gestion_humana].[CUENTA_COBRO_ESTADO_HISTORICO]
FROM 'D:\PROYECTOS\EN_PROCESO\Cronograma-Mantenimiento-BackEnd\src\helpers\formaters\changes\CuentaCobroEstadoHistorico.csv'
WITH (
    FORMAT = 'CSV',
    FIRSTROW = 2,
    FIELDTERMINATOR = ',',
    ROWTERMINATOR = '\n',
    KEEPIDENTITY,
    TABLOCK
);
GO

/* ======================================================================
   2. INVENTARIO (inventario)
   ====================================================================== */

/* ---------------------------------------------------------------------
   ESTADO_ASIGNACION
   --------------------------------------------------------------------- */
BULK INSERT [inventario].[ESTADO_ASIGNACION]
FROM 'D:\PROYECTOS\EN_PROCESO\Cronograma-Mantenimiento-BackEnd\src\helpers\formaters\changes\EstadoAsignacion.csv'
WITH (
    FORMAT = 'CSV',
    FIRSTROW = 2,
    FIELDTERMINATOR = ',',
    ROWTERMINATOR = '\n',
    KEEPIDENTITY,
    TABLOCK
);
GO

/* ---------------------------------------------------------------------
   ESTADO_ACTIVO
   --------------------------------------------------------------------- */
BULK INSERT [inventario].[ESTADO_ACTIVO]
FROM 'D:\PROYECTOS\EN_PROCESO\Cronograma-Mantenimiento-BackEnd\src\helpers\formaters\changes\EstadoActivo.csv'
WITH (
    FORMAT = 'CSV',
    FIRSTROW = 2,
    FIELDTERMINATOR = ',',
    ROWTERMINATOR = '\n',
    KEEPIDENTITY,
    TABLOCK
);
GO

/* ---------------------------------------------------------------------
   TIPO_ACTIVO
   --------------------------------------------------------------------- */
BULK INSERT [inventario].[TIPO_ACTIVO]
FROM 'D:\PROYECTOS\EN_PROCESO\Cronograma-Mantenimiento-BackEnd\src\helpers\formaters\changes\TipoActivo.csv'
WITH (
    FORMAT = 'CSV',
    FIRSTROW = 2,
    FIELDTERMINATOR = ',',
    ROWTERMINATOR = '\n',
    KEEPIDENTITY,
    TABLOCK
);
GO

/* ---------------------------------------------------------------------
   TIPO_PUERTO
   --------------------------------------------------------------------- */
BULK INSERT [inventario].[TIPO_PUERTO]
FROM 'D:\PROYECTOS\EN_PROCESO\Cronograma-Mantenimiento-BackEnd\src\helpers\formaters\changes\TipoPuerto.csv'
WITH (
    FORMAT = 'CSV',
    FIRSTROW = 2,
    FIELDTERMINATOR = ',',
    ROWTERMINATOR = '\n',
    KEEPIDENTITY,
    TABLOCK
);
GO

/* ---------------------------------------------------------------------
   MARCA_ACTIVO
   --------------------------------------------------------------------- */
BULK INSERT [inventario].[MARCA_ACTIVO]
FROM 'D:\PROYECTOS\EN_PROCESO\Cronograma-Mantenimiento-BackEnd\src\helpers\formaters\changes\Marca.csv'
WITH (
    FORMAT = 'CSV',
    FIRSTROW = 2,
    FIELDTERMINATOR = ',',
    ROWTERMINATOR = '\n',
    KEEPIDENTITY,
    TABLOCK
);
GO

/* ---------------------------------------------------------------------
   MODELO_ACTIVO
   --------------------------------------------------------------------- */
BULK INSERT [inventario].[MODELO_ACTIVO]
FROM 'D:\PROYECTOS\EN_PROCESO\Cronograma-Mantenimiento-BackEnd\src\helpers\formaters\changes\Modelo.csv'
WITH (
    FORMAT = 'CSV',
    FIRSTROW = 2,
    FIELDTERMINATOR = ',',
    ROWTERMINATOR = '\n',
    KEEPIDENTITY,
    TABLOCK
);
GO

/* ---------------------------------------------------------------------
   VELOCIDAD
   --------------------------------------------------------------------- */
BULK INSERT [inventario].[VELOCIDAD]
FROM 'D:\PROYECTOS\EN_PROCESO\Cronograma-Mantenimiento-BackEnd\src\helpers\formaters\changes\Velocidad.csv'
WITH (
    FORMAT = 'CSV',
    FIRSTROW = 2,
    FIELDTERMINATOR = ',',
    ROWTERMINATOR = '\n',
    KEEPIDENTITY,
    TABLOCK
);
GO

/* ---------------------------------------------------------------------
   CAPACIDAD
   --------------------------------------------------------------------- */
BULK INSERT [inventario].[CAPACIDAD]
FROM 'D:\PROYECTOS\EN_PROCESO\Cronograma-Mantenimiento-BackEnd\src\helpers\formaters\changes\Capacidad.csv'
WITH (
    FORMAT = 'CSV',
    FIRSTROW = 2,
    FIELDTERMINATOR = ',',
    ROWTERMINATOR = '\n',
    KEEPIDENTITY,
    TABLOCK
);
GO

/* ---------------------------------------------------------------------
   TIPO_COMPONENTE
   --------------------------------------------------------------------- */
BULK INSERT [inventario].[TIPO_COMPONENTE]
FROM 'D:\PROYECTOS\EN_PROCESO\Cronograma-Mantenimiento-BackEnd\src\helpers\formaters\changes\TipoComponente.csv'
WITH (
    FORMAT = 'CSV',
    FIRSTROW = 2,
    FIELDTERMINATOR = ',',
    ROWTERMINATOR = '\n',
    KEEPIDENTITY,
    TABLOCK
);
GO

/* ---------------------------------------------------------------------
   TIPO_SOFTWARE
   --------------------------------------------------------------------- */
BULK INSERT [inventario].[TIPO_SOFTWARE]
FROM 'D:\PROYECTOS\EN_PROCESO\Cronograma-Mantenimiento-BackEnd\src\helpers\formaters\changes\TipoSoftware.csv'
WITH (
    FORMAT = 'CSV',
    FIRSTROW = 2,
    FIELDTERMINATOR = ',',
    ROWTERMINATOR = '\n',
    KEEPIDENTITY,
    TABLOCK
);
GO

/* ---------------------------------------------------------------------
   TIPO_MANTENIMIENTO
   --------------------------------------------------------------------- */
BULK INSERT [inventario].[TIPO_MANTENIMIENTO]
FROM 'D:\PROYECTOS\EN_PROCESO\Cronograma-Mantenimiento-BackEnd\src\helpers\formaters\changes\TipoMantenimiento.csv'
WITH (
    FORMAT = 'CSV',
    FIRSTROW = 2,
    FIELDTERMINATOR = ',',
    ROWTERMINATOR = '\n',
    KEEPIDENTITY,
    TABLOCK
);
GO

/* ---------------------------------------------------------------------
   ESTADO_MANTENIMIENTO
   --------------------------------------------------------------------- */
BULK INSERT [inventario].[ESTADO_MANTENIMIENTO]
FROM 'D:\PROYECTOS\EN_PROCESO\Cronograma-Mantenimiento-BackEnd\src\helpers\formaters\changes\EstadoMantenimiento.csv'
WITH (
    FORMAT = 'CSV',
    FIRSTROW = 2,
    FIELDTERMINATOR = ',',
    ROWTERMINATOR = '\n',
    KEEPIDENTITY,
    TABLOCK
);
GO

/* ---------------------------------------------------------------------
   INSTALACIONES
   --------------------------------------------------------------------- */
BULK INSERT [inventario].[INSTALACIONES]
FROM 'D:\PROYECTOS\EN_PROCESO\Cronograma-Mantenimiento-BackEnd\src\helpers\formaters\changes\Instalaciones.csv'
WITH (
    FORMAT = 'CSV',
    FIRSTROW = 2,
    FIELDTERMINATOR = ',',
    ROWTERMINATOR = '\n',
    KEEPIDENTITY,
    TABLOCK
);
GO

/* ---------------------------------------------------------------------
   PUESTOS_TRABAJO
   --------------------------------------------------------------------- */
BULK INSERT [inventario].[PUESTOS_TRABAJO]
FROM 'D:\PROYECTOS\EN_PROCESO\Cronograma-Mantenimiento-BackEnd\src\helpers\formaters\changes\PuestosTrabajo.csv'
WITH (
    FORMAT = 'CSV',
    FIRSTROW = 2,
    FIELDTERMINATOR = ',',
    ROWTERMINATOR = '\n',
    KEEPIDENTITY,
    TABLOCK
);
GO

/* ---------------------------------------------------------------------
   SOFTWARE
   --------------------------------------------------------------------- */
BULK INSERT [inventario].[SOFTWARE]
FROM 'D:\PROYECTOS\EN_PROCESO\Cronograma-Mantenimiento-BackEnd\src\helpers\formaters\changes\Software.csv'
WITH (
    FORMAT = 'CSV',
    FIRSTROW = 2,
    FIELDTERMINATOR = ',',
    ROWTERMINATOR = '\n',
    KEEPIDENTITY,
    TABLOCK
);
GO

/* ---------------------------------------------------------------------
   COMPONENTE
   --------------------------------------------------------------------- */
BULK INSERT [inventario].[COMPONENTE]
FROM 'D:\PROYECTOS\EN_PROCESO\Cronograma-Mantenimiento-BackEnd\src\helpers\formaters\changes\Componente.csv'
WITH (
    FORMAT = 'CSV',
    FIRSTROW = 2,
    FIELDTERMINATOR = ',',
    ROWTERMINATOR = '\n',
    KEEPIDENTITY,
    TABLOCK
);
GO

/* ---------------------------------------------------------------------
   ACTIVO
   --------------------------------------------------------------------- */
BULK INSERT [inventario].[ACTIVO]
FROM 'D:\PROYECTOS\EN_PROCESO\Cronograma-Mantenimiento-BackEnd\src\helpers\formaters\changes\Activo.csv'
WITH (
    FORMAT = 'CSV',
    FIRSTROW = 2,
    FIELDTERMINATOR = ',',
    ROWTERMINATOR = '\n',
    KEEPIDENTITY,
    TABLOCK
);
GO

/* ---------------------------------------------------------------------
   ASIGNACION
   --------------------------------------------------------------------- */
BULK INSERT [inventario].[ASIGNACION]
FROM 'D:\PROYECTOS\EN_PROCESO\Cronograma-Mantenimiento-BackEnd\src\helpers\formaters\changes\Asignacion.csv'
WITH (
    FORMAT = 'CSV',
    FIRSTROW = 2,
    FIELDTERMINATOR = ',',
    ROWTERMINATOR = '\n',
    KEEPIDENTITY,
    TABLOCK
);
GO

/* ---------------------------------------------------------------------
   DETALLE_ASIGNACION
   --------------------------------------------------------------------- */
BULK INSERT [inventario].[DETALLE_ASIGNACION]
FROM 'D:\PROYECTOS\EN_PROCESO\Cronograma-Mantenimiento-BackEnd\src\helpers\formaters\changes\DetalleAsignacion.csv'
WITH (
    FORMAT = 'CSV',
    FIRSTROW = 2,
    FIELDTERMINATOR = ',',
    ROWTERMINATOR = '\n',
    KEEPIDENTITY,
    TABLOCK
);
GO

