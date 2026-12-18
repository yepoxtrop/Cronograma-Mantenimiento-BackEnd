from datetime import datetime
from ..schema_base import SchemaBase


class Asignacion(SchemaBase):
    def __init__(
        self,
        *,
        id: int | None = None,
        codigo: str,
        fecha_asignacion: datetime,
        fecha_aceptacion: datetime | None = None,
        acta: str | None = None,
        empleado_id: int,
        cedula_empleado: str,
        tipo_asginacion_id: int,
        tecnico_id: int | None = None,
        estado: str,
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
        self.codigo = codigo
        self.fecha_asignacion = fecha_asignacion
        self.fecha_aceptacion = fecha_aceptacion
        self.acta = acta
        self.empleado_id = empleado_id
        self.cedula_empleado = cedula_empleado
        self.tipo_asginacion_id = tipo_asginacion_id
        self.tecnico_id = tecnico_id
        self.estado = estado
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
