import csv
from datetime import datetime
from pathlib import Path

from ..classes.rh_schema import Sede


def format_sede(path_sedes: str) -> list:
    """
    Crea los registros de sede desde el archivo CSV de sedes.
    
    Columnas esperadas en sedes.csv:
      id, nombre, ciudad, observacion, created_at, updated_at, ...
    
    Retorna lista de objetos Sede y escribe cambios/Sede.csv.
    """
    list_sedes = []

    with open(path_sedes, "r", encoding="utf-8") as file:
        reader = csv.reader(file, delimiter=",")
        for cont, row in enumerate(reader, start=1):
            if not row or not row[0].strip():
                continue

            id_sede = int(row[0])
            nombre_sede = row[1].strip() if len(row) > 1 else ""
            ciudad = row[2].strip() if len(row) > 2 else ""

            list_sedes.append(
                Sede(
                    Id=id_sede,
                    IdEmpresa=1,  # Empresa ACS por defecto
                    NombreSede=nombre_sede,
                    Direccion="",  # No disponible en CSV
                    IdCiudad=1,  # Bogotá por defecto
                    Telefono="",
                    IdEstado=1,
                    CreadoEn=datetime.now(),
                    ActualizadoEn=None,
                )
            )

    path = Path(__file__).resolve()
    path_nuevo = path.parent.parent / "changes" / "Sede.csv"
    Sede.write_content(
        path=str(path_nuevo),
        lista_objetos=list_sedes
    )

    return list_sedes
