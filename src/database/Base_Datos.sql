/* Crear base de datos */
IF DB_ID(N'[Gestion_Organizacional_Core]') IS NULL
BEGIN
    CREATE DATABASE [Gestion_Organizacional_Core];
END
GO
USE [Gestion_Organizacional_Core];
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