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
    format_componente,
    format_area_sede,
    format_instalaciones,
    format_puesto_trabajo,
    format_fondo,
    format_tipo_contrato,
    format_tipo_identificacion,
    format_tipo_genero,
    format_estado_civil,
    format_estado,
    format_tipo_novedad,
    format_tipo_relacion_contractual,
    format_arl,
    format_cuenta_cobro,
    format_cuenta_cobro_archivo,
    format_cuenta_cobro_detalle,
    format_cuenta_cobro_estado_historico,
    format_persona_contrato_historico,
    format_persona_empresa_historico,
    format_persona_identidad,
    format_remuneracion_concepto,
    format_remuneracion,
    format_supervisor_empresa,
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
TIPO_IDENTIFICACION = format_tipo_identificacion()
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
    path_terceros=str(dict_files['terceros'])
)
PERSONA_ARCHIVOS = format_persona_archivo(list_personas=PERSONA)
PERSONA_EMERGENCIA = format_persona_emergencia(
    path_terceros=str(dict_files['terceros'])
)

# Empresas y áreas (RH)
EMPRESAS = format_empresa(lista_ciudades=CIUDADES)
AREAS = format_area(path_areas=str(dict_files['areas']), list_empresas=EMPRESAS)

# Cargos (RH)
CARGOS = format_cargo(path_cargos=str(dict_files['cargos']))

# EPS (RH)
EPS = format_eps(path_eps=str(dict_files['eps']))

# Horarios (RH)
HORARIOS = format_horario(path_horarios=str(dict_files['grupos_horarios']))

# Horario Detalle (RH)
HORARIOS_DETALLE = format_horario_detalle(path_horarios=str(dict_files['grupos_horarios']))

# Áreas Sede (RH)
AREAS_SEDE = format_area_sede(path=str(dict_files['areas']))

# Instalaciones (RH) - usa sede_id 1 (ARMENIA)
INSTALACIONES = format_instalaciones(sede_id=1)

# Puestos de Trabajo (RH) - necesita lista de instalaciones
PUESTOS_TRABAJO = format_puesto_trabajo(list_instalaciones=INSTALACIONES)

# Fondos (RH)
FONDOS = format_fondo(path_fondos_pensiones=str(dict_files['fondos_pensiones']), path_fondos_cesantias=str(dict_files['fondos_cesantias']))

# Tipo Contrato (RH)
TIPOS_CONTRATO = format_tipo_contrato()

# Tipo Identificación (RH)
TIPO_IDENTIFICACION = format_tipo_identificacion()

# Tipo Género (RH)
TIPO_GENERO = format_tipo_genero()

# Estado Civil (RH)
TIPO_ESTADO_CIVIL = format_estado_civil()

# Estado (RH)
ESTADO_RH = format_estado()

# Tipo Novedad (RH)
TIPO_NOVEDAD = format_tipo_novedad()

# Tipo Relación Contractual (RH)
TIPO_RELACION_CONTRACTUAL = format_tipo_relacion_contractual()

# ARL (RH)
ARLS = format_arl()

# Cuentas de Cobro (RH)
CUENTAS_COBRO = format_cuenta_cobro(list_contratos=CARGOS) if CARGOS else []

# Cuentas Cobro Archivo (RH)
CUENTAS_COBRO_ARCHIVO = format_cuenta_cobro_archivo(list_cuentas_cobro=CUENTAS_COBRO) if CUENTAS_COBRO else []

# Cuentas Cobro Detalle (RH)
CUENTAS_COBRO_DETALLE = format_cuenta_cobro_detalle(list_cuentas_cobro=CUENTAS_COBRO) if CUENTAS_COBRO else []

# Cuentas Cobro Estado Histórico (RH)
CUENTAS_COBRO_ESTADO_HISTORICO = format_cuenta_cobro_estado_historico(list_cuentas_cobro=CUENTAS_COBRO) if CUENTAS_COBRO else []

# Persona Contrato Histórico (RH)
PERSONA_CONTRATO_HISTORICO = format_persona_contrato_historico(list_personas=PERSONA, list_contratos=CARGOS) if CARGOS else []

# Persona Empresa Histórico (RH)
PERSONA_EMPRESA_HISTORICO = format_persona_empresa_historico(list_personas=PERSONA, list_empresas=EMPRESAS)

# Persona Identidad (RH)
PERSONA_IDENTIDAD = format_persona_identidad(list_personas=PERSONA)

# Remuneración Concepto (RH)
REMUNERACION_CONCEPTO = format_remuneracion_concepto()

# Remuneración (RH)
REMUNERACIONES = format_remuneracion(list_contratos=CARGOS, list_remuneracion_concepto=REMUNERACION_CONCEPTO) if CARGOS else []

# Supervisor Empresa (RH)
SUPERVISORES_EMPRESA = format_supervisor_empresa(list_empresas=EMPRESAS, list_personas=PERSONA)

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
COMPONENTES = format_componente(
    list_marcas=MARCAS,
    list_tipos_componente=TIPOS_COMPONENTES,
    list_velocidades=VELOCIDADES,
    list_capacidades=CAPACIDADES,
)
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
