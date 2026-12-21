import csv
from pathlib import Path

from ..classes.rh_schema import TipoIdentificacion


def format_tipo_identificacion(path_terceros: str) -> list[TipoIdentificacion]:
    descripciones_por_codigo = {
        "CC": "Cedula Ciudadania",
        "CE": "Cedula Extranjeria",
        "TI": "Tarjeta Identidad",
    }
    descripciones: list[str] = []
    descripciones_vistas: set[str] = set()

    with open(path_terceros, "r", encoding="utf-8-sig", newline="") as file:
        reader = csv.reader(file, delimiter=",")
        for row in reader:
            if len(row) < 2:
                continue
            descripcion = descripciones_por_codigo.get(row[1].strip(), "Particular")
            if descripcion not in descripciones_vistas:
                descripciones.append(descripcion)
                descripciones_vistas.add(descripcion)

    for descripcion in ("NIT", "Pasaporte"):
        if descripcion not in descripciones_vistas:
            descripciones.append(descripcion)
            descripciones_vistas.add(descripcion)

    list_tipo_identificacion = [
        TipoIdentificacion(Id=cont, Descripcion=descripcion)
        for cont, descripcion in enumerate(descripciones, start=1)
    ]
    path = Path(__file__).resolve()
    path_nuevo = path.parent.parent / "changes" / "TipoIdentificacion.csv"
    TipoIdentificacion.write_content(
        path=path_nuevo,
        lista_objetos=list_tipo_identificacion,
    )
    return list_tipo_identificacion