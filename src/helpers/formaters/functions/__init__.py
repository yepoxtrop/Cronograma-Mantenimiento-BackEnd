from importlib import import_module
from typing import TYPE_CHECKING, Any

if TYPE_CHECKING:
    from .format_activo import format_activo
    from .format_asignaciones import format_asignacion
    from .format_estado_activo import format_estado_activo
    from .format_marca import format_marca
    from .format_modelo import format_modelo
    from .format_sede import format_sede
    from .format_tipo_activo import format_tipo_activo
    from .format_estado_civil import format_estado_civil
    from .format_estado_rh import format_estado_rh
    from .format_persona import format_persona
    from .format_persona import format_persona as formater_persona
    from .format_tipo_genero import format_tipo_genero
    from .format_tipo_identificacion import format_tipo_identificacion

__all__ = (
    "format_estado_activo",
    "format_tipo_activo",
    "format_activo",
    "format_marca",
    "format_modelo",
    "format_sede",
    "format_asignacion",
    "format_estado_rh",
    "format_estado_civil",
    "format_tipo_genero",
    "format_tipo_identificacion",
    "format_persona",
    "formater_persona",
)

_FUNCTION_MODULES = {
    "format_estado_activo": (".format_estado_activo", "format_estado_activo"),
    "format_tipo_activo": (".format_tipo_activo", "format_tipo_activo"),
    "format_activo": (".format_activo", "format_activo"),
    "format_marca": (".format_marca", "format_marca"),
    "format_modelo": (".format_modelo", "format_modelo"),
    "format_sede": (".format_sede", "format_sede"),
    "format_asignacion": (".format_asignaciones", "format_asignacion"),
    "format_estado_rh": (".format_estado_rh", "format_estado_rh"),
    "format_estado_civil": (".format_estado_civil", "format_estado_civil"),
    "format_tipo_genero": (".format_tipo_genero", "format_tipo_genero"),
    "format_tipo_identificacion": (".format_tipo_identificacion", "format_tipo_identificacion"),
    "format_persona": (".format_persona", "format_persona"),
    "formater_persona": (".format_persona", "format_persona"),
}


def __getattr__(name: str) -> Any:
    function_info = _FUNCTION_MODULES.get(name)
    if function_info is None:
        raise AttributeError(f"module {__name__!r} has no attribute {name!r}")

    module_name, attribute_name = function_info
    value = getattr(import_module(module_name, __name__), attribute_name)
    globals()[name] = value
    return value
