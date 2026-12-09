from importlib import import_module
from typing import TYPE_CHECKING, Any

if TYPE_CHECKING:
    from .asignaciones import Asignacion
    from .estado_activo import EstadoActivo
    from .marca import Marca
    from .modelo import Modelo
    from .personas import Persona
    from .activo import Activo
    from .tipo_activo import TipoActivo
    from .sede import Sede

__all__ = (
    "Asignacion",
    "EstadoActivo",
    "Marca",
    "Modelo",
    "Persona",
    "Activo",
    "TipoActivo",
    "Sede",
)

_CLASS_MODULES = {
    "Asignacion": ".asignaciones",
    "EstadoActivo": ".estado_activo",
    "Marca": ".marca",
    "Modelo": ".modelo",
    "Persona": ".personas",
    "Activo": ".activo",
    "TipoActivo": ".tipo_activo",
    "Sede": ".sede",
}


def __getattr__(name: str) -> Any:
    module_name = _CLASS_MODULES.get(name)
    if module_name is None:
        raise AttributeError(f"module {__name__!r} has no attribute {name!r}")

    value = getattr(import_module(module_name, __name__), name)
    globals()[name] = value
    return value