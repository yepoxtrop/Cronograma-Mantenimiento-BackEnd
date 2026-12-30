from datetime import datetime
from pathlib import Path
import csv


def format_tipo_identificacion() -> list:
    """
    Crea los registros de tipos de identificación con datos hardcodeados.
    
    Retorna lista de diccionarios y escribe cambios/TipoIdentificacion.csv.
    """
    tipos = [
        (1, "Cédula de Ciudadanía", "CC"),
        (2, "Cédula de Extranjería", "CE"),
        (3, "Tarjeta de Identidad", "TI"),
        (4, "Pasaporte", "PA"),
        (5, "Registro Civil", "RC"),
        (6, "NIT", "NIT"),
        (7, "Otro", "OTRO"),
    ]

    list_tipos = []
    for id_tipo, nombre, codigo in tipos:
        list_tipos.append({
            "Id": id_tipo,
            "Descripcion": nombre,
            "CreadoEn": datetime.now(),
            "ActualizadoEn": None,
        })

    path = Path(__file__).resolve()
    path_nuevo = path.parent.parent / "changes" / "TipoIdentificacion.csv"
    with open(path_nuevo, "w", encoding="utf-8", newline="") as libro:
        if list_tipos:
            escritor = csv.DictWriter(libro, fieldnames=list(list_tipos[0].keys()), lineterminator="\n")
            escritor.writeheader()
            escritor.writerows(list_tipos)

    return list_tipos
