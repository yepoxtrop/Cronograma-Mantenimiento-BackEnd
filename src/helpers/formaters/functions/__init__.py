from importlib import import_module
from typing import TYPE_CHECKING, Any

if TYPE_CHECKING:
    from .format_activo import format_activo
    from .format_asignacion import format_asignacion
    from .format_estado_activo import format_estado_activo
    from .format_estado_asignacion import format_estado_asignacion
    from .format_marca import format_marca
    from .format_modelo import format_modelo
    from .format_sede import format_sede
    from .format_tipo_activo import format_tipo_activo
    from .format_estado_civil import format_estado_civil
    from .format_estado_mantenimiento import format_estado_mantenimiento
    from .format_estado_rh import format_estado_rh
    from .format_persona import format_persona
    from .format_persona import format_persona as formater_persona
    from .format_software import format_software
    from .format_tipo_mantenimiento import format_tipo_mantenimiento
    from .format_tipo_componente import format_tipo_componente
    from .format_tipo_puerto import format_tipo_puerto
    from .format_tipo_software import format_tipo_software
    from .format_velocidad import format_velocidad
    from .format_capacidad import format_capacidad
    from .format_instalaciones import format_instalaciones
    from .format_puestos_trabajo import format_puesto_trabajo
    from .format_tipo_genero import format_tipo_genero
    from .format_tipo_identificacion import format_tipo_identificacion
    from .format_detalle_asignacion import format_detalle_asignacion
    from .format_pais import format_pais
    from .format_departamento import format_departamento
    from .format_ciudad import format_ciudad
    from .format_persona_contacto import format_persona_contacto
    from .format_persona_archivo import format_persona_archivo
    from .format_persona_emergencia import format_persona_emergencia
    from .format_empresa import format_empresa
    from .format_area import format_area
    from .format_cargo import format_cargo
    from .format_eps import format_eps
    from .format_horario import format_horario
    from .format_horario_detalle import format_horario_detalle
    from .format_componente import format_componente
    from .format_areas_sede import format_area_sede
    from .format_instalaciones import format_instalaciones
    from .format_puestos_trabajo import format_puesto_trabajo
    from .format_fondo import format_fondo
    from .format_tipo_contrato import format_tipo_contrato
    from .format_tipo_identificacion import format_tipo_identificacion
    from .format_tipo_genero import format_tipo_genero
    from .format_estado_civil import format_estado_civil
    from .format_estado import format_estado
    from .format_tipo_novedad import format_tipo_novedad
    from .format_tipo_relacion_contractual import format_tipo_relacion_contractual
    from .format_arl import format_arl
    from .format_cuenta_cobro import format_cuenta_cobro
    from .format_cuenta_cobro_archivo import format_cuenta_cobro_archivo
    from .format_cuenta_cobro_detalle import format_cuenta_cobro_detalle
    from .format_cuenta_cobro_estado_historico import format_cuenta_cobro_estado_historico
    from .format_persona_contrato_historico import format_persona_contrato_historico
    from .format_persona_empresa_historico import format_persona_empresa_historico
    from .format_persona_identidad import format_persona_identidad
    from .format_remuneracion_concepto import format_remuneracion_concepto
    from .format_remuneracion import format_remuneracion
    from .format_supervisor_empresa import format_supervisor_empresa

__all__ = (
    "format_estado_activo",
    "format_estado_asignacion",
    "format_tipo_activo",
    "format_activo",
    "format_marca",
    "format_modelo",
    "format_sede",
    "format_asignacion",
    "format_estado_rh",
    "format_estado_civil",
    "format_estado_mantenimiento",
    "format_tipo_genero",
    "format_tipo_identificacion",
    "format_persona",
    "formater_persona",
    "format_tipo_mantenimiento",
    "format_tipo_componente",
    "format_tipo_puerto",
    "format_tipo_software",
    "format_software",
    "format_velocidad",
    "format_capacidad",
    "format_instalaciones",
    "format_puesto_trabajo",
    "format_detalle_asignacion",
    "format_pais",
    "format_departamento",
    "format_ciudad",
    "format_persona_contacto",
    "format_persona_archivo",
    "format_persona_emergencia",
    "format_empresa",
    "format_area",
    "format_cargo",
    "format_eps",
    "format_horario",
    "format_horario_detalle",
    "format_componente",
    "format_area_sede",
    "format_instalaciones",
    "format_puesto_trabajo",
    "format_fondo",
    "format_tipo_contrato",
    "format_tipo_identificacion",
    "format_tipo_genero",
    "format_estado_civil",
    "format_estado",
    "format_tipo_novedad",
    "format_tipo_relacion_contractual",
    "format_arl",
    "format_cuenta_cobro",
    "format_cuenta_cobro_archivo",
    "format_cuenta_cobro_detalle",
    "format_cuenta_cobro_estado_historico",
    "format_persona_contrato_historico",
    "format_persona_empresa_historico",
    "format_persona_identidad",
    "format_remuneracion_concepto",
    "format_remuneracion",
    "format_supervisor_empresa",
)

