from datetime import datetime
from pathlib import Path
import csv


def format_persona_identidad(list_personas: list) -> list:
    """
    Crea los registros de identidad externa de persona con datos hardcodeados.
    
    Recibe la lista de personas generadas previamente.
    
    Retorna lista de diccionarios y escribe cambios/PersonaIdentidad.csv.
    """
    if not list_personas:
        return []

    list_identidades = []
    contador = 1

    for i, persona in enumerate(list_personas[:10]):
        list_identidades.append({
            "Id": contador,
            "IdPersona": persona["Id"],
            "Proveedor": "SSO",
            "IdentificadorExterno": f"SSO-{persona['NumeroDocumento']}",
            "UsuarioDominio": f"usuario{i+1}@empresa.com",
            "CorreoCorporativo": f"usuario{i+1}@empresa.com",
            "UltimoLogin": None,
            "IdEstado": 1,
            "CreadoEn": datetime.now(),
            "ActualizadoEn": None,
        })
        contador += 1

    path = Path(__file__).resolve()
    path_nuevo = path.parent.parent / "changes" / "PersonaIdentidad.csv"
    with open(path_nuevo, "w", encoding="utf-8", newline="") as libro:
        if list_identidades:
            escritor = csv.DictWriter(libro, fieldnames=list(list_identidades[0].keys()), lineterminator="\n")
            escritor.writeheader()
            escritor.writerows(list_identidades)

    return list_identidades
