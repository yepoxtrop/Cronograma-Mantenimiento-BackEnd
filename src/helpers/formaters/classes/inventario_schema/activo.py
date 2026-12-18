from dataclasses import dataclass
from datetime import date, datetime
from decimal import Decimal


@dataclass(kw_only=True)
class Activo:
    id: int | None = None
    tipo_id: int
    modelo_id: int
    descripcion: str | None = None
    serial: str | None = None
    placa: str
    sede_ref_id: int | None = None
    estado_id: int
    esVisible: bool
    observacion: str | None = None
    direccion_fotos_referencia: str | None = None
    tecnico_id: int
    fecha_compra: date | None = None
    valor_compra: Decimal | None = None
    vida_util_meses: int | None = None
    garantia_fin: date | None = None
    created_at: datetime
    created_by: int | None = None
    updated_at: datetime | None = None
    updated_by: int | None = None
    deleted_at: datetime | None = None
    deleted_by: int | None = None
    ip_origen: str | None = None
    user_agent: str | None = None
