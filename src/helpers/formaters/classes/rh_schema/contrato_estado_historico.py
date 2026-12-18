from datetime import datetime
from ..schema_base import SchemaBase


class ContratoEstadoHistorico(SchemaBase):
    def __init__(
        self,
        *,
        Id: int | None = None,
        IdContrato: int,
        IdEstado: int,
        FechaCambio: datetime,
        IdPersonaResponsable: int | None = None,
        Observacion: str | None = None,
        OrigenCambio: str | None = None,
        IP: str | None = None,
        CreadoEn: datetime,
    ) -> None:
        self.Id = Id
        self.IdContrato = IdContrato
        self.IdEstado = IdEstado
        self.FechaCambio = FechaCambio
        self.IdPersonaResponsable = IdPersonaResponsable
        self.Observacion = Observacion
        self.OrigenCambio = OrigenCambio
        self.IP = IP
        self.CreadoEn = CreadoEn
        self._registrar()
