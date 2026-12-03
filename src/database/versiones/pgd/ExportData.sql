-- -- Obtener data de base padre
-- -- Areas
-- \COPY (SELECT area,descripcion FROM public.areas) TO 'D:/PROYECTOS/EN_PROCESO/CronogramaMantenimiento/data/areas.csv' WITH (FORMAT CSV, HEADER TRUE, DELIMITER ',', ENCODING 'UTF8')

-- -- Cargos
-- \COPY (SELECT cargo,descripcion FROM public.cargos) TO 'D:/PROYECTOS/EN_PROCESO/CronogramaMantenimiento/data/cargos.csv' WITH (FORMAT CSV, HEADER TRUE, DELIMITER ',', ENCODING 'UTF8')

-- -- Empleados
-- \COPY (SELECT terceros.id, terceros.documento, SPLIT_PART(terceros.nombres, ' ', 1) AS nombre1, SPLIT_PART(terceros.nombres, ' ', 2) AS nombre2, SPLIT_PART(terceros.apellidos, ' ', 1) AS apellido1, SPLIT_PART(terceros.apellidos, ' ', 2) AS apellido2, cargos.cargo, areas.area FROM terceros INNER JOIN empleados ON terceros.id = empleados.empleado_id INNER JOIN cargos ON empleados.cargo_id = cargos.id INNER JOIN areas ON empleados.area_id = areas.id ORDER BY terceros.id ASC) TO 'D:/PROYECTOS/EN_PROCESO/CronogramaMantenimiento/data/empleados.csv' WITH (FORMAT CSV, HEADER TRUE, DELIMITER ',', ENCODING 'UTF8')

-- -- Proyectos
-- -- \COPY (SELECT id, proyecto, descripcion FROM public.proyectos ORDER BY id ASC) TO 'D:/PROYECTOS/EN_PROCESO/CronogramaMantenimiento/data/proyectos.csv' WITH (FORMAT CSV, HEADER TRUE, DELIMITER ',', ENCODING 'UTF8')

-- -- Computadores
-- \COPY (SELECT public.activos.serial, public.activos.placa, SPLIT_PART(UPPER(public.activos.marca), ' ', 1) AS marca, UPPER(public.activos.modelo) AS modelo, public.proyectos.proyecto, public.sedes.sede, public.areas.area, public.hardware_software.procesador, public.hardware_software.tipo_memoria_ram, public.hardware_software.memoria_ram, public.hardware_software.tipo_disco_duro, public.hardware_software.disco_duro, public.hardware_software.velocidad_video FROM public.activos INNER JOIN public.areas ON public.activos.area_id = public.areas.id INNER JOIN public.sedes ON public.activos.sede_id = public.sedes.id  INNER JOIN public.proyectos ON public.activos.proyecto_id = public.proyectos.id INNER JOIN public.hardware_software ON public.activos.id = public.hardware_software.activo_id WHERE tipo_id=21 AND estado_id IN(1,3,6) ORDER BY public.activos.id ASC) TO 'D:/PROYECTOS/EN_PROCESO/CronogramaMantenimiento/data/computadores.csv' WITH (FORMAT CSV, HEADER TRUE, DELIMITER ',', ENCODING 'UTF8')

-- -- Asignaciones
-- --\COPY (SELECT *from asignaciones where estado = 'ACTIVO') TO 

-- -- Tipo de procesador
-- \COPY (SELECT DISTINCT public.hardware_software.procesador FROM public.hardware_software WHERE public.hardware_software.procesador IS NOT NULL) TO 'D:/PROYECTOS/EN_PROCESO/CronogramaMantenimiento/data/tipo_cpu.csv' WITH (FORMAT CSV, HEADER TRUE, DELIMITER ',', ENCODING 'UTF8')

-- -- Tipo de memoria RAM
-- \COPY (SELECT DISTINCT public.hardware_software.tipo_memoria_ram FROM public.hardware_software WHERE public.hardware_software.tipo_memoria_ram IS NOT NULL) TO 'D:/PROYECTOS/EN_PROCESO/CronogramaMantenimiento/data/tipo_ram.csv' WITH (FORMAT CSV, HEADER TRUE, DELIMITER ',', ENCODING 'UTF8')

-- -- Tipo de discos duros
-- \COPY (SELECT DISTINCT public.hardware_software.tipo_disco_duro FROM public.hardware_software WHERE public.hardware_software.tipo_disco_duro IS NOT NULL) TO 'D:/PROYECTOS/EN_PROCESO/CronogramaMantenimiento/data/tipo_discos.csv' WITH (FORMAT CSV, HEADER TRUE, DELIMITER ',', ENCODING 'UTF8')

-- -- Capacidad de discos duros
-- \COPY (SELECT DISTINCT public.hardware_software.disco_duro FROM public.hardware_software  WHERE public.hardware_software.disco_duro IS NOT NULL) TO 'D:/PROYECTOS/EN_PROCESO/CronogramaMantenimiento/data/capacidad_discos.csv' WITH (FORMAT CSV, HEADER TRUE, DELIMITER ',', ENCODING 'UTF8')

-- -- Tarjetas Gráficas
-- -- SELECT DISTINCT public.hardware_software.tarjeta_video FROM public.hardware_software /* No trae información relevante */
-- \COPY (SELECT DISTINCT public.hardware_software.velocidad_video FROM public.hardware_software WHERE public.hardware_software.velocidad_video IS NOT NULL) TO 'D:/PROYECTOS/EN_PROCESO/CronogramaMantenimiento/data/tipo_gpu.csv' WITH (FORMAT CSV, HEADER TRUE, DELIMITER ',', ENCODING 'UTF8')

-- -- Marcas de pc
-- \COPY (SELECT DISTINCT SPLIT_PART(UPPER(public.activos.marca), ' ', 1) AS marca FROM public.activos WHERE public.activos.tipo_id=21) TO 'D:/PROYECTOS/EN_PROCESO/CronogramaMantenimiento/data/marcas_pc.csv' WITH (FORMAT CSV, HEADER TRUE, DELIMITER ',', ENCODING 'UTF8')

-- -- Modelos de pc
-- \COPY (SELECT DISTINCT UPPER(public.activos.modelo) AS marca FROM public.activos WHERE public.activos.tipo_id=21) TO 'D:/PROYECTOS/EN_PROCESO/CronogramaMantenimiento/data/modelos_pc.csv' WITH (FORMAT CSV, HEADER TRUE, DELIMITER ',', ENCODING 'UTF8')

-- Sedes
-- -- \COPY (SELECT DISTINCT id, sede FROM public.sedes ORDER BY id ASC) TO 'D:/PROYECTOS/EN_PROCESO/CronogramaMantenimiento/data/sedes.csv' WITH (FORMAT CSV, HEADER TRUE, DELIMITER ',', ENCODING 'UTF8')