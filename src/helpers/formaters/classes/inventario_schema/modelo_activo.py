from datetime import datetime
from ..schema_base import SchemaBase


class ModeloActivo(SchemaBase):
    def __init__(
        self,
        *,
        id: int | None = None,
        marca_id: int,
        modelo_activo: str,
        observacion: str | None = None,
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
        self.marca_id = marca_id
        self.modelo_activo = modelo_activo
        self.observacion = observacion
        self.CreadoEn = CreadoEn
        self.CreadoPor = CreadoPor
        self.ActualizadoEn = ActualizadoEn
        self.ActualizadoPor = ActualizadoPor
        self.EliminadoEn = EliminadoEn
        self.EliminadoPor = EliminadoPor
        self.IpOrigen = IpOrigen
        self.AgenteUsuario = AgenteUsuario
