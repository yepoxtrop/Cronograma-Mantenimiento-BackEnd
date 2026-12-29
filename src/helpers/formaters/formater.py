import os

from pathlib import Path
from .functions import (
    format_activo,
    format_asignacion,
    format_estado_activo,
    format_estado_asignacion,
    format_estado_mantenimiento,
    format_estado_civil,
    format_estado_rh,
    format_marca,
    format_persona,
    format_software,
    format_velocidad,
    format_capacidad,
    format_tipo_activo,
    format_tipo_componente,
    format_tipo_genero,
    format_tipo_identificacion,
    format_tipo_mantenimiento,
    format_tipo_software,
    format_tipo_puerto,
    format_sede,
    format_detalle_asignacion,
    format_pais,
    format_departamento,
    format_ciudad,
    format_persona_contacto,
    format_persona_archivo,
    format_persona_emergencia,
    format_empresa,
    format_area,
    format_cargo,
    format_eps,
    format_horario,
    format_horario_detalle,
)
from .functions.format_modelo import format_modelo

# Validacion de ruta
ruta = Path(__file__).resolve()
ruta_modificada = Path(ruta.parent.parent)/'export_old'/'Export'
if not ruta_modificada.exists():
    raise FileNotFoundError(
        f"[ERROR]: No existe la ruta: {ruta_modificada}\n"
        "Verifique si ejecutó el helpser o si la ruta existe"
    )

dict_files = {}
for elemento in ruta_modificada.glob("*.csv"):
    if elemento.is_file():
        dict_files[elemento.stem] = elemento.resolve()

# Ajuste Rh 
TIPO_IDENTIFICACION = format_tipo_identificacion(
    path_terceros=str(dict_files['terceros'])
)
PAISES = format_pais()
DEPARTAMENTOS = format_departamento()
CIUDADES = format_ciudad()
TIPO_GENERO = format_tipo_genero()
TIPO_ESTADO_RH = format_estado_rh()
TIPO_ESTADO_CIVIL = format_estado_civil()
PERSONA = format_persona(
    path_terceros=str(dict_files['terceros']),
    path_terceros_empleados=str(dict_files['terceros_empleados']),
    path_empleados=str(dict_files['empleados']),
    list_genero=TIPO_GENERO,
    list_tipo_doc=TIPO_IDENTIFICACION,
    list_civil=TIPO_ESTADO_CIVIL,
    list_estado=TIPO_ESTADO_RH
)
PERSONA_CONTACTO = format_persona_contacto(
    path_terceros=str(dict_files['terceros']),
    lista_ciudades=CIUDADES,
)
PERSONA_ARCHIVOS = format_persona_archivo(list_personas=PERSONA)
PERSONA_EMERGENCIA = format_persona_emergencia(
    path_terceros=str(dict_files['terceros'])
)

# Empresas y áreas (RH)
EMPRESAS = format_empresa(lista_ciudades=CIUDADES)
AREAS = format_area(list_empresas=EMPRESAS)

# Cargos (RH)
CARGOS = format_cargo(path_cargos=str(dict_files['cargos']))

# EPS (RH)
EPS = format_eps(path_eps=str(dict_files['eps']))

# Horarios (RH)
HORARIOS = format_horario(path_horarios=str(dict_files['grupos_horarios']))

# Horario Detalle (RH)
HORARIOS_DETALLE = format_horario_detalle(path_horarios=str(dict_files['grupos_horarios']))

# Ajuste Inventario
TIPO_ACTIVOS = format_tipo_activo(path=dict_files['tipos_activos'])
ESTADO_ACTIVOS = format_estado_activo(path=dict_files['estados_activos'])
ESTADO_ASIGNACIONES = format_estado_asignacion()
TIPOS_COMPONENTES = format_tipo_componente()
TIPOS_MANTENIMIENTO = format_tipo_mantenimiento()
TIPOS_PUERTO = format_tipo_puerto()
ESTADOS_MANTENIMIENTO = format_estado_mantenimiento()
TIPOS_SOFTWARE = format_tipo_software()
SOFTWARE = format_software(list_tipo_software=TIPOS_SOFTWARE)
MARCAS = format_marca(path=dict_files['activos'])
MODELOS = format_modelo(path=dict_files['activos'], list_marcas=MARCAS)
VELOCIDADES = format_velocidad()
CAPACIDADES = format_capacidad()
ACTIVOS = format_activo(
    path=dict_files['activos'],
    lis_marcas=MARCAS,
    list_modelos=MODELOS,
    list_estados=ESTADO_ACTIVOS,
    list_tipos=TIPO_ACTIVOS,
)
ASIGNACIONES = format_asignacion( 
    path=dict_files['asignaciones'],
    list_personas=PERSONA,
    list_estado_asignacion=ESTADO_ASIGNACIONES,
)
DETALLE_ASIGNACIONES = format_detalle_asignacion(path=dict_files['detalles'])
