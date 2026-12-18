from __future__ import annotations

from typing import ClassVar


class SchemaBase:
    lista_objetos: ClassVar[list[SchemaBase]] = []

    def __init_subclass__(cls) -> None:
        super().__init_subclass__()
        cls.lista_objetos = []

    def _registrar(self) -> None:
        type(self).lista_objetos.append(self)
