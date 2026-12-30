from datetime import datetime
from pathlib import Path
import csv


def format_tipo_genero() -> list:
    """
    Crea los registros de tipos de género con datos hardcodeados.
    
    Retorna lista de diccionarios y escribe cambios/TipoGenero.csv.
    """
    generos = [
        (1, "Masculino"),
        (2, "Femenino"),
        (3, "No especificado"),
    ]

    list_generos = []
    for id_genero, nombre in generos:
        list_generos.append({
            "Id": id_genero,
            "Descripcion": nombre,
            "CreadoEn": datetime.now(),
            "ActualizadoEn": None,
        })

    path = Path(__file__).resolve()
    path_nuevo = path.parent.parent / "changes" / "TipoGenero.csv"
    with open(path_nuevo, "w", encoding="utf-8", newline="") as libro:
        if list_generos:
            escritor = csv.DictWriter(libro, fieldnames=list(list_generos[0].keys()), lineterminator="\n")
            escritor.writeheader()
            escritor.writerows(list_generos)

    return list_generos
