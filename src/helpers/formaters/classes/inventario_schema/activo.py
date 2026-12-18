from datetime import date, datetime
from decimal import Decimal
from ..schema_base import SchemaBase


class Activo(SchemaBase):
    def __init__(
        self,
        *,
        id: int | None = None,
        tipo_id: int,
        modelo_id: int,
        descripcion: str | None = None,
        serial: str | None = None,
        placa: str,
        sede_ref_id: int | None = None,
        estado_id: int,
        esVisible: bool,
        observacion: str | None = None,
        direccion_fotos_referencia: str | None = None,
        tecnico_id: int,
        fecha_compra: date | None = None,
        valor_compra: Decimal | None = None,
        vida_util_meses: int | None = None,
        garantia_fin: date | None = None,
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
        self.tipo_id = tipo_id
        self.modelo_id = modelo_id
        self.descripcion = descripcion
        self.serial = serial
        self.placa = placa
        self.sede_ref_id = sede_ref_id
        self.estado_id = estado_id
        self.esVisible = esVisible
        self.observacion = observacion
        self.direccion_fotos_referencia = direccion_fotos_referencia
        self.tecnico_id = tecnico_id
        self.fecha_compra = fecha_compra
        self.valor_compra = valor_compra
        self.vida_util_meses = vida_util_meses
        self.garantia_fin = garantia_fin
        self.created_at = created_at
        self.created_by = created_by
        self.updated_at = updated_at
        self.updated_by = updated_by
        self.deleted_at = deleted_at
        self.deleted_by = deleted_by
        self.ip_origen = ip_origen
        self.user_agent = user_agent
        self._registrar()
