from datetime import datetime
from pathlib import Path
import csv


def format_area_sede(path_areas: str, list_empresas: list) -> list:
    """
    Crea los registros de áreas por sede con datos del CSV de áreas.
    
    Recibe la ruta del archivo de áreas y la lista de empresas generadas previamente.
    
    Retorna lista de diccionarios y escribe cambios/Area.csv.
    """
    # Construir mapa de empresas por nombre
    empresas_por_nombre = {}
    if list_empresas:
        for empresa in list_empresas:
            if isinstance(empresa, dict):
                nombre_empresa = empresa.get("RazonSocial", "")
                id_empresa = empresa.get("Id", None)
                if nombre_empresa and id_empresa:
                    empresas_por_nombre[nombre_ciudad.upper().strip()] = id_empresa

    list_areas = []
    contador = 1

    with open(path_areas, 'r', encoding='utf-8') as file:
        reader = csv.reader(file, delimiter=',')
        for cont, row in enumerate(reader, start=1):
            if not row or not row[0].strip():
                continue

            id_area = int(row[0])
            nombre_area = row[1].strip() if len(row) > 1 else ""

            # Buscar el área por nombre
            id_empresa = 1  # Default a la primera empresa
            if list_empresas:
                # Buscar por nombre aproximado
                nombre_area_upper = nombre_area.upper().strip()
                for nombre_empresa, id_empresa_val in empresas_por_nombre.items():
                    if nombre_empresa.upper() in nombre_area_upper or nombre_area_upper in nombre_empresa.upper():
                        id_empresa = id_empresa_val
                        break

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
