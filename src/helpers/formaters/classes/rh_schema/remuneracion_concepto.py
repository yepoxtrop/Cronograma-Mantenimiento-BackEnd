from dataclasses import dataclass


@dataclass(kw_only=True)
class RemuneracionConcepto:
    Id: int | None = None
    NombreConcepto: str
    Descripcion: str | None = None
    IdEstado: int
