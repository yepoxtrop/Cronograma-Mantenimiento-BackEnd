-- Activos portátiles para ACIEL, usando los IDs de los CSV exportados:
-- PORTATIL=22, DISPONIBLE=3, ACIEL=1, SISTEMAS=5, SEDE PRINCIPAL=31.
-- Las especificaciones de hardware y sistema operativo quedan en observacion
-- porque los equipos se insertan solo en la tabla base public.activos.
BEGIN;

INSERT INTO public.activos (
    tipo_id,
    descripcion,
    marca,
    modelo,
    serial,
    placa,
    estado_id,
    observacion,
    proyecto_id,
    area_id,
    sede_id
)
VALUES (
    22,
    'Portátil ASUS',
    'ASUS',
    'H7607BA-PA',
    'W9N0KD00T582368',
    '6629',
    3,
    'RAM: 32GB DDR5; CPU: NVIDIA N1X 20-core; Disco: SSD 1TB; SO: Windows 11 Home',
    1,
    5,
    31
);

INSERT INTO public.activos (
    tipo_id,
    descripcion,
    marca,
    modelo,
    serial,
    placa,
    estado_id,
    observacion,
    proyecto_id,
    area_id,
    sede_id
)
VALUES (
    22,
    'Portátil MacBook Pro',
    'Apple',
    'MacBook Pro 16 Inch PROLED XDR DISPLAY',
    'MDVH4FH4F1',
    '6630',
    3,
    'RAM: 32GB DDR5; CPU: Apple M5; Disco: SSD 2TB; SO: macOS',
    1,
    5,
    31
);

INSERT INTO public.terceros (
    tipo_documento,
    documento,
    nombres,
    apellidos,
    celular,
    rh,
    correo,
    ciudad_residencia,
    telefono_emergencia,
    fecha_nacimiento,
    lugar_expedicion,
    fecha_expedicion,
    lugar_nacimiento,
    direccion,
    fondo_pension_id,
    eps_id,
    fondo_cesantia_id,
    perfil_profesional_id
)
VALUES (
    'CC',
    '80853693',
    'Diego Armando',
    'Iza Giraldo',
    '3183192320',
    'O+',
    'Diego.Iza@diza.com.co',
    'Rionegro Antioquia',
    '3183831725',
    DATE '1985-08-19',
    'Bogotá',
    DATE '2003-08-19',
    'Bogotá',
    NULL,
    5,
    10,
    4,
    4
);

COMMIT;
