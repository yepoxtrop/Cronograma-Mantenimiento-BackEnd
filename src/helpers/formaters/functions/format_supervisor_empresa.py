from datetime import datetime
from pathlib import Path
import csv


def format_supervisor_empresa(list_empresas: list, list_personas: list) -> list:
    """
    Crea los registros de supervisor de empresa con datos hardcodeados.
    
    Recibe la lista de empresas y personas generadas previamente.
    
    Retorna lista de diccionarios y escribe cambios/SupervisorEmpresa.csv.
    """
    if not list_empresas or not list_personas:
        return []

    list_supervisores = []
    contador = 1

    for i, empresa in enumerate(list_empresas[:3]):
        persona = list_personas[i % len(list_personas)] if list_personas else None

        if persona:
            list_supervisores.append({
                "Id": contador,
                "IdSupervisor": persona["Id"],
                "IdEmpresa": empresa["Id"],
                "FechaInicio": "2020-01-15",
                "FechaFin": None,
                "IdEstado": 1,
                "CreadoEn": datetime(2020, 1, 15),
                "ActualizadoEn": None,
            })
            contador += 1

    path = Path(__file__).resolve()
    path_nuevo = path.parent.parent / "changes" / "SupervisorEmpresa.csv"
    with open(path_nuevo, "w", encoding="utf-8", newline="") as libro:
        if list_supervisores:
            escritor = csv.DictWriter(libro, fieldnames=list(list_supervisores[0].keys()), lineterminator="\n")
            escritor.writeheader()
            escritor.writerows(list_supervisores)

    return list_supervisores
