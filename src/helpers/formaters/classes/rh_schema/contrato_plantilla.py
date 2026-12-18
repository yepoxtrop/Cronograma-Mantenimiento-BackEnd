from dataclasses import dataclass
from datetime import datetime


@dataclass(kw_only=True)
class ContratoPlantilla:
    Id: int | None = None
    IdEmpresa: int
    IdTipoRelacionContractual: int
    IdTipoContrato: int
    CodigoPlantilla: str
    NombrePlantilla: str
    DescripcionGeneral: str | None = None
    IdEstado: int
    CreadoEn: datetime
    ActualizadoEn: datetime | None = None
