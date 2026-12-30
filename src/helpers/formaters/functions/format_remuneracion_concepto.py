from datetime import datetime
from pathlib import Path
import csv


def format_remuneracion_concepto() -> list:
    """
    Crea los registros de conceptos de remuneración con datos hardcodeados.
    
    Retorna lista de diccionarios y escribe cambios/RemuneracionConcepo.csv.
    """
    conceptos = [
        (1, "SALARIO_BASE", "Salario base mensual"),
        (2, "BONIFICACION", "Bonificación por desempeño"),
        (3, "HORAS_EXTRA", "Pago por horas extra"),
        (4, "BONIFICACION_NAVIDAD", "Bonificación navideña"),
        (5, "PRIMA_SERVICIOS", "Prima de servicios semestral"),
    ]

    list_conceptos = []
    for id_concepto, nombre, descripcion in conceptos:
        list_conceptos.append({
            "Id": id_concepto,
            "NombreConcepto": nombre,
            "Descripcion": descripcion,
            "IdEstado": 1,
            "CreadoEn": datetime.now(),
            "ActualizadoEn": None,
        })

    path = Path(__file__).resolve()
    path_nuevo = path.parent.parent / "changes" / "RemuneracionConcepo.csv"
    with open(path_nuevo, "w", encoding="utf-8", newline="") as libro:
        if list_conceptos:
            escritor = csv.DictWriter(libro, fieldnames=list(list_conceptos[0].keys()), lineterminator="\n")
            escritor.writeheader()
            escritor.writerows(list_conceptos)

    return list_conceptos
