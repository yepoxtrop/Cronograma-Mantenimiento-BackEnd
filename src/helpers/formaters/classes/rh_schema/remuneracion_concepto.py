from ..schema_base import SchemaBase


class RemuneracionConcepto(SchemaBase):
    def __init__(
        self,
        *,
        Id: int | None = None,
        NombreConcepto: str,
        Descripcion: str | None = None,
        IdEstado: int,
    ) -> None:
        self.Id = Id
        self.NombreConcepto = NombreConcepto
        self.Descripcion = Descripcion
        self.IdEstado = IdEstado
        self._registrar()
