from datetime import datetime
from ..schema_base import SchemaBase


class Componente(SchemaBase):
    def __init__(
        self,
        *,
        id: int | None = None,
        tipo_componente_id: int,
        nombre: str,
        marca_id: int | None = None,
        modelo: str | None = None,
        velocidad_id: int | None = None,
        capacidad_id: int | None = None,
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
        self.tipo_componente_id = tipo_componente_id
        self.nombre = nombre
        self.marca_id = marca_id
        self.modelo = modelo
        self.velocidad_id = velocidad_id
        self.capacidad_id = capacidad_id
        self.observacion = observacion
        self.CreadoEn = CreadoEn
        self.CreadoPor = CreadoPor
        self.ActualizadoEn = ActualizadoEn
        self.ActualizadoPor = ActualizadoPor
        self.EliminadoEn = EliminadoEn
        self.EliminadoPor = EliminadoPor
        self.IpOrigen = IpOrigen
        self.AgenteUsuario = AgenteUsuario
