from datetime import datetime
from pathlib import Path
import csv


def format_remuneracion(list_contratos: list, list_remuneracion_concepto: list) -> list:
    """
    Crea los registros de remuneración con datos hardcodeados.
    
    Recibe la lista de contratos y conceptos de remuneración generados previamente.
    
    Retorna lista de diccionarios y escribe cambios/Remuneracion.csv.
    """
    if not list_contratos or not list_remuneracion_concepto:
        return []

    list_remuneraciones = []
    contador = 1

    for i, contrato in enumerate(list_contratos[:10]):
        concepto = list_remuneracion_concepto[i % len(list_remuneracion_concepto)]

        list_remuneraciones.append({
            "Id": contador,
            "IdContrato": contrato["Id"],
            "IdConcepto": concepto["Id"],
            "Valor": 5000000,
            "FechaInicio": "2020-01-01",
            "FechaFin": None,
            "EsActual": True,
            "Observacion": "Remuneración mensual base",
            "IdEstado": 1,
            "CreadoEn": datetime(2020, 1, 15),
            "ActualizadoEn": None,
        })
        contador += 1

    path = Path(__file__).resolve()
    path_nuevo = path.parent.parent / "changes" / "Remuneracion.csv"
    with open(path_nuevo, "w", encoding="utf-8", newline="") as libro:
        if list_remuneraciones:
            escritor = csv.DictWriter(libro, fieldnames=list(list_remuneraciones[0].keys()), lineterminator="\n")
            escritor.writeheader()
            escritor.writerows(list_remuneraciones)

    return list_remuneraciones
