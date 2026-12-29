import csv
from datetime import datetime
from pathlib import Path

from ..classes.rh_schema import Horario


def format_horario(path_horarios: str) -> list[Horario]:
    """
    Crea los registros de horario desde el archivo CSV de grupos_horarios.

    Para cada horario en el archivo crea un registro con:
      - Id: del CSV
      - IdEmpresa: 1 (empresa ACS por defecto)
      - NombreHorario: "horario Numero X" con X incremental
      - Descripcion: row[2] (hora de inicio en formato militar)
      - IdEstado: 1 (activo)
      - CreadoEn: fecha del CSV
      - ActualizadoEn: None

    Recibe la ruta del archivo CSV de grupos_horarios.
    """
    list_horarios: list[Horario] = []

    with open(path_horarios, "r", encoding="utf-8") as file:
        reader = csv.reader(file, delimiter=",")
        for cont, row in enumerate(reader, start=1):
            if not row or not row[0].strip().isdigit():
                continue

            id_horario = int(row[0])
            hora_inicio = row[2].strip() if len(row) > 2 else ""

            # Fecha de creación (columna 8, índice 8)
            fecha_creacion = None
            if len(row) > 8 and row[8].strip():
                try:
                    fecha_creacion = datetime.strptime(
                        row[8].strip(), "%Y-%m-%d %H:%M:%S"
                    )
                except ValueError:
                    fecha_creacion = None

            list_horarios.append(
                Horario(
                    Id=id_horario,
                    IdEmpresa=1,  # Empresa ACS por defecto
                    NombreHorario=f"horario Numero {id_horario}",
                    Descripcion=hora_inicio,
                    IdEstado=1,  # Activo
                    CreadoEn=fecha_creacion if fecha_creacion else datetime.now(),
                    ActualizadoEn=None,
                )
            )

    path = Path(__file__).resolve()
    path_nuevo = path.parent.parent / "changes" / "Horario.csv"
    Horario.write_content(
        path=str(path_nuevo),
        lista_objetos=list_horarios
    )

    return list_horarios
