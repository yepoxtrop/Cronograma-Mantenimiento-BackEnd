from datetime import datetime
from pathlib import Path
import csv


def format_estado() -> list:
    """
    Crea los registros de estados con datos hardcodeados.
    
    Retorna lista de diccionarios y escribe cambios/Estado.csv.
    """
    estados = [
        (1, "ACTIVO", "Estado activo"),
        (2, "INACTIVO", "Estado inactivo"),
        (3, "SUSPENDIDO", "Estado suspendido"),
        (4, "PENSIONADO", "Estado pensionado"),
        (5, "RETIRADO", "Estado retirado"),
    ]

    list_estados = []
    for id_estado, nombre, descripcion in estados:
        list_estados.append({
            "Id": id_estado,
            "TipoEstado": nombre,
            "Descripcion": descripcion,
            "CreadoEn": datetime.now(),
            "ActualizadoEn": None,
        })

    path = Path(__file__).resolve()
    path_nuevo = path.parent.parent / "changes" / "Estado.csv"
    with open(path_nuevo, "w", encoding="utf-8", newline="") as libro:
        if list_estados:
            escritor = csv.DictWriter(libro, fieldnames=list(list_estados[0].keys()), lineterminator="\n")
            escritor.writeheader()
            escritor.writerows(list_estados)

    return list_estados
