from importlib import import_module
from typing import TYPE_CHECKING, Any

if TYPE_CHECKING:
    from .formatear_activo import format_activo
    from .formatear_asignaciones import format_asignacion
    from .formatear_estado_activo import format_estado_activo
    from .formatear_marca import format_marca
    from .formatear_modelo import format_modelo
    from .formatear_sede import format_sede
    from .formatear_tipo_activo import format_tipo_activo, write_tipo_activo
    from .formater_estado_civil import format_estado_civil
    from .formater_estado_rh import format_estado_rh
    from .formater_persona import formater_persona
    from .formater_tipo_genero import format_tipo_genero
    from .formater_tipo_identificacion import format_tipo_identificacion

__all__ = (
    "format_estado_activo",
    "format_tipo_activo",
    "write_tipo_activo",
    "format_activo",
    "format_marca",
    "format_modelo",
    "format_sede",
    "format_asignacion",
    "format_estado_rh",
    "format_estado_civil",
    "format_tipo_genero",
    "format_tipo_identificacion",
    "formater_persona",
)

_FUNCTION_MODULES = {
    "format_estado_activo": ".formatear_estado_activo",
    "format_tipo_activo": ".formatear_tipo_activo",
    "write_tipo_activo": ".formatear_tipo_activo",
    "format_activo": ".formatear_activo",
    "format_marca": ".formatear_marca",
    "format_modelo": ".formatear_modelo",
    "format_sede": ".formatear_sede",
    "format_asignacion": ".formatear_asignaciones",
    "format_estado_rh": ".formater_estado_rh",
    "format_estado_civil": ".formater_estado_civil",
    "format_tipo_genero": ".formater_tipo_genero",
    "format_tipo_identificacion": ".formater_tipo_identificacion",
    "formater_persona": ".formater_persona",
}


def __getattr__(name: str) -> Any:
    module_name = _FUNCTION_MODULES.get(name)
    if module_name is None:
        raise AttributeError(f"module {__name__!r} has no attribute {name!r}")

    value = getattr(import_module(module_name, __name__), name)
    globals()[name] = value
    return value
