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
}


def __getattr__(name: str) -> Any:
    function_info = _FUNCTION_MODULES.get(name)
    if function_info is None:
        raise AttributeError(f"module {__name__!r} has no attribute {name!r}")

    module_name, attribute_name = function_info
    value = getattr(import_module(module_name, __name__), attribute_name)
    globals()[name] = value
    return value
