from datetime import datetime
from ..schema_base import SchemaBase


class NotificacionLog(SchemaBase):
    def __init__(
        self,
        *,
        Id: int | None = None,
        IdNotificacion: int,
        Canal: str,
        Resultado: str,
        Detalle: str | None = None,
        FechaIntento: datetime,
        CreadoEn: datetime,
        ActualizadoEn: datetime | None = None,
    ) -> None:
        self.Id = Id
        self.IdNotificacion = IdNotificacion
        self.Canal = Canal
        self.Resultado = Resultado
        self.Detalle = Detalle
        self.FechaIntento = FechaIntento
        self.CreadoEn = CreadoEn
        self.ActualizadoEn = ActualizadoEn
        self._registrar()
