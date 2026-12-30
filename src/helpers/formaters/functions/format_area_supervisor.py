import csv
from datetime import datetime
from pathlib import Path

from ..classes.rh_schema import AreaSupervisor


def format_area_supervisor(path_areas: str, list_areas: list, list_personas: list) -> list:
    """
    Crea los registros de área supervisor desde el archivo CSV de áreas.
    
    Recibe la lista de áreas generada por format_area.py y la lista de personas
    para asignar supervisores.
    
    Retorna lista de objetos AreaSupervisor y escribe cambios/AreaSupervisor.csv.
    """
    # Mapeo de áreas por nombre
    areas_por_nombre = {a.NombreArea.upper().strip(): a.Id for a in list_areas} if list_areas else {}

    # Seleccionar algunas personas como supervisores (las primeras N)
    supervisores = list_personas[:10] if list_personas else []

    list_area_supervisor = []
    contador = 1

    with open(path_areas, "r", encoding="utf-8") as file:
        reader = csv.reader(file, delimiter=",")
        for cont, row in enumerate(reader, start=1):
            if not row or not row[0].strip():
                continue

            id_area_str = row[0].strip()
            nombre_area = row[1].strip() if len(row) > 1 else ""

            # Buscar el área por nombre
            id_area = areas_por_nombre.get(nombre_area.upper(), 1) if list_areas else 1

            # Asignar un supervisor (rotar entre los disponibles)
            id_supervisor = supervisores[cont % len(supervisores)].Id if supervisores else 1

            # Tipo de supervisor: alternar entre Titular y Suplente
            tipo_supervisor = "Titular" if cont % 2 == 1 else "Suplente"

            # Fecha de inicio y fin (usar fecha de creación del área)
            fecha_inicio = row[3].strip() if len(row) > 3 else None
            fecha_fin = row[4].strip() if len(row) > 4 and row[4].strip() else None

            list_area_supervisor.append(
                AreaSupervisor(
                    Id=contador,
                    IdArea=id_area,
                    IdSupervisor=id_supervisor,
                    TipoSupervisor=tipo_supervisor,
                    FechaInicio=datetime.strptime(fecha_inicio, "%Y-%m-%d %H:%M:%S") if fecha_inicio else datetime.now(),
                    FechaFin=datetime.strptime(fecha_fin, "%Y-%m-%d %H:%M:%S") if fecha_fin else None,
                    IdEstado=1,  # Activo
                    CreadoEn=datetime.now(),
                    ActualizadoEn=None,
                )
            )
            contador += 1

    path = Path(__file__).resolve()
    path_nuevo = path.parent.parent / "changes" / "AreaSupervisor.csv"
    AreaSupervisor.write_content(
        path=str(path_nuevo),
        lista_objetos=list_area_supervisor
    )

    return list_area_supervisor
