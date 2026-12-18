from datetime import datetime
from ..schema_base import SchemaBase


class Computador(SchemaBase):
    def __init__(
        self,
        *,
        activo_id: int,
        direccion_ip: str | None = None,
        desktop_name: str | None = None,
        es_dominio: bool | None = None,
        sistema_operativo: str | None = None,
        created_at: datetime,
        created_by: int | None = None,
        updated_at: datetime | None = None,
        updated_by: int | None = None,
        deleted_at: datetime | None = None,
        deleted_by: int | None = None,
        ip_origen: str | None = None,
        user_agent: str | None = None,
    ) -> None:
        self.activo_id = activo_id
        self.direccion_ip = direccion_ip
        self.desktop_name = desktop_name
        self.es_dominio = es_dominio
        self.sistema_operativo = sistema_operativo
        self.created_at = created_at
        self.created_by = created_by
        self.updated_at = updated_at
        self.updated_by = updated_by
        self.deleted_at = deleted_at
        self.deleted_by = deleted_by
        self.ip_origen = ip_origen
        self.user_agent = user_agent
        self._registrar()
