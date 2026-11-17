@REM  set "PGPASSWORD=Temporal2020"
@REM  if EXIST "D:\PROYECTOS\EN_PROCESO\CronogramaMantenimiento\data" (
@REM      psql -U postgres -d acs_inventario -h 172.16.8.174 -p 5432 -f ExportData.sql
@REM  ) else (
@REM      mkdir "D:\PROYECTOS\EN_PROCESO\CronogramaMantenimiento\data"
@REM      psql -U postgres -d acs_inventario -h 172.16.8.174 -p 5432 -f ExportData.sql
@REM  )

set "PGPASSWORD=Lui$20102006"
psql -U yepoxtrop -d cronograma_mantenimiento -h localhost -p 5432 -f InsertDataBase.sql