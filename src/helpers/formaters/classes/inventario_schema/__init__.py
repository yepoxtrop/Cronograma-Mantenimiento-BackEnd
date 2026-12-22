from importlib import import_module
from typing import TYPE_CHECKING, Any

if TYPE_CHECKING:
    from .tipo_activo import TipoActivo
    from .estado_activo import EstadoActivo
    from .marca_activo import MarcaActivo
    from .modelo_activo import ModeloActivo
    from .velocidad import Velocidad
    from .capacidad import Capacidad
    from .tipo_componente import TipoComponente
    from .tipo_software import TipoSoftware
    from .tipo_mantenimiento import TipoMantenimiento
    from .estado_mantenimiento import EstadoMantenimiento
    from .empleado_ref import EmpleadoRef
    from .usuario_app import UsuarioApp
    from .sedes_ref import SedesRef
    from .area_sede import AreasSede
    from .instalaciones import Instalaciones
    from .puesto_trabajo import PuestosTrabajo
    from .activo import Activo
    from .computador import Computador
    from .router import Router
    from .switch import Switch
    from .firewall import Firewall
    from .teclado import Teclado
    from .mouse import Mouse
    from .monitor import Monitor
    from .usb import Usb
    from .componente import Componente
    from .software import Software
    from .composicion_hw import ComposicionHw
    from .composicion_sw import ComposicionSw
    from .asignacion import Asignacion
    from .direccion_asignacion import DireccionAsignacion
    from .detalle_asignacion import DetalleAsignacion
    from .detalle_puesto_trabajo import DetallePuestosTrabajo
    from .mantenimiento import Mantenimiento
    from .detalle_mantenimiento import DetalleMantenimiento

__all__ = (
    "TipoActivo",
    "EstadoActivo",
    "MarcaActivo",
    "ModeloActivo",
    "Velocidad",
    "Capacidad",
    "TipoComponente",
    "TipoSoftware",
    "TipoMantenimiento",
    "EstadoMantenimiento",
    "EmpleadoRef",
    "UsuarioApp",
    "SedesRef",
    "AreasSede",
    "Instalaciones",
    "PuestosTrabajo",
    "Activo",
    "Computador",
    "Router",
    "Switch",
    "Firewall",
    "Teclado",
    "Mouse",
    "Monitor",
    "Usb",
    "Componente",
    "Software",
    "ComposicionHw",
    "ComposicionSw",
    "Asignacion",
    "DireccionAsignacion",
    "DetalleAsignacion",
    "DetallePuestosTrabajo",
    "Mantenimiento",
    "DetalleMantenimiento",
)

_CLASS_MODULES = {
    "TipoActivo": ".tipo_activo",
    "EstadoActivo": ".estado_activo",
    "MarcaActivo": ".marca_activo",
    "ModeloActivo": ".modelo_activo",
    "Velocidad": ".velocidad",
    "Capacidad": ".capacidad",
    "TipoComponente": ".tipo_componente",
    "TipoSoftware": ".tipo_software",
    "TipoMantenimiento": ".tipo_mantenimiento",
    "EstadoMantenimiento": ".estado_mantenimiento",
    "EmpleadoRef": ".empleado_ref",
    "UsuarioApp": ".usuario_app",
    "SedesRef": ".sedes_ref",
    "AreasSede": ".areas_sede",
    "Instalaciones": ".instalaciones",
    "PuestosTrabajo": ".puesto_trabajo",
    "Activo": ".activo",
    "Computador": ".computador",
    "Router": ".router",
    "Switch": ".switch",
    "Firewall": ".firewall",
    "Teclado": ".teclado",
    "Mouse": ".mouse",
    "Monitor": ".monitor",
    "Usb": ".usb",
    "Componente": ".componente",
    "Software": ".software",
    "ComposicionHw": ".composicion_hw",
    "ComposicionSw": ".composicion_sw",
    "Asignacion": ".asignacion",
    "DireccionAsignacion": ".direccion_asignacion",
    "DetalleAsignacion": ".detalle_asignacion",
    "DetallePuestosTrabajo": ".detalle_puestos_trabajo",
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
