from datetime import datetime
from pathlib import Path
import csv


def format_tipo_relacion_contractual() -> list:
    """
    Crea los registros de tipos de relación contractual con datos hardcodeados.
    
    Retorna lista de diccionarios y escribe cambios/TipoRelacionContractual.csv.
    """
    tipos_relacion = [
        (1, "INDEFINIDO"),
        (2, "FIJO"),
        (3, "OBRA_O_LABOR"),
        (4, "APRENDIZAJE"),
        (5, "PRESTACION_SERVICIOS"),
        (6, "OCCASIONAL"),
        (7, "HONORARIOS"),
    ]

    list_tipos = []
    for id_tipo, nombre in tipos_relacion:
        list_tipos.append({
            "Id": id_tipo,
            "Nombre": nombre,
            "CreadoEn": datetime.now(),
            "ActualizadoEn": None,
        })

    path = Path(__file__).resolve()
    path_nuevo = path.parent.parent / "changes" / "TipoRelacionContractual.csv"
    with open(path_nuevo, "w", encoding="utf-8", newline="") as libro:
        if list_tipos:
            escritor = csv.DictWriter(libro, fieldnames=list(list_tipos[0].keys()), lineterminator="\n")
            escritor.writeheader()
            escritor.writerows(list_tipos)

    return list_tipos
