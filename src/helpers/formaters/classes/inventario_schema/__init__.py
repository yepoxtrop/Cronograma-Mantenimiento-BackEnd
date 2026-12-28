from importlib import import_module
from typing import TYPE_CHECKING, Any

if TYPE_CHECKING:
    from .tipo_activo import TipoActivo
    from .estado_activo import EstadoActivo
    from .estado_asignacion import EstadoAsignacion
    from .marca_activo import MarcaActivo
    from .modelo_activo import ModeloActivo
    from .velocidad import Velocidad
    from .capacidad import Capacidad
    from .tipo_componente import TipoComponente
    from .tipo_software import TipoSoftware
    from .tipo_mantenimiento import TipoMantenimiento
    from .tipo_puerto import TipoPuerto
    from .estado_mantenimiento import EstadoMantenimiento
    from .area_sede import AreasSede
    from .instalaciones import Instalaciones
    from .puesto_trabajo import PuestosTrabajo
    from .activo import Activo
    from .componente import Componente
    from .software import Software
    from .composicion_hw import ComposicionHw
    from .composicion_sw import ComposicionSw
    from .asignacion import Asignacion
    from .direccion_asignacion import DireccionAsignacion
    from .detalle_asignacion import DetalleAsignacion
    from .detalle_puesto_trabajo import DetallePuestoTrabajo
    from .mantenimiento import Mantenimiento
    from .detalle_mantenimiento import DetalleMantenimiento

__all__ = (
    "TipoActivo",
    "EstadoActivo",
    "EstadoAsignacion",
    "MarcaActivo",
    "ModeloActivo",
    "Velocidad",
    "Capacidad",
    "TipoComponente",
    "TipoSoftware",
    "TipoMantenimiento",
    "TipoPuerto",
    "EstadoMantenimiento",
    "AreasSede",
    "Instalaciones",
    "PuestosTrabajo",
    "Activo",
    "Componente",
    "Software",
    "ComposicionHw",
    "ComposicionSw",
    "Asignacion",
    "DireccionAsignacion",
    "DetalleAsignacion",
    "DetallePuestoTrabajo",
    "Mantenimiento",
    "DetalleMantenimiento",
)

_CLASS_MODULES = {
    "TipoActivo": ".tipo_activo",
    "EstadoActivo": ".estado_activo",
    "EstadoAsignacion": ".estado_asignacion",
    "MarcaActivo": ".marca_activo",
    "ModeloActivo": ".modelo_activo",
    "Velocidad": ".velocidad",
    "Capacidad": ".capacidad",
    "TipoComponente": ".tipo_componente",
    "TipoSoftware": ".tipo_software",
    "TipoMantenimiento": ".tipo_mantenimiento",
    "TipoPuerto": ".tipo_puerto",
    "EstadoMantenimiento": ".estado_mantenimiento",
    "AreasSede": ".areas_sede",
    "Instalaciones": ".instalaciones",
    "PuestosTrabajo": ".puesto_trabajo",
    "Activo": ".activo",
    "Componente": ".componente",
    "Software": ".software",
    "ComposicionHw": ".composicion_hw",
    "ComposicionSw": ".composicion_sw",
    "Asignacion": ".asignacion",
    "DireccionAsignacion": ".direccion_asignacion",
    "DetalleAsignacion": ".detalle_asignacion",
    "DetallePuestoTrabajo": ".detalle_puesto_trabajo",
    "Mantenimiento": ".mantenimiento",
    "DetalleMantenimiento": ".detalle_mantenimiento",
}


def __getattr__(name: str) -> Any:
    module_name = _CLASS_MODULES.get(name)
    if module_name is None:
        raise AttributeError(f"module {__name__!r} has no attribute {name!r}")

    value = getattr(import_module(module_name, __name__), name)
    globals()[name] = value
    return value
