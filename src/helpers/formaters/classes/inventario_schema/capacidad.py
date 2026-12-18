from datetime import datetime
from decimal import Decimal
from ..schema_base import SchemaBase


class Capacidad(SchemaBase):
    def __init__(
        self,
        *,
        id: int | None = None,
        valor: Decimal,
        unidad: str,
        descripcion: str | None = None,
        created_at: datetime,
        created_by: int | None = None,
        updated_at: datetime | None = None,
        updated_by: int | None = None,
        deleted_at: datetime | None = None,
        deleted_by: int | None = None,
        ip_origen: str | None = None,
        user_agent: str | None = None,
    ) -> None:
        self.id = id
        self.valor = valor
        self.unidad = unidad
        self.descripcion = descripcion
        self.created_at = created_at
        self.created_by = created_by
        self.updated_at = updated_at
        self.updated_by = updated_by
        self.deleted_at = deleted_at
        self.deleted_by = deleted_by
        self.ip_origen = ip_origen
        self.user_agent = user_agent
        self._registrar()
