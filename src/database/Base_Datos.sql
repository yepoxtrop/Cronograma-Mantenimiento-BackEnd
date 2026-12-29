/* Crear base de datos */
IF DB_ID(N'Inventario_Core') IS NULL
BEGIN
    CREATE DATABASE [Inventario_Core];
END
GO
USE [Inventario_Core];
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

-- Usuario para manejar la base