from datetime import datetime
from ..schema_base import SchemaBase


class ContratoPlantilla(SchemaBase):
    def __init__(
        self,
        *,
        Id: int | None = None,
        IdEmpresa: int,
        IdTipoRelacionContractual: int,
        IdTipoContrato: int,
        CodigoPlantilla: str,
        NombrePlantilla: str,
        DescripcionGeneral: str | None = None,
        IdEstado: int,
        CreadoEn: datetime,
        ActualizadoEn: datetime | None = None,
    ) -> None:
        self.Id = Id
        self.IdEmpresa = IdEmpresa
        self.IdTipoRelacionContractual = IdTipoRelacionContractual
        self.IdTipoContrato = IdTipoContrato
        self.CodigoPlantilla = CodigoPlantilla
        self.NombrePlantilla = NombrePlantilla
        self.DescripcionGeneral = DescripcionGeneral
        self.IdEstado = IdEstado
        self.CreadoEn = CreadoEn
        self.ActualizadoEn = ActualizadoEn
        self._registrar()
