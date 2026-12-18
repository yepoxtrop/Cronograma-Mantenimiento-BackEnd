from datetime import datetime
from ..schema_base import SchemaBase


class Software(SchemaBase):
    def __init__(
        self,
        *,
        id: int | None = None,
        tipo_software_id: int,
        nombre: str,
        version: str | None = None,
        editorial: str | None = None,
        observacion: str | None = None,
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
        self.tipo_software_id = tipo_software_id
        self.nombre = nombre
        self.version = version
        self.editorial = editorial
        self.observacion = observacion
        self.created_at = created_at
        self.created_by = created_by
        self.updated_at = updated_at
        self.updated_by = updated_by
        self.deleted_at = deleted_at
        self.deleted_by = deleted_by
        self.ip_origen = ip_origen
        self.user_agent = user_agent
        self._registrar()
