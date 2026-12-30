from datetime import datetime
from pathlib import Path
import csv


def format_estado_civil() -> list:
    """
    Crea los registros de estados civiles con datos hardcodeados.
    
    Retorna lista de diccionarios y escribe cambios/EstadoCivil.csv.
    """
    estados_civiles = [
        (1, "Soltero/a"),
        (2, "Casado/a"),
        (3, "Divorciado/a"),
        (4, "Viudo/a"),
        (5, "Unión Libre"),
        (6, "No especificado"),
    ]

    list_estados = []
    for id_estado, nombre in estados_civiles:
        list_estados.append({
            "Id": id_estado,
            "Descripcion": nombre,
            "CreadoEn": datetime.now(),
            "ActualizadoEn": None,
        })

    path = Path(__file__).resolve()
    path_nuevo = path.parent.parent / "changes" / "EstadoCivil.csv"
    with open(path_nuevo, "w", encoding="utf-8", newline="") as libro:
        if list_estados:
            escritor = csv.DictWriter(libro, fieldnames=list(list_estados[0].keys()), lineterminator="\n")
            escritor.writeheader()
            escritor.writerows(list_estados)

    return list_estados
