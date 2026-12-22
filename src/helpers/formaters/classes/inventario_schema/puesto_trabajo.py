from datetime import datetime
from ..schema_base import SchemaBase


class PuestosTrabajo(SchemaBase):
    def __init__(
        self,
        *,
        id: int | None = None,
        puesto: str,
        numero_puesto: int,
        instalacion_sede_id: int,
        observacion: str | None = None,
        ip_fija: bool = True,
        direccion_ip_puesto: str | None = None,
        CreadoEn: datetime | None = None,
        CreadoPor: int | None = None,
        ActualizadoEn: datetime | None = None,
        ActualizadoPor: int | None = None,
        EliminadoEn: datetime | None = None,
        EliminadoPor: int | None = None,
        IpOrigen: str | None = None,
        AgenteUsuario: str | None = None,
    ) -> None:
        self.id = id
        self.puesto = puesto
        self.numero_puesto = numero_puesto
        self.instalacion_sede_id = instalacion_sede_id
        self.observacion = observacion
        self.ip_fija = ip_fija
        self.direccion_ip_puesto = direccion_ip_puesto
        self.CreadoEn = CreadoEn if CreadoEn is not None else datetime.now()
        self.CreadoPor = CreadoPor
        self.ActualizadoEn = ActualizadoEn
        self.ActualizadoPor = ActualizadoPor
        self.EliminadoEn = EliminadoEn
        self.EliminadoPor = EliminadoPor
        self.IpOrigen = IpOrigen
        self.AgenteUsuario = AgenteUsuario
