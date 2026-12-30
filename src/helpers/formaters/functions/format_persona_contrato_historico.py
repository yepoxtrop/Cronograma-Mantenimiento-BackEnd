from datetime import datetime
from pathlib import Path
import csv


def format_persona_contrato_historico(list_personas: list, list_contratos: list) -> list:
    """
    Crea los registros de histórico de contratos por persona con datos hardcodeados.
    
    Recibe la lista de personas y contratos generados previamente.
    
    Retorna lista de diccionarios y escribe cambios/PersonaContratoHistorico.csv.
    """
    if not list_personas or not list_contratos:
        return []

    list_historial = []
    contador = 1

    for i, persona in enumerate(list_personas[:10]):
        contrato = list_contratos[i % len(list_contratos)]

        list_historial.append({
            "Id": contador,
            "IdPersona": persona["Id"],
            "IdContrato": contrato["Id"],
            "FechaInicio": "2020-01-15",
            "FechaFin": None,
            "IdEstado": 1,
            "CreadoEn": datetime(2020, 1, 15),
            "ActualizadoEn": None,
        })
        contador += 1

    path = Path(__file__).resolve()
    path_nuevo = path.parent.parent / "changes" / "PersonaContratoHistorico.csv"
    with open(path_nuevo, "w", encoding="utf-8", newline="") as libro:
        if list_historial:
            escritor = csv.DictWriter(libro, fieldnames=list(list_historial[0].keys()), lineterminator="\n")
            escritor.writeheader()
            escritor.writerows(list_historial)

    return list_historial
