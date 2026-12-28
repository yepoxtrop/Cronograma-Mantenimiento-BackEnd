from datetime import datetime

from ..schema_base import SchemaBase


class DetalleTipoEntrada(SchemaBase):
    def __init__(
        self,
        *,
        id: int | None = None,
        activo_id: int,
        tipo_entrada_id: int,
        numero_puerto: int,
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
        self.activo_id = activo_id
        self.tipo_entrada_id = tipo_entrada_id
        self.numero_puerto = numero_puerto
        self.CreadoEn = CreadoEn
        self.CreadoPor = CreadoPor
        self.ActualizadoEn = ActualizadoEn
        self.ActualizadoPor = ActualizadoPor
        self.EliminadoEn = EliminadoEn
        self.EliminadoPor = EliminadoPor
        self.IpOrigen = IpOrigen
        self.AgenteUsuario = AgenteUsuario
