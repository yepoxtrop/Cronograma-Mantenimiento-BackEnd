from __future__ import annotations

import csv


class SchemaBase:
    @classmethod
    def write_content(
        cls,
        path: str,
        lista_objetos: list[SchemaBase],
    ) -> None:
        if not lista_objetos:
            raise ValueError("lista_objetos no puede estar vacía")

        fieldnames = list(vars(lista_objetos[0]))
        with open(path, "w", encoding="utf-8", newline="") as libro:
            escritor = csv.DictWriter(libro, fieldnames=fieldnames, lineterminator="\n")
            escritor.writeheader()
            escritor.writerows(vars(objeto) for objeto in lista_objetos)
