from datetime import datetime
from ..schema_base import SchemaBase


class DetalleMantenimiento(SchemaBase):
    def __init__(
        self,
        *,
        id: int | None = None,
        mantenimiento_id: int,
        detalle_mantenimiento: str,
        fecha: datetime | None = None,
        evidencia_foto_ruta: str | None = None,
        CreadoEn: datetime,
        CreadoPor: int | None = None,
        ActualizadoEn: datetime | None = None,
        ActualizadoPor: int | None = None,
        EliminadoEn: datetime | None = None,
        EliminadoPor: int | None = None,
        IpOrigen: str | None = None,
        AgenteUsuario: str | None = None,
    ) -> None:
        self.id = id
        self.mantenimiento_id = mantenimiento_id
        self.detalle_mantenimiento = detalle_mantenimiento
        self.fecha = fecha
        self.evidencia_foto_ruta = evidencia_foto_ruta
        self.CreadoEn = CreadoEn
        self.CreadoPor = CreadoPor
        self.ActualizadoEn = ActualizadoEn
        self.ActualizadoPor = ActualizadoPor
        self.EliminadoEn = EliminadoEn
        self.EliminadoPor = EliminadoPor
        self.IpOrigen = IpOrigen
        self.AgenteUsuario = AgenteUsuario
