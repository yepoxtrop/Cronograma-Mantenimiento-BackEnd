from datetime import datetime
from pathlib import Path
import csv


def format_persona_archivo(list_personas: list) -> list:
    """
    Crea los archivos de persona con datos hardcodeados.
    
    Recibe la lista de personas generadas previamente.
    
    Retorna lista de diccionarios y escribe cambios/PersonaArchivo.csv.
    """
    if not list_personas:
        return []

    list_archivos = []
    contador = 1

    for persona in list_personas:
        nombre_archivo = f"{persona['NumeroDocumento']}.png"
        ruta_archivo = f"/home/pictures/rh/{nombre_archivo}"

        list_archivos.append({
            "Id": contador,
            "IdPersona": persona["Id"],
            "TipoArchivo": "Foto",
            "NombreArchivo": nombre_archivo,
            "RutaArchivo": ruta_archivo,
            "FechaCarga": datetime.now(),
            "IdEstado": 1,
            "CreadoEn": datetime.now(),
            "ActualizadoEn": None,
        })
        contador += 1

    path = Path(__file__).resolve()
    path_nuevo = path.parent.parent / "changes" / "PersonaArchivo.csv"
    with open(path_nuevo, "w", encoding="utf-8", newline="") as libro:
        if list_archivos:
            escritor = csv.DictWriter(libro, fieldnames=list(list_archivos[0].keys()), lineterminator="\n")
            escritor.writeheader()
            escritor.writerows(list_archivos)

    return list_archivos