_FUNCTION_MODULES = {
    "format_estado_activo": (".format_estado_activo", "format_estado_activo"),
    "format_estado_asignacion": (
        ".format_estado_asignacion",
        "format_estado_asignacion",
    ),
    "format_tipo_activo": (".format_tipo_activo", "format_tipo_activo"),
    "format_activo": (".format_activo", "format_activo"),
    "format_marca": (".format_marca", "format_marca"),
    "format_modelo": (".format_modelo", "format_modelo"),
    "format_sede": (".format_sede", "format_sede"),
    "format_asignacion": (".format_asignacion", "format_asignacion"),
    "format_estado_rh": (".format_estado_rh", "format_estado_rh"),
    "format_estado_civil": (".format_estado_civil", "format_estado_civil"),
    "format_estado_mantenimiento": (
        ".format_estado_mantenimiento",
        "format_estado_mantenimiento",
    ),
    "format_tipo_genero": (".format_tipo_genero", "format_tipo_genero"),
    "format_tipo_identificacion": (".format_tipo_identificacion", "format_tipo_identificacion"),
    "format_persona": (".format_persona", "format_persona"),
    "formater_persona": (".format_persona", "format_persona"),
    "format_tipo_mantenimiento": (
        ".format_tipo_mantenimiento",
        "format_tipo_mantenimiento",
    ),
    "format_tipo_componente": (
        ".format_tipo_componente",
        "format_tipo_componente",
    ),
    "format_tipo_puerto": (
        ".format_tipo_puerto",
        "format_tipo_puerto",
    ),
    "format_tipo_software": (".format_tipo_software", "format_tipo_software"),
    "format_software": (".format_software", "format_software"),
    "format_velocidad": (".format_velocidad", "format_velocidad"),
    "format_capacidad": (".format_capacidad", "format_capacidad"),
    "format_instalaciones": (".format_instalaciones", "format_instalaciones"),
    "format_puesto_trabajo": (
        ".format_puestos_trabajo",
        "format_puesto_trabajo",
    ),
    "format_detalle_asignacion": (
        ".format_detalle_asignacion",
        "format_detalle_asignacion",
    ),
    "format_pais": (".format_pais", "format_pais"),
    "format_departamento": (".format_departamento", "format_departamento"),
    "format_ciudad": (".format_ciudad", "format_ciudad"),
    "format_persona_contacto": (".format_persona_contacto", "format_persona_contacto"),
    "format_persona_archivo": (".format_persona_archivo", "format_persona_archivo"),
    "format_persona_emergencia": (".format_persona_emergencia", "format_persona_emergencia"),
    "format_empresa": (".format_empresa", "format_empresa"),
    "format_area": (".format_area", "format_area"),
    "format_cargo": (".format_cargo", "format_cargo"),
    "format_eps": (".format_eps", "format_eps"),
    "format_horario": (".format_horario", "format_horario"),
    "format_horario_detalle": (".format_horario_detalle", "format_horario_detalle"),
    "format_componente": (".format_componente", "format_componente"),
    "format_area_sede": (".format_areas_sede", "format_area_sede"),
    "format_instalaciones": (".format_instalaciones", "format_instalaciones"),
    "format_puesto_trabajo": (".format_puestos_trabajo", "format_puesto_trabajo"),
    "format_fondo": (".format_fondo", "format_fondo"),
    "format_tipo_contrato": (".format_tipo_contrato", "format_tipo_contrato"),
    "format_tipo_identificacion": (".format_tipo_identificacion", "format_tipo_identificacion"),
    "format_tipo_genero": (".format_tipo_genero", "format_tipo_genero"),
    "format_estado_civil": (".format_estado_civil", "format_estado_civil"),
    "format_estado": (".format_estado", "format_estado"),
    "format_tipo_novedad": (".format_tipo_novedad", "format_tipo_novedad"),
    "format_tipo_relacion_contractual": (".format_tipo_relacion_contractual", "format_tipo_relacion_contractual"),
    "format_arl": (".format_arl", "format_arl"),
    "format_cuenta_cobro": (".format_cuenta_cobro", "format_cuenta_cobro"),
    "format_cuenta_cobro_archivo": (".format_cuenta_cobro_archivo", "format_cuenta_cobro_archivo"),
    "format_cuenta_cobro_detalle": (".format_cuenta_cobro_detalle", "format_cuenta_cobro_detalle"),
    "format_cuenta_cobro_estado_historico": (".format_cuenta_cobro_estado_historico", "format_cuenta_cobro_estado_historico"),
    "format_persona_contrato_historico": (".format_persona_contrato_historico", "format_persona_contrato_historico"),
    "format_persona_empresa_historico": (".format_persona_empresa_historico", "format_persona_empresa_historico"),
    "format_persona_identidad": (".format_persona_identidad", "format_persona_identidad"),
    "format_remuneracion_concepto": (".format_remuneracion_concepto", "format_remuneracion_concepto"),
    "format_remuneracion": (".format_remuneracion", "format_remuneracion"),
    "format_supervisor_empresa": (".format_supervisor_empresa", "format_supervisor_empresa"),
}


def __getattr__(name: str) -> Any:
    function_info = _FUNCTION_MODULES.get(name)
    if function_info is None:
        raise AttributeError(f"module {__name__!r} has no attribute {name!r}")

    module_name, attribute_name = function_info
    value = getattr(import_module(module_name, __name__), attribute_name)
    globals()[name] = value
    return value
