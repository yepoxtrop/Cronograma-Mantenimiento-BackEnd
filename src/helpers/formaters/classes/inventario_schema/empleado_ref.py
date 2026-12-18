from datetime import datetime
from ..schema_base import SchemaBase


class EmpleadoRef(SchemaBase):
    def __init__(
        self,
        *,
        id: int | None = None,
        id_persona_externa: int,
        numero_documento: str,
        nombre_completo: str,
        area: str | None = None,
        cargo: str | None = None,
        sede: str | None = None,
        activo: bool,
        sincronizado_en: datetime | None = None,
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
        self.id_persona_externa = id_persona_externa
        self.numero_documento = numero_documento
        self.nombre_completo = nombre_completo
        self.area = area
        self.cargo = cargo
        self.sede = sede
        self.activo = activo
        self.sincronizado_en = sincronizado_en
        self.created_at = created_at
        self.created_by = created_by
        self.updated_at = updated_at
        self.updated_by = updated_by
        self.deleted_at = deleted_at
        self.deleted_by = deleted_by
        self.ip_origen = ip_origen
        self.user_agent = user_agent
        self._registrar()
