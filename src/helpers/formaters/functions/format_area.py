from datetime import datetime
from pathlib import Path
import csv


def format_area(path_areas: str, list_empresas: list) -> list:
    """
    Crea los registros de área con datos del archivo CSV de áreas.
    
    Recibe la ruta del archivo de áreas y la lista de empresas generadas previamente.
    
    Retorna lista de diccionarios y escribe cambios/Area.csv.
    """
    if not list_empresas:
        return []

    list_areas = []
    contador = 1

    with open(path_areas, 'r', encoding='utf-8') as file:
        reader = csv.reader(file, delimiter=',')
        for cont, row in enumerate(reader, start=1):
            if not row or not row[0].strip():
                continue

            id_area = int(row[0])
            nombre_area = row[1].strip() if len(row) > 1 else ""

            # Asignar empresa de forma cíclica (round-robin)
            id_empresa = list_empresas[(contador - 1) % len(list_empresas)]["Id"]

            list_areas.append({
                "Id": id_area,
                "IdEmpresa": id_empresa,
                "NombreArea": nombre_area,
                "Descripcion": "",
                "IdEstado": 1,
                "CreadoEn": datetime.now(),
                "ActualizadoEn": None,
            })
            contador += 1

    path = Path(__file__).resolve()
    path_nuevo = path.parent.parent / "changes" / "Area.csv"
    with open(path_nuevo, "w", encoding="utf-8", newline="") as libro:
        if list_areas:
            escritor = csv.DictWriter(libro, fieldnames=list(list_areas[0].keys()), lineterminator="\n")
            escritor.writeheader()
            escritor.writerows(list_areas)

    return list_areas
