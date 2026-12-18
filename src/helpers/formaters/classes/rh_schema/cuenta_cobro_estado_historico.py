from datetime import datetime
from ..schema_base import SchemaBase


class CuentaCobroEstadoHistorico(SchemaBase):
    def __init__(
        self,
        *,
        Id: int | None = None,
        IdCuentaCobro: int,
        IdEstado: int,
        FechaCambio: datetime,
        IdPersonaResponsable: int | None = None,
        Observacion: str | None = None,
        IP: str | None = None,
        CreadoEn: datetime,
    ) -> None:
        self.Id = Id
        self.IdCuentaCobro = IdCuentaCobro
        self.IdEstado = IdEstado
        self.FechaCambio = FechaCambio
        self.IdPersonaResponsable = IdPersonaResponsable
        self.Observacion = Observacion
        self.IP = IP
        self.CreadoEn = CreadoEn
        self._registrar()
