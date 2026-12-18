from __future__ import annotations

from typing import ClassVar


class SchemaBase:
    lista_objetos: ClassVar[list[SchemaBase]] = []

    def __init_subclass__(cls) -> None:
        super().__init_subclass__()
        cls.lista_objetos = []

    def _registrar(self) -> None:
        type(self).lista_objetos.append(self)

    def __str__(self) -> str:
        attributes = "\n".join(
            f"  - {name}={value!r}" for name, value in vars(self).items()
        )
        if not attributes:
            return type(self).__name__
        return f"{type(self).__name__}\n{attributes}"
