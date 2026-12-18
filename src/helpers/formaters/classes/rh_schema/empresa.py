from datetime import datetime
from ..schema_base import SchemaBase


class Empresa(SchemaBase):
    def __init__(
        self,
        *,
        Id: int | None = None,
        RazonSocial: str,
        NIT: str,
        IdCiudad: int,
        Direccion: str,
        Telefono: str,
        PeriodoPago: str,
        CreadoEn: datetime,
        ActualizadoEn: datetime | None = None,
    ) -> None:
        self.Id = Id
        self.RazonSocial = RazonSocial
        self.NIT = NIT
        self.IdCiudad = IdCiudad
        self.Direccion = Direccion
        self.Telefono = Telefono
        self.PeriodoPago = PeriodoPago
        self.CreadoEn = CreadoEn
        self.ActualizadoEn = ActualizadoEn
        self._registrar()
