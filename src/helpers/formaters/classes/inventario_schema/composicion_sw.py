from datetime import date, datetime
from ..schema_base import SchemaBase


class ComposicionSw(SchemaBase):
    def __init__(
        self,
        *,
        id: int | None = None,
        activo_id: int,
        software_id: int,
        version_instalada: str | None = None,
        licencia: str | None = None,
        ruta_instalador: str | None = None,
        fecha_instalacion: date | None = None,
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
        self.activo_id = activo_id
        self.software_id = software_id
        self.version_instalada = version_instalada
        self.licencia = licencia
        self.ruta_instalador = ruta_instalador
        self.fecha_instalacion = fecha_instalacion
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
